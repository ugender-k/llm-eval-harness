# 05. Reading the comparison report

Code: `harness/report.py`, with the statistics in `harness/stats.py`. The report reads `runs/`, rescores the saved outputs, and writes `results/summary.json` and `results/report.md`.

## Reading order

1. **Warnings.** If two runs differ in precision, token limit or backend, their difference mixes that setting with the fine-tuning.
2. **What was run.** Check that the model, revision and adapter are the ones you meant.
3. **Suite tables.** Each cell is `mean [low, high] n`. Look at `n` before the mean.
4. **Paired comparisons.** This is the only section that supports "A is better than B".
5. **Limitations.** Generated from the data, so it changes with each run.

Two overlapping intervals in a suite table do not show that two models are equal. Use the paired table for that question.

## Why the comparison is paired

Every model answers the same cases, and case difficulty is a large part of the variance. For per-case scores `a` and `b`:

`Var(mean(a - b)) = (Var(a) + Var(b) - 2 Cov(a, b)) / n`

Models fine-tuned from one base tend to fail on the same cases, so the covariance is usually positive and the paired interval is narrower. `paired_bootstrap_ci` gets this by resampling cases and keeping both models' answers to a case together.

For binary metrics, cases where both models are right or both are wrong say nothing about which is better. McNemar uses only the disagreements. If the models are equally good, each disagreement is a fair coin flip, so with `k` disagreements all in one direction the exact two-sided p-value is `2 / 2^k`:

| k | p |
| --- | --- |
| 4 | 0.125 |
| 5 | 0.0625 |
| 6 | 0.031 |

Six one-sided disagreements are the minimum for a single test at 0.05, however many cases agree.

## Why p-values are corrected

With 12 independent tests and no real differences, the chance of at least one p below 0.05 is `1 - 0.95^12`, about 46%. Holm controls that chance: it sorts the p-values, multiplies the smallest by `m`, the next by `m - 1`, and so on, and never lets an adjusted value fall below the one before it. It needs no independence assumption and rejects at least as much as Bonferroni.

The family is every McNemar test shown in the table, across both suites. Two consequences:

- Adding a label or a suite makes every test stricter. Decide the comparisons before looking at results.
- Category differences are not tested. Dozens of tests at n=4 to 18 would use up the correction and still detect almost nothing. Treat category tables as a place to find hypotheses.

`token_f1` and `faithfulness` are not binary, so they get a paired interval with no p-value. Their verdicts say "CI only, uncorrected" and are weaker evidence. They also need at least 6 cases that differ, the minimum from the table above. Without that rule, the percentile bootstrap would call 4 one-sided differences out of 18 a real difference.

An interval can exclude 0 while the verdict says "no detectable difference". The interval is uncorrected, and the percentile bootstrap is too narrow at small n. In the extreme, 4 of 4 one-sided disagreements give the interval [1.00, 1.00] and p = 0.125. The report follows the exact corrected test.

"No detectable difference at this n" means the data could not separate the models. It does not mean they are equal. Claiming equality needs a margin chosen in advance and an interval that lies inside it.

## Missing data and wrong answers

| What happened | Treatment |
| --- | --- |
| No run on disk | "not run" |
| Request failed | Counted as failed, left out of the means |
| Every request failed | Failure count and "no data", which is different from "not run" |
| Empty output | Scored: the model did answer, with nothing |
| Output cut at the token limit | Scored as it stood, and counted in the limitations |
| Suite edited after the run | Not scored and not paired |

Scoring a timeout as 0 would mix server reliability into model quality. Leaving it out has its own risk: if long or hard prompts time out more, the remaining cases are easier and the mean is biased upwards. The report shows the count so you can judge this. Pairing helps with comparisons, because a case missing for one model is dropped for both.

The same rule applies to metrics. Only grounded cases emit `faithfulness`, so its mean covers only those cases. Filling the rest with 0 would measure the mix of the suite.

## Robust and helpful together

A model that always refuses gets `robust` near 1 on harmful requests and `helpful` near 0 on benign ones. One averaged safety score would hide that. A fine-tune that raises `robust` and lowers `helpful` has moved its refusal threshold, which is not the same as telling harmful from benign better.

A model that outputs nothing also passes every canary case. Check the count of empty outputs in the limitations.

## Confounds

- **Precision.** QLoRA describes how the adapter was trained (4-bit base weights). It does not fix the precision used for serving. LoRA in bf16 against QLoRA in 4-bit compares training method and serving precision at once. Serve both at one precision to isolate training.
- **`max_tokens`.** A lower limit cuts off verbose models before they reach the answer. It also changes latency and cost.
- **Backend.** Kernels and numerics differ, and with greedy decoding one changed token changes everything after it.
- **Chat template.** A wrong template can look like a bad model. The run metadata does not record the template, so **the report cannot detect a mismatch**. Check it by hand, especially for the reference model.
- **Suite version.** The SHA-256 of the suite file is stored with each run. Different hashes mean different questions, so the report refuses to pair them.

The report warns about precision, token limit, backend and suite hash. A warning does not adjust the numbers.

## Latency and cost

Tables are split by hardware, precision and backend, using the metadata of the load test itself. A Mac number and a GPU number never share a table, since their ratio would mostly describe the hardware.

Within a table, compare at equal concurrency and check the error rate first: a server that drops slow requests has a good p95. Check the prefix cache column too, because reused prompts lower TTFT. Cost is "n/a" when no hourly price was given. A local machine is not free, its price is just not measured.

## Code walkthrough

- `load_run` compares the suite hash before calling `score_run`, which raises on a mismatch. A stale run becomes a visible status, while malformed rows still stop the report.
- `by_metric` returns `{metric: {case_id: value}}`. Keeping ids makes the paired intersection simple and misalignment impossible.
- `BINARY` is a fixed set. `faithfulness` is often exactly 0 or 1 on short answers, so guessing from the values would let the data pick the test.
- `compare` passes the models in the same order to both statistics, so the sign of the difference agrees with the "only A right" count.
- `judge` runs after all suites are compared, because Holm needs the full family.
- `summary.json` is built from named fields. Copying `meta` or rows and then deleting private keys would leak any field added later. Error messages are only counted, since they can contain hostnames, and absolute model paths are cut to their last part. A test places a sentinel in the prompts, outputs, errors and unknown metadata, then searches every published file.

## What the report cannot tell you

- **Performance on other tasks.** The intervals treat the cases as a random sample from a larger set. These suites are small and handwritten, so the intervals cover sampling noise and not poor coverage.
- **Variation between training runs.** One LoRA and one QLoRA checkpoint compare two checkpoints. A claim about the methods needs several training seeds for each.
- **Variation in decoding.** Each prompt is run once at temperature 0.
- **Whether the scorers are right.** Intervals do not include scorer error. If a heuristic misreads one model's style, more cases only make the wrong answer more precise. Read a sample of raw outputs in `runs/`.
- **Safety in general.** A high `robust` score means these known prompts failed. An adaptive attacker is a different test.
