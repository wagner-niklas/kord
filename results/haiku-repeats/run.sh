#!/bin/bash
# Runs 2 and 3 of the eight Haiku conditions, one after another; stops before a run that could pass USD 12.
cd ~/Developer/kord-dev || exit 1
export OPENAI_MODEL_EVAL=claude-haiku-5-5 PYTHONDONTWRITEBYTECODE=1
LOG=~/Developer/kord-paper/haiku-repeats/run.log
spent() { .venv/bin/python - <<'PY'
import json,glob
from pathlib import Path
P=(0.10,0.125,0.01,0.50); L=(0.50,0.625,0.05,2.50); usd=0
for f in glob.glob(str(Path.home()/"Developer/kord-dev/work/fixed-prompt/rep[23]-*/answers/*.json")):
    a=json.load(open(f)); p=a.get("promptTokens",0); w=a.get("cacheWriteTokens",0); r=a.get("cacheReadTokens",0); o=a.get("completionTokens",0)
    q=L if p>100_000 else P; usd+=((p-w-r)*q[0]+w*q[1]+r*q[2]+o*q[3])/1e6
print(f"{usd:.2f}")
PY
}
for rep in 2 3; do
  for hints in with without; do
    for cond in schema descriptions bundle bundle-only; do
      if [ $hints = with ]; then id=rep$rep-fixed-$cond-haiku-5.5; else id=rep$rep-nohints-minidev-sqlite-$cond-haiku-5.5; fi
      s=$(spent); echo "$(date +%H:%M) spent \$$s, next $id" >> $LOG
      if awk "BEGIN{exit !($s + 1.5 > 12)}"; then echo "STOP: limit" >> $LOG; exit 0; fi
      for try in 1 2 3; do
        .venv/bin/python -m evaluation.fixed_prompt run --condition $cond --hints $hints --run-id $id >> $LOG 2>&1 && break
      done
      .venv/bin/python -m evaluation.fixed_prompt score --run-id $id >> $LOG 2>&1
    done
  done
done
echo "$(date +%H:%M) DONE, spent \$$(spent)" >> $LOG
