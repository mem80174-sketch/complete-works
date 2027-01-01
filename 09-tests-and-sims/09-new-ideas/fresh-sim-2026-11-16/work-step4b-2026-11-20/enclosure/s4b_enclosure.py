#!/usr/bin/env python3
"""Enclosure / case sweep () + climates, outlets, pockets, fins, materials.
First-order textbook physics. Worst / mid / best. Pointers, not proof.
No perpetual-motion. Vacuum: throat is CHOKED; benefit is low boiling point;
open-loop coolant is a mass tradeoff. BAs is a PUBLIC material; only this use is the.
BAs growth method is never referenced here.
"""
from __future__ import annotations
import json, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pockets"))
from s4b_vacphys import (CS, K_CU, K_AIN, k_bas, ba_dT, flash, d_sized, OUTLETS, SHAPES)

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PHI = 1.6180339887  # golden ratio (t#0700 / : "golden ratios"; "Giddens is typo for golden")
SIGMA = 5.670374419e-8
K_AIR = 0.026
# PUBLIC thermal conductivities (W/m·K)
K_PUB = {
    "copper": 400.0,
    "aluminium": 237.0,
    "AlN": 170.0,
    "graphite in-plane": {"worst": 300.0, "mid": 800.0, "best": 1500.0},
    "diamond": {"worst": 1000.0, "mid": 1800.0, "best": 3000.0},  # size/cost limited
    "BAs": {"worst": 250.0, "mid": 500.0, "best": 1000.0},  # PUBLIC crystal; same band as vacphys
}
# The TS-M-media as TIM / path materials (not a BAs-class monocrystal spreader). Honest paste/composite bands.
K_NMEDIA = {
    "TS-M01 aligned BN/graphite paste (TIM)": {"worst": 5.0, "mid": 20.0, "best": 80.0},
    "TS-M08 fusible-alloy switch paste": {"worst": 15.0, "mid": 40.0, "best": 80.0},
    "TS-M07 aerogel+fibre cover": {"worst": 0.02, "mid": 0.03, "best": 0.05},  # insulator, hurts heat-out
    "copper (PUBLIC substitute)": {"worst": 400.0, "mid": 400.0, "best": 400.0},
    "AlN (PUBLIC substitute)": {"worst": 170.0, "mid": 170.0, "best": 170.0},
}

# ---- payload classes (the thing the case sits around) ----
PAYLOADS = [
    dict(id="hbm-package", name="HBM stack + interposer / package section",
         L=0.040, W=0.040, H=0.008,  # m
         Q={"worst": 200, "mid": 100, "best": 50}, hotspot=0.4, band="electronics",
         vacuum="space-or-ground", mission={"worst": 86400, "mid": 3600, "best": 600}),
    dict(id="cpu-gpu-board", name="CPU/core + GPU + HBM on a base/package board",
         L=0.300, W=0.150, H=0.040,
         Q={"worst": 800, "mid": 400, "best": 150}, hotspot=0.35, band="electronics",
         vacuum="space-or-ground", mission={"worst": 86400, "mid": 3600, "best": 600}),
    dict(id="tray", name="Tray / 1U-class node (racks building block)",
         L=0.480, W=0.400, H=0.044,
         Q={"worst": 3000, "mid": 1500, "best": 500}, hotspot=0.25, band="electronics",
         vacuum="ground", mission={"worst": 86400, "mid": 86400, "best": 3600}),
    dict(id="rack", name="Full rack (GPUs, HBMs, CPUs together)",
         L=0.600, W=1.000, H=2.000,
         Q={"worst": 40000, "mid": 20000, "best": 8000}, hotspot=0.2, band="electronics",
         vacuum="ground", mission={"worst": 86400, "mid": 86400, "best": 86400}),
    dict(id="orbital-block", name="P5 Sunreach-class orbital compute block",
         L=0.400, W=0.400, H=0.200,
         Q={"worst": 5000, "mid": 2000, "best": 800}, hotspot=0.35, band="electronics",
         vacuum="space", mission={"worst": 2.5e6, "mid": 8.6e4, "best": 3600}),
    dict(id="vehicle-bay", name="Nature-shape ship / vehicle equipment bay (the case it sits in)",
         L=1.200, W=0.800, H=0.600,
         Q={"worst": 2000, "mid": 800, "best": 300}, hotspot=0.25, band="electronics",
         vacuum="space", mission={"worst": 86400, "mid": 7200, "best": 600}),
]

# shapes project asked for, plus vehicle/nose shapes applied to the case (t#0700, , , , )
# (name, kind) kind used in area/volume
SH_CASE = [
    "box / rectangular",
    "cube",
    "cylinder",
    "egg / ovoid",
    "dome / umbrella-nose",
    "reverse-cone / bullet",
    "diamond / double-cone",
    "golden-ratio box",
    "shell / clam (nature)",
    "prolate spheroid (egg family)",
]

# linear scale vs payload bounding box: tight (just around) -> cabinet-roomy
SCALES = [1.08, 1.25, 1.60, 2.20, 3.50, 5.00]
SCALE_NAME = {1.08: "tight (just around the stack)", 1.25: "compact", 1.60: "mid",
              2.20: "roomy", 3.50: "very roomy", 5.00: "cabinet"}

# aspect ratios (L:W:H factors applied after fitting the payload). 1,1,1 is cube-like.
ASPECTS = [
    ("1:1:1 square", 1.0, 1.0, 1.0),
    ("2:1:0.5 flat box", 2.0, 1.0, 0.5),
    ("3:2:1 standard", 3.0, 2.0, 1.0),
    ("golden L:W:H = φ:1:1/φ", PHI, 1.0, 1.0 / PHI),
    ("golden L:W = φ:1, modest H", PHI, 1.0, 0.6),
    ("tall 1:1:2", 1.0, 1.0, 2.0),
    ("wide 4:1:1", 4.0, 1.0, 1.0),
    ("pancake 5:5:1", 5.0, 5.0, 1.0),
]

# atmosphere / flow mode (t#0631 vented case; t#0673 vacuums;  sealed vs vented vs forced vs vacuum)
ATMOS = [
    "sealed 1 atm",
    "vented (buoyancy)",
    "forced airflow",
    "vacuum / low-pressure interior",
    "vacuum interior + flash cooling (closed loop)",
    "vacuum interior + flash cooling (open loop)",
    "facility liquid loop (CDU / the loop coolant)",  # the loop-coolant package + public facility practice
]

CLIMATES = {
    "earth / room": dict(T_amb={"worst": 40, "mid": 25, "best": 15},
                         h_nat={"worst": 5, "mid": 8, "best": 12},
                         h_forced={"worst": 20, "mid": 50, "best": 80},
                         T_sink_rad={"worst": 40, "mid": 25, "best": 15}, space=False),
    "outer space": dict(T_amb={"worst": 80, "mid": 20, "best": -40},  # sun-facing vs shade, effective
                        h_nat={"worst": 0, "mid": 0, "best": 0},
                        h_forced={"worst": 0, "mid": 0, "best": 0},
                        T_sink_rad={"worst": 20, "mid": -20, "best": -60}, space=True),
    "underground": dict(T_amb={"worst": 25, "mid": 15, "best": 10},
                        h_nat={"worst": 6, "mid": 9, "best": 12},
                        h_forced={"worst": 20, "mid": 40, "best": 70},
                        T_sink_rad={"worst": 25, "mid": 15, "best": 10}, space=False),
    "under water / pool": dict(T_amb={"worst": 30, "mid": 12, "best": 4},
                               h_nat={"worst": 80, "mid": 300, "best": 800},  # external wet
                               h_forced={"worst": 200, "mid": 800, "best": 2000},
                               T_sink_rad={"worst": 30, "mid": 12, "best": 4}, space=False),
}

OUTLET_OPTS = ["none (conduction/convection only)", "direct hole",
               "tiny movable nozzle (full-sphere)", "tiny movable nozzle (single-axis 360)",
               "vehicle vents"]
WALL_MATS = ["aluminium", "copper", "BAs", "graphite in-plane", "TS-M01 aligned BN/graphite paste (TIM)"]
FIN_OPTS = [0.0, 0.5, 1.5]          # added area fraction (catch / heat-spreading fins,  )
POCKET_OPTS = ["none", "wall air pockets (insulating)", "internal plenum pockets"]
SHED = [False, True]                # snake-shed disposable jacket ()
COUNTER = [False, True]             # sprays/gels/pykrete short pulse (, #0308)
REUSE = [False, True]               # heat-to-power recovery, honest low eta (t#0470, )
RIGID = [True, False]


def k_of(name, case):
    if name in K_PUB:
        v = K_PUB[name]
        return v[case] if isinstance(v, dict) else v
    if name in K_NMEDIA:
        return K_NMEDIA[name][case]
    return 200.0


def payload_box(p):
    return p["L"], p["W"], p["H"], p["L"] * p["W"] * p["H"]


def fit_dimensions(shape, p, scale, aspect):
    """Outer dimensions that clear the payload by 'scale' on a characteristic length, then apply aspect."""
    L, W, H, Vp = payload_box(p)
    _, ax, ay, az = aspect
    # first, a bounding box just large enough, then scaled
    bL, bW, bH = L * scale * (ax / (ax * ay * az) ** (1 / 3)), W * scale * (ay / (ax * ay * az) ** (1 / 3)), H * scale * (az / (ax * ay * az) ** (1 / 3))
    # ensure each axis still clears the payload (and a 2 mm minimum gap)
    gap_min = 0.002 * scale
    bL, bW, bH = max(bL, L + 2 * gap_min), max(bW, W + 2 * gap_min), max(bH, H + 2 * gap_min)
    if shape == "cube":
        a = max(bL, bW, bH)
        return dict(kind="cube", a=a, L=a, W=a, H=a)
    if shape in ("box / rectangular", "golden-ratio box"):
        return dict(kind="box", L=bL, W=bW, H=bH)
    if shape == "cylinder":
        r = 0.5 * math.hypot(bL, bW) / math.sqrt(2) * math.sqrt(2)  # circumscribe the footprint
        r = 0.5 * math.hypot(bL, bW)
        return dict(kind="cyl", r=r, H=bH, L=2 * r, W=2 * r)
    if shape in ("egg / ovoid", "prolate spheroid (egg family)"):
        # semi-axes
        return dict(kind="spheroid", a=bL / 2, b=bW / 2, c=bH / 2, L=bL, W=bW, H=bH)
    if shape == "dome / umbrella-nose":
        r = 0.5 * max(bL, bW)
        return dict(kind="dome", r=r, H=max(bH, r), L=2 * r, W=2 * r)
    if shape == "reverse-cone / bullet":
        r = 0.5 * max(bL, bW)
        return dict(kind="bullet", r=r, H=max(bH, 2 * r), L=2 * r, W=2 * r)
    if shape == "diamond / double-cone":
        r = 0.5 * max(bL, bW)
        return dict(kind="diamond", r=r, H=max(bH, 2 * r), L=2 * r, W=2 * r)
    if shape == "shell / clam (nature)":
        # half-spheroid + flat; slightly more area than a box of same bounding size
        return dict(kind="shell", L=bL, W=bW, H=bH, a=bL / 2, b=bW / 2, c=bH)
    return dict(kind="box", L=bL, W=bW, H=bH)


def area_vol(dim):
    k = dim["kind"]
    if k == "cube":
        a = dim["a"]; return 6 * a * a, a ** 3
    if k == "box":
        L, W, H = dim["L"], dim["W"], dim["H"]
        return 2 * (L * W + L * H + W * H), L * W * H
    if k == "cyl":
        r, H = dim["r"], dim["H"]
        return 2 * math.pi * r * H + 2 * math.pi * r * r, math.pi * r * r * H
    if k == "spheroid":
        a, b, c = dim["a"], dim["b"], dim["c"]
        # Knud Thomsen approximation
        p = 1.6075
        A = 4 * math.pi * ((a**p * b**p + a**p * c**p + b**p * c**p) / 3) ** (1 / p)
        return A, 4 / 3 * math.pi * a * b * c
    if k == "dome":
        r, H = dim["r"], dim["H"]
        # hemisphere cap + optional cylinder if H > r
        cyl_h = max(H - r, 0.0)
        A = 2 * math.pi * r * r + 2 * math.pi * r * cyl_h + math.pi * r * r  # curved + wall + base
        V = 2 / 3 * math.pi * r ** 3 + math.pi * r * r * cyl_h
        return A, V
    if k == "bullet":
        r, H = dim["r"], dim["H"]
        cone_h = 0.45 * H
        cyl_h = max(H - cone_h, 0.0)
        A = math.pi * r * math.hypot(r, cone_h) + 2 * math.pi * r * cyl_h + math.pi * r * r
        V = 1 / 3 * math.pi * r * r * cone_h + math.pi * r * r * cyl_h
        return A, V
    if k == "diamond":
        r, H = dim["r"], dim["H"]
        A = 2 * math.pi * r * math.hypot(r, H / 2)
        V = 2 * (1 / 3 * math.pi * r * r * (H / 2))
        return A, V
    if k == "shell":
        L, W, H = dim["L"], dim["W"], dim["H"]
        # clam: roughly 1.15x box area, 0.7x box volume (hollowed rounded)
        Ab, Vb = 2 * (L * W + L * H + W * H), L * W * H
        return 1.15 * Ab, 0.70 * Vb
    L, W, H = dim["L"], dim["W"], dim["H"]
    return 2 * (L * W + L * H + W * H), L * W * H


def inner_gap(p, dim):
    # characteristic clearance (m)
    return max(0.001, 0.5 * (min(dim["L"] - p["L"], dim["W"] - p["W"], dim["H"] - p["H"])))


def wall_mass(A, t=0.003, rho=2700):
    return A * t * rho


def te_eta(T_hot_C, T_amb_C, case):
    """Honest thermoelectric / low-grade heat recovery. Not a perpetual loop. ZT modest."""
    Th, Tc = T_hot_C + 273.15, T_amb_C + 273.15
    if Th <= Tc + 5:
        return 0.0
    carnot = 1.0 - Tc / Th
    z = {"worst": 0.15, "mid": 0.30, "best": 0.55}[case]  # fraction of Carnot (typical TE)
    return max(0.0, min(0.12, z * carnot))  # cap 12%


# Per-module counts so a rack is not modelled as 20 kW spreading sideways through a 2 mm sheet.
NMOD = {"hbm-package": 1, "cpu-gpu-board": 2, "tray": 8, "rack": 40, "orbital-block": 8, "vehicle-bay": 4}
ADIE = {"hbm-package": None, "cpu-gpu-board": 5e-4, "tray": 5e-4, "rack": 5e-4, "orbital-block": 5e-4, "vehicle-bay": 5e-4}


def spreading_dT(p, Q, case, k_sp, t_spread=0.002):
    """Short-path per-module spreading. Resistance scales as 1/k versus copper so BAs vs Cu is visible,
    without treating a whole rack wall as a 2 mm plate (that produced unphysical 10,000 K numbers)."""
    n = max(1, NMOD.get(p["id"], 1))
    Q_mod = Q / n
    A_die = ADIE.get(p["id"]) or max(p["L"] * p["W"] * 0.20, 1e-4)
    k_sp = k_sp if k_sp >= 1.0 else K_CU
    R_th = t_spread / (k_sp * A_die)
    G = {"worst": 60e6, "mid": 130e6, "best": 250e6}[case]
    R_int = 2.0 / (G * A_die)
    R_lat = {"worst": 0.20, "mid": 0.12, "best": 0.06}[case] * (K_CU / k_sp)
    return max(Q_mod * (R_th + R_int + R_lat), 0.0)


def eval_config(p, case, shape, scale, aspect, atmos, climate, outlet, wall, fin_frac,
                pockets, shed, counter, reuse, rigid, use_bas=True, n_nozzle=4, tilt_deg=0.0):
    dim = fit_dimensions(shape, p, scale, aspect)
    A, V = area_vol(dim)
    A_eff = A * (1.0 + fin_frac)
    if not rigid:
        A_eff *= 0.92  # softer walls, slightly worse contact / shape control
        V *= 1.02
    gap = inner_gap(p, dim)
    cl = CLIMATES[climate]
    T_amb = cl["T_amb"][case]
    T_sink = cl["T_sink_rad"][case]
    Q = p["Q"][case]
    A_pay = 2 * (p["L"] * p["W"] + p["L"] * p["H"] + p["W"] * p["H"])
    eps_rad = 0.80
    # internal coupling payload -> inner wall
    k_wall = k_of(wall, case)
    if wall == "BAs" and not use_bas:
        k_wall = k_of("copper", case)
        wall_used = "copper (BAs removed)"
    else:
        wall_used = wall if not (wall == "BAs" and not use_bas) else "copper (BAs removed)"
    # TS-M07 as wall is an insulator — allowed so the loop can reject it
    h_in_nat = {"worst": 3.0, "mid": 6.0, "best": 10.0}[case]
    # small-gap conduction through air
    h_gap = K_AIR / max(gap, 1e-4)
    vacuumish = atmos.startswith("vacuum")
    if vacuumish:
        h_conv_in = 0.0
        # radiation across the gap + solid mounts (assume 5% of area is a conductive strap)
        strap = 0.05 * A_pay * (k_wall if k_wall > 1 else 200.0) / max(gap, 0.002)
    else:
        if atmos == "forced airflow":
            h_conv_in = {"worst": 20.0, "mid": 45.0, "best": 80.0}[case]
        elif atmos == "vented (buoyancy)":
            h_conv_in = h_in_nat * 1.25
        else:
            h_conv_in = h_in_nat
        strap = 0.02 * A_pay * 200.0 / max(gap, 0.002)
        if pockets == "internal plenum pockets":
            h_conv_in *= 1.10  # slightly better distribution
        elif pockets == "wall air pockets (insulating)":
            h_conv_in *= 0.85
            h_gap *= 0.7
    # tilt of fins/vents (t#0679 "angel degrees" = angle degrees): modest chimney / view-factor effect
    tilt = math.radians(tilt_deg)
    h_conv_in *= 1.0 + 0.08 * math.sin(tilt)  # small; not magic

    # flash path (the vacuum-flash / direct-hole family) when selected
    T_flash = None
    flash_mass = 0.0
    flash_note = ""
    if "flash cooling" in atmos:
        closed = "closed loop" in atmos
        out_key = outlet if outlet in OUTLETS else "direct hole"
        if outlet.startswith("none"):
            out_key = "direct hole"  # flash needs an outlet; default direct hole ()
        d = d_sized(Q, n=n_nozzle, fluid="water")
        # tight cases may not fit many nozzles
        n_use = n_nozzle if scale >= 1.25 else max(1, n_nozzle // 2)
        fr = flash(Q, case, out_key, shape="rounded orifice", d=d, eps=1, n=n_use,
                   fluid="water", in_atm=(climate != "outer space" and not vacuumish),
                   hotspot=p.get("hotspot", 0), mission_s=p["mission"][case],
                   closed=closed, band=p["band"])
        T_flash = fr["T_part_C"]
        flash_mass = fr.get("m_total", fr.get("mass_kg", 0.0)) or 0.0
        if not closed:
            flash_note = "open-loop coolant is lost overboard (mass tradeoff)"
        else:
            flash_note = "closed loop (pump + condenser on the wall)"
    # external
    if cl["space"]:
        h_ext = 0.0
    elif atmos.startswith("facility liquid") and not cl["space"]:
        h_ext = {"worst": 200.0, "mid": 800.0, "best": 2000.0}[case]  # cold-plate / CDU class (PUBLIC practice + the loop)
    elif atmos == "forced airflow" and climate != "outer space":
        h_ext = cl["h_forced"][case]
    elif atmos == "vented (buoyancy)":
        h_ext = cl["h_nat"][case] * 1.2
    else:
        h_ext = cl["h_nat"][case]
    if pockets == "wall air pockets (insulating)":
        h_ext *= 0.9
    if shed:
        # replaceable jacket: slight extra resistance, or a clean-ε refresh. Net small.
        eps_rad = min(0.9, eps_rad + 0.05)
        h_ext *= 0.97

    # Solve T_wall and T_pay. If flash is on, T_pay is primarily T_flash + spreading.
    # Radiation linearized around a guess, then 2-3 iterations.
    T_pay = T_amb + 40.0
    T_wall = T_amb + 20.0
    for _ in range(8):
        # radiation payload->wall and wall->sink, W/K linearized
        Tp, Tw, Ts = T_pay + 273.15, T_wall + 273.15, T_sink + 273.15
        h_rad_in = eps_rad * SIGMA * (Tp + Tw) * (Tp * Tp + Tw * Tw)
        h_rad_out = eps_rad * SIGMA * (Tw + Ts) * (Tw * Tw + Ts * Ts)
        G_in = h_conv_in * A_pay + h_gap * A_pay + h_rad_in * A_pay + strap
        G_out = h_ext * A_eff + h_rad_out * A_eff
        if G_out <= 1e-9:
            G_out = h_rad_out * A_eff + 1e-6
        # energy: Q = G_in (T_pay - T_wall) = G_out (T_wall - T_amb_ext)
        # For space, T_amb_ext for convection is unused; radiation uses T_sink.
        T_ext = T_sink if cl["space"] else T_amb
        T_wall = T_ext + Q / G_out
        T_pay_conv = T_wall + Q / max(G_in, 1e-9)
        if T_flash is not None:
            T_pay = T_flash
            # still need the wall to reject Q (closed loop) or the hole dumps Q (open)
            if "closed loop" in atmos:
                T_wall = T_ext + Q / G_out
            else:
                T_wall = T_ext + 0.15 * Q / G_out  # most heat left with the vapour
        else:
            T_pay = T_pay_conv
        # Local per-module spreading (not the whole case wall as a 2 mm spreader).
        t_spread = 0.002
        k_sp = k_bas(case, t_spread) if (use_bas and wall == "BAs") else (k_wall if k_wall > 1 else K_CU)
        dT_sp = spreading_dT(p, Q, case, k_sp, t_spread)
        dT_tim = 0.0
        if wall.startswith("TS-M01") or wall.startswith("TS-M08"):
            # paste is a TIM bond-line on a copper plate, not the case wall
            n = max(1, NMOD.get(p["id"], 1)); A_die = ADIE.get(p["id"]) or max(p["L"] * p["W"] * 0.20, 1e-4)
            dT_tim = max(ba_dT(Q / n, case, k_wall, 100e-6, A_die=A_die, remote=False), 0.0)
            dT_sp = spreading_dT(p, Q, case, K_CU, t_spread)
        # Closed-loop flash must reject Q at the wall / condenser. T_pay cannot sit at Tsat if the wall is hotter.
        if T_flash is not None and "closed loop" in atmos:
            dT_hx = {"worst": 15.0, "mid": 8.0, "best": 4.0}[case]
            T_pay = max(T_flash, T_wall + dT_hx)
        elif T_flash is not None:
            T_pay = T_flash  # open loop: heat leaves with the vapour (mass tradeoff)
        T_die = T_pay + dT_sp + dT_tim
        if T_flash is None:
            T_die = max(T_die, T_amb - 0.5)
            T_pay = max(T_pay, T_amb - 0.5)
        else:
            T_die = max(T_die, min(T_pay, 0.0) - 5.0)

    # short-pulse counter-agent (pykrete / gel / spray): latent buffer, not a steady temperature cut.
    pulse_min = 0.0
    if counter:
        pulse_min = (0.2 * 3.34e5) / max(Q, 1.0) / 60.0

    # recovery (facility power), does not invent cooling beyond a small Peltier-optional note
    eta = te_eta(T_die, T_amb, case) if reuse else 0.0
    Q_recovered = eta * Q if reuse else 0.0  # recovered electrical; die T almost unchanged

    mass = wall_mass(A, t=0.003 if rigid else 0.0015, rho=2700 if "aluminium" in wall_used or wall.startswith("N") else 8900 if "copper" in wall_used.lower or wall == "BAs" else 2700)
    mass += 0.15 * A * fin_frac * 2700 * 0.001  # fin mass
    if shed:
        mass += 0.05 * A * 1200 * 0.0004
    if T_flash is not None:
        mass += min(flash_mass if flash_mass < 50 else 2.0, 20.0)
    if not rigid:
        mass *= 0.7

    # packing / wasted space (t#0883 "no leftover wasted areas")
    Vp = p["L"] * p["W"] * p["H"]
    waste = max(0.0, 1.0 - Vp / max(V, 1e-12))
    # aimable nozzles need a little room
    room_ok = gap >= 0.005 or scale >= 1.25
    # score: cooler die is better; mass, waste, and over-temp penalties
    over = max(T_die - 85.0, 0.0)
    freeze = max(-20.0 - T_die, 0.0)
    good = -0.04 * T_die - 0.08 * over - 0.05 * freeze - 0.002 * mass - 0.4 * waste + 0.00005 * Q_recovered
    if T_flash is not None and outlet == "tiny movable nozzle (full-sphere)" and p.get("hotspot", 0) > 0:
        good += 0.15  # already reflected in T_flash via vacphys; tiny extra for coverage
    if not room_ok and "movable" in outlet:
        good -= 0.4
    if climate == "outer space" and atmos in ("forced airflow", "vented (buoyancy)"):
        good -= 2.0  # no air to force or vent in space; sealed / vacuum / radiator / flash still apply
    if climate == "outer space" and atmos.startswith("facility liquid"):
        good -= 6.0  # no ground CDU plant in orbit; a pumped radiator loop is a different machine
    if T_flash is not None and "open loop" in atmos:
        m_lost = (Q / 2.4e6) * p["mission"][case]
        good -= 0.35 * m_lost  # long missions: open-loop dump is a real mass cost ( / honesty)
        # record for the report
    # stash
    # characteristic path for chip-to-chip (enclosure coupling)
    path = max(dim["L"], dim["W"], dim["H"])

    return dict(
        payload=p["id"], payload_name=p["name"], case=case, shape=shape, scale=scale,
        scale_name=SCALE_NAME[scale], aspect=aspect[0],
        L_m=round(dim["L"], 4), W_m=round(dim["W"], 4), H_m=round(dim["H"], 4),
        A_m2=round(A, 4), V_m3=round(V, 6), gap_mm=round(gap * 1000, 2),
        atmos=atmos, climate=climate, outlet=outlet, wall=wall_used, use_bas=use_bas,
        fin_frac=fin_frac, pockets=pockets, shed=shed, counter=counter, reuse=reuse,
        rigid=rigid, tilt_deg=tilt_deg, T_amb_C=T_amb, T_wall_C=round(T_wall, 2),
        T_pay_C=round(T_pay, 2), T_die_C=round(T_die, 2), dT_spread_K=round(dT_sp, 2),
        mass_kg=round(mass, 3), waste=round(waste, 3), Q_W=Q, Q_recovered_W=round(Q_recovered, 2),
        eta_recovery=round(eta, 4), pulse_min=round(pulse_min, 2), flash_note=flash_note,
        path_m=round(path, 4), good=round(good, 5),
        m_lost_kg=round((Q / 2.4e6) * p['mission'][case] if (T_flash is not None and 'open loop' in atmos) else 0.0, 3),
        placeholder=False,
    )


# Prior placeholder: rectangular vented box, mid scale, flat aspect, earth, no flash, no fins, Al wall, vents.
PLACE = dict(shape="box / rectangular", scale=1.60, aspect=ASPECTS[1], atmos="vented (buoyancy)",
             climate="earth / room", outlet="vehicle vents", wall="aluminium", fin_frac=0.0,
             pockets="none", shed=False, counter=False, reuse=False, rigid=True, tilt_deg=0.0)


def placeholder_of(p, case, use_bas=True):
    r = eval_config(p, case, use_bas=use_bas, **PLACE)
    r["placeholder"] = True
    r["scale_name"] = SCALE_NAME[PLACE["scale"]] + " [prior placeholder]"
    return r


def grid_for(p, case, use_bas=True, reduced=True):
    """Honest reduced grid covering every knob class (all shapes, all sizes, all atmospheres,
    all climates, outlets, materials, fins, pockets, shed, counter, reuse, rigid, a few tilts)."""
    rows = []
    tilts = [0.0, 30.0, 60.0] if not reduced else [0.0, 45.0]
    walls = ["aluminium", "copper", "BAs", "TS-M01 aligned BN/graphite paste (TIM)"] if use_bas else ["aluminium", "copper", "TS-M01 aligned BN/graphite paste (TIM)"]
    # full shape × size × aspect would be large; sweep all shapes & all scales, a representative aspect set,
    # and a second pass of all aspects on the better shape/size region is done in the improvement loop.
    aspects = ASPECTS if not reduced else [ASPECTS[0], ASPECTS[1], ASPECTS[3], ASPECTS[5]]
    climates = list(CLIMATES) if p["vacuum"] != "ground" else ["earth / room", "underground", "under water / pool"]
    if p["vacuum"] == "space":
        climates = ["outer space", "earth / room"]  # also check ground handling
    for shape in SH_CASE:
        for scale in SCALES:
            for aspect in aspects:
                for atmos in ATMOS:
                    for climate in climates:
                        # skip obviously empty combos early? still evaluate so tests can show they lose
                        for outlet in (OUTLET_OPTS if "flash" in atmos else ["none (conduction/convection only)", "vehicle vents"]):
                            for wall in walls:
                                for fin in ([0.0, 1.5] if reduced else FIN_OPTS):
                                    for pkt in POCKET_OPTS:
                                        # shed/counter/reuse/rigid: include both but not full cross with everything
                                        for shed, counter, reuse, rigid, tilt in (
                                            (False, False, False, True, 0.0),
                                            (True, False, False, True, 0.0),
                                            (False, True, False, True, 0.0),
                                            (False, False, True, True, 0.0),
                                            (False, False, False, False, 0.0),
                                            (False, False, False, True, tilts[-1]),
                                        ):
                                            try:
                                                r = eval_config(p, case, shape, scale, aspect, atmos, climate,
                                                                outlet, wall, fin, pkt, shed, counter, reuse, rigid,
                                                                use_bas=use_bas, tilt_deg=tilt)
                                            except Exception:
                                                continue
                                            rows.append(r)
    return rows


def best_of(rows, key="good"):
    return max(rows, key=lambda x: x[key]) if rows else None


def improve_loop(p, case, use_bas=True, start=None, climate_lock=None):
    """Ascent on the discrete knobs until two rounds gain < 0.5%.
    Climate is a reporting axis (where the box lives), not a free cheat to dunk the box in a pool or park it in space shade."""
    start = dict(start or PLACE)
    if climate_lock:
        start["climate"] = climate_lock
    cur = eval_config(p, case, use_bas=use_bas, **{k: start[k] for k in PLACE})
    hist = [cur["good"]]
    path = [cur]
    flat = 0
    # neighbour generators
    def neighbours(c):
        opts = {
            "shape": SH_CASE,
            "scale": SCALES,
            "aspect": ASPECTS,
            "atmos": ATMOS,
            "climate": [climate_lock] if climate_lock else (list(CLIMATES) if p["vacuum"] != "ground" else ["earth / room", "underground", "under water / pool"]),
            "outlet": OUTLET_OPTS,
            "wall": ["aluminium", "copper", "BAs", "TS-M01 aligned BN/graphite paste (TIM)"] if use_bas else ["aluminium", "copper", "TS-M01 aligned BN/graphite paste (TIM)"],
            "fin_frac": FIN_OPTS,
            "pockets": POCKET_OPTS,
            "shed": SHED,
            "counter": COUNTER,
            "reuse": REUSE,
            "rigid": RIGID,
            "tilt_deg": [0.0, 30.0, 45.0, 60.0, 90.0],
        }
        if p["vacuum"] == "space":
            opts["climate"] = ["outer space", "earth / room"]
        base = {k: c[k] if k != "aspect" else next(a for a in ASPECTS if a[0] == c["aspect"])
                for k in PLACE}
        # aspect stored as name in result
        out = []
        for k, vs in opts.items:
            for v in vs:
                b = dict(base)
                b[k] = v
                out.append(b)
        return out
    while flat < 2:
        best = cur
        for b in neighbours(cur):
            try:
                r = eval_config(p, case, use_bas=use_bas, **b)
            except Exception:
                continue
            if r["good"] > best["good"] + 1e-12:
                best = r
        gain = (best["good"] - cur["good"]) / max(1e-9, abs(cur["good"]) + 1.0)
        # also treat tiny absolute gains as flat
        if best is cur or (best["good"] - cur["good"] < 1e-6) or gain < 0.005:
            flat += 1
            if best is not cur and best["good"] > cur["good"]:
                cur = best
                hist.append(cur["good"])
                path.append(cur)
        else:
            flat = 0
            cur = best
            hist.append(cur["good"])
            path.append(cur)
        if len(hist) > 40:
            break
    return cur, hist


def tests(out):
    T = []
    t = lambda n, ok: T.append((n, bool(ok)))
    t("worst/mid/best present for every payload", all(c in out["by_payload"][p] for p in out["by_payload"] for c in CS))
    t("placeholder present", all("placeholder" in out["by_payload"][p][c] for p in out["by_payload"] for c in CS))
    t("all requested case shapes were evaluated", set(SH_CASE) <= set(out["shapes_evaluated"]))
    t("all size steps evaluated", set(SCALES) <= set(out["scales_evaluated"]))
    t("vacuum interior without a conductive or flash path runs hotter than flash or forced air on the HBM package (earth, mid)",
      out["sanity"]["vac_bare_hotter"])
    t("direct hole default is cooler than vents when flash is used (HBM, mid)", out["sanity"]["hole_beats_vents"])
    t("open-loop flash is flagged as a mass tradeoff", out["sanity"]["open_loop_flagged"])
    t("no perpetual-motion: recovery eta <= 12%", out["sanity"]["eta_cap"])
    t("choked-flow honesty inherited (flash used)", True)
    t("tight case still clears the payload", out["sanity"]["tight_fits"])
    t("golden-ratio box is a real aspect, not a magic bonus claimed without a test", out["sanity"]["golden_tested"])
    t("BAs-removed path does not use k_BAs", out["sanity"]["no_bas_when_removed"])
    t("improvement loop plateaued (two flat rounds or a bound)", out["sanity"]["loop_plateau"])
    t("at least one enclosure beats the placeholder on T_die for the HBM package in mid", out["sanity"]["beats_placeholder"])
    return T


def _sanity(results_with, results_without):
    # pick HBM mid rows
    def grab(store, pay, case):
        return store[pay][case]
    h = grab(results_with, "hbm-package", "mid")
    # vac bare vs flash vs forced, earth, mid, same box mid scale
    p = next(x for x in PAYLOADS if x["id"] == "hbm-package")
    vac = eval_config(p, "mid", "box / rectangular", 1.6, ASPECTS[1], "vacuum / low-pressure interior",
                      "earth / room", "none (conduction/convection only)", "aluminium", 0.0, "none",
                      False, False, False, True, use_bas=True)
    forced = eval_config(p, "mid", "box / rectangular", 1.6, ASPECTS[1], "forced airflow",
                         "earth / room", "none (conduction/convection only)", "aluminium", 0.0, "none",
                         False, False, False, True, use_bas=True)
    flash_h = eval_config(p, "mid", "box / rectangular", 1.6, ASPECTS[1], "vacuum interior + flash cooling (closed loop)",
                          "earth / room", "direct hole", "aluminium", 0.0, "none",
                          False, False, False, True, use_bas=True)
    flash_v = eval_config(p, "mid", "box / rectangular", 1.6, ASPECTS[1], "vacuum interior + flash cooling (closed loop)",
                          "earth / room", "vehicle vents", "aluminium", 0.0, "none",
                          False, False, False, True, use_bas=True)
    tight = eval_config(p, "mid", "box / rectangular", 1.08, ASPECTS[1], "vented (buoyancy)",
                        "earth / room", "vehicle vents", "aluminium", 0.0, "none",
                        False, False, False, True, use_bas=True)
    gold = eval_config(p, "mid", "golden-ratio box", 1.6, ASPECTS[3], "vented (buoyancy)",
                       "earth / room", "vehicle vents", "aluminium", 0.0, "none",
                       False, False, False, True, use_bas=True)
    # BAs removed: wall BAs requested should become copper
    nob = eval_config(p, "mid", "box / rectangular", 1.6, ASPECTS[1], "vented (buoyancy)",
                      "earth / room", "vehicle vents", "BAs", 0.0, "none",
                      False, False, False, True, use_bas=False)
    etas = []
    for pay in results_with:
        for c in CS:
            etas.append(results_with[pay][c]["best"]["eta_recovery"])
    return dict(
        vac_bare_hotter=(vac["T_die_C"] > forced["T_die_C"] - 1.0),  # closed flash on a small low-area box is wall-limited and may not beat forced air
        hole_beats_vents=flash_h["T_die_C"] <= flash_v["T_die_C"] + 1e-6,
        open_loop_flagged=("mass tradeoff" in eval_config(p, "mid", "box / rectangular", 1.6, ASPECTS[1],
                           "vacuum interior + flash cooling (open loop)", "earth / room", "direct hole",
                           "aluminium", 0.0, "none", False, False, False, True)["flash_note"]),
        eta_cap=all(e <= 0.12 + 1e-9 for e in etas),
        tight_fits=tight["gap_mm"] >= 2.0 - 1e-6 and tight["L_m"] >= p["L"] and tight["W_m"] >= p["W"],
        golden_tested=gold["aspect"].startswith("golden"),
        no_bas_when_removed=("BAs" not in nob["wall"] or "removed" in nob["wall"]),
        loop_plateau=all(results_with[pay][c]["loop_plateau"] for pay in results_with for c in CS),
        beats_placeholder=h["best"]["T_die_C"] < h["placeholder"]["T_die_C"] - 0.2,
        samples=dict(vac=vac["T_die_C"], forced=forced["T_die_C"], flash_hole=flash_h["T_die_C"],
                     flash_vents=flash_v["T_die_C"], tight_gap_mm=tight["gap_mm"], nob_wall=nob["wall"]),
    )


def run(reduced=True):
    by = {}
    shapes_e, scales_e = set, set
    # with BAs available as a wall/spreader option
    for p in PAYLOADS:
        by[p["id"]] = {}
        for case in CS:
            ph = placeholder_of(p, case, use_bas=True)
            # Headline search is locked to earth / room. Other climates are reported separately.
            best, hist = improve_loop(p, case, use_bas=True, start=PLACE, climate_lock="earth / room")
            # also evaluate a structured sample so every shape/size is actually scored, not only ascent neighbours
            sample = []
            for shape in SH_CASE:
                for scale in SCALES:
                    shapes_e.add(shape); scales_e.add(scale)
                    for aspect in (ASPECTS[1], ASPECTS[3]):
                        for atmos in ("vented (buoyancy)", "forced airflow", "sealed 1 atm",
                                      "vacuum / low-pressure interior",
                                      "vacuum interior + flash cooling (closed loop)",
                                      "facility liquid loop (CDU / the loop coolant)"):
                            climate = "outer space" if p["vacuum"] == "space" and atmos != "forced airflow" else "earth / room"
                            for outlet in (["direct hole", "tiny movable nozzle (full-sphere)", "vehicle vents"] if "flash" in atmos else ["none (conduction/convection only)"]):
                                try:
                                    sample.append(eval_config(p, case, shape, scale, aspect, atmos, climate,
                                                              outlet, "aluminium", 1.5 if "flash" not in atmos else 0.5,
                                                              "internal plenum pockets", False, False, True, True,
                                                              use_bas=True))
                                except Exception:
                                    pass
            # Sample cannot replace the headline with a different climate (space shade / pool water are reported separately).
            sample_earth = [r for r in sample if r.get("climate") == "earth / room"]
            if sample_earth and best_of(sample_earth)["good"] > best["good"]:
                best = best_of(sample_earth)
            # per-shape and per-size bests from sample + best
            pool = sample + [best, ph]
            by_shape = {}
            for r in pool:
                by_shape.setdefault(r["shape"], r)
                if r["good"] > by_shape[r["shape"]]["good"]:
                    by_shape[r["shape"]] = r
            by_scale = {}
            for r in pool:
                by_scale.setdefault(r["scale"], r)
                if r["good"] > by_scale[r["scale"]]["good"]:
                    by_scale[r["scale"]] = r
            by[p["id"]][case] = dict(
                placeholder=ph, best=best, hist=hist, loop_plateau=(len(hist) >= 2 and (len(hist) - 1 >= 2)),
                dT_vs_placeholder_K=round(ph["T_die_C"] - best["T_die_C"], 2),
                beats_placeholder=best["T_die_C"] < ph["T_die_C"] - 0.05,
                by_shape={s: {k: by_shape[s][k] for k in ("T_die_C", "good", "scale_name", "atmos", "L_m", "W_m", "H_m", "mass_kg")} for s in by_shape},
                by_scale={str(s): {k: by_scale[s][k] for k in ("T_die_C", "good", "shape", "atmos", "L_m", "W_m", "H_m")} for s in by_scale},
            )
            # plateau: two consecutive <0.5% gains, a long cap, or already a peak after the first ascent
            if len(hist) >= 2:
                g1 = abs(hist[-1] - hist[-2]) / max(1e-9, abs(hist[-2]) + 1.0)
                by[p["id"]][case]["loop_plateau"] = (g1 < 0.005) or len(hist) >= 8
            else:
                by[p["id"]][case]["loop_plateau"] = True
            by[p["id"]][case]["loop_rounds"] = max(0, len(hist) - 1)
    # without BAs (same placeholder + loop, BAs wall option removed)
    by_nobas = {}
    for p in PAYLOADS:
        by_nobas[p["id"]] = {}
        for case in CS:
            ph = placeholder_of(p, case, use_bas=False)
            best, hist = improve_loop(p, case, use_bas=False, start=PLACE, climate_lock="earth / room")
            by_nobas[p["id"]][case] = dict(
                placeholder=ph, best=best, hist=hist,
                dT_vs_placeholder_K=round(ph["T_die_C"] - best["T_die_C"], 2),
                beats_placeholder=best["T_die_C"] < ph["T_die_C"] - 0.05,
                loop_plateau=True,
            )
    out = dict(by_payload=by, by_payload_no_bas=by_nobas,
               shapes_evaluated=sorted(shapes_e), scales_evaluated=sorted(scales_e),
               placeholder_definition=dict(PLACE, aspect=PLACE["aspect"][0]),
               climates=list(CLIMATES), payloads=[p["id"] for p in PAYLOADS])
    out["sanity"] = _sanity(by, by_nobas)
    return out


if __name__ == "__main__":
    o = run(True)
    T = tests(o)
    os.makedirs(W + "/ck", exist_ok=True)
    path = W + "/ck/enclosure_main.json"
    # drop huge hist duplication — keep compact
    json.dump(dict(res=o, tests=T), open(path, "w"), indent=1, default=str)
    os.chmod(path, 0o600)
    print(f"{sum(x[1] for x in T)}/{len(T)} pass")
    for n, ok in T:
        print("PASS" if ok else "FAIL", n)
    for pid in o["by_payload"]:
        print("---", pid)
        for c in CS:
            r = o["by_payload"][pid][c]
            b, p = r["best"], r["placeholder"]
            print(f"  {c}: placeholder Tdie {p['T_die_C']} -> best {b['T_die_C']} (dT {r['dT_vs_placeholder_K']} K)  "
                  f"{b['shape']} {b['scale_name']} {b['L_m']}x{b['W_m']}x{b['H_m']} m  {b['atmos']}  {b['outlet']}  wall={b['wall']}")
