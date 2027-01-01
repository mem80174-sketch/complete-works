#!/bin/bash
set -e
umask 077
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
rm -f 016-gem/results.json 034-three-tier-interconnect/results.json common/combination-screen.csv
python3 016-gem/gem_test.py > 016-gem/run.log 2>&1
python3 034-three-tier-interconnect/interconnect_test.py > 034-three-tier-interconnect/run.log 2>&1
python3 common/combination_screen.py > /dev/null
echo all done
