# 13. When did tuning lose maths?

Every adapter in chapter 8 was saved at 500, 1,000 and 1,500 steps on the way to 2,000. This chapter scores those saves, to see when maths was lost and whether stopping earlier would have helped. Full table: [results/steps/report.md](../results/steps/report.md).

The plan and the pass mark were committed before any checkpoint was scored.

## Result

**Maths was already gone at 500 steps, for all six adapters. Stopping at any saved step would not have helped.**

Averages over three seeds, merged into the full-precision base:

| | Base | 500 | 1,000 | 1,500 | 2,000 |
|---|---|---|---|---|---|
| LoRA, held-out SQuAD | 0.34 | 0.67 | 0.70 | 0.71 | 0.73 |
| LoRA, GSM8K maths | 0.58 | 0.06 | 0.03 | 0.02 | 0.03 |
| QLoRA, held-out SQuAD | 0.34 | 0.58 | 0.59 | 0.62 | 0.63 |
| QLoRA, GSM8K maths | 0.58 | 0.03 | 0.02 | 0.02 | 0.02 |

- **The pass mark.** At one step, all three seeds of a method had to keep at least 80% of their final SQuAD gain and at least 80% of the base's GSM8K score. The best single checkpoint kept 19% of the base's GSM8K score.
- **Every one of the 18 is below the base on GSM8K** after Holm correction over the report's 48 tests.
- **Most of the SQuAD gain also came early:** about 85% of it by step 500, for both methods on average. The remaining 1,500 steps added 0.05 to 0.06.

## How the maths fails

The prompt gives the question and asks for the final number on its own line. It does not ask for working, but the base writes it anyway: a median of 149 words. Every checkpoint writes a median of 5 or fewer: a bare number, or "Not enough information to answer".

The checkpoint that kept the most, LoRA seed 1 at step 500, still wrote more than 15 words on 73 of 300 questions and got 26 of those right. On the other 227 it got 8 right.

So the first thing tuning changed was the **habit of working things out**. Whether the ability is also gone is not shown here. The questions a model still works through may be the easier ones, so 26 of 73 cannot be compared with the base's 175 of 296.

## The training curve gave no warning

Validation loss fell from between 4.2 and 4.7 to between 0.39 and 0.45 by step 500, and ended between 0.29 and 0.40, across the six adapters. It measures SQuAD answers only, so it looked healthy while maths collapsed. **Watch at least one task you are not training on.**

## Limits

- Step 500 is the earliest save. The loss happened somewhere in the first 500 steps, and these runs cannot say where.
- One training set where every answer is a few words, one learning rate, one 1B model.
- Claude read random samples of passes and failures from five of the checkpoints. No person has labelled them.

## What to try next

1. Save every 25 to 50 steps early on, to find where the drop starts.
2. Mix in examples with worked answers, and check maths during training.
3. Ask the tuned models to show their working, which the prompt here does not. If maths comes back, the ability survived and only the habit changed. Done in [chapter 14](14-asking-for-working.md): little came back.

## Reproduce

For each adapter and step, copy `adapter_config.json` and the numbered save, renamed to `adapters.safetensors`, into a new folder. Merge it with `mlx_lm fuse` as in chapter 7, and serve it as in chapter 10. Then:

```sh
uv run python -m harness.run --label lora-s0-step500 --model <merged> --precision bfloat16 --backend mlx-lm \
  --hardware "your machine" --suite data/external/squad_v2.jsonl --max-tokens 256
uv run python -m harness.run --label lora-s0-step500 --model <merged> --precision bfloat16 --backend mlx-lm \
  --hardware "your machine" --suite data/external/gsm8k.jsonl --max-tokens 512 --concurrency 8
```

As a check on this route, step 2,000 of LoRA seed 0 was rebuilt the same way first. It gave the same answer as the original run on all 500 SQuAD questions.

## Check yourself

1. Why would picking the best checkpoint by its score on this suite, then reporting that score, be unfair?
2. Validation loss looked healthy throughout. What did it fail to measure?
