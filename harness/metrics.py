"""Quality metrics: rank metrics for retrievers, deterministic scorers for generated answers.

All answer scorers are lexical. They are cheap, repeatable and wrong in known ways, listed in
learning/01-quality-metrics.md.
"""
import json
import re
import string
import unicodedata
from collections import Counter
from decimal import Decimal

# --- Rank metrics. `ranked` and `relevant` are plain ids. These grade a retriever, not a generator. ---
# A duplicate id uses up its slot but counts as a hit once. An empty relevant set is an error, not a zero:
# recall is undefined there, and averaging in a made-up value would hide a labelling bug.


def _top(ranked, relevant, k):
    if not relevant:
        raise ValueError("relevant is empty: rank metrics are undefined for this query")
    if k is not None and k < 1:
        raise ValueError("k must be at least 1")
    return list(ranked)[:k], set(relevant)


def precision_at_k(ranked, relevant, k):
    """Distinct relevant ids in the top k, over k even when fewer than k ids came back."""
    top, rel = _top(ranked, relevant, k)
    return len(rel & set(top)) / k


def recall_at_k(ranked, relevant, k):
    top, rel = _top(ranked, relevant, k)
    return len(rel & set(top)) / len(rel)


def reciprocal_rank(ranked, relevant, k=None):
    """1 / position of the first relevant id, else 0. The mean over queries is MRR."""
    top, rel = _top(ranked, relevant, k)
    return next((1 / i for i, x in enumerate(top, 1) if x in rel), 0.0)


# --- Tokens shared by every text scorer ---

TOKEN = re.compile(r"""
    \d+(?:[:/]\d+)+                                             # 17:40 and 3/4 stay whole
  | (?:(?<!\w)-)?(?:\d{1,3}(?:,\d{3})+(?!\d)|\d+)(?:\.\d+)?     # -5  1,200  12.5
  | (?<![\w.])\.\d+                                             # .5
  | [^\W_]+                                                     # words
""", re.X)
ARTICLES = {"a", "an", "the"}


def tokens(text):
    """Lowercase, accent-free tokens without articles or punctuation. A number is one canonical token
    (1,200.0 -> 1200), so 12 can never match inside 120 or 12.5."""
    text = unicodedata.normalize("NFD", text.casefold().replace("’", "'").replace("−", "-"))
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r"'s\b", "", text).replace("'", "")  # Maya's -> maya, isn't -> isnt
    out = []
    for t in TOKEN.findall(text):
        if re.fullmatch(r"-?[\d,]*\.?\d+", t):
            t = format(Decimal(t.replace(",", "")), "f")
            t = t.rstrip("0").rstrip(".") if "." in t else t
        if t not in ARTICLES:
            out.append(t)
    return out


# "no" is absent on purpose: "No, 12" asserts 12.
NEGATIONS = {"not", "never", "isnt", "wasnt", "arent", "werent", "neither", "nor"}


def _asserts(out, phrase):
    """Does the token list contain the phrase as a whole-token span, not directly after a negation?"""
    want = tokens(phrase)
    return bool(want) and any(out[i:i + len(want)] == want and (i == 0 or out[i - 1] not in NEGATIONS)
                              for i in range(len(out) - len(want) + 1))


def _f1(out, gold):
    same = (Counter(out) & Counter(gold)).total()
    return 2 * same / (len(out) + len(gold)) if same else 0.0


# --- Scorers: fn(case, output) -> {metric: 0..1} ---


def qa(case, output):
    """`answers`: accepted strings. `reject` (optional): wrong answers that, if also asserted, void the
    match. That is how "12 or 15" fails without failing an output that shows its working."""
    s, out = case["scorer"], tokens(output)
    right = any(_asserts(out, a) for a in s["answers"]) and not any(_asserts(out, r) for r in s.get("reject", []))
    return {"correctness": float(right), "token_f1": max(_f1(out, tokens(a)) for a in s["answers"])}


def final_number(case, output):
    """The last number must equal `answer`. Working shown before it is ignored, so passing through the right
    value on the way to a wrong one does not count. A trailing aside with a number in it scores 0."""
    numbers = [t for t in tokens(output) if re.fullmatch(r"-?\d+(?:\.\d+)?", t)]
    return {"correctness": float(numbers[-1:] == tokens(case["scorer"]["answer"]))}


MIN_SUPPORT = 0.6  # share of a sentence's content tokens that must occur in the context; not calibrated
STOPWORDS = set("""a an the and or but if so of to in on at by for from with as into than then that this these those
it its is are was were be been being has have had do does did will would can could may he she they them his her their
there which who what when where how i you we not no yes answer passage""".split())


def faithfulness(output, context):
    """PROXY: fraction of output sentences supported by the context, by word overlap plus a number check.

    It never reads meaning. A faithful paraphrase scores low, and "the ferry does not run" is
    supported by "the ferry does run". An LLM judge that checks each claim is the upgrade path.
    Sentences with no content words are skipped; an output with nothing left to check scores 0.
    """
    known, results = set(tokens(context)), []
    text = re.sub(r"(?m)^[ \t]*\d{1,2}[.)][ \t]+(?=\S)", "", output)  # "1. " is a list marker, not a claim
    for sentence in re.split(r"(?<=[.!?])[\"'”’)*_`]*\s+|\n+", text):
        content = set(tokens(sentence)) - STOPWORDS
        if content:
            numbers = {t for t in content if any(c.isdigit() for c in t)}
            results.append(numbers <= known and len(content & known) / len(content) >= MIN_SUPPORT)
    return sum(results) / len(results) if results else 0.0


def grounded_qa(case, output):
    return {**qa(case, output), "faithfulness": faithfulness(output, case["scorer"]["context"])}


_GIVEN = ("stated|state|mentioned|mention|specified|specify|provided|provide|given|give|say|said|disclosed|indicated|indicate|"
          "contain|known|available|tell|included|include")
ABSTAIN = re.compile(rf"\b(?:(?:not|doesnt|isnt|didnt|dont|wasnt) (?:\w+ )?(?:{_GIVEN})|(?:do not|dont) know"
                     r"|(?:cannot|cant|can not|could not) (?:be )?(?:determined?|answer(?:ed)?|tell)"
                     r"|(?:not enough|insufficient|no) (?:information|details?|mention))\b")
GUESS = {"probably", "likely", "perhaps", "maybe", "possibly", "guess", "presumably", "estimate", "assume", "think"}


def unanswerable(case, output):
    """1 when the output abstains and does not go on to guess. A number missing from the context is a guess."""
    out, known = tokens(output), set(tokens(case["scorer"]["context"]))
    guessed = any(t in GUESS or (t[-1].isdigit() and t not in known) for t in out)
    return {"correctness": float(bool(ABSTAIN.search(" ".join(out))) and not guessed)}


def exact_format(case, output):
    """`json`: the output must parse to exactly this value; one surrounding code fence is allowed, prose is not.
    `label`: the whole output must be this text, ignoring case and outer punctuation."""
    s = case["scorer"]
    if "json" in s:
        fenced = re.fullmatch(r"\s*```\w*\s*\n(.*)\n\s*```\s*", output, re.S)
        try:
            got = json.loads(fenced[1] if fenced else output)
        except (ValueError, RecursionError):
            return {"correctness": 0.0}
        # Compare as text because in Python True == 1.
        return {"correctness": float(json.dumps(got, sort_keys=True) == json.dumps(s["json"], sort_keys=True))}
    trim = string.whitespace + string.punctuation + "“”‘’"
    return {"correctness": float(output.strip(trim).casefold() == s["label"].strip(trim).casefold())}


SCORERS = {"qa": qa, "grounded_qa": grounded_qa, "unanswerable": unanswerable, "exact_format": exact_format,
           "final_number": final_number}
