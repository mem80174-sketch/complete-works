#!/bin/bash
# STEP 4 improvement + test loop for everything added since  (order of ): sims -> stacked optimizer -> earlier sims rerun -> tests -> inclusion + SIM-COVERAGE -> gaps -> gate -> report.
# The combine rounds (combine/run_rounds.sh) run separately; plateau check: combine/s4_plateau.py after they finish.
cd "$(dirname "$0")" || exit 1
set -e
for s in s4_pulse s4_growth s4_fill s4_vessel s4_mold s4_rocket s4_spin s4_vehicle s4_allcombos s4_shed s4_counter s4_extra_sims s4_stack_opt s4_incl_sims; do echo "== $s"; python3 $s.py > /tmp/s4_loop_$s.log 2>&1 || { echo "FAILED $s"; tail -5 /tmp/s4_loop_$s.log; exit 1; }; done
echo "== earlier sims rerun (sandbox copy)"; python3 s4_earlier_rerun.py
echo "== tests"; python3 s4_module_tests.py; python3 s4_final_checks.py | tail -2
echo "== inclusion + SIM-COVERAGE"; python3 s4_inclusion.py | tail -1; python3 s4_simcov.py | head -3
echo "== gaps, report, gate"; python3 s4_gaps.py | tail -1; python3 gen_s4.py; python3 s4_gate.py | tail -1
