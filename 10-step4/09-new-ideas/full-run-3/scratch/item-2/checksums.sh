#!/bin/bash
# read-only gate checksums, same as  raw (protected.sha + 7 live packet SHA256SUMS.txt)
cd /workspace/legal
sha256sum -c 09-new-ideas/big-run-/scratch/protected.sha 2>&1
echo "===PACKETS==="
for d in ./10-filing-packet ./ppa-16-packet-2026-11-24 ./ppa-17-packet-2026-11-24 ./ppa-18-packet-2026-11-24 ./ppa-19-packet-2026-11-27 ./ppa-20-build-detail-draft ./ppa-20b-build-detail-draft; do echo "-- $d --"; (cd $d && sha256sum -c SHA256SUMS.txt 2>&1); done
