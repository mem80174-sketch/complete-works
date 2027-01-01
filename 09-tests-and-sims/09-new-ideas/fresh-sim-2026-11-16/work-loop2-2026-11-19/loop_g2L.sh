#!/bin/sh
# LOOP2: g2 passes for size options A-D until no refinement proposals (max 12 passes). umask 077 set by caller.
umask 077
R=17
while [ $R -le 28 ]; do
  for c in A B C D; do PYTHONDONTWRITEBYTECODE=1 python3 ultra_g2L.py $R $c > g2L_${c}_r$R.log 2>&1; done
  N=$(python3 merge_g2L.py $R | awk '{print $2}')
  echo "g2 pass $R proposals added $N" >> loop_g2L.log
  [ "$N" = "0" ] && break
  R=$((R+1))
done
echo "g2 loop done at pass $R" >> loop_g2L.log
