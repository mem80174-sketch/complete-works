#!/bin/bash
# RNG-fix full rerun (16 Nov 2026 PT). work-rngfix copy only.
set -e
W=/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-rngfix/prism-concept; L=/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/results/logs_rngfix
S=/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/sims
echo "start $(date)"
cd $W/ceiling-v4/sims && python3 ceiling_v4.py > $L/ceiling_v4.log 2>&1; echo "ceiling_v4 done $(date)"
bash $S/run_chain_rngfix.sh v4post; bash $S/run_chain_rngfix.sh v6pkg; bash $S/run_chain_rngfix.sh v6post
echo "ALL DONE $(date)"
