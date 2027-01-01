#!/bin/bash
set -e
cd "$(dirname "$0")/.."
mkdir -p results
python3 sims/sim_C_dimples.py
python3 sims/sim_A_hotspot.py
python3 sims/sim_B_well.py
python3 sims/sim_D_fluid.py
python3 sims/sim_E_ballast.py
python3 sims/make_report.py
