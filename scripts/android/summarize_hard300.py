"""Print one table per prompt set (300 hard prompts, 100 prompts) from every complete run.

Reads results/<device>/prompts_*/<stamp>/prompts_results.jsonl (and the older results/<device>/prompts/).
A model x weight-type set counts only if it has all 300 rows; the latest complete run wins.

    python3 scripts/android/summarize_hard300.py                 # Pixel 7 (results/android)
    python3 scripts/android/summarize_hard300.py results/pi5
"""
import collections
import glob
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HARD = {"math_multistep", "long_context", "code_trace", "logic", "fewshot_hard"}


def main():
    base = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "results/android"
    sets = {"HARD (300 prompts, 1 pass)": {}, "EASY (100 prompts x 3 passes)": {}}
    for f in sorted(glob.glob(str(base / "prompts*/*/prompts_results.jsonl"))):
        g = collections.defaultdict(list)
        for line in open(f):
            x = json.loads(line)
            g[(x["model"], x["quant"])].append(x)
        for k, v in g.items():
            if len(v) != 300:
                continue                                   # pilots and partial runs
            hard = v[0]["category"] in HARD
            sets["HARD (300 prompts, 1 pass)" if hard else "EASY (100 prompts x 3 passes)"][k] = v
    for name, rows in sets.items():
        print(f"\n===== {name} =====")
        for (m, q), v in sorted(rows.items()):
            t = sum(x["gen_tokens"] or 0 for x in v)
            ms = sum(x["decode_ms"] or 0 for x in v)
            c = collections.defaultdict(list)
            for x in v:
                c[x["category"]].append(x["correct"])
            acc = 100 * sum(x["correct"] for x in v) / len(v)
            print(f"{m:24s} {q:7s} acc {acc:5.1f}%  decode {t / ms * 1000:5.1f} tok/s  "
                  f"avg {sum(x['wall_ms'] for x in v) / len(v) / 1000:5.1f}s  "
                  f"peak {max(x['peak_rss_mb'] or 0 for x in v):4.0f}MB  "
                  + " ".join(f"{k[:5]} {100 * sum(a) / len(a):.0f}%" for k, a in c.items()))


if __name__ == "__main__":
    main()
