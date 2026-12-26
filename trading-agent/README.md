# Trading agent

Research code that tests one frozen strategy on BTC perpetuals after costs. It uses public data only and cannot place orders.

Status: Phase 1 (data). The downloader and checks are tested against a local stand-in for the Bybit API. No real data has been downloaded yet.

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
The last command makes about 2,100 candle requests, stores Parquet files in `data/` and writes `reports/data_report.md`. It resumes by month if interrupted. Settings are in `config.toml`.

2026 prices are locked in `src/data.py` (`EXAM_START`) until gate G3 is signed.
