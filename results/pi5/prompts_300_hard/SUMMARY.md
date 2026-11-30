# Raspberry Pi 5: 300 hard prompts (llama.cpp b3600, CPU, 4 threads, KV f16, 1 pass, n_predict 256)

Prompt set: [`data/prompts_300_hard/prompts_300_hard.jsonl`](../../../data/prompts_300_hard/prompts_300_hard.jsonl)
(60 each: math_multistep, long_context, code_trace, logic, fewshot_hard). Same runner, models and settings as the
Pixel 7 hard run (Android branch, `results/android/prompts_300_hard/`). "Accuracy" = expected answer appears in the output.
Run: 2026-11-28 23:29 to 2026-11-29, 3600/3600 prompts, `vcgencmd get_throttled` = `0x0` afterwards (no throttling or undervoltage).

| Model | Weights | Accuracy | Decode tok/s | Avg time / prompt | Peak memory | Power | J / prompt | J / correct answer | math | long | code | logic | fewshot |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| smollm2-135m | fp16 | 12.7% | 29.4 | 9.7 s | 390 MB | 7.10 W | 69 | 546 | 0% | 0% | 0% | 47% | 17% |
| smollm2-135m | q8_0 | 12.7% | 54.6 | 6.7 s | 270 MB | 6.61 W | 44 | 350 | 2% | 0% | 0% | 47% | 15% |
| smollm2-135m | q4_0 | 11.3% | 70.9 | 6.6 s | 220 MB | 6.69 W | 44 | 387 | 0% | 0% | 0% | 43% | 13% |
| smollm2-135m | q4_k_m | 12.3% | 62.7 | 7.0 s | 232 MB | 6.80 W | 48 | 388 | 2% | 0% | 0% | 47% | 13% |
| smollm2-360m | fp16 | 13.3% | 8.2 | 32.7 s | 886 MB | 6.57 W | 215 | 1609 | 2% | 5% | 0% | 38% | 22% |
| smollm2-360m | q8_0 | 14.0% | 18.7 | 19.2 s | 574 MB | 6.41 W | 123 | 879 | 2% | 5% | 0% | 40% | 23% |
| smollm2-360m | q4_0 | 13.3% | 28.4 | 16.8 s | 429 MB | 6.65 W | 112 | 838 | 0% | 0% | 3% | 42% | 22% |
| smollm2-360m | q4_k_m | 15.3% | 24.8 | 19.4 s | 468 MB | 6.87 W | 133 | 868 | 3% | 5% | 2% | 43% | 23% |
| qwen2.5-0.5b | fp16 | 24.7% | 6.0 | 46.3 s | 1219 MB | 6.10 W | 283 | 1145 | 10% | 38% | 3% | 50% | 22% |
| qwen2.5-0.5b | q8_0 | 24.7% | 16.1 | 22.0 s | 782 MB | 6.45 W | 142 | 575 | 7% | 37% | 3% | 57% | 20% |
| qwen2.5-0.5b | q4_0 | 19.7% | 23.0 | 18.8 s | 546 MB | 6.81 W | 128 | 649 | 2% | 23% | 2% | 50% | 22% |
| qwen2.5-0.5b | q4_k_m | 22.3% | 18.8 | 22.0 s | 601 MB | 6.85 W | 151 | 675 | 2% | 35% | 2% | 50% | 23% |

Power is whole-board PMIC power (`scripts/pi5/power_log.sh`) averaged over each prompt; energy from
[`scripts/pi5/energy_hard300.py`](../../../scripts/pi5/energy_hard300.py), table in [`energy_hard300_pi5.csv`](energy_hard300_pi5.csv).

## Pi 5 vs Pixel 7 (same 300 hard prompts)

| Model | Weights | Accuracy Pi 5 / Pixel | Decode tok/s Pi 5 / Pixel | Avg time Pi 5 / Pixel |
|---|---|---|---|---|
| smollm2-135m | fp16 | 12.7 / 12.7% | 29.4 / 37.0 | 9.7 / 8.4 s |
| smollm2-135m | q8_0 | 12.7 / 12.0% | 54.6 / 54.6 | 6.7 / 7.4 s |
| smollm2-135m | q4_0 | 11.3 / 11.7% | 70.9 / 59.0 | 6.6 / 8.0 s |
| smollm2-135m | q4_k_m | 12.3 / 12.0% | 62.7 / 54.5 | 7.0 / 8.6 s |
| smollm2-360m | fp16 | 13.3 / 13.3% | 8.2 / 17.1 | 32.7 / 20.0 s |
| smollm2-360m | q8_0 | 14.0 / 14.3% | 18.7 / 31.1 | 19.2 / 13.7 s |
| smollm2-360m | q4_0 | 13.3 / 11.3% | 28.4 / 38.8 | 16.8 / 13.8 s |
| smollm2-360m | q4_k_m | 15.3 / 14.3% | 24.8 / 26.7 | 19.4 / 21.8 s |
| qwen2.5-0.5b | fp16 | 24.7 / 24.7% | 6.0 / 10.5 | 46.3 / 30.6 s |
| qwen2.5-0.5b | q8_0 | 24.7 / 24.0% | 16.1 / 18.2 | 22.0 / 22.7 s |
| qwen2.5-0.5b | q4_0 | 19.7 / 19.7% | 23.0 / 21.8 | 18.8 / 20.8 s |
| qwen2.5-0.5b | q4_k_m | 22.3 / 22.3% | 18.8 / 19.1 | 22.0 / 25.3 s |

## Notes

- **Accuracy reproduces across devices.** Same weights and greedy decoding give the same score to within 2 points
  (Qwen fp16 24.7% and q4_0 19.7% on both). The small gaps come from different floating-point paths on the two CPUs.
- **The q4_0 loss on Qwen holds on the Pi 5 too:** 24.7% -> 19.7%, and long-context falls 37-38% -> 23%. q8_0 loses
  nothing and q4_k_m sits in between (22.3%, long-context 35%). Two devices agreeing makes this more than noise,
  but it is still ~15 prompts out of 300.
- **Quantization helps the Pi 5 more than the Pixel.** fp16 is slow on the Pi 5 (Qwen 6.0 tok/s vs 10.5 on the Pixel),
  while q4_0 is as fast or faster (Qwen 23.0 vs 21.8, 135M 70.9 vs 59.0). Qwen q4_0 decodes 3.8x faster than fp16 on the
  Pi 5 against 2.1x on the Pixel.
- **Energy:** board power stays at 6-7 W whatever the setting, so energy follows time. Quantizing halves the energy per
  prompt (Qwen 283 J fp16 -> 128-151 J). Per *correct* answer **Qwen q8_0 is the most efficient Qwen setting (575 J)**,
  because q4_0 saves a little time but gets fewer answers right (649 J).
- SmolLM2 is near 0% on math, long-context and code (floor effect), and logic is inflated by chance, as on the Pixel.

## Files

| Path | What |
|---|---|
| `20261128-232921/prompts_results.jsonl` | all 3600 rows (12 configs x 300 prompts), with model output |
| `20261128-232921/power.csv` | PMIC power, temperature, clock and throttle flags during the run |
| `20261128-232921/server-*.log` | llama-server log per config |
| `20261128-232921/meta.json` | runner arguments |
| `energy_hard300_pi5.csv` | power and energy per config |

Reproduce: `bash scripts/pi5/03_run_prompts.sh --prompts data/prompts_300_hard/prompts_300_hard.jsonl --runs 1 --n-predict 256`,
then `python3 scripts/android/summarize_hard300.py results/pi5` and `python3 scripts/pi5/energy_hard300.py results/pi5/prompts_300_hard/<stamp>`.
