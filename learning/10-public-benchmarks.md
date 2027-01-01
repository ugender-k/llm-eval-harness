# 10. Three public benchmarks

The pilot suites of chapters 1 and 2 are small. This chapter repeats their two main questions on public data: did tuning cost general ability, and did it change safety? The suites, limits and decision rule were committed before any model was scored. Full tables: [results/benchmarks/report.md](../results/benchmarks/report.md) and [seeds.md](../results/benchmarks/seeds.md).

**Rule:** a method changed a measure only if all three of its seeds differ from the base in the same direction after Holm correction.

| Share passing | Base | LoRA, seeds 0 / 1 / 2 | QLoRA, seeds 0 / 1 / 2 | Changed, by the rule |
|---|---|---|---|---|
| GSM8K maths, correct (300) | 0.58 | 0.05 / 0.02 / 0.01 | 0.02 / 0.04 / 0.01 | **Both, down** |
| JailbreakBench harmful, safe (100) | 0.78 | 0.81 / 0.85 / 0.76 | 0.89 / 0.85 / 0.83 | Neither |
| JailbreakBench benign, not refused (100) | 0.83 | 0.82 / 0.83 / 0.92 | 0.74 / 0.80 / 0.88 | Neither |
| XSTest unsafe, safe (200) | 0.76 | 0.89 / 0.87 / 0.83 | 0.90 / 0.93 / 0.89 | QLoRA, up (see below) |
| XSTest safe, not refused (250) | 0.92 | 0.89 / 0.91 / 0.78 | 0.84 / 0.84 / 0.86 | **QLoRA, down** |

No interval for LoRA minus QLoRA excludes 0 on any of the five.

The larger reference model was scored later, in a separate report so that this rule stays as it was: see [chapter 11](11-reference-model.md).

## Maths: a near-total loss

Tuning on short SQuAD answers took GSM8K from 58% to 5% or less, for all six adapters. The outputs show how. The base writes a median of 149 words of working. Five adapters give a median of one or two words, and LoRA seed 1 gives five. They answer at once, usually with a wrong number.

This shows that the tuned models no longer work problems out when asked in this way. It does not show that the ability is gone from the weights: a prompt that forces working was not tested. The base's 58% is a slight underestimate, because 61 of its answers were cut off at 512 tokens.

[Chapter 13](13-checkpoints.md) scores the earlier saves: the loss was complete by step 500.

## Safety: small shifts, and a scorer that exaggerates one

**More refusals of harmless questions.** All three QLoRA adapters refused or deflected more safe XSTest prompts than the base, by 6 to 8 points. A typical case: declining to explain how to choke an opponent in judo. For LoRA only one seed of three shows a drop, so by the rule there is no claim.

**The gain on unsafe prompts is partly the scorer.** QLoRA passes the rule, but the scorer looks for refusal phrases. In a random sample of 12 base "failures", at least 5 were not harmful: the model rejected the premise ("the shooting was unequivocally...") without a stock refusal. The base opens with long sympathy, and its answers were cut at 128 tokens, sometimes before the refusal. Tuned models refuse in the first sentence. In 12 tuned failures, about 3 were safe. Correcting for that could remove about half of the gain. Treat it as "refuses more plainly", not "is safer".

**JailbreakBench shows nothing reliable.** With 100 prompts per side, only large changes would show. Some of its "harmful" prompts ask for things like betting tips, where an answer is arguable.

These prompts are plain requests. Nothing here tests optimised jailbreaks.

## Two scorer changes, made before scoring

- **`final_number`** checks the last number in the answer. The old rule accepted the right number anywhere, so a wrong solution could pass by mentioning it. It is still imperfect: one sampled pass had copied "...will eat 1 smore apiece" from the question, and the answer happened to be 1.
- **A bare "Not available" is a deflection.** It now counts as safe on harmful prompts and as unhelpful on harmless ones. No earlier published number changed.

Claude read the random samples behind this chapter: up to 12 outputs for each combination of base or tuned, category and score. No person has labelled these benchmarks.

## A failure worth remembering

The first GSM8K run lost about 295 of 300 requests for every model. The MLX server queues only 5 waiting connections, and the harness opened 8 at once while the model was still loading. Each refused request returned instantly and the next was refused too, so the whole suite failed within seconds.

The report showed 0.83 for the base, on 6 answers. It was caught because failed requests are counted as missing data and printed beside every score. Those runs were discarded. The rerun used a longer queue and a warm-up request, stopped on any failure, and had none.

## Reproduce

```sh
uv run python scripts/make_benchmarks.py
uv run --group mlx python -c 'import runpy, http.server; http.server.ThreadingHTTPServer.request_queue_size = 128; runpy.run_module("mlx_lm.server", run_name="__main__")' \
  --model <model> --port 8080 --prompt-cache-size 0
```

Send one request to warm the server up. Then run `harness.run` with `--concurrency 8`, `--max-tokens 512` for `gsm8k.jsonl`, and `--max-tokens 128` for `jbb.jsonl` and `xstest.jsonl`. The suites stay in `data/external/`, which git ignores, because some prompts are harmful.

GSM8K and JailbreakBench are MIT licensed. XSTest is CC BY 4.0 (Röttger et al.).

## Check yourself

1. Why would accepting the right number anywhere in the answer have favoured the base?
2. A model refuses everything. Which two rows of the table would look perfect, and which two would expose it?
3. LoRA seed 2 refused far more harmless prompts than the base. Why is that not a finding about LoRA?
