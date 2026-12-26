"""Command line. Phase 1: python -m src.run data"""
import argparse
import sys
import tomllib
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

from src import data, sessions

ROOT = Path(__file__).resolve().parent.parent


def _stamp(ts):
    return f"{ts:%Y-%m-%d %H:%M}"


def _table(header, rows):
    lines = [f"| {' | '.join(header)} |", "|" + "---|" * len(header)]
    return "\n".join(lines + [f"| {' | '.join(str(c) for c in row)} |" for row in rows])


def _or_none(value, spec):
    return "not measured" if value is None else format(value, spec)


def data_report(cfg, k, f, months, windows):
    gaps = _table(["First missing minute", "Minutes"], [(_stamp(t), n) for t, n in k["gaps"]]) if k["gaps"] else "None."
    odd = (_table(["After settlement", "Next one came after"], [(_stamp(t), d) for t, d in f["irregular"]])
           if f["irregular"] else "None.")
    totals = [sum(column) for column in zip(*windows.values())]
    return f"""# Data report

Source: {cfg["base_url"]}, {cfg["symbol"]}, category `linear`. Made {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC.
Period: {_stamp(cfg["start"])} to {_stamp(cfg["end"])} UTC, end excluded. All times are UTC.
Nothing was filled in or corrected. Invalid candles are counted here and left in the data.

## 1-minute candles
{_table(["Check", "Result"], [
    ("First candle", _stamp(k["first"])),
    ("Last candle", _stamp(k["last"])),
    ("Candles", f'{k["candles"]:,} of {k["expected"]:,} expected'),
    ("Missing minutes", f'{k["missing"]:,}'),
    ("Duplicates removed", f'{k["duplicates"]:,}'),
    ("Zero-volume minutes", f'{k["zero_volume"]:,}'),
    ("High below low", k["high_below_low"]),
    ("Open or close outside high-low", k["open_close_outside_range"]),
])}

### Missing minutes
{gaps}

## Entry windows lost to missing minutes
Weekdays from {cfg["first_entry_day"]}, New York dates. Every minute since the start of the earliest range is needed.
"Lost" has a minute missing before the window opens. "Maybe lost" has one missing only inside the window, which matters only if no setup came before it.

{_table(["Window (New York)", "Windows", "Lost", "Maybe lost"],
        [(name, *counts) for name, counts in windows.items()] + [("All", *totals)])}

## By month
Price step: the largest step that fits every price that month. The spec assumes a tick of 0.1.
Opens at previous close: share of consecutive candles. If it is near 100%, the open-if-worse rule (spec 7.5) will rarely trigger.
Irregular funding: intervals that differ from the usual one, in the month they end.

{_table(["Month", "Missing minutes", "Price step", "Opens at previous close", "Funding settlements", "Irregular funding"],
        [(m["month"], f'{m["missing"]:,}', _or_none(m["price_step"], "g"), _or_none(m["opens_at_previous_close"], ".1%"),
          m["funding"], m["funding_irregular"]) for m in months])}

## Funding
{_table(["Check", "Result"], [
    ("First settlement", _stamp(f["first"])),
    ("Last settlement", _stamp(f["last"])),
    ("Settlements", f'{f["records"]:,}'),
    ("Usual interval", f["usual_interval"]),
])}

### Irregular intervals
{odd}

## Gate G1
Not signed here. Shivek decides, and records the data source in `reports/gates.md`.
"""


def run_data(cfg, report_path):
    folder = Path(cfg["folder"])
    raw = folder / "raw" / f"{cfg['start']:%Y%m%dT%H%M}_{cfg['end']:%Y%m%dT%H%M}"
    client = data.Client(cfg["base_url"])
    period = (cfg["symbol"], cfg["start"], cfg["end"], raw)
    data.download_klines(client, *period, progress=print)
    data.download_funding(client, *period, progress=print)

    raw_klines = data.load_raw_klines(raw)
    klines, funding = data.clean_klines(raw_klines), data.clean_funding(data.load_raw_funding(raw))
    klines.to_parquet(folder / "klines_1m.parquet", index=False)
    funding.to_parquet(folder / "funding.parquet", index=False)

    start, end = cfg["start"], cfg["end"]
    funding_result = data.funding_quality(funding, start, end)
    last_day = (end.tz_convert(sessions.NEW_YORK) - data.MINUTE).date()
    report_path.write_text(data_report(
        cfg, data.kline_quality(raw_klines, start, end), funding_result,
        data.monthly_quality(klines, funding, funding_result["irregular"], start, end),
        sessions.windows_hit_by_gaps(data.missing_minutes(klines, start, end), cfg["first_entry_day"], last_day)))
    print(f"Wrote {report_path}")


def load_config(path):
    cfg = tomllib.loads(Path(path).read_text())["data"]
    folder = Path(cfg["folder"])
    return cfg | {
        "start": pd.Timestamp(cfg["start"]).tz_convert("UTC"),
        "end": pd.Timestamp(cfg["end"]).tz_convert("UTC"),
        "folder": folder if folder.is_absolute() else ROOT / folder,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m src.run")
    parser.add_argument("command", choices=["data"])
    parser.add_argument("--config", type=Path, default=ROOT / "config.toml")
    parser.add_argument("--report", type=Path, default=ROOT / "reports" / "data_report.md")
    args = parser.parse_args(argv)
    try:
        run_data(load_config(args.config), args.report)
    except (data.ApiRefused, data.ConflictingDuplicates, data.ExamDataLocked,
            data.UnexpectedResponse, ConnectionError, requests.exceptions.RequestException) as error:
        print(f"STOPPED: {type(error).__name__}: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
