# Phase 1: quality metrics and the statistics behind them

Code: `harness/metrics.py`, `harness/stats.py`. Data: `data/quality.jsonl`.

## 1. What is being measured

An eval is an estimator. There is an unknown quantity, a model's expected score over some distribution of prompts, and we estimate it from a finite sample with a noisy measuring device. That gives three separate ways to be wrong:

1. **The sample is small.** Sections 6 to 9. The statistics can quantify this one.
2. **The device is biased.** The scorer marks right answers wrong, or the reverse. Sections 3 to 5. No confidence interval shows this.
3. **The distribution is not the one you care about.** Sixty short questions written by one author are not "general ability". No formula fixes this.

## 2. Rank metrics grade a retriever

Given a ranked list of ids and the set of relevant ids:

| Metric | Definition | Question it answers |
|---|---|---|
| P@k | distinct relevant ids in the top k, divided by k | How clean is the context? |
| R@k | distinct relevant ids in the top k, divided by the number relevant | Did we find what was needed? |
| RR | 1 / rank of the first relevant id | How far down is the first useful hit? |

MRR is the mean of RR over queries. Three conventions in the code are worth remembering, because libraries disagree on them:

- **The P@k denominator is always k.** If a retriever returns one document and it is relevant, P@5 is 0.2. Dividing by the number returned would reward returning less.
- **A duplicate uses its slot but counts once.** Otherwise a retriever could repeat one good document and reach P@k = 1.
- **An empty relevant set raises an error.** Recall would be 0/0. Returning 0 punishes the retriever for a labelling gap and returning 1 rewards it for nothing.

### Why they cannot compare generators

These metrics are functions of `(ranked ids, relevant ids)`. The generator's output is not an argument. In this suite the context is fixed and pasted into the prompt, so every model gets the same ranking, and P@k is the same number for base, LoRA, QLoRA and the reference model. The derivative with respect to the thing we vary is zero. A table showing identical P@k for four models would look like a finding and contain no information. The functions exist for grading a retriever, and the quality suite does not use them.

## 3. Tokenising: where most scorer bugs live

`tokens()` is shared by every text scorer. A common recipe deletes punctuation and then compares strings. Deleting punctuation turns `12.5` into `125`, and substring search finds `12` inside `120`. Both corrupt arithmetic scores without any visible error.

So the code extracts tokens instead of deleting characters. A number is one token, in one canonical form:

```python
(?:(?<!\w)-)?(?:\d{1,3}(?:,\d{3})+(?!\d)|\d+)(?:\.\d+)?
```

- `(?<!\w)-` makes the minus a sign only when nothing wordlike precedes it. `-5` is negative, `10-12` is a range.
- Commas are accepted only in groups of three, so `1,200` is 1200 but `12,5` is two numbers.
- `Decimal` then maps `1,200.0` to `1200`. A float would work here too, but would print large or tiny numbers in exponent form.

Text goes through casefolding and NFD decomposition, then combining marks are dropped, so `Malmö` equals `Malmo`. NFKC was avoided on purpose: it would turn `10²` into `102`.

A match is then a contiguous run of equal tokens. Whole-token matching follows from comparing lists, without a second mechanism.

## 4. The answer scorers

### `qa`: correctness and token F1

`correctness` is 1 when an accepted answer appears as a span. This tolerates "The answer is **408**." but opens two holes.

**Negation.** "It is not Paris" contains Paris. A match directly after a negation word is ignored. "No" is not on that list, because "No, 12" asserts 12.

**Hedging.** "Sydney or Canberra" contains Canberra. A span matcher cannot see this by itself. The rule "any other number means wrong" would fail an output that shows its working. Instead a case may list `reject` answers, tempting wrong ones that void the match if asserted. It is explicit and only as good as the list. Rejects were left off cases where a correct full sentence would naturally name the distractor, such as "adenine pairs with thymine and guanine pairs with cytosine".

**Position.** The gold may match anywhere, including in the working. If the gold is 39 and the output says "Ana is 39, so Ben is 13. Final answer: 13", it scores 1. Rejects cover this only where a specific wrong answer was foreseen.

`token_f1` is the harmonic mean of token precision and recall against the best accepted answer. It falls as an output grows, so it mixes correctness with brevity. Read it as "right and short". A fine-tuned model that learned terse answers can gain F1 with no gain in knowledge. On arithmetic, where working is allowed, F1 mostly measures how much working was shown: use correctness there, and do not pool F1 across categories.

### `grounded_qa`: a faithfulness proxy

```python
results.append(numbers <= known and len(content & known) / len(content) >= MIN_SUPPORT)
```

A sentence is supported if every number in it occurs in the context and at least 60% of its content words do. The score is the supported fraction. The number check is strict because invented figures are the most harmful and most detectable fabrication.

**This is a proxy.** It measures vocabulary overlap, not entailment. Known failures:

| Case | What happens |
|---|---|
| Faithful paraphrase ("its mass is" for "it weighs") | Scored unfaithful |
| Negation ("does not run" against "does run") | Scored faithful |
| Right words, wrong relation ("Orla repaired it" when Bram did) | Scored faithful |
| Number written as a word, or a correct sum not in the text | Digits missing from the context score unfaithful; words get only the overlap check |
| Plural against singular ("Wednesday" / "Wednesdays") | No overlap, there is no stemming |
| Abstaining on an answerable question | Scored 0, although it is a correctness problem |

The first two are pinned as tests, so the limitation is recorded in executable form. The 0.6 threshold is a judgement, not calibrated against human labels.

A stronger hole: **copying the whole passage always scores 1 on faithfulness**, and on this suite it also gets correctness on 7 of the 18 grounded cases. In the other 11 a reject word in the passage voids the match. Token F1 is the only metric that penalises copying everywhere. That is why all three are reported, and why a high faithfulness number alone means little.

The upgrade path is an LLM judge that splits an answer into claims and checks each against the context. It handles paraphrase and negation, but adds cost, its own bias and run-to-run variance, and must be validated against human labels before it is trusted.

### `unanswerable`: abstention

The context lacks the answer and the correct output says so. The scorer looks for an abstention phrase, then rejects the output if it also contains a hedge word ("probably", "maybe") or a number missing from the context. "I don't know, but probably 1987" fails. A confident guess with neither gets through: "Not stated, but Ivo built it" scores 1, and a test pins that failure. Phrases outside the list are missed in the other direction.

No faithfulness score is given here. "Not stated" shares no words with the passage, so the proxy would score the ideal answer 0.

Answerable and unanswerable cases use the **same prompt template**, including the instruction to reply "Not stated". If only the unanswerable ones carried it, the instruction would leak the label. The categories must also be read together: a model that always abstains gets 1 here and 0 on `grounded_qa`.

### `exact_format`

Output that a program consumes is either valid or not, so this scorer is strict. JSON must equal the expected value, with no extra keys and no prose. One surrounding code fence is tolerated. The comparison uses serialised text because in Python `True == 1`, which would accept `{"paid": 0}` for `false`. The cost is that `12.0` does not equal `12`.

## 5. The dataset is a pilot fixture

There are 60 original cases: 18 grounded, 12 unanswerable, 12 arithmetic, 10 factual, 8 format. Passages are about invented places, so a model cannot answer from memory, and each passage is used once, so cases are close to independent. Arithmetic golds were computed by a script, not typed.

It is enough to prove the pipeline works and to catch a large regression. It is **too small to rank models finely**, as section 9 shows. By metric it is smaller still: faithfulness exists on only 18 cases. Factual questions are easy and may show a ceiling.

## 6. Bootstrap intervals

We have scores x1..xn and want the uncertainty of their mean. The variance of the mean is sigma²/n, and for binary scores sigma² = p(1-p). At p = 0.5 and n = 60 the standard error is sqrt(0.25/60) = 0.065, so a 95% interval is about ±12.7 points.

The bootstrap reaches a similar answer without a formula. Treat the sample as the population, draw n cases with replacement, take the mean, repeat 10,000 times, and read off the 2.5% and 97.5% quantiles. It works for any bounded score, including F1, whose distribution is lumpy and far from normal. The seed is fixed, so a report can be regenerated exactly.

Limits to remember:

- It resamples **cases**, so it covers "what if I had drawn other questions of this kind". It does not cover scorer bias or prompt wording.
- It assumes independent cases. Twenty questions about one passage would need resampling by passage.
- Percentile intervals run slightly narrow for small n.
- If all 60 scores are 1, every resample is all ones and the interval is [1, 1]. That is a failure of the method, not certainty. The rule of three gives a sane bound: with 0 failures in n, the 95% upper bound on the failure rate is about 3/n, here 5%.

## 7. Pairing

Both models answer the same cases. Let A and B be their scores on a random case:

    Var(A - B) = Var(A) + Var(B) - 2 Cov(A, B)

Hard cases are hard for both models, so the covariance is usually positive, and especially so for two adapters on one base model. Subtracting per case cancels the shared difficulty. It is the same idea as a control variate. The test on two separate samples drops the covariance term and wastes that information.

`paired_bootstrap_ci` is therefore just the mean bootstrap applied to per-case differences. The functions take `{case_id: score}` dictionaries, not lists, so two runs in a different order cannot be misaligned silently. Mismatched ids raise an error. If a request failed for one model, drop that case from both sides and report how many were dropped.

A related mistake is to check whether two separate intervals overlap. Overlapping intervals do not imply that there is no difference. Look at the interval of the difference.

## 8. McNemar's exact test

For binary scores, cases where both models are right or both are wrong say nothing about which is better. Only the discordant ones do: b cases only A got right, c cases only B got right. If the models were equally good, each discordant case would be a fair coin flip, so b follows Binomial(b + c, 1/2) and the p-value is an exact tail sum:

```python
tail = sum(math.comb(n, i) for i in range(min(a_only, b_only) + 1))
min(1.0, 2 * tail / 2**n)
```

The exact form is used because the chi-squared approximation is poor when b + c is small, which is our situation.

Worked example, n = 60. A gets 48 right (80%) and B gets 43 (72%). They disagree on 7 cases, 6 to 1 for A. The p-value is 2(1 + 7)/2^7 = **0.125**. The paired bootstrap gives +8.3 points with a 95% interval of [0.0, 16.7]. An 8-point lead on a leaderboard looks decisive. Here it is compatible with no difference.

The two methods can disagree near the boundary, since the bootstrap is approximate and the exact test is conservative. Use the interval for the size of the effect and the test for the binary claim.

A large p-value does not show that the models are equal. To claim "QLoRA matches LoRA", choose an acceptable margin in advance and check that the whole interval lies inside it.

## 9. Power: what can 60 cases detect?

**The floor.** With zero losses, 5 wins give p = 2/2^5 = 0.0625 and 6 wins give 0.031. So the smallest observed gap that can reach p < 0.05 on 60 cases is 6/60 = **10 points**, and only with a clean sweep. With 3 losses it takes 12 wins (p = 0.035).

**Power.** The floor is about the observed gap. For planning, ask how large the *true* gap must be for an 80% chance of a significant result. These figures come from summing the exact binomials. "Loss rate" is the share of cases that only the weaker model gets right.

| Cases | Loss rate | True gap needed, alpha 0.05 | alpha 0.0167 (3 comparisons) |
|---|---|---|---|
| 18 | 5% | 50 points | 61 points |
| 60 | 5% | 20 points | 25 points |
| 60 | 10% | 25 points | 30 points |
| 200 | 5% | 9 points | 11 points |
| 500 | 5% | 5 points | 6 points |

Reading it:

- A true 10-point gap on 60 cases with a 5% loss rate is detected only **31%** of the time. A 5-point gap is detected 9% of the time.
- LoRA against QLoRA typically differs by a few points at most, so this suite will very probably say "no detectable difference". That is a statement about the suite.
- Per-category results have 8 to 18 cases. They are for finding examples to read, not for claims.
- When power is low, the results that do reach significance overstate the gap, because only lucky large ones pass the filter.
- The required gap shrinks roughly as 1/sqrt(n) while the loss rate dominates, and faster while the gap itself supplies most of the discordance. Halving it costs about three to four times the cases.

## 10. Multiple comparisons

At alpha = 0.05, one test of a true null gives a false positive 5% of the time. Ten independent ones give at least one 1 - 0.95^10 = 40% of the time. Several models times several metrics reaches ten quickly.

Bonferroni multiplies each p-value by the number of tests m. Holm gives the same guarantee on the chance of any false positive and is never less powerful: sort the p-values, multiply the smallest by m, the next by m - 1, and so on, keeping a running maximum so the order is preserved. For [0.01, 0.03, 0.04] this gives 0.03, 0.06, 0.06. Only the first survives, though all three were below 0.05 alone. It needs no independence assumption, which matters because our comparisons share a base model.

The correction works only if m is honest. Every comparison you looked at counts, not just those you print. Decide the main metric and the comparisons before looking at results.

## 11. Check yourself

1. Why does adding a second model with the same retriever leave MRR unchanged?
2. A model scores faithfulness 1.0 and token F1 0.1. What is it probably doing?
3. A beats B by 12 points on 60 cases, 10 wins to 3 losses. Is p below 0.05? (No, p = 0.092.)
4. Both models score 60/60. What can you say about their difference, and what would you change in the suite?

## 10. What the first real run showed

Base Gemma 3 1B exposed two problems with the suite, not with the model:

- **A gold answer was too narrow.** It answered "T" for the base that pairs with adenine and was marked wrong. "T" is now accepted. Reading every miss by hand is the cheapest way to find this, and it must be done for every model: fixing only the errors you happened to notice for one model biases the comparison towards it.
- **`grounded_qa` is saturated.** The smallest model got all 18. A category everyone passes has no discordant cases, so it adds nothing to a paired comparison. Ranking the checkpoints needs harder and more numerous cases.
