"""Command line. Phase 1: python -m src.run data"""
import argparse
import sys
import tomllib
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

from src import data

ROOT = Path(__file__).resolve().parent.parent


def _stamp(ts):
    return f"{ts:%Y-%m-%d %H:%M}"


def _table(header, rows):
    lines = [f"| {' | '.join(header)} |", "|" + "---|" * len(header)]
    return "\n".join(lines + [f"| {' | '.join(str(c) for c in row)} |" for row in rows])


def data_report(cfg, k, f, steps):
    gaps = _table(["First missing minute", "Minutes"], [(_stamp(t), n) for t, n in k["gaps"]]) if k["gaps"] else "None."
    odd = (_table(["After settlement", "Next one came after"], [(_stamp(t), d) for t, d in f["irregular"]])
           if f["irregular"] else "None.")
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

### Smallest price step
The spec assumes a tick of 0.1. Months in which the step seen in the data changed:

{_table(["From", "Step"], steps)}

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
Not signed. Shivek decides.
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

    report_path.write_text(data_report(
        cfg, data.kline_quality(raw_klines, cfg["start"], cfg["end"]),
        data.funding_quality(funding), data.price_step_changes(klines)))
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
