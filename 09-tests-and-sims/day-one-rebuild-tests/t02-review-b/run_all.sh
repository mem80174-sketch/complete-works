#!/bin/bash
set -e
umask 077
cd "$(dirname "$0")"
for s in validate.py .py .py combos.py private/private_model.py best_combos.py build_screen.py build_words.py fill_prior.py report.py; do
  timeout 120 python3 "$s"
done
