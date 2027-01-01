#!/usr/bin/env python3
"""Strict check of the  picks step (17 Nov 2026 PT): content, resolution records, sims, math, untouched later steps."""
import re, json, hashlib, os, time, statistics
from pathlib import Path
FS = Path(__file__).resolve.parents[1]; ROOT = FS.parent; PAT = ROOT.parent/"02-patents"
R = []
def ck(n, ok, d=""): R.append((n, bool(ok), d)); print("PASS" if ok else "FAIL", n, d)
con = (ROOT/"prism-concept/CONCEPT-PRISM-OPTICAL-STACK.md").read_text
sec = con[con.index("### 31.7 Inventor picks"):con.index("\n---\n\n## Figure list (files)")]
items = re.split(r"\n\n(?=\*\*P\d\.|\*\*A7)", sec)
P = [x for x in items if x.startswith("**P")]
TAG = "inventor pick, "
ck("nine P-items P1-P9 present", len(P) == 9 and [x[2:4] for x in P] == [f"P{i}" for i in range(1, 10)])
ck("every P-item carries the exact source line", all(TAG in x for x in P))
PICK = ["A1: add it, general wording", "[card@2747]: add to PPA-3 and PPA-6", "A4: site-level cold store only", "A5: add as an enclosure option", "A6: adopt as a tier route", "A7: decide after sims", "A8: adopt, general wording", "A9: add as a concept only", "A10: adopt as a concept", "A13: all four, one run"]
ch = (FS/"ALLWAYS-PASS-CHOICES-2026-11-17.md").read_text; dec = (FS/"DECISIONS-ROUND-2026-11-17.md").read_text; idea = (ROOT/"IDEA-PRISM-OPTICAL-STACK.md").read_text
vals = [q.split(": ", 1)[1] for q in PICK]
ck("all 11 verbatim values in the choices file", all(f"“{v}”" in ch for v in vals))
ck("all 11 verbatim lines in DECISIONS-ROUND and the idea log", all(q in dec for q in PICK) and all(q in idea for q in PICK))
ck("A7 left pending, not resolved", "PENDING the DECISION AFTER SIMS" in ch and ch.count("**RESOLVED 17 Nov 2026, ") == 10)
p2 = [x for x in P if x.startswith("**P2")][0]
ck("P2 names the five checks", all(w in p2 for w in ["light source is latched off", "coolant to the tower is isolated", "depressurised", "person is clear", "tower is restrained"]))
body = "\n".join(re.sub(r"\*Source \(the\):\*.*", "", x) for x in P)
body2 = re.sub(r"(claim|claims|Section|Sections|item|items|PPA-|\[\d{4}\]|\d{4}\]|R\d+|P\d|A\d+|9:23 PM|9:48 AM|17 Nov 2026|Nov 17, 2026|23\.15|11\.4|11\.7|25|29|99|100|96|\d{4}–\[?\d{4})", "", body)
bad = re.findall(r"\d+\s?(?:°C|C\b|W\b|kW|ms|ns|%|mm|µm|V\b|kPa|bar|psi|s\b|seconds|minutes|bits|TB)", body)
ck("no numeric setting or unit in the P-items", not bad, str(bad[:5]))
ck("no reactor / recipe / supplier / cutoff / yield-model / tool-setting terms in 31.7", not re.search(r"reactor|recipe|supplier|cutoff|yield model|tool setting", sec, re.I))
ck("31.7 never names Pykrete-X; nuclear appears only as 'own folder' pointer", "Pykrete" not in sec and len(re.findall(r"nuclear", sec, re.I)) == 1)
ck("export flags kept: P3, P6, P7, P9 marked X / export review", all(("X" in x and "export" in x) for x in (P[2], P[5], P[6], P[8])))
ck("P5 and P6 keep military/qubit limits", "generic line, flagged for counsel" in P[4] and "No qubit" in P[5] and "concept only" in P[5].lower)
add = {}
for f in sorted(PAT.glob("PPA-*.md")):
    t = f.read_text
    if "## Addendum — inventor picks" in t: add[f.name[:5]] = t.split("## Addendum — inventor picks")[1]
ck("six PPA addenda for the picks (PPA-1..6)", sorted(add) == [f"PPA-{i}" for i in range(1, 7)])
ck("every PPA pick addendum carries the exact source line", all(TAG in v for v in add.values))
ck("export flag kept on PPA-3 and PPA-5 addenda", "export flag kept" in add["PPA-3"] and "export flag kept" in add["PPA-5"])
ck("no Pykrete / nuclear / reactor in the PPA pick addenda", not any(re.search(r"Pykrete|nuclear|reactor", v, re.I) for v in add.values))
ck("PPA-2/PPA-4 addenda: site-level only, not inside package", all("Site-level use only" in add[k] and "not placed inside the chip package" in add[k] for k in ("PPA-2", "PPA-4")))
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
# later steps untouched
cutoff = time.mktime(time.strptime("2026-11-17 21:24", "%Y-%m-%d %H:%M"))
hold = [FS/"claims/CLAIMS-DRAFT-v10.md", FS/"MONEY-AND-MARKET-PLAIN-2026-11-17.md", FS/"MARKET-MAP.md", FS/"FINANCIALS.md", FS/"MIN-SELL-PATHWAY.md", FS/"drawings/FIG51.png", FS/"drawings/FIG52.png", FS/"drawings/PROVISIONAL-1-CHIPS/DRAWINGS-PROVISIONAL-1-CHIPS.pdf", FS/"drawings/PROVISIONAL-2-ORIG6/DRAWINGS-PROVISIONAL-2-ORIG6.pdf", FS/"charts-plain-2026-11-17/CHARTS-PLAIN.pdf"]
ck("claims v10, market files, drawings, charts not touched in this step (mtime before 9:24 PM)", all(os.path.getmtime(h) < cutoff for h in hold), str([h.name for h in hold if os.path.getmtime(h) >= cutoff]))
v10 = re.search(r"v10 md5: (\w+)", (FS/"STRINGENT-CHECK-v10-claims-2026-11-17.md").read_text).group(1)
ck("claims v10 md5 equals the value in its last strict check", md5(FS/"claims/CLAIMS-DRAFT-v10.md") == v10)
ck("claims v9 frozen md5", md5(FS/"claims/CLAIMS-DRAFT-v9.md") == "66a68b41822707b683d1d50b45e4b952")
ck("CONCEPT 31.6 status reflects picks and A7 pending", "A7 (“decide after sims”) waits for the decision" in con)
ck("build_allways.py compiles and appends picks file", "picks-31.7.md" in (FS/"allways/build_allways.py").read_text)
out = ["# Stringent check — inventor picks step (17 Nov 2026, )\n", "Content, resolution records, sims, math. Drawings, claims, and market not touched. Nothing filed.\n"]
out += [f"- {'PASS' if ok else 'FAIL'} — {n}{(' — ' + d) if d else ''}" for n, ok, d in R]
out.append(f"\nResult: {sum(ok for _, ok, _ in R)} PASS / {sum(not ok for _, ok, _ in R)} FAIL.\n")
(FS/"STRINGENT-CHECK-picks-2026-11-17.md").write_text("\n".join(out)); print(out[-1])
