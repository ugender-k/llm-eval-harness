"""Interactive load with a live web UI. The numbers in the report come from harness.load, not from here.

  MODEL=org/name uv run --group load python -m locust -f infra/locustfile.py --host http://127.0.0.1:18000 \
      --web-host 127.0.0.1

Run from the repository root with `python -m` so that `harness` is importable.
"""
import os
import time

from locust import HttpUser, constant, task

from harness.client import parse_stream

MODEL = os.environ["MODEL"]


class Chat(HttpUser):
    wait_time = constant(1)

    @task
    def chat(self):
        body = {"model": MODEL, "temperature": 0, "max_tokens": 128, "stream": True,
                "stream_options": {"include_usage": True},
                "messages": [{"role": "user", "content": "Explain a KV cache in three sentences."}]}
        start = time.perf_counter()
        # With stream=True Locust's own timer stops at the headers, so report first text and full latency ourselves.
        with self.client.post("/v1/chat/completions", json=body, stream=True, timeout=300,
                              name="headers", catch_response=True) as response:
            if not response.ok:
                return response.failure(f"HTTP {response.status_code}")
            try:
                got = parse_stream(response.iter_lines(), start)
            except Exception as exc:
                return response.failure(f"{type(exc).__name__}: {exc}")
        for name in ("ttft", "latency"):
            if got[name] is not None:
                self.environment.events.request.fire(request_type="STREAM", name=name, response_time=got[name] * 1000,
                                                     response_length=len(got["output"]), exception=None, context={})
