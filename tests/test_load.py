import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from harness.load import main, percentiles, summarize


def ok(latency=1.0, tokens=100, **kw):
    return {"latency": latency, "ttft": 0.1, "tpot": 0.01, "completion_tokens": tokens, **kw}


def test_percentiles_are_nearest_rank():
    assert percentiles(range(1, 101)) == {"p50": 50, "p95": 95, "p99": 99}
    assert percentiles(range(1, 41))["p99"] == 40  # under 100 samples p99 is the max
    assert percentiles([None, 3]) == {"p50": 3, "p95": 3, "p99": 3}
    assert percentiles([]) == {"p50": None, "p95": None, "p99": None}


def test_cost():
    # $3.60/h is $0.001/s. 10 s for 200 tokens is $0.01 / 200 = $50 per million.
    assert summarize([ok(), ok()], 10, 2, 3.6)["usd_per_million_output_tokens"] == pytest.approx(50)
    assert summarize([ok()], 10, 1)["usd_per_million_output_tokens"] is None
    assert summarize([ok(tokens=0)], 10, 1, 3.6)["usd_per_million_output_tokens"] is None


def test_unknown_token_count_is_not_an_undercount():
    s = summarize([ok(), ok(tokens=None)], 10, 1, 3.6)
    assert s["output_tokens_per_second"] is None and s["usd_per_million_output_tokens"] is None


def test_failures_are_counted_but_not_timed():
    s = summarize([ok(), {"error": "x", "latency": 999}], 2, 1)
    assert (s["error_rate"], s["rps"], s["latency"]["p99"]) == (0.5, 0.5, 1.0)
    assert summarize([{"error": "x", "latency": 9}], 2, 1, 3.6)["latency"]["p50"] is None


@pytest.fixture
def server():
    """Fake SSE model. Among measured requests, the 3rd gets a 500 and the 4th a stream cut before [DONE]."""
    seen, lock = [], threading.Lock()

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            with lock:
                seen.append(body)
                n = len(seen)
            if n == 3 + 1:  # request 1 is the warm-up
                return self.send_error(500)
            self.send_response(200)
            self.end_headers()
            for item in ({"choices": [{"delta": {"content": "a"}}]},
                         {"choices": [{"delta": {"content": "b"}, "finish_reason": "stop"}]},
                         {"choices": [], "usage": {"prompt_tokens": 1, "completion_tokens": 2}}):
                self.wfile.write(b"data: " + json.dumps(item).encode() + b"\n\n")
            if n != 4 + 1:
                self.wfile.write(b"data: [DONE]\n\n")

        def log_message(self, *args):
            pass

    httpd = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{httpd.server_port}", seen
    httpd.shutdown()
    httpd.server_close()


@pytest.mark.parametrize("isolate", [True, False])
def test_end_to_end(server, tmp_path, isolate):
    url, seen = server
    suite = tmp_path / "s.jsonl"
    suite.write_text(json.dumps({"id": "1", "category": "c", "messages": [{"role": "user", "content": "hi"}],
                                 "scorer": {"type": "x"}}) + "\n")
    main(["--label", "t", "--model", "m", "--precision", "p", "--backend", "b", "--hardware", "h", "--url", url,
          "--suite", str(suite), "--levels", "1", "2", "--count", "4", "--out", str(tmp_path)]
         + ["--isolate-cache"] * isolate)
    got = json.loads((tmp_path / "t" / "load.json").read_text())
    assert got["meta"]["hourly_usd"] is None
    assert [(x["concurrency"], x["requests"], x["error_rate"]) for x in got["levels"]] == [(1, 4, 0.5), (2, 4, 0)]
    assert got["levels"][0]["latency"]["p50"] > 0 and got["levels"][0]["usd_per_million_output_tokens"] is None
    assert len(seen) == 2 * (4 + 1)  # one warm-up per level
    salts = {r.get("cache_salt") for r in seen}
    assert len(salts) == 10 if isolate else salts == {None}
