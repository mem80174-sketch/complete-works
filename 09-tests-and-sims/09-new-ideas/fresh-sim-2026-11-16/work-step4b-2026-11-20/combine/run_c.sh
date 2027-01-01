#!/bin/bash
umask 077
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 NRAND=${NRAND:-3}
while [ ! -f ck/rounds_done ]; do sleep 30; done
cd ..; python3 s4b_plateau.py > ck/plateau_after13.txt 2>&1; cd combine
for r in 14 15 16; do
  if grep -q "plateau: True" ../ck/plateau_after$((r-1)).txt 2>/dev/null; then break; fi
  if [ ! -f ck/combine_f1_r$r.json ]; then python3 -u s4b_combine.py $r f1 > ck/s4b_round_$r.log 2>&1; fi
  (cd ..; python3 s4b_plateau.py > ck/plateau_after$r.txt 2>&1)
done
echo CDONE > ck/rounds_c_done
