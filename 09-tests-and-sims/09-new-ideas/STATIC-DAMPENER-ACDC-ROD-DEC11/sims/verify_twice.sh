#!/bin/bash
set -e
cd "$(dirname "$0")/.."
for i in 1 2; do
  rm -f results/*.json STATIC-DAMPENER-ACDC-ROD-REPORT.md
  bash sims/run_all.sh > /dev/null
  sha256sum results/*.json STATIC-DAMPENER-ACDC-ROD-REPORT.md > /tmp/acdc_run$i.sha
done
if diff /tmp/acdc_run1.sha /tmp/acdc_run2.sha > /dev/null; then RES="IDENTICAL"; else RES="DIFFERENT"; fi
{
  echo "2-run SHA-256 verification: $RES"
  echo "--- run 1"; cat /tmp/acdc_run1.sha
  echo "--- run 2"; cat /tmp/acdc_run2.sha
} > VERIFY-2RUN.txt
python3 sims/hygiene_check.py | tee -a VERIFY-2RUN.txt
sha256sum sims/*.py sims/*.sh results/*.json STATIC-DAMPENER-ACDC-ROD-REPORT.md > CHECKSUMS.txt
if sha256sum --status -c CHECKSUMS.txt; then echo "checksums_passing: $(wc -l < CHECKSUMS.txt) of $(wc -l < CHECKSUMS.txt)" | tee -a VERIFY-2RUN.txt; else echo "checksums_failing" | tee -a VERIFY-2RUN.txt; fi
echo "$RES"
