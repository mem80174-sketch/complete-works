#!/bin/bash
set -e
umask 077
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 validate.py > raw/validation.log
python3 media_test.py > raw/media.log
python3 private/candidates_test.py > private/candidates.log
python3 system_test.py > raw/system.log
python3 partners_test.py > raw/partners.log
python3 more_partners.py > raw/more_partners.log
python3 combination_screen.py > raw/screen.log
echo done
