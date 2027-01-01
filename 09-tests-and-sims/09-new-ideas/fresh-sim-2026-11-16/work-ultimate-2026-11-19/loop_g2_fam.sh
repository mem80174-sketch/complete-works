#!/bin/sh
# FINAL phase refinement loop: merge proposals, rerun g2 (flag+sealed) and families, until pass-to-pass change < 0.5% (max passes 16 for g2 / 10 for fam)
G=12; F=7
while pgrep -f "ultra_fam.py $F" >/dev/null; do sleep 3; done
for i in 1 2 3 4; do
  python3 merge_state_final.py $G $F >> loop_final.log 2>&1
  G=$((G+1)); F=$((F+1))
  python3 ultra_g2.py $G flag > g2_flag_r$G.log 2>&1; python3 ultra_g2.py $G sealed > g2_sealed_r$G.log 2>&1; python3 ultra_fam.py $F > fam_r$F.log 2>&1
  python3 round_delta.py $G >> loop_final.log 2>&1; python3 round_delta.py $F >> loop_final.log 2>&1
  echo "pass g2=$G fam=$F done" >> loop_final.log
done
