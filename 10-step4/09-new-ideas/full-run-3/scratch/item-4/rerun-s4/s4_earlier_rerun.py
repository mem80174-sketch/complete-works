#!/usr/bin/env python3
"""Re-run the EARLIER sims and tests (vsms, v2, plug-in tests, Syldrun swstack tests, derating final_audit) inside a sandbox COPY so the originals are never touched (-: all earlier sims run in the step-4 loops). Writes ck/earlier_rerun.json."""
import os, re, json, shutil, subprocess, sys, time
W = os.path.dirname(os.path.abspath(__file__)); F = os.path.dirname(W); E = W + "/sandbox_s4/earlier"; SW = W + "/sandbox_s4/sw"
if os.path.exists(E): shutil.rmtree(E)
os.makedirs(E)
for d in ("work-vsms-2026-11-19", "work-v2-2026-11-19", "work-ultimate-2026-11-19"): shutil.copytree(F + "/" + d, E + "/" + d)
if os.path.exists(SW): shutil.rmtree(SW)
os.makedirs(SW); L = "/workspace/legal/10-software-code"
shutil.copytree(L + "/swstack", SW + "/swstack"); shutil.copytree(L + "/tests", SW + "/tests"); shutil.copy(L + "/STUBS-AWAITING-project.md", SW)
def run(cwd, args, t=900):
    p = subprocess.run([sys.executable] + args, cwd=cwd, capture_output=True, text=True, timeout=t); return p.returncode, (p.stdout + p.stderr)
out = {}
for name, d, args, rx in (("vsms.py", "work-vsms-2026-11-19", ["vsms.py"], None), ("vsms_checks.py", "work-vsms-2026-11-19", ["vsms_checks.py"], r"(\d+) / (\d+) pass"),
                          ("test_plug.py (vsms plug-in on the combine)", "work-vsms-2026-11-19", ["test_plug.py"], r"live ok (True|False)"), ("v2sims.py", "work-v2-2026-11-19", ["v2sims.py"], None),
                          ("test_plug2.py (v2 plug-in + phoropter)", "work-v2-2026-11-19", ["test_plug2.py"], r"(\d+) / (\d+) pass"), ("final_audit.py 6 (derating, tier cap, regret)", "work-ultimate-2026-11-19", ["final_audit.py", "6"], r"REGRET")):
    t0 = time.time(); rc, txt = run(E + "/" + d, args); m = re.search(rx, txt) if rx else None
    out[name] = dict(exit=rc, seconds=round(time.time() - t0, 1), summary=(m.group(0) if m else "ran"), ok=(rc == 0 and (not m or "False" not in m.group(0) and (len(m.groups()) < 2 or m.group(1) == m.group(2)))))
rc, txt = run(SW, ["tests/test_all.py"]); m = re.search(r"Ran (\d+) tests", txt)
out["swstack tests/test_all.py (Syldrun lane)"] = dict(exit=rc, summary=(m.group(0) if m else "?") + (", OK" if "\nOK" in txt else ", NOT OK"), ok=("\nOK" in txt))
json.dump(out, open(W + "/ck/earlier_rerun.json", "w"), indent=1); os.chmod(W + "/ck/earlier_rerun.json", 0o600)
for k, v in out.items(): print(("PASS" if v["ok"] else "FAIL"), k, v["summary"])
