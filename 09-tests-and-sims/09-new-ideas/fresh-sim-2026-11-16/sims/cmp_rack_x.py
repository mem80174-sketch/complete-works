#!/usr/bin/env python3
"""C/M/P rack-scale x with vents, same method as the published P 16.8x.

Uses existing base_v6.rack math (work copies, not edited): board(cell, line),
packages floored into RACK_KW, * DERATE 0.97, then vents from best_spread.py.
Fixed seeds are already in the saved package-cell JSONs. No new physics.

Why these were previously 'not modelled': best_spread.py only copied a P
rack_TBs_kW from cost_supply_v6.json, and that file only stores T3 Value and
T4 Best. In-between rows were also dropped by a name mismatch ('In-between 1').
T1 Edge and T2 Workstation use cited public enclosure wall-power classes
(overlay only; work-copy base_v6.py is not edited):
  T1 Edge        1.8 kW — Dell PowerEdge XR5610 / XR8000r high-line PSU class
                 (1800 W mixed-mode at 200–240 VAC).
  T2 Workstation 2.2 kW — Dell Precision 7960 Tower Platinum PSU at 181–240 VAC
                 (2200 W); same class as HP Z8 Fury G5 2250 W aggregate option.
T1/T2 use the AC wall facility chain (v800=False, 0.88), not the 800 VDC rack chain.
T3/T4 are unchanged (v800=True). Same floor / 0.97 derate / vents method.
"""
import json, math, os
from pathlib import Path

H = Path(__file__).resolve().parents[1]
DERATE = 0.97
VENT = {
    "Cheapest/fastest": ("package vents", 0.0100),
    "In-between": ("package + rack vents", 0.0118),
    "Best-in-slot": ("whole system enclosed", 0.0133),
}
# Cited public enclosure wall-power classes (A, electrical budget only).
# Not a promise the package thermally fits an air-cooled chassis of that SKU.
ENCLOSURE_KW = {
    "T1 Edge": 1.8,          # kW; see CITE
    "T2 Workstation": 2.2,   # kW; see CITE
}
CITE = {
    "T1 Edge": (
        "Dell PowerEdge XR5610 spec sheet and XR8000r PSU table: 1800 W mixed-mode "
        "Titanium PSU at 200–240 VAC / 240 VDC (also 1400 W Platinum at 100–240 VAC). "
        "https://www.delltechnologies.com/asset/en-us/products/servers/technical-support/poweredge-xr5610-spec-sheet.pdf "
        "https://www.dell.com/support/manuals/en-us/poweredge-xr8000r/xr8000r_ism_pub/psu-specifications"
    ),
    "T2 Workstation": (
        "Dell Precision 7960 Tower Setup and Specifications: 1500 W at 108–180 VAC / "
        "2200 W at 181–240 VAC, 80 PLUS Platinum PSU. Official high-line rating used here. "
        "https://www.dell.com/support/manuals/en-us/oth-xlt7960/precision--setup-and-specifications/power-ratings "
        "Same deskside class: HP Z8 Fury G5 dual-PSU aggregate 2250 W (HP QuickSpecs). "
        "https://www.hp.com/us-en/workstations/z8-fury.html"
    ),
}

ALIAS = {
    ("B2", "lane+tile", "hub"): "base_cells",
    ("B1", "lane+tile", "hub"): "variants/base_B1",
    ("B0opt", "lane+tile", "hub"): "variants/base_B0opt",
    ("B2", "lane", "hub"): "variants/tp_lane",
    ("B2", "tile", "hub"): "variants/tp_tile",
    ("B2", "lane+tile", "rx"): "variants/latch_rx",
    ("B2", "lane+tile", "both"): "variants/latch_both",
}
WORKS = {}  # work name -> (G, cells cache by json name)


def load_work(name):
    if name in WORKS:
        return WORKS[name]
    W = H / name / "prism-concept"
    C = W / "base-v6/sims/base_v6.py"
    G = {"__file__": str(C), "__name__": "b6"}
    src = open(C).read().split('\nif __name__=="__main__":')[0]
    exec(compile(src, str(C), "exec"), G)
    # Overlay cited T1/T2 enclosure budgets in memory only (do not write base_v6.py).
    G["RACK_KW"] = dict(G["RACK_KW"])
    G["RACK_KW"].update(ENCLOSURE_KW)
    WORKS[name] = (G, {}, W)
    return WORKS[name]


def load_cells(work, rel):
    G, cache, W = WORKS[work]
    if rel in cache:
        return cache[rel]
    path = W / "base-v6/results" / (rel + ".json")
    cache[rel] = json.loads(path.read_text())["cells"]
    return cache[rel]


def rack_line(G, cellr, tier, lev, line):
    b = G["board"](cellr, line)
    x = cellr["v6"][line]
    sg = G["SIGNAL"][lev["signal"]]
    h = cellr["horizon"]
    kind = "design_gated" if lev["links"] == "fibre_gated" else "cpo_always_on"
    netk = b["net"][kind]["net_TBs"] * 8e12 * G["net_pJ_useful"](kind, h, sg["u"]) * 1e-12 / 1000
    pdn = G["pdn_eff"]("v6_800V_baseIVR" if lev["base_ivr"] else "std_54V")
    chain = 0.93 if lev["v800"] else 0.88
    laser = b["laser_shelf_kW"] * G["LIGHT_F"][lev["light"]] * sg["laser"]
    tray = G["TRAY"].get(tier, dict(pkgs=1, cpus=1))
    per_pkg = (b["pkg_kW"] + netk * 0.5) / pdn + netk * 0.5 + laser + G["CPU_KW"] * tray["cpus"] / tray["pkgs"]
    per_pkg *= (1 + sg["pump"]) * sg["store_loss"]
    avail = G["RACK_KW"][tier] * chain * sg["feed"]
    n = max(0, math.floor(avail / per_pkg))
    tbs = x["delivered_TBs"]
    rk = n * tbs / G["RACK_KW"][tier]
    return dict(
        pkgs=n,
        per_pkg_wall_kW=round(per_pkg, 2),
        delivered_TBs=tbs,
        pkg_kW=x["pkg_kW_with_base"],
        TBs_per_kW=round(rk, 1),
        TBs_per_kW_unfloored=round(avail / per_pkg * tbs / G["RACK_KW"][tier], 1),
        rack_kW=G["RACK_KW"][tier],
        min_enclosure_kW_1pkg=round(per_pkg / (chain * sg["feed"]), 2),
    )


def vented(rk, vd):
    vent = round(rk / (1 - vd), 1)
    x = round(vent / (1400 / 227), 1)
    return vent, x


def main():
    cf = json.loads((H / "results/cmp_fill.json").read_text())
    # preload both work trees (one exec each)
    print("loading work-rngfix ...", flush=True)
    load_work("work-rngfix")
    print("loading work-merged ...", flush=True)
    load_work("work-merged")

    out = dict(
        method="base_v6.rack math on C/M/P (board(cell, line)), DERATE 0.97, vents from best_spread.py VENT",
        note="Same method as published P 16.8x (Gen-2 Best-in-slot Best T4, work-merged). T1/T2 use cited ENCLOSURE_KW (1.8 / 2.2 kW) and AC wall chain v800=False. T3/T4 unchanged.",
        enclosure_kW=ENCLOSURE_KW,
        enclosure_cite=CITE,
        derate=DERATE,
        vent=VENT,
        rows=[],
    )
    for row in cf["rows"]:
        gen, ver, cell = row["gen"], row["version"], row["cell"]
        # cell in cmp_fill is like 'Gen-2|Best|T4 Hyperscale' or already that
        ck = cell if cell.startswith("Gen-") else f"{gen}|{cell}"
        # build is on the spread json; recover from best_spread_* via run
        run = row.get("run") or ""
        work = "work-merged" if "merged" in run.lower() else "work-rngfix"
        # get build from the matching spread file
        spread_name = "best_spread_merged.json" if work == "work-merged" else "best_spread_rngfix.json"
        sp = json.loads((H / "results" / spread_name).read_text())
        # key formats: Gen-2|Best-in-slot|Gen-2|Best|T4 Hyperscale
        sk = f"{gen}|{ver}|{ck}"
        if sk not in sp:
            # try without duplicated gen in cell
            alt = [k for k in sp if k.startswith(f"{gen}|{ver}|") and k.endswith(ck.split("|", 1)[-1] if False else ck)]
            if sk not in sp:
                # fuzzy
                hits = [k for k in sp if isinstance(sp[k], dict) and sp[k].get("gen")==gen and sp[k].get("version")==ver and (sp[k].get("cell")==ck or sp[k].get("cell")==cell)]
                if not hits:
                    rec = dict(gen=gen, version=ver, cell=ck, run=run, work=work,
                               status="missing_input",
                               missing="Could not find matching best_spread row for build string")
                    out["rows"].append(rec)
                    print("MISS spread", sk)
                    continue
                sk = hits[0]
        build = sp[sk]["build"]  # B2/lane+tile/hub/tray+backup/fibre_gated/L3
        parts = build.split("/")
        base, tp, latch, light, links, sigs = parts
        sig = int(sigs.replace("L", ""))
        rel = ALIAS.get((base, tp, latch), f"variants/c__{base}__{tp}__{latch}")
        G, _, W = WORKS[work]
        cells = load_cells(work, rel)
        if ck not in cells:
            rec = dict(gen=gen, version=ver, cell=ck, run=run, work=work, build=build,
                       status="missing_input", missing=f"Cell {ck} not in {rel}.json")
            out["rows"].append(rec)
            print("MISS cell", ck, rel)
            continue
        c = cells[ck]
        tier = ck.split("|")[2] if ck.count("|") >= 2 else ck.split("|")[-1]
        # cell is Gen-2|Best|T4 Hyperscale -> tier T4 Hyperscale
        bits = ck.split("|")
        tier = bits[-1]
        if tier not in G["RACK_KW"]:
            rec = dict(gen=gen, version=ver, cell=ck, run=run, work=work, build=build,
                       status="missing_input",
                       missing="RACK_KW has no entry for this cell (only 'T3 Datacentre' = 227 kW and 'T4 Hyperscale' = 1 MW are defined in base_v6.py). The rack model was never written for T1 Edge or T2 Workstation.")
            out["rows"].append(rec)
            print("NO RACK_KW", ck)
            continue
        vn, vd = VENT[ver]
        # T1/T2 are wall-plug enclosures: AC facility chain (0.88). T3/T4 stay on the 800 VDC rack chain.
        use_v800 = tier not in ENCLOSURE_KW
        lev = dict(v800=use_v800, base_ivr=True, links=links, light=light, signal=sig)
        rec = dict(gen=gen, version=ver, cell=ck, run=run, work=work, build=build,
                   status="modelled", vent_name=vn, vent_frac=vd, lines={})
        for line in ("C", "M", "P"):
            r = rack_line(G, c, tier, lev, line)
            rk_d = round(r["TBs_per_kW"] * DERATE, 1)
            vent, x = vented(rk_d, vd)
            rec["lines"][line] = dict(
                pkg_TBs=round(r["delivered_TBs"] * DERATE, 1),
                pkg_kW=r["pkg_kW"],
                pkgs=r["pkgs"],
                rack_TBs_kW=rk_d,
                rack_TBs_kW_vent=vent,
                x_NVL72_vent=x,
                rack_kW=r["rack_kW"],
                per_pkg_wall_kW=r["per_pkg_wall_kW"],
                min_enclosure_kW_1pkg=r["min_enclosure_kW_1pkg"],
                fits_cited_enclosure=r["pkgs"] >= 1,
            )
            rec["v800"] = use_v800
        # check P against published
        pub = row["P"].get("rack_x")
        rec["published_P_x"] = pub
        rec["P_x_match_published"] = (pub is None) or (rec["lines"]["P"]["x_NVL72_vent"] == pub)
        out["rows"].append(rec)
        p, c_, m = rec["lines"]["P"], rec["lines"]["C"], rec["lines"]["M"]
        print(f"{gen} {ver} {ck}: P {p['x_NVL72_vent']}x (pub {pub}, match {rec['P_x_match_published']}) C {c_['x_NVL72_vent']}x/{c_['pkgs']}pkgs M {m['x_NVL72_vent']}x/{m['pkgs']}pkgs", flush=True)

    dest = H / "results/cmp_rack_x.json"
    dest.write_text(json.dumps(out, indent=1))
    print("WROTE", dest, "rows", len(out["rows"]))

if __name__ == "__main__":
    main()
