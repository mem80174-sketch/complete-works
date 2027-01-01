#!/bin/bash
# Rerun every t02 test from scratch.
set -e
umask 077
cd "$(dirname "$0")"
rm -f raw/*.json private/private_results.json
python3 -P common/validate.py > /dev/null
for d in 00*/; do python3 -P "$d/test.py"; done
python3 -P common/system.py
python3 -P common/combinations.py
python3 -P private/private_model.py
python3 -P common/report.py
echo all done
