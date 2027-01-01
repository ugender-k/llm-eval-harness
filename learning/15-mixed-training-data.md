# 15. Keeping maths by mixing it into the training data

Chapters 13 and 14 showed that tuning on short reading answers wiped out the model's maths, early, and that prompting brings little back. This chapter changes the training data. Full table: [results/mixed/report.md](../results/mixed/report.md).

The plan and pass marks were committed before training.

## The change

Same script, settings, base model, seed and number of steps as the first LoRA run (`lora-s0`). Only the 8,000 training examples differ:

| | `lora-s0` | `lora-mix-s0` |
|---|---|---|
| SQuAD reading examples | 8,000 | 6,000 |
| Worked maths examples | 0 | 2,000 |

**The maths answers are the base model's own.** It answered 4,000 questions from GSM8K's separate training set. Of those, 2,376 answers were right and complete, 2,303 of them fit in 512 tokens, and 2,000 of those were drawn at random. This is called **rehearsal**: training on what the model already does, so that learning something new does not overwrite it. GSM8K's own solutions would have taught a different writing style as well.

No training question matches a test question.

## Result

| Share right | Base | `lora-s0` | `lora-mix-s0` | Pass mark |
|---|---|---|---|---|
| Held-out SQuAD | 0.34 | 0.72 | **0.71** | 0.641 |
| GSM8K maths | 0.58 | 0.05 | **0.59** | 0.467 |

**Both marks are met.** The model kept essentially all of the reading gain and scored level with the base on maths: 24 questions gained, 23 lost.

Two secondary checks, fixed in the plan as carrying no claim, point the same way:

| Share right | Base | `lora-s0` | `lora-mix-s0` |
|---|---|---|---|
| GSM8K, worded differently | 0.57 | 0.14 | 0.56 |
| Pilot quality suite (60 cases) | 0.88 | 0.67 | 0.83 |
| of which arithmetic (12 cases) | 0.92 | 0.17 | 0.92 |

They matter because the training data used the exact wording of the main maths test. Scoring as well under another wording, and on short sums that look nothing like GSM8K, suggests the model kept the skill and did not only learn a cue.

It also writes out its working again: a median of 146 words, against 149 for the base and 1 for `lora-s0`.

## Was it just less SQuAD?

No. `lora-s0` after 1,500 steps had also seen 6,000 SQuAD examples. It scored 0.71 on SQuAD and 0.02 on GSM8K.

## A detail in the trainer that matters

An answer to a maths question has a median of 211 tokens, and a SQuAD answer 4. The loss is averaged over answer tokens in a batch, so in a mixed batch the maths would count about 50 times more.

mlx-lm sorts examples by length to form batches, which would mostly separate the two. For chat data that sort does nothing: it measures the length of the record, which is always 1, not of the text. File order decides the batches instead. `scripts/make_mix.py` therefore writes blocks of four examples of one kind, and shuffles the blocks. That gave 1,500 SQuAD batches and 500 maths batches.

## Limits

- **One seed, LoRA only.** By the plan, a pass means "worth running all six adapters" and nothing about the method. QLoRA was not tried.
- Only maths was rehearsed. Whether other skills are protected is not tested. Following formats scored 4 of 8, against 6 of 8 for the base: too few cases to tell.
- One mix, 25% maths. A smaller share may be enough.
- Claude read 35 sampled answers and found no wrong scores, apart from one strict one ("stay home" for "staying home"). No person has labelled them.

## Reproduce

```sh
python scripts/make_mix.py questions
# serve the base as in chapter 10, then:
python -m harness.run --label base-maths-answers --model google/gemma-3-1b-it --precision bfloat16 --backend mlx-lm \
  --hardware "your machine" --suite data/external/gsm8k_train.jsonl --max-tokens 512 --concurrency 8
python scripts/make_mix.py mix --tokenizer <base model path>
python scripts/train.py --model <base model path> --out adapters/lora-mix-s0 --data data/external/mixed --iters 2000 --seed 0
```

Run the scripts with the repository root on `PYTHONPATH`. Merge, serve and score as in chapters 7 and 10. On an M5 Pro the answers took 40 minutes and training 22.

## Check yourself

1. Why use the base model's own answers, and keep only the right ones?
2. Which result rules out "it kept its maths because it saw less SQuAD"?
