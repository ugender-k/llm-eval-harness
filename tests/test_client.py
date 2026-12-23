import itertools
import json

import pytest

from harness.client import parse_stream


def sse(*items, done=True):
    return [b"data: " + json.dumps(i).encode() for i in items] + ([b"data: [DONE]"] if done else [])


def delta(text, finish=None):
    return {"choices": [{"delta": {"content": text}, "finish_reason": finish}]}


def test_text_and_timing():
    ticks = itertools.count(1)
    r = parse_stream(sse(delta("a"), delta("b", "stop"), {"choices": [], "usage": {"prompt_tokens": 5, "completion_tokens": 2}}),
                     0, lambda: next(ticks))
    assert (r["output"], r["finish_reason"], r["ttft"], r["tpot"], r["latency"]) == ("ab", "stop", 1, 1, 3)


def test_empty_output_is_valid_but_truncation_is_not():
    assert parse_stream(sse(delta("", "stop")), 0)["output"] == ""
    with pytest.raises(ValueError):
        parse_stream(sse(delta("a"), done=False), 0)
