#!/bin/bash
set -e
umask 077
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
rm -rf 116-super-battery/raw
mkdir -p 116-super-battery/raw
python3 harvest_knobs.py > /dev/null
python3 words_scan.py > /dev/null
python3 words_used.py > /dev/null
cd 116-super-battery
python3 run.py > raw/run.log
python3 combos.py > raw/combos.log
python3 more.py > raw/more.log
cd ..
python3 combination_screen.py > 116-super-battery/raw/screen.log
python3 private/private_test.py > private/private.log
echo done
