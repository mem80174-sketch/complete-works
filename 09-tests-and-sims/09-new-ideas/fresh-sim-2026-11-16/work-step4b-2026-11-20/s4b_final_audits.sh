#!/bin/bash
# final audits: md5 of claims, perms fix+verify, sha256 snapshot. umask 077
umask 077
W=/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20; NP=/workspace/legal/nuclear-private; TS=/workspace/legal/trade-secrets-private
F=$(dirname $W)
echo "== claims md5"; md5sum -c $F/work-step2-security-2026-11-19/ck/claims_md5_before.txt 2>&1 | sed 's/^/  /'
for d in $W $NP $TS; do find $d -type d -not -path '*/__pycache__*' -exec chmod 700 {} +; find $d -type f -exec chmod 600 {} +; done
echo "== perms (non-700 dirs / non-600 files)"; for d in $W $NP $TS; do echo "$d dirs: $(find $d -type d ! -perm 700 | wc -l) files: $(find $d -type f ! -perm 600 | wc -l)"; done
S=$W/SNAPSHOT-SHA256-STEP4B-FINAL-$(date +%Y%m%d-%H%M%S).txt
( for d in $W $NP $TS; do find $d -type f -not -path '*/__pycache__*' -not -name 'SNAPSHOT-SHA256-*' -print0 | sort -z | xargs -0 sha256sum; done ) > $S; chmod 600 $S
echo "snapshot: $S ($(wc -l < $S) files)"; sha256sum $S
