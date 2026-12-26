import datetime as dt

import pandas as pd
import pytest

from src import sessions


def utc(text):
    return pd.Timestamp(text, tz="UTC")


def ny(text):
    return pd.Timestamp(text, tz="America/New_York").tz_convert("UTC")


@pytest.mark.parametrize("day, expected", [
    ("2024-03-08", "2024-03-08 15:00"),  # winter
    ("2024-03-11", "2024-03-11 14:00"),  # US changed on 10 March, Europe not yet
    ("2024-11-01", "2024-11-01 14:00"),  # Europe changed on 27 October, US not yet
    ("2024-11-04", "2024-11-04 15:00"),  # both in winter time
])
def test_ten_oclock_new_york_in_utc_around_the_clock_changes(day, expected):
    assert sessions.at(dt.date.fromisoformat(day), "10:00") == utc(expected)


def test_monday_uses_friday_as_previous_day():
    assert sessions.previous_weekday(dt.date(2024, 5, 20)) == dt.date(2024, 5, 17)
    assert sessions.previous_weekday(dt.date(2024, 5, 15)) == dt.date(2024, 5, 14)


def losses(missing, first="2024-05-15", last="2024-05-15"):
    times = pd.DatetimeIndex([ny(t) for t in missing], tz="UTC")
    return sessions.windows_hit_by_gaps(times, dt.date.fromisoformat(first), dt.date.fromisoformat(last))


def test_no_gaps_lose_no_windows_and_weekends_have_none():
    got = losses([], "2024-05-13", "2024-05-19")  # Monday to Sunday
    assert got == {"03:00": (5, 0, 0), "10:00": (5, 0, 0), "14:00": (5, 0, 0)}


def test_a_gap_after_london_loses_both_later_windows_of_that_day():
    # 05:30 breaks the freshness check of the London range, not the finished 03:00 window
    assert losses(["2024-05-15 05:30"]) == {"03:00": (1, 0, 0), "10:00": (1, 1, 0), "14:00": (1, 1, 0)}


def test_a_gap_inside_the_window_only_might_lose_it():
    # 10:00 may have found its setup before 10:20; 14:00 needs all of today since 02:00
    assert losses(["2024-05-15 10:20"]) == {"03:00": (1, 0, 0), "10:00": (1, 0, 1), "14:00": (1, 1, 0)}


def test_the_last_five_minutes_of_a_window_hold_no_signal():
    # a gap candle closing exactly at 15:00 does not count (spec 4.7), so 14:55 is not needed
    assert losses(["2024-05-15 14:54"])["14:00"] == (1, 0, 1)
    assert losses(["2024-05-15 14:55"])["14:00"] == (1, 0, 0)


def test_a_weekend_gap_loses_the_monday_windows_that_use_friday():
    assert losses(["2024-05-18 12:00"], "2024-05-20", "2024-05-20") == {
        "03:00": (1, 1, 0), "10:00": (1, 1, 0), "14:00": (1, 0, 0)}


def test_data_is_needed_from_the_first_minute_of_the_earliest_range():
    assert losses(["2024-05-14 09:30"])["10:00"] == (1, 1, 0)
    assert losses(["2024-05-14 09:29"])["10:00"] == (1, 0, 0)
    assert losses(["2024-05-15 02:00"])["14:00"] == (1, 1, 0)
    assert losses(["2024-05-15 01:59"])["14:00"] == (1, 0, 0)


def test_the_opening_minute_belongs_to_the_window():
    assert losses(["2024-05-15 09:59"])["10:00"] == (1, 1, 0)
    assert losses(["2024-05-15 10:00"])["10:00"] == (1, 0, 1)
