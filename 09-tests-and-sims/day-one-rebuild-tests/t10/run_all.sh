#!/bin/bash
set -e
umask 077
cd "$(dirname "$0")"
timeout 120 python3 collect_words.py
timeout 120 python3 build_words.py
timeout 120 python3 probe.py > raw/probe.log
timeout 120 python3 -W ignore timing.py > raw/timing.log
timeout 120 python3 system.py > raw/system.log
timeout 120 python3 partners.py > raw/partners.log
timeout 120 python3 private/private_model.py > private/private.log
timeout 120 python3 retest.py > raw/retest.log
timeout 120 python3 build_prior.py
timeout 120 python3 build_screen.py
timeout 120 python3 build_summary.py
