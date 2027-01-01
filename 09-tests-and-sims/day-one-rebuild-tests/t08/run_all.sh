#!/bin/bash
set -e
umask 077
cd "$(dirname "$0")"
rm -f raw/*.json
for s in console_model.py versions.py ecosystem.py float_model.py partners.py search.py retest.py extra.py private/private_model.py collect_words.py build_words.py build_screen.py build_prior.py build_summary.py; do
  timeout 120 python3 "$s" > /dev/null
  echo "$s done"
done
rm -rf __pycache__
