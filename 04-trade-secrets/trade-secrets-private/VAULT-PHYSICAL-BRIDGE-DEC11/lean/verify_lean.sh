#!/bin/bash
# Re-runnable Lean verification for VaultBridge.lean (private). Writes lean/LEAN-VERIFY.txt
set -u
export PATH=$HOME/.elan/bin:$PATH
cd "$(dirname "$0")"
umask 077
OUT=LEAN-VERIFY.txt
COMP=$(lean VaultBridge.lean 2>&1); RC=$?
NSORRY=$(grep -c -E '\b(sorry|admit|axiom)\b' VaultBridge.lean)
NTHM=$(grep -c -E '^theorem ' VaultBridge.lean)
NEG=$(echo "theorem bad : 1 = 2 := by decide" | lean --stdin 2>&1); NRC=$?
sed -e 's/| openI (s : St) : s.pos = .ing -> s.iOpen = false/| openI (s : St) : s.iOpen = false/' -e 's/| openV (s : St) : s.pos = .vault -> s.vOpen = false/| openV (s : St) : s.vOpen = false/' VaultBridge.lean > /tmp/VaultBridgeMutant.$$.lean
MUTCHG=yes; cmp -s VaultBridge.lean /tmp/VaultBridgeMutant.$$.lean && MUTCHG=no
MUT=$(lean /tmp/VaultBridgeMutant.$$.lean 2>&1); MRC=$?
MUTERR=$(echo "$MUT" | grep -m3 error | cut -c1-160)
rm -f /tmp/VaultBridgeMutant.$$.lean
{
echo "PRIVATE - TRADE SECRET - DO NOT SHARE"
echo "Lean 4 machine check of VaultBridge.lean (ref-item-159)"
echo "Command: lean VaultBridge.lean"
lean --version
echo "Library: Lean 4 core only (no Mathlib)"
echo "sorry / admit / axiom lines in source: $NSORRY"
echo "theorems: $NTHM"
echo "--- compiler output begin ---"
echo -n "$COMP"
echo
echo "--- compiler output end (empty means 0 errors, 0 warnings) ---"
echo "lean exit status: $RC"
echo
echo "Negative control 1 (checker rejects a false statement; fed on stdin, nothing written):"
echo "input: theorem bad : 1 = 2 := by decide"
echo "$NEG"
echo "negative control exit status: $NRC"
echo
echo "Negative control 2 (mutant: position guards on openI and openV removed; proofs must now FAIL):"
echo "mutant differs from source: $MUTCHG"
echo "mutant exit status: $MRC (nonzero means the proofs break when the position guards are removed)"
echo "mutant first error lines:"
echo "$MUTERR"
} > $OUT
chmod 600 $OUT
exit 0
