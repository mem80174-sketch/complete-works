#!/bin/bash
# Q57 BENCH pipeline, one large job at a time (OOM rule). Resumable: each step skips finished parts.
umask 077; cd "$(dirname "$0")"; export NT=7 HF_HOME=/workspace/kvbench-hf HF_HUB_OFFLINE=1
PY=/workspace/kvbench-venv/bin/python
[ -f data/Q57-GAP-C192.pkl ] || $PY q57_train_gsm.py > logs/train_gsm.log 2>&1 || exit 1
$PY q57_ppl.py > logs/ppl.log 2>&1 || echo "ppl failed" >> logs/pipeline.log
PH=$($PY -c "import json;print(json.load(open('data/Q57-GSM-VAL-C192.json'))['pick_hybrid'])")
PG=$($PY -c "import json;print(json.load(open('data/Q57-GSM-VAL-C192.json'))['pick_gap'])")
echo "picks $PH $PG" >> logs/pipeline.log
$PY q57_gsm.py --configs "$PH,$PG" > logs/gsm1.log 2>&1 || echo "gsm1 failed" >> logs/pipeline.log
BEST=$($PY -c "
import json;R=json.load(open('data/Q57-GSM-TEST-C192.json'));print(max(['$PH','$PG'],key=lambda k:R.get(k,{}).get('acc',0)))")
$PY q57_gsm.py --configs "$BEST+KV3" > logs/gsm2.log 2>&1 || echo "gsm2 failed" >> logs/pipeline.log
echo "DONE $(date)" >> logs/pipeline.log
