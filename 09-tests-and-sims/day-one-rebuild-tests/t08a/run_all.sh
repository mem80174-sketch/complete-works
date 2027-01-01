#!/bin/bash
set -e
umask 077
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
rm -f results.json results_partial.json
python3 hyperid_test.py > run.log 2>&1
python3 combination_screen.py >> run.log 2>&1
echo all done
