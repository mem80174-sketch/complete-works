#!/bin/bash
set -e
umask 077
cd "$(dirname "$0")"
for s in .py .py .py combos.py private/private_model.py validate.py best_combos.py build_screen.py build_words.py fill_prior.py; do
  timeout 120 python3 "$s"
done
timeout 120 python3 report.py
