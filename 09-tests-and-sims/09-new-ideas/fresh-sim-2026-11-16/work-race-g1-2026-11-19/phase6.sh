#!/bin/sh
cd /workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19
export OMP_NUM_THREADS=1 PYTHONHASHSEED=0
cp ck/supermax.store ck/supermax.store.pre_p6; cp ck/supermax.json ck/supermax_pre_p6.json
python3 supermax.py p6 > supermax_p6.log 2>&1
cp ck/supermax.store ck/supermax.store.p6
python3 xchip_check.py > xchip_check.log 2>&1
python3 recompute_check.py > recompute_p6.log 2>&1
echo "$(date '+%F %T') phase 6 compute done" >> PROGRESS.txt
echo done > phase6.done
