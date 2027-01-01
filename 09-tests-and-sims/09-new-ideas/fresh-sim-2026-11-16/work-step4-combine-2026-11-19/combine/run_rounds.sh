#!/bin/bash
umask 077
cd "$(dirname "$0")"
for r in 9 10 11; do
  if [ ! -f ck/combine_f1_r$r.json ]; then python3 -u s4_combine.py $r f1 > ck/s4_round_$r.log 2>&1; fi
done
echo ALLDONE > ck/rounds_done
