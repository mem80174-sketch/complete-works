#!/usr/bin/env python3
"""Counts and sums after the  refresh. Appends a dated section to ALLWAYS-MATH-AND-RECHECK-2026-11-17.md."""
import re, json, hashlib, sys, datetime, subprocess
from pathlib import Path
from collections import Counter
FS = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(FS/"allways"))
from combos import COMBOS
con = (FS.parent/"prism-concept/CONCEPT-PRISM-OPTICAL-STACK.md").read_text()
R = []
def ck(n, ok, d=""): R.append((n, bool(ok), d))
g = Counter(c[1] for c in COMBOS); b = Counter(c[4] for c in COMBOS)
ck("51 items = 34 + 5 + 8 + 4", len(COMBOS) == 51 and (g["O>N"], g["N>O"], g["S"], g["N>N"]) == (34, 5, 8, 4), str(dict(g)))
ck("basis W + D + P = 51 (10 + 31 + 10)", (b["W"], b["D"], b["P"]) == (10, 31, 10), str(dict(b)))
ck("49 applied + 2 recorded = 51", sum(1 for c in COMBOS if c[0] not in ("R36", "R37")) == 49)
st = json.loads((FS/"allways/stats.json").read_text())
ck("stats.json equals the data", st["total"] == 51 and st["P"] == 10 and st["byg"] == dict(g))
ck("export-flagged items = 16 (12 older + R44, R47, R48, R50)", sum(1 for c in COMBOS if c[5] == "X") == 16 and len(st["X"]) == 16)
ck("every id R1..R51 appears in CONCEPT section 31", all(f"\n**{i}. " in con for i in range(1, 52)))
ck("matrix cell items all exist (R-numbers in 31.5 within R1..R51)", all(1 <= int(x) <= 51 for x in re.findall(r"R(\d+)", con[con.index("### 31.5"):con.index("### 31.6")])))
target = Counter(t for c in COMBOS for t in c[3])
ck("targets: scale 26, chip gens 21, fanless 17, CPU 15, tiers 12, quantum 12, factory 8", (target["SC"], target["G"], target["FQ"], target["CP"], target["TI"], target["Q"], target["FM"]) == (26, 21, 17, 15, 12, 12, 8))
fee = lambda i, t: 400 + (i-3)*120 + (t-20)*40
ck("fee 14/218 = 400 + 11x120 + 198x40 = 9640; 17/218 = 400 + 14x120 + 198x40 = 10000", (fee(14, 218), fee(17, 218)) == (9640, 10000), f"{fee(14,218)} / {fee(17,218)}")
ck("increment vs v10 = 8 x 40 = 320; vs v9 (14/199) = 19 x 40 = 760", fee(14, 218)-fee(14, 210) == 320 and fee(14, 218)-fee(14, 199) == 760)
ck("trim all 19 optional dependents: 8880 / 9240", (fee(14, 199), fee(17, 199)) == (8880, 9240))
a7 = json.loads((FS/"results/a7_tower_ratings_2026_11_17.json").read_text())
ck("A7: 30 pools today, 12 at six ratings (60% fewer); weighted loss 1.8 / 0.8 percent", a7["total"]["distinct_widths_today"] == 30 and a7["total"]["pools_k6"] == 12 and round(a7["by_gen"]["Gen-1"]["k6"]["loss_weighted_pct"], 1) == 1.8 and round(a7["by_gen"]["Gen-2"]["k6"]["loss_weighted_pct"], 1) == 0.8)
ck("A7: Gen-1 12 + Gen-2 18 distinct widths = 30", a7["by_gen"]["Gen-1"]["distinct_widths_today"] + a7["by_gen"]["Gen-2"]["distinct_widths_today"] == 30)
a13 = json.loads((FS/"results/a13_gen1_levers_2026_11_17.json").read_text())
ck("A13: 7 settings x 135 rows = 945 calls; 0 ok in every setting", a13["n_calls"] == 945 and all(v["ok"] == 0 for v in a13["scenarios"].values()))
md5 = lambda p: hashlib.md5(Path(p).read_bytes()).hexdigest()
ck("claims v1-v10 frozen: v9 and v10 md5", md5(FS/"claims/CLAIMS-DRAFT-v9.md") == "66a68b41822707b683d1d50b45e4b952" and md5(FS/"claims/CLAIMS-DRAFT-v10.md") == "1db53e092f737cdc07fc9c4b201daad5")
sc = subprocess.run([sys.executable, str(FS/"allways/check_section31.py")], capture_output=True, text=True).stdout
ck("check_section31.py: 16 PASS / 0 FAIL", "16 PASS, 0 FAIL" in sc)
fc = subprocess.run([sys.executable, str(FS/"sims/final_checks_allways_2026_11_17.py")], capture_output=True, text=True).stdout
ck("final_checks_allways: 23 PASS / 0 FAIL", fc.count("[PASS]") == 23 and fc.count("[FAIL]") == 0)
p = sum(x[1] for x in R)
out = f"\n\n## Re-run after the  refresh ({datetime.datetime.now().strftime('%-I:%M %p')} PT, 17 Nov 2026)\n\nNothing filed. Counts and sums after the ten picks were folded in as items 42-51. No model input changed; no new physics sim was needed.\n\n" + "\n".join(f"- {'PASS' if ok else 'FAIL'} — {n}" + (f" — {d}" if d else "") for n, ok, d in R) + f"\n\nResult: {p} PASS / {len(R)-p} FAIL.\n"
f = FS/"ALLWAYS-MATH-AND-RECHECK-2026-11-17.md"
t = f.read_text()
t = t[:t.index("\n\n## Re-run after the ")] if "## Re-run after the " in t else t
f.write_text(t.rstrip("\n") + out)
print(out)
