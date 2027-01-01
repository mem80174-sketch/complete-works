#!/bin/bash
umask 077
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 NRAND=${NRAND:-3}
for r in 12 13; do
  if [ ! -f ck/combine_f1_r$r.json ]; then python3 -u s4b_combine.py $r f1 > ck/s4b_round_$r.log 2>&1; fi
done
echo ALLDONE > ck/rounds_done
