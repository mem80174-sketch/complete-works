#!/usr/bin/env bash
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
timeout 60 python3 -P "$DIR/compare_predictions.py"
timeout 120 python3 -P "$DIR/bench_ncc_scc_cpu.py"
timeout 120 python3 -P "$DIR/sim_whole_stack_and_pieces.py"
timeout 60 python3 -P "$DIR/second_check.py"
timeout 60 python3 -P "$DIR/build_records.py"
