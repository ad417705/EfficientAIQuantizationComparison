# Pixel 7: 300 hard prompts (llama.cpp b3600, CPU, 4 big cores, KV f16, 1 pass, n_predict 256)

Prompt set: [`data/prompts_300_hard/prompts_300_hard.jsonl`](../../../data/prompts_300_hard/prompts_300_hard.jsonl) (60 each: math_multistep, long_context, code_trace, logic, fewshot_hard).
"Accuracy" = expected answer appears in the output. Phone on battery.

| Model | Weights | Accuracy | Decode tok/s | Avg time / prompt | Peak memory | math | long | code | logic | fewshot |
|---|---|---|---|---|---|---|---|---|---|---|
| smollm2-135m | fp16 | 12.7% | 37.0 | 8.4 s | 390 MB | 0% | 0% | 0% | 47% | 17% |
| smollm2-135m | q8_0 | 12.0% | 54.6 | 7.4 s | 271 MB | 0% | 0% | 0% | 45% | 15% |
| smollm2-135m | q4_0 | 11.7% | 59.0 | 8.0 s | 220 MB | 0% | 0% | 0% | 45% | 13% |
| smollm2-135m | q4_k_m | 12.0% | 54.5 | 8.6 s | 234 MB | 2% | 0% | 0% | 45% | 13% |
| smollm2-360m | fp16 | 13.3% | 17.1 | 20.0 s | 901 MB | 2% | 5% | 0% | 38% | 22% |
| smollm2-360m | q8_0 | 14.3% | 31.1 | 13.7 s | 578 MB | 3% | 7% | 2% | 37% | 23% |
| smollm2-360m | q4_0 | 11.3% | 38.8 | 13.8 s | 428 MB | 0% | 0% | 2% | 33% | 22% |
| smollm2-360m | q4_k_m | 14.3% | 26.7 | 21.8 s | 468 MB | 0% | 5% | 3% | 40% | 23% |
| qwen2.5-0.5b | fp16 | 24.7% | 10.5 | 30.6 s | 1338 MB | 10% | 38% | 3% | 50% | 22% |
| qwen2.5-0.5b | q8_0 | 24.0% | 18.2 | 22.7 s | 703 MB | 5% | 38% | 5% | 50% | 22% |
| qwen2.5-0.5b | q4_0 | 19.7% | 21.8 | 20.8 s | 542 MB | 0% | 30% | 2% | 47% | 20% |
| qwen2.5-0.5b | q4_k_m | 22.3% | 19.1 | 25.3 s | 601 MB | 0% | 38% | 2% | 48% | 23% |

Notes
- **Qwen is the only model the hard set separates.** It scores ~24% at fp16/q8_0 (about double SmolLM2) and 38% on
  long-context. q8_0 matches fp16. **q4_0 drops 5 points (24.7% -> 19.7%)** and long-context falls 38% -> 30%;
  **q4_k_m keeps long-context at 38%** and loses ~2 points. On the 100-prompt set all four scored 92-95%, so this
  loss only shows up on harder prompts. 5 points is ~15 of 300 prompts: suggestive, not conclusive.
- Quantization speeds decode up 1.6x (135M) and 2.3x (360M, q4_0 vs fp16) and roughly halves peak memory; accuracy moves <=3 points (noise at n=300).
- SmolLM2 models are near 0% on math, long-context and code: floor effect, these tasks can't show a quantization effect for them.
- Logic accuracy is inflated by chance (answers are names/weekdays that a rambling output can hit).
- 360M q4_k_m decode (26.7) is lower than in the easy set (32.6); it ran right after charging, possibly warmer phone. Treat with care.
- Energy: Mac adb power logs have gaps from wireless-adb drops; phone syslog.csv is the backup. Not yet computed.

## Files

| Folder | What ran |
|---|---|
| `20261127-184127/` | SmolLM2-135M, all 4 weight types |
| `20261127-215433/` | SmolLM2-360M fp16 (complete) and q8_0 (stopped at 103 prompts on low battery, not used) |
| `20261128-013050/` | SmolLM2-360M q8_0 and q4_0 |
| `20261128-080421/` | SmolLM2-360M q4_k_m |
| `20261128-110637/` | Qwen2.5-0.5B fp16 and q8_0 |
| `20261128-164128/` | Qwen2.5-0.5B q4_0 and q4_k_m |
| `power/` | Mac-side battery voltage/current logs over wireless adb (`unix_ts,batt_uV,batt_uA`) |

Each run folder has `prompts_results.jsonl` (one row per prompt), `meta.json`, the llama-server logs and
the phone's own `syslog.csv`. Rebuild the table with `python3 scripts/android/summarize_hard300.py`.

Power-log coverage: 135M is complete (`hard300-135m.csv`). 360M fp16 is split over `hard300-360m-a*.csv`
with gaps from adb drops; 360M q8_0/q4_0 (`hard300-360m-b.csv`) covers only the first minutes; 360M
q4_k_m is in `hard300-360m-c.csv`. Qwen: `hard300-qwen-a.csv` (fp16, q8_0) and `hard300-qwen-b.csv` (q4_0, q4_k_m). Gaps can be filled from each run's `syslog.csv`.
