#!/bin/bash
set -e
cd "$(dirname "$0")/.."
mkdir -p results
python3 sims/sim_static_acdc_rod.py > /dev/null
python3 sims/make_report.py
