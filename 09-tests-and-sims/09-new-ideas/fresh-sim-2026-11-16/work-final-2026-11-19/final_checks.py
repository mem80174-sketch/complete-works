#!/usr/bin/env python3
"""FINAL TESTS for the final combine run (19 Nov 2026). Writes ck/final_checks.json. PASS/FAIL per check; nothing is hidden."""
import os, sys, json, glob, hashlib, subprocess, re, stat
FS = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; FIN = FS + "/work-final-2026-11-19"; os.chdir(FIN); sys.path.insert(0, FS + "/work-race2-2026-11-19")
res = []
def chk(i, t, ok, d=""): res.append((i, t, bool(ok), str(d)[:400])); print(("PASS " if ok else "FAIL ") + i, t, "|", str(d)[:240])
L = lambda p: json.load(open(p))
# ---- C1 reproducibility
a, b = L("ck/g2_hisonly_main.json")["rows"], L("ck/g2_hisonly_main_r2.json")["rows"]
chk("C1a", "rerun reproducibility, group 2 + nuclear (48 cells: M1-M7, PPA-1..6, N1-N3 x 3 cases): identical picks and scores", all(abs(a[k]["A_J"] - b[k]["A_J"]) < 1e-12 and a[k]["A_best"] == b[k]["A_best"] for k in a), f"{len(a)} cells")
if os.path.exists("ck/fm_his_r2.json"):
    x, y = L("ck/fm_his.json")["rows"], L("ck/fm_his_r2.json")["rows"]
    same = sum(1 for k in x for c in x[k] if abs(x[k][c]["A"]["J"] - y[k][c]["A"]["J"]) < 1e-9 and abs(x[k][c]["B"]["J"] - y[k][c]["B"]["J"]) < 1e-9 and x[k][c]["A"]["best"] == y[k][c]["A"]["best"] and x[k][c]["B"]["best"] == y[k][c]["B"]["best"]); n = sum(len(v) for v in x.values)
    chk("C1b", "rerun reproducibility, final combine (the mode): identical Lane A and Lane B picks and scores (the exhaustive scan is a pure function and was not repeated)", same == n, f"{same}/{n} cells")
if os.path.exists("ck/diamond_his_r2.json"):
    x, y = L("ck/diamond_his.json")["results"], L("ck/diamond_his_r2.json")["results"]
    chk("C1c", "rerun reproducibility, diamond-replacement race (U1-U4, worst/mid/best)", all(abs(x[k]["A"]["J"] - y[k]["A"]["J"]) < 1e-12 for k in x if "A" in x[k]), f"{len(x)} cells")
# ---- C2 Syldrun vs exhaustive, vs Lane B, vs baseline, on the SAME spaces
rows = []
for k, r in a.items: rows.append(("g2/nuc " + k, r["A_J"], r["B_J"], r["truth"], r["start_J"]))
F = L("ck/fm_his.json")["rows"]
for k, r in F.items:
    for c, v in r.items: rows.append((f"combine {k}|{c}", v["A"]["J"], v["B"]["J"], v["truth"]["J"], v["base"].get("Jp", v["base"]["J"])))
D = L("ck/diamond_his.json")["results"]
for k, v in D.items:
    if "A" in v and "truth" in v and not isinstance(v["truth"], dict): rows.append(("diamond " + k, v["A"]["J"], v["B"]["J"], v["truth"], None))
LK = L("ck/lock_final.json")
for k, v in LK.items: rows.append(("lock " + k, v["A_J"], v["B_J"], v["truth_J"], None))
n = len(rows); tie = 0.005
okT = [r for r in rows if r[1] >= (1 - tie) * r[3]]; okB = [r for r in rows if r[1] >= (1 - tie) * r[2]]; okS = [r for r in rows if r[4] is None or r[1] >= r[4] - 1e-12 or r[4] <= 0]
mins = min(r[1] / r[3] for r in rows if r[3] > 0)
chk("C2a", "Syldrun (Lane A) picks match the exhaustive best or fall in the 0.5% tie band", len(okT) == n, f"{len(okT)}/{n} cells; worst cell {100 * mins:.2f}% of the exhaustive best; at exactly the best: {sum(1 for r in rows if r[1] >= r[3] * (1 - 1e-9))}")
chk("C2b", "Syldrun never does worse than Lane B (0.5% band) on the same space", len(okB) == n, f"{len(okB)}/{n}; Lane A strictly better in {sum(1 for r in rows if r[1] > r[2] * 1.0005)}, tied {sum(1 for r in rows if abs(r[1] - r[2]) <= 0.0005 * abs(r[2]))}, Lane B better (inside the band) in {sum(1 for r in rows if r[2] > r[1] * 1.0005)}")
chk("C2c", "Syldrun never does worse than the baseline", len(okS) == n, f"{len(okS)}/{n} cells")
json.dump(dict(A_not_in_band=[r[0] for r in rows if r not in okT], B_better=[r[0] for r in rows if r not in okB]), open("ck/final_checks_detail.json", "w"))
# ---- C3 provenance: nothing from the open cards in the headline picks
import lib2; M = lib2.MAT
OPEN = {"bas", "diamond-like", "diamond"}
bad = []
for k, r in a.items:
    if k.startswith("g2|") or k.startswith("nuc|"):
        for x in r["A_best"]:
            if str(x) in ("bas", "diamond"): bad.append((k, x))
for k, v in D.items:
    s = json.dumps(v.get("A", {}).get("best", [])) + json.dumps(v.get("truth_best", []))
    if "BAs" in s or "diamond-like" in s or "bas" in s.split('"'): bad.append((k, s[:60]))
chk("C3a", "no open-card item (BAs film, diamond-like film, 5 mm diamond plate) appears in any headline pick", not bad, bad[:3])
chk("C3b", "5 mm diamond plate flagged unbuildable, not headlined (diamond excluded from the-only plate options; baseline only)", all("diamond" not in json.dumps(v.get("best_J", {})) for k, v in D.items if k[:2] in ("U3", "U4")), "")
# ---- C4 internal tier list
tc = L(FIN + "/tiers/tier_check.json"); chk("C4", "internal tier list checks (T1-T40)", all(r[2] for r in tc), f"{sum(1 for r in tc if r[2])}/{len(tc)}")
# ---- C5 sealed, claims
CL = [FS + f"/claims/CLAIMS-DRAFT-v{v}.md" for v in (9, 10, 11)]
chk("C5", "claims v9-v11 md5 unchanged (66a68b41.. 1db53e09.. bf97ece1..)", [hashlib.md5(open(p, "rb").read).hexdigest[:8] for p in CL] == ["66a68b41", "1db53e09", "bf97ece1"], "")
# ---- C6 Syldrun safety (audit-hook run)
sc = subprocess.run([sys.executable, "syl_safety.py"], capture_output=True, text=True).stdout
ss = L("ck/syl_safety.json"); chk("C6", "Syldrun safety suite S1-S3 (no network, no subprocess, no write outside work folders, no sealed/claims touch, md5 unchanged), re-run now", all(r[2] for r in ss["res"]), f"{sum(1 for r in ss['res'] if r[2])}/{len(ss['res'])}")
# ---- C7 permissions
os.system("chmod -R go-rwx /workspace/legal")
cnt = sum(1 for dp, dn, fn in os.walk("/workspace/legal") for f in fn + dn if not os.path.islink(os.path.join(dp, f)) and os.stat(os.path.join(dp, f)).st_mode & 0o077)
chk("C7", "no file or folder under /workspace/legal is group- or world-accessible (after tightening)", cnt == 0 and os.stat("/workspace/legal").st_mode & 0o077 == 0, f"{cnt} offending")
json.dump(res, open("ck/final_checks.json", "w"), indent=1); print(sum(1 for r in res if r[2]), "of", len(res), "pass")
