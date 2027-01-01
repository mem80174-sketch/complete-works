#!/usr/bin/env bash
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
timeout 120 python3 -P "$DIR/compare_predictions.py"
timeout 120 python3 -P "$DIR/sim_engine_103.py"
timeout 120 python3 -P "$DIR/sim_ground_104.py"
timeout 120 python3 -P "$DIR/sim_feed_102.py"
timeout 120 python3 -P "$DIR/sim_rocket_missions.py"
timeout 120 python3 -P "$DIR/second_check.py"
timeout 120 python3 -P "$DIR/build_records.py"
