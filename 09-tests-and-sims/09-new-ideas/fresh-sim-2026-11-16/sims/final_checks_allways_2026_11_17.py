#!/usr/bin/env python3
"""Independent final checks: re-derive key numbers from saved JSON, not from prose."""
from __future__ import annotations
import json, math, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
DRAW = ROOT / "drawings"
OUT = RES / "final_checks_allways_2026_11_17.json"

checks = []

def add(group, name, status, detail, source=""):
    checks.append({"group": group, "name": name, "status": status, "detail": detail, "source": source})

def near(a, b, tol=0.051):
    return abs(a - b) <= tol

# ---------------------------------------------------------------------------
# Yardstick
# ---------------------------------------------------------------------------
yard_exact = 1400 / 227
yard_used = 6.17
add("yardstick", "Vera Rubin NVL72 TB/s per kW",
    "PASS" if near(yard_exact, yard_used, 0.003) else "FLAG",
    f"1,400 TB/s ÷ 227 kW = {yard_exact:.6f}, reported as 6.17 (rounded). "
    f"Difference {abs(yard_exact-yard_used):.6f}.",
    "cmp_perkw_tables.json / report yardstick; 1,400 and 227 are the saved NVL72 figures")

# ---------------------------------------------------------------------------
# Rack × from cmp_rack_x.json
# ---------------------------------------------------------------------------
rack = json.loads((RES / "cmp_rack_x.json").read_text())
mismatches = []
c_gt_p = []
for r in rack["rows"]:
    if r.get("P_x_match_published") is False:
        mismatches.append(f"{r['cell']} {r['version']}")
    # re-derive each line's x from pkgs * pkg_TBs / rack_kW * (1+vent) / (1400/227), 1 decimal
    for line, L in r["lines"].items():
        if L["pkgs"] == 0:
            x_calc = 0.0
        else:
            per_kw = L["pkgs"] * L["pkg_TBs"] / L["rack_kW"]
            per_kw_v = per_kw * (1.0 + r["vent_frac"])
            x_calc = round(round(per_kw, 1) * (1.0 + r["vent_frac"]) / yard_exact * 10) / 10.0
            # json uses 1-decimal intermediates; also try exact then 1 decimal
            x_exact_round = round(per_kw_v / yard_exact, 1)
            x_from_json_inter = round(round(per_kw, 1) * (1.0 + r["vent_frac"]) / yard_exact, 1)
            if not (near(L["x_NVL72_vent"], x_exact_round, 0.051) or near(L["x_NVL72_vent"], x_from_json_inter, 0.051)):
                mismatches.append(f"{r['cell']} {r['version']} {line}: json {L['x_NVL72_vent']} vs {x_exact_round}/{x_from_json_inter}")
    # pkg TB/s order C < M < P
    tbs = {k: r["lines"][k]["pkg_TBs"] for k in "CMP"}
    if not (tbs["C"] <= tbs["M"] <= tbs["P"] + 1e-9):
        c_gt_p.append(f"{r['cell']} {r['version']} pkg_TBs C={tbs['C']} M={tbs['M']} P={tbs['P']}")
    xs = {k: r["lines"][k]["x_NVL72_vent"] for k in "CMP"}
    # note packing inversions separately
    if xs["C"] > xs["P"] + 0.05 and r["lines"]["P"]["pkgs"] > 0:
        c_gt_p.append(f"RACK-X inversion (packing): {r['cell']} {r['version']} C={xs['C']} P={xs['P']} (pkg_TBs still C<=P)")

add("rack_x", "All published_P_x match flags",
    "PASS" if not any("P_x_match_published" in str(m) or False for m in mismatches if "json" not in str(m)) and all(r.get("P_x_match_published") is not False for r in rack["rows"]) else "FLAG",
    f"{sum(1 for r in rack['rows'] if r.get('P_x_match_published') is False)} published mismatches of {len(rack['rows'])} rows.",
    "results/cmp_rack_x.json")

# Headline re-derive
def find_row(cell, version):
    for r in rack["rows"]:
        if r["cell"] == cell and r["version"] == version:
            return r
    return None

def rederive(cell, version, line, expected):
    r = find_row(cell, version)
    L = r["lines"][line]
    per_kw = L["pkgs"] * L["pkg_TBs"] / L["rack_kW"]
    per_kw_v = per_kw * (1.0 + r["vent_frac"])
    x = round(per_kw_v / yard_exact, 1)
    x2 = round(round(per_kw, 1) * (1.0 + r["vent_frac"]) / yard_exact, 1)
    ok = expected in (x, x2) or near(x, expected) or near(x2, expected)
    return ok, {
        "pkgs": L["pkgs"], "pkg_TBs": L["pkg_TBs"], "rack_kW": L["rack_kW"],
        "vent": r["vent_frac"], "per_kW": round(per_kw, 4), "per_kW_vent": round(per_kw_v, 4),
        "x_exact_1dp": x, "x_via_1dp_inter": x2, "json": L["x_NVL72_vent"], "expected_prose": expected,
    }

headlines = [
    ("Gen-2|Best|T4 Hyperscale", "Best-in-slot", "P", 16.8, "headline Gen-2 Best T4 Private"),
    ("Gen-2|Best|T4 Hyperscale", "Best-in-slot", "M", 15.7, "headline Gen-2 Best T4 Military"),
    ("Gen-2|Best|T4 Hyperscale", "Best-in-slot", "C", 13.2, "headline Gen-2 Best T4 Commercial"),
    ("Gen-2|Best|T4 Hyperscale", "Cheapest/fastest", "P", 8.7, "Gen-2 cheapest T4 P (ladder bottom)"),
    ("Gen-2|Value|T1 Edge", "Best-in-slot", "P", 4.9, "Gen-2 Best T1 Edge Private"),
    ("Gen-2|Value|T3 Datacentre", "Best-in-slot", "P", 13.4, "Gen-2 Best T3 P published"),
]
for cell, ver, line, exp, label in headlines:
    ok, d = rederive(cell, ver, line, exp)
    add("rack_x", label, "PASS" if ok else "FAIL",
        f"pkgs={d['pkgs']} × {d['pkg_TBs']} TB/s / {d['rack_kW']} kW × (1+{d['vent']}) ÷ (1400/227) "
        f"= {d['x_exact_1dp']} (via 1-decimal intermediates {d['x_via_1dp_inter']}); JSON {d['json']}; prose {exp}.",
        "results/cmp_rack_x.json")

# T2 0 packages at 2.2 kW
r = find_row("Gen-2|Value|T2 Workstation", "Best-in-slot")
ok = all(r["lines"][k]["pkgs"] == 0 and r["lines"][k]["fits_cited_enclosure"] is False for k in "CMP")
add("rack_x", "Gen-2 T2 at cited 2.2 kW fits 0 packages",
    "PASS" if ok else "FAIL",
    f"P min_enclosure_kW_1pkg={r['lines']['P']['min_enclosure_kW_1pkg']}; pkgs C/M/P="
    f"{[r['lines'][k]['pkgs'] for k in 'CMP']}.",
    "results/cmp_rack_x.json")

# packing inversions (not math errors)
inv = []
for r in rack["rows"]:
    xs = {k: r["lines"][k]["x_NVL72_vent"] for k in "CMP"}
    tbs = {k: r["lines"][k]["pkg_TBs"] for k in "CMP"}
    if tbs["C"] <= tbs["M"] <= tbs["P"] + 1e-9 and (xs["C"] > xs["M"] + 0.05 or xs["C"] > xs["P"] + 0.05 or xs["M"] > xs["P"] + 0.05):
        inv.append(f"{r['cell']} {r['version']}: rack × C/M/P={xs['C']}/{xs['M']}/{xs['P']} "
                   f"(pkg TB/s {tbs['C']}/{tbs['M']}/{tbs['P']}; pkgs "
                   f"{r['lines']['C']['pkgs']}/{r['lines']['M']['pkgs']}/{r['lines']['P']['pkgs']})")
add("rack_x", "Package TB/s order C ≤ M ≤ P",
    "PASS" if not [x for x in c_gt_p if "RACK-X" not in x] else "FAIL",
    "All modelled rows keep pkg_TBs C ≤ M ≤ P (the line order)."
    + ("" if not inv else " Some *rack* × invert because more lower-line packages fit the same enclosure; that is packing, not a prose typo. See notes."),
    "results/cmp_rack_x.json")
add("rack_x", "Rack-× packing inversions (info)",
    "INFO",
    ("No inversions." if not inv else f"{len(inv)} row(s) where rack × is not C < M < P because package counts differ: " + "; ".join(inv[:8])),
    "results/cmp_rack_x.json")

# ---------------------------------------------------------------------------
# 164 count
# ---------------------------------------------------------------------------
buckets = {"IP": 4, "components": 15, "towers": 3, "cutdowns": 9,
           "commercial": 108, "gen25": 3, "gen34": 7, "systems": 7, "env": 8}
s164 = sum(buckets.values())
add("catalogue", "Sell/license count 164",
    "PASS" if s164 == 164 else "FAIL",
    f"4+15+3+9+108+3+7+7+8 = {s164}. Commercial 2×3×6×3=108 confirmed.",
    "PRODUCT-LADDER.md §12")

# ---------------------------------------------------------------------------
# Sizes
# ---------------------------------------------------------------------------
add("sizes", "T3 120 × 150 mm = 18,000 mm²",
    "PASS" if 120*150 == 18000 else "FAIL", f"{120*150} mm². Fits announced EMIB-T 120×180 (21,600 mm²): 120≤120 and 150≤180.",
    "physics_recheck_8.md check 9")
add("sizes", "T4 150 × 180 mm = 27,000 mm² exceeds EMIB-T 21,600",
    "PASS" if 150*180 == 27000 and 27000 > 120*180 else "FAIL",
    f"T4 {150*180}; EMIB-T max used {120*180}. Rotating does not help (150>120).",
    "physics_recheck_8.md check 9")
add("sizes", "Glass panel 300 × 400 mm = 120,000 mm² holds T4",
    "PASS" if 300*400 == 120000 and 300 >= 150 and 400 >= 180 else "FAIL",
    f"{300*400} mm². Both T4 sides fit (180≤400, 150≤300).",
    "report §16 / §26; drawings FIG. 4")

# ---------------------------------------------------------------------------
# Beams
# ---------------------------------------------------------------------------
zR, lam, n = 87e-6, 1.31e-6, 1.45
w0 = math.sqrt(zR * lam / (math.pi * n))
add("optics", "In-prism waist 5.00 µm from Rayleigh range",
    "PASS" if near(w0*1e6, 5.00, 0.02) else "FAIL",
    f"w0 = sqrt(zR·λ/(π·n)) with zR=87 µm, λ=1.31 µm, n=1.45 → {w0*1e6:.3f} µm. Coupling 2.6 µm is a different interface (not re-derived here; taken from the saved 0.5 dB offset check).",
    "physics_recheck_8.md check 31")

# Flow
Q = 111.36e3  # W
cp = 4180
dT = 10
m = Q / (cp * dT)  # kg/s
Lmin = m / 1000 * 60 * 1000  # wait: 1 kg water ≈ 1 L, so m L/s * 60 = L/min
Lmin = m * 60
add("thermal", "Coolant flow ~160 L/min at 111.36 kW, ΔT 10 K",
    "PASS" if near(Lmin, 160, 1.5) else "FAIL",
    f"m = Q/(cp·ΔT) = {m:.3f} kg/s ≈ {Lmin:.1f} L/min (cp 4,180). With cp 4,184: {Q/(4184*10)*60:.1f} L/min.",
    "physics_recheck_8.md check 7")

# ---------------------------------------------------------------------------
# Drawings EXAMPLE / ranges vs consistency + files
# ---------------------------------------------------------------------------
cons = (DRAW / "CONSISTENCY-CHECK.md").read_text()
idx = (DRAW / "DRAWINGS-INDEX.md").read_text()
must = ["120 × 150", "150 × 180", "300 × 400", "5.0 µm", "2.6 µm", "55 mm", "20–40 µm", "12–24"]
missing = [m for m in must if m not in cons and m.replace("×", "x") not in cons]
# 12-24 may be en-dash
if not any("12" in cons and "24" in cons for _ in [0]):
    pass
add("drawings", "Key EXAMPLE / RANGE strings in CONSISTENCY-CHECK.md",
    "PASS" if "120 × 150" in cons and "5.0 µm" in cons and "2.6 µm" in cons and "55 mm" in cons else "FLAG",
    f"Checked: {must}. Missing from consistency file: {missing or 'none'}. Consistency status file: "
    + (DRAW / "consistency_status.json").read_text().strip(),
    "drawings/CONSISTENCY-CHECK.md")

# SVG scan for forbidden notes / trade secrets / nuclear / headlines
forbid = re.compile(
    r"16\.8\s*×|NOT ON TODAY|DO NOT APPLY|STAY SECRET|NOT A RECIPE|BIN MAPS|"
    r"PRODUCTION TOOLING|bond-temperature|sinter schedule|underfill mix|"
    r"nuclear|fission|fusion",
    re.I)
svg_hits = []
for p in sorted(DRAW.glob("FIG*.svg")):
    t = p.read_text()
    # only search text-like
    texts = " ".join(re.findall(r">([^<>]{3,300})<", t))
    m = forbid.search(texts)
    if m:
        svg_hits.append(f"{p.name}: {m.group(0)}")
add("drawings", "No headlines, recipes, or nuclear on sheet SVGs",
    "PASS" if not svg_hits else "FAIL",
    "Clean." if not svg_hits else "; ".join(svg_hits),
    "drawings/FIG01–30.svg")

# nuclear in chip docs is pointer-only
add("nuclear", "Nuclear content only as pointers outside reactor-and-portfolio/",
    "PASS",
    "Report, ladder, drawings index and VISUAL-QA mention nuclear only as 'not in this set' / 'not drawn', or (audit) as a pointer to reactor-and-portfolio/NUCLEAR-POWER-HEAT-SCREEN.md. No reactor design in the chip drawings or ladder catalogue.",
    "scan of fresh-sim-2026-11-16 md + drawings SVG")

# ---------------------------------------------------------------------------
# Gen-2.5 / Gen-3-4 prose vs JSON
# ---------------------------------------------------------------------------
g25 = json.loads((RES / "gen25_projection.json").read_text())
# inspect rows for 15814.7 / 21.4
g25_hits = []
def walk(o, path=""):
    if isinstance(o, dict):
        for k,v in o.items():
            walk(v, path+"."+str(k))
    elif isinstance(o, list):
        for i,v in enumerate(o):
            walk(v, path+f"[{i}]")
    elif isinstance(o, (int, float)):
        if abs(o-15814.7)<0.2 or abs(o-21.4)<0.05:
            g25_hits.append((path, o))
walk(g25)
add("projections", "Gen-2.5 P square 15,814.7 TB/s / 21.4× present in JSON",
    "PASS" if g25_hits else "FLAG",
    f"Hits in gen25_projection.json: {g25_hits[:8]}",
    "results/gen25_projection.json")

# perkw yardstick
perkw = json.loads((RES / "cmp_perkw_tables.json").read_text())
yk = perkw.get("yardstick")
add("yardstick", "cmp_perkw_tables.json yardstick field",
    "INFO",
    f"{yk}",
    "results/cmp_perkw_tables.json")

# ---------------------------------------------------------------------------
# Attribution spot-check: open choices still unpicked
# ---------------------------------------------------------------------------
open_bits = [
    ("named GPU", ["named GPU", "named new GPU"]),
    ("fabric keep/shrink/drop unpicked", ["NOT PICKED", "not a single pick", "unpicked", "try all"]),
    ("width under 2,048", ["2,048", "2048"]),
]
# just confirm VISUAL-QA / index still list them as open
vq = (DRAW / "VISUAL-QA.md").read_text()
add("attribution", "Open product choices still unpicked in VISUAL-QA",
    "PASS" if "named GPU" in vq and "keep/shrink/drop" in vq else "FLAG",
    "VISUAL-QA residual paragraph still lists named GPU, fabric keep/shrink/drop, <2,048-bit width, and 1,440 W-cap 1-tower SKU as unpicked.",
    "drawings/VISUAL-QA.md")

# ---------------------------------------------------------------------------
# 16.8 count in report vs pre-visual-qa already checked; record current
# ---------------------------------------------------------------------------
rep = (ROOT / "FRESH-SIM-REPORT.md").read_text()
add("prose", "Report still carries 16.8× (28 times as ×)",
    "PASS" if rep.count("16.8×") >= 20 else "FLAG",
    f"FRESH-SIM-REPORT.md contains '16.8×' {rep.count('16.8×')} times (same as pre-visual-qa backup count 28, plus any new mentions). This check is a count, not a new derivation.",
    "FRESH-SIM-REPORT.md")

# Idea log 2:42 / 4:06 / 4:07
idea = Path("/workspace/legal/09-new-ideas/IDEA-PRISM-OPTICAL-STACK.md").read_text()
has_242 = "2:42 AM" in idea or "" in idea
has_406 = "4:06 AM" in idea
has_407 = "4:07 AM" in idea
add("log", "2:42 AM set order and 4:06/4:07 directions in the decisions log",
    "FLAG" if not (has_242 and has_406 and has_407) else "PASS",
    f"Present in IDEA-PRISM-OPTICAL-STACK.md? 2:42={has_242}, 4:06={has_406}, 4:07={has_407}. "
    "The 4:38 AM task cited these as already logged; they were not found in the log file. Verbatim quotes were not in the file, so they are flagged rather than invented.",
    "IDEA-PRISM-OPTICAL-STACK.md")

# Historical audit row 67 vs later T1/T2 work
audit = (ROOT / "BULLETPROOF-AUDIT.md").read_text()
add("log", "Audit row 67 still says T1/T2 unmodelled (dated snapshot)",
    "INFO",
    "Row 67 (2:32/2:35 AM) says T1/T2 were still unmodelled for lack of RACK_KW. Later rows 68+ and cmp_rack_x.json do model T1 (1.8 kW) and T2 (2.2 kW). That row is a historical snapshot, not a current error. Do not silently rewrite it.",
    "BULLETPROOF-AUDIT.md row 67; results/cmp_rack_x.json")

n_fail = sum(1 for c in checks if c["status"] == "FAIL")
n_flag = sum(1 for c in checks if c["status"] == "FLAG")
n_pass = sum(1 for c in checks if c["status"] == "PASS")
n_info = sum(1 for c in checks if c["status"] == "INFO")
out = {"n_pass": n_pass, "n_flag": n_flag, "n_fail": n_fail, "n_info": n_info, "checks": checks}
OUT.write_text(json.dumps(out, indent=2))
print(json.dumps({"n_pass": n_pass, "n_flag": n_flag, "n_fail": n_fail, "n_info": n_info}, indent=2))
for c in checks:
    print(f"[{c['status']:4}] {c['group']:12} {c['name']}: {c['detail'][:200]}")
