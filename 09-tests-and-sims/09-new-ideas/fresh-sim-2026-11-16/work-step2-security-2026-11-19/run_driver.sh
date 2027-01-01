#!/bin/bash
cd /workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step2-security-2026-11-19
umask 077
for s in s2_update_tests.py s2_rng.py s2_run_extra.py s2_resources.py; do echo "$(date +%T) START $s"; python3 -u $s > ck/drv_$s.log 2>&1; echo "$(date +%T) END $s rc=$?"; done
echo "$(date +%T) ALLDONE"
