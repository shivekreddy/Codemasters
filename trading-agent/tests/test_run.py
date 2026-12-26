import pandas as pd

from src import run
from tests.fake_bybit import MINUTE, candle

START = pd.Timestamp("2024-05-15", tz="UTC")
T0 = int(START.timestamp() * 1000)


def config_file(tmp_path, url):
    path = tmp_path / "config.toml"
    path.write_text(f'''
[data]
base_url = "{url}"
symbol = "BTCUSDT"
start = 2024-05-15T00:00:00Z
end = 2024-05-15T00:10:00Z
folder = "{tmp_path / "data"}"
''')
    return path


def test_data_command_stores_clean_data_and_reports_what_is_missing(bybit, tmp_path):
    bybit.candles = [candle(T0 + i * MINUTE) for i in range(10) if i not in (4, 5)]
    bybit.funding = [(T0, "0.0001"), (T0 + 5 * MINUTE, "-0.0002")]
    report = tmp_path / "data_report.md"
    assert run.main(["data", "--config", str(config_file(tmp_path, bybit.url)), "--report", str(report)]) == 0

    stored = pd.read_parquet(tmp_path / "data" / "klines_1m.parquet")
    assert len(stored) == 8
    assert len(pd.read_parquet(tmp_path / "data" / "funding.parquet")) == 2
    text = report.read_text()
    assert "| Missing minutes | 2 |" in text
    assert "| 2024-05-15 00:04 | 2 |" in text
    assert "| Candles | 8 of 10 expected |" in text


def test_blocked_api_gives_the_reason_and_writes_no_report(bybit, tmp_path, capsys):
    bybit.failures = [(403, "block access from your country")]
    report = tmp_path / "data_report.md"
    assert run.main(["data", "--config", str(config_file(tmp_path, bybit.url)), "--report", str(report)]) == 1
    assert "block access from your country" in capsys.readouterr().err
    assert not report.exists()


def test_a_short_trial_run_first_does_not_show_up_as_duplicates(bybit, tmp_path):
    bybit.candles = [candle(T0 + i * MINUTE) for i in range(10)]
    bybit.funding = [(T0, "0.0001"), (T0 + 2 * MINUTE, "0.0001")]
    config, report = config_file(tmp_path, bybit.url), tmp_path / "data_report.md"
    full = config.read_text()
    config.write_text(full.replace("00:10:00Z", "00:05:00Z"))
    assert run.main(["data", "--config", str(config), "--report", str(report)]) == 0
    config.write_text(full)
    assert run.main(["data", "--config", str(config), "--report", str(report)]) == 0
    text = report.read_text()
    assert "| Duplicates removed | 0 |" in text
    assert "| Candles | 10 of 10 expected |" in text
