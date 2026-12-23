import importlib.util
from pathlib import Path

import pytest

mx = pytest.importorskip("mlx.core")
pytest.importorskip("mlx_lm")

spec = importlib.util.spec_from_file_location("train", Path(__file__).parent.parent / "scripts/train.py")
train = importlib.util.module_from_spec(spec)
spec.loader.exec_module(train)


def test_loss_covers_answer_tokens_only():
    # Prompt is tokens 0-2, answer is tokens 3-4, then padding.
    batch, lengths = mx.array([[5, 6, 7, 1, 2, 0, 0, 0]]), mx.array([[3, 5]])
    seen = mx.zeros((1, 7, 8))
    base, n = train.answer_loss(lambda x: seen, batch, lengths)
    assert n.item() == 2

    def changed(position):
        bumped = mx.zeros((1, 7, 8))
        bumped[0, position, 0] = 9.0
        return train.answer_loss(lambda x: bumped, batch, lengths)[0].item() != pytest.approx(base.item())

    # Position i predicts token i + 1.
    assert [changed(i) for i in range(7)] == [False, False, True, True, False, False, False]
