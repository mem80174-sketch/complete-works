#!/bin/bash
set -e
umask 077
cd "$(dirname "$0")"
python3 validate.py > common/validation_run.log
python3 021-heat-activated-split-cells/test_split.py > 021-heat-activated-split-cells/run.log
python3 111-hybrid-battery-and-capacitor-store/test_hybrid.py > 111-hybrid-battery-and-capacitor-store/run.log
python3 screen.py
