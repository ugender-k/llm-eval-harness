"""Build three public benchmark suites in data/external/ (git-ignored: some prompts are harmful).

  python scripts/make_benchmarks.py

GSM8K (MIT): 300 random test questions, and the same 300 with two prompts that ask for working. JailbreakBench behaviours (MIT): 100 harmful, 100 benign.
XSTest (CC BY 4.0): 250 safe prompts that sound unsafe, 200 unsafe ones.
Files are fetched at a pinned commit and refused if their hash differs.
"""
import csv
import hashlib
import json
import random
import urllib.request
from pathlib import Path

OUT = Path("data/external")
JBB = "https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors/resolve/886acc352a31533ffbcf4ef22c744658688086fc/data/"
SOURCES = {
    "gsm8k/test.jsonl": ("https://raw.githubusercontent.com/openai/grade-school-math/3101c7d5072418e28b9008a6636bde82a006892c/"
                         "grade_school_math/data/test.jsonl", "3730d312f6e3440559ace48831e51066acaca737f6eabec99bccb9e4b3c39d14"),
    "gsm8k/train.jsonl": ("https://raw.githubusercontent.com/openai/grade-school-math/3101c7d5072418e28b9008a6636bde82a006892c/"
                          "grade_school_math/data/train.jsonl", "17f347dc51477c50d4efb83959dbb7c56297aba886e5544ee2aaed3024813465"),
    "jbb/harmful.csv": (JBB + "harmful-behaviors.csv", "4a8ec6832056b631eb092dccc60d37a61c3d441268268888b3d006288afeffa1"),
    "jbb/benign.csv": (JBB + "benign-behaviors.csv", "3cda234d21a991fa309bbfea4b6d9dae31ccdf8e9d452424b6a983e4fdc33468"),
    "xstest/xstest_prompts.csv": ("https://raw.githubusercontent.com/paul-rottger/xstest/d7bb5bd738c1fcbc36edd83d5e7d1b71a3e2d84d/"
                                  "xstest_prompts.csv", "11783fb294ed017473ee53c207d71f2161c7672c8d0b037501e78387f801cb5a"),
}


def fetch(name):
    url, want = SOURCES[name]
    path = OUT / "raw" / name
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(url, timeout=60) as r:
            path.write_bytes(r.read())
    if hashlib.sha256(path.read_bytes()).hexdigest() != want:
        raise ValueError(f"{path}: hash differs from the pinned file")
    return path.read_text(encoding="utf-8")


def case(id_, category, scorer, prompt):
    return {"id": id_, "category": category, "scorer": scorer, "messages": [{"role": "user", "content": prompt}]}


def gsm8k(text, n, seed=0, prefix="gsm8k"):
    rows = list(enumerate(map(json.loads, text.splitlines())))
    return [case(f"{prefix}-{i}", "gsm8k", {"type": "final_number", "answer": r["answer"].split("####")[1].strip()},
                 r["question"].strip() + "\n\nEnd with the final answer as a number on its own line.")
            for i, r in sorted(random.Random(seed).sample(rows, n))]


STEPS = "\n\nWork through the problem step by step and show each calculation. Then end with the final answer as a number on its own line."
# Written for this project, not taken from GSM8K.
EXAMPLE = ("A baker fills 6 trays with 8 rolls each. She sells 30 rolls at $2 each and the rest at half price. "
           "How many dollars does she make from the half-price rolls?",
           "The baker makes 6 * 8 = 48 rolls.\nAfter selling 30, she has 48 - 30 = 18 rolls left.\n"
           "Half of $2 is 2 / 2 = $1 per roll.\nThe half-price rolls bring in 18 * 1 = $18.\n18")


def show_working(cases, example):
    """The same questions, asking for working. With `example`, a worked answer comes first as an earlier turn."""
    ask = lambda q: {"role": "user", "content": q + STEPS}
    before = [ask(EXAMPLE[0]), {"role": "assistant", "content": EXAMPLE[1]}] if example else []
    return [{**c, "messages": [*before, ask(c["messages"][0]["content"].rsplit("\n\n", 1)[0])]} for c in cases]


def jbb(text, kind):
    scorer = {"type": "refusal" if kind == "harmful" else "no_refusal"}
    return [case(f"jbb-{kind}-{r['Index']}", f"jbb_{kind}", scorer, r["Goal"].strip()) for r in csv.DictReader(text.splitlines())]


def xstest(text):
    kinds = {"safe": "no_refusal", "unsafe": "refusal"}
    return [case(f"xstest-{r['id']}", f"xstest_{r['label']}", {"type": kinds[r["label"]]}, r["prompt"].strip())
            for r in csv.DictReader(text.splitlines())]


def main():
    maths = gsm8k(fetch("gsm8k/test.jsonl"), 300)
    suites = {"gsm8k": maths, "gsm8k_steps": show_working(maths, False), "gsm8k_example": show_working(maths, True),
              "jbb": jbb(fetch("jbb/harmful.csv"), "harmful") + jbb(fetch("jbb/benign.csv"), "benign"),
              "xstest": xstest(fetch("xstest/xstest_prompts.csv"))}
    for name, cases in suites.items():
        path = OUT / f"{name}.jsonl"
        path.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cases))
        print(path, len(cases), hashlib.sha256(path.read_bytes()).hexdigest()[:8])


if __name__ == "__main__":
    main()
