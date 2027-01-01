#!/bin/sh
cd /workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19
export OMP_NUM_THREADS=1
rm -f ck/supermax.store ck/supermax.store.prev
python3 supermax.py p3 > supermax_p3.log 2>&1
python3 cmp_det.py p2 p3 > det_p2_p3.json
python3 recheck.py > recheck_p3.log 2>&1
(cd ../work-race2-2026-11-19; python3 checks2.py tag=p3 > chk_p3.log 2>&1; python3 checks2.py nuc tag=p3 > chk_p3_nuc.log 2>&1)
echo done > phase3.done
