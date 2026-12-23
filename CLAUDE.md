# llm-eval-harness

Scores LLMs on quality, adversarial robustness and cost/latency. First use: base vs LoRA vs QLoRA Gemma vs a larger reference model.

## Current phase
Phases 1 and 2 are done for the base model. Phases 3 and 4 are built but nothing has been launched. Phase 5's generator works; its LoRA, QLoRA and reference columns are "not run".

## Known state (2026-12-23)
- Pilot: `google/gemma-3-1b-it`, bfloat16, mlx-lm. Quality, adversarial and load runs exist in local `runs/base/`.
- Scores were checked by hand against every output. Repeat this for each new model: the scorers are phrase-based.
- `grounded_qa` is saturated (18/18). The pilot suites cannot separate similar models.
- Terraform validates and shellcheck is clean. Terraform is not installed on the dev machine, so both ran in containers. Monitoring starts and loads its dashboard. Bootstrap, quota, capacity and real teardown are untested.
- The current AWS identity cannot launch instances, read quotas or read prices.

## Waiting on the owner
1. Where the LoRA and QLoRA adapters are, and their exact base model. If it is not Gemma 3 1B, rerun the base.
2. Benchmark datasets to replace or extend the pilot suites.
3. Reference model (ungated: the AWS path carries no token) and whether to add a judge model.
4. AWS launch permission, GPU quota, instance type and a spending cap.
5. Creating the public GitHub repository. Commits are local only.

## Decisions
- Deterministic scorers first. A judge model must not be a model under test, and needs checking against hand labels.
- Rank metrics were written fresh on plain ids. No code or data comes from private projects.
- Serve LoRA and QLoRA merged into the same base at the same precision. Otherwise precision is confounded with training method.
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
