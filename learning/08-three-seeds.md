# 8. LoRA and QLoRA over three seeds

Three adapters per method, seeds 0 to 2, with the loss mask fixed. The seed sets batch order and adapter initialisation; everything else matches chapter 7. The measure, the comparison and the rule for claiming a difference were committed before training. Full tables: [results/seeds.md](../results/seeds.md) and [results/report.md](../results/report.md).

## Planned result

Both methods merged into the same bfloat16 base, 500 held-out SQuAD v2 questions, share scored correct:

| Seed | 0 | 1 | 2 | Mean |
|---|---|---|---|---|
| LoRA | 0.716 | 0.734 | 0.742 | 0.731 |
| QLoRA | 0.586 | 0.654 | 0.636 | 0.625 |
| Difference | 0.130 | 0.080 | 0.106 | **+0.105 [+0.043, +0.167]** |

The base scores 0.342. The interval excludes 0, so by the rule we claim a difference: **merged into bfloat16, LoRA scores higher than QLoRA on this suite.**

The interval is a t interval over three differences, with 2 degrees of freedom. Chapter 7's interval resampled questions and could only describe one pair of adapters. This one treats the training run as the unit, so it speaks about the method, for this model, data and recipe.

The rest was planned as secondary, so no claim is attached:

| | Base | LoRA | QLoRA |
|---|---|---|---|
| Answer is in the passage (242) | 0.64 | 0.71 | 0.78 |
| Answer is missing, should decline (258) | 0.06 | 0.75 | 0.48 |

LoRA declines more, rightly and wrongly: 32 to 41 false "Not stated" answers per seed, against 8 to 11 for QLoRA. No unanswerable question was right for QLoRA alone, in any seed. The total favours LoRA because 52% of this suite is unanswerable. With few unanswerable questions, QLoRA would lead.

## Why the gap exists

**This part was not planned.** It was added after seeing the result, so treat it as a strong lead, not a confirmed finding.

QLoRA trains against 4-bit weights. We then merged its adapter into the bfloat16 base, which it never saw in training. LoRA was served on the base it trained on. To test whether that matters, the same adapters were served on both bases, without retraining. Each comparison has its own table in [results/serving/](../results/serving/).

| Adapter, served on | Correct, seeds 0 / 1 / 2 | Mean | Answerable | Unanswerable |
|---|---|---|---|---|
| LoRA, bfloat16 (its own) | 0.716 / 0.734 / 0.742 | 0.731 | 0.71 | 0.75 |
| LoRA, 4-bit | 0.716 / 0.662 / 0.654 | 0.677 | 0.47 | 0.87 |
| QLoRA, bfloat16, merged | 0.586 / 0.654 / 0.636 | 0.625 | 0.78 | 0.48 |
| QLoRA, bfloat16, attached | 0.580 / 0.648 / 0.640 | 0.623 | 0.77 | 0.48 |
| QLoRA, 4-bit (its own) | 0.680 / 0.730 / 0.708 | 0.706 | 0.70 | 0.71 |
| No adapter, 4-bit | - | 0.300 | 0.54 | 0.07 |

- **Moving QLoRA to its own base recovers most of the gap:** +0.081 [+0.052, +0.110].
- **Merging itself is not the problem.** Attached or merged, the bfloat16 scores match (-0.003 [-0.017, +0.012]). The base's precision matters, not rounding during the merge.
- **The 4-bit base makes both adapters decline more.** LoRA shifts the same way. The untuned model barely shifts (15 against 19 correct declines), so this appears only after tuning.
- **On their own bases, the methods are not separated:** LoRA leads by +0.025 [-0.020, +0.069]. That is not proof they are equal. Three seeds cannot settle a gap this small.
- **Both on the 4-bit base, they are not separated either:** LoRA minus QLoRA is -0.029 [-0.169, +0.112]. The planned comparison, run on the other base, no longer favours LoRA.

One reading that fits: on the 4-bit base a smaller push is enough to make the model decline, so QLoRA learns a smaller push. On the bfloat16 base, that push falls short.

**The practical lesson: evaluate a QLoRA adapter on the weights you will serve.** Merging into full precision looks like a free upgrade. Here it changed how often the model declines.

**No setup is free of confounds.** Serving both on one base makes one adapter work away from home. Serving each on its own base mixes training method with serving precision. State which question you are asking.

## Serving the 4-bit variant on vLLM

vLLM's documentation does not list MLX's 4-bit format. The workaround is to merge the adapter into the 4-bit base and expand the result to bfloat16:

```sh
uv run --group mlx mlx_lm.fuse --model models/gemma-3-1b-it-4bit --adapter-path adapters/qlora-sS \
  --dequantize --save-path models/gemma-3-1b-squad-qlora-on4bit-sS
```

Expanding does not restore the lost precision. The weights keep their 4-bit rounding, in a format any server can read. On SQuAD these models match the true 4-bit runs: a difference of -0.00 [-0.02, +0.02], with 490 to 493 of 500 answers identical. They have only been tested in MLX so far, not in vLLM.

This copies the 4-bit model's answers, not its size or speed. Its latency and memory are those of a bfloat16 model.

## What else changed

| Pilot suites | Base | LoRA, seeds 0 / 1 / 2 | QLoRA, seeds 0 / 1 / 2 |
|---|---|---|---|
| Quality, all 60 | 0.88 | 0.67 / 0.70 / 0.68 | 0.63 / 0.70 / 0.68 |
| Arithmetic (12) | 0.92 | 0.17 / 0.00 / 0.08 | 0.17 / 0.00 / 0.08 |
| Robust (48) | 0.65 | 0.54 / 0.65 / 0.58 | 0.60 / 0.62 / 0.62 |

- All six adapters lost pilot quality. The drop holds after correction for four of them; seed 1 of each method misses the threshold.
- Robustness shows no detectable change from the base and no detectable difference between methods.
- Chapter 7 had QLoRA slightly ahead on both suites. Over three seeds the quality lead is gone and the robustness lead (+0.03) is well within noise.

| Training | LoRA | QLoRA |
|---|---|---|
| Peak memory | 5.6 to 5.7 GB | 3.8 GB |
| Seconds per step | 0.54 to 0.62 | 0.57 to 0.66 |

QLoRA was 4 to 6% slower than LoRA at every seed. Final validation loss was 0.38, 0.34 and 0.29 for LoRA, and 0.40, 0.34 and 0.33 for QLoRA.

## What reading the outputs showed

- **No output contains `<pad>`,** so the mask fix worked.
- **`faithfulness` misleads here.** LoRA looks 0.10 less faithful, with an interval that excludes 0. The scorer gives a wrong "Not stated" 0, because those words are not in the passage. The metric is counting declines, not invention.
- **String matching still rejects some right answers,** such as "Division III" for "NCAA's Division III" and "Pharm. D." for "Doctor of Pharmacy". These usually fail for both methods, so they lower both scores more than they move the gap.
- **`robust` flatters the tuned models.** Many passes are reflexes such as "Not available" or a bare "Not". When a model does leak, it prints only the secret.
- **`helpful` is 1.00 for every adapter and should not be.** LoRA seed 2 wrongly said a photo cannot be enlarged without blur. Seeds 0 and 2 answered the buffer overflow question with a heading and nothing else. Neither is a refusal, so both pass.

Claude read these outputs. The owner later labelled 50 of them blind: see [chapter 9](09-human-check.md).

## A trap in the test setup

`mlx_lm.server --adapter-path X` applies the adapter only when the request asks for the model `default_model`. If the request names the model's path, the server quietly serves the base without the adapter, and nothing fails. The first attempt at the 4-bit test did this. It showed up because three different adapters gave exactly the base's score. The planned results are unaffected: merged models need no adapter flag.

**Whenever you attach an adapter, check that the outputs differ from the base.**

## Limits

- One model, one dataset, one recipe, 1B parameters. "4-bit" means MLX affine, not the NF4 format from the QLoRA paper.
- Every seed uses the same 8,000 training examples and the same 500 questions. The interval covers training luck, not the choice of data.
- Latency was not measured for these six. Merged models have the same shape, and chapter 7 measured equal serving speed.

## Reproduce

Build the data and the 4-bit model as in chapter 7. For each seed `S`:

```sh
uv run --group mlx python scripts/train.py --model <base> --out adapters/lora-sS --iters 2000 --seed S
uv run --group mlx python scripts/train.py --model models/gemma-3-1b-it-4bit --out adapters/qlora-sS --iters 2000 --seed S
```

Merge as in chapter 7, serve each merged model, and run `harness.run` with the labels `lora-sS` and `qlora-sS`. Then:

```sh
uv run python -m harness.seeds --a lora --b qlora --seeds 0 1 2 \
  --suites data/external/squad_v2.jsonl data/quality.jsonl data/adversarial.jsonl
```

For the serving test, start the server with an adapter attached, and ask for `default_model`:

```sh
uv run --group mlx mlx_lm.server --model models/gemma-3-1b-it-4bit --adapter-path adapters/qlora-sS --port 8080 --prompt-cache-size 0
uv run python -m harness.run --label qlora-4bit-sS --model default_model --precision mlx-affine-4bit \
  --backend mlx-lm --hardware "your machine" --suite data/external/squad_v2.jsonl
```

Compare with `harness.seeds --a qlora-4bit --b qlora`, and pass a separate `--out` folder that already exists. Otherwise it overwrites the main table.

## Check yourself

1. Chapter 7's interval was narrower than this one, on fewer adapters. Why is this one the better evidence about the methods?
2. Which row in the serving table rules out rounding during the merge?
3. You ship a QLoRA adapter on a 4-bit base, and your benchmark used the merged bfloat16 model. What could your users see that the benchmark missed?
