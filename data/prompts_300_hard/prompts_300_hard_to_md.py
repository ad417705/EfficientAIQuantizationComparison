"""Render data/prompts_300_hard.jsonl as readable Markdown.

    python3 data/prompts_300_hard/prompts_300_hard_to_md.py data/prompts_300_hard/prompts_300_hard.jsonl data/prompts_300_hard/prompts_300_hard.md
"""
import json, collections, sys
src, dst = sys.argv[1], sys.argv[2]
rows = [json.loads(l) for l in open(src)]
TITLE = {"math_multistep": "Multi-step math word problems", "long_context": "Long-context shipping logs",
         "code_trace": "Python code tracing", "logic": "Logic puzzles", "fewshot_hard": "16-shot algorithmic tasks"}
by = collections.defaultdict(list)
for r in rows: by[r["category"]].append(r)
o = ["# The 300 long, hard test prompts", "",
     "Source: `data/prompts_300_hard/prompts_300_hard.jsonl` (built by `data/prompts_300_hard/make_prompts_hard.py`). Each prompt is sent as-is; "
     "the answer counts as correct if the expected answer appears in the output. Every expected answer is computed "
     "by the generator (code is executed, logic puzzles are brute-forced to a unique solution).", "",
     "Long-context prompts are shortened here: the first 3 log lines are shown, then the question. The JSONL has the full text.", ""]
for cat, rs in by.items():
    chars = [len(r["prompt"]) for r in rs]
    o += [f"## {TITLE[cat]} ({len(rs)} prompts, about {sum(chars)//len(chars)//4} tokens on average)", ""]
    for r in rs:
        p = r["prompt"]
        if cat == "long_context":
            head, rest = p.split("\n\n", 1)
            log, q = rest.rsplit("\n\nQ: ", 1)
            lines = log.split("\n")
            p = head + "\n\n" + "\n".join(lines[:3]) + f"\n… ({len(lines) - 3} more log lines) …\n\nQ: " + q
        o += [f"**{r['id'] + 1}.** _{r['task']}_", "", "```", p, "```", f"Expected: **{r['answer']}**", ""]
open(dst, "w").write("\n".join(o))
