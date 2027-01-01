#!/bin/bash
# 1 %-threshold convergence pass (project 8:53 PM): same models, keep-a-move threshold 2 % -> 1 %, trims 98 % -> 99 %. Runs on a separate copy (work1pct).
set -e
W=/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work1pct/prism-concept; L=/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/results/logs1pct; mkdir -p $L
cd $W/ceiling-v4/sims; python3 ceiling_v4.py > $L/ceiling_v4.log 2>&1; echo "v4 done $(date)"
cd $W/gpu-v5/sims; python3 gpu_v5.py > $L/gpu_v5.log 2>&1; python3 recheck_v5.py > $L/recheck_v5.log 2>&1; echo "v5 done $(date)"
cd $W/base-v6/sims; python3 base_v6.py pref > $L/base_v6_pref.log 2>&1; python3 rack_builds_v6.py > $L/rack_builds.log 2>&1; echo "v6 pref done $(date)"
