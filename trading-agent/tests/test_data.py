import json

import pandas as pd
import pytest

from src import data
from tests.fake_bybit import MINUTE, candle


def utc(text):
    return pd.Timestamp(text, tz="UTC")


def ms(text):
    return int(utc(text).timestamp() * 1000)


T0 = ms("2024-05-15 00:00")


def client(fake):
    return data.Client(fake.url, pause_s=0, backoff_s=0)


# --- the 2026 lock ---------------------------------------------------------

def test_period_reaching_into_2026_is_refused_before_any_request(bybit, tmp_path):
    with pytest.raises(data.ExamDataLocked):
        data.download_klines(client(bybit), "BTCUSDT", utc("2025-12-31"), utc("2026-01-01 00:01"), tmp_path)
    with pytest.raises(data.ExamDataLocked):
        data.download_funding(client(bybit), "BTCUSDT", utc("2025-12-31"), utc("2026-01-01 00:01"), tmp_path)
    assert bybit.requests == []


def test_last_minute_of_2025_is_downloaded_and_2026_is_never_asked_for(bybit, tmp_path):
    first_2026 = ms("2026-01-01 00:00")
    bybit.candles = [candle(first_2026 - MINUTE), candle(first_2026)]
    data.download_klines(client(bybit), "BTCUSDT", utc("2025-12-31"), utc("2026-01-01"), tmp_path)
    raw = data.load_raw_klines(tmp_path)
    assert raw["open_time"].tolist() == [str(first_2026 - MINUTE)]
    assert max(int(p["end"]) for _, p in bybit.requests) < first_2026


def test_candles_outside_the_requested_range_are_an_error(bybit, tmp_path):
    outside = {"retCode": 0, "retMsg": "OK", "retExtInfo": {}, "time": bybit.now_ms, "result": {
        "symbol": "BTCUSDT", "category": "linear", "list": [candle(ms("2026-01-05"))]}}
    bybit.failures = [(200, json.dumps(outside))]
    with pytest.raises(data.UnexpectedResponse):
        data.download_klines(client(bybit), "BTCUSDT", utc("2024-05-15"), utc("2024-05-15 00:10"), tmp_path)
    assert list(tmp_path.glob("*.parquet")) == []


# --- candle download -------------------------------------------------------

def test_more_than_one_page_is_complete_with_no_overlap(bybit, tmp_path):
    bybit.candles = [candle(T0 + i * MINUTE) for i in range(2500)]
    end = utc("2024-05-15") + pd.Timedelta(minutes=2500)
    data.download_klines(client(bybit), "BTCUSDT", utc("2024-05-15"), end, tmp_path)
    times = data.load_raw_klines(tmp_path)["open_time"].astype("int64")
    assert sorted(times) == [T0 + i * MINUTE for i in range(2500)]
    assert len(bybit.requests) == 3


def test_requests_ask_for_linear_one_minute_candles(bybit, tmp_path):
    data.download_klines(client(bybit), "BTCUSDT", utc("2024-05-15"), utc("2024-05-15 00:10"), tmp_path)
    path, params = bybit.requests[0]
    assert path == "/v5/market/kline"
    assert (params["category"], params["symbol"], params["interval"]) == ("linear", "BTCUSDT", "1")


def test_unfinished_candle_is_dropped(bybit, tmp_path):
    bybit.candles = [candle(T0), candle(T0 + MINUTE)]
    bybit.now_ms = T0 + 2 * MINUTE - 1  # second candle has 1 ms to go
    data.download_klines(client(bybit), "BTCUSDT", utc("2024-05-15"), utc("2024-05-15 00:10"), tmp_path)
    assert data.load_raw_klines(tmp_path)["open_time"].tolist() == [str(T0)]


def test_interrupted_download_resumes_without_refetching_finished_months(bybit, tmp_path):
    bybit.candles = [candle(ms("2024-04-30 23:59")), candle(ms("2024-05-01 00:00"))]
    args = ("BTCUSDT", utc("2024-04-30 23:50"), utc("2024-05-01 00:10"), tmp_path)
    ok = json.dumps(bybit.answer("/v5/market/kline", {
        "start": ms("2024-04-30 23:50"), "end": ms("2024-04-30 23:59"), "symbol": "BTCUSDT", "category": "linear"}))
    bybit.failures = [(200, ok), (403, "blocked")]
    with pytest.raises(data.ApiRefused):
        data.download_klines(client(bybit), *args)
    bybit.requests.clear()
    data.download_klines(client(bybit), *args)
    assert [int(p["start"]) for _, p in bybit.requests] == [ms("2024-05-01 00:00")]
    assert len(data.load_raw_klines(tmp_path)) == 2


# --- errors ----------------------------------------------------------------

def test_http_403_stops_at_once_and_shows_the_servers_reason(bybit, tmp_path):
    bybit.failures = [(403, "configured to block access from your country")] * 5
    with pytest.raises(data.ApiRefused, match="block access from your country"):
        data.download_klines(client(bybit), "BTCUSDT", utc("2024-05-15"), utc("2024-05-15 00:10"), tmp_path)
    assert len(bybit.requests) == 1


@pytest.mark.parametrize("failure", [
    (502, "bad gateway"),
    (200, json.dumps({"retCode": 10006, "retMsg": "Too many visits!", "result": {}, "time": 1})),
])
def test_temporary_failures_are_retried(bybit, tmp_path, failure):
    bybit.candles = [candle(T0)]
    bybit.failures = [failure, failure]
    data.download_klines(client(bybit), "BTCUSDT", utc("2024-05-15"), utc("2024-05-15 00:10"), tmp_path)
    assert len(data.load_raw_klines(tmp_path)) == 1


def test_permanent_api_error_is_raised_not_stored_as_missing_data(bybit, tmp_path):
    bybit.failures = [(200, json.dumps({"retCode": 10001, "retMsg": "params error", "result": {}, "time": 1}))]
    with pytest.raises(data.UnexpectedResponse, match="params error"):
        data.download_klines(client(bybit), "BTCUSDT", utc("2024-05-15"), utc("2024-05-15 00:10"), tmp_path)
    assert list(tmp_path.glob("*.parquet")) == []


# --- funding ---------------------------------------------------------------

def test_funding_with_more_than_one_page_in_a_month_is_complete(bybit, tmp_path):
    start = ms("2024-01-01")
    bybit.funding = [(start + i * 60 * MINUTE, "0.0001") for i in range(450)]  # hourly, 3 pages
    data.download_funding(client(bybit), "BTCUSDT", utc("2024-01-01"), utc("2024-02-01"), tmp_path)
    clean = data.clean_funding(data.load_raw_funding(tmp_path))
    assert len(clean) == 450
    assert clean["time"].is_monotonic_increasing
    assert clean["time"].iloc[0] == utc("2024-01-01")
    assert clean["rate"].iloc[0] == 0.0001


# --- cleaning --------------------------------------------------------------

def raw_frame(rows):
    return pd.DataFrame(rows, columns=data.RAW_COLUMNS)


def test_clean_sorts_and_removes_identical_duplicates():
    clean = data.clean_klines(raw_frame([candle(T0 + MINUTE), candle(T0), candle(T0)]))
    assert clean["open_time"].tolist() == [utc("2024-05-15 00:00"), utc("2024-05-15 00:01")]
    assert clean.loc[0, ["open", "high", "low", "close", "volume"]].tolist() == [100, 101, 99, 100.5, 1.5]


def test_clean_refuses_duplicates_that_disagree():
    with pytest.raises(data.ConflictingDuplicates, match="2024-05-15 00:00"):
        data.clean_klines(raw_frame([candle(T0), candle(T0, c="100.6")]))


def test_clean_does_not_fill_a_missing_minute():
    clean = data.clean_klines(raw_frame([candle(T0), candle(T0 + 2 * MINUTE)]))
    assert len(clean) == 2


# --- quality report --------------------------------------------------------

def test_quality_report_counts_every_problem():
    raw = raw_frame([
        candle(T0 + 1 * MINUTE),
        candle(T0 + 1 * MINUTE),                  # duplicate
        candle(T0 + 2 * MINUTE, v="0"),           # zero volume
        candle(T0 + 5 * MINUTE, h="98"),          # high < low
        candle(T0 + 6 * MINUTE, c="101.5"),       # close above high
        candle(T0 + 7 * MINUTE, o="98.9"),        # open below low
    ])
    q = data.kline_quality(raw, utc("2024-05-15 00:00"), utc("2024-05-15 00:10"))
    assert q["first"] == utc("2024-05-15 00:01")
    assert q["last"] == utc("2024-05-15 00:07")
    assert q["expected"] == 10
    assert q["candles"] == 5
    assert q["duplicates"] == 1
    assert q["zero_volume"] == 1
    assert q["high_below_low"] == 1
    assert q["open_close_outside_range"] == 3
    # 00:00, 00:03-00:04 and 00:08-00:09, including both ends of the period
    assert q["missing"] == 5
    assert q["gaps"] == [
        (utc("2024-05-15 00:00"), 1), (utc("2024-05-15 00:03"), 2), (utc("2024-05-15 00:08"), 2)]


EIGHT_HOURS = pd.Timedelta(hours=8)


def funding_frame(times, rate=0.0001):
    return pd.DataFrame({"time": [utc(t) for t in times], "rate": rate})


def test_funding_quality_finds_a_missing_settlement():
    q = data.funding_quality(
        funding_frame(["2024-01-01 00:00", "2024-01-01 08:00", "2024-01-01 16:00", "2024-01-02 08:00",
                       "2024-01-02 16:00"]), utc("2024-01-01"), utc("2024-01-03"))
    assert q["records"] == 5
    assert q["usual_interval"] == EIGHT_HOURS
    assert q["irregular"] == [(utc("2024-01-01 16:00"), pd.Timedelta(hours=16))]


def test_funding_missing_at_either_end_of_the_period_is_irregular():
    q = data.funding_quality(
        funding_frame(["2024-01-01 08:00", "2024-01-01 16:00", "2024-01-02 00:00"]),
        utc("2024-01-01"), utc("2024-01-03"))
    assert q["irregular"] == [
        (utc("2024-01-01 00:00"), EIGHT_HOURS), (utc("2024-01-02 00:00"), pd.Timedelta(hours=24))]


def test_funding_a_millisecond_off_is_not_irregular():
    q = data.funding_quality(
        funding_frame(["2024-01-01 00:00:00.001", "2024-01-01 08:00", "2024-01-01 15:59:59.999"]),
        utc("2024-01-01"), utc("2024-01-02"))
    assert q["irregular"] == []


def test_monthly_table_describes_each_month_separately():
    jan, feb = ms("2022-01-31 23:58"), ms("2022-02-01 00:00")
    clean = data.clean_klines(raw_frame([
        candle(jan, "100.0", "100.5", "99.5", "100.0"),
        candle(jan + MINUTE, "100.0", "100.5", "99.5", "100.5"),    # opens at the previous close
        candle(feb, "100.4", "100.5", "99.8", "100.0"),             # does not
        candle(feb + MINUTE, "100.0", "100.1", "99.8", "100.0"),    # does
        candle(feb + 3 * MINUTE, "100.0", "100.1", "99.8", "100.0"),  # after a gap: no comparison
    ]))
    funding = funding_frame(["2022-01-31 16:00", "2022-02-01 00:00", "2022-02-01 08:00", "2022-02-02 00:00"])
    start, end = utc("2022-01-31 23:58"), utc("2022-02-01 00:05")
    irregular = [(utc("2022-02-01 08:00"), pd.Timedelta(hours=16))]
    assert data.monthly_quality(clean, funding, irregular, start, end) == [
        {"month": "2022-01", "missing": 0, "price_step": 0.5, "opens_at_previous_close": 1.0,
         "funding": 1, "funding_irregular": 0},
        {"month": "2022-02", "missing": 2, "price_step": 0.1, "opens_at_previous_close": 0.5,
         "funding": 3, "funding_irregular": 1},
    ]


def test_monthly_table_keeps_a_month_with_no_data():
    clean = data.clean_klines(raw_frame([candle(ms("2022-01-31 23:59")), candle(ms("2022-03-01 00:00"))]))
    rows = data.monthly_quality(clean, funding_frame(["2022-01-31 16:00"]), [],
                                utc("2022-01-31 23:59"), utc("2022-03-01 00:01"))
    assert rows[1] == {"month": "2022-02", "missing": 28 * 1440, "price_step": None,
                       "opens_at_previous_close": None, "funding": 0, "funding_irregular": 0}
