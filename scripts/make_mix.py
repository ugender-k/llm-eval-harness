"""Mix worked maths into the SQuAD training data: data/external/mixed/{train,valid}.jsonl.

  python scripts/make_mix.py questions                     # GSM8K train questions, as a suite for harness.run
  python scripts/make_mix.py mix --tokenizer <model path>  # after the base model has answered them

The maths answers are the base model's own, kept only when correct and complete. That rehearses what the base
already does. GSM8K's reference solutions would teach a different style.
"""
import argparse
import json
import random
import shutil
from pathlib import Path

from harness.score import score_run
from scripts.make_benchmarks import OUT, fetch, gsm8k

SUITE = OUT / "gsm8k_train.jsonl"
RUN = Path("runs/base-maths-answers")


def rehearsal(cases, rows):
    """Chat examples from answers that are right and ended by themselves."""
    by_id = {c["id"]: c for c in cases}
    return [{"messages": [*by_id[r["case_id"]]["messages"], {"role": "assistant", "content": r["output"].strip()}]}
            for r in rows if r["scores"] and r["scores"]["correctness"] == 1 and r["finish_reason"] == "stop"]


def mix(squad, maths, n_maths, batch=4, seed=0):
    """Replace the last n_maths SQuAD rows with maths. Each block of `batch` rows holds one kind only."""
    if len(maths) < n_maths or n_maths % batch or len(squad) % batch:
        raise ValueError(f"need {n_maths} maths rows in blocks of {batch}, have {len(maths)}")
    rng = random.Random(seed)
    rows = squad[:len(squad) - n_maths] + rng.sample(maths, n_maths)
    blocks = [rows[i:i + batch] for i in range(0, len(rows), batch)]
    rng.shuffle(blocks)
    return [r for b in blocks for r in b]


def read(path):
    return [json.loads(line) for line in open(path)]


def question(text):
    return " ".join(text.rsplit("\n\n", 1)[0].lower().split())


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("step", choices=("questions", "mix"))
    p.add_argument("--tokenizer")
    p.add_argument("--n-questions", type=int, default=4000)
    p.add_argument("--n-maths", type=int, default=2000)
    a = p.parse_args()
    if a.step == "questions":
        cases = gsm8k(fetch("gsm8k/train.jsonl"), a.n_questions, prefix="gsm8k-train")
        SUITE.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cases))
        return print(SUITE, len(cases))
    from transformers import AutoTokenizer  # comes with the mlx group
    tok = AutoTokenizer.from_pretrained(a.tokenizer)
    maths = rehearsal(read(SUITE), score_run(RUN, SUITE)[1])
    fits = [e for e in maths if len(tok.apply_chat_template(e["messages"], return_dict=False)) <= 512]
    test = {question(c["messages"][0]["content"]) for c in read(OUT / "gsm8k.jsonl")}
    clean = [e for e in fits if question(e["messages"][0]["content"]) not in test]
    print(f"maths: {len(maths)} right and complete, {len(fits)} fit, {len(clean)} not in the test suite")
    rows = mix(read(OUT / "squad/train.jsonl"), clean, a.n_maths)
    (OUT / "mixed").mkdir(exist_ok=True)
    (OUT / "mixed/train.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    shutil.copy(OUT / "squad/valid.jsonl", OUT / "mixed/valid.jsonl")
    print(f"mixed: {len(rows)} rows, {a.n_maths} maths")


if __name__ == "__main__":
    main()
