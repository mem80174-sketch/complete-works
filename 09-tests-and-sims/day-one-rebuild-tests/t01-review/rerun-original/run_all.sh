#!/bin/bash
# Rerun every t01 test from scratch.
set -e
umask 077
cd "$(dirname "$0")"
rm -f common/validation_TP1981.json common/combinations.json 013-liquid-cooling-fin-block/*.json 022-self-refilling-lanes/*.json
python3 -P common/validate_tp1981.py > /dev/null
python3 -P common/combinations.py > /dev/null
python3 -P 013-liquid-cooling-fin-block/fin_part1.py
python3 -P 013-liquid-cooling-fin-block/fin_part2.py
python3 -P 022-self-refilling-lanes/test_lanes.py
echo all done
