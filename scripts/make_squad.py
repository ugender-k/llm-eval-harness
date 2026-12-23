"""Build chat-format train/valid files from SQuAD v2 (CC BY-SA 4.0) in data/external/squad/.

  python scripts/make_squad.py --train-json data/external/squad/train-v2.0.json --tokenizer <model path>

The prompt wording matches the grounded_qa suite, so the same scorers apply. The official dev file is
left untouched here: it is reserved for the held-out suite.
"""
import argparse
import json
import random
from pathlib import Path

PROMPT = ("Read the passage and answer the question in a few words. If the passage does not give the answer, "
          "reply exactly: Not stated\n\nPassage: {}\n\nQuestion: {}")
ABSTAIN = "Not stated"


def examples(article):
    for para in article["paragraphs"]:
        for qa in para["qas"]:
            answer = ABSTAIN if qa["is_impossible"] else qa["answers"][0]["text"]
            yield {"messages": [{"role": "user", "content": PROMPT.format(para["context"], qa["question"].strip())},
                                {"role": "assistant", "content": answer}]}


def split(articles, n_train, n_valid, fits, seed=0, valid_share=0.05):
    """Split by article, because one passage has many questions. `fits` drops over-length examples: the
    trainer would cut them at the end, which is where the answer is."""
    rng = random.Random(seed)
    articles = sorted(articles, key=lambda a: a["title"])
    rng.shuffle(articles)
    cut = max(1, round(len(articles) * valid_share))
    out = []
    for part, n in ((articles[cut:], n_train), (articles[:cut], n_valid)):
        pool = [e for a in part for e in examples(a)]
        rng.shuffle(pool)
        kept = []
        for e in pool:
            if len(kept) == n:
                break
            if fits(e):
                kept.append(e)
        if len(kept) < n:
            raise ValueError(f"wanted {n} examples, only {len(kept)} fit")
        out.append(kept)
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--train-json", required=True)
    p.add_argument("--tokenizer", required=True)
    p.add_argument("--n-train", type=int, default=8000)
    p.add_argument("--n-valid", type=int, default=400)
    p.add_argument("--max-tokens", type=int, default=512)
    a = p.parse_args()
    from transformers import AutoTokenizer  # comes with the mlx group
    tok = AutoTokenizer.from_pretrained(a.tokenizer)
    seen = []

    def fits(e):
        seen.append(len(tok.apply_chat_template(e["messages"], return_dict=False)))
        return seen[-1] <= a.max_tokens

    parts = split(json.loads(Path(a.train_json).read_text())["data"], a.n_train, a.n_valid, fits)
    for name, rows in zip(("train", "valid"), parts):
        path = Path(a.train_json).parent / f"{name}.jsonl"
        path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
        none = sum(r["messages"][1]["content"] == ABSTAIN for r in rows)
        print(f"{path}: {len(rows)} examples, {none} unanswerable")
    seen.sort()
    print(f"tokens: median {seen[len(seen) // 2]}, p95 {seen[int(len(seen) * .95)]}, max {seen[-1]}; "
          f"dropped {sum(n > a.max_tokens for n in seen)} of {len(seen)} over {a.max_tokens}")


if __name__ == "__main__":
    main()
