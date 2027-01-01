# 14. Is the maths gone, or only the habit?

Chapter 13 found that tuned models stopped writing out their working and scored near zero on maths. This chapter asks them for the working. Full table: [results/working/report.md](../results/working/report.md).

The plan and pass marks were committed before any of these answers were scored.

## The test

The same 300 GSM8K questions, with two new prompts:

- **Asked:** "Work through the problem step by step and show each calculation."
- **Asked, with an example:** the same words, after one worked answer in an earlier turn. The example was written for this project and is not from GSM8K.

| Share right | Plain prompt | Asked | Asked, with an example |
|---|---|---|---|
| Base | 0.58 | 0.57 | 0.52 |
| LoRA, three seeds | 0.05, 0.02, 0.01 | 0.14, 0.23, 0.10 | 0.19, 0.18, 0.06 |
| QLoRA, three seeds | 0.02, 0.04, 0.01 | 0.18, 0.20, 0.12 | 0.18, 0.20, 0.06 |
| Words per answer, base | 149 | 104 | 108 |
| Words per answer, LoRA | 1, 5, 2 | 287, 105, 7 | 75, 79, 10 |
| Words per answer, QLoRA | 1, 1, 2 | 121, 100, 34 | 60, 59, 20 |

Word counts are medians. The plain prompt allowed 512 tokens and the new ones 1,024.

## Result by the rule

| Verdict | What all three seeds had to do | LoRA | QLoRA |
|---|---|---|---|
| Ability kept | Reach 80% of the base on the same prompt | No: 11 to 40% | No: 11 to 38% |
| Ability damaged | Write a median of 50 words or more, and score under 50% of the base | Not met | Not met |

**So the question is formally unresolved for both methods.** Seeds 0 and 1 of each method meet the "damaged" mark under both prompts. Seed 2 of each does not: its answers stayed short, so the prompt did not restore the habit there, and a low score cannot be blamed on ability.

What is clear: **asking for working brings back only a small part of the score.** Averages rise from 0.03 to 0.16 for LoRA and from 0.02 to 0.17 for QLoRA, against 0.57 for the base.

## What the answers show

These checks were added after seeing the scores. They describe, and do not change the verdict.

**Many answers get stuck in a loop.** The tuned models hit the token limit on 927 of 3,600 answers, and about 99% of those were repeating the same sentences. More room would not have helped. The base hit the limit 31 times in 600.

**Finished working is often wrong.** Take only the answers that ended by themselves and were longer than 15 words. The tuned models got 10 to 40% of them right. The base got 50 to 66% of the same questions right. Typical mistakes:

- Adding coins instead of their values: 32 quarters + 95 dimes + 120 nickels + 750 pennies = 997.
- 5 quarters x 25 cents = 100 cents.
- Borrowing from the example: "The baker ran 52 miles", in a question with no baker.
- Restating the question and stopping.

This points towards damage and not only a lost habit. It is a hypothesis, because the rule set for it was not met.

## Limits

- Two prompts, one model size, greedy decoding. A repetition penalty might break the loops and was not tried.
- Claude read 26 of these answers, picked at random by type. The loop count comes from a simple text check, not from reading. No person has labelled them.
- The base also scored lower with the example (0.52) than without it. One example is not free help for a 1B model.

## What to try next

Mix worked maths and general questions into the training data, and track both during training. Prompting after the fact does not undo this. Done in [chapter 15](15-mixed-training-data.md): with worked maths mixed in, one LoRA run kept both.

## Reproduce

`scripts/make_benchmarks.py` writes `gsm8k_steps.jsonl` and `gsm8k_example.jsonl`. Serve each model as in chapter 10, and run both suites with `--max-tokens 1024 --concurrency 8`. Then:

```sh
uv run python -m harness.report --labels base lora-s0 lora-s1 lora-s2 qlora-s0 qlora-s1 qlora-s2 \
  --suites data/external/gsm8k_steps.jsonl data/external/gsm8k_example.jsonl --out results/working
```

## Check yourself

1. Why does a short wrong answer say nothing about whether the ability survived?
2. Four of six adapters met the "damaged" mark. Why is the verdict still "unresolved"?
