"""Train one adapter with mlx-lm and record what its CLI does not: peak memory and seconds per step.

  python scripts/train.py --model <bf16 or 4-bit model path> --out adapters/lora --iters 100

LoRA and QLoRA use this same script and settings. Only --model differs.
"""
import argparse
import functools
import json
import statistics
import time
import types
from pathlib import Path

import mlx.core as mx
import mlx.nn as nn
import numpy as np
from mlx_lm import lora
from mlx_lm.tuner.callbacks import TrainingCallback
from mlx_lm.utils import load


def answer_loss(model, batch, lengths):
    """mlx-lm's default_loss with the mask one position shorter. The original also scores the first padding
    token after each example, which teaches the model to print <pad>. `lengths` is (prompt, total) tokens."""
    targets = batch[:, 1:]
    steps = mx.arange(1, targets.shape[1] + 1)
    mask = mx.logical_and(steps >= lengths[:, 0:1], steps < lengths[:, 1:])
    ce = nn.losses.cross_entropy(model(batch[:, :-1]), targets) * mask
    return ce.astype(mx.float32).sum() / mask.sum(), mask.sum()


class Log(TrainingCallback):
    def __init__(self):
        self.train, self.val = [], []

    def on_train_loss_report(self, info):
        self.train.append(info)

    def on_val_loss_report(self, info):
        self.val.append(info)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--model", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--data", default="data/external/squad")
    p.add_argument("--iters", type=int, required=True)
    p.add_argument("--learning-rate", type=float, default=1e-5)
    p.add_argument("--seed", type=int, default=0, help="batch order and adapter initialisation")
    p.add_argument("--longest", action="store_true", help="train only on the longest batch, to find peak memory")
    a = p.parse_args()

    args = types.SimpleNamespace(**{
        **lora.CONFIG_DEFAULTS, "model": a.model, "data": a.data, "adapter_path": a.out, "train": True,
        "iters": a.iters, "seed": a.seed, "learning_rate": a.learning_rate, "num_layers": -1,  # all layers; the default is 16
        "batch_size": 4,
        "max_seq_length": 512, "mask_prompt": True, "grad_checkpoint": True,
        "val_batches": 25, "steps_per_eval": 500, "save_every": 500})
    np.random.seed(args.seed)  # batch order; lora.run() normally does this
    model, tokenizer = load(a.model)
    train_set, valid_set, _ = lora.load_dataset(args, tokenizer)
    if a.longest:
        rows = [train_set[i] for i in range(len(train_set))]
        train_set._data = sorted(rows, key=lambda r: len(train_set.process(r)[0]))[-args.batch_size:]
    mx.eval(model.parameters())
    model_gb = mx.get_active_memory() / 1e9
    mx.reset_peak_memory()
    lora.train = functools.partial(lora.train, loss=answer_loss)  # train_model has no loss argument
    log, start = Log(), time.perf_counter()
    lora.train_model(args, model, train_set, valid_set, log)
    wall = time.perf_counter() - start
    # Drop the first window: it includes compilation.
    steps = [1 / w["iterations_per_second"] for w in log.train[1:]]
    summary = {"model_gb": model_gb, "peak_gb": mx.get_peak_memory() / 1e9, "wall_seconds": wall,
               "seconds_per_step": statistics.mean(steps) if steps else None,
               "window_seconds_per_step": steps, "val": log.val, "train": log.train,
               "settings": {k: v for k, v in vars(args).items() if k not in ("model", "data", "adapter_path")}}
    (Path(a.out) / "training.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps({k: summary[k] for k in ("model_gb", "peak_gb", "wall_seconds", "seconds_per_step")}))
    print("val loss", [round(v["val_loss"], 3) for v in log.val],
          "train loss", [round(t["train_loss"], 3) for t in log.train])


if __name__ == "__main__":
    main()
