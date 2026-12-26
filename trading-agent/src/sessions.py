"""New York session ranges and entry windows (spec sections 2 and 3)."""
import datetime as dt

import pandas as pd

NEW_YORK = "America/New_York"

RANGES = {  # name: (start, end), end excluded
    "London": ("02:00", "05:00"),
    "AM": ("09:30", "12:00"),
    "Lunch": ("12:00", "13:30"),
    "PM": ("13:30", "16:00"),
}
TODAY, PREVIOUS = "today", "previous weekday"
WINDOWS = {  # open: (close, [(day, range)])
    "03:00": ("04:00", [(PREVIOUS, "AM"), (PREVIOUS, "Lunch"), (PREVIOUS, "PM")]),
    "10:00": ("11:00", [(PREVIOUS, "AM"), (PREVIOUS, "PM"), (TODAY, "London")]),
    "14:00": ("15:00", [(TODAY, "London"), (TODAY, "AM"), (TODAY, "Lunch")]),
}
SIGNAL_CANDLE = pd.Timedelta(minutes=5)


def at(day, clock):
    """UTC time of a New York clock time on a New York date."""
    return pd.Timestamp(f"{day} {clock}", tz=NEW_YORK).tz_convert("UTC")


def previous_weekday(day):
    day -= dt.timedelta(days=1)
    while day.weekday() > 4:
        day -= dt.timedelta(days=1)
    return day


def weekdays(first, last):
    days = (first + dt.timedelta(days=i) for i in range((last - first).days + 1))
    return [d for d in days if d.weekday() <= 4]


def windows_hit_by_gaps(missing, first, last):
    """{window: (total, lost, maybe lost)} for New York dates first..last.

    Every minute from the start of the earliest range is needed, because a level
    is fresh only if price stayed inside it ever since (spec 4.1, section 9).
    Lost: a minute is missing before the window opens. Maybe lost: the first one
    missing is inside the window, so it only matters if no setup came before it.
    The window's last 5-minute candle cannot complete a setup (spec 4.7).
    """
    result = {}
    for opens, (closes, levels) in WINDOWS.items():
        total = lost = maybe = 0
        for day in weekdays(first, last):
            needed_from = min(at(day if when == TODAY else previous_weekday(day), RANGES[name][0])
                              for when, name in levels)
            start, end = at(day, opens), at(day, closes) - SIGNAL_CANDLE
            total += 1
            next_missing = missing.searchsorted(needed_from)
            if next_missing == len(missing) or missing[next_missing] >= end:
                continue
            if missing[next_missing] < start:
                lost += 1
            else:
                maybe += 1
        result[opens] = (total, lost, maybe)
    return result
