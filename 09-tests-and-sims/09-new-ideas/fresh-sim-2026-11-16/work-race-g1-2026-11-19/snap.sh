#!/bin/sh
# usage: snap.sh label ; owner-only archive (holds the sealed file)
cd /workspace/legal; T=backups/RACE-ALL-$1-$(date +%Y%m%d-%H%M%S).tgz
umask 077; tar czf $T --exclude='*.tgz' 09-new-ideas/fresh-sim-2026-11-16 10-software-code && sha256sum $T > $T.sha256; chmod 600 $T $T.sha256; echo $T
