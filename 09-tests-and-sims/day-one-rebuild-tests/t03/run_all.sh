#!/bin/bash
# Rerun every t03 test from scratch.
set -e
umask 077
cd "$(dirname "$0")"
rm -f common/thermo.json common/validation.json 103-my-engine/results_*.json 102-hybrid-rocket-feed/results.json 104-ground-versions/results.json private/private_results.json
python3 common/validate.py > /dev/null
python3 103-my-engine/test_engine.py
python3 103-my-engine/test_engine2.py
python3 102-hybrid-rocket-feed/test_feed.py
python3 104-ground-versions/test_ground.py
python3 private/private_combos.py > /dev/null
rm -rf common/__pycache__
echo all done
