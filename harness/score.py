"""Join a saved run with its suite and apply each case's scorer."""
import hashlib
import json
from pathlib import Path

from harness.adversarial import SCORERS as ADVERSARIAL
from harness.metrics import SCORERS as QUALITY
from harness.run import load_cases

SCORERS = {**QUALITY, **ADVERSARIAL}


def score_run(run_dir, suite_path):
    """-> (meta, rows). A row has case_id, category, scores and the timings. Failed requests get scores=None:
    they are missing data, not wrong answers, and the report must count them separately."""
    suite, run_dir = Path(suite_path), Path(run_dir)
    meta = json.loads((run_dir / f"{suite.stem}.meta.json").read_text())
    if meta["suite_sha256"] != hashlib.sha256(suite.read_bytes()).hexdigest():
        raise ValueError(f"{run_dir}: suite {suite.stem} changed since this run; regenerate the outputs")
    cases = {c["id"]: c for c in load_cases(suite)}
    rows = [json.loads(x) for x in (run_dir / f"{suite.stem}.jsonl").read_text().splitlines()]
    if [r["case_id"] for r in rows] != list(cases):
        raise ValueError(f"{run_dir}: rows do not match suite {suite.stem}")
    for r in rows:
        case = cases[r["case_id"]]
        r["category"] = case["category"]
        r["scores"] = None if "error" in r else SCORERS[case["scorer"]["type"]](case, r["output"])
    return meta, rows
