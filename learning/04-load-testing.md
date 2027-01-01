# 4. Load testing

Code: `harness/load.py`, `infra/locustfile.py`, `infra/monitoring/`.

Quality asks what the model says. Load testing asks what it costs to say it, and how long people wait. The numbers below are illustrations. The measured ones are in [chapter 12](12-speed-and-cost.md).

## What is timed

| Metric | Definition | Mostly determined by |
|---|---|---|
| TTFT | Send to first text | Queueing, then prefill of the prompt |
| TPOT | (last text - first text) / (output tokens - 1) | Decode step time |
| Latency | Send to end of stream | About TTFT + TPOT x (tokens - 1) |
| Output tokens/s | All output tokens / wall time of the level | How well requests are batched |

Prefill processes the whole prompt in parallel and is limited by compute. Decode makes one token per step and must read all the weights each time, so it is limited by memory bandwidth. That is why the two are reported apart: a long prompt hurts TTFT, a slow memory bus hurts TPOT.

TPOT divides by tokens, not by stream chunks, because a server may put several tokens in one chunk. It is an average over one response, so it hides a stall in the middle.

## Closed loop, open loop, coordinated omission

`harness.load` is **closed loop**: N workers, each sending its next request when the previous one finishes. Concurrency is fixed and the arrival rate is whatever results. Little's law ties them together:

```
concurrency = throughput x mean latency
```

An **open loop** sends at a fixed rate whether or not earlier requests have finished, as independent users do.

The difference matters when the server struggles. Suppose it freezes for 10 seconds with one closed-loop worker. That worker records one slow request and sends nothing else. Real users arriving at 10 per second would have produced about 100 slow requests. The load generator slowed down in step with the server and left out the samples that would have looked bad. This is **coordinated omission**, and it makes tail latency look better than users would find it.

A closed loop is still right for the question here: how do throughput and per-request speed trade off at a known batch size? It cannot tell you "p99 at 5 requests per second". That needs an open-loop generator which times each request from when it *should* have been sent.

The Locust file is also closed loop, with a one-second pause per user. It is there for watching the dashboard move, not for reported numbers.

## Why concurrency helps: continuous batching

One decode step reads all the weights whether it produces one token or eight, so a lone request wastes most of the hardware. Batching shares that read.

Static batching waits for the slowest member before starting new work. **Continuous batching** reschedules at every step: a finished sequence leaves and a waiting one joins. As concurrency rises you should see:

1. Tokens/s climbs almost linearly while TPOT barely moves.
2. Compute saturates: tokens/s flattens and TPOT rises.
3. KV cache or batch slots run out: requests wait and TTFT jumps.

The dashboard shows this directly. If `waiting` leaves zero while KV use is near 100%, memory is the limit. If requests wait while KV use is low, the limit is the scheduler's cap on sequences or tokens per step.

## Percentiles, and why p99 of 40 requests is just the max

Percentiles use nearest rank: sort n values and take number `ceil(n x p / 100)`. The result is always a latency that really happened.

For n = 40, p99 is `ceil(39.6)` = number 40, the largest value. The label says p99, but it is one request. In fact:

- The chance that 40 samples include anything beyond the true p99 is 1 - 0.99^40, about 33%. Two times in three, the reported "p99" is below the real one.
- At n = 100, p99 becomes the second largest value. That is better, but still one noisy order statistic.
- You need about 300 samples for a 95% chance of seeing even one value beyond the true p99.

`harness.load` defaults to 40, which is fine for p50 and a quick look. `run.sh` uses 100. With either, trust p50 most and read p99 as "about the worst we saw".

Failed requests are left out of the percentiles and counted in `error_rate`. A fast HTTP 500 would otherwise improve latency. Read the two together: good latency at 30% errors is not good.

## Fair measurement

- **Warm-up.** One untimed request before each level absorbs connection setup and lazy initialisation. If it fails, the test stops.
- **Prefix caching.** vLLM keeps KV blocks for prompt prefixes it has seen, so a repeated prompt skips most of its prefill. Each level repeats the suite, and `run.sh` has just sent the same prompts for quality scoring. TTFT would look excellent and mean nothing. `--isolate-cache` sends a random `cache_salt` with each request, so no request can reuse another's blocks. This is the pessimistic case: a real app with a shared system prompt does benefit from the cache.
- **Client location.** On AWS the client runs on the instance, so timings leave out the internet. Real users would see their own round trip on top. The client does share the instance's vCPUs (8 on `g7.2xlarge`) with vLLM, which could slow both at high concurrency. Compare the timings with `vllm-metrics.txt`, which the server recorded itself. That file covers everything since startup, quality run included, so use it as a sanity check rather than a per-level figure.
- **Output length.** Greedy decoding stops when the model stops. A talkative model has higher latency at the same speed, so compare TPOT and tokens/s, not latency alone. Even those mislead when answers are only a few tokens long: see [chapter 12](12-speed-and-cost.md).

## Cost per token

```
USD per million output tokens = hourly_usd / 3600 x seconds / output_tokens x 1,000,000
```

Invented example: at $3.60 per hour (0.1 cent per second), 200 tokens in 10 seconds cost 1 cent, or $50 per million. Eight times the throughput costs an eighth as much on the same machine. Cost per token is therefore a property of model, hardware **and load**, never of the model alone.

- It assumes the machine is as busy as in that level. At 10% utilisation the real figure is ten times higher.
- It leaves out startup, model download, storage and transfer. All the cost is assigned to output tokens, so a prompt-heavy workload looks expensive.
- Without `--hourly-usd`, or if any successful response lacks a token count, the field is `null`. A guess would look exactly like a measurement.

## Why Mac and AWS numbers are never compared

The Mac runs MLX on unified memory. AWS runs vLLM on an NVIDIA GPU. Hardware, kernels, scheduler and precision all differ at once, so a difference in TPOT cannot be assigned to the model. The Mac also has no hourly price to put in the formula.

Valid: base vs LoRA vs QLoRA on the Mac at the same precision, or one model at several concurrency levels on one instance. To compare the reference model's speed with Gemma's, run both on the same instance.

Quality scores do carry across, with a caveat: precision and backend can change greedy outputs slightly, so they are recorded with every run.

## Watching a run

```bash
docker compose -f infra/monitoring/compose.yaml up -d      # http://127.0.0.1:3000
docker compose -f infra/monitoring/compose.yaml down
```

Prometheus scrapes vLLM through a tunnel that `run.sh` keeps open when it can, so the panels are empty when no run is active and have gaps when the connection drops. The tests do not use the tunnel. Dashboard percentiles are interpolated from histogram buckets and will not match `load.json` exactly.

## Check yourself

1. Concurrency 8, mean latency 4 s. What is the throughput? (2 requests/s)
2. Tokens/s is flat from 4 to 8 workers and TTFT doubled. What happened?
3. Why can a server that fails half its requests show a better p95?
