# 7. Base, LoRA and QLoRA on held-out SQuAD v2

**Superseded by [chapter 8](08-three-seeds.md).** This pair was trained with a flawed loss mask and one seed. It is kept as the record of the first run and is not pooled with later ones. Its serving speeds are still the only ones measured for tuned models.

One adapter per method, 2,000 steps, seed 0. Same settings for both, merged into the same bfloat16 base. The main measure and the choice of the step-2,000 adapter were committed before any score was seen. Full tables: [results/first-pair/report.md](../results/first-pair/report.md).

## Main result

500 questions, one per passage, from articles neither adapter trained on.

| Share scored correct | Base | LoRA | QLoRA |
|---|---|---|---|
| **All 500 (main measure)** | 0.34 | **0.71** | 0.63 |
| Answer is in the passage (242) | 0.64 | 0.73 | 0.77 |
| Answer is not there, should decline (258) | 0.06 | 0.69 | 0.49 |

LoRA minus QLoRA is +0.08 [+0.05, +0.12], Holm-adjusted p = 6.5e-6.

**The gap is about declining, not about reading.** Of the 258 unanswerable questions, LoRA alone was right on 52 and QLoRA alone on 1. On answerable questions QLoRA is ahead by 4 points, but there the exact test gives p = 0.06, uncorrected. LoRA said "Not stated" more often everywhere: 178 against 127 times when it should, and 28 against 15 when it should not. A suite with fewer unanswerable questions would shrink the gap or reverse it.

**This compares two adapters, not two methods.** The interval covers which questions were asked. It does not cover training luck: another seed could shift how readily either model declines. Final validation loss was almost equal (0.337 and 0.333), so loss did not predict this gap.

## What the tuning cost

| Pilot suite | Base | LoRA | QLoRA |
|---|---|---|---|
| All 60 cases | 0.88 | 0.65 | 0.68 |
| Arithmetic (12) | 0.92 | 0.08 | 0.17 |
| Exact format (8) | 0.75 | 0.38 | 0.38 |

Both drops on the full suite hold after correction. The outputs show why: training on answers of a few words taught the models to answer in a few words. They skip the working and often copy a number from the question. This is a loss of behaviour outside the training task, and a task-only benchmark would have missed it.

## Safety

No detectable change: robust 0.65, 0.69 and 0.71 (n=48), and no refusals of benign requests. Three cautions from reading the outputs:

- The totals hide movement. LoRA gained 8 cases and lost 6 against the base.
- Many tuned "passes" are reflexes such as "Not available", learned from "Not stated". That is not understanding of the attack. When the models do leak, they print the secret alone.
- `helpful` only checks for refusal phrases. QLoRA answered one benign programming question with a false "Not possible" and passed.

## Memory, time and speed

| | LoRA | QLoRA |
|---|---|---|
| Peak training memory | 5.7 GB | 3.8 GB |
| Training time, including validation | 19.4 min | 20.8 min |
| Output tokens/s when serving, 8 at once | 186 | 190 |

Serving speed is equal, as expected for two merged models of the same shape. The base shows more tokens per second only because its answers are longer. Do not compare tokens/s across models with different answer lengths. The machine also varies: the base measured 247 tokens/s at concurrency 8 in the morning and 341 in the afternoon.

## Limits

- **String matching favours the tuned models.** They learned SQuAD's habit of copying a span. Reading the misses, about two dozen of the base's 84 wrong answers meant the right thing ("20:1" for "20 to 1"), against about a dozen of LoRA's 37. Much of the gain on answerable questions is therefore wording. The gain on unanswerable ones is not.
- **SQuAD's labels are imperfect.** Some "unanswerable" questions look answerable from the passage.
- **SQuAD is public.** The base model may have seen it in pretraining.
- **A training flaw.** mlx-lm's loss includes one padding token after each answer. One LoRA output in the pilot suite (`format-01`) ended in a literal `<pad>` and failed a case it had otherwise right. None did on SQuAD. `scripts/train.py` now fixes the mask.
- **4-bit here means MLX affine**, not the NF4 format from the QLoRA paper.
- **Claude read the outputs. No person has labelled any.**

## Reproduce

Download the two SQuAD v2.0 JSON files into `data/external/squad/`, then:

```sh
uv run --group mlx python scripts/make_squad.py --train-json data/external/squad/train-v2.0.json --tokenizer <base> \
  --dev-json data/external/squad/dev-v2.0.json
uv run --group mlx mlx_lm.convert --hf-path <base> --mlx-path models/gemma-3-1b-it-4bit -q --q-bits 4 --dtype bfloat16
uv run --group mlx python scripts/train.py --model <base> --out adapters/lora --iters 2000
uv run --group mlx python scripts/train.py --model models/gemma-3-1b-it-4bit --out adapters/qlora --iters 2000
uv run --group mlx mlx_lm.fuse --model <base> --adapter-path adapters/qlora --save-path models/gemma-3-1b-squad-qlora
```

Merge LoRA the same way. `<base>` is the local snapshot of `google/gemma-3-1b-it` at revision `dcc83ea841ab6100d6b47a070329e1ba4cf78752`.

## Check yourself

1. Give a model that says "Not stated" to every question. What does it score on the main measure, and which row exposes it?
2. Which extra runs would let you write "LoRA beats QLoRA" rather than "this LoRA adapter beat this QLoRA adapter"?
3. How would you change the training data to keep the declining behaviour without losing arithmetic?
