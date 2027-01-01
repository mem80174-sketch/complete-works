#!/usr/bin/env python3
"""Fresh scale-extreme and later-build screen, 17 Nov 2026, .

project asked to update all sims at the new scale extremes and anywhere inputs
changed since v6. This script uses the existing work-merged models through
cmp_rack_x.py, the same way t2_small_stacks_screen.py does. Work-copy
base_v6.py and ceiling_v4.py are not edited.

Tiny end: ev() at 1 bit (single-lane / single-element model point), named
low widths, 1-tower packages, laptop hook-ups.
Huge end: ev() at 16,384 bits and around=48, plus 12- and 24-site trays,
T3/T4 rack packing, campus arithmetic on already-written PPA-4 counts,
and existing Stefan-Boltzmann radiator sizing for vacuum / orbital.
Fanless CPU package and quantum-rack use: same package numbers; the
cooling model has no air-fan term.

All outputs are labelled model results, not product SKUs. Seed 3203.
"""
from __future__ import annotations

import json, math, copy, traceback
from pathlib import Path

H = Path(__file__).resolve().parents[1]
src = (H / "sims" / "cmp_rack_x.py").read_text().split("\nif __name__")[0]
Gmod = {"__file__": str(H / "sims" / "cmp_rack_x.py"), "__name__": "cmp_rack_x"}
exec(compile(src, str(H / "sims" / "cmp_rack_x.py"), "exec"), Gmod)

DERATE = Gmod["DERATE"]
VR = 1400 / 227
CHAIN_AC = 0.88
VENT_CMP = 0.0133
CPU_WS = 0.3
SEED = 3203
SV = 0.2584
COMB, SOA, NWIN, GUARD, IDLE_K, WAKE = 0.35, 0.65, 32, 1.15, 0.5, 0.95
OPT_IN_FRAC = 10 ** (-0.7) * 0.15
SIG = 5.670e-8
ENV_RAD = 150.0  # A: same as radiator_screen.py

HOOKS_DC = [
    dict(kW=0.100, hook="usb_pd_100", label="USB PD SPR 100 W"),
    dict(kW=0.150, hook="adapter_150", label="150 W laptop adapter cap"),
    dict(kW=0.240, hook="usb_pd_240", label="USB PD 3.1 EPR 240 W"),
]
HOOKS_AC = [
    dict(kW=1.44, hook="home_15a", label="120 V 15 A (1.44 kW)"),
    dict(kW=1.92, hook="home_20a", label="120 V 20 A (1.92 kW)"),
    dict(kW=2.88, hook="v240_15a", label="240 V 15 A (2.88 kW)"),
    dict(kW=3.84, hook="v240_20a", label="240 V 20 A (3.84 kW)"),
    dict(kW=5.76, hook="dryer", label="240 V 30 A dryer (5.76 kW circuit)"),
]

GPU_CASES = [
    dict(id="gpu60_t5bA", raw=60, apply_sv=False, note="t5b assumption (A): 60 W GPU, no extra SV."),
    dict(id="gpu130_T1", raw=130, apply_sv=True, note="Existing T1 130 W class; SV applied."),
    dict(id="gpu600_T2", raw=600, apply_sv=True, note="Existing T2 600 W class; SV applied."),
]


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


def set_seed(g, seed):
    import sys
    try:
        import numpy as np
    except ImportError:
        return
    for name, m in list(sys.modules.items()):
        if name in ("redesign", "simulate") and hasattr(m, "rng"):
            m.rng = np.random.default_rng(seed)
    if "_C" in g:
        g["_C"].clear()


def q2(Tc, e=0.9, env=ENV_RAD, sides=2):
    """Existing radiator_screen.py flux, W/m2 net."""
    return sides * e * SIG * (Tc + 273.15) ** 4 - env


def main():
    print("loading work-merged ...", flush=True)
    Gmod["load_work"]("work-merged")
    Gw, _, W = Gmod["WORKS"]["work-merged"]
    g = Gw["g"]
    NET_RATIO = Gw["NET_RATIO"]
    pdn = Gw["pdn_eff"]("v6_800V_baseIVR")
    LIGHT_F = Gw["LIGHT_F"]["tray+backup"]
    sg = Gw["SIGNAL"][3]
    print("SV", Gw["SV"]["total"], "pdn", round(pdn, 4), "NET_RATIO", NET_RATIO, flush=True)

    cells = Gmod["load_cells"]("work-merged", "base_cells")

    def knobs_for(gen, around):
        key = f"{gen}|Value|T2 Workstation"
        c = cells[key]
        extra = {k: c["v6_knobs"][k] for k in ("inlet", "margin", "around", "topP", "shape") if k in c["v6_knobs"]}
        extra["around"] = around
        extra["topP"] = 0
        extra["intercept"] = None
        K, f, gW0, cap0 = Gw["run"](gen, "Value", "T2 Workstation", extra)
        K = dict(K)
        K["around"] = around
        K["topP"] = 0
        K["intercept"] = None
        if c["v6_knobs"].get("shape"):
            K["shape"] = c["v6_knobs"]["shape"]
        return K, c.get("horizon") or ("today" if gen == "Gen-1" else "near")

    def apply_gpu(gen, gc):
        gW = gc["raw"] * (1 - SV) if gc["apply_sv"] else float(gc["raw"])
        g["GPU"][gen] = gW
        g["GPU_FLUX"][gen] = gW / 1600
        g["_C"].clear()
        return gW

    def fibre_cap_TBs(horizon):
        return Gw["FIBRES"][horizon] * Gw["FIB_LAM"][horizon] * Gw["FIB_RATE"][horizon] / 8000

    def wall_of(line_rec, horizon, fabric_scale, gate_a, traffic, laptop):
        pkg_W = line_rec["pkg_W"]
        wall_W = line_rec["wall_W"]
        laser_W = line_rec["laser_W"]
        tbs = line_rec["TBs"]
        if gate_a is not None:
            sl, sh = save_frac(gate_a, traffic)
            dL = laser_W * sl
            dS = laser_W * OPT_IN_FRAC * sh
            pkg_W = pkg_W - dL - dS
            wall_W = wall_W - dL - dS
        else:
            sl = 0.0
        pkg_kW = pkg_W / 1000.0
        laser_shelf_kW = max(0.0, (wall_W - line_rec["pkg_W"]) / 1000.0) if gate_a is None else 0.0
        # After gating, on-package lasers already reduced in pkg_W; ext_laser False in these knobs.
        laser_term = (laser_shelf_kW * LIGHT_F * sg["laser"]) if laser_shelf_kW > 0 else 0.0
        want = NET_RATIO * fabric_scale * tbs
        fib = fibre_cap_TBs(horizon)
        net_TBs = min(want, fib)
        netk = net_TBs * 8e12 * Gw["net_pJ_useful"]("design_gated", horizon, sg["u"]) * 1e-12 / 1000 if net_TBs > 0 else 0.0
        cpu = 0.0 if laptop else CPU_WS
        core = (pkg_kW + netk * 0.5) / pdn + netk * 0.5 + laser_term + cpu
        per = core * (1 + sg["pump"]) * sg["store_loss"]
        return dict(per_pkg_kW=round(per, 4), pkg_kW_after=round(pkg_kW, 4),
                    net_kW=round(netk, 4), net_TBs=round(net_TBs, 2), cpu_kW=cpu, sl=round(sl, 4))

    def hook_fit(per, kW, kind):
        avail = kW if kind == "dc" else kW * CHAIN_AC * sg["feed"]
        n = max(0, math.floor(avail / per + 1e-12)) if per > 0 else 0
        return n, round(avail, 4)

    ev_rows = []
    widths = [1, 16, 64, 300, 800, 1080, 1024, 2048, 4096, 8192, 12288, 16384]
    arounds = [1, 2, 4, 24, 48]
    gens = ("Gen-1", "Gen-2")
    lines = "CMP"

    for gen in gens:
        for around in arounds:
            K, hz = knobs_for(gen, around)
            for gc in GPU_CASES:
                gW = apply_gpu(gen, gc)
                set_seed(g, SEED)
                for w in widths:
                    # skip hopeless tiny-cap combos later; ev is cheap enough to try
                    for line in lines:
                        rec = dict(gen=gen, around=around, bits=w, line=line,
                                   gpu_id=gc["id"], gpu_applied_W=round(gW, 1),
                                   horizon=hz)
                        try:
                            x = g["ev"](line, w, gen, K, stacks=4)
                            rec.update(dict(
                                ok=bool(x.get("ok")),
                                rate=x.get("rate"),
                                n=x.get("n"),
                                TBs=round(x["n"] * x["TBs"], 4) if x.get("TBs") is not None else None,
                                TBs_per_tower=round(x["TBs"], 6) if x.get("TBs") is not None else None,
                                pkg_W=x.get("pkg_W"),
                                wall_W=x.get("wall_W"),
                                laser_W=x.get("laser_W"),
                                instack=x.get("instack"),
                                margin=x.get("margin"),
                                pitch=x.get("pitch"),
                                worst=x.get("worst"),
                                g2_flag=bool(w < 2048),
                                error=None,
                            ))
                        except Exception as e:
                            rec.update(dict(ok=False, error=f"{type(e).__name__}: {e}"))
                        ev_rows.append(rec)
                print(f"ev done {gen} a={around} {gc['id']}  last ok-count so far {sum(1 for r in ev_rows if r.get('ok'))}", flush=True)

    # family() at existing caps + a high cap, around 1 and 48 (model family floor is >1536)
    fam_rows = []
    for gen in gens:
        for around in (1, 4, 48):
            K, hz = knobs_for(gen, around)
            for gc in GPU_CASES:
                gW = apply_gpu(gen, gc)
                for capW in (100, 150, 240, 2000, 12000, None):
                    if gW >= (capW or 1e18):
                        continue
                    set_seed(g, SEED)
                    g["_C"].clear()
                    rec = dict(gen=gen, around=around, cap_W=capW, gpu_id=gc["id"],
                               gpu_applied_W=round(gW, 1), horizon=hz)
                    try:
                        f = g["family"](gen, K, capW)
                    except Exception as e:
                        rec.update(feasible=False, error=str(e))
                        fam_rows.append(rec)
                        continue
                    if not f:
                        rec.update(feasible=False)
                        fam_rows.append(rec)
                        continue
                    rec["feasible"] = True
                    rec["lines"] = {}
                    for line in lines:
                        x = f[line]
                        rec["lines"][line] = dict(
                            bits=x["bits"], rate=x["rate"], n=x["n"],
                            TBs=round(x["n"] * x["TBs"], 1),
                            pkg_W=x["pkg_W"], wall_W=x["wall_W"],
                            laser_W=x["laser_W"], instack=x["instack"],
                            ok=bool(x.get("ok")), g2_flag=bool(x["bits"] < 2048),
                        )
                    fam_rows.append(rec)
                    p = rec["lines"]["P"]
                    print(f"family {gen} a={around} {gc['id']} cap={capW} P {p['TBs']} TB/s bits={p['bits']} pkg={round(p['pkg_W'])}W n={p['n']}", flush=True)

    # Wall / hook / rack / radiator for selected ev points that are ok
    # Preferred gate: 10% bursty, fabric drop at tiny (laptop), fabric keep at rack (honest both)
    def enrich(line_rec, horizon, gpu_note=""):
        out = {}
        for fab_id, fab_scale in (("drop", 0.0), ("keep", 1.0)):
            for gate_name, gate_a, traf in (("ungated", None, None), ("gate_10_bursty", 0.10, "bursty")):
                for laptop in (True, False):
                    w = wall_of(line_rec, horizon, fab_scale, gate_a, traf or "bursty", laptop)
                    key = f"{fab_id}|{gate_name}|{'laptop' if laptop else 'rackacct'}"
                    hooks = {}
                    if laptop:
                        for h in HOOKS_DC:
                            n, avail = hook_fit(w["per_pkg_kW"], h["kW"], "dc")
                            hooks[h["hook"]] = dict(pkgs=n, fit=n >= 1, avail_kW=avail,
                                                    box_TBs_derated=round(n * line_rec["TBs"] * DERATE, 4))
                    else:
                        for h in HOOKS_AC:
                            n, avail = hook_fit(w["per_pkg_kW"], h["kW"], "ac")
                            hooks[h["hook"]] = dict(pkgs=n, fit=n >= 1, avail_kW=avail,
                                                    box_TBs_derated=round(n * line_rec["TBs"] * DERATE, 4))
                        # 12 and 24 site trays (claimed site counts), T3/T4 rack packing
                        per = w["per_pkg_kW"]
                        for ns in (12, 24):
                            hooks[f"sites_{ns}"] = dict(
                                pkgs=ns,
                                tray_kW=round(ns * per, 3),
                                box_TBs_derated=round(ns * line_rec["TBs"] * DERATE, 2),
                            )
                        for tier, rkW in (("T3", 227.0), ("T4", 1000.0)):
                            avail = rkW * CHAIN_AC * sg["feed"]
                            n = max(0, math.floor(avail / per + 1e-12)) if per > 0 else 0
                            hooks[f"rack_{tier}"] = dict(
                                rack_kW_budget=rkW, pkgs=n, avail_kW=round(avail, 2),
                                used_kW=round(n * per, 2),
                                box_TBs_derated=round(n * line_rec["TBs"] * DERATE, 1),
                            )
                    out[key] = dict(wall=w, hooks=hooks)
        # radiator area from existing q2, at package wall after 10% bursty drop, laptop=False pkg
        w_rad = wall_of(line_rec, horizon, 0.0, 0.10, "bursty", False)
        kW = w_rad["per_pkg_kW"]
        rad = {f"{T}C": round(kW * 1e3 / q2(T), 2) for T in (25, 45, 60, 80)}
        return out, rad, w_rad

    # Headlines: pick key ev rows that are ok, plus family P lines
    headlines = []
    key_points = [
        ("tiny_1bit_1tower", lambda r: r.get("ok") and r["bits"] == 1 and r["around"] == 1 and r["line"] == "P" and r["gpu_id"] == "gpu60_t5bA" and r["gen"] == "Gen-2"),
        ("tiny_1bit_1tower_C", lambda r: r.get("ok") and r["bits"] == 1 and r["around"] == 1 and r["line"] == "C" and r["gpu_id"] == "gpu60_t5bA" and r["gen"] == "Gen-2"),
        ("named_1080_1tower", lambda r: r.get("ok") and r["bits"] == 1080 and r["around"] == 1 and r["line"] == "P" and r["gpu_id"] == "gpu60_t5bA" and r["gen"] == "Gen-2"),
        ("w1024_1tower", lambda r: r.get("ok") and r["bits"] == 1024 and r["around"] == 1 and r["line"] == "P" and r["gpu_id"] == "gpu60_t5bA" and r["gen"] == "Gen-2"),
        ("w16384_1tower", lambda r: r.get("ok") and r["bits"] == 16384 and r["around"] == 1 and r["line"] == "P" and r["gpu_id"] == "gpu60_t5bA" and r["gen"] == "Gen-2"),
        ("w16384_48tower_t5b", lambda r: r.get("ok") and r["bits"] == 16384 and r["around"] == 48 and r["line"] == "P" and r["gpu_id"] == "gpu60_t5bA" and r["gen"] == "Gen-2"),
        ("w16384_48tower_T2", lambda r: r.get("ok") and r["bits"] == 16384 and r["around"] == 48 and r["line"] == "P" and r["gpu_id"] == "gpu600_T2" and r["gen"] == "Gen-2"),
        ("w16384_24tower_T2", lambda r: r.get("ok") and r["bits"] == 16384 and r["around"] == 24 and r["line"] == "P" and r["gpu_id"] == "gpu600_T2" and r["gen"] == "Gen-2"),
    ]
    # also first ok width at 1-tower 60W for each line if 1-bit fails
    for name, fn in key_points:
        hits = [r for r in ev_rows if fn(r)]
        if not hits:
            headlines.append(dict(name=name, found=False))
            continue
        r = hits[0]
        line_rec = dict(TBs=r["TBs"], pkg_W=r["pkg_W"], wall_W=r["wall_W"], laser_W=r["laser_W"])
        walls, rad, w_rad = enrich(line_rec, r["horizon"])
        headlines.append(dict(name=name, found=True, ev=r, walls=walls, radiator_m2_per_package=rad,
                              per_pkg_kW_fanless_drop_gate10=w_rad["per_pkg_kW"]))

    # smallest ok width per (gen, around, line, gpu)
    smallest = {}
    for r in ev_rows:
        if not r.get("ok"):
            continue
        k = (r["gen"], r["around"], r["line"], r["gpu_id"])
        if k not in smallest or r["bits"] < smallest[k]["bits"]:
            smallest[k] = r
    smallest_l = [smallest[k] for k in sorted(smallest)]

    # campus arithmetic on already-written PPA-4 counts, using T4 packing of a huge package
    campus = dict(
        note="Arithmetic only, using already-written PPA-4 counts (about 350 racks per ~50 MW IT block; example campus IT load 1 GW) and this model's T4 1 MW rack budget. Not a new plant model and not a chip-package rating.",
        ppa4_block_IT_MW=50,
        ppa4_block_racks=350,
        ppa4_example_campus_IT_GW=1.0,
        model_T4_rack_budget_kW=1000,
    )

    out = dict(
        title="Scale-extremes and later-build screen (model results, not SKUs)",
        times=[" 17 Nov 2026"],
        seed=SEED,
        method=(
            "ev() and family() on work-merged ceiling-v4 knobs from the Gen-1/Gen-2 Value T2 Best cells, "
            "around overridden to {1,2,4,24,48}, widths including 1 bit and 16,384 bits. "
            "Wall math matches t2_small_stacks_screen.py (pdn, L3 signal, tray+backup light, existing NET_RATIO). "
            "Radiator area uses radiator_screen.py q2() (Stefan-Boltzmann, ENV=150 W/m2 A, e=0.9, two-sided). "
            "base_v6.py and ceiling_v4.py were not edited. Cooling model has no air-fan term "
            "(pump / store_loss / radiator only)."
        ),
        attribution="the 2:42 PM scale range and 2:47-2:48 PM fanless / all-techniques / quantum-rack directions, screened on existing models.",
        constants=dict(DERATE=DERATE, pdn=pdn, NET_RATIO=NET_RATIO, SV=SV, CHAIN_AC=CHAIN_AC,
                       RACK_T3_kW=227, RACK_T4_kW=1000, CPU_WS_kW=CPU_WS, ENV_RAD=ENV_RAD),
        family_model_floor_note=(
            "family() itself returns None when the C/M/P ladder cannot stay above 1,536 bits. "
            "That is a model-family helper floor, not a claim floor. Independents 1-14 stay floorless. "
            "Single-lane / 1-bit points are evaluated with ev() directly."
        ),
        ev_n=len(ev_rows),
        ev_ok=sum(1 for r in ev_rows if r.get("ok")),
        ev_rows=ev_rows,
        family=fam_rows,
        smallest_ok_width=smallest_l,
        headlines=headlines,
        campus=campus,
        fanless_note=(
            "The existing package wall formula has no air-fan kilowatt term. "
            "SIGNAL L3 uses a pump fraction and store_loss only. "
            "Fanless package numbers are therefore the same model walls already computed; "
            "no 'watts saved by removing a fan' figure is invented. "
            "In vacuum, use the radiator area table."
        ),
        quantum_rack_note=(
            "Quantum-rack use is a place of use of the same computing package. "
            "No qubit, error-correction, or fridge physics is modelled. "
            "Control-electronics load is the package wall; if the package sits next to a cryogenic system, "
            "Section 11.4 already describes that option with its honest limits."
        ),
    )

    dest = H / "results" / "scale_extremes_2026_11_17.json"
    dest.write_text(json.dumps(out, indent=2, default=str))
    print("wrote", dest, "ev", out["ev_n"], "ok", out["ev_ok"], "family", len(fam_rows), flush=True)


if __name__ == "__main__":
    main()
