#!/usr/bin/env python3
"""Build C/M/P total + per-kW tables from existing sim files. No invented physics."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
OUT = BASE / "results"
VR_TB = 1400.0
VR_KW = 227.0
VR_PER = VR_TB / VR_KW  # 6.16740088...
RACK_RATIO = 0.868  # §22.5 (A)

def perkW(tbs, kw):
    return None if (tbs is None or not kw) else tbs / kw

def x_total(tbs):
    return None if tbs is None else tbs / VR_TB

def x_perkw(tbs, kw):
    p = perkW(tbs, kw)
    return None if p is None else p / VR_PER

def rack_x_est(tbs, kw):
    p = perkW(tbs, kw)
    return None if p is None else (p * RACK_RATIO) / VR_PER

def f1(x):
    return "—" if x is None else f"{x:,.1f}"

def fkw(x):
    if x is None:
        return "—"
    s = f"{x:.2f}".rstrip("0").rstrip(".")
    return s

def fx(x):
    return "—" if x is None else f"{x:.1f}×"

def fx_total(x):
    # 2 decimals below 1 so small packages do not display as 0.0×
    if x is None:
        return "—"
    if abs(x) < 1:
        return f"{x:.2f}×"
    return f"{x:.1f}×"

def fmt_usd(u):
    if not u:
        return "not modelled"
    if isinstance(u, (list, tuple)) and len(u) == 2:
        return f"${u[0]}–{u[1]}"
    return str(u)

def md_row(gen, line, tbs, kw, rack_note, source, conf):
    return (
        f"| {gen} | {line} | {f1(tbs)} | {fkw(kw)} | {f1(perkW(tbs, kw))} | "
        f"{fx_total(x_total(tbs))} | {fx(x_perkw(tbs, kw))} | {rack_note} | {source} | {conf} |"
    )

HDR = (
    "| Gen / build | Line | Total TB/s (package) | kW | TB/s per kW | "
    "× NVL72 on total (TB/s ÷ 1,400) | × NVL72 on per-kW | Rack × on per-kW | Source | Confidence |"
)
SEP = "|---|---|---:|---:|---:|---:|---:|---|---|---|"

cf = json.loads((OUT / "cmp_fill.json").read_text())
basefix = json.loads((OUT / "ceiling_v4_basefix.json").read_text())
g25 = json.loads((OUT / "gen25_projection.json").read_text())
g3 = json.loads((OUT / "gen3_merged.json").read_text())
rackx = json.loads((OUT / "cmp_rack_x.json").read_text())
g34 = json.loads((OUT / "gen34_cmp_projection.json").read_text())

def find_rack(gen, version, cell_suffix):
    for r in rackx["rows"]:
        if r["gen"] == gen and r["version"] == version and r["cell"].endswith(cell_suffix):
            return r
    return None

def rack_note_commercial(gen, ver, cell, t):
    r = find_rack(gen, ver, cell)
    if r is None:
        return "not modelled"
    if r.get("status") != "modelled":
        return "not modelled — " + (r.get("missing") or r.get("missing_input") or "missing input")
    L = r["lines"][t]
    x, pkgs, vent = L["x_NVL72_vent"], L["pkgs"], L["rack_TBs_kW_vent"]
    if pkgs < 1:
        need = L.get("min_enclosure_kW_1pkg")
        wall = L.get("per_pkg_wall_kW")
        bud = L.get("rack_kW")
        return (f"0 pkgs at cited {bud:g} kW enclosure (wall {wall} kW; {need} kW would be needed for 1 pkg)")
    note = f"{x:.1f}× (vents, {pkgs} pkgs, {vent:.1f} TB/s per kW)"
    if r["cell"].endswith("T1 Edge"):
        note += "; 1.8 kW cited edge-server class"
    elif r["cell"].endswith("T2 Workstation"):
        note += "; 2.2 kW cited workstation class"
    if gen == "Gen-2" and ver == "In-between" and cell.endswith("Best|T4 Hyperscale"):
        if t == "P":
            note += "; 11.5× remains the §18.4 rngfix no-vents cost-cap figure (not overwritten)"
        else:
            note += "; merged+vents method, same as 10.5× P (not the 11.5× cost-cap basis)"
    elif t == "P" and r.get("published_P_x") is not None and r.get("P_x_match_published"):
        note += "; matches published P"
    return note

def g34best(prefix):
    # Same shape preference as g3best, so the published P row does not switch shape.
    for shape in ("hollow_rect4_c30", "rect4", "square", "hollow_rect4_c20"):
        k = f"{prefix}|{shape}"
        r = g34["rows"].get(k)
        if r and r.get("feasible") and r.get("P", {}).get("pkg_TBs") is not None:
            return k, r, shape
    return None, None, None

def g25row(key):
    return g25["rows"][key]

def find_cf(gen, version, cell_suffix):
    for row in cf["rows"]:
        if row["gen"] == gen and row["version"] == version and row["cell"].endswith(cell_suffix):
            return row
    raise KeyError((gen, version, cell_suffix))

def g3best(prefix):
    for shape in ("hollow_rect4_c30", "rect4", "square"):
        k = f"gen|{prefix}|{shape}"
        if k in g3 and g3[k].get("pkg_TBs") is not None:
            return k, g3[k], shape
    raise KeyError(prefix)

rows_out = []  # structured for json
md = []

def add(gen, line, tbs, kw, rack_note, source, conf, rec_extra=None):
    md.append(md_row(gen, line, tbs, kw, rack_note, source, conf))
    rec = dict(gen=gen, line=line, pkg_TBs=tbs, pkg_kW=kw,
               TBs_per_kW=None if perkW(tbs, kw) is None else round(perkW(tbs, kw), 1),
               x_total=None if x_total(tbs) is None else round(x_total(tbs), 2),
               x_perkw=None if x_perkw(tbs, kw) is None else round(x_perkw(tbs, kw), 2),
               rack_note=rack_note, source=source, confidence=conf)
    if rec_extra:
        rec.update(rec_extra)
    rows_out.append(rec)

# ---- intro ----
intro = """# C / M / P totals and per-kW vs Vera Rubin NVL72 (PRIVATE)

C = Commercial (lowest), M = Military, P = Private (best), per project 12 Nov 11:48–11:51 PM and 17 Nov 2:13 AM. **Headline TB/s is the P (Private) column.** C and M are lower *by design*. They are **not** cut-downs. Cut-down / small-partial builds (edge card, 2-tower, small device, laptop) are a separate catalogue.

Yardstick: NVIDIA Vera Rubin NVL72 = **1,400 TB/s at 227 kW = 6.17 TB/s per kW** (exact divisor 1,400/227).

**Two × bases (project, , 17 Nov 2026: ""):**

- **× on total** = our package TB/s ÷ 1,400. This compares a *package* to a whole NVL72 *rack*. It answers "how much raw throughput?" It is **not** an apples-to-apples rack-to-rack comparison.
- **× on per-kW** = (our package TB/s per kW) ÷ 6.17. This is the fair *efficiency* comparison at the package.
- **Rack × on per-kW** is the figure used in the commercial headlines (16.8×, 8.7×, 20.4×). For Gen-1 and Gen-2 commercial **T3 and T4** cells it is the same rack model as the published P 16.8× (packages floored into the cell's rack kW, × 0.97 derate, then vents), now computed for **C, M and P**. For ceiling-study, Gen-2.5, and Gen-3/4 it is the existing §22.5 estimate: package TB/s per kW × **0.868** ÷ 6.17 (A), now also for C and M on Gen-3 mid/high and Gen-4. **T1 Edge and T2 Workstation** now use cited public enclosure wall-power classes, overlaid only in the rack wrapper (work-copy `base_v6.py` is not edited): **T1 = 1.8 kW** (Dell PowerEdge XR5610 / XR8000r 1800 W high-line PSU at 200–240 VAC); **T2 = 2.2 kW** (Dell Precision 7960 Tower 2200 W at 181–240 VAC; same class as HP Z8 Fury G5 2250 W aggregate). T1/T2 use the AC wall facility chain (0.88), not the 800 VDC rack chain. A 2.2 kW workstation class **does not host any T2 SKU** (package wall 2.20–5.80 kW; 2.42–6.60 kW would be needed for one package). That is a modelled result, not a missing input. No larger enclosure class was invented.
- At the *same* watts as an NVL72 (227 kW), total × and per-kW × are the same number. They differ when the two sides are different sizes (a package, or a 1 MW rack, versus a 227 kW NVL72).

All figures are simulation estimates, not lab measurements. Gen-2.5, Gen-3 and Gen-4 are **projections**. Gen-5 has **no numbers**.

**Why some TB/s figures look "low":** they are not a drop in the headline design. The 14,597.7 TB/s / 16.8× commercial package is unchanged — that is the **Private** line. Commercial is the slower, cheaper everyday line (same Gen-2 Best T4 SKU: 7,312.4 TB/s). Military sits in the middle (10,617.5 TB/s). Even the Commercial Best T4 package is still **5.2×** an entire NVL72 in raw TB/s, at 52.79 kW versus 227 kW, and **22.5×** on package TB/s per kW. Value / edge cells (for example Gen-2 Best-in-slot Value T1 at 53.6 TB/s) are smaller *products*, not a reduced ceiling.

For a 1 MW 12-site rack of the headline Gen-2 Best T4 SKU, with vents (same method as the published 16.8×): Private 103.5 TB/s per kW → at 1 MW the arithmetic total is **103,500 TB/s = 73.9×** on total, per-kW stays **16.8×** (7 packages). Military 96.8 → **96,800 TB/s = 69.1×** on total, **15.7×** per kW (9 packages). Commercial 81.5 → **81,500 TB/s = 58.2×** on total, **13.2×** per kW (11 packages). C and M fit more packages into the same 1 MW because package wall power is lower — this is not a simple scale of package efficiency. Those 73.9 / 69.1 / 58.2 figures are just (TB/s per kW) × 1,000 ÷ 1,400 (A).

**Why C and M commercial rack × were previously marked 'not modelled':** `best_spread.py` only copied a Private `rack_TBs_kW` from `cost_supply_v6.json`, and that file only stores T3 Value and T4 Best. In-between Private rows were also dropped by a name mismatch (`"In-between 1"` in the cost file vs `"In-between"`). Value T4 and Middle T4 were omitted from that extract, not infeasible — T4 is in `RACK_KW` and is now filled. The method (`board(cell, line)` plus the same derate and vents) already supported C and M; it had just not been run for those rows.

**Gen-2 In-between Best T4, 10.5× vs 11.5×:** the published **11.5×** cost-cap figure in §18.4 is the RNG-fixed, no-vents economics row and is **not overwritten**. The merged In-between package in the spread table is 9,125.6 TB/s; the same 16.8×-style model with vents gives Private **10.5×** (63.9 / 64.7 TB/s per kW, 7 packages). Commercial 7.1× (12 pkgs) and Military 9.1× (9 pkgs) on that merged+vents basis.
"""
md.append(intro)
md.append("## Generation and headline-SKU summary")
md.append("")
md.append(HDR)
md.append(SEP)

# Ceiling families
for key, label in [
    ("Gen-1|today", "Gen-1 today (ceiling-v4 square / base-fix)"),
    ("Gen-1|near", "Gen-1 near (ceiling-v4 square / base-fix)"),
    ("Gen-1|ceiling", "Gen-1 ceiling (ceiling-v4 square / base-fix)"),
    ("Gen-2|near", "Gen-2 near (ceiling-v4 square / base-fix)"),
]:
    v = basefix[key]
    for t, name in (("C", "C Commercial"), ("M", "M Military"), ("P", "P Private")):
        tbs, kw = v["delivered_TBs"][t], v["pkg_kW_with_base"][t]
        rx = fx(rack_x_est(tbs, kw)) + " (est. A)"
        add(label, name, tbs, kw, rx, "`ceiling_v4_basefix.json`", "simulated")

# Gen-2 ceiling from gen25 (same model as Gen-2.5; P matches §22.5)
for shape, pin, slabel, conf in [
    ("square", "1.0", "Gen-2 ceiling, square (no new shape invention)", "simulated (ceiling model)"),
    ("hollow_rect4_c30", "1.0", "Gen-2 ceiling, hollow 30 % (needs invention)", "simulated (ceiling model); hollow needs invention"),
]:
    r = g25row(f"Gen-2 ceiling (reference)|{shape}|pin{pin}")
    for t, name in (("C", "C Commercial"), ("M", "M Military"), ("P", "P Private")):
        tbs, kw = r[t]["pkg_TBs"], r[t]["pkg_kW"]
        if t == "P":
            rx = fx(r["rack_x_VR_est"]) + " (est. A, P)"
        else:
            rx = fx(rack_x_est(tbs, kw)) + " (est. A, same method)"
        add(slabel, name, tbs, kw, rx, "`gen25_projection.json` (matches §22.5)", conf)

# Commercial headline SKUs
for gen, ver, cell, label in [
    ("Gen-1", "Cheapest/fastest", "Best|T4 Hyperscale", "Gen-1 Cheapest / fastest, Best T4 (commercial SKU)"),
    ("Gen-1", "Best-in-slot", "Best|T4 Hyperscale", "Gen-1 Best-in-slot, Best T4 (commercial SKU)"),
    ("Gen-2", "Cheapest/fastest", "Best|T4 Hyperscale", "Gen-2 Cheapest / fastest, Best T4 (first hardware)"),
    ("Gen-2", "In-between", "Best|T4 Hyperscale", "Gen-2 In-between / cost-cap, Best T4"),
    ("Gen-2", "Best-in-slot", "Best|T4 Hyperscale", "Gen-2 Best-in-slot, Best T4 (**headline SKU**)"),
]:
    row = find_cf(gen, ver, cell)
    for t, name in (("C", "C Commercial"), ("M", "M Military"), ("P", "P Private")):
        tbs, kw = row[t]["TBs"], row[t]["kW"]
        rx = rack_note_commercial(gen, ver, cell, t)
        add(label, name, tbs, kw, rx, "`cmp_fill.json` / `cmp_rack_x.json` / §18.1", "simulated (commercial package)")

# Gen-2.5
for shape, pin, slabel in [
    ("square", "1.0", "Gen-2.5 (A), square, pin 1.0 (no new shape invention)"),
    ("square", "1.05", "Gen-2.5 (A), square, pin 1.05 (oval-pin +5 %, needs CFD)"),
    ("hollow_rect4_c30", "1.05", "Gen-2.5 (A), hollow 30 % + pin 1.05 (needs invention + CFD)"),
]:
    r = g25row(f"Gen-2.5 (A)|{shape}|pin{pin}")
    for t, name in (("C", "C Commercial"), ("M", "M Military"), ("P", "P Private")):
        tbs, kw = r[t]["pkg_TBs"], r[t]["pkg_kW"]
        if t == "P":
            rx = fx(r["rack_x_VR_est"]) + " (est. A, P)"
        else:
            rx = fx(rack_x_est(tbs, kw)) + " (est. A, same method)"
        add(slabel, name, tbs, kw, rx, "`gen25_projection.json`", "projection")

# Gen-3 low C/M/P
for shape, pin, slabel in [
    ("square", "1.0", "Gen-3 low (A), square"),
    ("hollow_rect4_c30", "1.0", "Gen-3 low (A), hollow 30 % (published best shape)"),
]:
    r = g25row(f"Gen-3 low (A) (reference)|{shape}|pin{pin}")
    for t, name in (("C", "C Commercial"), ("M", "M Military"), ("P", "P Private")):
        tbs, kw = r[t]["pkg_TBs"], r[t]["pkg_kW"]
        if t == "P":
            rx = fx(r["rack_x_VR_est"]) + " (est. A, P)"
        else:
            rx = fx(rack_x_est(tbs, kw)) + " (est. A, same method)"
        add(slabel, name, tbs, kw, rx, "`gen25_projection.json` / §22.5", "projection")

# Gen-3 mid/high, Gen-4: C/M/P from family(), same knobs as gen3_merged / §22.5
for prefix, label in [
    ("Gen-3 mid (A)", "Gen-3 mid (A), best feasible shape"),
    ("Gen-3 high (A)", "Gen-3 high (A), best feasible shape"),
    ("Gen-4 low (A)", "Gen-4 low (A), best feasible shape"),
    ("Gen-4 high (A)", "Gen-4 high (A), best feasible shape"),
]:
    k, v, shape = g34best(prefix)
    if k is None:
        for t, name in (("C", "C Commercial"), ("M", "M Military"), ("P", "P Private")):
            add(label, name, None, None, "not modelled",
                "`gen34_cmp_projection.json` — no feasible shape",
                "projection; no feasible shape in the existing Gen-3/4 knob set")
        continue
    p_old = None
    try:
        _, v_old, shape_old = g3best(prefix)
        if shape_old == shape:
            p_old = v_old["pkg_TBs"]
    except KeyError:
        p_old = None
    for t, name in (("C", "C Commercial"), ("M", "M Military"), ("P", "P Private")):
        tbs, kw = v[t]["pkg_TBs"], v[t]["pkg_kW"]
        rx = fx(v[t]["rack_x_VR_est"]) + f" (est. A; {shape})"
        src = f"`gen34_cmp_projection.json` ({shape})"
        conf = "projection"
        if t == "P" and p_old is not None and abs(p_old - tbs) < 0.15:
            src += "; P matches `gen3_merged.json`"
        add(label, name, tbs, kw, rx, src, conf)

md.append("")
md.append("| Gen-5 | C / M / P | — | — | — | — | — | — | No Gen-5 knob set on file | concept only; no numbers |")
md.append("")
md.append("Notes:")
md.append("- Gen-2 near later RNG-fix P is **6,374.4 TB/s** (−0.6 % vs the 6,412.8 base-fix P above; report §19). C and M were not re-run after that fix.")
md.append("- Base-fix Gen-2 ceiling P is 14,352.4 TB/s at **99.67 kW**; the work-merged / §22.5 / gen-2.5-reference figure used above is the same 14,352.4 TB/s at **99.27 kW**. The TB/s match; the kW difference is the two model copies. This table uses the work-merged kW so Gen-2 ceiling and Gen-2.5 sit on the same model.")
md.append("- Gen-1.5 is only a label for the bridge-base first-ship line and Gen-2-near parts; it is not a separate run (use the Gen-2 Cheapest / In-between and Gen-2 near rows).")
md.append("- Commercial C/M/P rack × for T1–T4: `results/cmp_rack_x.json` (same method as published P 16.8×; all previously published P × values matched). T1 = 1.8 kW and T2 = 2.2 kW are cited public enclosure classes (see that file's `enclosure_cite`). T2 fits 0 packages at 2.2 kW; the kW that would be needed for 1 package is reported, not invented as a new class.")
md.append("- Gen-3 mid/high and Gen-4 C/M/P: `results/gen34_cmp_projection.json`, same `family()` / 0.868 rack estimate as §22.5. If a shape is infeasible it is listed that way; no number is invented.")
md.append("")

# ---- full commercial 108-row table ----
md.append("## All commercial package SKUs (Gen-1 and Gen-2, every cell, C / M / P)")
md.append("")
md.append("Yield (A) is the same as the Private line for that build. Dates follow the factory timeline; a calendar first-unit date exists only for the T3 Value and T4 Best cells already dated in §18.1. Cost / TB/s index for C and M is estimated: the model cost was computed on the Private configuration and divided by C or M TB/s (slightly pessimistic). Dollar bands are scaled the same way where P has a $ figure; otherwise not modelled. Source: `cmp_fill.json`.")
md.append("")
md.append(
    "| Gen | Version | Cell | Line | Total TB/s | kW | TB/s per kW | "
    "× NVL72 on total | × NVL72 on per-kW | Rack × on per-kW | Yield (A) | Cost / TB/s index | $ / TB/s | Months | First unit |"
)
md.append("|---|---|---|---|---:|---:|---:|---:|---:|---|---:|---:|---|---:|---|")

full_rows = []
for row in cf["rows"]:
    cell = row["cell"].split("|", 1)[-1] if "|" in row["cell"] else row["cell"]
    # nicer cell label: Value|T1 Edge already in cell after first gen prefix
    # row['cell'] is like 'Gen-1|Value|T1 Edge'
    cell_l = row["cell"]
    if cell_l.startswith("Gen-1|") or cell_l.startswith("Gen-2|"):
        cell_l = cell_l.split("|", 1)[1]
    for t, name in (("C", "C Commercial"), ("M", "M Military"), ("P", "P Private")):
        tbs, kw = row[t]["TBs"], row[t]["kW"]
        rx = rack_note_commercial(row["gen"], row["version"], cell_l, t)
        usd = row[t].get("usd")
        usd_s = fmt_usd(usd)
        fu = row[t].get("first_unit") or row["P"].get("first_unit")
        # C/M inherit P first_unit in cmp_fill
        fu_s = fu if fu else "not modelled (months only)"
        y = row[t].get("yield_pct")
        y_s = "—" if y is None else f"{y:.1f} %"
        cidx = row[t].get("cost_idx")
        cidx_s = "—" if cidx is None else f"{cidx:.1f}"
        months = row[t].get("months")
        months_s = "—" if months is None else str(months)
        md.append(
            f"| {row['gen']} | {row['version']} | {cell_l} | {name} | {f1(tbs)} | {fkw(kw)} | "
            f"{f1(perkW(tbs, kw))} | {fx_total(x_total(tbs))} | {fx(x_perkw(tbs, kw))} | {rx} | "
            f"{y_s} | {cidx_s} | {usd_s} | {months_s} | {fu_s} |"
        )
        full_rows.append(dict(
            gen=row["gen"], version=row["version"], cell=cell_l, line=name,
            pkg_TBs=tbs, pkg_kW=kw,
            TBs_per_kW=round(perkW(tbs, kw), 1),
            x_total=round(x_total(tbs), 2),
            x_perkw=round(x_perkw(tbs, kw), 2),
            rack_note=rx, yield_pct=y, cost_idx=cidx, usd=usd,
            months=months, first_unit=fu,
        ))

md.append("")
md.append("## Commercial rack ×, C / M / P (same method as the published 16.8×)")
md.append("")
md.append("Vents on, DERATE 0.97. T1 Edge uses a cited **1.8 kW** edge-server PSU class; T2 Workstation uses a cited **2.2 kW** "
          "workstation PSU class (AC wall chain). T2 rows with 0 packages do not fit that class — that is a modelled result. "
          "Previously published Private × values all match. Gen-2 In-between Best T4 Private is **10.5×** on this method; "
          "the **11.5×** cost-cap figure in §18.4 is the RNG-fixed no-vents economics row and is not overwritten.")
md.append("")
md.append("| Gen | Version | Cell | C × / vent TB/s per kW / pkgs | M × / vent TB/s per kW / pkgs | P × / vent TB/s per kW / pkgs | Run |")
md.append("|---|---|---|---|---|---|---|")
for r in rackx["rows"]:
    if r.get("status") != "modelled":
        continue
    cell = r["cell"].split("|", 1)[-1]
    def brief(t):
        L = r["lines"][t]
        return f"{L['x_NVL72_vent']:.1f}× / {L['rack_TBs_kW_vent']:.1f} / {L['pkgs']}"
    md.append(f"| {r['gen']} | {r['version']} | {cell} | {brief('C')} | {brief('M')} | {brief('P')} | {r['run']} |")
md.append("")
md.append("## Files")
md.append("")
md.append("- This table: `results/cmp_perkw_tables.md`")
md.append("- Machine-readable: `results/cmp_perkw_tables.json`")
md.append("- Commercial C/M/P fill (yield, cost, dates): `results/cmp_fill.md`, `results/cmp_fill.json`")
md.append("- Gen-2.5 projection: `results/gen25_projection.json`, `sims/gen25_projection.py`")
md.append("- Commercial C/M/P rack × (T3/T4): `results/cmp_rack_x.json`, `sims/cmp_rack_x.py`")
md.append("- Gen-3 mid/high and Gen-4 C/M/P projection: `results/gen34_cmp_projection.json`, `sims/gen34_cmp_projection.py`")
md.append("")

text = "\n".join(md) + "\n"
(OUT / "cmp_perkw_tables.md").write_text(text)
json.dump(dict(
    yardstick=dict(VR_TBs=1400, VR_kW=227, VR_per_kW=VR_PER, rack_ratio_A=RACK_RATIO),
    note="Headline TB/s = P (Private). C/M lower by design. × on total = pkg_TBs/1400 (package vs NVL72 rack). × on per-kW = (pkg_TBs/pkg_kW)/(1400/227).",
    summary=rows_out,
    commercial_all=full_rows,
), (OUT / "cmp_perkw_tables.json").open("w"), indent=1)
print("wrote", OUT / "cmp_perkw_tables.md", "chars", len(text), "summary rows", len(rows_out), "sku rows", len(full_rows))
