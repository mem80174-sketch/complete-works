#!/bin/bash
set -e
umask 077
cd "$(dirname "$0")/121-oil-refinery"
python3 run.py > run_output.txt
cd ..
python3 combos.py > combos_output.txt
