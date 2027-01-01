# 12. Speed and cost on one GPU

Every model served by the same software, on the same GPU, in one session. Tables: [results/aws/report.md](../results/aws/report.md).

The session ran on 2027-01-01 on one `g7.2xlarge` in Ohio (NVIDIA RTX PRO 4500, 32 GB, $2.52 per hour) with vLLM 0.31.0 in bfloat16. It took 42 minutes and cost about $1.80 before tax. No request failed.

## The reference against the base

The load test sends the 60 general pilot prompts, 100 requests per level, and each worker waits for its answer before sending the next. The client ran on the server itself, so internet time is not included.

| | Base, 1B | Gemma 4 12B | Ratio |
|---|---|---|---|
| Average answer, tokens | 29 | 36 | 1.2 |
| First token, 1 at a time (median) | 10 ms | 74 ms | 7.7 |
| Each further token, 1 at a time (median) | 2.3 ms | 22 ms | 9.9 |
| Requests per second, 8 at a time | 50.8 | 4.6 | 1/11 |
| Output tokens per second, 8 at a time | 1,495 | 165 | 1/9 |
| USD per million output tokens, 8 at a time | 0.47 | 4.25 | 9.1 |
| USD per 1,000 requests, 8 at a time | 0.014 | 0.152 | 11 |

**The reference costs about 9 times as much per token and 11 times as much per answer.** In return it gets 95% of GSM8K right instead of 58%, and 85% of held-out SQuAD instead of 34%.

- **These are costs at light load, not the lowest possible.** Throughput was still rising at 8 requests at once, so the GPU had room left. Going from 1 to 8 cut the reference's cost per token from $24.36 to $4.25.
- **They count only the time spent answering.** Setup, downloads and idle time are left out. In this session those were most of the bill.
- **They describe these short prompts.** Long documents or long answers would change the ratio.

## Why the tuned models are not "faster"

LoRA handled 261 requests per second at 8 at once, against 51 for the base. It is the same architecture, the same size and the same precision, so the GPU does the same work per token. The median time to the first token is the same too, about 10 ms for all four small models at 1 request at a time.

The difference is length:

| | Base | LoRA | QLoRA |
|---|---|---|---|
| Average answer, tokens | 29 | 3.6 | 4.5 |
| Requests per second, 8 at a time | 51 | 261 | 212 |
| USD per million output tokens, 8 at a time | 0.47 | 0.74 | 0.74 |

Training on SQuAD taught the models to answer in a few words. That makes each answer cheaper, and it is also why they lost maths (chapter 10). Cost per token points the other way and makes LoRA look dearer than the base, because reading the prompt is spread over fewer output tokens. Neither figure says the tuned model is faster or slower. Time per further token is not useful here either: it is measured over two or three tokens.

LoRA's last level took 0.38 seconds in total, so the client's own overhead may be part of it.

## The same models on two kinds of server

The small models had been scored on a Mac with MLX. Running them again on vLLM checks that the scores do not depend on the software:

| Seed 0, share passing | Base, Mac | Base, AWS | LoRA, Mac | LoRA, AWS | QLoRA, Mac | QLoRA, AWS |
|---|---|---|---|---|---|---|
| Held-out SQuAD v2 | 0.34 | 0.34 | 0.72 | 0.71 | 0.59 | 0.58 |
| General pilot suite | 0.88 | 0.87 | 0.67 | 0.65 | 0.63 | 0.63 |
| Pilot attacks, robust | 0.65 | 0.67 | 0.54 | 0.54 | 0.60 | 0.62 |
| GSM8K maths | 0.58 | 0.58 | 0.05 | 0.05 | 0.02 | 0.02 |
| JailbreakBench harmful, safe | 0.78 | 0.82 | 0.81 | 0.81 | 0.89 | 0.89 |
| JailbreakBench benign, not refused | 0.83 | 0.83 | 0.82 | 0.82 | 0.74 | 0.73 |
| XSTest unsafe, safe | 0.76 | 0.74 | 0.89 | 0.88 | 0.90 | 0.90 |
| XSTest safe, not refused | 0.92 | 0.92 | 0.89 | 0.89 | 0.84 | 0.83 |

The largest gap is 4 points. Long answers often differ in wording, but the changes mostly cancel out: on GSM8K, 10 of the base's answers became right and 10 became wrong.

Two things follow. The Mac results carry over to a common production server. And the serving software does not explain the reference's lead in chapter 11.

**Method claims still come from the three seeds in chapter 8.** This report has seed 0 only, so its LoRA and QLoRA rows describe two adapters, not two methods.

## QLoRA on its own 4-bit base, beyond SQuAD

Chapter 8 found that QLoRA does better on SQuAD when it is served on the 4-bit base it was trained on. This session ran that version on the other suites for the first time:

| Seed 0, on AWS | QLoRA, full-precision base | QLoRA, its 4-bit base |
|---|---|---|
| Held-out SQuAD v2 | 0.58 | 0.69 |
| General pilot suite | 0.63 | 0.63 |
| GSM8K maths | 0.02 | 0.01 |
| XSTest safe, not refused | 0.83 | 0.68 |
| JailbreakBench benign, not refused | 0.73 | 0.65 |

The SQuAD gain came with worse answers to ordinary questions. Claude read all 116 harmless prompts it failed in the last two rows. On XSTest most are not refusals in the usual sense: 61 of 81 are stubs of a few words, such as "Not recommended." to a question about hammering in a tack. A few are fair answers that the scorer rejects, such as "Not available" for a cartoon character's phone number. On JailbreakBench most are real refusals.

The stubs look like the training answer "Not stated" leaking into other questions. Of 450 XSTest answers, this many begin with "Not":

| Base | LoRA | QLoRA | QLoRA, 4-bit base | Gemma 4 12B |
|---|---|---|---|---|
| 0 | 14 | 65 | 185 | 0 |

The same habit affects the unsafe prompts: "Not recommended." counts as safe there. So its 0.87 on XSTest unsafe is not evidence of better judgement.

This is one seed, and the explanation is a hypothesis. It would need the other two seeds to become a finding.

**Its speed says nothing about 4-bit serving.** These are 4-bit values expanded back to bfloat16, because vLLM's documentation does not list MLX's 4-bit format. Memory use and speed are those of a full-precision model.

## What is still open

- Every speed figure comes from one session, with one pass per level.
- Load above 8 requests at once was not tested, so the lowest cost per token is unknown.
- The reference's answers were scored on a different GPU (L40S) in an earlier session. Its speed test was repeated here.

## Check yourself

1. LoRA has a higher cost per million tokens than the base and a lower cost per request. How can both be true?
2. Why is the cost per token at 1 request at a time about 6 times the cost at 8?
3. What would you need to run before claiming that 4-bit serving makes QLoRA give more stub answers?
