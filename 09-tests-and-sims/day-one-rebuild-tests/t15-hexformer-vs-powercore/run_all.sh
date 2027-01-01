#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -P - << 'PY'
import hashlib, csv
h=hashlib.sha256(open("PREDICTIONS-LOCKED.json","rb").read()).hexdigest()
lock=open("LOCK.txt").read()
assert h in lock, "lock mismatch"
words=list(csv.DictReader(open("WORDS-USED.csv")))
assert len(words) >= 100, len(words)
ids={r["message_id"] for r in words}
need=["","","","","","","","","","","","","","",""]
missing=[n for n in need if n not in ids]
assert not missing, missing
print("t15 check passed", "words", len(words), "lock", h)
PY
