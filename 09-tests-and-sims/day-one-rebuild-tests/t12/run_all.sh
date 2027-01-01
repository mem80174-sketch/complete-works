#!/bin/bash
set -e
umask 077
cd "$(dirname "$0")"
timeout 120 python3 build_words.py
timeout 120 python3 build_prior.py >/dev/null
timeout 120 python3 fill_prior.py
timeout 120 python3 combos.py > raw/combos.log
timeout 120 python3 partners.py > raw/partners.log
timeout 120 python3 build_screen.py
