#!/usr/bin/env bash
# 20-prompt live demo: run 20 prompts from our 100-prompt set on this device with
# Qwen2.5-0.5B Q4_0, score each answer the same way as scripts/03_run_prompts.py
# (expected answer appears in the reply, cut at the first blank line), and print
# a per-prompt table plus a results card. Works on the Pixel 7 (Termux), Pi 5 and Pi 3.
#
# Usage:  bash demo20.sh
#         REASON_N=64 bash demo20.sh        # shorter step-by-step answers (faster on the Pi 3)
#         MODEL=path/to.gguf LLAMA=path/to/llama-cli bash demo20.sh
#
# Rough run time: Pixel 7 and Pi 5 about 1 to 2 minutes, Pi 3 about 6 to 8 minutes.
# Power: Pi 5 = measured (PMIC). Pixel 7 = measured (battery, unplug the phone).
#        Pi 3 = ESTIMATED from CPU load (1.4 W idle .. 3.5 W full), same as our results.

REASON_N=${REASON_N:-96}
TMP=$(mktemp -d "${TMPDIR:-/tmp}/demo20.XXXXXX")
trap 'rm -f "$TMP/run"; rm -rf "$TMP"' EXIT

# ---------- which device is this? ----------
if [ -n "$TERMUX_VERSION" ] || [ -d /data/data/com.termux ]; then DEV=pixel; NAME="Google Pixel 7"
elif vcgencmd pmic_read_adc >/dev/null 2>&1; then DEV=pi5; NAME="Raspberry Pi 5"
else DEV=pi3; NAME="Raspberry Pi 3"; fi

# ---------- find llama-cli and the model ----------
if [ -z "$LLAMA" ]; then
  for c in ./llama.cpp/build/bin/llama-cli ~/EfficientAIQuantizationComparison/llama.cpp/build/bin/llama-cli \
           ~/llama.cpp/build/bin/llama-cli ~/llama.cpp/llama-cli ./llama-cli; do
    [ -x "$c" ] && { LLAMA=$c; break; }
  done
fi
if [ -z "$MODEL" ]; then
  MODEL=$(find . ./models ~/EfficientAIQuantizationComparison/models ~/llama.cpp/models ~/models \
          -maxdepth 1 -iname 'qwen2.5-0.5b-instruct-q4_0.gguf' 2>/dev/null | head -1)
fi
[ -x "$LLAMA" ] || { echo "llama-cli not found. Run with LLAMA=/path/to/llama-cli"; exit 1; }
[ -f "$MODEL" ] || { echo "Qwen Q4_0 model not found. Run with MODEL=/path/to/model.gguf"; exit 1; }
RUN=("$LLAMA")
[ "$DEV" = pixel ] && command -v taskset >/dev/null && RUN=(taskset -c 4-7 "$LLAMA")

# ---------- power / temperature sampler (same as demo.sh) ----------
read_power_mw() {
  case $DEV in
    pi5)
      vcgencmd pmic_read_adc | awk -F'[ =]+' '
        { n=$2; v=$NF; sub(/[AV]$/, "", v)
          if (n ~ /_A$/) a[substr(n,1,length(n)-2)]=v; else if (n ~ /_V$/) u[substr(n,1,length(n)-2)]=v }
        END { s=0; for (k in a) if (k in u) s+=a[k]*u[k]; printf "%.0f\n", s*1000 }' ;;
    pixel)
      if [ -r /sys/class/power_supply/battery/current_now ] && [ -r /sys/class/power_supply/battery/voltage_now ]; then
        awk -v i="$(cat /sys/class/power_supply/battery/current_now)" -v v="$(cat /sys/class/power_supply/battery/voltage_now)" \
          'BEGIN{ if (i<0) i=-i; printf "%.0f\n", i/1e6 * v/1e6 * 1000 }'
      elif command -v termux-battery-status >/dev/null; then
        termux-battery-status | tr -d ' ,"' | awk -F: '
          $1=="current"{i=$2} $1=="voltage"{v=$2}
          END{ if (i=="") exit; if (i<0) i=-i; if (v=="" || v==0) v=3870; if (v<100) v=v*1000;
               printf "%.0f\n", i/1e6 * v/1000 * 1000 }'
      fi ;;
    pi3)
      read -r _ u n s i w q sq st _ < /proc/stat
      t=$((u+n+s+i+w+q+sq+st))
      if [ -n "$P3T" ] && [ $((t-P3T)) -gt 0 ]; then
        echo $(( 1400 + 21 * 100 * ((t-P3T) - (i-P3I)) / (t-P3T) ))
      fi
      P3T=$t; P3I=$i ;;
  esac
}
read_temp_c() {
  case $DEV in
    pi3|pi5) local m; { read -r m < /sys/class/thermal/thermal_zone0/temp; } 2>/dev/null &&
             echo "$((m/1000)).$(( (m%1000)/100 ))" ;;
    pixel)   command -v termux-battery-status >/dev/null &&
             termux-battery-status | tr -d ' ,"' | awk -F: '$1=="temperature"{print $2}' ;;
  esac
}
sampler() {
  while [ -e "$TMP/run" ]; do
    read_power_mw >> "$TMP/power"
    t=$(read_temp_c); [ -n "$t" ] && echo "$t" >> "$TMP/temp"
    sleep 1
  done
}

# ---------- the 20 prompts: id|category|expected answer|max new tokens|prompt ----------
# 8 factual questions, 4 step-by-step arithmetic problems, 8 few-shot pattern tasks,
# taken unchanged from data/prompts.jsonl.
cat > "$TMP/prompts" <<'EOF'
0|qa|Paris|16|Q: What is the capital of France?\nA:
2|qa|William Shakespeare|16|Q: Who wrote Romeo and Juliet?\nA:
5|qa|carbon dioxide|16|Q: What gas do plants absorb from the air for photosynthesis?\nA:
9|qa|Leonardo da Vinci|16|Q: Who painted the Mona Lisa?\nA:
15|qa|Nile|16|Q: What is the longest river in Africa?\nA:
19|qa|Canberra|16|Q: What is the capital of Australia?\nA:
23|qa|Ottawa|16|Q: What is the capital of Canada?\nA:
29|qa|Neil Armstrong|16|Q: Who was the first person to walk on the Moon?\nA:
34|reasoning|2|R|Q: Hana has 5 pencils. Hana buys 3 more and then gives away 6. How many pencils does Hana have now?\nA: Let's think step by step.
35|reasoning|168|R|Q: A box holds 4 rows of 14 pencils. Ana has 3 full boxes. How many pencils is that in total?\nA: Let's think step by step.
36|reasoning|14|R|Q: Dara shares 28 apples equally among 2 friends. How many apples does each friend get?\nA: Let's think step by step.
46|reasoning|11|R|Q: Dara has 6 books. Dara buys 7 more and then gives away 2. How many books does Dara have now?\nA: Let's think step by step.
67|fewshot|empty|8|Word: light\nAntonym: dark\n\nWord: happy\nAntonym: sad\n\nWord: early\nAntonym: late\n\nWord: hot\nAntonym: cold\n\nWord: full\nAntonym:
68|fewshot|Bangkok|8|Country: Chile\nCapital: Santiago\n\nCountry: Greece\nCapital: Athens\n\nCountry: Norway\nCapital: Oslo\n\nCountry: Cuba\nCapital: Havana\n\nCountry: Thailand\nCapital:
69|fewshot|negative|8|Review: The hotel room was clean and cozy.\nSentiment: positive\n\nReview: I loved this movie, it was wonderful.\nSentiment: positive\n\nReview: I want my money back.\nSentiment: negative\n\nReview: The food was cold and tasteless.\nSentiment: negative\n\nReview: This phone breaks every week.\nSentiment:
73|fewshot|poor|8|Word: up\nAntonym: down\n\nWord: happy\nAntonym: sad\n\nWord: hot\nAntonym: cold\n\nWord: open\nAntonym: closed\n\nWord: rich\nAntonym:
74|fewshot|Lima|8|Country: Kenya\nCapital: Nairobi\n\nCountry: Egypt\nCapital: Cairo\n\nCountry: Norway\nCapital: Oslo\n\nCountry: Cuba\nCapital: Havana\n\nCountry: Peru\nCapital:
78|fewshot|negative|8|Review: This phone breaks every week.\nSentiment: negative\n\nReview: What a fantastic concert!\nSentiment: positive\n\nReview: The service was slow and rude.\nSentiment: negative\n\nReview: Best purchase I have made all year.\nSentiment: positive\n\nReview: Terrible, would not recommend.\nSentiment:
82|fewshot|late|8|Word: light\nAntonym: dark\n\nWord: up\nAntonym: down\n\nWord: happy\nAntonym: sad\n\nWord: open\nAntonym: closed\n\nWord: early\nAntonym:
83|fewshot|Hanoi|8|Country: Cuba\nCapital: Havana\n\nCountry: Chile\nCapital: Santiago\n\nCountry: Peru\nCapital: Lima\n\nCountry: Kenya\nCapital: Nairobi\n\nCountry: Vietnam\nCapital:
EOF

if [ "$DEV" = pixel ] && command -v termux-battery-status >/dev/null &&
   termux-battery-status | grep -q '"plugged": *"PLUGGED'; then
  echo "NOTE: phone is plugged in, so the power reading will be wrong. Unplug it for the demo."
fi
echo "=== $NAME: Qwen2.5-0.5B, 4-bit (Q4_0), 4 threads, 20 prompts ==="
printf "%-3s %-9s %-26s %-18s %-7s %8s %7s\n" "#" "type" "answer (first line)" "expected" "result" "decode" "time"
printf -- "-%.0s" $(seq 1 84); echo

touch "$TMP/run"; sampler & SPID=$!
START=$(date +%s.%N)
ok=0; k=0; PEAK_KB=0; : > "$TMP/stats"
declare -A CAT_OK CAT_N
while IFS='|' read -r id cat ans n prompt; do
  k=$((k+1)); [ "$n" = R ] && n=$REASON_N
  p=$(printf '%b' "$prompt")
  t0=$(date +%s.%N)
  "${RUN[@]}" -m "$MODEL" -t 4 -c 512 -n "$n" --temp 0 --no-display-prompt -p "$p" > "$TMP/out" 2> "$TMP/log" &
  LPID=$!
  while kill -0 $LPID 2>/dev/null; do
    while read -r key v _; do
      [ "$key" = "VmHWM:" ] && [ "$v" -gt "$PEAK_KB" ] && PEAK_KB=$v
    done < /proc/$LPID/status 2>/dev/null
    sleep 0.2
  done
  wait $LPID
  t1=$(date +%s.%N)
  # Same scoring as our prompt runner: cut the reply at the first blank line or a new "Q:",
  # then check whether the expected answer appears as a whole word (case-insensitive).
  out=$(cat "$TMP/out"); out=${out%%$'\n\n'*}; out=${out%%$'\n'Q:*}
  if printf '%s' "$out" | grep -qiw -- "$ans"; then ok=$((ok+1)); res="correct"; CAT_OK[$cat]=$(( ${CAT_OK[$cat]:-0} + 1 ));
  else res="WRONG"; fi
  CAT_N[$cat]=$(( ${CAT_N[$cat]:-0} + 1 ))
  pf=$(awk '/prompt eval time/{for(i=1;i<=NF;i++) if($i=="tokens" && $(i+1)=="per") print $(i-1)}' "$TMP/log" | tail -1)
  read -r ev_ms ev_n dec < <(awk '/eval time/ && !/prompt eval/{
      for(i=1;i<=NF;i++){ if($i=="=") ms=$(i+1); if($i=="/") n=$(i+1); if($i=="tokens" && $(i+1)=="per") tps=$(i-1) } }
      END{print ms, n, tps}' "$TMP/log")
  secs=$(awk -v a="$t0" -v b="$t1" 'BEGIN{printf "%.1f", b-a}')
  echo "$pf ${ev_ms:-0} ${ev_n:-0} $secs" >> "$TMP/stats"
  first=$(printf '%s' "$out" | head -1 | sed 's/^ *//' | cut -c1-26)
  printf "%-3s %-9s %-26s %-18s %-7s %5s t/s %6ss\n" "$k" "$cat" "$first" "$(echo "$ans" | cut -c1-18)" "$res" "${dec:-n/a}" "$secs"
done < "$TMP/prompts"
END=$(date +%s.%N)
rm -f "$TMP/run"; wait $SPID 2>/dev/null

TOTAL=$(awk -v a="$START" -v b="$END" 'BEGIN{printf "%.1f", b-a}')
# Decode speed over all prompts = all generated tokens / all decode time.
DEC_ALL=$(awk '{ms+=$2; n+=$3} END{ if (ms>0) printf "%.2f", n/(ms/1000); else print "n/a" }' "$TMP/stats")
PF_AVG=$( awk '$1!=""{s+=$1; c++} END{ if (c) printf "%.1f", s/c; else print "n/a" }' "$TMP/stats")
AVG_T=$(  awk '{s+=$4; c++} END{ printf "%.1f", s/c }' "$TMP/stats")
AVG_MW=$( [ -s "$TMP/power" ] && awk '{s+=$1; n++} END{printf "%.0f", s/n}' "$TMP/power")
MAX_T=$(  [ -s "$TMP/temp" ]  && sort -n "$TMP/temp" | tail -1)
J_PROMPT=""; J_CORRECT=""
if [ -n "$AVG_MW" ]; then
  J_PROMPT=$(awk -v p="$AVG_MW" -v t="$TOTAL" 'BEGIN{printf "%.1f", p/1000*t/20}')
  [ "$ok" -gt 0 ] && J_CORRECT=$(awk -v p="$AVG_MW" -v t="$TOTAL" -v c="$ok" 'BEGIN{printf "%.1f", p/1000*t/c}')
fi
case $DEV in pi3) PSRC="ESTIMATED from CPU load";; pi5) PSRC="measured, PMIC";; pixel) PSRC="measured, battery";; esac

echo
echo "+------------------------------------------------------+"
printf "| %-52s |\n" "RESULTS: $NAME, 20 prompts"
echo "+------------------------------------------------------+"
printf "| %-20s %-31s |\n" "Accuracy"         "$ok / 20 correct ($((ok*5))%)"
printf "| %-20s %-31s |\n" "  factual"        "${CAT_OK[qa]:-0} / ${CAT_N[qa]:-0}"
printf "| %-20s %-31s |\n" "  arithmetic"     "${CAT_OK[reasoning]:-0} / ${CAT_N[reasoning]:-0}"
printf "| %-20s %-31s |\n" "  few-shot"       "${CAT_OK[fewshot]:-0} / ${CAT_N[fewshot]:-0}"
printf "| %-20s %-31s |\n" "Prefill speed"    "$PF_AVG tokens/s (average)"
printf "| %-20s %-31s |\n" "Decode speed"     "$DEC_ALL tokens/s (all prompts)"
printf "| %-20s %-31s |\n" "Time per prompt"  "$AVG_T s (total ${TOTAL} s)"
printf "| %-20s %-31s |\n" "Peak memory"      "$((PEAK_KB/1024)) MB"
printf "| %-20s %-31s |\n" "Average power"    "$( [ -n "$AVG_MW" ] && awk -v p="$AVG_MW" 'BEGIN{printf "%.2f W", p/1000}' || echo n/a)"
printf "| %-20s %-31s |\n" ""                 "($PSRC)"
printf "| %-20s %-31s |\n" "Energy per prompt" "${J_PROMPT:-n/a}${J_PROMPT:+ J}"
printf "| %-20s %-31s |\n" "Energy per correct" "${J_CORRECT:-n/a}${J_CORRECT:+ J}"
printf "| %-20s %-31s |\n" "Max temperature"  "${MAX_T:-n/a}${MAX_T:+ C}"
echo "+------------------------------------------------------+"
