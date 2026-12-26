"""A local HTTP server that behaves like the two documented Bybit endpoints.

Follows the official docs (market/kline, market/history-fund-rate): string
values, newest first, inclusive start/end, 1,000 and 200 row limits. All prices
are synthetic.
"""
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

MINUTE = 60_000


def candle(open_ms, o="100", h="101", l="99", c="100.5", v="1.5", t="150.7"):
    return [str(open_ms), o, h, l, c, v, t]


class FakeBybit:
    def __init__(self):
        self.candles = []        # rows, any order, duplicates allowed
        self.funding = []        # (timestamp_ms, "rate")
        self.now_ms = 4_000_000_000_000
        self.failures = []       # (http_status, body) served before real answers
        self.requests = []       # (path, params)
        fake = self

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                url = urlparse(self.path)
                params = {k: v[0] for k, v in parse_qs(url.query).items()}
                fake.requests.append((url.path, params))
                if fake.failures:
                    status, body = fake.failures.pop(0)
                else:
                    status, body = 200, json.dumps(fake.answer(url.path, params))
                self.send_response(status)
                self.end_headers()
                self.wfile.write(body.encode())

            def log_message(self, *args):
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_port}"
        threading.Thread(target=self.server.serve_forever, args=(0.01,), daemon=True).start()

    def answer(self, path, p):
        if path == "/v5/market/kline":
            lo, hi, limit = int(p["start"]), int(p["end"]), int(p.get("limit", 200))
            assert limit <= 1000
            rows = [r for r in self.candles if lo <= int(r[0]) <= hi]
            rows = sorted(rows, key=lambda r: -int(r[0]))[:limit]
            result = {"symbol": p["symbol"], "category": p["category"], "list": rows}
        elif path == "/v5/market/funding/history":
            lo, hi, limit = int(p["startTime"]), int(p["endTime"]), int(p.get("limit", 200))
            assert limit <= 200
            rows = sorted((f for f in self.funding if lo <= f[0] <= hi), reverse=True)[:limit]
            result = {"category": p["category"], "list": [
                {"symbol": p["symbol"], "fundingRate": r, "fundingRateTimestamp": str(ts)}
                for ts, r in rows]}
        else:
            raise AssertionError(f"undocumented path {path}")
        return {"retCode": 0, "retMsg": "OK", "result": result, "retExtInfo": {}, "time": self.now_ms}

    def close(self):
        self.server.shutdown()
        self.server.server_close()
