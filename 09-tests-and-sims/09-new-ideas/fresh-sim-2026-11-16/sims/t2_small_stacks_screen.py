#!/usr/bin/env python3
"""Combined smaller/fewer-stack screen (project 3:43, 3:44, , 17 Nov 2026).

The ideas combined, not a single product pick:
  Q1 — workstation: smaller and/or fewer HBM stacks, GPU stacks and towers to
       fit 120 V 15 A / 20 A (and the 240 V / dryer classes).
  Q2 — laptop: smaller and/or fewer stacks to fit USB-C PD 100/240 W and the
       150 W cap.
  Q3 — fabric: try all of keep / shrink / drop, then combine with 1 and 2.
Plus the latch-gated laser and C / M / P order. Report the best combined
option per hook-up. Work-copy base_v6.py is not edited. Existing knobs
(around, family cap / bit width, GPU classes already in TIERS or t5b,
fibre_gated / L3 / tray+backup, 23.15 save_frac). Fabric shrink/drop is a
labelled scale of the existing NET_RATIO term (same net pJ physics), not a
new fabric design. No invented numbers. Seed 3203 (same as t5b_small_device).
"""
from __future__ import annotations
import json, math, copy
from pathlib import Path

H = Path(__file__).resolve.parents[1]
src = (H / "sims" / "cmp_rack_x.py").read_text.split("\nif __name__")[0]
Gmod = {"__file__": str(H / "sims" / "cmp_rack_x.py"), "__name__": "cmp_rack_x"}
exec(compile(src, str(H / "sims" / "cmp_rack_x.py"), "exec"), Gmod)

DERATE = Gmod["DERATE"]
VR = 1400 / 227
CHAIN_AC = 0.88
# Same vent factor as Best-in-slot, used only so × compares with the 6.1× T1 figure.
# These combos are not a Cheapest / In-between / Best-in-slot enclosure pick.
VENT_CMP = 0.0133
CPU_WS = 0.3  # tray CPU default in base_v6 when the tier is not in TRAY; workstation only
SEED = 3203
SV = 0.2584  # G["SV"]["total"] from work-merged; applied only to T1/T2 tier classes

# 23.15 gating.py constants
COMB, SOA, NWIN, GUARD, IDLE_K, WAKE = 0.35, 0.65, 32, 1.15, 0.5, 0.95
OPT_IN_FRAC = 10 ** (-0.7) * 0.15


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


HOOKS = [
    dict(kW=0.100, kind="dc", hook="usb_pd_100",
         label="USB PD SPR 100 W (20 V × 5 A)",
         cite="USB-IF USB Power Delivery Spec Rev. 3.0 / 3.1 SPR: max 20 V × 5 A = 100 W."),
    dict(kW=0.150, kind="dc", hook="adapter_150",
         label="150 W laptop adapter cap (already used in §22.6)",
         cite="Existing §22.6 / ladder 150 W laptop cap. No new barrel-jack wattage invented."),
    dict(kW=0.240, kind="dc", hook="usb_pd_240",
         label="USB PD 3.1 EPR 240 W max (48 V × 5 A)",
         cite="USB-IF USB PD Rev. 3.1 EPR: 28/36/48 V at 5 A, max 48 V × 5 A = 240 W."),
    dict(kW=1.44, kind="ac", hook="home_15a",
         label="120 V 15 A home/office, continuous 80% (NEMA 5-15)",
         cite="NEC 210.19(A)/210.20(A): 15 A × 120 V × 0.80 = 1.44 kW."),
    dict(kW=1.92, kind="ac", hook="home_20a",
         label="120 V 20 A home/office, continuous 80% (NEMA 5-20)",
         cite="NEC 210.19(A)/210.20(A): 20 A × 120 V × 0.80 = 1.92 kW."),
    dict(kW=2.88, kind="ac", hook="v240_15a",
         label="240 V 15 A, continuous 80%",
         cite="NEC 210.19(A)/210.20(A): 15 A × 240 V × 0.80 = 2.88 kW."),
    dict(kW=3.84, kind="ac", hook="v240_20a",
         label="240 V 20 A, continuous 80%",
         cite="NEC 210.19(A)/210.20(A): 20 A × 240 V × 0.80 = 3.84 kW."),
    dict(kW=5.76, kind="ac", hook="dryer",
         label="240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class)",
         cite="NEC 210.19(A)/210.20(A): 30 A × 240 V × 0.80 = 5.76 kW. Circuit limit only; no cited deskside PSU at this rating."),
]

GPU_CASES = [
    dict(raw=60, apply_sv=False, id="gpu60_t5bA",
         note="t5b_small_device.py assumption (A): 60 W GPU, used as in that script (no extra SV)."),
    dict(raw=100, apply_sv=False, id="gpu100_t5bA",
         note="t5b_small_device.py assumption (A): 100 W GPU, used as in the 300 W cap case (no extra SV)."),
    dict(raw=130, apply_sv=True, id="gpu130_T1",
         note="Existing T1 Edge class (gpu_v5 TIERS gpu=130 W). SV=0.2584 applied, same method as the product T1 cells."),
    dict(raw=350, apply_sv=False, id="gpu350_t5bA",
         note="t5b / §22.6 edge-card 350 W GPU, used as in t5b_small_device.py (direct, no extra SV)."),
    dict(raw=600, apply_sv=True, id="gpu600_T2",
         note="Existing T2 Workstation class (gpu_v5 TIERS gpu=600 W). SV=0.2584 applied, same method as the product T2 cells."),
]

AROUND = [1, 2, 4]  # already used: small device / T1 / 2-tower / T2
# Package caps (W) passed to family. Bits shrink to fit. Not hook-up wall budgets.
CAPS_W = [100, 150, 240, 600, 1440, 1920, 2000]
FABRIC = [
    dict(id="keep", scale=1.0, note="Keep the modelled scale-up fabric (existing NET_RATIO = 3/19.2)."),
    dict(id="shrink", scale=0.5, note="Shrink: 50% of existing NET_RATIO. Same net pJ physics; labelled sweep, not a new fabric standard."),
    dict(id="drop", scale=0.0, note="Drop: netk=0. Existing NET_RATIO term omitted. Not previously a product knob."),
]
GATE_CASES = [
    dict(id="ungated", a=None, traffic=None, label="tower lasers not 23.15-gated (as-stored ev)"),
    dict(id="gate_10_bursty", a=0.10, traffic="bursty", label="latch-gated lasers, 10% bursty (23.15)"),
    dict(id="gate_50_bursty", a=0.50, traffic="bursty", label="latch-gated lasers, 50% bursty (23.15)"),
]


def set_seed(g, seed):
    import sys
    try:
        import numpy as np
    except ImportError:
        return
    for name, m in list(sys.modules.items):
        if name in ("redesign", "simulate") and hasattr(m, "rng"):
            m.rng = np.random.default_rng(seed)
    if "_C" in g:
        g["_C"].clear


def x_of(tbs_derated, budget):
    if not tbs_derated or not budget:
        return 0.0, 0.0
    rk = tbs_derated / budget
    vent = rk / (1 - VENT_CMP)
    return round(rk, 1), round(vent / VR, 1)


def main:
    print("loading work-merged ...", flush=True)
    Gmod["load_work"]("work-merged")
    Gw, _, W = Gmod["WORKS"]["work-merged"]
    g = Gw["g"]
    NET_RATIO = Gw["NET_RATIO"]
    pdn = Gw["pdn_eff"]("v6_800V_baseIVR")
    LIGHT_F = Gw["LIGHT_F"]["tray+backup"]
    sg = Gw["SIGNAL"][3]  # L3, the 5:28 preferred
    print("SV file", Gw["SV"]["total"], "script SV", SV, "pdn", round(pdn, 4), "NET_RATIO", NET_RATIO, flush=True)

    # Preferred knobs from the stored Gen-2 / Gen-1 Value T2 Best cells, then override around.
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
        return K, c.get("horizon")

    families = []
    # Verify t5b first
    print("verify t5b Gen-2 around=1 gpu=60 cap=150 ...", flush=True)
    set_seed(g, SEED)
    K0, hz0 = knobs_for("Gen-2", 1)
    old = g["GPU"].get("Gen-2")
    g["GPU"]["Gen-2"] = 60
    g["GPU_FLUX"]["Gen-2"] = 60 / 1600
    g["_C"].clear
    f_v = g["family"]("Gen-2", K0, 150)
    g["GPU"]["Gen-2"] = old
    if f_v:
        pv = f_v["P"]
        ver = dict(bits=pv["bits"], TBs=round(pv["n"] * pv["TBs"], 1), pkg_W=round(pv["pkg_W"]), laser_W=pv["laser_W"])
        print("  got", ver, "expected ~9.6 TB/s @ 143 W bits 3072", flush=True)
    else:
        ver = dict(feasible=False)
        print("  family None (unexpected)", flush=True)

    n_f = 0
    n_ok = 0
    for gen in ("Gen-1", "Gen-2"):
        for around in AROUND:
            Kbase, horizon = knobs_for(gen, around)
            for gc in GPU_CASES:
                gW = gc["raw"] * (1 - SV) if gc["apply_sv"] else float(gc["raw"])
                for capW in CAPS_W:
                    # Skip hopeless: GPU already above the package cap
                    if gW >= capW:
                        continue
                    n_f += 1
                    set_seed(g, SEED)
                    g["GPU"][gen] = gW
                    g["GPU_FLUX"][gen] = gW / 1600
                    g["_C"].clear
                    try:
                        f = g["family"](gen, Kbase, capW)
                    except Exception as e:
                        families.append(dict(gen=gen, around=around, cap_W=capW, gpu=gc, gW=round(gW, 1),
                                             feasible=False, error=str(e)))
                        print("ERR", gen, around, gc["id"], capW, e, flush=True)
                        continue
                    if not f:
                        families.append(dict(
                            gen=gen, around=around, cap_W=capW, horizon=horizon,
                            gpu_id=gc["id"], gpu_raw=gc["raw"], gpu_applied_W=round(gW, 1),
                            apply_sv=gc["apply_sv"], gpu_note=gc["note"],
                            feasible=False, knobs={k: Kbase.get(k) for k in ("shape", "cool", "wpe", "lam", "inlet", "margin")},
                        ))
                        print("none", gen, "around", around, gc["id"], "cap", capW, flush=True)
                        continue
                    n_ok += 1
                    rec = dict(
                        gen=gen, around=around, cap_W=capW, horizon=horizon,
                        gpu_id=gc["id"], gpu_raw=gc["raw"], gpu_applied_W=round(gW, 1),
                        apply_sv=gc["apply_sv"], gpu_note=gc["note"],
                        feasible=True,
                        knobs={k: Kbase.get(k) for k in ("shape", "cool", "wpe", "lam", "inlet", "margin", "ext_laser")},
                        lines={},
                    )
                    for line in "CMP":
                        x = f[line]
                        rec["lines"][line] = dict(
                            bits=x["bits"], rate=x["rate"], n=x["n"],
                            TBs=round(x["n"] * x["TBs"], 1),
                            pkg_W=x["pkg_W"], wall_W=x["wall_W"],
                            laser_W=x["laser_W"], instack=x["instack"],
                            g2_flag=bool(x["bits"] < 2048),
                        )
                    families.append(rec)
                    p = rec["lines"]["P"]
                    print(f"OK {gen} a={around} {gc['id']} cap={capW} P {p['TBs']} TB/s bits={p['bits']} pkg={round(p['pkg_W'])}W laser={p['laser_W']}W G2={p['g2_flag']}", flush=True)

    print("family calls attempted", n_f, "feasible", n_ok, flush=True)

    # Wall + fits
    FIBRES = Gw["FIBRES"]
    FIB_LAM = Gw["FIB_LAM"]
    FIB_RATE = Gw["FIB_RATE"]

    def fibre_cap_TBs(horizon):
        return FIBRES[horizon] * FIB_LAM[horizon] * FIB_RATE[horizon] / 8000

    def wall_of(line_rec, horizon, fabric_scale, gate, laptop):
        pkg_W = line_rec["pkg_W"]
        wall_W = line_rec["wall_W"]
        laser_W = line_rec["laser_W"]
        tbs = line_rec["TBs"]
        if gate["a"] is not None:
            sl, sh = save_frac(gate["a"], gate["traffic"])
            dL = laser_W * sl
            dS = laser_W * OPT_IN_FRAC * sh
            pkg_W = pkg_W - dL - dS
            wall_W = wall_W - dL - dS
            laser_after = laser_W * (1 - sl)
        else:
            sl, sh, dL, dS = 0.0, 0.0, 0.0, 0.0
            laser_after = laser_W
        pkg_kW = pkg_W / 1000.0
        # off-package tower lasers (0 when ext_laser False and wall==pkg)
        laser_shelf_kW = max(0.0, (wall_W - (pkg_W + dL + dS if gate["a"] is not None else line_rec["pkg_W"])) / 1000.0)
        # After gating, wall and pkg both reduced by dL (on-pkg lasers), shelf term stays ~0 for ext_laser False.
        laser_term = (laser_shelf_kW * LIGHT_F * sg["laser"]) if laser_shelf_kW > 0 else 0.0
        # Board fabric, existing physics
        want = NET_RATIO * fabric_scale * tbs
        fib = fibre_cap_TBs(horizon)
        net_TBs = min(want, fib)
        kind = "design_gated"
        netk = net_TBs * 8e12 * Gw["net_pJ_useful"](kind, horizon, sg["u"]) * 1e-12 / 1000 if net_TBs > 0 else 0.0
        cpu = 0.0 if laptop else CPU_WS
        core = (pkg_kW + netk * 0.5) / pdn + netk * 0.5 + laser_term + cpu
        per = core * (1 + sg["pump"]) * sg["store_loss"]
        return dict(
            per_pkg_kW=round(per, 4),
            pkg_kW_after=round(pkg_kW, 4),
            net_kW=round(netk, 4),
            net_TBs=round(net_TBs, 2),
            cpu_kW=cpu,
            laser_term_kW=round(laser_term, 4),
            sl=round(sl, 4), dL_W=round(dL, 2),
        )

    def nfit(per, hook):
        if per <= 0:
            return 0
        if hook["kind"] == "ac":
            avail = hook["kW"] * CHAIN_AC * sg["feed"]
        else:
            avail = hook["kW"]
        return max(0, math.floor(avail / per + 1e-12))

    def min_budget(per, hook_kind):
        if hook_kind == "ac":
            return per / (CHAIN_AC * sg["feed"])
        return per

    rows = []
    for fam in families:
        if not fam.get("feasible"):
            continue
        hz = fam["horizon"] or ("today" if fam["gen"] == "Gen-1" else "near")
        for line in "CMP":
            L = fam["lines"][line]
            for fab in FABRIC:
                for gt in GATE_CASES:
                    for laptop in (True, False):
                        w = wall_of(L, hz, fab["scale"], gt, laptop)
                        fits = {}
                        for hook in HOOKS:
                            # laptop accounting only scored on laptop hooks; ws accounting on AC hooks
                            if laptop and hook["kind"] != "dc":
                                continue
                            if (not laptop) and hook["kind"] != "ac":
                                continue
                            n = nfit(w["per_pkg_kW"], hook)
                            tbs_d = L["TBs"] * DERATE
                            box = n * tbs_d
                            rk, xv = x_of(box, hook["kW"]) if n else (0.0, 0.0)
                            fits[hook["hook"]] = dict(
                                pkgs=n, box_TBs_derated=round(box, 1),
                                tbs_per_kW=rk, x_NVL72_vent=xv,
                            )
                        rows.append(dict(
                            gen=fam["gen"], around=fam["around"], cap_W=fam["cap_W"],
                            horizon=hz, gpu_id=fam["gpu_id"], gpu_raw=fam["gpu_raw"],
                            gpu_applied_W=fam["gpu_applied_W"], apply_sv=fam["apply_sv"],
                            line=line, bits=L["bits"], rate=L["rate"], n_towers=L["n"],
                            TBs=L["TBs"], tbs_derated=round(L["TBs"] * DERATE, 1),
                            g2_flag=L["g2_flag"],
                            fabric=fab["id"], fabric_scale=fab["scale"],
                            gate=gt["id"], gate_label=gt["label"],
                            laptop_accounting=laptop,
                            per_pkg_kW=w["per_pkg_kW"],
                            min_ac_kW=round(min_budget(w["per_pkg_kW"], "ac"), 4),
                            min_dc_kW=round(min_budget(w["per_pkg_kW"], "dc"), 4),
                            pkg_kW_after=w["pkg_kW_after"], net_kW=w["net_kW"],
                            cpu_kW=w["cpu_kW"], sl=w["sl"],
                            fits=fits,
                        ))
    print("rows", len(rows), flush=True)

    # Best combined option per hook-up and C/M/P: max derated box TB/s among fits.
    # Tie-break: fewer G2 flags, fewer towers, lower wall, prefer keep fabric over shrink over drop
    # (so a drop-only win is only used when it actually beats keep/shrink on speed — but
    #  "best" is still max TB/s first; fabric is a tie-break only).
    fab_rank = {"keep": 0, "shrink": 1, "drop": 2}
    gate_rank = {"ungated": 0, "gate_50_bursty": 1, "gate_10_bursty": 2}
    best = []
    for hook in HOOKS:
        hid = hook["hook"]
        laptop_hook = hook["kind"] == "dc"
        for line in "CMP":
            cands = [r for r in rows
                     if r["line"] == line and r["laptop_accounting"] == laptop_hook
                     and hid in r["fits"] and r["fits"][hid]["pkgs"] >= 1]
            if not cands:
                best.append(dict(hook=hid, label=hook["label"], kW=hook["kW"], line=line,
                                 fit=False, n_cands=0))
                continue
            def key(r):
                f = r["fits"][hid]
                return (
                    f["box_TBs_derated"],
                    -int(r["g2_flag"]),
                    -r["per_pkg_kW"],
                    -fab_rank[r["fabric"]],  # if equal speed, prefer keep
                    -gate_rank[r["gate"]],   # if equal, prefer less aggressive gating
                    -r["around"],
                    -r["cap_W"],
                )
            w = max(cands, key=key)
            f = w["fits"][hid]
            best.append(dict(
                hook=hid, label=hook["label"], kW=hook["kW"], line=line, fit=True,
                n_cands=len(cands),
                gen=w["gen"], around=w["around"], cap_W=w["cap_W"],
                gpu_id=w["gpu_id"], gpu_raw=w["gpu_raw"], gpu_applied_W=w["gpu_applied_W"],
                apply_sv=w["apply_sv"],
                bits=w["bits"], n_towers=w["n_towers"], TBs=w["TBs"],
                g2_flag=w["g2_flag"],
                fabric=w["fabric"], fabric_scale=w["fabric_scale"],
                gate=w["gate"], gate_label=w["gate_label"],
                per_pkg_kW=w["per_pkg_kW"],
                min_ac_kW=w["min_ac_kW"], min_dc_kW=w["min_dc_kW"],
                pkgs=f["pkgs"], box_TBs_derated=f["box_TBs_derated"],
                x_NVL72_vent=f["x_NVL72_vent"],
                laptop_accounting=w["laptop_accounting"],
            ))
            print(f"BEST {hid} {line}: {w['gen']} a={w['around']} {w['gpu_id']} cap={w['cap_W']} "
                  f"fab={w['fabric']} {w['gate']} n={f['pkgs']} box={f['box_TBs_derated']} TB/s "
                  f"x={f['x_NVL72_vent']} wall={w['per_pkg_kW']} bits={w['bits']} G2={w['g2_flag']}", flush=True)

    out = dict(
        title="Combined smaller/fewer-stack + fabric + gating screen",
        times=["3:43 AM", "3:44 AM", ", 17 Nov 2026"],
        seed=SEED,
        attribution=(
            "the ideas: Q1 smaller/fewer HBM, GPU stacks and towers for the 120 V workstation; "
            "Q2 smaller/fewer stacks for the laptop; Q3 try keep/shrink/drop of the scale-up fabric; "
            "combine 1, 2 and 3 for the best option per hook-up; latch-gated laser; C then M then P. "
            "GPU 60/100/350 W classes are existing t5b / §22.6 assumptions (A), not a newly named GPU. "
            "Fabric shrink (50% NET_RATIO) and drop (netk=0) are labelled scales of the existing fabric term. "
            "Best = maximum derated box TB/s that fits; ties prefer no G2 flag, lower wall, keep fabric, milder gating."
        ),
        method=(
            "family on work-merged ceiling-v4 knobs taken from the Gen-1/Gen-2 Value T2 Best cells, "
            "with around in {1,2,4} and package caps in {100,150,240,600,1440,1920,2000} W. "
            "Seed 3203 (same as t5b_small_device.py). SV applied only to T1/T2 tier GPU classes. "
            "Wall: package through base-IVR PDN, the preferred tray+backup × L3, design_gated net at NET_RATIO×scale, "
            "plus 0.3 kW tray CPU on AC (workstation) hooks only — not on USB/150 W laptop hooks. "
            "23.15 save_frac applied to ev laser_W. DERATE 0.97 and Best-in-slot vent 0.0133 for × comparison only. "
            "Endpoints / base-hop laser not re-added (same caveat as the T2-capped LED family). "
            "AC fit uses chain 0.88 × L3 feed; DC/PD compares to per_pkg wall with no 0.88 chain. "
            "Work-copy base_v6.py not edited."
        ),
        t5b_verify=ver,
        sv=SV, net_ratio=NET_RATIO, pdn=round(pdn, 4),
        save_frac={"10%|bursty": round(save_frac(0.10, "bursty")[0], 4),
                   "50%|bursty": round(save_frac(0.50, "bursty")[0], 4)},
        hooks=HOOKS, gpu_cases=GPU_CASES, fabric=FABRIC, gate_cases=GATE_CASES,
        around=AROUND, caps_W=CAPS_W,
        n_families_feasible=n_ok, n_wall_rows=len(rows),
        best=best,
        # Keep a compact feasible package catalogue (ungated, no wall) for the report
        catalogue=[dict(gen=f["gen"], around=f["around"], cap_W=f["cap_W"], gpu_id=f["gpu_id"],
                        gpu_applied_W=f.get("gpu_applied_W"),
                        P=f["lines"]["P"], C=f["lines"]["C"], M=f["lines"]["M"])
                   for f in families if f.get("feasible")],
        questions=[
            "A specific new GPU part is still a question if you want something other than the existing T1 130 W and T2 600 W classes or the already-used t5b assumptions (60 / 100 / 350 W, labelled A).",
            "The 10% and 50% bursty gating cases are already in Section 23.15; a rated workstation/laptop workload is still an open choice if you want one number on the nameplate.",
            "Fabric shrink is a 50% scale of the existing NET_RATIO term, not a new interconnect standard. If you want a different shrink factor, say so.",
            "Laptop wall does not include the 0.3 kW tray CPU used on workstation hooks (that default would alone exceed 100–240 W). If a laptop should also host a separate high-power CPU, that is a new question.",
            "A combo whose bit width is under 2,048 sits under audit G2 (claim D1 floor). Flagged, not changed.",
        ],
    )
    dest = H / "results" / "t2_small_stacks_screen.json"
    dest.write_text(json.dumps(out, indent=1, default=str))
    print("WROTE", dest, "bytes", dest.stat.st_size, flush=True)


if __name__ == "__main__":
    main
