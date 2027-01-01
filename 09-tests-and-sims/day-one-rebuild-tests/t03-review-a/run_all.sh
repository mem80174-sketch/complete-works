#!/bin/bash
set -e
umask 077
cd "$(dirname "$0")"
for s in validate.py solar.py run.py combos.py private/private_model.py build_screen.py build_records.py report.py; do
  timeout 120 python3 "$s" > /dev/null
done
echo done
