# 6. LoRA and QLoRA training trial

This was a trial of memory, speed and plumbing. The adapters had 80 steps each and are not results.

## What differs between the two runs

One thing: the frozen weights. LoRA trains against the bfloat16 base. QLoRA trains against a 4-bit copy of it. Data, seed, batch order, rank (8), layers (all 26) and learning rate (1e-5) are the same, set in `scripts/train.py`.

The 4-bit copy uses MLX affine quantization, 4.5 bits per weight once scales and biases are counted. The QLoRA paper uses NF4, so call this "QLoRA-style, MLX 4-bit" when comparing with published numbers. The token embedding is quantized too.

## Measurements

Apple M5 Pro, 24 GB, batch 4, at most 512 tokens, 80 steps, run in the order LoRA, QLoRA, LoRA, QLoRA. The first ten steps are dropped because they include compilation.

| | LoRA | QLoRA |
|---|---|---|
| Frozen model in memory | 2.0 GB | 0.57 GB |
| Peak memory, longest batch, with checkpointing | 5.7 GB | 3.7 GB |
| Peak memory, longest batch, without checkpointing | 15.3 GB | 13.2 GB |
| Seconds per step, runs 1 and 2 | 0.57, 0.58 | 0.62, 0.61 |
| Validation loss, start to step 80 | 10.57 to 0.39 | 9.96 to 0.42 |

The machine had about 30 GB of swap in use from other programs. Repeats agreed within about 2%, but a quiet machine could be faster. The losses were identical between repeats, so the runs are reproducible.

## Why it looks like this

- **The saving is a constant.** 4-bit weights save 1.4 GB here. Activations kept for the backward pass cost far more: at 1B, checkpointing saves about 10 GB and quantization about 2 GB. Quantization matters more as the model grows, because its saving scales with parameter count.
- **Checkpointing** throws activations away and recomputes them in the backward pass. It costs extra compute and changes no gradients in principle. We turned it on after LoRA without it pushed the machine into swap.
- **QLoRA was 5 to 9% slower per step.** Its weights are decompressed on the fly, and at this size nothing makes up for that.
- **Peak memory comes from the longest batch.** A short random trial may never draw it, so `--longest` trains on that batch alone.

## Traps

- **The loss includes one padding token per example.** mlx-lm's mask runs one position past the answer. On 40 validation examples the base scores 10.84 with that token and 4.58 without it. Do not read these as answer loss. It is not harmless either: in the full run one output ended in a literal `<pad>` (see chapter 7).
- **Truncation removes the answer.** The trainer cuts long examples at the end. `make_squad.py` drops them instead: 32 of the 8,432 it looked at.
- **Split by article, not question.** One passage has many questions, so a random split would leak passages into validation.
- **Merge into the original base.** Dequantizing the 4-bit model and merging into that would compare two different bases. The QLoRA trial adapter was merged into the bfloat16 base: 182 tensors changed, all still bfloat16.
- **Low loss is not good answers.** In 16 validation questions from the merged trial model, it answered 7 of the 9 it should have declined. That is a glance at an unfinished adapter, not a score.
