#!/usr/bin/env python3
"""T2/T1 power-cut and hook-up screen (project 3:15, 3:21, , 17 Nov 2026).

3:15 — the idea: cut T2 wall power with the already-logged laser alternatives
and/or by removing the highest-power feature(s). Screen, not a chosen design.
3:21 — hook-ups: ordinary US 120 V home/office outlets, 240 V dryer, laptop
USB-C PD and/or barrel DC jack. Workstation and edge release order C, then M,
then P (the, kept).
3:24 — chip size/count: build all three goals as variants per outlet class and
C/M/P: (1) max speed per box, (2) lowest price per box, (3) several small
swappable chips. requested for all three for coverage. No single pick.

Work-copy base_v6.py is not edited. Existing knobs and saved cells only.
No invented numbers. Laser alts that are not logged as the are questions,
not 'the' results.
"""
from __future__ import annotations
import json, math, copy
from pathlib import Path

H = Path(__file__).resolve.parents[1]
src = (H / "sims" / "cmp_rack_x.py").read_text.split("\nif __name__")[0]
Gmod = {"__file__": str(H / "sims" / "cmp_rack_x.py"), "__name__": "cmp_rack_x"}
exec(compile(src, str(H / "sims" / "cmp_rack_x.py"), "exec"), Gmod)

DERATE = Gmod["DERATE"]  # 0.97
VENT = Gmod["VENT"]
VR = 1400 / 227
CHAIN_AC = 0.88
CPU_KW = 0.3  # same default as base_v6 when tier not in TRAY

# --- the laser alts already logged as the (cite the entry) ---
HIS_LASER_ALTS = [
    dict(
        id="led_normal_light",
        name="LED / 'normal light' instead of laser",
        cites=[
            "IDEA-PRISM-OPTICAL-STACK.md opening (project): 'preferably LED / light rather than laser, for less heat'",
            "led_screen.py header: project first preferred LED, 12 Nov 6:39 PM",
            "13 Nov 12:16 AM (verbatim): ''",
            "FRESH-SIM-REPORT.md §17.2 LED instead of laser (alternate embodiment)",
        ],
    ),
    dict(
        id="pulsed_gating",
        name="Pulsed / change-only laser with the top latch (latch-driven gating)",
        cites=[
            "13 Nov 12:16–12:19 AM (verbatim):  / latch for 0/1 ticks, to lower heat/power",
            "Section 23.15 and prism-concept/verification/gating.py (save_frac); modelled at the 12:20 AM approval",
            "base_v6 fibre_gated / design_gated links (TwinPath + HoldGate + light only on change)",
        ],
    ),
]
# Versions the owner already chose (16 Nov 5:28 PM), not original laser-source conception:
# "[logB-4064]"
# "Links: both as versions, everywhere preferred"
# "[logB-4067]"
HIS_CHOSEN_VERSIONS = dict(
    light="tray+backup",
    links="fibre_gated",
    signal=3,
    cite="16 Nov  card answers (project): tray lasers plus rack backup preferred; links everywhere preferred; full rack-signal control preferred",
)

# Gating.py constants (Section 23.15). Do not invent.
COMB, SOA, NWIN, GUARD, IDLE_K, WAKE = 0.35, 0.65, 32, 1.15, 0.5, 0.95
OPT_IN_FRAC = 10 ** (-0.7) * 0.15  # same as gating.py


def save_frac(a, traffic):
    if traffic == "iid":
        I = 0.0
        duty = 1 - (1 - a) ** NWIN
    else:
        I = IDLE_K * (1 - a) * WAKE
        duty = min(1.0, GUARD * a / (1 - I)) if I < 1 else 0
    laser_kept = (1 - I) * (COMB + SOA * duty)
    light_kept = (1 - I) * duty
    return 1 - laser_kept, 1 - light_kept


# Cited hook-ups. AC classes use NEC continuous 80%. Laptop DC/PD is compared
# to per_pkg_wall_kW (no 0.88 AC facility chain): the adapter/PD budget is the
# power the box may draw at that input.
BUDGETS = [
    dict(kW=1.44, kind="ac_circuit", hook="home_office_120v",
         label="120 V 15 A home/office outlet, continuous 80% (NEMA 5-15)",
         cite="NEC (NFPA 70) 210.19(A) and 210.20(A): continuous load ≤ 80% of the circuit rating. 15 A × 120 V × 0.80 = 1.44 kW. Ordinary US home/office receptacle."),
    dict(kW=1.92, kind="ac_circuit", hook="home_office_120v",
         label="120 V 20 A home/office outlet, continuous 80% (NEMA 5-20)",
         cite="NEC 210.19(A) / 210.20(A). 20 A × 120 V × 0.80 = 1.92 kW. A 20 A US home/office circuit (not every room has one)."),
    dict(kW=1.50, kind="vendor_psu", hook="deskside_psu",
         label="Dell Precision 7960 Platinum PSU 1500 W at 108–180 VAC",
         cite="Dell Precision 7960 Tower Setup and Specifications: 1500 W at 108–180 VAC / 2200 W at 181–240 VAC, 80 PLUS Platinum."),
    dict(kW=1.80, kind="vendor_psu", hook="deskside_psu",
         label="Dell PowerEdge XR5610 / XR8000r 1800 W high-line PSU",
         cite="Dell XR5610 spec sheet / XR8000r PSU table: 1800 W mixed-mode at 200–240 VAC. A 120 V 15 A circuit's continuous limit is 1.44 kW, so this rating is not available on that circuit."),
    dict(kW=2.20, kind="vendor_psu", hook="deskside_psu",
         label="Dell Precision 7960 Platinum PSU 2200 W at 181–240 VAC",
         cite="Dell Precision 7960 Setup and Specifications: 2200 W at 181–240 VAC. 240 V side, not a 120 V receptacle."),
    dict(kW=2.25, kind="vendor_psu", hook="deskside_psu",
         label="HP Z8 Fury G5 dual-PSU aggregate 2250 W",
         cite="HP Z8 Fury G5 QuickSpecs: dual 1125 W @110 V or 1450 W @200 V, 2250 W aggregate (two cords)."),
    dict(kW=2.88, kind="ac_circuit", hook="240v_circuit",
         label="240 V 15 A, continuous 80% (or two 120 V 15 A circuits)",
         cite="NEC 210.19(A) / 210.20(A). 15 A × 240 V × 0.80 = 2.88 kW."),
    dict(kW=3.84, kind="ac_circuit", hook="240v_circuit",
         label="240 V 20 A, continuous 80% (or two 120 V 20 A circuits)",
         cite="NEC 210.19(A) / 210.20(A). 20 A × 240 V × 0.80 = 3.84 kW."),
    dict(kW=5.76, kind="ac_circuit", hook="dryer_240v",
         label="240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class)",
         cite="NEC 210.19(A) / 210.20(A). 30 A × 240 V × 0.80 = 5.76 kW. Typical US electric-dryer receptacle class (NEMA 14-30 or 10-30). Circuit limit only: no deskside PSU at this rating is in the cited vendor list (top cited 2.20–2.25 kW)."),
    dict(kW=0.100, kind="usb_pd", hook="laptop_usb",
         label="USB Power Delivery SPR, 100 W (20 V × 5 A)",
         cite="USB-IF, USB Power Delivery Specification Rev. 3.0 / 3.1 Standard Power Range: maximum 20 V × 5 A = 100 W. Common USB-C laptop cap below EPR."),
    dict(kW=0.150, kind="barrel_or_adapter", hook="laptop_barrel",
         label="150 W laptop adapter cap (already used in §22.6)",
         cite="Existing model cap for the laptop / small-device screen in FRESH-SIM-REPORT §22.6 / PRODUCT-LADDER (150 W). Used here as the already-modelled barrel-jack / brick class. No new barrel-jack wattage is invented; OEM nameplates vary."),
    dict(kW=0.240, kind="usb_pd", hook="laptop_usb",
         label="USB Power Delivery 3.1 EPR, 240 W max (48 V × 5 A)",
         cite="USB-IF, USB Power Delivery Specification Revision 3.1, Extended Power Range: 28 V / 36 V / 48 V at 5 A, maximum 48 V × 5 A = 240 W. USB-C is the PD connector; a barrel DC jack is a separate OEM path, also screened at the 150 W cap above."),
    dict(kW=0.300, kind="adapter_cap", hook="laptop_or_small",
         label="300 W small-device cap already used in the quoted 24.0 TB/s device",
         cite="Existing 300 W cap for the quoted 24.0 TB/s / 301 W small device (PRODUCT-LADDER / §18.2 / §22.6). Not a new rating."),
]

CUTDOWNS = [
    dict(name="Edge card (GPU 350 W, 4 towers, 1.2 kW cap)",
         tbs=27.6, pkg_kW=1.12, source="§22.6 merged, square and 4:1 same",
         quoted=False, cost_idx=None),
    dict(name="Workstation / budget cut-down (GPU 600 W, 4 towers, 2 kW cap)",
         tbs=46.1, pkg_kW=1.89, source="§22.6 merged, square and 4:1 same",
         quoted=False, cost_idx=None),
    dict(name="2-tower partial, square (Gen-1 GPU, no cap)",
         tbs=25.3, pkg_kW=1.71, source="§22.6 merged, square",
         quoted=False, cost_idx=None),
    dict(name="2-tower partial, 4:1 rect (Gen-1 GPU, no cap)",
         tbs=27.6, pkg_kW=1.78, source="§22.6 merged, 4:1 rect",
         quoted=False, cost_idx=None),
    dict(name="Gen-2-near half package (6 towers, 2.5 kW cap)",
         tbs=163.2, pkg_kW=2.49, source="§22.6 merged (shapes job had 153.6 TB/s; +6 % small-cell RNG path)",
         quoted=False, cost_idx=None),
    dict(name="Small device, 150 W cap, Gen-2-near memory (quoted, not rerun)",
         tbs=9.6, pkg_kW=0.143, source="parallel-shapes-gen3, seed 3203; quoted in §22.6, not rerun in the merged model",
         quoted=True, cost_idx=None),
    dict(name="Small device, 300 W cap, Gen-2-near memory (quoted, not rerun)",
         tbs=24.0, pkg_kW=0.301, source="shapes job; quoted in the ladder / §18.2, not rerun",
         quoted=True, cost_idx=None),
    dict(name="Laptop on today's Gen-1 memory, 150 W cap",
         tbs=None, pkg_kW=None, source="§22.6: does not fit 150 W; needs a smaller-tower design below claim D1's 2,048-bit floor (G2, flagged)",
         quoted=False, cost_idx=None, infeasible=True),
]


def is_dc_budget(b):
    return b["kind"] in ("usb_pd", "barrel_or_adapter", "adapter_cap")


def signal_of(lev):
    # SIGNAL lives in base_v6 (work tree), not in cmp_rack_x.
    for name in ("work-merged", "work-rngfix"):
        if name in Gmod["WORKS"]:
            return Gmod["WORKS"][name][0]["SIGNAL"][lev["signal"]]
    raise KeyError("SIGNAL")

def pkgs_that_fit(per_pkg, budget, lev, ac=True):
    """Number of packages that fit. AC: floor(budget * chain * feed / per_pkg).
    DC/PD: floor(budget / per_pkg) — the cited adapter/PD rating is the draw cap;
    the 0.88 AC facility chain is not applied."""
    sg = signal_of(lev)
    if per_pkg <= 0:
        return 0
    if ac:
        avail = budget * CHAIN_AC * sg["feed"]
    else:
        avail = budget
    return max(0, math.floor(avail / per_pkg + 1e-12))


def min_budget_1pkg(per_pkg, lev, ac=True):
    sg = signal_of(lev)
    if ac:
        return per_pkg / (CHAIN_AC * sg["feed"])
    return per_pkg


def vented_x(tbs_derated, budget_kW):
    if budget_kW <= 0 or tbs_derated <= 0:
        return 0.0, 0.0, 0.0
    rk = tbs_derated / budget_kW
    rk_r = round(rk, 1)
    # vents applied by version at call site if needed; this is raw derated TB/s per kW
    return rk, rk_r, round(rk / VR, 1)


def vented_x_ver(tbs_derated, budget_kW, version):
    if budget_kW <= 0 or tbs_derated <= 0:
        return dict(tbs_per_kW=0.0, tbs_per_kW_vent=0.0, x_NVL72_vent=0.0)
    rk = tbs_derated / budget_kW
    vd = VENT.get(version, ("", 0.0))[1]
    vent = rk / (1 - vd) if vd else rk
    return dict(
        tbs_per_kW=round(rk, 1),
        tbs_per_kW_vent=round(vent, 1),
        x_NVL72_vent=round(vent / VR, 1),
    )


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


def components(G, cellr, lev, line):
    """Exact rack_line terms plus a ranked list at per_pkg (pre-chain) watts."""
    b = G["board"](cellr, line)
    x = cellr["v6"][line]
    sg = G["SIGNAL"][lev["signal"]]
    h = cellr["horizon"]
    kind = "design_gated" if lev["links"] == "fibre_gated" else "cpo_always_on"
    netk = b["net"][kind]["net_TBs"] * 8e12 * G["net_pJ_useful"](kind, h, sg["u"]) * 1e-12 / 1000
    pdn = G["pdn_eff"]("v6_800V_baseIVR" if lev["base_ivr"] else "std_54V")
    laser = b["laser_shelf_kW"] * G["LIGHT_F"][lev["light"]] * sg["laser"]
    cpu = CPU_KW  # T1/T2 default 1 cpu / 1 pkg
    core = (b["pkg_kW"] + netk * 0.5) / pdn + netk * 0.5 + laser + cpu
    overhead = (1 + sg["pump"]) * sg["store_loss"]
    per_pkg = core * overhead
    # contributions at per_pkg (include overhead)
    pkg_pdn = (b["pkg_kW"] / pdn) * overhead
    net_pdn = ((netk * 0.5) / pdn) * overhead
    net_dir = (netk * 0.5) * overhead
    laser_w = laser * overhead
    cpu_w = cpu * overhead
    pdn_loss = (b["pkg_kW"] + netk * 0.5) * (1 / pdn - 1) * overhead
    # package internals (kW, before PDN), from stored cell fields
    gpu = cellr.get("gpu_W", 0) / 1000.0
    ep = x.get("endpoint_W", 0) / 1000.0
    base_laser = x.get("base_laser_kW", 0.0)
    pkg_only = x["pkg_kW"]  # ev package (GPU + towers + on-pkg laser)
    towers_and_onpkg_laser = pkg_only - gpu
    ranked = [
        dict(name="package through PDN (GPU + towers + on-package laser + base endpoints, incl. PDN loss and pump/store overhead)",
             kW=round(pkg_pdn, 4), share=round(pkg_pdn / per_pkg, 4) if per_pkg else 0),
        dict(name="scale-up / board network (half through PDN, half direct)",
             kW=round(net_pdn + net_dir, 4), share=round((net_pdn + net_dir) / per_pkg, 4) if per_pkg else 0),
        dict(name="off-package / shelf+tray laser term (laser_shelf × light factor × signal)",
             kW=round(laser_w, 4), share=round(laser_w / per_pkg, 4) if per_pkg else 0),
        dict(name="tray CPU (default 0.3 kW when the tier is not in TRAY)",
             kW=round(cpu_w, 4), share=round(cpu_w / per_pkg, 4) if per_pkg else 0),
    ]
    ranked.sort(key=lambda r: -r["kW"])
    internals = [
        dict(name="GPU (tier class, after already-applied GPU-loop savings SV)",
             kW=round(gpu, 4), note=f"cell gpu_W={cellr.get('gpu_W')} W; T2 raw class is 600 W, T1 is 130 W (gpu_v5 TIERS)"),
        dict(name="towers (DRAM in-stack + TX) + on-package tower lasers (pkg_kW − GPU)",
             kW=round(towers_and_onpkg_laser, 4), note="split of in-stack / TX / on-package laser is in ev_split when reconstruct matches"),
        dict(name="base endpoints + hub (endpoint_W)",
             kW=round(ep, 4), note="added in pkg_kW_with_base"),
        dict(name="base-hop laser (already 50% bursty-gated in the stored cell)",
             kW=round(base_laser, 4), note="stored base_laser_kW includes (1 − gm50)"),
    ]
    internals.sort(key=lambda r: -r["kW"])
    return dict(
        per_pkg_wall_kW=round(per_pkg, 4),
        min_enclosure_ac_kW=round(min_budget_1pkg(per_pkg, lev, True), 4),
        min_budget_dc_kW=round(min_budget_1pkg(per_pkg, lev, False), 4),
        pkg_kW_with_base=b["pkg_kW"],
        ev_pkg_kW=x["pkg_kW"],
        ev_wall_kW=x["wall_kW"],
        laser_shelf_kW=b["laser_shelf_kW"],
        light_factor=G["LIGHT_F"][lev["light"]],
        signal_laser=sg["laser"],
        laser_after_light_signal_kW=round(laser, 4),
        net_kind=kind,
        net_TBs=b["net"][kind]["net_TBs"],
        net_kW=round(netk, 4),
        pdn=round(pdn, 4),
        pdn_loss_kW=round(pdn_loss, 4),
        cpu_kW=round(cpu_w, 4),
        pump_store_overhead=round(overhead, 4),
        delivered_TBs=x["delivered_TBs"],
        bits=x.get("bits"),
        n_towers=x.get("n"),
        gpu_kW=round(gpu, 4),
        endpoint_kW=round(ep, 4),
        base_laser_kW=base_laser,
        ranked_wall=ranked,
        package_internals=internals,
    )


def ev_split(G, cellr, line, gen, lv, tier):
    """Split laser / in-stack / TX by calling ev at the stored bit width.
    Do not use family/best_w: the stored cell may have been cap-refitted to a
    lower width. Match is stored pkg_kW vs ev pkg_W (0.02 kW, rounding)."""
    g = G["g"]
    extra = {k: cellr["v6_knobs"][k] for k in ("inlet", "margin", "around", "topP", "shape") if k in cellr["v6_knobs"]}
    if cellr["v6_knobs"].get("intercept") is not None:
        extra["intercept"] = cellr["v6_knobs"]["intercept"]
    elif extra.get("topP") and (cellr.get("horizon") == "today" or (gen, lv) == ("Gen-2", "Value")):
        extra["intercept"] = 6.0
    try:
        K, f, gW, cap = G["run"](gen, lv, tier, extra)
    except Exception as e:
        return dict(ok=False, error=str(e))
    x = cellr["v6"][line]
    # Force the stored GPU watts and evaluate at the stored width.
    g["GPU"][gen] = cellr.get("gpu_W", gW)
    g["GPU_FLUX"][gen] = cellr.get("gpu_W", gW) / 1600
    g["_C"].clear
    if cellr["v6_knobs"].get("shape"):
        K = dict(K, shape=cellr["v6_knobs"]["shape"])
    try:
        ev = g["ev"](line, x["bits"], gen, K)
    except Exception as e:
        return dict(ok=False, error=f"ev: {e}")
    stored_pkg = x["pkg_kW"]
    ev_pkg = ev["pkg_W"] / 1000
    match = abs(ev_pkg - stored_pkg) <= 0.05  # stored pkg_kW is 2-decimal; Gen-2 T2 C/M ev at the same bits is within 0.04 kW
    gpu = cellr.get("gpu_W", gW)
    n = ev["n"]
    P = ev["instack"]  # watts per tower
    onL = 0 if K.get("ext_laser") else ev["laser_W"]
    tx_n = ((ev["pkg_W"] - gpu - onL) / n - P) if n else 0
    return dict(
        ok=True, match=match,
        gpu_W=round(gpu, 1), cap_kW=cap, ext_laser=bool(K.get("ext_laser")),
        bits=ev["bits"], stored_bits=x["bits"], n=n, rate=ev["rate"],
        instack_W_per_tower=round(P, 2),
        tx_W_per_tower=round(tx_n, 2),
        instack_W_pkg=round(P * n, 2),
        tx_W_pkg=round(tx_n * n, 2),
        laser_W=ev["laser_W"],
        on_pkg_laser_W=round(onL, 1),
        ev_pkg_kW=round(ev_pkg, 4),
        ev_wall_kW=round(ev["wall_W"] / 1000, 4),
        stored_pkg_kW=stored_pkg,
        stored_wall_kW=x["wall_kW"],
        knobs_used={k: K.get(k) for k in ("wpe", "lam", "ext_laser", "around", "topP", "inlet", "margin", "shape", "loss_cut", "cool")},
    )


def apply_gating_to_cell(cellr, line, split, a, traffic, gm50):
    """Return a shallow-copied cell with package laser gated at activity a.
    Only used when ev_split matches stored watts. Base-hop laser is reset from
    the stored 50% bursty factor to the same activity."""
    sl, sh = save_frac(a, traffic)
    dL = split["laser_W"] * sl
    dS = split["laser_W"] * OPT_IN_FRAC * sh
    c = copy.deepcopy(cellr)
    x = c["v6"][line]
    x["pkg_kW"] = round((x["pkg_kW"] * 1000 - dL - dS) / 1000, 4)
    x["wall_kW"] = round((x["wall_kW"] * 1000 - dL - dS) / 1000, 4)
    # base_laser stored with (1-gm50); restore then apply sl
    stored_bl = x.get("base_laser_kW", 0.0) or 0.0
    ungated_bl = stored_bl / (1 - gm50) if gm50 < 1 else stored_bl
    x["base_laser_kW"] = round(ungated_bl * (1 - sl), 4)
    ep = x.get("endpoint_W", 0) / 1000.0
    x["pkg_kW_with_base"] = round(x["pkg_kW"] + ep, 4)
    return c, dict(save_frac_laser=round(sl, 4), save_frac_light=round(sh, 4),
                   dL_W=round(dL, 2), dS_W=round(dS, 2))


def rack_metrics(G, cellr, tier, lev, line, version, budget=None, ac=True):
    r = Gmod["rack_line"](G, cellr, tier, lev, line)
    # rack_line floors into G["RACK_KW"][tier]; we re-floor into the cited budget
    per = r["per_pkg_wall_kW"]
    tbs = r["delivered_TBs"]
    n = pkgs_that_fit(per, budget, lev, ac) if budget is not None else None
    tbs_d = tbs * DERATE
    out = dict(
        delivered_TBs=tbs,
        tbs_derated=round(tbs_d, 1),
        per_pkg_wall_kW=per,
        min_enclosure_ac_kW=round(min_budget_1pkg(per, lev, True), 2),
        min_budget_dc_kW=round(min_budget_1pkg(per, lev, False), 2),
        pkg_kW=r["pkg_kW"],
    )
    if budget is not None:
        box_tbs = (n or 0) * tbs_d
        vx = vented_x_ver(box_tbs, budget, version) if n else vented_x_ver(0, budget, version)
        out.update(pkgs=n, box_TBs_derated=round(box_tbs, 1), **vx)
    return out


def pkg_cost_index(fill_line, tbs):
    """Existing cost_idx is cost per TB/s. Package index = cost_idx × TB/s.
    usd is not filled for T1/T2 in cost_supply_v6 (that file prices T3/T4 racks only)."""
    cidx = fill_line.get("cost_idx") if fill_line else None
    if cidx is None or tbs is None:
        return None, cidx, fill_line.get("usd") if fill_line else None, fill_line.get("yield_pct") if fill_line else None
    return round(cidx * tbs, 3), cidx, fill_line.get("usd"), fill_line.get("yield_pct")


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
    led_path = H / "results" / "led_screen.json"
    led_existing = json.loads(led_path.read_text) if led_path.exists else {}
    gm50 = None

    packages = []
    for row in cf["rows"]:
        if "T1 " not in row["cell"] and "T2 " not in row["cell"]:
            continue
        got = get_build(row, spreads)
        if not got:
            print("MISS build", row.get("key"))
            continue
        ck, work, build = got
        parts = build.split("/")
        base, tp, latch, light, links, sigs = parts
        sig = int(sigs.replace("L", ""))
        Gw, _, W = Gmod["WORKS"][work]
        if gm50 is None:
            gm50 = Gw["gm50"]
        rel = Gmod["ALIAS"].get((base, tp, latch), f"variants/c__{base}__{tp}__{latch}")
        cells = Gmod["load_cells"](work, rel)
        if ck not in cells:
            print("MISS cell", ck, rel)
            continue
        c = cells[ck]
        tier = ck.split("|")[-1]
        lv = ck.split("|")[1]  # Value / Middle / Best (product line in cell, here Value)
        gen = row["gen"]
        ver = row["version"]
        packages.append(dict(
            key=row["key"], gen=gen, version=ver, cell=ck, tier=tier, lv=lv,
            work=work, build=build, fill=row,
            base=base, tp=tp, latch=latch, light=light, links=links, sig=sig,
            c=c, Gw=Gw,
        ))
    print("packages", len(packages), "gm50", gm50, flush=True)

    # --- baseline breakdowns and ev splits (T2 focus, T1 too) ---
    breakdowns = []
    ev_cache = {}  # (work, rel-ish, ck, line) 
    for p in packages:
        lev0 = dict(v800=False, base_ivr=True, links=p["links"], light=p["light"], signal=p["sig"])
        rec = dict(key=p["key"], gen=p["gen"], version=p["version"], cell=p["cell"],
                   tier=p["tier"], build=p["build"], work=p["work"],
                   baseline_lev=dict(links=p["links"], light=p["light"], signal=p["sig"]),
                   lines={})
        # ev split once per package (family is C/M/P together)
        split_ok = None
        for line in ("C", "M", "P"):
            evs = ev_split(p["Gw"], p["c"], line, p["gen"], p["lv"], p["tier"])
            if split_ok is None:
                split_ok = evs
            comp = components(p["Gw"], p["c"], lev0, line)
            fl = p["fill"][line]
            pcost, cidx, usd, yld = pkg_cost_index(fl, fl.get("TBs"))
            rec["lines"][line] = dict(
                fill_TBs=fl.get("TBs"), fill_kW=fl.get("kW"),
                cost_idx=cidx, package_cost_index=pcost, usd=usd, yield_pct=yld,
                months=fl.get("months"),
                ev_split=evs if evs.get("match") or line == "P" else dict(ok=evs.get("ok"), match=evs.get("match"), laser_W=evs.get("laser_W"), ev_pkg_kW=evs.get("ev_pkg_kW"), stored_pkg_kW=evs.get("stored_pkg_kW")),
                **comp,
            )
        rec["ev_split_pkg"] = split_ok
        breakdowns.append(rec)
        print(f"BD {p['key']} P wall {rec['lines']['P']['per_pkg_wall_kW']} minAC {rec['lines']['P']['min_enclosure_ac_kW']} laserW {split_ok.get('laser_W')} match {split_ok.get('match')}", flush=True)

    # --- the power-cut cases (singly and combined), then fits ---
    # Activity cases already modelled in 23.15
    GATE_CASES = [
        dict(id="gate_10_bursty", a=0.10, traffic="bursty", label="latch-gated lasers, 10% bursty activity (23.15)"),
        dict(id="gate_25_bursty", a=0.25, traffic="bursty", label="latch-gated lasers, 25% bursty activity (23.15)"),
        dict(id="gate_50_bursty", a=0.50, traffic="bursty", label="latch-gated lasers, 50% bursty activity (23.15; gm50 already on base-hop)"),
        dict(id="gate_100_bursty", a=1.00, traffic="bursty", label="latch-gated lasers, 100% bursty activity (no laser-off idle)"),
        dict(id="gate_10_iid", a=0.10, traffic="iid", label="latch-gated lasers, 10% random (iid) traffic (23.15)"),
        dict(id="gate_50_iid", a=0.50, traffic="iid", label="latch-gated lasers, 50% random (iid) traffic (23.15)"),
    ]
    # Rack-level the / already-chosen versions (no new knobs)
    LEV_CASES = [
        dict(id="as_built", label="as-built light/links/signal from the spread",
             patch={}, the=True, note="baseline"),
        dict(id="his_preferred_versions",
             label="apply the 16 Nov 5:28 preferred versions (tray+backup, fibre_gated, L3)",
             patch=dict(light="tray+backup", links="fibre_gated", signal=3),
             the=True, note=HIS_CHOSEN_VERSIONS["cite"]),
        dict(id="fibre_gated_only",
             label="fibre_gated / design_gated links only (the TwinPath+HoldGate gating on the board links)",
             patch=dict(links="fibre_gated"), the=True, note="13 Nov gating / base-v6 design_gated"),
    ]

    cut_rows = []
    # Precompute ev splits per package for gating
    for p in packages:
        lev_base = dict(v800=False, base_ivr=True, links=p["links"], light=p["light"], signal=p["sig"])
        splits = {}
        for line in ("C", "M", "P"):
            splits[line] = ev_split(p["Gw"], p["c"], line, p["gen"], p["lv"], p["tier"])
        for lc in LEV_CASES:
            lev = dict(lev_base)
            lev.update(lc["patch"])
            for line in ("C", "M", "P"):
                m = rack_metrics(p["Gw"], p["c"], p["tier"], lev, line, p["version"])
                fl = p["fill"][line]
                pcost, cidx, usd, yld = pkg_cost_index(fl, fl.get("TBs"))
                fits = {}
                for bgt in BUDGETS:
                    ac = not is_dc_budget(bgt)
                    rm = rack_metrics(p["Gw"], p["c"], p["tier"], lev, line, p["version"], bgt["kW"], ac)
                    fits[str(bgt["kW"])] = dict(pkgs=rm["pkgs"], box_TBs_derated=rm["box_TBs_derated"],
                                                x_NVL72_vent=rm["x_NVL72_vent"], tbs_per_kW_vent=rm["tbs_per_kW_vent"],
                                                ac=ac)
                cut_rows.append(dict(
                    kind="lev", case=lc["id"], case_label=lc["label"], his_result=lc["the"],
                    gate=None,
                    key=p["key"], gen=p["gen"], version=p["version"], cell=p["cell"],
                    tier=p["tier"], line=line, build=p["build"],
                    light=lev["light"], links=lev["links"], signal=lev["signal"],
                    per_pkg_wall_kW=m["per_pkg_wall_kW"],
                    min_enclosure_ac_kW=m["min_enclosure_ac_kW"],
                    min_budget_dc_kW=m["min_budget_dc_kW"],
                    delivered_TBs=m["delivered_TBs"], tbs_derated=m["tbs_derated"],
                    package_cost_index=pcost, cost_idx=cidx, yield_pct=yld, usd=usd,
                    fits=fits,
                ))
            # combined: preferred versions + each gating case (only if ev matches)
            for gc in GATE_CASES:
                for line in ("C", "M", "P"):
                    sp = splits[line]
                    if not (sp.get("ok") and sp.get("match") and sp.get("laser_W") is not None):
                        cut_rows.append(dict(
                            kind="gate+lev", case=f"{lc['id']}+{gc['id']}", case_label=f"{lc['label']} + {gc['label']}",
                            his_result=True, gate=gc, key=p["key"], gen=p["gen"], version=p["version"],
                            cell=p["cell"], tier=p["tier"], line=line,
                            status="skipped_ev_mismatch", ev_split=dict(ok=sp.get("ok"), match=sp.get("match"), error=sp.get("error")),
                        ))
                        continue
                    c2, ginfo = apply_gating_to_cell(p["c"], line, sp, gc["a"], gc["traffic"], gm50)
                    # other lines left as stored; rack_line only reads this line
                    m = rack_metrics(p["Gw"], c2, p["tier"], lev, line, p["version"])
                    fl = p["fill"][line]
                    pcost, cidx, usd, yld = pkg_cost_index(fl, fl.get("TBs"))
                    fits = {}
                    for bgt in BUDGETS:
                        ac = not is_dc_budget(bgt)
                        rm = rack_metrics(p["Gw"], c2, p["tier"], lev, line, p["version"], bgt["kW"], ac)
                        fits[str(bgt["kW"])] = dict(pkgs=rm["pkgs"], box_TBs_derated=rm["box_TBs_derated"],
                                                    x_NVL72_vent=rm["x_NVL72_vent"], tbs_per_kW_vent=rm["tbs_per_kW_vent"],
                                                    ac=ac)
                    cut_rows.append(dict(
                        kind="gate+lev", case=f"{lc['id']}+{gc['id']}",
                        case_label=f"{lc['label']} + {gc['label']}",
                        his_result=True, gate=dict(gc, **ginfo),
                        key=p["key"], gen=p["gen"], version=p["version"], cell=p["cell"],
                        tier=p["tier"], line=line, build=p["build"],
                        light=lev["light"], links=lev["links"], signal=lev["signal"],
                        per_pkg_wall_kW=m["per_pkg_wall_kW"],
                        min_enclosure_ac_kW=m["min_enclosure_ac_kW"],
                        min_budget_dc_kW=m["min_budget_dc_kW"],
                        delivered_TBs=m["delivered_TBs"], tbs_derated=m["tbs_derated"],
                        package_cost_index=pcost, cost_idx=cidx, yield_pct=yld, usd=usd,
                        fits=fits,
                    ))

    print("cut_rows", len(cut_rows), flush=True)

    # LED: existing uncapped screen only (already on file). A T2-capped family
    # rerun is attempted below for Gen-1/Gen-2 Value T2 Best knobs; failures recorded.
    led_t2 = []
    try:
        # Use Best T2 package knobs (work-merged or as present)
        t2p = next((p for p in packages if p["gen"] == "Gen-2" and p["version"] == "Best-in-slot" and p["tier"] == "T2 Workstation"), None)
        t1p = next((p for p in packages if p["gen"] == "Gen-1" and p["version"] == "Best-in-slot" and p["tier"] == "T2 Workstation"), None)
        for p0, tag in ((t1p, "Gen-1 Best T2 knobs"), (t2p, "Gen-2 Best T2 knobs")):
            if not p0:
                continue
            G = p0["Gw"]
            g = G["g"]
            extra = {k: p0["c"]["v6_knobs"][k] for k in ("inlet", "margin", "around", "topP", "shape") if k in p0["c"]["v6_knobs"]}
            if p0["c"]["v6_knobs"].get("intercept") is not None:
                extra["intercept"] = p0["c"]["v6_knobs"]["intercept"]
            elif extra.get("topP") and (p0["c"].get("horizon") == "today" or (p0["gen"], p0["lv"]) == ("Gen-2", "Value")):
                extra["intercept"] = 6.0
            K0, f0, gW, cap = G["run"](p0["gen"], p0["lv"], p0["tier"], extra)
            cap_W = None if cap is None else cap * 1000
            laser_fam = {t: dict(TBs=round(f0[t]["n"] * f0[t]["TBs"], 1), pkg_kW=round(f0[t]["pkg_W"] / 1000, 2),
                                 wall_kW=round(f0[t]["wall_W"] / 1000, 2), laser_W=f0[t]["laser_W"], bits=f0[t]["bits"])
                         for t in "CMP"} if f0 else None
            for nm, ch in (
                ("LED 8 colours, 5 % coupling", dict(lam=8, wpe=0.05, ext_laser=False)),
                ("LED 4 colours, 2 % coupling", dict(lam=4, wpe=0.02, ext_laser=False)),
            ):
                K = dict(K0, **ch)
                g["_C"].clear
                f = g["family"](p0["gen"], K, cap_W)
                if not f:
                    led_t2.append(dict(tag=tag, led=nm, feasible=False, cap_kW=cap, note="family returned None at this T2 cap with LED knobs"))
                    print("LED no-fit", tag, nm, flush=True)
                    continue
                fam = {t: dict(TBs=round(f[t]["n"] * f[t]["TBs"], 1), pkg_kW=round(f[t]["pkg_W"] / 1000, 2),
                               wall_kW=round(f[t]["wall_W"] / 1000, 2), laser_W=f[t]["laser_W"], bits=f[t]["bits"])
                       for t in "CMP"}
                led_t2.append(dict(tag=tag, led=nm, feasible=True, cap_kW=cap, laser_design=laser_fam, led_family=fam,
                                   note="Package-level family only (same knobs as led_screen.py, plus this cell's T2 cap). Board/rack wall not re-fitted; endpoints not re-added."))
                print("LED", tag, nm, fam["P"], flush=True)
    except Exception as e:
        led_t2.append(dict(error=str(e), feasible=False))
        print("LED attempt error", e, flush=True)

    # --- Three chip-count variants per outlet class and C/M/P (project 3:24) ---
    # Candidates: wall-modelled commercial T1/T2 rows (as-built and best the combined
    # case that still keeps TB/s). Cut-downs listed separately (package kW only).
    # Goals: (1) max derated box TB/s, (2) lowest package_cost_index among n>=1,
    # (3) several small swappable chips: maximize n among T1 (smallest wall-modelled
    # commercial package), requiring n>=2; if none, say so.
    VARIANT_HOOKS = [b for b in BUDGETS if b["hook"] in (
        "home_office_120v", "dryer_240v", "laptop_usb", "laptop_barrel", "laptop_or_small"
    ) or b["kW"] in (2.20, 2.25, 2.88, 3.84)]

    def row_ok(r):
        return r.get("per_pkg_wall_kW") is not None and "fits" in r

    # Preferred the combined case for variant candidates: as_built + 10% bursty
    # is a modelled activity, not a chosen workload; also include as_built and
    # his_preferred_versions without extra gating, and 50% bursty.
    VARIANT_CASES = {
        "as_built",
        "his_preferred_versions",
        "as_built+gate_10_bursty",
        "as_built+gate_50_bursty",
        "his_preferred_versions+gate_10_bursty",
        "his_preferred_versions+gate_50_bursty",
    }

    variants = []
    for bgt in VARIANT_HOOKS:
        bk = str(bgt["kW"])
        ac = not is_dc_budget(bgt)
        for line in ("C", "M", "P"):
            cands = []
            for r in cut_rows:
                if r.get("line") != line or not row_ok(r):
                    continue
                if r["case"] not in VARIANT_CASES:
                    continue
                fit = r["fits"].get(bk)
                if not fit or fit["pkgs"] < 1:
                    continue
                n = fit["pkgs"]
                # cost scales with n; TB/s is the package headline (fill / delivered)
                cost = None if r.get("package_cost_index") is None else round(r["package_cost_index"] * n, 3)
                cands.append(dict(
                    n=n,
                    package=r["key"],
                    gen=r["gen"], version=r["version"], tier=r["tier"],
                    case=r["case"], case_label=r.get("case_label"),
                    delivered_TBs=r["delivered_TBs"],
                    box_TBs_derated=fit["box_TBs_derated"],
                    x_NVL72_vent=fit["x_NVL72_vent"],
                    per_pkg_wall_kW=r["per_pkg_wall_kW"],
                    package_cost_index_1=r.get("package_cost_index"),
                    box_cost_index=cost,
                    yield_pct=r.get("yield_pct"),
                    cost_idx=r.get("cost_idx"),
                    usd=r.get("usd"),
                    wall_modelled=True,
                ))
            # (1) max speed
            v1 = max(cands, key=lambda x: (x["box_TBs_derated"], -x["n"])) if cands else None
            # (2) lowest price among those with a cost index
            priced = [x for x in cands if x["box_cost_index"] is not None]
            v2 = min(priced, key=lambda x: (x["box_cost_index"], -x["box_TBs_derated"])) if priced else None
            # (3) several small: T1 only, n>=2, then max n, then max box TB/s
            small = [x for x in cands if x["tier"] == "T1 Edge" and x["n"] >= 2]
            if small:
                maxn = max(x["n"] for x in small)
                at = [x for x in small if x["n"] == maxn]
                v3 = max(at, key=lambda x: x["box_TBs_derated"])
                v3_note = "Several T1 Edge packages in the box (smallest wall-modelled commercial package). Spare = one T1 module at that module's package cost index. Hot-swap is not modelled."
            else:
                t1s = [x for x in cands if x["tier"] == "T1 Edge"]
                v3 = max(t1s, key=lambda x: x["n"]) if t1s else None
                v3_note = ("No wall-modelled option fits two or more T1 packages in this class. "
                           "Shown is the best T1 fit (n<2) if any. Cut-downs / quoted small devices are package-kW only and are listed separately.")
            variants.append(dict(
                budget_kW=bgt["kW"], hook=bgt["hook"], label=bgt["label"], line=line,
                n_candidates=len(cands),
                max_speed=v1, lowest_price=v2, several_small=v3, several_small_note=v3_note,
            ))

    # Cut-down package-only fits (caveat)
    cutdown_fits = []
    for cd in CUTDOWNS:
        rec = dict(cd)
        rec["fits"] = {}
        if cd.get("infeasible") or cd.get("pkg_kW") is None:
            rec["fits_note"] = cd.get("source")
            cutdown_fits.append(rec)
            continue
        for bgt in BUDGETS:
            # package-kW only, no PDN/chain — optimistic, not a wall proof
            n = max(0, math.floor(bgt["kW"] / cd["pkg_kW"] + 1e-12))
            rec["fits"][str(bgt["kW"])] = dict(pkgs=n, box_TBs=None if not n or cd["tbs"] is None else round(n * cd["tbs"], 1),
                                               screen="package_kW_only")
        cutdown_fits.append(rec)

    out = dict(
        title="T2/T1 power-cut and hook-up screen",
        times=["3:15 AM", "3:21 AM", ", 17 Nov 2026"],
        attribution="the ideas: power-cut routes (laser alts + remove top-power features); hook-up classes; C then M then P; all three chip-count goals as variants. Hook-up citations, package hook-ups, and activity cases are implementation options (review), pending the selection, except where the owner already chose the class (home/office, dryer, USB/jack, all three chip goals, C/M/P order).",
        method="Same rack_line as published 16.8× / T1-T2 screen: board(cell,line), AC chain 0.88 and feed for AC outlets; DC/PD compared to per_pkg_wall_kW with no 0.88 chain. DERATE 0.97 then version vents for ×. Work-copy base_v6.py not edited. Gating uses Section 23.15 save_frac on ev laser_W only when ev reconstruct matches stored pkg_kW/bits. LED T2-capped is family only.",
        nvl72=dict(TBs=1400, kW=227, tbs_per_kW=VR),
        derate=DERATE,
        his_laser_alts=HIS_LASER_ALTS,
        his_chosen_versions=HIS_CHOSEN_VERSIONS,
        not_his_laser_alts=[
            dict(item="Tray comb laser as a new source architecture (LIGHT_F tray=0.83)",
                 reason="Decisions log (architecture additions) labelled a single comb laser and an external/off-stack source as optional implementation options, not the conception. The owner later chose shelf / tray / tray+backup as versions and preferred tray+backup (16 Nov 5:28). Applying tray+backup to a build that does not already use it is included as the already-chosen preferred version, not as a new laser-alt conception."),
            dict(item="Discrete DFB laser array, external ELSFP / off-stack laser (ext_laser=True) as a new T2 alt",
                 reason="F6 / decisions log: DFB and the earlier external-laser addition were implementation options, not the conception. T2 TIERS already set ext=False. Not applied as a 'the' result."),
            dict(item="LED 8 colours at laser-like 20% coupling",
                 reason="led_screen.py labels this optimistic (A). Kept out of the primary LED results; the 8-colour 5% and 4-colour 2% knobs are the stated LED cases."),
        ],
        questions=[
            "Which hook-up class should each product use (120 V 15 A, 120 V 20 A, dryer 240 V 30 A, USB-C PD 100 W or 240 W, 150 W barrel/adapter)? You chose these classes as the set to screen; a per-SKU pick is still open.",
            "For latch-gated lasers, which traffic/activity case should the workstation/edge be rated at? 10%/25%/50%/100% bursty and 10%/50% random are already in Section 23.15; none is chosen as the load.",
            "The GPU is typically the largest single package-internal load on T2 (600 W class, 445 W after already-applied GPU-loop savings). There is no existing no-GPU T2 product knob. Do you want a memory-only / no-GPU box, a smaller GPU class, or to keep the 600 W-class GPU? No no-GPU number is presented as a product result.",
            "The scale-up / board fabric is a modelled rack leftover (NET_RATIO). Should a workstation or edge box omit it? That is not an existing lev knob, so it was not zeroed in the results.",
            "Cut-down and quoted small-device wall power is not modelled with rack_line. Should those get a later wall-power pass before they are treated as laptop or multi-chip SKUs?",
            "T1/T2 dollars (USD) were never filled in cost_supply_v6 (that file only prices T3/T4 racks). Lowest-price variants use the existing package cost index (cost_idx × TB/s × N), not a dollar quote. Do you want a T1/T2 dollar model later?",
            "A Gen-1 laptop on today's memory still does not fit 150 W and would need a < 2,048-bit tower (audit G2, flagged, not changed).",
        ],
        gm50=gm50,
        save_frac_check={f"{int(a*100)}%|{tr}": dict(laser=round(save_frac(a, tr)[0], 4), light=round(save_frac(a, tr)[1], 4))
                         for a, tr in ((0.1, "bursty"), (0.25, "bursty"), (0.5, "bursty"), (1.0, "bursty"), (0.1, "iid"), (0.5, "iid"))},
        budgets=BUDGETS,
        breakdowns=breakdowns,
        cut_rows=cut_rows,
        led_existing=led_existing,
        led_t2_capped=led_t2,
        variants=variants,
        cutdown_fits=cutdown_fits,
        release_order="C, then M, then P for workstation and edge (project 3:21, kept). Commercial also has the lowest wall of the three lines under this method, so the order ships the easier-to-power line first. No change of order.",
    )
    dest = H / "results" / "t2_power_cut_screen.json"
    dest.write_text(json.dumps(out, indent=1, default=str))
    print("WROTE", dest, "bytes", dest.stat.st_size, "cut_rows", len(cut_rows), "variants", len(variants), flush=True)

    # VERIFY prints for headline 120 V fits
    def show(tag, pred):
        rows = [r for r in cut_rows if pred(r) and row_ok(r)]
        print("VERIFY", tag, "n", len(rows), flush=True)
        for r in rows[:8]:
            f144 = r["fits"].get("1.44", {})
            f192 = r["fits"].get("1.92", {})
            print(f"  {r['case']} {r['key']} {r['line']}: wall {r['per_pkg_wall_kW']} minAC {r['min_enclosure_ac_kW']}  "
                  f"1.44pkgs={f144.get('pkgs')} TBs={f144.get('box_TBs_derated')} x={f144.get('x_NVL72_vent')}  "
                  f"1.92pkgs={f192.get('pkgs')} TBs={f192.get('box_TBs_derated')} x={f192.get('x_NVL72_vent')}", flush=True)

    show("Gen-2 Best T2 P as_built / gated",
         lambda r: r["key"].startswith("Gen-2|Best-in-slot") and "T2" in r["cell"] and r["line"] == "P"
         and r["case"] in ("as_built", "as_built+gate_10_bursty", "his_preferred_versions+gate_10_bursty"))
    show("Gen-2 Best T1 P as_built",
         lambda r: r["key"].startswith("Gen-2|Best-in-slot") and "T1" in r["cell"] and r["line"] == "P" and r["case"] == "as_built")


if __name__ == "__main__":
    main
