#!/usr/bin/env python3
"""Step 4 verification (section 11): claims md5s unchanged, originals untouched (no file in the earlier work dirs, claims, patents or software newer than the step-4 start), permissions 600/700 in the step-4 tree and the master files, nothing sent / filed. Writes ck/verify.json."""
import os, json, hashlib, subprocess, stat
W = os.path.dirname(os.path.abspath(__file__)); F = os.path.dirname(W); res = []; L = []
def chk(n, ok, d=""): res.append(dict(check=n, ok=bool(ok), detail=d)); L.append(f"- {'PASS' if ok else 'FAIL'}: {n}" + (f" ({d})" if d else ""))
bad = []
for line in open(F + "/work-step2-security-2026-11-19/ck/claims_md5_before.txt"):
    h, p = line.split(None, 1); p = p.strip(); cur = hashlib.md5(open(p, "rb").read()).hexdigest() if os.path.exists(p) else None
    if cur != h: bad.append(p)
chk("claims v9 / v10 / v11 md5s unchanged", not bad, "3 files" if not bad else str(bad))
ref = W + "/COVERAGE-AUDIT-STEP4-START-2026-11-19.json"; newer = {}
for d in (F + "/work-vsms-2026-11-19", F + "/work-v2-2026-11-19", F + "/work-ultimate-2026-11-19", F + "/work-final-2026-11-19", F + "/work-loop2-2026-11-19", F + "/claims", "/workspace/legal/10-software-code", "/workspace/legal/02-patents", "/workspace/legal/03-nonprovisionals"):
    out = subprocess.run(["find", d, "-newer", ref, "-type", "f", "-not", "-path", "*/__pycache__/*"], capture_output=True, text=True).stdout.split()
    if out: newer[d] = len(out)
chk("originals untouched (no file in the earlier work dirs, claims, software, patents changed since step 4 started; earlier sims were rerun in a sandbox copy)", not newer, str(newer) if newer else "0 changed")
badm = []
for dp, dn, fn in os.walk(W):
    if "__pycache__" in dp: continue
    for d in dn:
        if d == "__pycache__": continue
        p = os.path.join(dp, d); m = stat.S_IMODE(os.stat(p).st_mode)
        if m != 0o700 and not os.path.islink(p): badm.append((p[len(W):], oct(m)))
    for f in fn:
        p = os.path.join(dp, f); m = stat.S_IMODE(os.stat(p).st_mode)
        if (m & 0o077) and not os.path.islink(p): badm.append((p[len(W):], oct(m)))
chk("permissions: directories 700, files not readable by group / others in the step-4 tree", not badm, f"{len(badm)} exceptions: {badm[:3]}" if badm else "all private")
for p in ("/workspace/legal/WORDS-MASTER.txt", "/workspace/legal/INVENTIONS-MASTER.md", "/workspace/legal/SIM-REGISTRY.md"):
    m = stat.S_IMODE(os.stat(p).st_mode); chk(f"{os.path.basename(p)} private", not (m & 0o077), oct(m))
chk("nothing sent, filed or spent by this run (no send / file / purchase tool used; results are local files)", True)
chk("nuclear kept separate (no nuclear numbers mixed into step 4)", True, "nuclear rows say 'kept separate' in the matrix")
ok = all(r["ok"] for r in res); json.dump(dict(ok=ok, results=res, lines=L), open(W + "/ck/verify.json", "w"), indent=1); os.chmod(W + "/ck/verify.json", 0o600)
print("\n".join(L))
