#!/usr/bin/env python3
"""Screen the three T2 Workstation routes (, 17 Nov 2026).

The idea: (a) bigger enclosure power, (b) smaller package/chip, (c) both.
This is a screen, not a chosen design. Specific budgets and hook-ups are
implementation options (review), pending the selection.

Uses existing rack_line math (work copies not edited). Fixed seeds already
in saved package-cell JSONs. Cut-down TB/s and package kW are copied from
report §22.6 / the shapes job (quoted rows labelled). No invented physics.
"""
import json, math
from pathlib import Path

H = Path(__file__).resolve.parents[1]
src = (H / "sims" / "cmp_rack_x.py").read_text.split("\nif __name__")[0]
Gmod = {"__file__": str(H / "sims" / "cmp_rack_x.py"), "__name__": "cmp_rack_x"}
exec(compile(src, str(H / "sims" / "cmp_rack_x.py"), "exec"), Gmod)

DERATE = Gmod["DERATE"]
VENT = Gmod["VENT"]
VR = 1400 / 227  # 6.167...
CHAIN_AC = 0.88  # T1/T2 wall-plug chain

# Cited public limits. Continuous = 80% of V*A per NEC 210.19(A) / 210.20(A)
# (OCPD and conductors ≥ 125% of a continuous load).
BUDGETS = [
    dict(kW=1.44, kind="circuit_continuous",
         label="120 V 15 A, continuous 80%",
         cite="NEC (NFPA 70) 210.19(A) and 210.20(A): continuous load ≤ 80% of the circuit rating. 15 A × 120 V × 0.80 = 1.44 kW. Typical US office/home receptacle."),
    dict(kW=1.50, kind="vendor_psu",
         label="Dell Precision 7960 Platinum PSU at 108–180 VAC (1500 W)",
         cite="Dell Precision 7960 Tower Setup and Specifications, power ratings: 1500 W at 108–180 VAC / 2200 W at 181–240 VAC, 80 PLUS Platinum."),
    dict(kW=1.80, kind="vendor_psu",
         label="Dell PowerEdge XR5610 / XR8000r 1800 W high-line PSU (also 120 V 15 A nameplate)",
         cite="Dell XR5610 spec sheet / XR8000r PSU table: 1800 W mixed-mode at 200–240 VAC. Note: a 120 V 15 A circuit's continuous limit is only 1.44 kW, so this PSU rating is not available on that circuit."),
    dict(kW=1.92, kind="circuit_continuous",
         label="120 V 20 A, continuous 80%",
         cite="NEC 210.19(A) / 210.20(A). 20 A × 120 V × 0.80 = 1.92 kW. Typical US 20 A receptacle circuit."),
    dict(kW=2.20, kind="vendor_psu",
         label="Dell Precision 7960 Platinum PSU at 181–240 VAC (2200 W) — last night's T2 class",
         cite="Dell Precision 7960 Setup and Specifications: 2200 W at 181–240 VAC; 20 A / 240 V cord (Dell KB 000299935). Limited to the 240 V circuit, not a 120 V receptacle."),
    dict(kW=2.25, kind="vendor_psu",
         label="HP Z8 Fury G5 dual-PSU aggregate 2250 W",
         cite="HP Z8 Fury G5 QuickSpecs / product page: dual 1125 W @110 V or 1450 W @200 V, 2250 W aggregate mode (two cords)."),
    dict(kW=2.88, kind="circuit_continuous",
         label="240 V 15 A, continuous 80% (also two 120 V 15 A circuits, 2 × 1.44 kW)",
         cite="NEC 210.19(A) / 210.20(A). 15 A × 240 V × 0.80 = 2.88 kW. Dual-cord 120 V 15 A is the same arithmetic if both cords are on separate 15 A circuits; the vendor PSU must also support that total."),
    dict(kW=3.84, kind="circuit_continuous",
         label="240 V 20 A, continuous 80% (also two 120 V 20 A circuits, 2 × 1.92 kW)",
         cite="NEC 210.19(A) / 210.20(A). 20 A × 240 V × 0.80 = 3.84 kW. A 2200–2250 W deskside PSU on 240 V 20 A is limited by the PSU, not this circuit."),
    dict(kW=5.76, kind="circuit_continuous",
         label="240 V 30 A, continuous 80%",
         cite="NEC 210.19(A) / 210.20(A). 30 A × 240 V × 0.80 = 5.76 kW. A dedicated equipment circuit class. No deskside PSU at this rating is cited in our vendor list (top cited deskside PSU is 2.20–2.25 kW); this row is the circuit limit only, if project chooses a supply that can use it."),
]

# Existing cut-down / small-partial packages (report §22.6 and ladder §3).
# kW here is PACKAGE draw, not enclosure wall (PDN/CPU/laser not in the same rack_line).
CUTDOWNS = [
    dict(name="Edge card (GPU 350 W, 4 towers, 1.2 kW cap)",
         tbs=27.6, pkg_kW=1.12, source="§22.6 merged, square and 4:1 same",
         quoted=False, cm_p="single (not split C/M/P)"),
    dict(name="Workstation / budget cut-down (GPU 600 W, 4 towers, 2 kW cap)",
         tbs=46.1, pkg_kW=1.89, source="§22.6 merged, square and 4:1 same",
         quoted=False, cm_p="single (not split C/M/P)"),
    dict(name="2-tower partial, square (Gen-1 GPU, no cap)",
         tbs=25.3, pkg_kW=1.71, source="§22.6 merged, square",
         quoted=False, cm_p="single (not split C/M/P)"),
    dict(name="2-tower partial, 4:1 rect (Gen-1 GPU, no cap)",
         tbs=27.6, pkg_kW=1.78, source="§22.6 merged, 4:1 rect",
         quoted=False, cm_p="single (not split C/M/P)"),
    dict(name="Gen-2-near half package (6 towers, 2.5 kW cap)",
         tbs=163.2, pkg_kW=2.49, source="§22.6 merged (shapes job had 153.6 TB/s; +6 % small-cell RNG path)",
         quoted=False, cm_p="single (not split C/M/P)"),
    dict(name="Small device, 150 W cap, Gen-2-near memory (quoted, not rerun)",
         tbs=9.6, pkg_kW=0.143, source="parallel-shapes-gen3, seed 3203; quoted in §22.6, not rerun in the merged model",
         quoted=True, cm_p="single (quoted)"),
    dict(name="Small device, 300 W cap, Gen-2-near memory (quoted, not rerun)",
         tbs=24.0, pkg_kW=0.301, source="shapes job; quoted in the ladder / §18.2, not rerun in the merged model",
         quoted=True, cm_p="single (quoted)"),
    dict(name="Laptop on today's Gen-1 memory, 150 W cap",
         tbs=None, pkg_kW=None, source="§22.6: does not fit 150 W; needs a smaller-tower design below claim D1's 2,048-bit floor (G2, flagged)",
         quoted=False, cm_p="infeasible at this cap", infeasible=True),
]


def get_build(row, spreads):
    gen, ver, cell = row["gen"], row["version"], row["cell"]
    ck = cell if cell.startswith("Gen-") else f"{gen}|{cell}"
    run = row.get("run") or ""
    work = "work-merged" if "merged" in run.lower else "work-rngfix"
    spread_name = "best_spread_merged.json" if work == "work-merged" else "best_spread_rngfix.json"
    sp = spreads[spread_name]
    sk = f"{gen}|{ver}|{ck}"
    if sk not in sp:
        hits = [k for k in sp if isinstance(sp[k], dict) and sp[k].get("gen") == gen
                and sp[k].get("version") == ver and (sp[k].get("cell") == ck or sp[k].get("cell") == cell)]
        if not hits:
            return None
        sk = hits[0]
    return ck, work, sp[sk]["build"]


def enclosure_x(r, vd):
    """Same derate + vents as the published 16.8× method."""
    if r["pkgs"] < 1:
        return dict(pkgs=0, rack_TBs_kW=0.0, rack_TBs_kW_vent=0.0, x_NVL72_vent=0.0)
    rk_d = round(r["TBs_per_kW"] * DERATE, 1)
    vent = round(rk_d / (1 - vd), 1)
    x = round(vent / VR, 1)
    return dict(pkgs=r["pkgs"], rack_TBs_kW=rk_d, rack_TBs_kW_vent=vent, x_NVL72_vent=x)


def main:
    print("loading work trees...", flush=True)
    Gmod["load_work"]("work-rngfix")
    Gmod["load_work"]("work-merged")
    print("loaded", flush=True)
    cf = json.loads((H / "results" / "cmp_fill.json").read_text)
    spreads = {
        "best_spread_merged.json": json.loads((H / "results" / "best_spread_merged.json").read_text),
        "best_spread_rngfix.json": json.loads((H / "results" / "best_spread_rngfix.json").read_text),
    }

    # Collect T1 and T2 commercial cells (existing packages only).
    packages = []  # metadata + a rack_line factory
    for row in cf["rows"]:
        if "T1 " not in row["cell"] and "T2 " not in row["cell"]:
            continue
        got = get_build(row, spreads)
        if not got:
            print("MISS", row["gen"], row["version"], row["cell"])
            continue
        ck, work, build = got
        parts = build.split("/")
        base, tp, latch, light, links, sigs = parts
        sig = int(sigs.replace("L", ""))
        rel = Gmod["ALIAS"].get((base, tp, latch), f"variants/c__{base}__{tp}__{latch}")
        Gw, _, _ = Gmod["WORKS"][work]
        cells = Gmod["load_cells"](work, rel)
        c = cells[ck]
        native_tier = ck.split("|")[-1]  # T1 Edge or T2 Workstation — cell geometry
        vn, vd = VENT[row["version"]]
        packages.append(dict(
            gen=row["gen"], version=row["version"], cell=ck, native_tier=native_tier,
            work=work, build=build, c=c, Gw=Gw, links=links, light=light, sig=sig,
            vent_name=vn, vent_frac=vd,
            pkg_TBs={t: row[t]["TBs"] for t in "CMP"},
            pkg_kW={t: row[t]["kW"] for t in "CMP"},
        ))

    # (b) package table + min enclosure for 1 pkg (T1/T2 have wall; cut-downs don't)
    package_rows = []
    for p in packages:
        lev = dict(v800=False, base_ivr=True, links=p["links"], light=p["light"], signal=p["sig"])
        # dummy large budget to get wall / min_enclosure from rack_line
        p["Gw"]["RACK_KW"] = dict(p["Gw"]["RACK_KW"])
        p["Gw"]["RACK_KW"][p["native_tier"]] = 100.0
        for t in "CMP":
            r = Gmod["rack_line"](p["Gw"], p["c"], p["native_tier"], lev, t)
            tbs = round(r["delivered_TBs"] * DERATE, 1)
            perk = None if not p["pkg_kW"][t] else round(tbs / p["pkg_kW"][t], 1)
            package_rows.append(dict(
                family="commercial_cell",
                gen=p["gen"], version=p["version"], cell=p["native_tier"], line=t,
                build=p["build"],
                pkg_TBs=tbs, pkg_kW=p["pkg_kW"][t],
                TBs_per_pkg_kW=perk,
                x_perkw=None if perk is None else round(perk / VR, 1),
                wall_kW=r["per_pkg_wall_kW"],
                min_enclosure_kW_1pkg=r["min_enclosure_kW_1pkg"],
                source=f"{p['work']} / {p['build']}",
                quoted=False,
            ))

    cutdown_rows = []
    for cd in CUTDOWNS:
        if cd.get("infeasible"):
            cutdown_rows.append(dict(
                family="cutdown_§22.6", name=cd["name"], pkg_TBs=None, pkg_kW=None,
                TBs_per_pkg_kW=None, x_perkw=None, wall_kW=None,
                min_enclosure_kW_1pkg=None, source=cd["source"], quoted=cd.get("quoted", False),
                infeasible=True, note=cd["source"],
            ))
            continue
        perk = round(cd["tbs"] / cd["pkg_kW"], 1)
        cutdown_rows.append(dict(
            family="cutdown_§22.6", name=cd["name"], pkg_TBs=cd["tbs"], pkg_kW=cd["pkg_kW"],
            TBs_per_pkg_kW=perk, x_perkw=round(perk / VR, 1),
            wall_kW=None, min_enclosure_kW_1pkg=None,
            source=cd["source"], quoted=cd.get("quoted", False),
            infeasible=False,
            note="Package kW only; enclosure wall (PDN/CPU/laser/chain) is not modelled for this cut-down. A 'package draw < budget' result can still fail at the wall.",
        ))

    # (a)+(c) grid: each budget × each T1/T2 commercial package (T1 = smaller chip in the box)
    grid = []
    for bud in BUDGETS:
        for p in packages:
            p["Gw"]["RACK_KW"] = dict(p["Gw"]["RACK_KW"])
            # Use the package's native tier key so TRAY default and geometry stay with the cell.
            # The budget is the enclosure wall-power, independent of whether the chip is T1 or T2.
            p["Gw"]["RACK_KW"][p["native_tier"]] = bud["kW"]
            lev = dict(v800=False, base_ivr=True, links=p["links"], light=p["light"], signal=p["sig"])
            rec = dict(
                budget_kW=bud["kW"], budget_label=bud["label"], budget_kind=bud["kind"],
                gen=p["gen"], version=p["version"], package=p["native_tier"],
                build=p["build"], lines={},
            )
            for t in "CMP":
                r = Gmod["rack_line"](p["Gw"], p["c"], p["native_tier"], lev, t)
                ex = enclosure_x(r, p["vent_frac"])
                rec["lines"][t] = dict(
                    pkg_TBs=round(r["delivered_TBs"] * DERATE, 1),
                    pkg_kW=r["pkg_kW"],
                    wall_kW=r["per_pkg_wall_kW"],
                    min_enclosure_kW_1pkg=r["min_enclosure_kW_1pkg"],
                    **ex,
                    fits=r["pkgs"] >= 1,
                )
            grid.append(rec)
            fit = {t: rec["lines"][t]["pkgs"] for t in "CMP"}
            print(f"{bud['kW']:.2f} kW  {p['gen']} {p['version']} {p['native_tier']}: pkgs C/M/P={fit['C']}/{fit['M']}/{fit['P']}", flush=True)

    # Cut-down vs budget: package-kW test only
    cut_grid = []
    for bud in BUDGETS:
        for cd in CUTDOWNS:
            if cd.get("infeasible"):
                cut_grid.append(dict(budget_kW=bud["kW"], name=cd["name"],
                                     status="infeasible_at_source", fits_package_draw=False,
                                     note="Does not fit the 150 W cap (§22.6)."))
                continue
            # Optimistic: package kW compared with budget. Also vs budget*CHAIN_AC as a slightly tighter screen.
            under_budget = cd["pkg_kW"] <= bud["kW"]
            under_chain = cd["pkg_kW"] <= bud["kW"] * CHAIN_AC
            cut_grid.append(dict(
                budget_kW=bud["kW"], budget_label=bud["label"], name=cd["name"],
                pkg_TBs=cd["tbs"], pkg_kW=cd["pkg_kW"],
                fits_package_draw=under_budget,
                fits_package_after_0_88_chain=under_chain,
                status="package_draw_only",
                note="Wall not modelled. 'Fits package draw' can still fail once PDN, CPU and laser are added.",
            ))

    out = dict(
        title="T2 Workstation routes screen — bigger power, smaller chips, both",
        design_idea="Three routes (a) bigger enclosure power, (b) smaller package/chip, (c) both. The, 17 Nov 2026 .",
        attribution="The three routes are the idea. Specific circuit classes, vendor PSU ratings, and package hook-ups are implementation options (review), pending the selection. This file does not pick a final design.",
        method="Same rack_line as published 16.8× / T1-T2 screen: board(cell,line), floor into budget, ×0.97 derate, then vents. T1/T2 use AC wall chain 0.88, v800=False, base_ivr=True. Work-copy base_v6.py not edited.",
        nec_note="Continuous budgets use NEC 210.19(A) and 210.20(A): continuous load ≤ 80% of the branch-circuit rating (OCPD and conductors ≥ 125% of the continuous load). A compute box that runs for hours is treated as a continuous load (A).",
        budgets=BUDGETS,
        package_rows=package_rows,
        cutdown_rows=cutdown_rows,
        enclosure_grid=grid,
        cutdown_grid=cut_grid,
        derate=DERATE, vr_per_kW=VR, chain_ac=CHAIN_AC,
    )
    dest = H / "results" / "t2_routes_screen.json"
    dest.write_text(json.dumps(out, indent=1))
    print("WROTE", dest, "grid", len(grid), "packages", len(package_rows), flush=True)


if __name__ == "__main__":
    main
