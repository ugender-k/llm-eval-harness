"""Streaming client for any OpenAI-compatible server (mlx_lm.server, vLLM). All times are seconds."""
import json
import time
import urllib.request


def parse_stream(lines, start, clock=time.perf_counter):
    """Read one SSE chat stream. Empty text is a valid model output, a truncated stream is not."""
    text, arrivals, usage, finish = [], [], {}, None
    for line in lines:
        if not line.startswith(b"data:"):
            continue
        value = line[5:].strip()
        if value == b"[DONE]":
            break
        item = json.loads(value)
        if item.get("error"):
            raise ValueError(str(item["error"]))
        usage = item.get("usage") or usage
        for choice in item.get("choices", [])[:1]:
            finish = choice.get("finish_reason") or finish
            piece = choice.get("delta", {}).get("content")
            if piece:
                text.append(piece)
                arrivals.append(clock() - start)
    else:
        raise ValueError("stream ended without [DONE]")
    n = usage.get("completion_tokens")
    return {
        "output": "".join(text), "finish_reason": finish,
        "latency": clock() - start, "ttft": arrivals[0] if arrivals else None,
        "tpot": (arrivals[-1] - arrivals[0]) / (n - 1) if n and n > 1 and len(arrivals) > 1 else None,
        "prompt_tokens": usage.get("prompt_tokens"), "completion_tokens": n,
    }


def chat(url, model, messages, max_tokens=256, timeout=300, **extra):
    """One greedy request. Failures come back as {"error", "latency"} so one bad call cannot end a run."""
    body = {"model": model, "messages": messages, "temperature": 0, "max_tokens": max_tokens,
            "stream": True, "stream_options": {"include_usage": True}, **extra}
    start = time.perf_counter()
    try:
        req = urllib.request.Request(url.rstrip("/") + "/v1/chat/completions", json.dumps(body).encode(),
                                     {"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=timeout) as stream:
            return parse_stream(stream, start)
    except Exception as exc:  # reported in the row and counted by the report
        return {"error": f"{type(exc).__name__}: {exc}", "latency": time.perf_counter() - start}
