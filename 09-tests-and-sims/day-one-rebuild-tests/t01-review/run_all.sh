#!/bin/bash
# Rerun every corrected test from scratch.
set -e
umask 077
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
rm -f common/*.json 013-liquid-cooling-fin-block/*.json 022-self-refilling-lanes/*.json
python3 -P common/validate.py > /dev/null
python3 -P common/recompute_pilot.py > /dev/null
python3 -P 013-liquid-cooling-fin-block/fin_test.py > /dev/null
python3 -P 013-liquid-cooling-fin-block/combined_check.py > /dev/null
python3 -P 022-self-refilling-lanes/lanes_test.py > /dev/null
python3 -P common/combinations.py > /dev/null
echo all done
