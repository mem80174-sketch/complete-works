#!/usr/bin/env python3
"""Strict check of the  full refresh (v11): picks folded in as items 42-51, A7 resolved, drawings, claims v11, market, records."""
import re, json, hashlib, os, time, sys, datetime
from pathlib import Path
FS = Path(__file__).resolve.parents[1]; ROOT = FS.parent; PAT = ROOT.parent/"02-patents"
sys.path.insert(0, str(FS/"allways"))
from combos import COMBOS
R = []
def ck(n, ok, d=""): R.append((n, bool(ok), d)); print("PASS" if ok else "FAIL", n, d)
def md5(p): return hashlib.md5(Path(p).read_bytes).hexdigest
con = (ROOT/"prism-concept/CONCEPT-PRISM-OPTICAL-STACK.md").read_text
s31 = con[con.index("## 31. All-ways improvement pass"):con.index("## Figure list (files)")]
A7Q = ""
# ---- content
ck("51 items R1-R51 in order", [c[0] for c in COMBOS] == [f"R{i}" for i in range(1, 52)])
picks = [c for c in COMBOS if c[4] == "P"]
ck("ten P-items R42-R51", [c[0] for c in picks] == [f"R{i}" for i in range(42, 52)])
ck("every P-item carries 'inventor pick, Nov 17, 2026' with a time", all(re.search(r"inventor pick, Nov 17, 2026, (9:23|10:50) PM PT", c[8]) for c in picks))
ck("A7 item R51 carries the  tag and the verbatim text", "inventor pick, " in picks[-1][8] and A7Q in picks[-1][8])
ck("A7 default six and optional distinct build both in R51", "six standard tower ratings" in picks[-1][7] and "optional choice" in picks[-1][7])
ck("A7 verbatim text in choices file, DECISIONS-ROUND, idea log, counsel list", all(A7Q in (p).read_text for p in (FS/"ALLWAYS-PASS-CHOICES-2026-11-17.md", FS/"DECISIONS-ROUND-2026-11-17.md", ROOT/"IDEA-PRISM-OPTICAL-STACK.md", FS/"COUNSEL-LIST-2026-11-17.md")))
ch = (FS/"ALLWAYS-PASS-CHOICES-2026-11-17.md").read_text
ck("no choice left pending; A7 RESOLVED ", "PENDING" not in ch and "**RESOLVED 17 Nov 2026, " in ch and ch.count("**RESOLVED 17 Nov 2026, ") == 10)
st = json.loads((FS/"allways/stats.json").read_text)
ck("stats: 51 = 34 + 5 + 8 + 4; W 10 + D 31 + P 10; 49 applied + 2 recorded", st["total"] == 51 and (st["byg"]["O>N"], st["byg"]["N>O"], st["byg"]["S"], st["byg"]["N>N"]) == (34, 5, 8, 4) and (st["W"], st["D"], st["P"]) == (10, 31, 10) and st["applied"] == 49 and st["recorded"] == 2)
ck("CONCEPT 31 text counts equal items", s31.count("\n**") >= 51 and all(f"\n**{i}. " in s31 for i in range(1, 52)))
ck("section 31 status names items 42-51 and no open choices", "All choices A1-A13 are resolved" in s31 and "items 42-51" in s31)
body = " ".join(c[7] for c in picks)
bad = re.findall(r"\d+\s?(?:°C|C\b|W\b|kW|ms|ns|%|mm|µm|V\b|kPa|bar|psi|s\b|seconds|minutes|bits|TB)", body)
ck("no numeric setting or unit in the P-item texts", not bad, str(bad[:5]))
ck("P-items: no reactor / recipe / supplier / cutoff / Pykrete / reverse-mode terms", not re.search(r"reactor|recipe|supplier|cutoff|Pykrete|reverse mode|run-hot|NP-7", " ".join(" ".join(map(str, c[1:])) for c in picks), re.I))
ck("export flag X on R44, R47, R48, R50 (export review kept)", all(c[5] == "X" for c in picks if c[0] in ("R44", "R47", "R48", "R50")))
ck("military generic line kept on R46", "Military and aircraft use stay the generic line, flagged for counsel" in picks[4][9])
ck("nuclear appears in 31 only as the separate-set pointer and matrix column", len(re.findall(r"nuclear", s31, re.I)) <= 8 and "Pykrete" not in s31)
# ---- sims (unchanged models; saved runs re-verified)
# sims and math
a13 = json.loads((FS/"results/a13_gen1_levers_2026_11_17.json").read_text)
ck("A13 baseline reproduced saved run (0 differences)", a13["baseline_reproduction_differences"] == 0)
ck("A13 calls = 7 settings x 3 GPU x 5 sites x 3 widths x 3 lines = 945", a13["n_calls"] == 945 == 7*3*5*3*3)
ck("A13: 0 of 135 ok in every setting", all(v["ok"] == 0 and v["n"] == 135 for v in a13["scenarios"].values))
rows = a13["rows"]
g = lambda s, w, l, gpu="gpu60_t5bA", a=1: [r for r in rows if r["scen"].startswith(s) and r["bits"] == w and r["line"] == l and r["gpu"] == gpu and r["around"] == a][0]["margin"]
ck("A13 margins quoted in 31.8 / report (P line -11.6 to -4.1; -67.4 to -56.1; -123.1 to -108.0; C 8,192 reaches 7.4)",
   (g("S0", 8192, "P"), g("ALL", 8192, "P"), g("S0", 12288, "P"), g("ALL", 12288, "P"), g("S0", 16384, "P"), g("ALL", 16384, "P"), g("ALL", 8192, "C")) == (-11.6, -4.1, -67.4, -56.1, -123.1, -108.0, 7.4))
ck("A13 point gains quoted (7.5, 11, 15 points)", (round(g("ALL", 8192, "P")-g("S0", 8192, "P"), 1), round(g("ALL", 12288, "P")-g("S0", 12288, "P")), round(g("ALL", 16384, "P")-g("S0", 16384, "P"))) == (7.5, 11, 15))
ref = json.loads((FS/"results/a13_ref_cooling_classes_2026_11_17.json").read_text)["rows"]
okset = lambda c, k, w: all(r["ok"] for r in ref if r["cool"] == c and r["knobs"].startswith(k) and r["bits"] == w)
ck("cooling-class statements (C2 8,192; C3 12,288; C4 16,384; C3 16,384 fails; C3+all four C-line only)",
   okset("C2", "baseline", 8192) and okset("C3", "baseline", 12288) and okset("C4", "baseline", 16384) and not okset("C3", "baseline", 16384)
   and [r["ok"] for r in ref if r["cool"] == "C3" and r["knobs"].startswith("ALL") and r["bits"] == 16384] == [True, False, False])
a7 = json.loads((FS/"results/a7_tower_ratings_2026_11_17.json").read_text)
cfg = a7["by_gen"]["Gen-1"]["k6"]["rows"] + a7["by_gen"]["Gen-2"]["k6"]["rows"]
ck("A7: 36 configs, 30 distinct widths today, 12 pools at k=6 (60% fewer)", len(cfg) == 36 and a7["total"]["distinct_widths_today"] == 30 and a7["total"]["pools_k6"] == 12 and round(100*(30-12)/30) == 60)
def wl(rows): return sum(r["throughput_loss_pct"]*r["n"]*r["own_bits"] for r in rows)/sum(r["n"]*r["own_bits"] for r in rows)
ck("A7 weighted losses recomputed from rows (k3 13.2/10.9; k6 1.8/0.8)", [round(wl(a7["by_gen"][gn][k]["rows"]), 1) for k in ("k3", "k6") for gn in ("Gen-1", "Gen-2")] == [13.2, 10.9, 1.8, 0.8])
ck("A7 round-down never raises heat beyond 0.2 margin points", min(r["margin_std"]-r["margin_own"] for r in cfg) >= -0.2-1e-9)
rep = (FS/"PICKS-SIM-REPORT-2026-11-17.md").read_text
ck("report states no invented cost data", "not estimated" in rep and "did not invent" in rep)
# models not edited
def md5(p): return hashlib.md5(Path(p).read_bytes).hexdigest
ok = True; n = 0
for f in (FS/"work-merged").rglob("*.py"):
    c = FS/"work-a13-levers"/f.relative_to(FS/"work-merged"); n += 1
    if not c.exists or md5(f) != md5(c): ok = False
ck(f"copy identical to work-merged ({n} .py files); base_v6.py and ceiling_v4.py not edited", ok)
prev = json.loads((FS/"results/allways_levers_screen.json").read_text)["model_md5"]
ck("sims/cmp_rack_x.py md5 unchanged since the 4:05 PM ledger", md5(FS/"sims/cmp_rack_x.py") == prev["cmp_rack_x.py"])
ck("work-merged base_v6.py older than this step", os.path.getmtime(FS/"work-merged/prism-concept/base-v6/sims/base_v6.py") < time.mktime(time.strptime("2026-11-17 21:20", "%Y-%m-%d %H:%M")))

# ---- drawings
D = FS/"drawings"
ck("FIG53-56 PNG and SVG exist, FIG51-52 refreshed", all((D/f"FIG{n}.png").exists and (D/f"FIG{n}.svg").exists for n in (51, 52, 53, 54, 55, 56)))
p1 = sorted((D/"PROVISIONAL-1-CHIPS").glob("FIG*.png")); p2 = sorted((D/"PROVISIONAL-2-ORIG6").glob("FIG*.png")); pn = sorted((D/"PROVISIONAL-2-NUCLEAR").glob("FIG*.png"))
ck("sets: P1 56 sheets, P2 28 sheets, nuclear 3 sheets (unchanged)", (len(p1), len(p2), len(pn)) == (56, 28, 3))
from PIL import Image
import subprocess
def pages(pdf):
    o = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    return int(re.search(r"Pages:\s+(\d+)", o).group(1))
ck("PDF pages: P1 56, P2 28, nuclear 3, V11 addendum 8", (pages(D/"PROVISIONAL-1-CHIPS/DRAWINGS-PROVISIONAL-1-CHIPS.pdf"), pages(D/"PROVISIONAL-2-ORIG6/DRAWINGS-PROVISIONAL-2-ORIG6.pdf"), pages(D/"PROVISIONAL-2-NUCLEAR/DRAWINGS-NUCLEAR-SEPARATE.pdf"), pages(D/"DRAWINGS-V11-ADDENDUM.pdf")) == (56, 28, 3, 8))
src = (D/"make_drawings_v11_add.py").read_text
txt = " ".join(re.findall(r'"([^"]{6,})"', src.split('"""', 2)[2]))
ck("drawing source text: no dollar sign, no nuclear/reactor/Pykrete/ITAR, no performance headline", "$" not in txt and not re.search(r"nuclear|reactor|Pykrete|ITAR|reverse mode", txt, re.I) and not re.search(r"faster|x faster|\d+ ?(TB|PB|GHz|Gbps)", txt))
ck("FIG52 counts come from the data and the '13 open choices' wording is gone", "Open choices that are not in the drafts" not in src and "choices are resolved" in src)
idx = (D/"PROVISIONAL-1-CHIPS/DRAWINGS-P1-INDEX.md").read_text + (D/"PROVISIONAL-2-ORIG6/DRAWINGS-P2-INDEX.md").read_text
ck("indexes say n/56 and n/28 and list FIG53-56 and P2 FIG28", "n/56" in idx and "n/28" in idx and all(f"FIG5{k}" in idx for k in (3, 4, 5, 6)) and "FIG28" in idx)
ck("old stale strings 'n/52' / 'n/27' absent from the live indexes", "n/52" not in idx and "n/27" not in idx)
# ---- claims
v11 = (FS/"claims/CLAIMS-DRAFT-v11.md").read_text
ck("claims v10 frozen md5", md5(FS/"claims/CLAIMS-DRAFT-v10.md") == "1db53e092f737cdc07fc9c4b201daad5")
ck("claims v9 frozen md5", md5(FS/"claims/CLAIMS-DRAFT-v9.md") == "66a68b41822707b683d1d50b45e4b952")
chk = (FS/"STRINGENT-CHECK-v11-claims-2026-11-17.md").read_text
ck("v11 strict check 21 PASS / 0 FAIL and md5 recorded equals file", "Result: 21 PASS / 0 FAIL" in chk and md5(FS/"claims/CLAIMS-DRAFT-v11.md") in chk)
fee = lambda i, t: 400 + (i-3)*120 + (t-20)*40
ck("fee math: 14/218 = 9640, 17/218 = 10000, +320 vs v10, 14/199 = 8880", (fee(14, 218), fee(17, 218), fee(14, 218)-fee(14, 210), fee(14, 199)) == (9640, 10000, 320, 8880))
# ---- market
mm = (FS/"MONEY-AND-MARKET-PLAIN-2026-11-17.md").read_text
sec7 = mm[mm.index("## 7. What the  refresh"):]
dollars = set(re.findall(r"USD [\d,\.]+", sec7))
ck("market section 7: only fee-formula dollar figures (9,640 / 10,000 / 320 / 8,880 / 9,240 / 9,320 / 9,680 / 40)", dollars <= {"USD 9,640", "USD 10,000", "USD 320", "USD 8,880", "USD 9,240", "USD 9,320", "USD 9,680", "USD 40", "USD 9,240."}, str(sorted(dollars)))
ck("market section 7 says no cost or yield is estimated for A6/A7", "No yield, saving, or price is estimated" in sec7 and "not estimated" in sec7)
ck("charts 06 and 07 and the 7-page chart PDF exist", all((FS/"charts-plain-2026-11-17"/n).exists for n in ("06-tower-sizes-six-default-distinct-optional.png", "07-gen1-what-closes-the-gap.png")) and pages(FS/"charts-plain-2026-11-17/CHARTS-PLAIN.pdf") == 7)
ck("fee strings updated in FINANCIALS, MIN-SELL-PATHWAY, MONEY, chart 1", all(x in (FS/f).read_text for x, f in (("$9,640", "FINANCIALS.md"), ("$9,640", "MIN-SELL-PATHWAY.md"), ("USD 9,640", "MONEY-AND-MARKET-PLAIN-2026-11-17.md"), ("USD 9,640", "charts-plain-2026-11-17/make_plain_charts.py"))))

out = [f"# Stringent check —  full refresh, v11 (run 17 Nov 2026, {datetime.datetime.now.strftime('%-I:%M %p')} PT)\n", "Content, math, drawings, claims, market. Nothing filed, sent, paid, or contacted.\n"]
out += [f"- {'PASS' if ok else 'FAIL'} — {n}{(' — ' + d) if d else ''}" for n, ok, d in R]
out.append(f"\nResult: {sum(ok for _, ok, _ in R)} PASS / {sum(not ok for _, ok, _ in R)} FAIL.\n")
(FS/"STRINGENT-CHECK-refresh-v11-2026-11-17.md").write_text("\n".join(out)); print(out[-1])
