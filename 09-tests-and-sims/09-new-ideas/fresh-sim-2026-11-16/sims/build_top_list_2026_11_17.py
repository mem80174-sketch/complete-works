#!/usr/bin/env python3
"""Rank sell/license offerings (164 + factory sub-licenses + NDA trade-secret packages).

Scores are ESTIMATES, not forecasts and not invented dollar TAM.
Money 1–5 and time-to-market 1–5 are rule-based from already-sourced dates,
buyer classes, and model status. Sort: money desc, then time desc (faster first).
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve.parents[1]
RES = ROOT / "results"
CHART = ROOT / "work/improve-list"
OUT_MD = ROOT / "TOP-LIST.md"
rack = json.loads((RES / "cmp_rack_x.json").read_text)

rows = []  # dicts

def add(**k):
    rows.append(k)

# --- time / money helpers ---
# time: 5 filing-only, 4 2028-05 / NDA-now, 3 2028-08 or mid, 2 2029-05 or 2030-03, 1 projection
DATE = {
    "Cheapest/fastest": ("2028-05", 4),
    "In-between": ("2028-08", 3),
    "Best-in-slot": ("2029-05", 2),
}

def money_package(gen, version, cell, line, pkgs, fits):
    # T2 as-built does not fit 2.2 kW
    if "T2" in cell and not fits:
        return 2, "As-built T2 does not fit the cited 2.2 kW enclosure (hook-up screens exist, not a picked SKU)."
    if gen == "Gen-2" and "Best|T4" in cell and version == "Best-in-slot":
        return (5 if line == "P" else 4), "Headline Gen-2 Best T4 family (P is the published 16.8× SKU)."
    if gen == "Gen-2" and "T4" in cell:
        return 4 if line == "P" else 3, "Gen-2 T4 package."
    if gen == "Gen-2" and "T3" in cell and version == "Best-in-slot" and line == "P":
        return 4, "Gen-2 Best T3 P (13.4×)."
    if gen == "Gen-2" and "T1" in cell:
        return 3, "Gen-2 T1 Edge; fits the cited 1.8 kW class (P Best 4.9×)."
    if gen == "Gen-1" and "T4" in cell and "Best" in cell:
        return 3, "Gen-1 Best T4 (earlier date, smaller × lead)."
    if gen == "Gen-1":
        return 3 if "T3" in cell or "T4" in cell else 2, "Gen-1 commercial package."
    return 3, "Commercial package."

def labs_package(gen, cell):
    if "T4" in cell and gen == "Gen-2":
        return "32, 33, 60, 62, 68, 74, 92"
    if gen == "Gen-2":
        return "32, 33, 60, 62, 68, 74"
    return "30, 31, 60, 75, 62, 68, 74"

# ========== 4 IP bundles ==========
add(group="164 / IP", name="0. Core optical-memory IP (TwinPath, HoldGate, prism/shaft, latch-gated laser, fibre to the base)",
    kind="IP license", money=5, time=5, date="After filing",
    proof="1–4, 8–11, 74, 75, 22–28",
    note="Fastest path to any money. No factory. Blocked today only because nothing is filed. the core.",
    in_164=True)
add(group="164 / IP", name="0b. Process / manufacturing-method IP (teaching level)",
    kind="IP license", money=5, time=5, date="After filing",
    proof="30–33, 12, 13",
    note="Method idea can be patented and licensed. Exact recipes stay trade secret (NDA packages below). the methods at teaching level.",
    in_164=True)
add(group="164 / IP", name="0c. Latch-timed control / firmware IP",
    kind="IP license", money=4, time=5, date="After filing",
    proof="5–7, 14–21, 83, 91",
    note="Predictive power, cooling and routing from latch activity. Example gains in the spec; production gains stay secret.",
    in_164=True)
add(group="164 / IP", name="0d. Latch-only retrofit IP",
    kind="IP license", money=5, time=5, date="After filing",
    proof="8–11, 14",
    note="License into existing products without a new memory factory. Broad licensee class.",
    in_164=True)

# ========== 15 components (ladder 1–14, laser and LED as two) ==========
COMPS = [
    ("1. Latch cell / IP block", 4, 5, "After filing", "8–11, 80, 84, 89", "Can ship as IP; 95–105 °C cell is not enabled (items 80–82, 89)."),
    ("2. Prism / turning element", 4, 4, "With first module", "74, 75", "Si / mirror faces primary. Face-angle lab item 74."),
    ("3. Light-shaft module", 3, 4, "With first module", "74, 22–28", "Shaft-to-edge / hybrid routes."),
    ("4a. Tray / rack laser source module", 3, 4, "With first module", "4, 12, 81", "Preferred tray+backup."),
    ("4b. LED source module (alternate)", 3, 4, "With first module", "4, 81", "The LED alt; cheaper/slower card option."),
    ("5. Detector", 3, 4, "With first module", "81, 8–11", ""),
    ("6. Ceramic / LTCC / AlN base or hermetic module", 3, 3, "2028–29 class", "60, 82", "Military / hermetic buyers."),
    ("7. Heat spreader", 2, 4, "With first module", "73, 78", ""),
    ("8. Oval-pin cold plate", 2, 3, "After 3-D CFD + test", "78", "Needs 3-D CFD before sale as a proven part (ladder note)."),
    ("9. Vented case", 3, 4, "With first enclosure", "67", "Preferred Earth enclosure."),
    ("10. MHD / magnetic-bearing pump", 3, 2, "After field-map lab", "87, 88", "Arrangement may be licensed; field maps stay secret."),
    ("11. Latch-timed controller (hardware)", 4, 4, "With firmware license", "5–7, 14–21, 83", ""),
    ("12. Radiator panel with sunshade / OSR", 4, 2, "Space / plant path", "71, 76, 86", "Space and Earth radiator families."),
    ("13. Heat-store module (PCM)", 3, 3, "With radiator / plant", "85, 90", "Wax default; animal-fat only if used, recipe secret."),
    ("14. Electrical buffer (tray / rack)", 3, 3, "With tray / rack", "83, 91", ""),
]
for name, mo, ti, date, proof, note in COMPS:
    add(group="164 / component", name=name, kind="Component SKU", money=mo, time=ti, date=date, proof=proof, note=note, in_164=True)

# ========== 3 towers / arrays ==========
add(group="164 / tower", name="15. Single memory tower (4:1 rectangle primary, 55 mm EXAMPLE long side)",
    kind="Assembly", money=4, time=3, date="With Gen-1 / Gen-2 packages",
    proof="73, 78, 79, 32, 33", note="Primary buildable shape. Hollow-core needs invention.", in_164=True)
add(group="164 / tower", name="16a. Tower array / base — 12-site (preferred)",
    kind="Assembly", money=4, time=3, date="With rack 12-site",
    proof="32, 33, 60", note="Preferred site count (range 12–24).", in_164=True)
add(group="164 / tower", name="16b. Tower array / base — 16-site (listed variant)",
    kind="Assembly", money=3, time=3, date="With rack 16-site",
    proof="32, 33, 60", note="Listed variant, not the preferred count.", in_164=True)

# ========== 9 cut-downs ==========
CUTS = [
    ("17a. Small device — 9.6 TB/s at 143 W (150 W cap, Gen-2-near, quoted)", 3, 3, "After Gen-2-near memory", "75, 32, 47", "Quoted, not rerun. Cost not modelled."),
    ("17b. Small device — 24.0 TB/s at 301 W (300 W cap, Gen-2-near, quoted)", 3, 3, "After Gen-2-near memory", "75, 32, 47", "Quoted, not rerun. Cost not modelled."),
    ("18a. Edge card — Gen-1, 27.6 TB/s at 1.12 kW (merged)", 3, 4, "2028-05 class", "30, 31, 75", "Merged model."),
    ("18b. Edge card — Gen-2-near, 96.0 TB/s at 1,156 W (quoted)", 3, 3, "After Gen-2-near memory", "32, 75, 47", "Quoted, not rerun."),
    ("18c. 2-tower partial (Gen-1)", 2, 4, "2028-05 class", "30, 31, 73", ""),
    ("18d. Workstation / budget card — 46.1 TB/s at 1.89 kW (2 kW cap)", 3, 4, "2028-05 class", "30, 31", "Separate from T2 2.2 kW as-built package, which fits 0 pkgs."),
    ("18e. Gen-2-near half package — 163.2 TB/s at 2.49 kW (merged)", 3, 3, "After Gen-2-near memory", "32, 47", ""),
    ("19a. Optical CPU package — bridge base (18 months)", 4, 4, "18 months (bridge)", "49–52", "License + partner sell. the methods on a server CPU."),
    ("19b. Optical CPU package — glass base (30 months)", 4, 2, "30 months (glass)", "49–52, 60", ""),
]
for name, mo, ti, date, proof, note in CUTS:
    add(group="164 / cut-down", name=name, kind="Cut-down / CPU", money=mo, time=ti, date=date, proof=proof, note=note, in_164=True)

# ========== 108 commercial packages ==========
# index rack rows
idx = {(r["gen"], r["version"], r["cell"]): r for r in rack["rows"]}
for gen in ("Gen-1", "Gen-2"):
    for version, (date, tscore_base) in DATE.items:
        for cell in (
            f"{gen}|Value|T1 Edge",
            f"{gen}|Value|T2 Workstation",
            f"{gen}|Value|T3 Datacentre",
            f"{gen}|Value|T4 Hyperscale",
            f"{gen}|Middle|T4 Hyperscale",
            f"{gen}|Best|T4 Hyperscale",
        ):
            r = idx[(gen, version, cell)]
            short = cell.replace(f"{gen}|", "").replace("|", " ")
            for line in "CMP":
                L = r["lines"][line]
                mo, why = money_package(gen, version, cell, line, L["pkgs"], L.get("fits_cited_enclosure", True))
                ti = tscore_base
                if "T2" in cell and not L.get("fits_cited_enclosure", True):
                    ti = min(ti, 2)  # hook-up still open
                add(group="164 / commercial package",
                    name=f"{gen} {version} — {short} — {line}",
                    kind="Commercial package",
                    money=mo, time=ti, date=date + (" (US-only 2030-03)" if version == "Best-in-slot" else ""),
                    proof=labs_package(gen, cell),
                    note=f"{why} pkg {L['pkg_TBs']} TB/s, {L['pkg_kW']} kW; rack × {L['x_NVL72_vent']} ({L['pkgs']} pkgs). Source: cmp_rack_x.json.",
                    in_164=True)

# ========== Gen-2.5 (3) ==========
for line, tbs in (("C", None), ("M", None), ("P", 15814.7)):
    add(group="164 / projection",
        name=f"Gen-2.5 projection package — {line}" + (" (square 15,814.7 TB/s, 21.4× est.)" if line == "P" else ""),
        kind="Projection (not a dated SKU)", money=2, time=1, date="Undated projection",
        proof="70, 32, 33, 60",
        note="Projection family. Do not sell as proven. JSON: gen25_projection.json.",
        in_164=True)

# ========== Gen-3 / Gen-4 (7) ==========
for name, note in [
    ("Gen-3 low — C", "C/M/P filled at low band."),
    ("Gen-3 low — M", "C/M/P filled at low band."),
    ("Gen-3 low — P (25,948 TB/s class, 26.2× est.)", "Projection."),
    ("Gen-3 mid — P (42,497 TB/s class, 29.8× est.)", "C/M not modelled at mid."),
    ("Gen-3 high — P (57,344 TB/s class, 33.6× est.)", "C/M not modelled at high."),
    ("Gen-4 low — P", "Projection; C/M not modelled."),
    ("Gen-4 high — P", "Projection; hollow 20 % still infeasible in the saved run; C/M not modelled."),
]:
    add(group="164 / projection", name=name, kind="Projection (not a dated SKU)",
        money=2, time=1, date="2031–2035 class (A)", proof="70, 80–82",
        note=note + " Do not sell as a dated SKU.", in_164=True)

# ========== 7 systems ==========
SYS = [
    ("25. Board", 3, 3, "With first packages", "32, 33", "Board-level attach."),
    ("26a. Tray — T3", 3, 3, "With T3 packages", "32, 12", "Preferred tray+backup, fibre to the base."),
    ("26b. Tray — T4 Value", 3, 3, "With T4 Value packages", "32, 12", ""),
    ("26c. Tray — T4 Mid / Best", 4, 2, "2029-05 class", "32, 12, 92", ""),
    ("27. Rack — 12-site (preferred)", 4, 3, "2028-05 cheapest hall; 2029-05 best glass", "32, 33, 92", "Preferred 12-site. COGS modelled for 1 MW Gen-2 Best T4."),
    ("28. Rack — 16-site (listed variant)", 3, 3, "Same cadence as 12-site", "32, 33, 92", ""),
    ("30 / 31. Turnkey site (racks + plant; civil extras not modelled)", 4, 3, "Follows rack dates", "67, 71, 76, 85, 86, 92", "License the system design; sell turnkey only with an integrator. Site civil / launch costs not modelled."),
]
for name, mo, ti, date, proof, note in SYS:
    add(group="164 / system", name=name, kind="System", money=mo, time=ti, date=date, proof=proof, note=note, in_164=True)

# ========== 8 environments ==========
ENV = [
    ("Env. Temperate datacentre (baseline)", 3, 3, "With racks", "67", "30 °C baseline."),
    ("Env. Sea / lake (Natick-type)", 3, 2, "With sealed pod partner", "67", "+30 % package speed (A, inlet 15 °C extrapolated — item 67)."),
    ("Env. Fjord / underground + cold water (Lefdal-type)", 3, 2, "With site partner", "67", "Same +30 % class."),
    ("Env. Desert, no chiller", 2, 3, "With derated racks", "67, 80", "−50 % package speed. No enabled 95–105 °C cell."),
    ("Env. Desert with evaporative (uses water)", 2, 3, "With racks", "67", ""),
    ("Env. Cold / arctic + heat reuse", 3, 3, "With plant + stores", "85", ""),
    ("Env. Space / orbital", 4, 2, "With a space prime", "71, 76, 86, 87, 88", "License latch-radiator; sell panels/pumps with a prime."),
    ("Env. Tropical / altitude / dry underground (bundled climates)", 2, 3, "With matching enclosure", "67", "Bundled in the 164 (not split)."),
]
for name, mo, ti, date, proof, note in ENV:
    add(group="164 / environment", name=name, kind="Environment / site", money=mo, time=ti, date=date, proof=proof, note=note, in_164=True)

assert sum(1 for r in rows if r["in_164"]) == 164, sum(1 for r in rows if r["in_164"])

# ========== Factory method sub-licenses (already in 0b; shown separately, not added to 164) ==========
FACT = [
    ("F1. Latch-count BIST and known-good-tile sort", 4, 5, "After filing (method)", "30–33", "Teach the steps, not production yield targets."),
    ("F2. TwinPath loopback at test", 4, 5, "After filing (method)", "11, 30–33", ""),
    ("F3. Activity-signal feed-forward to the test thermal head", 4, 5, "After filing (method)", "14, 30–33", ""),
    ("F4. Replaceable optically-coupled towers", 4, 3, "With tower / package sell", "32, 33", "Drawn FIG. 30, representative only."),
    ("F5. Co-fired ceramic carrier with coolant / vent channels", 4, 3, "With ceramic module", "60, 32", "Representative dimensions in the spec; production tooling mm stay secret."),
]
for name, mo, ti, date, proof, note in FACT:
    add(group="Factory methods (sub-licenses of 0b; not extra to 164)",
        name=name, kind="Manufacturing-method sub-license", money=mo, time=ti, date=date,
        proof=proof, note="Teaching-level method. Already counted in the 164 as bundle 0b. " + note,
        in_164=False, extra="factory_sub")

# ========== Trade-secret packages (ADDITIONAL, NDA only, never published) ==========
TS = [
    ("TS1. Exact process recipes (bond ramps, sinter, underfill, AR coats, coolant additives)", 5, 4, "With first patent license + NDA", "— (kept secret)", "Never published. Licensed only under NDA / split-knowledge."),
    ("TS2. Tool and factory settings (set-points, offsets, unique OSAT cells)", 4, 4, "With manufacturing partner + NDA", "— (kept secret)", "Never published."),
    ("TS3. Test-sorting thresholds, bin maps, burn-in profiles", 4, 4, "With manufacturing partner + NDA", "— (kept secret)", "The BIST *idea* is in 0b; gates stay secret."),
    ("TS4. Supplier setups and qualified-vendor lists", 3, 4, "Need-to-know + NDA", "— (kept secret)", "Export-sensitive."),
    ("TS5. Cost, yield-learning and pricing models", 4, 4, "Internal / NDA", "— (kept secret)", "Business confidential."),
    ("TS6. US-only secret-line know-how", 4, 2, "US-only line + NDA", "— (kept secret)", "Deemed-export risk if shared abroad."),
    ("TS7. Production BIST vectors / handler gains (gray; counsel confirms)", 3, 4, "Counsel split + NDA", "30–33", "Gray item in TRADE-SECRET-vs-PATENT.md §3."),
    ("TS8. Production tooling millimetres and measured field / stack-up maps (gray)", 3, 3, "After lab + NDA", "87, 88", "Representative numbers may be in the spec; production maps stay secret."),
]
for name, mo, ti, date, proof, note in TS:
    add(group="Trade-secret packages (ADDITIONAL; NDA only; not in 164)",
        name=name, kind="Trade-secret package (NDA only, never published)",
        money=mo, time=ti, date=date, proof=proof, note=note,
        in_164=False, extra="trade_secret")

# Rank
for r in rows:
    r["composite"] = r["money"] * 10 + r["time"]
# stable sort: money desc, time desc, then name
rows.sort(key=lambda r: (-r["money"], -r["time"], r["name"]))
for i, r in enumerate(rows, 1):
    r["rank"] = i

# Save JSON
(RES / "top_list_2026_11_17.json").write_text(json.dumps({
    "note": "Estimates of money potential (1–5) and time-to-market (1–5, higher = sooner). Not dollar TAM, not a forecast. Sort: money, then sooner TTM. The 164 are intact; factory sub-licenses are a breakdown of bundle 0b; trade-secret packages are additional and NDA-only.",
    "n_164": sum(1 for r in rows if r["in_164"]),
    "n_factory_sub": sum(1 for r in rows if r.get("extra") == "factory_sub"),
    "n_trade_secret": sum(1 for r in rows if r.get("extra") == "trade_secret"),
    "n_total": len(rows),
    "rows": rows,
}, indent=2))
print("catalog", len(rows), "164", sum(1 for r in rows if r["in_164"]))

# --- markdown ---
def tbl(subset, n=None):
    lines = ["| Rank | Offering | Kind | Money (est. 1–5) | Time-to-market (est. 1–5, higher=sooner) | First-unit / trigger | Proof needed (lab #s) | Notes |",
             "|---:|---|---|---:|---:|---|---|---|"]
    for r in subset[:n] if n else subset:
        flag = "" if r["in_164"] else (" †" if r.get("extra")=="factory_sub" else " ‡")
        lines.append(
            f"| {r['rank']} | {r['name']}{flag} | {r['kind']} | {r['money']} | {r['time']} | {r['date']} | {r['proof']} | {r['note'].replace('|','/')} |"
        )
    return "\n".join(lines)

top50 = rows[:50]
md = f"""# Top list — sell / license offerings by money potential and time-to-market

**17 Nov 2026,  (America/Los_Angeles).** PRIVATE. **Estimates, not a forecast and not invented dollar TAM.** Nothing was filed, sent or published. Not legal advice.

This list ranks every offering in the realistically deduplicated **164** (`PRODUCT-LADDER.md` §12), plus a **breakdown of factory / manufacturing-method sub-licenses** already counted as bundle 0b, plus **trade-secret packages that are not in the 164** and are licensed only under NDA, never published (substance of the 4:06 AM direction).

Old 16 Nov top-10 / top-20 / top-50 charts ranked *uses of the methods* from `MASTER-IMPROVE-LIST.md`. Those PNGs were copied to `/workspace/legal/backups/improve-list-charts.pre-final-checks-20261117-043948/` and are replaced here by this catalogue ranking.

## How the scores work (transparent rules)

- **Money potential (1–5, estimate):** 5 = core IP, latch-only retrofit, manufacturing-method bundle, or the headline Gen-2 Best T4 Private package, or NDA recipe package that a licensee pays to run well. 4 = other high-reach T4 / T3 Best P, firmware IP, preferred 12-site rack, space radiator path, optical CPU, factory sub-licenses. 3 = other commercial packages, most components, cut-downs with modelled or quoted speed, temperate / reuse environments. 2 = as-built T2 packages that do not fit the cited 2.2 kW enclosure, some components still needing CFD, desert derates, **projections**. 1 is unused here (no offering is scored as no-money).
- **Time-to-market (1–5, higher = sooner, estimate):** 5 = after a filing only (IP). 4 = 2028-05 cheapest cadence, or NDA packages that can start with the first patent license. 3 = 2028-08 in-between, mid systems, Gen-2-near-after-memory cut-downs. 2 = 2029-05 best glass, 2030-03 US-only, space / field-map lab path, as-built T2 still waiting on a hook-up pick. 1 = undated Gen-2.5 / Gen-3 / Gen-4 projections (2031–2035 class).
- **Sort:** money first, then sooner time-to-market, then name. `composite = 10×money + time`.
- **Proof needed:** lab item numbers from `LAB-PROOF-LIST.md` (items 1–92). A dash means the value is kept secret, not that no work is required.
- **Marks:** no mark = in the 164. † = factory sub-license (already in 0b, not an extra product). ‡ = trade-secret package (additional to the 164; NDA only; never published).

These scores are **implementation-side estimates (review)** for ranking, not the chosen commercial order. the release order for workstation / edge hardware remains **C then M then P**. License-vs-sell posture is in `MARKET-MAP.md`.

Counts: **{sum(1 for r in rows if r['in_164'])} in the 164**, **{sum(1 for r in rows if r.get('extra')=='factory_sub')} factory sub-licenses**, **{sum(1 for r in rows if r.get('extra')=='trade_secret')} trade-secret packages**, **{len(rows)} ranked rows**.

## Top 10

{tbl(rows, 10)}

## Top 50

{tbl(rows, 50)}

## Full ranked list

{tbl(rows)}

## Files

- This table: `TOP-LIST.md`
- Machine-readable: `results/top_list_2026_11_17.json`
- Charts: `work/improve-list/top10-money-potential.png`, `top20-money-potential.png`, `top50-money-potential.png` (replaced 17 Nov 2026; previous 16 Nov versions in the backup named above)
- Generator: `sims/build_top_list_2026_11_17.py`
- Sources: `PRODUCT-LADDER.md` §12, `results/cmp_rack_x.json`, `LAB-PROOF-LIST.md`, `TRADE-SECRET-vs-PATENT.md`, Gen-2 first-unit dates in the ladder (2028-05 / 2028-08 / 2029-05 / 2030-03 US-only)
"""
OUT_MD.write_text(md)
print("wrote", OUT_MD)

# --- charts ---
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# time color
tcol = {5: "#1f4e79", 4: "#2e75b6", 3: "#5b9bd5", 2: "#9dc3e6", 1: "#c6dbef"}

def chart(n, outfile, title):
    data = rows[:n][::-1]
    h = max(7.5, 0.34 * n + 3.2)
    fig, ax = plt.subplots(figsize=(14.5, h))
    y = list(range(len(data)))
    colors = [tcol[r["time"]] for r in data]
    bars = ax.barh(y, [r["money"] for r in data], color=colors, edgecolor="#333", linewidth=0.3, height=0.72)
    for bb, r in zip(bars, data):
        if r.get("extra") == "trade_secret":
            bb.set_hatch("///")
            bb.set_edgecolor("#7d3c98")
        elif r.get("extra") == "factory_sub":
            bb.set_hatch("..")
            bb.set_edgecolor("#1d8348")
    labels = []
    for r in data:
        mark = "" if r["in_164"] else (" †" if r.get("extra")=="factory_sub" else " ‡")
        nm = r["name"]
        if len(nm) > 88:
            nm = nm[:85] + "…"
        labels.append(f"#{r['rank']}  {nm}{mark}")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=7.2 if n <= 20 else 6.6)
    ax.set_xlim(0, 5.7)
    ax.set_xlabel("Money potential (estimate, 1–5) — bar colour is time-to-market")
    ax.set_title(title, fontweight="bold", pad=10)
    for yy, r in zip(y, data):
        ax.text(r["money"] + 0.06, yy, str(r["money"]), va="center", fontsize=7)
    handles = [
        Patch(facecolor=tcol[5], label="TTM 5 — after filing"),
        Patch(facecolor=tcol[4], label="TTM 4 — 2028-05 / NDA-with-license"),
        Patch(facecolor=tcol[3], label="TTM 3 — 2028-08 / mid"),
        Patch(facecolor=tcol[2], label="TTM 2 — 2029-05 / 2030 / lab path"),
        Patch(facecolor=tcol[1], label="TTM 1 — undated projection"),
        Patch(facecolor="white", hatch="///", edgecolor="#7d3c98", label="‡ NDA trade-secret (not in 164)"),
        Patch(facecolor="white", hatch="..", edgecolor="#1d8348", label="† Factory sub-license (in 0b)"),
    ]
    # Legend below the axes so it never covers bars or the title
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.08 if n<=20 else -0.025),
              ncol=4 if n<=20 else 4, fontsize=6.5, frameon=True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    fig.text(0.01, 0.006,
             "Private. 17 Nov 2026 PT (America/Los_Angeles). Estimates of licensing/sale upside and time-to-market, not a forecast and not dollar TAM. "
             "Nothing filed. Not legal advice. Sources: PRODUCT-LADDER §12, cmp_rack_x.json, LAB-PROOF-LIST, TRADE-SECRET-vs-PATENT.",
             fontsize=6, wrap=True)
    fig.subplots_adjust(left=0.50, right=0.98, top=0.88, bottom=0.22 if n<=20 else 0.10)
    fig.savefig(outfile, dpi=130)
    plt.close(fig)
    print("wrote", outfile)

chart(10, CHART / "top10-money-potential.png",
      "Top 10 offerings by money potential\n(then sooner time-to-market) — estimates")
chart(20, CHART / "top20-money-potential.png",
      "Top 20 offerings by money potential\n(then sooner time-to-market) — estimates")
chart(50, CHART / "top50-money-potential.png",
      "Top 50 offerings by money potential\n(then sooner time-to-market) — estimates")
