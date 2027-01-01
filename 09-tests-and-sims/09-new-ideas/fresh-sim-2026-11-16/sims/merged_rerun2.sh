#!/bin/bash
# Second merged pass after the per-cell shape fix (gpu_v5 MOVES + shape carried to recheck_v5 and base_v6). work-merged only.
W=/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-merged/prism-concept; L=/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/results/logs_merged; S=/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/sims
echo "rerun2 start $(date)"
cd $W/gpu-v5/sims && python3 gpu_v5.py > $L/gpu_v5.log 2>&1 && python3 recheck_v5.py > $L/recheck_v5.log 2>&1; echo "gpu done $(date)"
bash $S/run_chain_merged.sh v6pkg; echo "v6pkg exit $? $(date)"
bash $S/run_chain_merged.sh v6post; echo "RERUN2 ALL DONE $(date)"
