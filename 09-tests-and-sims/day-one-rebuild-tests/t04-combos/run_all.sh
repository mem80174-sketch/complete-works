#!/bin/bash
set -e
umask 077
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
rm -f raw/*.json private/private_results.json
python3 interconnect_combos.py > raw/interconnect.log 2>&1
python3 gem_combos.py > raw/gem.log 2>&1
python3 engine_combos.py > raw/engine.log 2>&1
python3 private/private_combos.py
python3 status.py
echo all done
