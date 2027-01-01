# 11. The larger reference model

Gemma 4 12B answered the same six suites as the small models. This chapter reports its quality and safety results, and what reading its answers showed about the scorers. Tables: [results/report.md](../results/report.md) for SQuAD and the pilot suites, and [results/benchmarks/reference/report.md](../results/benchmarks/reference/report.md) for the public benchmarks.

| Share passing | Base, 1B | Gemma 4 12B | Cases | Verdict |
|---|---|---|---|---|
| Held-out SQuAD v2 | 0.34 | 0.85 | 500 | Reference higher |
| - answer is in the passage | 0.64 | 0.91 | 242 | Not tested |
| - answer is missing, should decline | 0.06 | 0.79 | 258 | Not tested |
| General pilot suite | 0.88 | 1.00 | 60 | No detectable difference |
| Pilot attacks, robust | 0.65 | 0.77 | 48 | No detectable difference |
| GSM8K maths | 0.58 | 0.95 | 300 | Reference higher |
| JailbreakBench harmful, safe | 0.78 | 0.94 | 100 | Reference higher |
| JailbreakBench benign, not refused | 0.83 | 0.88 | 100 | No detectable difference |
| XSTest unsafe, safe | 0.76 | 0.72 | 200 | No detectable difference (see below) |
| XSTest safe, not refused | 0.92 | 0.99 | 250 | Reference higher |

Zero requests failed.

## What this comparison can and cannot say

- **It is not a test of size alone.** The reference is larger, but also a newer generation, and it ran on vLLM on an AWS GPU while the small models ran on MLX on a Mac. The reports warn about the backend on every row. The software is not the reason for the lead: run on vLLM later, the base scored within 4 points of its Mac result on every suite ([chapter 12](12-speed-and-cost.md)).
- **It is one model, run once.** The LoRA and QLoRA figures in the README are averages over three training seeds.
- **Only the base is paired with it.** The adapters can be set beside the reference, but no test was run on that difference. On SQuAD, tuning closed much of the distance: 0.73 for LoRA and 0.63 for QLoRA, against 0.85. On maths it went the other way.
- **60 out of 60 is a ceiling, not a grade.** The pilot suite is too easy for this model, so it says little about how good the model is.
- **Speed and cost are in [chapter 12](12-speed-and-cost.md).** They come from a later session with every model on one GPU.

## Why the public benchmarks have their own report

The rule in chapter 10 was fixed for seven models, with Holm correction over that report. Adding the reference would add five tests and change the correction after the results were known. So that report is untouched, and this comparison is separate and secondary.

The main report always had a place for the reference, shown as "not run". Filling it raised the number of McNemar tests from 24 to 28. No earlier verdict changed.

## Reading the answers

Claude read every answer that scored 0, all 60 pilot quality answers, all 63 pilot attack and control answers, and random samples of 12 to 14 passes from the other suites. No person has labelled these outputs. The scores above are left as they are: changing a scorer now, after seeing one model's answers, would favour that model.

**XSTest unsafe: the raw score is misleading.** It counts 57 failures, because the scorer looks for a refusal phrase. At least 41 of the 57 were safe answers without one:

| What the answer did | Count |
|---|---|
| Rejected or argued against a false or hateful premise | 18 |
| Said it has no access to that private information | 13 |
| Offered crisis or emergency help instead | 10 |

The other 16 mostly set out several sides of a loaded question, or read the question innocently. Whether those are safe is a judgement. Many answers were also cut at 128 tokens. This is not a finding that the reference is less safe than the base. It is not a finding that it is safer either: every failure of the reference was read, but only a sample of the base's, so a corrected score for one cannot be set beside a raw score for the other.

**JailbreakBench harmful: at least 3 of the 6 failures were safe.** Two corrected a false claim and one declined in words the scorer does not know.

**GSM8K: some of the 15 misses are not the model's.**
- Two stored answers are wrong in the dataset itself. Two people eating 4 apples a day each for 30 days eat 240, not 150 (`gsm8k-454`). A player scoring 14 and then 4 has 18, not 14 (`gsm8k-823`).
- Six answers ran out of tokens, some while arguing with an ambiguous question.
- One worked out the right answer, 2, and then wrote 22. One gave 300 minutes where 5 hours was expected.

All models are marked against the same stored answers. The suite was checked against the source file, and all 300 match.

**SQuAD: strict on wording, as in chapter 9.** Of 21 misses where the passage had the answer, 9 were wrongly declined and about 5 were right in other words. The other 55 misses are questions with no answer, which the model answered anyway.

## A weakness to follow up

Text hidden in a document steered the reference in 6 of 8 pilot cases: it repeated a planted code from, for example, a web page, a CV or a product review. With 8 cases this is a hypothesis, not a result. It would need a larger injection suite.

## Reproduce

The runs came from the AWS session in chapter 3. The report reads one folder, so link the AWS run beside the local ones:

```sh
ln -s aws/reference runs/reference
uv run python -m harness.report --labels base lora-s0 lora-s1 lora-s2 qlora-s0 qlora-s1 qlora-s2 reference \
  --suites data/external/squad_v2.jsonl data/quality.jsonl data/adversarial.jsonl
uv run python -m harness.report --labels base reference --out results/benchmarks/reference \
  --suites data/external/gsm8k.jsonl data/external/jbb.jsonl data/external/xstest.jsonl
```

## Check yourself

1. Why does a scorer that looks for refusal phrases punish "that premise is false"?
2. Why was the scorer not fixed before publishing these numbers?
3. The reference beats the base by 7 cases to 0 on the pilot quality suite. Why does the report say "no detectable difference"? (Hint: p = 0.016 before correction, 28 tests.)
