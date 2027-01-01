#!/bin/sh
cd /workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19
export OMP_NUM_THREADS=1 PYTHONHASHSEED=0
# determinism: rerun the final pass from the same starting store and compare
cp ck/supermax_p6.json ck/supermax_p6.keep; cp ck/sealed25_combos.json ck/sealed25_combos.p6
cp ck/supermax.store.pre_p6 ck/supermax.store
python3 supermax.py p7 > supermax_p7.log 2>&1
python3 cmp_det.py p6 p7 > det_p6_p7.json
cp ck/supermax_p6.keep ck/supermax.json; cp ck/supermax.store.p6 ck/supermax.store
python3 sealed25_combos.py > sealed25_p7.log 2>&1
python3 - <<'P' > det_sealed25.json
import json; a = json.load(open("ck/sealed25_combos.p6")); b = json.load(open("ck/sealed25_combos.json")); print(json.dumps(dict(identical=(a["groups"] == b["groups"] and a["per_item"] == b["per_item"]))))
P
python3 recheck.py > recheck_p7.log 2>&1
(cd ../work-race2-2026-11-19; python3 checks2.py tag=p7 > chk_p7.log 2>&1; python3 checks2.py nuc tag=p7 > chk_p7_nuc.log 2>&1)
echo "$(date '+%F %T') phase 7 compute done" >> PROGRESS.txt
echo done > phase7.done
