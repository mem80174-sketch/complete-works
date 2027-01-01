#!/bin/sh
set -e
cd "$(dirname "$0")"
python3 -B run.py > run_output.txt
python3 -B combos.py > combos_output.txt
