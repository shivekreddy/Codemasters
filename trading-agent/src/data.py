"""Download, clean and check Bybit public market data.

API contract: https://bybit-exchange.github.io/docs/v5/market/kline and
.../market/history-fund-rate. Public endpoints only, no API key.

Raw files keep Bybit's own strings, one file per UTC month, so that cleaning can
be repeated and checked without downloading again. Nothing is ever filled in.
"""
import time
from pathlib import Path

import numpy as np
import pandas as pd
import requests

# 2026 is the exam (spec section 9). Deliberately a constant and not a setting:
# it may only change after Shivek signs gate G3.
EXAM_START = pd.Timestamp("2026-01-01", tz="UTC")

MINUTE = pd.Timedelta(minutes=1)
MINUTE_MS = 60_000
KLINES_PER_CALL = 1000
FUNDING_PER_CALL = 200
RATE_LIMITED = 10006  # "Too many visits!"

RAW_COLUMNS = ["open_time", "open", "high", "low", "close", "volume", "turnover"]
RAW_FUNDING_COLUMNS = ["symbol", "fundingRate", "fundingRateTimestamp"]


class ExamDataLocked(Exception):
    """The request would touch 2026 prices before gate G3."""


class ApiRefused(Exception):
    """The server refused us (HTTP 4xx). Retrying would not help."""


class UnexpectedResponse(Exception):
    """The answer does not match what was asked or documented."""


class ConflictingDuplicates(Exception):
    """Two candles for the same minute disagree."""


def _ms(ts):
    return ts.value // 1_000_000


def _check_period(start, end):
    if end > EXAM_START:
        raise ExamDataLocked(f"end {end} is past {EXAM_START}: 2026 is locked until gate G3")
    if start >= end:
        raise ValueError(f"empty period: {start} to {end}")


class Client:
    def __init__(self, base_url, pause_s=0.05, backoff_s=2.0, attempts=6):
        self.base_url = base_url.rstrip("/")
        self.pause_s = pause_s
        self.backoff_s = backoff_s
        self.attempts = attempts
        self.session = requests.Session()

    def get(self, path, params):
        """Return the full JSON answer. Retries only failures that can pass."""
        problem = None
        for attempt in range(self.attempts):
            if attempt:
                time.sleep(self.backoff_s * 2 ** (attempt - 1))
            try:
                response = self.session.get(self.base_url + path, params=params, timeout=30)
            except (requests.exceptions.ConnectionError, requests.exceptions.Timeout) as error:
                problem = repr(error)
                continue
            if 400 <= response.status_code < 500:
                raise ApiRefused(f"HTTP {response.status_code} from {self.base_url}: {response.text[:300].strip()}")
            if response.status_code != 200:
                problem = f"HTTP {response.status_code}"
                continue
            answer = response.json()
            if answer["retCode"] == RATE_LIMITED:
                problem = answer["retMsg"]
                continue
            if answer["retCode"] != 0:
                raise UnexpectedResponse(f"retCode {answer['retCode']}: {answer['retMsg']} for {path} {params}")
            time.sleep(self.pause_s)
            return answer
        raise ConnectionError(f"gave up after {self.attempts} attempts on {path}: {problem}")


def _months(start, end):
    """Split [start, end) at UTC month boundaries."""
    while start < end:
        next_month = (start.normalize().replace(day=1) + pd.offsets.MonthBegin(1))
        stop = min(next_month, end)
        yield start, stop
        start = stop


def _write(frame, path):
    """Write in one step, so an interrupted run never leaves half a file."""
    part = path.with_suffix(".part")
    frame.to_parquet(part, index=False)
    part.replace(path)


def _raw_path(folder, kind, start, stop):
    return Path(folder) / f"{kind}_{start:%Y%m%dT%H%M}_{stop:%Y%m%dT%H%M}.parquet"


def _check_times(times_ms, first_ms, last_ms):
    if any(not first_ms <= t <= last_ms for t in times_ms):
        raise UnexpectedResponse(f"answer has times outside the requested {first_ms} to {last_ms}")


def _kline_page(client, symbol, first_ms, last_ms):
    answer = client.get("/v5/market/kline", {
        "category": "linear", "symbol": symbol, "interval": "1",
        "start": first_ms, "end": last_ms, "limit": KLINES_PER_CALL})
    rows = answer["result"]["list"]
    _check_times((int(r[0]) for r in rows), first_ms, last_ms)
    return [r for r in rows if int(r[0]) + MINUTE_MS <= answer["time"]]


def download_klines(client, symbol, start, end, folder, progress=lambda text: None):
    """Store raw 1-minute candles opening in [start, end). Finished months are skipped."""
    _check_period(start, end)
    Path(folder).mkdir(parents=True, exist_ok=True)
    for month_start, month_stop in _months(start, end):
        path = _raw_path(folder, "kline", month_start, month_stop)
        if path.exists():
            continue
        rows = []
        for first in range(_ms(month_start), _ms(month_stop), KLINES_PER_CALL * MINUTE_MS):
            last = min(first + KLINES_PER_CALL * MINUTE_MS, _ms(month_stop)) - MINUTE_MS
            rows += _kline_page(client, symbol, first, last)
        _write(pd.DataFrame(rows, columns=RAW_COLUMNS, dtype="str"), path)
        progress(f"{month_start:%Y-%m}: {len(rows):,} candles")


def download_funding(client, symbol, start, end, folder, progress=lambda text: None):
    """Store raw funding settlements in [start, end). Finished months are skipped."""
    _check_period(start, end)
    Path(folder).mkdir(parents=True, exist_ok=True)
    for month_start, month_stop in _months(start, end):
        path = _raw_path(folder, "funding", month_start, month_stop)
        if path.exists():
            continue
        first, last, rows = _ms(month_start), _ms(month_stop) - 1, []
        while first <= last:
            page = client.get("/v5/market/funding/history", {
                "category": "linear", "symbol": symbol,
                "startTime": first, "endTime": last, "limit": FUNDING_PER_CALL})["result"]["list"]
            times = [int(r["fundingRateTimestamp"]) for r in page]
            _check_times(times, first, last)
            rows += page
            if len(page) < FUNDING_PER_CALL:
                break
            last = min(times) - 1  # newest first, so continue before the oldest
        _write(pd.DataFrame(rows, columns=RAW_FUNDING_COLUMNS, dtype="str"), path)
        progress(f"{month_start:%Y-%m}: {len(rows)} funding settlements")


def _load(folder, kind):
    paths = sorted(Path(folder).glob(f"{kind}_*.parquet"))
    if not paths:
        raise FileNotFoundError(f"no raw {kind} files in {folder}")
    return pd.concat([pd.read_parquet(p) for p in paths], ignore_index=True)


def load_raw_klines(folder):
    return _load(folder, "kline")


def load_raw_funding(folder):
    return _load(folder, "funding")


def clean_klines(raw):
    """Typed, sorted candles without repeats. Missing minutes stay missing."""
    clean = raw.drop_duplicates()
    repeated = clean["open_time"].duplicated()
    clean = clean.assign(open_time=pd.to_datetime(clean["open_time"].astype("int64"), unit="ms", utc=True))
    if repeated.any():
        raise ConflictingDuplicates(f"different candles for {clean.loc[repeated, 'open_time'].iloc[0]}")
    clean = clean.astype({c: "float64" for c in RAW_COLUMNS[1:]})
    return clean.sort_values("open_time", ignore_index=True)


def clean_funding(raw):
    clean = pd.DataFrame({
        "time": pd.to_datetime(raw["fundingRateTimestamp"].astype("int64"), unit="ms", utc=True),
        "rate": raw["fundingRate"].astype("float64")}).drop_duplicates()
    if clean["time"].duplicated().any():
        raise ConflictingDuplicates("two funding rates for the same settlement")
    return clean.sort_values("time", ignore_index=True)


def missing_minutes(clean, start, end):
    """Sorted open times in [start, end) that have no candle."""
    minutes = pd.date_range(start, end, freq="min", inclusive="left")
    return minutes.difference(pd.DatetimeIndex(clean["open_time"]))


def kline_quality(raw, start, end):
    """Counts over the whole period [start, end)."""
    clean = clean_klines(raw)
    missing = missing_minutes(clean, start, end)
    run = (missing.to_series().diff() != MINUTE).cumsum()
    gaps = [(times.iloc[0], len(times)) for _, times in missing.to_series().groupby(run)]
    body = clean[["open", "close"]]
    outside = (body.max(axis=1) > clean["high"]) | (body.min(axis=1) < clean["low"])
    return {
        "first": clean["open_time"].iloc[0],
        "last": clean["open_time"].iloc[-1],
        "expected": len(clean) + len(missing),
        "candles": len(clean),
        "missing": len(missing),
        "gaps": gaps,
        "duplicates": len(raw) - len(clean),
        "zero_volume": int((clean["volume"] == 0).sum()),
        "high_below_low": int((clean["high"] < clean["low"]).sum()),
        "open_close_outside_range": int(outside.sum()),
    }


def funding_quality(funding, start, end):
    """irregular lists (time, interval that followed it) where that is not the usual one.

    The start of the period counts as a settlement time, so that records missing
    at either end are found too. Times are rounded to the minute (spec section 6).
    """
    times = funding["time"].dt.round("min")
    usual = times.diff().mode().iloc[0]
    irregular = [(times[i - 1], times[i] - times[i - 1])
                 for i in range(1, len(times)) if times[i] - times[i - 1] != usual]
    first, last = times.iloc[0], times.iloc[-1]
    if first - start >= usual:
        irregular.insert(0, (start, first - start))
    if end - last > usual:
        irregular.append((last, end - last))
    return {"records": len(funding), "first": first, "last": last,
            "usual_interval": usual, "irregular": irregular}


def _month(times):
    return times.strftime("%Y-%m")


def _price_step(prices):
    """Largest step that every price in the frame is a multiple of."""
    cents = (prices * 100).round().astype("int64").to_numpy()
    return float(np.gcd.reduce(cents, axis=None)) / 100


def monthly_quality(clean, funding, irregular, start, end):
    """One row per UTC month. An irregular interval belongs to the month it ends in."""
    follows = clean["open_time"].diff() == MINUTE
    same = clean["open"] == clean["close"].shift()
    candles = clean.assign(follows=follows, same=same & follows).groupby(_month(clean["open_time"].dt))
    missing = _month(missing_minutes(clean, start, end)).value_counts()
    settled = _month(funding["time"].dt.round("min").dt).value_counts()
    odd = [_month(min(after + interval, end - MINUTE)) for after, interval in irregular]
    rows = []
    for month in [_month(first) for first, _ in _months(start, end)]:
        group = candles.get_group(month) if month in candles.groups else None
        pairs = 0 if group is None else group["follows"].sum()
        rows.append({
            "month": month,
            "missing": int(missing.get(month, 0)),
            "price_step": None if group is None else _price_step(group[["open", "high", "low", "close"]]),
            "opens_at_previous_close": float(group["same"].sum() / pairs) if pairs else None,
            "funding": int(settled.get(month, 0)),
            "funding_irregular": odd.count(month),
        })
    return rows
