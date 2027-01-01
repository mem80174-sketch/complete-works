#!/bin/bash
set -e
umask 077
cd "$(dirname "$0")"
mkdir -p raw
export PYTHONDONTWRITEBYTECODE=1
run() { local d=$1 s=$2; (cd "$d" && timeout 120 python3 "$s") > "raw/${d}_${s%.py}.log" 2>&1; }
run 021-heat-activated-split-cells run_split.py
run 021-heat-activated-split-cells combos.py
run 111-hybrid-battery-and-capacitor-store run_hybrid.py
run 111-hybrid-battery-and-capacitor-store circuit_check.py
run 111-hybrid-battery-and-capacitor-store combos.py
run common more_partners.py
run common build_inputs.py
run common collect_words.py
run common build_words.py
run common build_screen.py
python3 ../all-things/lookup.py --check .
