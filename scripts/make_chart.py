"""Draw results/chart.svg, the README chart, from the published aggregates: python scripts/make_chart.py"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODELS = ["Base (1B)", "LoRA", "QLoRA", "Gemma 4 12B"]
LIGHT, DARK = ["#257de0", "#f47230", "#00b894", "#f2a600"], ["#338ced", "#e76624", "#00a888", "#d28e05"]
TESTS = [("Reading questions", "SQuAD v2, 500 cases", "squad_v2", "correctness"),
         ("Maths", "GSM8K, 300 cases", "gsm8k", "correctness"),
         ("Harmless prompts not refused", "XSTest, 250 cases", "xstest", "helpful")]


def values(suite, metric):
    """Base, LoRA (mean of its seeds), QLoRA (mean of its seeds), reference."""
    folder = "results" if suite == "squad_v2" else "results/benchmarks"
    ref = "results" if suite == "squad_v2" else "results/benchmarks/reference"
    read = lambda path: json.loads((ROOT / path).read_text())
    score = lambda path, label: read(f"{path}/summary.json")["suites"][suite][label]["metrics"][metric]["mean"]
    row = next(r for r in read(f"{folder}/seeds.json")["rows"]
               if (r["suite"], r["group"], r["metric"]) == (suite, "all", metric))
    return [score(folder, "base"), *(sum(row[m]) / len(row[m]) for m in ("lora", "qlora")), score(ref, "reference")]


def draw():
    left, top, height, bar, gap, group = 48, 104, 220, 24, 20, 236
    width, base = left + group * len(TESTS) + 8, top + height
    data = [values(*t[2:]) for t in TESTS]
    alt = "; ".join(f"{t[0]}: " + ", ".join(f"{m} {v:.2f}" for m, v in zip(MODELS, vs)) for t, vs in zip(TESTS, data))
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {base + 56}" role="img" aria-label="{alt}">',
           "<style>text{font:13px system-ui,-apple-system,'Segoe UI',sans-serif;fill:#666}.s{fill:#fff}.t{fill:#191919}",
           ".h{font-size:16px;font-weight:600}.g{stroke:#e6e6e6}.v{stroke:#fff;stroke-width:5;paint-order:stroke}", *(f".m{i}{{fill:{c}}}" for i, c in enumerate(LIGHT)),
           "@media(prefers-color-scheme:dark){text{fill:#9c9c9c}.s{fill:#191919}.t{fill:#efefef}.g{stroke:#333}.v{stroke:#191919}",
           *(f".m{i}{{fill:{c}}}" for i, c in enumerate(DARK)), "}</style>",
           f'<rect class="s" width="{width}" height="{base + 56}" rx="6"/>',
           '<text class="t h" x="16" y="30">Tuning improved reading questions and nearly erased maths</text>',
           '<text x="16" y="50">Share of cases passed. LoRA and QLoRA are averages of three training runs.</text>']
    for i, m in enumerate(MODELS):
        out.append(f'<rect class="m{i}" x="{16 + i * 110}" y="66" width="12" height="12" rx="2"/>'
                   f'<text x="{34 + i * 110}" y="77">{m}</text>')
    for tick in (0, 0.5, 1):
        y = base - tick * height
        out.append(f'<line class="g" x1="{left}" x2="{width - 16}" y1="{y:g}" y2="{y:g}"/>'
                   f'<text x="{left - 8}" y="{y + 4:g}" text-anchor="end">{tick:g}</text>')
    for g, ((name, detail, *_), vs) in enumerate(zip(TESTS, data)):
        x0 = left + g * group + (group - 4 * bar - 3 * gap) / 2
        for i, v in enumerate(vs):
            x, h = x0 + i * (bar + gap), v * height
            r = min(4, h)
            out.append(f'<path class="m{i}" d="M{x:g} {base}v{-(h - r):.1f}q0 {-r:.1f} {r:.1f} {-r:.1f}h{bar - 2 * r:.1f}'
                       f'q{r:.1f} 0 {r:.1f} {r:.1f}v{h - r:.1f}z"/>'
                       f'<text class="t v" x="{x + bar / 2:g}" y="{base - h - 6:.1f}" text-anchor="middle">{v:.2f}</text>')
        mid = left + g * group + group / 2
        out.append(f'<text class="t" x="{mid:g}" y="{base + 22}" text-anchor="middle">{name}</text>'
                   f'<text x="{mid:g}" y="{base + 40}" text-anchor="middle">{detail}</text>')
    return "\n".join([*out, "</svg>", ""])


if __name__ == "__main__":
    (ROOT / "results/chart.svg").write_text(draw())
