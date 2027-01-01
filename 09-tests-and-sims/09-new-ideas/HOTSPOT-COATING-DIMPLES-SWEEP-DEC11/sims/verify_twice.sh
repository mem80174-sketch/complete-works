#!/bin/bash
set -e
cd "$(dirname "$0")/.."
for i in 1 2; do
  rm -f results/*.json HOTSPOT-COATING-DIMPLES-REPORT.md
  bash sims/run_all.sh > /dev/null
  sha256sum results/*.json HOTSPOT-COATING-DIMPLES-REPORT.md > /tmp/hotspot_run$i.sha
done
if diff /tmp/hotspot_run1.sha /tmp/hotspot_run2.sha > /dev/null; then RES="IDENTICAL"; else RES="DIFFERENT"; fi
{
  echo "2-run SHA-256 verification: $RES"
  echo "--- run 1"; cat /tmp/hotspot_run1.sha
  echo "--- run 2"; cat /tmp/hotspot_run2.sha
} > VERIFY-2RUN.txt
python3 sims/hygiene_check.py | tee -a VERIFY-2RUN.txt
sha256sum sims/*.py sims/*.sh results/*.json HOTSPOT-COATING-DIMPLES-REPORT.md > CHECKSUMS.sha256
if sha256sum --status -c CHECKSUMS.sha256; then echo "checksums_passing: $(wc -l < CHECKSUMS.sha256) of $(wc -l < CHECKSUMS.sha256)" | tee -a VERIFY-2RUN.txt; else echo "checksums_failing" | tee -a VERIFY-2RUN.txt; fi
echo "$RES"
