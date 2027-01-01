#!/bin/bash
cd /workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step2-security-2026-11-19
umask 077
for s in s2_update_tests.py s2_compute2.py s2_run_stages.py s2_place.py; do echo "$(date +%T) START $s"; python3 -u $s > ck/drv2_$s.log 2>&1; echo "$(date +%T) END $s rc=$?"; done
echo "$(date +%T) ALLDONE"
