#!/bin/sh
cd /workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19
export OMP_NUM_THREADS=1
python3 recompute_check.py > recompute_p4.log 2>&1
python3 recheck.py > recheck_p4.log 2>&1
(cd ../work-race2-2026-11-19; python3 checks2.py tag=p4 > chk_p4.log 2>&1; python3 checks2.py nuc tag=p4 > chk_p4_nuc.log 2>&1)
echo done > phase4.done
