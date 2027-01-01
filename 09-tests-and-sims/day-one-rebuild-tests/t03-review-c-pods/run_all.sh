#!/usr/bin/env bash
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
timeout 60 python3 -P "$DIR/compare_predictions.py"
timeout 60 python3 -P "$DIR/sim_pods_and_whole_ship.py"
timeout 60 python3 -P "$DIR/second_check.py"
timeout 60 python3 -P "$DIR/build_records.py"
