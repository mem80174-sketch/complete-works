#!/bin/bash
set -e
cd "$(dirname "$0")/.."
mkdir -p results
python3 sims/sim_064_cargo_hull.py > /dev/null
python3 sims/make_report.py
