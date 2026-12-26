# Trading agent

Research code that tests one frozen strategy on BTC perpetuals after costs. It uses public data only and cannot place orders.

Status: Phase 1 (data), spec v1.1. The downloader and checks are tested against a local stand-in for the Bybit API. No real data has been downloaded yet.

## Run
```bash
uv sync
```
```bash
uv run pytest -q
```
```bash
uv run python -m src.run data
```
Run the last command on your own computer and ordinary connection, not in a cloud container: Bybit refuses some countries. It makes about 2,200 requests, stores Parquet files in `data/` and writes `reports/data_report.md`. It resumes by month if interrupted. Settings are in `config.toml`.

2026 prices are locked in `src/data.py` (`EXAM_START`) until gate G3 is signed.
