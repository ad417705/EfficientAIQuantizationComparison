#!/usr/bin/env python3
"""Energy per answer for a 300-hard-prompt run on the Pi 5.
For each (model, quant) it averages the PMIC power samples that fall inside each prompt's
[unix_ts - wall_ms, unix_ts] window, then reports mean power and joules per prompt.
Usage: python3 scripts/pi5/energy_hard300.py results/pi5/prompts_300_hard/<stamp>"""
import bisect, csv, json, sys
from collections import defaultdict
from pathlib import Path

run = Path(sys.argv[1])
ts, pw = [], []
for r in csv.DictReader(open(run / "power.csv")):
    try:
        ts.append(float(r["unix_ts"])); pw.append(float(r["power_mW"]))
    except (ValueError, KeyError):
        pass
acc = defaultdict(lambda: [0, 0.0, 0.0, 0.0, 0])   # n, joules, seconds, gen_tokens, correct
for line in open(run / "prompts_results.jsonl"):
    d = json.loads(line)
    end = d["unix_ts"]; dur = d["wall_ms"] / 1000; start = end - dur
    i, j = bisect.bisect_left(ts, start), bisect.bisect_right(ts, end)
    s = pw[i:j] or pw[max(0, i - 1):i + 1]
    p = sum(s) / len(s) / 1000
    a = acc[(d["model"], d["quant"])]
    a[0] += 1; a[1] += p * dur; a[2] += dur; a[3] += d["gen_tokens"]; a[4] += d["correct"]
print("model,quant,prompts,acc,power_W,J_per_prompt,J_per_gen_token,J_per_correct")
for (m, q), (n, J, sec, tok, c) in sorted(acc.items()):
    print(f"{m},{q},{n},{100*c/n:.1f},{J/sec:.2f},{J/n:.1f},{J/tok:.3f},{(J/c if c else float('nan')):.1f}")
