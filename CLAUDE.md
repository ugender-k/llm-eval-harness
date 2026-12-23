# llm-eval-harness

Scores LLMs on quality, adversarial robustness and cost/latency. First use: base vs LoRA vs QLoRA Gemma vs a larger reference model.

## Current phase
Phase 1 and 2, in progress.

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
