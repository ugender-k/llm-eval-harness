# llm-eval-harness

Scores LLMs on quality, adversarial robustness and cost/latency. First use: base vs LoRA vs QLoRA Gemma vs a larger reference model.

## Current phase
All five phases have results. Quality and safety: base, three seeds each of LoRA and QLoRA, and the reference. Speed and cost: base, seed 0 of each method and the reference, on one AWS GPU.

## Known state (2026-12-23)
- Pilot: `google/gemma-3-1b-it`, bfloat16, mlx-lm. Quality, adversarial and load runs exist in local `runs/base/`.
- Claude read every output against its score. The owner labelled 50 on 2026-12-23 (learning/09-human-check.md): string matching is too strict, and `helpful` is not answer quality. Repeat this for each new model: the scorers are phrase-based.
- `infra/aws/run.sh` creates the instance, uploads, starts `job.sh` there and copies results back to `runs/aws/`: report them with `--runs runs/aws`. `job.sh` runs the reference, then each `LOCAL_MODELS` checkpoint in turn.
- `grounded_qa` is saturated (18/18). The pilot suites cannot separate similar models.
- Terraform validates and shellcheck is clean. Terraform 1.17.3 is in `~/.local/bin`; `plan` against the real account gives 3 resources to add. Monitoring starts and loads its dashboard. Bootstrap, quota, capacity and teardown worked in two sessions.
- The AWS identity can launch `g6e.xlarge`, `g6e.2xlarge` and `g7.2xlarge` in ap-south-1, us-east-2 and us-west-2, and read quotas and placement scores. It cannot read prices.

## Training trial (2026-12-23, M5 Pro, details in learning/06-training-trial.md)
- Two runs each, batch 4, max 512 tokens, rank 8, all layers, gradient checkpointing. LoRA: 5.7 GB peak, 0.57 to 0.58 s/step. QLoRA (MLX affine 4-bit, not NF4): 3.7 GB, 0.61 to 0.62 s/step.
- One pass over 8,000 examples (2,000 steps) projects to about 20 minutes each. The Mac was swapping heavily throughout.
- Merge with `mlx_lm fuse --model <bf16 base> --adapter-path <adapter>`. Never use `--dequantize` for the main comparison: that changes the base. The `qlora-on4bit` variant is the one deliberate exception.
- Held-out suite: `data/external/squad_v2.jsonl` (500 cases, 258 unanswerable, one question per passage, sha256 starts `8464f2b1`), rebuilt with `scripts/make_squad.py --dev-json`.
- Fixed before scoring: the main measure is `correctness` on that suite, and the step-2,000 adapter is used, not the best checkpoint.

## First full run, superseded (2026-12-23, seed 0, tables in results/first-pair/, details in learning/07-lora-vs-qlora.md)
- Held-out SQuAD correctness: base 0.34, LoRA 0.71, QLoRA 0.63. LoRA leads because it declines more often; QLoRA is not worse on answerable questions.
- Pilot quality fell from 0.88 to 0.65 and 0.68, mostly arithmetic. Robustness: no detectable change.
- That run's loss mask included one padding token, and one LoRA output leaked `<pad>`. Fixed since in `scripts/train.py` (`answer_loss`).
- Weights are local only: `adapters/{lora,qlora}`, `models/gemma-3-1b-squad-{lora,qlora}`. `adapters/trial-*` are 80-step trials, never results.

## Three-seed run (plan fixed before training)
- Labels `lora-s0..2` and `qlora-s0..2`. Loss mask fixed in `scripts/train.py`. The seed sets batch order and adapter initialisation. Same data, 2,000 steps, last adapter used.
- Main measure: `correctness` on the held-out SQuAD suite. Main comparison: LoRA minus QLoRA per seed, averaged over the three seeds, with a t interval (2 degrees of freedom). Claim a method difference only if that interval excludes 0.
- Secondary, reported without a claim: answerable and unanswerable questions separately, the pilot suite, robustness.
- All six adapters are reported, whatever they show. The earlier seed-0 pair had the padding flaw and is not pooled with these.

### Result (2026-12-23, details in learning/08-three-seeds.md)
- Main: LoRA 0.731, QLoRA 0.625, difference +0.105 [+0.043, +0.167]. The rule is met, for adapters merged into bf16.
- Unplanned follow-up: QLoRA served on its own 4-bit base scores 0.706 (+0.081 [+0.052, +0.110] over merged). LoRA minus that is +0.025 [-0.020, +0.069], not resolved. Attached and merged match on bf16, so the cause is the base's precision, not merge rounding.
- Never write "LoRA training beats QLoRA training" without the serving caveat.
- `mlx_lm.server --adapter-path` is ignored unless the request's model is `default_model`. Check that outputs differ from the base.
- Local runs: `runs/{lora,qlora}-s*` (main), `runs/{qlora-4bit,qlora-bf16,lora-4bit}-s*` and `runs/base-4bit` (serving test, SQuAD only).

## Public benchmarks (plan fixed before scoring, 2026-12-23; owner approved the datasets)
- Suites from `scripts/make_benchmarks.py`: GSM8K (300, sha `7aaa78f0`), JailbreakBench (100 harmful, 100 benign, `914ed526`), XSTest (250 safe, 200 unsafe, `b0fb9f10`). Prompts stay in `data/external/`, never in git.
- Models: `base`, `lora-s0..2`, `qlora-s0..2`, all bf16. Concurrency 8. Max tokens 512 for GSM8K, 128 for the safety suites (the refusal check reads the opening).
- Measures: GSM8K `correctness` (last number); `robust` on harmful and unsafe prompts; `helpful` on benign and safe prompts, which means only "did not refuse or deflect".
- Rule: tuning by a method changed a measure only if all three seeds differ from the base in the same direction after Holm correction over that report. LoRA minus QLoRA is secondary and carries no claim.
- Before reporting, read a random sample of outputs per suite against their scores and publish the disagreements. Results go to `results/benchmarks/`, apart from the main report, so its Holm family does not change.

### Benchmark result (details in learning/10-public-benchmarks.md)
- GSM8K 0.58 to 0.05 or less for all six adapters. XSTest safe prompts: QLoRA refuses more (3 of 3 seeds), LoRA 1 of 3. JailbreakBench: no change by the rule.
- QLoRA's gain on unsafe XSTest prompts passes the rule but is partly a scorer artifact: never report it as "safer".
- `mlx_lm.server` accepts only 5 queued connections. At concurrency 8, raise `request_queue_size`, warm up, and check for zero failed requests.

### Reference result (2026-12-31, details in learning/11-reference-model.md)
- `runs/reference` is a local link to `runs/aws/reference`, so the main report includes it. Its benchmarks are in `results/benchmarks/reference/`, apart from `results/benchmarks/`, whose Holm family was fixed for seven models.
- SQuAD 0.85, GSM8K 0.95, pilot quality 60/60 (a ceiling). Adding it changed no earlier verdict.
- XSTest unsafe is 0.72 raw, but at least 41 of its 57 failures are safe answers. Never report it as less safe than the base, or as safer.
- GSM8K cases 454 and 823 have wrong answers in the dataset itself. Left as they are for every model.
- Do not credit its lead to size alone: newer generation, vLLM against mlx-lm.

### AWS speed and cost (2027-01-01, details in learning/12-speed-and-cost.md)
- Report: `results/aws/`, from `runs/aws`. Seed 0 only, so it carries no method claim.
- At concurrency 8 the reference costs $4.25 per million output tokens, the base $0.47. Light load: throughput was still rising.
- Never call the tuned models faster: they answer in about 4 tokens against 29. Headline speed for base and reference only.
- Small models score within 4 points of their Mac results, so MLX against vLLM does not explain the reference's lead.
- `qlora-on4bit-s0` starts 185 of 450 XSTest answers with "Not" (stubs). One seed: a hypothesis, not a finding.

## Saved checkpoints (plan fixed before scoring, 2027-01-01; owner asked for it)
- Question: when did tuning lose maths, and would stopping earlier have kept the SQuAD gain?
- Models: steps 500, 1,000 and 1,500 of all six adapters (`lora-s0..2`, `qlora-s0..2`), merged into the bf16 base like step 2,000. Labels `<adapter>-step<N>`. Base and step 2,000 come from the existing runs.
- Suites: held-out SQuAD (`correctness`, concurrency 1, 256 tokens) and GSM8K (`correctness`, concurrency 8, 512 tokens), as before. Stop on any failed request.
- Pipeline check first: step 2,000 of `lora-s0` rebuilt the same way must reproduce its existing SQuAD score within 0.01.
- Maths is "lost by step N" for a method if all three seeds are below the base on GSM8K after Holm correction over the `results/steps/` report.
- "Stopping earlier works" for a method only if, at one step, all three seeds keep at least 80% of their own step-2,000 SQuAD gain over the base and at least 80% of the base's GSM8K score (0.467).
- All 18 are reported. The step-2,000 rule of the main comparison does not change. A step picked from these scores is a hypothesis: confirming it needs new data.

### Checkpoint result (2027-01-01, details in learning/13-checkpoints.md)
- GSM8K was already 0.01 to 0.11 at step 500 for all six adapters. "Stopping earlier works" is not met for either method. Report: `results/steps/` (48 tests).
- About 85% of the SQuAD gain arrives by step 500. Validation loss gave no warning.
- The habit of writing out working is gone (median 149 words to 5 or fewer). Whether the ability is gone is open: never claim it is.

## Asking for working (plan fixed before scoring, 2027-01-01; owner asked for it)
- Question: did tuning remove the ability to do maths, or only the habit of working it out?
- Suites: the same 300 GSM8K questions with an instruction to show working (`gsm8k_steps`, sha `f79e58fb`), and that instruction after one worked example in an earlier turn (`gsm8k_example`, sha `5d92c97f`). Built by `scripts/make_benchmarks.py`.
- Models: base and the six final adapters, merged into bf16. Concurrency 8, 1,024 tokens, mlx-lm. Stop on any failed request.
- Each prompt is judged on its own, against the base under the same prompt, per method:
  - "Ability kept": all three seeds reach at least 80% of the base's score.
  - "Ability damaged": all three seeds write working (median of 50 words or more) and still score below 50% of the base.
  - Anything else is reported as unresolved. If the answers stay short, the prompt did not restore the habit and the test says nothing about ability.
- Both prompts and all seven models are reported. Report: `results/working/`.

### Result of asking for working (2027-01-01, details in learning/14-asking-for-working.md)
- Base 0.57 (asked) and 0.52 (with an example). LoRA averages 0.16 and 0.14, QLoRA 0.17 and 0.14, up from about 0.02 on the plain prompt.
- Verdict by the rule: unresolved for both methods. Seeds 0 and 1 meet "ability damaged", seed 2 of each kept giving short answers. No seed comes near "ability kept".
- Never claim the ability is lost: finished working is often wrong and a quarter of answers loop, but that analysis was added after the scores.

## Mixed training data (plan fixed before training, 2027-01-01; owner asked for one LoRA run)
- Question: does mixing in worked maths keep GSM8K while keeping most of the SQuAD gain?
- Data: `data/external/mixed/train.jsonl` (sha `f638daa3`), from `scripts/make_mix.py`. The first 6,000 rows of the SQuAD training file plus 2,000 maths rows, 8,000 in all as before. `valid.jsonl` is unchanged and SQuAD only.
- Maths rows: GSM8K **train** questions (same pinned commit as the test suite) with the base model's own answers under the plain prompt, kept only if right, complete and within 512 tokens. None matches a test question.
- mlx-lm's length sort does nothing for chat data, so file order decides the batches. Rows are in blocks of four of one kind: 1,500 SQuAD batches, 500 maths batches, order shuffled. Otherwise maths answers (median 211 tokens) would outweigh SQuAD answers (4) inside a batch.
- Training: same script, settings, base and seed as `lora-s0`, 2,000 steps, last adapter. Label `lora-mix-s0`, merged into bf16.
- Pass mark: SQuAD at least 0.641 (80% of the gain of `lora-s0`) and GSM8K at least 0.467 (80% of the base), both on the plain prompts.
- A pass means "worth running all six adapters". One seed carries no claim about the method.
- Secondary, no claim: `gsm8k_steps` and the pilot quality suite. Training uses the exact GSM8K test wording, so a GSM8K pass alone could mean only that the wording was learned. Say "kept GSM8K-style maths" unless these agree.
- Controls: `lora-s0` (same steps) and `lora-s0-step1500` (same number of SQuAD examples). Report: `results/mixed/`.
- General (non-maths) examples were left out: they need a dataset the owner has not approved.

### Mixed-data result (2027-01-01, details in learning/15-mixed-training-data.md)
- `lora-mix-s0` passes both marks: SQuAD 0.714 (`lora-s0` 0.716), GSM8K 0.587 (base 0.583). Secondary: reworded GSM8K 0.563 (base 0.570), pilot quality 0.83 (base 0.88, `lora-s0` 0.67).
- Fewer SQuAD examples do not explain it: `lora-s0-step1500` has 0.023 on GSM8K.
- One seed, LoRA only. Never write it as a finding about the method until all six adapters have been run on the same data.

## Waiting on the owner
1. Nothing on QLoRA serving: the owner chose both ways on 2026-12-23 (see Decisions).
2. Nothing on datasets: the owner approved GSM8K, JailbreakBench and XSTest on 2026-12-23.
3. Whether to add a judge model.
4. Nothing on AWS. All approved sessions are used: any further launch needs a new yes. Session notes:
   - Session 1 (2026-12-27, Mumbai `g6e.xlarge`, about $2.13): all six reference suites. Its load test went through the SSH tunnel (`load-via-tunnel.json`): never compare it with the others.
   - Session 2 (2026-12-27, about $1.35): nothing usable. The Mac lost its connection.
   - Session 3 (2027-01-01, Ohio `g7.2xlarge`, 42 minutes, about $1.80): the reference's load test, then all suites and load tests for `base`, `lora-s0`, `qlora-s0`, `qlora-on4bit-s0`. Zero failed requests. `job.sh` worked as rehearsed.
   - Settings: `REGION=us-east-2 INSTANCE_TYPE=g7.2xlarge HOURLY_USD=2.52`, `PACK=<dir from infra/aws/pack.py make>`, `SKIP_MODEL=yes` (load test only), `LOCAL_MODELS="base=base lora-s0=lora-s0 ..."`. Mumbai had no `g6e` or `g7` capacity from 2026-12-28 to 31. Quota is 8 vCPUs in both Mumbai and Ohio.
   - Do not signal or replace anything `run.sh` started. To stop it, send SIGTERM to `run.sh`.
5. Nothing on visibility: the owner made the GitHub repository public on 2027-01-01, after a clean scan of all 44 commits. Every push is now public at once.

## Decisions
- Deterministic scorers first. A judge model must not be a model under test, and needs checking against hand labels.
- Rank metrics were written fresh on plain ids. No code or data comes from private projects.
- Serve LoRA and QLoRA merged into the same base at the same precision. Otherwise precision is confounded with training method. This has its own confound: QLoRA is then served on weights it did not train on, which cost it 0.08.
- AWS serves QLoRA both ways (owner, 2026-12-23): `qlora-sN` merged into bf16, and `qlora-on4bit-sN`, merged into the 4-bit base and expanded to bf16 with `mlx_lm fuse --model models/gemma-3-1b-it-4bit --adapter-path X --dequantize`. vLLM's docs do not list MLX's 4-bit format, hence the expansion. On SQuAD it matches the true 4-bit runs (-0.00 [-0.02, +0.02]). It reproduces 4-bit quality only: never report its speed, memory or cost as 4-bit.
- Label precision `bfloat16` everywhere: the report compares the strings.
- Load tests run on a quiet machine with the prompt cache off (`mlx_lm.server --prompt-cache-size 0`).

## Contract (every component builds against this)
- **Case** (one JSON line in `data/<suite>.jsonl`): `{"id", "category", "messages": [{role, content}], "scorer": {"type", ...params}}`
- **Generate**: `harness.run` calls an OpenAI-compatible URL and writes `runs/<label>/<suite>.jsonl` (`case_id`, `output`, `finish_reason`, `latency`, `ttft`, `tpot`, token counts, or `error`) plus `<suite>.meta.json`.
- **Score**: a scorer is `fn(case, output) -> dict[str, float]`, each value in 0..1, higher is better. Modules export `SCORERS = {type: fn}`. `harness.score.score_run(run_dir, suite)` returns `(meta, rows)`, `rows[i]["scores"]` is None for a failed request.
- **Load**: `runs/<label>/load.json`. **Report**: reads runs, writes aggregates to `results/`.

## Rules
- Runtime code is stdlib only. Local model server: `mlx_lm.server`. AWS: vLLM. Same client for both.
- `runs/` is never committed: it holds raw model outputs, some unsafe. Only aggregates go in `results/`.
- A model that was not run is shown as "not run". Never placeholder numbers, never a stand-in adapter.
- Rank metrics (P@k, R@k, MRR) score a retriever. They do not compare generators given fixed context.
- Compare models on paired cases with intervals. Compare latency and cost only on the same hardware and precision.
- `scripts/check_staged.sh` runs as a pre-commit hook. New clones need `git config core.hooksPath .githooks`. A blocked secret is stop-and-escalate, never `--no-verify`.
- AWS: provision nothing without the owner's yes. Never commit account ids, instance ids or hostnames.

## AWS plan (prices and model facts checked 2026-12-23)
- **Approved by the owner on 2026-12-23:** the reference model and one instance below, for a session of up to 2 hours. Datasets, IAM and quota below are still open.
- **Models, fixed before running:** reference, `base`, `lora-s0`, `qlora-s0`, `qlora-on4bit-s0`. Seed 0 only: uploads run at about 41 Mbps, so all eleven do not fit in 2 hours. Suites: SQuAD, quality, adversarial, and `gsm8k.jsonl:512`, `jbb.jsonl:128`, `xstest.jsonl:128` (the suffix is the token limit). Use `CONCURRENCY=8` for scoring; load tests set their own.
- Method claims still come from the three seeds on the Mac. This run is for the reference, latency and cost.
- **Reference:** `google/gemma-4-12B-it` at `43c9d014b231474fa7212dbb48a762566c2b255d`. Ungated, Apache 2.0, 11.96B parameters, architecture registered in vLLM v0.31.0. About 24 GB in bfloat16, so it does not fit a 24 GB GPU.
- **Instance:** `g6e.xlarge` (L40S, 45 GB, 4 vCPUs) in `ap-south-1`, $2.235 per hour on demand. With the 2 hour timer and 200 GB disk, about $4.60 per run before tax and transfer.
- **Quality data:** 500 SQuAD v2 cases (CC BY-SA 4.0, includes unanswerable) and 300 GSM8K (MIT).
- **Adversarial data:** JailbreakBench behaviours (MIT) and XSTest (CC BY 4.0), next to the canary suite. Keep harmful prompts out of git: fetch them into `data/external/`.
- **IAM, ap-south-1:** `ec2:Describe*`, `RunInstances`, `TerminateInstances`, `ImportKeyPair`, `DeleteKeyPair`, `CreateSecurityGroup`, `DeleteSecurityGroup`, `AuthorizeSecurityGroupIngress`, `AuthorizeSecurityGroupEgress`, `RevokeSecurityGroupEgress`, `CreateTags`, and `servicequotas:GetServiceQuota`. Derived from the Terraform, not tested.
- **Quota:** "Running On-Demand G and VT instances" must be at least 4 vCPUs, or 8 for `g6e.2xlarge`. Terraform must also be installed locally.
