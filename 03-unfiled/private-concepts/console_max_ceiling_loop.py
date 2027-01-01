#!/usr/bin/env python3
"""C-tier max-ceiling improvement and stress-test loop for the offline-first console ecosystem.
Private. Ordinary commercial physics and hardware only. No claim text. Loss-coefficient and
lumped-parameter screens, not CFD, not a prototype test, not a lab measurement.
Tags: [PUBLISHED] literature or standards value, [MODELED] model output, [DERIVED] arithmetic
from tagged inputs, [ASSUMED] chosen input to be replaced by a measurement.
Reuses geometry and air model from console_heatfirst_vent_mesh_study.py (locked baseline:
5 exhaust walls, 12 deg ceiling, 125.76 mm tall, +25% band, 65% open nylon mesh, 45 deg louvers).
Run: python3 console_max_ceiling_loop.py
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import console_heatfirst_vent_mesh_study as hv

P = print
G = 9.80665  # m/s^2 [PUBLISHED]
KEY = []     # (loop, text)
LEFT = []    # (loop, text)
RES = {}


def meets(good):
    return "inside target" if good else "outside target"


def h2(t):
    P("")
    P("## " + t)


def h3(t):
    P("")
    P("### " + t)


def key(loop, text):
    KEY.append((loop, text))


def left(loop, text):
    LEFT.append((loop, text))


# =====================================================================================
# LOOP 1 - thermal, dust, acoustic, Qi isolation, cartridge seal and rattle
# =====================================================================================
RHO, CP = hv.RHO_AIR, hv.CP_AIR
T_AMB = 25.0                 # C room air [ASSUMED]
Q18 = hv.flow_m3s(350.0)     # m3/s at 350 W and 18 K [DERIVED]
CFG = (5, 12.0, 5.76, 1.25, "B65", 0.10)   # locked chassis, 10% cartridge frame loss [ASSUMED, prior study]

FANS = {
    "180 mm axial":         dict(pmax=12.0, qmax=0.060, dia=180.0, thick=25.0),
    "200 mm axial":         dict(pmax=12.0 * (200.0 / 180.0) ** 2, qmax=0.060 * (200.0 / 180.0) ** 3, dia=200.0, thick=30.0),
    "180 mm radial blower": dict(pmax=60.0, qmax=0.040, dia=180.0, thick=40.0),
}


def sys_dp(Q, mesh_clog, intake_clog, core_extra):
    n, th, eh, sc, med, fr = CFG
    s = hv.model(Q, n, th, eh, sc, med, fr)
    tot = s["total"]
    if mesh_clog > 0:
        a_open = 0.65 * (1.0 - mesh_clog)
        ks, _ = hv.k_screen(a_open, s["v_gross"], hv.NY_WIRE)
        tot += ks * hv.qdyn(s["v_gross"]) - s["media"]
    if intake_clog > 0:
        tot += s["intake"] * (1.0 / (1.0 - intake_clog) ** 2 - 1.0)
    tot += core_extra * (Q / Q18) ** 2
    return tot


def fan_dp(fan, r, Q):
    qm = fan["qmax"] * r
    if Q >= qm:
        return -1.0
    return fan["pmax"] * r * r * (1.0 - (Q / qm) ** 2)


def op_point(fan, r, f):
    lo, hi = 0.0, fan["qmax"] * r
    for _ in range(120):
        mid = 0.5 * (lo + hi)
        if fan_dp(fan, r, mid) > f(mid):
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def t_exh(watts, Q):
    return T_AMB + watts / (RHO * CP * Q)


def cfm(Q):
    return Q * 2118.88


def loop1():
    h2("LOOP 1 - Thermal, dust and acoustic max-ceiling (5-wall, 12 deg, 125.76 mm hex chassis)")
    ce = hv.ceiling(12.0, 5.76)
    P(f"Baseline pulled from the locked study module: 5 exhaust walls, 12.0 deg, outer height {ce['h_out']:.2f} mm, band {ce['band'] * 1.25:.3f} mm (+25%), nylon 65% open, 45 deg louvers, 10% cartridge frame loss [ASSUMED]. Modeled vent-path pressure at 350 W / 18 K including the 10% cartridge frame loss: {sys_dp(Q18, 0, 0, 0):.4f} Pa [MODELED] (the earlier study's 1.6858 Pa excluded frame loss); flow {Q18 * 1000:.3f} L/s = {cfm(Q18):.2f} CFM [DERIVED].")
    P(f"Room air {T_AMB:.1f} C [ASSUMED]. Targets [ASSUMED, inside the brief's 45-55 C plenum range]: exhaust air <= 50.0 C at 350 W sustained, <= 55.0 C at the 420 W transient.")
    Qreq = max(350.0 / (RHO * CP * 25.0), 420.0 / (RHO * CP * 30.0))
    P(f"Air flow needed for both targets: {350.0 / (RHO * CP * 25.0) * 1000:.3f} L/s (350 W) and {420.0 / (RHO * CP * 30.0) * 1000:.3f} L/s (420 W); binding value {Qreq * 1000:.3f} L/s = {cfm(Qreq):.2f} CFM [DERIVED].")
    h3("1.1 Hidden assumption in the vent model: the core (fin stack / PN-3 radiator) resistance")
    P(f"The vent study's core lump is only {hv.CORE_REF_DP:.4f} Pa at 350 W / 18 K [MODELED]. A real fin stack or a PN-3 radiator drops far more. Three core cases are run, added on top of the vent model and scaled with flow squared [ASSUMED]: model-only 0.0 Pa, mid 8.0 Pa, dense 20.0 Pa extra at 350 W / 18 K flow. Mid is the working case.")
    P("Fan curves are generic quadratic P-Q curves at 100% speed [ASSUMED]: 180 mm axial Pmax 12.0 Pa, Qmax 0.0600 m3/s; 200 mm axial from the 180 mm values by fan affinity scaling at equal rpm (Q ~ D^3, P ~ D^2) [PUBLISHED law, DERIVED values]; 180 mm radial blower Pmax 60.0 Pa, Qmax 0.0400 m3/s [ASSUMED]. Real axial curves have a stall dip that this shape ignores.")
    P(f"200/180 scaling factors: flow x{(200.0 / 180.0) ** 3:.4f}, pressure x{(200.0 / 180.0) ** 2:.4f} [DERIVED].")
    clogs = [("clean", 0.0, 0.0), ("mesh 30% clogged", 0.30, 0.0), ("mesh + intake filter 30% clogged", 0.30, 0.30)]
    cores = [0.0, 8.0, 20.0]
    P("")
    P("| Fan | Core extra | Dust state | Operating flow [MODELED] | Exhaust at 350 W [MODELED] | Exhaust at 420 W [MODELED] | 350 W target | 420 W target |")
    P("|---|---|---|---|---|---|---|---|")
    rows = {}
    for fn, fan in FANS.items():
        for ce_ in cores:
            for cn, mc, ic in clogs:
                Q = op_point(fan, 1.0, lambda q: sys_dp(q, mc, ic, ce_))
                t350, t420 = t_exh(350.0, Q), t_exh(420.0, Q)
                rows[(fn, ce_, cn)] = (Q, t350, t420)
                P(f"| {fn} | {ce_:.1f} Pa | {cn} | {Q * 1000:.3f} L/s ({cfm(Q):.2f} CFM) | {t350:.2f} C | {t420:.2f} C | {meets(t350 <= 50.0)} | {meets(t420 <= 55.0)} |")
    RES["l1rows"] = rows
    h3("1.2 Dust sensitivity: how much flow does 30% clogging cost")
    for fn in FANS:
        for ce_ in cores:
            q0 = rows[(fn, ce_, "clean")][0]
            q1 = rows[(fn, ce_, "mesh 30% clogged")][0]
            q2 = rows[(fn, ce_, "mesh + intake filter 30% clogged")][0]
            P(f"- {fn}, core {ce_:.1f} Pa: flow loss mesh-only {(1 - q1 / q0) * 100:.3f}%, mesh + intake {(1 - q2 / q0) * 100:.3f}% [MODELED].")
    P("Reading: with fin-stack-class core resistance the vent mesh is a small share of total pressure, so a clogged mesh matters mostly through the intake filter and through fan stall, not through the louvers themselves.")
    h3("1.3 Minimum fan speed that meets both exhaust targets, worst dust state (mesh + intake 30% clogged)")
    P("Fan law noise delta 50 log10(r) relative to 100% speed [PUBLISHED rule of thumb]; absolute noise of each fan model is not modeled.")
    P("")
    P("| Fan | Core extra | Min speed ratio r [MODELED] | Flow at that speed | Noise vs 100% speed [DERIVED] | Headroom at 55 C exhaust, 100% speed [MODELED] |")
    P("|---|---|---|---|---|---|")
    minr = {}
    for fn, fan in FANS.items():
        for ce_ in cores:
            f = lambda q: sys_dp(q, 0.30, 0.30, ce_)
            q100 = op_point(fan, 1.0, f)
            cap = RHO * CP * q100 * (55.0 - T_AMB)
            if q100 < Qreq:
                P(f"| {fn} | {ce_:.1f} Pa | not reachable at 100% speed | {q100 * 1000:.3f} L/s | n/a | {cap:.1f} W |")
                minr[(fn, ce_)] = None
                continue
            lo, hi = 0.05, 1.0
            for _ in range(80):
                mid = 0.5 * (lo + hi)
                if op_point(fan, mid, f) >= Qreq:
                    hi = mid
                else:
                    lo = mid
            r = hi
            minr[(fn, ce_)] = r
            P(f"| {fn} | {ce_:.1f} Pa | {r:.4f} | {op_point(fan, r, f) * 1000:.3f} L/s | {50.0 * math.log10(r):.2f} dB | {cap:.1f} W |")
    RES["minr"] = minr
    h3("1.4 Fit stack: does the fan physically fit")
    apo = hv.APO_IN
    cart_depth = 12.0
    P(f"Hex inner flat-to-flat {hv.F_IN:.1f} mm, apothem {apo:.2f} mm [DERIVED]. Cartridge depth {cart_depth:.1f} mm [ASSUMED].")
    comp_top = hv.chassis(5.76)["top"] - hv.PLENUM_EDGE - 5.76
    stack = dict(standoff=5.0, pcb=1.6, package=3.0, coldplate=6.0, fins=25.0)
    P(f"Component zone height available below the ceiling plenum: {comp_top:.2f} mm above inner floor [DERIVED]. Center plenum gap above it at 12 deg: {ce['gap_c']:.2f} mm [DERIVED], too thin for any fan, so the fan must live inside the component zone.")
    P("Stack heights [ASSUMED]: board standoff 5.0, PCB 1.6, package 3.0, cold plate/base 6.0, fin stack 25.0 mm.")
    base_h = sum(stack.values())
    for fn, fan in FANS.items():
        need = base_h + fan["thick"]
        diag = fan["dia"] * math.sqrt(2.0)
        gap_wall = apo - cart_depth - diag / 2.0
        gap_round = apo - cart_depth - fan["dia"] / 2.0
        P(f"- {fn}: stack {need:.1f} mm vs {comp_top:.2f} mm available, slack {comp_top - need:+.2f} mm [DERIVED] ({meets(comp_top - need >= 0)}); square frame corner to cartridge face gap {gap_wall:+.2f} mm, round shroud ring gap {gap_round:+.2f} mm [DERIVED].")
    RES["comp_top"] = comp_top
    RES["fit"] = {fn: (comp_top - (base_h + fan["thick"]), apo - cart_depth - fan["dia"] * math.sqrt(2.0) / 2.0, apo - cart_depth - fan["dia"] / 2.0) for fn, fan in FANS.items()}
    RES["gap_c"] = ce["gap_c"]
    h3("1.5 420 W transient buffer")
    m_al, cp_al, t_spk = 1.2, 897.0, 30.0
    vol_L = hv.hex_area(hv.F_IN) * (ce["h_out"] - 2 * hv.T_WALL) / 1e6
    q_mid = rows[("200 mm axial", 8.0, "mesh 30% clogged")][0]
    P(f"Spike 70 W above 350 W for {t_spk:.0f} s [ASSUMED] into a {m_al:.1f} kg aluminum heat-spreading mass [ASSUMED], cp {cp_al:.0f} J/kgK [PUBLISHED, aluminum]: {70.0 * t_spk:.0f} J gives {70.0 * t_spk / (m_al * cp_al):.3f} K rise [DERIVED]. Internal air volume about {vol_L:.2f} L [DERIVED] swaps in {vol_L / 1000.0 / q_mid:.3f} s at mid-case flow [DERIVED], so the air path follows load in well under a second and the spike is a metal-temperature event, not an airflow event.")
    h3("1.6 Top Qi pad thermal isolation (pad <= 38.0 C while plenum is 45-55 C)")
    R_in_conv = 1.0 / 15.0
    layers_base = [("liner 1.5 mm plastic", 1.5e-3, 0.20), ("top skin 2.5 mm plastic", 2.5e-3, 0.20)]
    opts = [
        ("A: liner + skin only", []),
        ("B: + 3.0 mm foam, k 0.035", [("foam", 3.0e-3, 0.035)]),
        ("C: + 3.0 mm aerogel blanket, k 0.020", [("aerogel", 3.0e-3, 0.020)]),
        ("D: + 6.0 mm aerogel blanket, k 0.020", [("aerogel", 6.0e-3, 0.020)]),
    ]
    P(f"Model: plenum air film h 15 W/m2K [ASSUMED] -> liner -> insulation -> top skin -> pad surface node; surface loses heat to room at h_top 5 W/m2K with a phone on the pad (blanketed, low convection) [ASSUMED]; pad area 80 cm^2 [ASSUMED]; Qi transmitter loss from 70% efficiency [ASSUMED], 50% of that loss reaches the surface node [ASSUMED]; layer conductivities [ASSUMED, aerogel blanket value from the low end of commonly listed data, to be confirmed on the actual part]. Qi power levels: 0 W, 5 W, 15 W (15 W is the Qi extended power class headline [PUBLISHED]).")
    A_pad = 80e-4
    h_top = 5.0
    P("")
    P("| Stack | Plenum C | Qi 0 W pad temp [MODELED] | Qi 5 W pad temp [MODELED] | Qi 15 W pad temp [MODELED] | Added center thickness [DERIVED] |")
    P("|---|---|---|---|---|---|")
    padtab = {}
    for name, ins in opts:
        Rs = R_in_conv + sum(t / k for _, t, k in layers_base + ins)
        for tp in (45.0, 50.0, 55.0):
            cells = []
            for qw in (0.0, 5.0, 15.0):
                loss = qw / 0.70 - qw
                inj = 0.5 * loss / A_pad
                tpad = (tp / Rs + T_AMB * h_top + inj) / (1.0 / Rs + h_top)
                cells.append(tpad)
                padtab[(name, tp, qw)] = tpad
            added = sum(t for _, t, _k in ins) * 1000.0
            P(f"| {name} | {tp:.1f} | {cells[0]:.2f} C ({meets(cells[0] <= 38.0)}) | {cells[1]:.2f} C ({meets(cells[1] <= 38.0)}) | {cells[2]:.2f} C ({meets(cells[2] <= 38.0)}) | {added:.1f} mm |")
    RES["padtab"] = padtab
    P("")
    P("Add a lateral heat spreader (thin graphite-class sheet extending past the coil to a perimeter fin ring) as a fix for the Qi self-heating term: effective dissipating area 3.0x the pad [ASSUMED], same h_top.")
    P("")
    P("| Stack with spreader | Plenum C | Qi 5 W pad temp [MODELED] | Qi 15 W pad temp [MODELED] |")
    P("|---|---|---|---|")
    spread = {}
    for name, ins in opts[2:]:
        Rs = R_in_conv + sum(t / k for _, t, k in layers_base + ins)
        for tp in (45.0, 55.0):
            c = []
            for qw in (5.0, 15.0):
                loss = qw / 0.70 - qw
                inj = 0.5 * loss / A_pad
                h_eff = h_top * 3.0
                tpad = (tp / Rs + T_AMB * h_eff + inj) / (1.0 / Rs + h_eff)
                c.append(tpad)
                spread[(name, tp, qw)] = tpad
            P(f"| {name} + spreader | {tp:.1f} | {c[0]:.2f} C ({meets(c[0] <= 38.0)}) | {c[1]:.2f} C ({meets(c[1] <= 38.0)}) |")
    RES["spread"] = spread
    P("Reading: the plenum-to-pad path is fixable with a thin barrier; the pad's own Qi loss heat with a blanketed surface is the larger term and decides the charge-rate ceiling for the 38.0 C target.")
    P("Qi hazard check: any metal (brushed aluminum collar, screws, foil-faced aerogel) inside the coil footprint heats by eddy current and cuts efficiency; keep the barrier non-metallic and the pad center free of metal [PUBLISHED general Qi practice]. Center gap shrinks by the added thickness: 12 deg center gap " + f"{ce['gap_c']:.2f} mm -> {ce['gap_c'] - 3.0:.2f} mm with +3.0 mm [DERIVED].")
    h3("1.7 Pop-out vent cartridge: gasket, magnet retention, leakage, rattle")
    S = hv.S_OUT
    band = ce["band"] * 1.25
    per = 2.0 * (S + band)
    gw, gt = 5.0, 2.0
    A_g = per * gw
    m_c = 0.110
    P(f"Cartridge window {S:.1f} x {band:.2f} mm [DERIVED]; gasket perimeter {per:.1f} mm, width {gw:.1f} mm, free thickness {gt:.1f} mm, area {A_g:.0f} mm^2 [DERIVED/ASSUMED]; cartridge mass {m_c * 1000:.0f} g [ASSUMED]. Closed-cell silicone foam stress at 25% compression [ASSUMED]: soft 8 kPa, medium 20 kPa, firm 45 kPa. Magnet contact pull 6.0 N each against steel strike plates [ASSUMED]; magnets sit on hard-stop bosses so gasket compression is fixed by geometry.")
    P("")
    P("| Gasket | Gasket reaction at 25% [DERIVED] | Magnets | Magnet clamp [DERIVED] | Net retention [DERIVED] | Pull-out within 10-25 N user band | Free-floating natural frequency [DERIVED] |")
    P("|---|---|---|---|---|---|---|")
    rt = {}
    for gname, sig in (("soft 8 kPa", 8e3), ("medium 20 kPa", 20e3), ("firm 45 kPa", 45e3)):
        Fg = sig * A_g * 1e-6
        kg = Fg / (0.25 * gt * 1e-3)
        fn = math.sqrt(kg / m_c) / (2 * math.pi)
        for nm in (4, 8, 12):
            Fm = nm * 6.0
            net = Fm - Fg
            rt[(gname, nm)] = (Fg, Fm, net, fn)
            P(f"| {gname} | {Fg:.2f} N | {nm} | {Fm:.1f} N | {net:+.2f} N | {meets(10.0 <= net <= 25.0)} | {fn:.1f} Hz |")
    RES["gasket"] = rt
    P("Search for a net retention window of 10-25 N (magnet pull 4.0, 5.0 or 6.0 N each, even counts 4 to 16) [DERIVED from assumed pulls]:")
    wins = {}
    for gname, sig in (("soft 8 kPa", 8e3), ("medium 20 kPa", 20e3)):
        Fg = sig * A_g * 1e-6
        hits = []
        for pull in (4.0, 5.0, 6.0):
            for nm in range(4, 17, 2):
                net = nm * pull - Fg
                if 10.0 <= net <= 25.0:
                    hits.append((nm, pull, net))
        wins[gname] = hits
        P(f"- {gname} (gasket reaction {Fg:.2f} N): " + ("; ".join(f"{h[0]} x {h[1]:.1f} N = net {h[2]:.2f} N" for h in hits) if hits else "no combination in the window") + ".")
    RES["gwin"] = wins
    blades = 7
    P(f"Blade-pass frequency, {blades} blades [ASSUMED], at 100% reference speed 1000 rpm [ASSUMED]: {blades * 1000 / 60.0:.1f} Hz; across 50-100% speed {blades * 500 / 60.0:.1f} to {blades * 1000 / 60.0:.1f} Hz, 2nd harmonic {2 * blades * 500 / 60.0:.1f} to {2 * blades * 1000 / 60.0:.1f} Hz [DERIVED].")
    zeta = 0.10
    P(f"Transmissibility if the cartridge floats on the gasket (damping ratio {zeta} [ASSUMED]), worst over the blade-pass range:")
    for gname in ("soft 8 kPa", "medium 20 kPa", "firm 45 kPa"):
        fn = rt[(gname, 8)][3]
        worst = 0.0
        for rpm in range(500, 1001, 25):
            for h in (1, 2):
                f = h * blades * rpm / 60.0
                r = f / fn
                T = math.sqrt((1 + (2 * zeta * r) ** 2) / ((1 - r * r) ** 2 + (2 * zeta * r) ** 2))
                worst = max(worst, T)
        P(f"- {gname}: fn {fn:.1f} Hz, worst transmissibility {worst:.2f} [MODELED].")
    a_vib = 0.5 * G
    F_dyn = m_c * a_vib
    P(f"Preloaded case: cartridge pinned on hard-stop bosses by net retention force; separation only if dynamic force exceeds the net preload. Dynamic force at 0.5 g [ASSUMED] = {F_dyn:.3f} N, weight {m_c * G:.3f} N [DERIVED]. Preload ratio (net / dynamic):")
    for k_, v in rt.items():
        if k_[1] in (8, 12):
            P(f"- {k_[0]}, {k_[1]} magnets: net {v[2]:+.2f} N, ratio {v[2] / F_dyn:.1f} [DERIVED].")
    P("Transport shock: 50 g [ASSUMED] on a 110 g cartridge is " + f"{m_c * 50 * G:.1f} N [DERIVED]; 8 magnets on soft gasket net {rt[('soft 8 kPa', 8)][2]:.1f} N, so a shipped unit needs the keyed boss walls (shear) plus a shipping tab, not magnets alone.")
    P("")
    P("Leakage: orifice flow through a perimeter gap g, Cd 0.6 [ASSUMED], across the louver-plus-mesh pressure at 350 W of this wall:")
    s = hv.model(Q18, 5, 12.0, 5.76, 1.25, "B65", 0.10)
    dpw = s["exh"] + s["media"]
    Qwall = Q18 / 5.0
    for g in (0.10, 0.25, 0.50, 1.00):
        Aleak = per * g * 1e-6
        Ql = 0.6 * Aleak * math.sqrt(2 * dpw / RHO)
        P(f"- gap {g:.2f} mm: leak area {Aleak * 1e4:.3f} cm^2, leak {Ql * 1000:.4f} L/s = {Ql / Qwall * 100:.3f}% of this wall's {Qwall * 1000:.3f} L/s at {dpw:.4f} Pa [MODELED].")
    P("Reading: on exhaust walls a gasket leak only short-circuits the louver (outflow while running); the dust-bypass risk sits at the INTAKE filter and the front lower-band intake, where the same gasket and keyed-boss design should be reused.")
    r18 = rows[("180 mm axial", 20.0, "mesh + intake filter 30% clogged")]
    r20 = rows[("200 mm axial", 20.0, "mesh + intake filter 30% clogged")]
    rb = rows[("180 mm radial blower", 20.0, "mesh + intake filter 30% clogged")]
    fit = RES["fit"]
    key("1", f"With dense core resistance (20.0 Pa) and 30% clogging, the 180 mm axial reaches {r18[1]:.2f} C at 350 W and {r18[2]:.2f} C at 420 W (outside both targets); the 200 mm axial reaches {r20[1]:.2f} C and {r20[2]:.2f} C (inside both targets) but its fit slack is {fit['200 mm axial'][0]:+.2f} mm in height and {fit['200 mm axial'][1]:+.2f} mm at the square corners, fixed by a round shroud ring ({fit['200 mm axial'][2]:+.2f} mm); the radial blower stays inside both targets thermally ({rb[1]:.2f} C, {rb[2]:.2f} C) but is {-fit['180 mm radial blower'][0]:.2f} mm too tall.")
    pt, sp = RES["padtab"], RES["spread"]
    key("1", f"Qi pad: the plenum path is solved by a 3.0 mm aerogel-class barrier at 0 W ({pt[('C: + 3.0 mm aerogel blanket, k 0.020', 50.0, 0.0)]:.2f} C at 50.0 C plenum), but Qi self-heating dominates: 5 W reaches {pt[('C: + 3.0 mm aerogel blanket, k 0.020', 55.0, 5.0)]:.2f} C and 15 W {pt[('C: + 3.0 mm aerogel blanket, k 0.020', 55.0, 15.0)]:.2f} C at 55.0 C plenum; with a 3.0x spreader and 6.0 mm aerogel 5 W gives {sp[('D: + 6.0 mm aerogel blanket, k 0.020', 55.0, 5.0)]:.2f} C; 15 W stays outside the 38.0 C target in every stack tested.")
    gs = RES["gasket"]
    key("1", f"Cartridge retention: a 45 kPa gasket pushes back {gs[('firm 45 kPa', 12)][0]:.1f} N, more than 12 magnets at 6.0 N ({gs[('firm 45 kPa', 12)][1]:.1f} N), so it would self-eject; soft 8 kPa gasket with 4 magnets nets only {gs[('soft 8 kPa', 4)][2]:.2f} N; floating on the gasket every option sits in resonance with fan blade pass (fn {gs[('soft 8 kPa', 8)][3]:.1f} to {gs[('firm 45 kPa', 8)][3]:.1f} Hz), so the fix is hard-stop preload, not a softer gasket.")
    key("1", f"Core resistance was the hidden term: the vent study's core lump is {hv.CORE_REF_DP:.4f} Pa; a fin stack or PN-3 radiator at 8.0 to 20.0 Pa extra decides which fan works.")
    left("1", "Measure real core + radiator pressure drop and a real fan P-Q curve (with stall dip) on a bench; every Loop 1 flow here uses generic curves.")
    left("1", "Measure Qi pad surface temperature with a phone on the pad at 5 W and 15 W, with and without the barrier and spreader; check Qi efficiency with the barrier fitted.")
    left("1", "Rattle and whistle test of a cartridge across 50-100% fan speed with accelerometer and microphone; confirm net retention and boss wear after 1,000 pop-out cycles.")
    left("1", "Months-long dust loading on the intake filter and mesh; clog detection from fan current or rpm-at-fixed-PWM drift.")
    RES["l1"] = dict(Qreq=Qreq)


# =====================================================================================
# LOOP 2 - symmetrical center-stick ring controller (Tank and Morph)
# =====================================================================================
def loop2():
    h2("LOOP 2 - Symmetrical center-stick ring controller (Tank and Morph): human factors and mechanical stress")
    widths = [18.0, 20.0, 22.0, 24.0, 26.0]
    cap_d, travel, clr = 17.0, 5.0, 1.0
    e_off = 2.0
    P("Inputs [ASSUMED unless noted]: thumb width 18.0 to 26.0 mm (from the brief's 5th to 95th percentile range); stick cap diameter 17.0 mm; cap center travel at full tilt 5.0 mm; stick-to-wall clearance 1.0 mm; thumb placement offset from stick center 2.0 mm; ring button diameter 9.0 mm; 8 buttons on the ring circle.")
    h3("2.1 Mechanical interference: does the stick fit its own well and collar")
    for nm, cd, tr in (("as stated (28 mm sweep clearance, cap 17.0, travel 5.0)", 17.0, 5.0), ("cap 16.0 mm, travel limited to 4.5 mm", 16.0, 4.5)):
        need_well = cd + 2 * tr + 2 * clr
        need_collar = need_well + 2 * 2.0
        P(f"- {nm}: required sweep diameter {need_well:.1f} mm vs 28.0 mm stated ({meets(need_well <= 28.0)}); collar OD needed with 2.0 mm wall {need_collar:.1f} mm vs 30.0 to 32.0 mm stated ({meets(need_collar <= 32.0)}) [DERIVED].")
    P("")
    h3("2.2 Thumb flank reach vs ring inner edge (XL thumbs) and thumb travel to the ring (small thumbs)")
    P("Model: flesh reach radius at button height = cap travel + placement offset + thumb half-width; button inner edge radius = ring radius - button radius [DERIVED geometry]. Thumb pad reach to a button center for a resting thumb: 24.0 mm at 18.0 mm width rising linearly to 30.0 mm at 26.0 mm width [ASSUMED]. Flank load share: 30% of thumb force at full overlap, scaling with overlap/(half width) [ASSUMED]. Hard-play thumb force 500 gf and a 1000 gf peak [ASSUMED]; lowest dome 65 gf [PUBLISHED target from the spec]; accidental-force target <= 50% of the lowest dome [ASSUMED].")

    def reach_xl(w, tr):
        return tr + e_off + w / 2.0

    def flank(w, D, db, tr, recess=False):
        ov = reach_xl(w, tr) - (D / 2.0 - db / 2.0)
        c = 0.0 if ov <= 0 else min(1.0, ov / (w / 2.0)) * 0.30
        if recess:
            c *= 0.5
        return ov, c

    def t_reach(w):
        return 24.0 + (w - 18.0) * 0.75

    P("")
    P("| Ring diameter | Button dia | Width mm | Overlap [DERIVED] | Accidental force at 500 gf | at 1000 gf | Target (<= 32.5 gf at 1000 gf) | Reach margin to button center [DERIVED] |")
    P("|---|---|---|---|---|---|---|---|")
    for D, db in ((46.0, 9.0), (49.0, 9.0), (52.0, 9.0), (49.0, 8.0), (50.0, 8.0)):
        for w in (18.0, 22.0, 26.0):
            ov, c = flank(w, D, db, travel)
            P(f"| {D:.1f} | {db:.1f} | {w:.1f} | {ov:+.2f} mm | {500 * c:.2f} gf | {1000 * c:.2f} gf | {meets(1000 * c <= 32.5)} | {t_reach(w) - D / 2.0:+.2f} mm |")
    h3("2.3 Ring-size window: XL clearance vs small-thumb reach (iteration)")
    P("Both margins move with ring diameter D by equal and opposite amounts: XL clearance = D/2 - db/2 - (travel + 2.0 + 13.0); small-thumb reach margin = 24.0 - D/2. Their sum does not depend on D, so ring diameter alone cannot buy both:")
    sums = {}
    for tr, db in ((5.0, 9.0), (5.0, 8.0), (4.5, 8.0), (4.5, 7.0)):
        K = tr + e_off + 13.0
        tot = 24.0 - db / 2.0 - K
        D_even = 24.0 + db / 2.0 + K
        sums[(tr, db)] = (tot, D_even)
        P(f"- travel {tr:.1f} mm, button {db:.1f} mm: margin sum {tot:+.2f} mm; equal split at ring {D_even:.2f} mm gives {tot / 2.0:+.3f} mm each [DERIVED].")
    RES["l2sums"] = sums
    cnt0 = 0
    cnt_asked = 0
    D = 44.0
    while D <= 56.0:
        db = 7.0
        while db <= 11.0:
            for tr in (5.0, 4.5):
                cx = (D / 2.0 - db / 2.0) - reach_xl(26.0, tr)
                rs = t_reach(18.0) - D / 2.0
                gp = math.pi * D / 8.0 - db
                if cx >= 0.0 and rs >= 0.0 and gp >= 3.0:
                    cnt0 += 1
                if cx >= 0.5 and rs >= 2.0 and gp >= 3.0:
                    cnt_asked += 1
            db += 0.5
        D += 0.5
    P(f"Grid search over ring 44.0 to 56.0 mm (step 0.5), button 7.0 to 11.0 mm (step 0.5), travel 5.0 or 4.5 mm: combinations with both margins >= 0.0 mm: {cnt0}; combinations with XL clearance >= 0.5 mm and small reach margin >= 2.0 mm: {cnt_asked} [MODELED].")
    RES["l2cnt"] = (cnt0, cnt_asked)
    P("Reading: the window is a knife edge. A single fixed ring serves both thumb ends only with zero or fractions of a millimeter of margin; the margin has to come from somewhere other than ring diameter: shorter stick travel, smaller buttons, a tighter thumb-offset spread, or a size-adaptive part (swappable cap height and collar skirt tied to the S/M/L sleeve kit) on the one faceplate.")
    P("")
    P("Candidates scored with the same model (XL 26.0 mm at 1000 gf peak; small 18.0 mm for reach):")
    for lab, D, db, tr, rec in (("ring 46.0, button 9.0, travel 5.0", 46.0, 9.0, 5.0, False),
                                ("ring 49.0, button 9.0, travel 5.0", 49.0, 9.0, 5.0, False),
                                ("ring 48.0, button 8.0, travel 5.0 (equal split)", 48.0, 8.0, 5.0, False),
                                ("ring 47.5, button 8.0, travel 4.5, cap 16.0", 47.5, 8.0, 4.5, False),
                                ("ring 47.5, button 8.0, travel 4.5, buttons recessed 2.0 mm below the collar plane", 47.5, 8.0, 4.5, True)):
        ov, c = flank(26.0, D, db, tr, rec)
        reach_ok = t_reach(18.0) - D / 2.0
        P(f"- {lab}: XL overlap {ov:+.2f} mm, accidental force {1000 * c:.2f} gf ({meets(1000 * c <= 32.5)}), small-thumb reach margin {reach_ok:+.2f} mm ({meets(reach_ok >= 0.0)} at 0.0, {meets(reach_ok >= 2.0)} at 2.0) [MODELED].")
    P("Recess effect (halving the flank share) is an [ASSUMED] factor to be replaced by a thumb-mold test.")
    h3("2.4 Dome force, over-travel and debounce margin")
    for dome in (65.0, 72.5, 80.0):
        P(f"- dome {dome:.1f} gf: margin vs 32.5 gf accidental target {dome - 32.5:+.1f} gf; vs modeled flank force at ring 46.0 / button 9.0 / XL 1000 gf ({1000 * flank(26.0, 46.0, 9.0, 5.0)[1]:.2f} gf) {dome - 1000 * flank(26.0, 46.0, 9.0, 5.0)[1]:+.1f} gf [DERIVED].")
    P("Dome force tolerance of +/-20% [ASSUMED] puts a 65.0 gf nominal dome at 52.0 gf worst case; use 72.5 to 80.0 gf on the four cardinal buttons if XL flank overlap cannot be removed geometrically, and keep the lower diagonal buttons lower in height rather than higher in force.")
    h3("2.5 Morph flush magnetic center seam: drop and play loads")
    m_half = 0.26
    hdrop = 1.0
    stop = 0.002
    v = math.sqrt(2 * G * hdrop)
    a = v * v / (2 * stop)
    F_in = m_half * a
    P(f"Half mass {m_half * 1000:.0f} g, drop height {hdrop:.1f} m onto hard floor, shell crush distance {stop * 1000:.1f} mm [ASSUMED]: impact speed {v:.3f} m/s, deceleration {a:.0f} m/s^2 = {a / G:.0f} g, inertial seam load of one half {F_in:.0f} N [DERIVED].")
    n_mag, F_mag, mu = 4, 12.0, 0.30
    RES["seam"] = dict(F_in=F_in, shear=mu * n_mag * 12.0)
    P(f"Magnets only: {n_mag} magnets at {F_mag:.1f} N each [ASSUMED], friction mu {mu} [ASSUMED]: shear capacity {mu * n_mag * F_mag:.1f} N, tension capacity {n_mag * F_mag:.1f} N [DERIVED] vs {F_in:.0f} N: {meets(mu * n_mag * F_mag >= F_in)}; ratio {mu * n_mag * F_mag / F_in:.4f} [DERIVED].")
    d_pin, t_boss, sig_b = 2.0, 4.0, 60.0
    F_pin = sig_b * d_pin * t_boss
    P(f"Alignment pins: steel dowel {d_pin:.1f} mm, glass-filled nylon boss {t_boss:.1f} mm deep, bearing allowable {sig_b:.0f} MPa [ASSUMED]: {F_pin:.0f} N per pin (plastic bearing governs; dowel shear {0.577 * 400.0 * math.pi * d_pin ** 2 / 4.0:.0f} N at 400 MPa yield [ASSUMED]) [DERIVED].")
    for n in (2, 4, 6):
        P(f"- {n} pins: {n * F_pin:.0f} N shear, safety factor {n * F_pin / F_in:.2f} vs drop inertia [DERIVED] ({meets(n * F_pin / F_in >= 1.5)} at SF 1.5).")
    M_play, Lseam = 1.5, 100.0
    cap_open = sum(F_mag * x / 1000.0 for x in (20.0, 40.0, 60.0, 80.0))
    P(f"Play loads: prying moment {M_play:.1f} N m [ASSUMED] across a {Lseam:.0f} mm seam; peel about one edge resisted by 4 magnets at 20/40/60/80 mm: {cap_open:.2f} N m [DERIVED], margin {cap_open / M_play:.2f}x ({meets(cap_open >= 1.5 * M_play)} at 1.5x).")
    e_rest = 0.30
    F_reb = e_rest * a * m_half
    P(f"Rebound tension on the seam, restitution {e_rest} [ASSUMED]: {F_reb:.0f} N vs magnet-only tension {n_mag * F_mag:.0f} N ({meets(n_mag * F_mag >= F_reb)}); two bayonet hooks at {F_pin:.0f} N each give {2 * F_pin:.0f} N, SF {2 * F_pin / F_reb:.2f} ({meets(2 * F_pin / F_reb >= 1.5)} at SF 1.5) [DERIVED].")
    slop = 0.15
    P(f"Pin clearance {slop:.2f} mm [ASSUMED] gives a straight pin seam wobble of {slop:.2f} mm at the seam; tapered (conical) pins pulled in by the magnets seat to zero slop and keep the seam flush under play [DERIVED reasoning, to be tested].")
    s1, s2 = RES["l2sums"][(5.0, 8.0)][0], RES["l2sums"][(4.5, 8.0)][0]
    key("2", f"Stated stick well (28.0 mm) and collar (30.0 to 32.0 mm) are too small for a 17.0 mm cap with 5.0 mm travel (needs 29.0 mm well, 33.0 mm collar); a 16.0 mm cap with travel limited to 4.5 mm fits (27.0 mm well, 31.0 mm collar).")
    key("2", f"Ring diameter cannot satisfy both thumb ends: XL clearance plus small-thumb reach margin sums to {s1:+.2f} mm at travel 5.0 / button 8.0 mm and {s2:+.2f} mm at travel 4.5 mm, so the margin must come from travel, button size or a size-adaptive cap/collar kit; ring 46.0 mm gives XL flank force 34.62 gf (outside the 32.5 gf target).")
    key("2", f"Magnet-only Morph seam carries {mu * n_mag * F_mag:.1f} N shear vs {F_in:.0f} N drop inertia; 4 tapered pins plus 2 bayonet hooks are the fix.")
    h3("2.6 Telescoping 3-click grip vs snap-on sleeve durability")
    clear, eng, lever = 0.10, 30.0, 100.0
    P(f"Telescoping slide: running clearance {clear:.2f} mm, engagement {eng:.0f} mm, grip lever {lever:.0f} mm [ASSUMED]: tip wobble {clear * lever / eng:.3f} mm [DERIVED]. Engagement to hold wobble under 0.20 mm with 0.10 mm clearance: {clear * lever / 0.20:.1f} mm [DERIVED].")
    M_pry, bw, bt = 2.0, 20.0, 3.0
    F_c = M_pry / (eng / 1000.0)
    P(f"Prying moment {M_pry:.1f} N m [ASSUMED] gives a contact couple force {F_c:.1f} N on a {bw:.0f} x {bt:.0f} mm bearing patch = {F_c / (bw * bt):.3f} MPa [DERIVED]; low stress, wear and tolerance stack (not strength) govern.")
    F_det, F_pull, F_rel = 15.0, 10.0, 25.0
    P(f"Detent hold {F_det:.0f} N vs accidental pull {F_pull:.0f} N and release comfort limit {F_rel:.0f} N [ASSUMED]: hold margin {F_det / F_pull:.2f}x ({meets(F_pull * 1.5 <= F_det <= F_rel)} for 1.5x to release limit).")
    cyc_use = 3 * 365 * 5
    P(f"Cycle count: 3 adjustments per day for 5 years [ASSUMED] = {cyc_use} cycles [DERIVED] vs 10,000 cycle design target [ASSUMED]: ratio {10000 / cyc_use:.2f}x.")
    t_h, L_h, y_h = 1.2, 8.0, 0.8
    eps = 1.5 * t_h * y_h / L_h ** 2
    P(f"Snap-on sleeve hook: standard cantilever strain 1.5 t y / L^2 [PUBLISHED], t {t_h} mm, L {L_h} mm, deflection {y_h} mm [ASSUMED]: strain {eps * 100:.3f}%; allowable for a tough nylon-class resin 4.0% and for ABS-class 2.0% [ASSUMED guide values].")
    for L2 in (8.0, 10.0, 12.0):
        e2 = 1.5 * t_h * y_h / L2 ** 2
        P(f"- hook length {L2:.1f} mm: strain {e2 * 100:.3f}% ({meets(e2 <= 0.02)} at the ABS-class 2.0% limit, {meets(e2 <= 0.04)} at the nylon-class 4.0% limit) [DERIVED].")
    left("2", "Print 6 ring/collar/cap variants and test with a thumb-mold set (18.0 to 26.0 mm) on a force plate; replace the assumed flank share, reach and offset values.")
    left("2", "Drop test the Morph halves joined and split from 1.0 m onto hardwood and concrete; inspect pins, bosses and bayonet hooks; log seam gap change.")
    left("2", "Cycle test the 3-click slide to 10,000 cycles with dust and grit; cycle the snap sleeve to 10,000 swaps.")
    left("2", "Hall or TMR stick cap-to-collar interference at full tilt on the real stick module (travel is an assumed 5.0 mm).")


# =====================================================================================
# LOOP 3 - trackless split keyboard and companion folding screen
# =====================================================================================
def loop3():
    h2("LOOP 3 - Trackless magnetic split keyboard and companion folding screen: tip-over, friction, contacts")
    H, W = 190.0, 270.0
    P(f"Screen panel {W:.0f} x {H:.0f} mm [ASSUMED], tabletop kickstand mode, screen leaning back by alpha from vertical, bottom edge on the desk at x = 0 (x positive toward the player), kickstand leg 130.0 mm attached 0.55 of the way up the back [ASSUMED]. Masses [ASSUMED]: screen 0.62 kg, each Morph half 0.26 kg, keyboard both halves 0.40 kg.")
    P("Halves docked on the side rails: center of mass 35.0 mm in front of the screen plane, 80.0 mm high [ASSUMED]. Keyboard docked on the bottom rail lying on the desk: center of mass 110.0 mm in front, 8.0 mm high, front edge 220.0 mm out [ASSUMED]. Touch force 4.0 N horizontal at the top edge, horizontal component of a key press 0.6 N [ASSUMED]. Rear-tip target 8.0 N = 2x the touch force [DERIVED].")
    Lk = 130.0
    comps = {}
    h3("3.1 Tip-over and sliding by configuration and lean angle")
    P("")
    P("| Lean alpha | Configuration | Mass [DERIVED] | CoG x / y | Rear tip force at top [DERIVED] | Forward pull force to tip [DERIVED] | Rear tip target (>= 8.0 N) | mu needed to resist 4.0 N slide [DERIVED] |")
    P("|---|---|---|---|---|---|---|---|")
    out = {}
    for alpha in (15.0, 25.0, 35.0):
        ar = math.radians(alpha)
        y_att = 0.55 * H * math.cos(ar)
        x_foot = -(0.55 * H * math.sin(ar) + math.sqrt(Lk ** 2 - y_att ** 2))
        scr = (0.62, -(H / 2.0) * math.sin(ar), (H / 2.0) * math.cos(ar))
        halves = (0.52, 35.0 - 10.0, 80.0)
        kb = (0.40, 110.0, 8.0)
        y_top = H * math.cos(ar)
        for cname, parts, x_front in (("screen only", [scr], 0.0), ("screen + 2 halves", [scr, halves], 0.0), ("screen + halves + keyboard", [scr, halves, kb], 220.0)):
            M = sum(p[0] for p in parts)
            xc = sum(p[0] * p[1] for p in parts) / M
            yc = sum(p[0] * p[2] for p in parts) / M
            F_rear = M * G * (xc - x_foot) / (y_top / 1000.0) / 1000.0
            F_fwd = M * G * (x_front - xc) / (y_top / 1000.0) / 1000.0
            mu_need = 4.0 / (M * G)
            out[(alpha, cname)] = (M, xc, yc, F_rear, F_fwd, mu_need, x_foot)
            P(f"| {alpha:.0f} deg | {cname} | {M:.2f} kg | {xc:+.1f} / {yc:.1f} mm | {F_rear:.2f} N | {F_fwd:.2f} N | {meets(F_rear >= 8.0)} | {mu_need:.3f} |")
    RES["l3"] = out
    P("Foot position behind the bottom edge: " + ", ".join(f"{al:.0f} deg {out[(al, 'screen only')][6]:+.1f} mm" for al in (15.0, 25.0, 35.0)) + " [DERIVED].")
    h3("3.2 Silicone grip-pad friction on glossy glass and wood")
    P("Static friction coefficient of silicone pad on surface [ASSUMED, to be measured with a pull gauge]: clean glass 0.60, dusty glass 0.25, lacquered wood 0.45, oily wood 0.30, microfiber cloth 0.20. Required mu = slide force / (M g).")
    for cname in ("screen only", "screen + 2 halves", "screen + halves + keyboard"):
        M = out[(25.0, cname)][0]
        P(f"- {cname}, M {M:.2f} kg: weight {M * G:.2f} N; slide threshold at mu 0.60 {0.60 * M * G:.2f} N, 0.45 {0.45 * M * G:.2f} N, 0.30 {0.30 * M * G:.2f} N, 0.25 {0.25 * M * G:.2f} N, 0.20 {0.20 * M * G:.2f} N [DERIVED]; slide angle atan(mu) at 0.25: {math.degrees(math.atan(0.25)):.2f} deg [DERIVED].")
    Mk = 0.20
    mu_half = 0.6 / (Mk * G)
    RES["mu_half"] = mu_half
    P(f"Single keyboard half alone ({Mk * 1000:.0f} g, 0.6 N horizontal key push): mu needed {mu_half:.3f} [DERIVED]. Dusty glass 0.25: {meets(0.25 >= mu_half)}; microfiber 0.20: {meets(0.20 >= mu_half)}; oily wood 0.30: {meets(0.30 >= mu_half)}; lacquered wood 0.45: {meets(0.45 >= mu_half)}; clean glass 0.60: {meets(0.60 >= mu_half)}. Typing pushes are repeated and directional, so ratchet creep is expected on slick desks; a larger pad area does not raise Amontons friction, pad compound and a dust-wipe tolerant texture do.")
    P(f"Fix pair: pad compound mu >= 0.50 on dusty glass is {0.50 / mu_half:.2f}x the {mu_half:.3f} the lightest half needs [DERIVED target, assumed push], with an underside micro-textured wipe-clean face; plus kickstand foot tips of the same compound.")
    h3("3.3 Handheld mass and rail magnet peel load")
    ms, mh, mk = 0.62, 0.52, 0.40
    P(f"Handheld with halves: {ms + mh:.2f} kg; with keyboard docked: {ms + mh + mk:.2f} kg [DERIVED]. Published reference: Steam Deck LCD approx 669 g [PUBLISHED spec as recalled, verify before citing]; ratio {(ms + mh) / 0.669:.2f}x without keyboard. Comfort ceiling for hours of two-hand holding 0.90 kg [ASSUMED]: {meets(ms + mh <= 0.90)} at {ms + mh:.2f} kg. Mass budget to meet it: screen + both halves <= 0.90 kg means halves <= {(0.90 - ms) / 2 * 1000:.0f} g each at a 0.62 kg screen [DERIVED].")
    Frail, g_shake = 30.0, 3.0
    P(f"Keyboard on the bottom rail, hanging when the assembly is lifted: weight {mk * G:.2f} N, 3 g shake [ASSUMED] load {mk * G * g_shake:.2f} N vs rail magnet hold {Frail:.0f} N [ASSUMED]: margin {Frail / (mk * G * g_shake):.2f}x ({meets(Frail >= 2.0 * mk * G * g_shake)} at 2x). Peel with a 60 mm lever: hang moment {mk * G * 0.06:.3f} N m, magnets must resist it at a 10.0 mm rail depth: {mk * G * 0.06 / 0.010:.1f} N tension [DERIVED].")
    h3("3.4 Pogo pins vs wireless contact: durability and latency")
    docks = 4 * 365 * 5
    P(f"Dock events: 4 per day for 5 years [ASSUMED] = {docks} cycles [DERIVED]. Pogo rating 100,000 cycles class [ASSUMED vendor-class, per part]: life ratio {100000 / docks:.1f}x. Contamination (sweat, lint, spilled drink) is the realistic failure, not wear; recess pogos 1.5 mm behind a keyed lip, 3 pin pairs for redundancy on power and 2 for data [ASSUMED].")
    P(f"Latency: BLE shortest connection interval 7.5 ms [PUBLISHED, Bluetooth Core]; USB full speed frame 1.000 ms [PUBLISHED], high speed microframe 0.125 ms [PUBLISHED]. A wired pogo data path for the Morph halves gives {7.5 / 1.0:.1f}x lower polling interval than the BLE minimum at full speed [DERIVED]; keep wireless only as a fallback when halves are used apart.")
    P(f"Charging current: 2.0 A at 5.0 V = {2.0 * 5.0:.1f} W per controller [ASSUMED]; at a 3.0 A rating per pogo [ASSUMED] two power pairs give {2 * 3.0:.1f} A, margin {2 * 3.0 / 2.0:.1f}x with one pair lost to contamination {3.0 / 2.0:.1f}x [DERIVED].")
    key("3", f"Docked on the bottom rail with halves, the screen+halves+keyboard set weighs {ms + mh + mk:.2f} kg; handheld mass without keyboard is {ms + mh:.2f} kg vs a 0.90 kg comfort ceiling [ASSUMED].")
    o25 = RES["l3"]
    key("3", f"With the Morph halves docked and no keyboard, the center of mass sits close to the front contact line: at 15 deg lean a pull of only {o25[(15.0, 'screen + 2 halves')][4]:.2f} N at the top edge tips the assembly forward ({o25[(25.0, 'screen + 2 halves')][4]:.2f} N at 25 deg); grips resting on the desk are not modeled.")
    key("3", f"Dusty-glass friction (mu 0.25) cannot hold a single keyboard half under a 0.6 N horizontal key push (needs mu {mu_half:.3f}); the screen alone tips backward at {o25[(25.0, 'screen only')][3]:.2f} N at the top edge with a 25 deg lean vs a 4.0 N touch; pad compound target mu >= 0.50.")
    left("3", "Measure pad mu on glass, lacquered wood and a dusty film with a pull gauge; measure real half masses.")
    left("3", "Whether the docked halves' grips touch the desk (not modeled) changes the forward-tip numbers; measure it on the real rail geometry.")
    left("3", "Tip-over test on a tilt table with the rail magnets and real kickstand geometry; press-test touch force at the top edge.")
    left("3", "Pogo contamination test (sweat, lint, sugar drink), 10,000 dock cycles, contact resistance before and after.")


# =====================================================================================
# LOOP 4 - reusable multi-game solid-state cartridges
# =====================================================================================
def loop4():
    h2("LOOP 4 - Reusable multi-game solid-state cartridges: thermal, insertion life, write-protect, ESD, pull-out")
    l, w, t = 60.0, 45.0, 8.0
    A = 2 * (l * w) + 2 * (l + w) * t
    P(f"Cartridge body {l:.0f} x {w:.0f} x {t:.0f} mm [ASSUMED]; outer area {A:.0f} mm^2 = {A / 100:.2f} cm^2 [DERIVED]. Local air near the front slot {35.0:.1f} C [ASSUMED, 10 K above room]. Throttle onset at controller junction 85.0 C [ASSUMED]. Controller power: PCIe 4.0 NVMe-class sustained write 5.0 W, UFS-class 2.5 W [ASSUMED].")
    opts = [
        ("A: plastic shell, still air in sealed slot (h 6 W/m2K)", 1.0 / (6.0 * A * 1e-6), 25.0),
        ("B: aluminum shell, still air (h 10 W/m2K)", 1.0 / (10.0 * A * 1e-6), 36.0),
        ("C: aluminum shell + slot cage clamped to front plate (6.0 K/W)", 6.0, 36.0),
        ("D: C + lower-band intake air over the front plate (4.0 K/W)", 4.0, 36.0),
    ]
    R_js, C_j = 3.0, 0.8
    T_loc, T_thr = 35.0, 85.0
    P(f"Junction-to-shell resistance {R_js:.1f} K/W through a gap pad, junction heat capacity {C_j:.1f} J/K [ASSUMED].")
    P("")
    P("| Option | R shell-to-air [DERIVED/ASSUMED] | NVMe 5.0 W steady junction [MODELED] | UFS 2.5 W steady junction [MODELED] | NVMe time to 85.0 C [MODELED] |")
    P("|---|---|---|---|---|")
    tt = {}
    for name, Rsa, Cs in opts:
        tj_n = T_loc + 5.0 * (R_js + Rsa)
        tj_u = T_loc + 2.5 * (R_js + Rsa)
        Tj, Ts, time, hit = T_loc, T_loc, 0.0, None
        dt = 0.05
        while time < 1800.0:
            dTj = (5.0 - (Tj - Ts) / R_js) / C_j
            dTs = ((Tj - Ts) / R_js - (Ts - T_loc) / Rsa) / Cs
            Tj += dTj * dt
            Ts += dTs * dt
            time += dt
            if Tj >= T_thr:
                hit = time
                break
        tt[name] = (tj_n, tj_u, hit)
        P(f"| {name} | {Rsa:.2f} K/W | {tj_n:.1f} C ({meets(tj_n <= T_thr)}) | {tj_u:.1f} C ({meets(tj_u <= T_thr)}) | {('%.1f s' % hit) if hit else 'no throttle within 1800 s'} |")
    RES["l4tt"] = tt
    P("Install job lengths [DERIVED from assumed 2.0 GB/s write]: 100 GB = 50.0 s, 400 GB = 200.0 s. Compare with the time-to-throttle column.")
    h3("4.2 Insertion-cycle life")
    swaps = 4 * 365 * 5
    P(f"Swaps: 4 per day for 5 years [ASSUMED] = {swaps} [DERIVED]; target >= 10,000 [ASSUMED from the brief]. Published ratings used for comparison: SD card connector 10,000 insertions [PUBLISHED, SD Association]; M.2 edge connector typically 50 mating cycles [PUBLISHED class value, check per part].")
    for nm, c in (("bare M.2 slot", 50), ("SD-class contact set", 10000)):
        P(f"- {nm}: {c} cycles = {c / 4.0:.1f} days at 4 per day ({c / (4.0 * 365):.2f} years) [DERIVED].")
    P("Fix: put the wear on a replaceable console-side contact module (the serviceable-unit idea from PPA-FS-E) and give the cartridge a card-edge or blade contact set rated at least 10,000 cycles, with an internal bridge to the SSD or UFS part, so the 50-cycle M.2 interface is never the user-facing connector.")
    h3("4.3 Pull-out during a write (power-loss window)")
    off, vx = 1.0, 100.0
    win = off / vx
    cache = 64.0
    bw = 2000.0
    P(f"Pin-length sequencing: presence pin {off:.1f} mm shorter than data pins, extraction speed {vx:.0f} mm/s [ASSUMED]: warning window {win * 1000:.1f} ms [DERIVED]. Cache that can be flushed in the window at {bw:.0f} MB/s: {bw * win:.1f} MB; assumed write cache {cache:.0f} MB needs {cache / bw * 1000:.1f} ms ({meets(cache / bw <= win)}) [DERIVED].")
    P("Fix: solenoid or cam latch that holds the cartridge until the console unmounts it (about 200 ms [ASSUMED]), plus pin sequencing for forced pulls, plus flush-on-idle every 250 ms [ASSUMED] so the dirty window is small.")
    h3("4.4 Physical write-protect for Read-Only Museum Saves")
    P("NVMe has no standard physical write-protect pin; a namespace write-protect feature exists in the NVMe 1.4 specification [PUBLISHED] but it is a command, not a switch. A slider on the cartridge that drives a bridge-controller input is a firmware-enforced lock. UFS defines write-protect configuration [PUBLISHED, JEDEC UFS]. Options scored for how hard they are to defeat by accident:")
    P("- Slider to bridge GPIO, bridge issues write-protect: lock lives in firmware; a bug or brownout could drop it.")
    P("- Slider breaks the write-enable of a second small flash holding only Museum Saves (eMMC-class or SPI-class part with a WP# pin [PUBLISHED, common on such parts]): lock is a real pin level, independent of the main SSD.")
    P("- Console also refuses Museum Save writes in software and keeps a hash list: second layer, not the lock.")
    P("Recommendation from this loop: use the WP# pin of a small separate Museum Save flash on the cartridge, with the slider tied to that pin through a pull-up so a lost slider fails to write-protected.")
    h3("4.5 ESD on the exposed contacts")
    P(f"IEC 61000-4-2 level 4 test levels: 8 kV contact, 15 kV air [PUBLISHED]; first-peak current at 8 kV is 30 A [PUBLISHED]. Air breakdown about 3 kV/mm [PUBLISHED approximation]: 15 kV needs about {15.0 / 3.0:.1f} mm to jump [DERIVED]. Design rule: a grounded shell lip within 1.0 mm of any signal contact so the arc strikes ground first, contacts recessed 1.5 mm behind the lip, long ground pin that mates first, and a TVS per high-speed line with low capacitance (PCIe 4.0 class budget about 0.3 pF per line [ASSUMED]).")
    P(f"A 30 A pulse into a 10 V clamp dissipates about {30.0 * 10.0:.0f} W peak for a very short time [DERIVED]; the clamp must be near the connector so the pulse path inductance stays small.")
    key("4", "A bare M.2 slot is rated 50 cycles [PUBLISHED class value] against 7,300 expected swaps in 5 years; the cartridge needs a high-cycle contact set and a replaceable console-side contact module.")
    key("4", "A 5.0 W NVMe-class controller in a sealed plastic cartridge reaches " + f"{tt[opts[0][0]][0]:.1f} C steady and throttles; clamping an aluminum shell to the front plate lowers steady junction to {tt[opts[2][0]][0]:.1f} C [MODELED].")
    left("4", "Thermal soak a real cartridge in the front slot with the chassis at 350 W and a 420 W spike; log controller temperature and throttle events.")
    left("4", "Verify the WP# behavior and brownout state on the chosen Museum Save flash part; a datasheet read is needed.")
    left("4", "ESD gun test at 8 kV contact and 15 kV air on a bare cartridge and on the slot, powered and unpowered.")
    left("4", "10,000-cycle mating test on the chosen cartridge contact set with 0.5 mm lateral misalignment.")


# =====================================================================================
# LOOP 5 - two-way PC tandem booster
# =====================================================================================
def loop5():
    h2("LOOP 5 - Two-way PC tandem booster (USB4 / OCuLink): bandwidth, latency, power, ground loop, PN-3 headroom")
    pcie4_x4 = 4 * 16.0 * 128.0 / 130.0
    P(f"Links [PUBLISHED headline rates]: USB4 40.0 Gbps, USB4 Version 2.0 80.0 Gbps, PCIe 4.0 16.0 GT/s per lane with 128b/130b coding; OCuLink PCIe 4.0 x4 raw 64.0 Gbps. Usable x4 after coding: {pcie4_x4:.3f} Gbps [DERIVED].")
    P("USB4 carries PCIe as a tunnel sharing the 40.0 Gbps link with display traffic; usable PCIe tunnel rate is commonly reported between 22 and 32 Gbps. Both are carried here as [ASSUMED] values: 22.0 Gbps and 32.0 Gbps. No specific figure above is claimed as a USB4 specification limit.")
    links = [("USB4 PCIe tunnel, low", 22.0), ("USB4 PCIe tunnel, high", 32.0), ("OCuLink PCIe 4.0 x4 usable", pcie4_x4)]
    h3("5.1 Frame return payload (console renders, PC shows) vs link")
    P("Uncompressed RGB frame traffic = width x height x bits per pixel x fps [DERIVED]. DSC visually lossless compression up to about 3:1 [PUBLISHED, VESA].")
    P("")
    P("| Mode | Raw Gbps [DERIVED] | with 3:1 [DERIVED] | " + " | ".join(f"{n} share raw / compressed" for n, _ in links) + " |")
    P("|---|---|---|" + "---|" * len(links))
    modes = [("1440p 165 Hz 8-bit", 2560, 1440, 24, 165), ("4K 60 Hz 8-bit", 3840, 2160, 24, 60), ("4K 120 Hz 8-bit", 3840, 2160, 24, 120), ("4K 120 Hz 10-bit", 3840, 2160, 30, 120), ("4K 240 Hz 8-bit", 3840, 2160, 24, 240)]
    for n, wd, ht, bpp, fps in modes:
        g = wd * ht * bpp * fps / 1e9
        cells = " | ".join(f"{g / c * 100:.1f}% ({meets(g / c <= 0.5)}) / {g / 3.0 / c * 100:.1f}% ({meets(g / 3.0 / c <= 0.5)})" for _, c in links)
        P(f"| {n} | {g:.3f} | {g / 3.0:.3f} | {cells} |")
    P("Share target <= 50% of the link [ASSUMED] so game data (textures, commands) has room. Serialization time of one 4K 8-bit frame:")
    fb = 3840 * 2160 * 24
    for n, c in links:
        P(f"- {n}: {fb / (c * 1e9) * 1000:.3f} ms vs 120 Hz frame period {1000.0 / 120.0:.3f} ms ({meets(fb / (c * 1e9) <= 0.5 / 120.0)} at half a frame) [DERIVED].")
    h3("5.2 Per-transaction latency amplification")
    ft = 1e6 / 120.0
    P(f"Added latency per synchronous round trip [ASSUMED]: tunneled USB4 10.0 us, native OCuLink 1.0 us. Budget: 10% of a 120 Hz frame = {ft * 0.1:.1f} us [DERIVED]. Sync round trips per frame that fit: USB4 {ft * 0.1 / 10.0:.1f}, OCuLink {ft * 0.1 / 1.0:.1f}. A remote-GPU driver that waits on many small replies stalls on USB4 first; batch commands and keep the return path one-way.")
    h3("5.3 Power and ground loop")
    P("USB Power Delivery 3.1 EPR tops at 48 V x 5 A = 240 W [PUBLISHED, DERIVED]. A 350 W console cannot be fed by one cable; 'PC lends power to console' is a top-up of at most 240 W and typically 100 W or less on real PC ports [ASSUMED]. OCuLink carries no bus power; separate supply required. Flow direction must be negotiated so two sources never back-feed.")
    P(f"Class II (double-insulated) bricks leave the output side floating about half mains through Y capacitors [PUBLISHED effect]: 120 V RMS mains gives about {120.0 / 2.0:.1f} V RMS on a floating chassis [DERIVED, equal capacitors]. Plugging into a grounded PC discharges Y-cap energy: {0.5 * 2.2e-9 * (60.0 * math.sqrt(2)) ** 2 * 1e6:.2f} uJ per event for a 2.2 nF capacitor [ASSUMED] at peak {60.0 * math.sqrt(2):.1f} V [DERIVED]. Small but repeated at the highest-speed pins.")
    P("Fix set: (1) console and PC both on three-prong grounded supplies so both chassis share protective earth; (2) shell-first connector contact (shell of USB-C mates before pins) [PUBLISHED connector geometry]; (3) TVS on every high-speed line at the port; (4) a rule that bus power direction is off at connect and enabled only after link training; (5) a common-mode choke only on low-speed sideband lines, never on the multi-gigabit pairs.")
    P("OCuLink is not specified for hot plug in common practice [ASSUMED]: keep the console port power-down-before-connect for OCuLink and hot-plug only for USB4.")
    h3("5.4 Pro-tier PN-3 liquid-block headroom (lowest pump class only)")
    rows = RES["l1rows"]
    for fn in ("180 mm axial", "200 mm axial"):
        q = rows[(fn, 20.0, "mesh + intake filter 30% clogged")][0]
        cap = RHO * CP * q * (55.0 - T_AMB)
        q0 = rows[(fn, 20.0, "clean")][0]
        cap0 = RHO * CP * q0 * (55.0 - T_AMB)
        P(f"- {fn}, dense radiator-class core 20.0 Pa: heat the air path can carry at 55.0 C exhaust: {cap0:.1f} W clean, {cap:.1f} W with 30% mesh and intake clogging; vs 420 W transient ({meets(cap >= 420.0)}) [MODELED].")
    Pd, dTc = 250.0, 5.0
    cp_w = 4182.0
    mdot = Pd / (cp_w * dTc)
    P(f"Coolant for a {Pd:.0f} W die load [ASSUMED] with a {dTc:.0f} K coolant rise: {mdot * 1000:.2f} g/s = {mdot * 60.0:.3f} L/min of water [DERIVED, cp {cp_w:.0f} J/kgK PUBLISHED]. Die area 300 mm^2 [ASSUMED]: heat flux {Pd / 3.0:.1f} W/cm^2 [DERIVED]. Cold plate resistance 0.08 K/W [ASSUMED]: die-to-coolant rise {Pd * 0.08:.1f} K [DERIVED].")
    P("The liquid block changes where the heat enters the loop, not how much heat the air exhaust must carry; the chassis airflow limit in Loop 1 still sets the sustained watts. A radiator in the air path adds the core pressure drop used in Loop 1's dense case.")
    key("5", "Uncompressed 4K 120 Hz 8-bit frame return is 23.888 Gbps, over the 22.0 and near the 32.0 Gbps assumed USB4 PCIe tunnel rates; use compression or keep display on a dedicated DisplayPort path, and prefer OCuLink for return-path bandwidth.")
    key("5", "USB PD 3.1 EPR tops at 240 W [PUBLISHED], below the 350 W console; a single-cable power exchange is a top-up only.")
    left("5", "Bench the real tunnel throughput and round-trip latency on the chosen USB4 controller and OCuLink cable at 0.5 m and 1.0 m; Gen 4 OCuLink reach is an assumed short-cable limit.")
    left("5", "Hot-plug and ground-loop touch test with Class I and Class II supplies on both ends; scope the shell voltage at connect.")


# =====================================================================================
# LOOP 6 - legacy converters, one-last-boot archive, Heirloom Trophy Vault
# =====================================================================================
def loop6():
    h2("LOOP 6 - Legacy converters, One-Last-Boot archive and Heirloom Trophy Vault")
    h3("6.1 Voltage domains and level shifting")
    P("Retro supply voltage by media. Cartridge families (NES, SNES, Game Boy, Genesis class) run from 5.0 V [PUBLISHED, widely documented]. Memory cards are carried at [ASSUMED] nominal values that must be measured on a sacrificial card before any design freeze: PS1/PS2 class 3.3 V, N64 Controller Pak class 3.3 V, Dreamcast VMU class 3.3 V.")
    P("")
    P("| Media | Vdd | Input high threshold, 0.7 Vdd CMOS [DERIVED] | 3.3 V host high [ASSUMED 3.3] vs threshold | 1.8 V host high vs threshold | 5.0 V into a 3.3 V part over abs max (Vdd + 0.3 V [ASSUMED]) |")
    P("|---|---|---|---|---|---|")
    for nm, vdd in (("5 V cartridge family", 5.0), ("3.3 V memory card family", 3.3)):
        vih = 0.7 * vdd
        over = 5.0 - (vdd + 0.3)
        ov_txt = "not applicable" if vdd >= 5.0 else f"{over:+.2f} V over"
        P(f"| {nm} | {vdd:.1f} V | {vih:.2f} V | {3.3 - vih:+.2f} V ({meets(3.3 >= vih)}) | {1.8 - vih:+.2f} V ({meets(1.8 >= vih)}) | {ov_txt} |")
    P("TTL-threshold 5 V parts accept 2.0 V highs [PUBLISHED], so some 5 V carts read a 3.3 V host fine while CMOS-threshold ones do not; the console cannot know which, so it translates every line.")
    P("Fix (ordered power-up): keyed shell by family so a 3.3 V card never mates a 5 V adapter; adapter-ID resistor read through a 1.0 mA current-limited probe before any rail; rail off by default; load switch with current limit and soft start; level translators held in high impedance until the rail is good plus 10.0 ms; ground-first connector pins; all lines clamped with TVS.")
    C_card, t_ss = 10e-6, 5e-3
    P(f"Soft-start inrush on a {C_card * 1e6:.0f} uF card [ASSUMED] ramping 3.3 V in {t_ss * 1000:.0f} ms: {C_card * 3.3 / t_ss * 1000:.1f} mA [DERIVED], far under a 100 mA limit [ASSUMED].")
    h3("6.2 Hardware write-blocking during the one-last-boot read")
    P("The host micro-controller must never be the only thing between a card and a write. Hardware gate: a small logic device (CPLD class) sits in the data path and decodes the command byte; on a write command it forces the data-out line to high impedance with a pull-up so the card sees idle bytes. Community documentation of the PS1-class card protocol lists read 0x52 and write 0x57 after the 0x81 access byte [PUBLISHED community documentation; verify on a sacrificial card].")
    clk = 250e3
    byte_t = 8.0 / clk
    P(f"Timing: at a {clk / 1000:.0f} kHz card clock a byte takes {byte_t * 1e6:.1f} us [DERIVED]; a 5 ns [ASSUMED] gate decision is {byte_t / 5e-9:.0f}x faster than one byte. The write command is cut off before its address byte completes.")
    P("For cartridges the gate is simpler: the write-enable and chip-select-for-write lines run through a tri-state buffer whose enable is wired to archive mode in hardware and defaults to disabled; battery-backed save RAM is read with write lines held inactive.")
    P("Insertion and removal: card-detect switch before power; no power applied until card-detect has been stable for 50 ms [ASSUMED]; user prompt to remove only after power is dropped. Brownout while a card is powered is the remaining write risk, hence the gate also blocks on low supply.")
    h3("6.3 Read integrity on aging media")
    P("PS1-class card layout: 128 KiB, frames of 128 bytes, one-byte XOR checksum per frame [PUBLISHED community documentation]. A one-byte XOR misses 1 in 256 random corruptions = " + f"{100.0 / 256.0:.4f}% [DERIVED].")
    p_err = 1e-3
    frames = 1024
    miss1 = p_err * (1.0 / 256.0)
    P(f"Per-frame read error chance {p_err} [ASSUMED], {frames} frames: single read, expected undetected bad frames per image {frames * miss1:.5f}; two full reads compared plus a whole-image SHA-256 hash: an undetected error needs identical corruption in both reads, chance per frame about {p_err * p_err / 256.0:.2e}, per image {frames * p_err * p_err / 256.0:.2e} [DERIVED].")
    P("Read policy: at least two full passes compared, a third pass on any mismatched frame, never more than 5 passes [ASSUMED] to limit stress on weak cells; stop and report on a stuck frame rather than retrying forever; keep the raw image and the hash together; write the image only to the console or cartridge, never back to the source.")
    h3("6.4 Heirloom Trophy Vault: parsing and provenance")
    P("Save-file parsers run on untrusted files: memory-safe language or a sandbox process, bounded sizes, no execution of save content. Museum Save provenance record: SHA-256 of the raw image, source family, read date, tool version, pass count. Original in-game dates are only present in some formats (directory timestamps exist in some memory-card layouts and not in others [ASSUMED, verify per format]); where no date exists the vault shows 'date not recorded' instead of inventing one.")
    P("Online sharing label: 'archived from original media' rather than a verified-achievement mark, because a save can be edited before archiving and the console cannot prove otherwise.")
    h3("6.5 U.S. legal boundary checklist (clean-room; for counsel to confirm, not legal advice)")
    chk = [
        ("No bundled BIOS, ROMs or firmware images of third parties", "ship clean-room firmware only"),
        ("Owner-supplied media only", "archive reads the owner's own card, cartridge or unencrypted disc"),
        ("No bypass of access controls on encrypted modern media", "17 U.S.C. section 1201 anti-circumvention provision [PUBLISHED statute]; leave encrypted optical formats out of the reader"),
        ("No third-party trademarks as product names or on the case", "use descriptive compatibility wording in the manual only"),
        ("Saves are the owner's data; games are copies of owner media", "one-time archive flow, no sharing of game images over the online profile"),
        ("Online profile shares trophy metadata only", "no game or save file upload"),
    ]
    for a, b in chk:
        P(f"- {a}: {b}.")
    P("Section 117 backup-copy provisions for computer programs [PUBLISHED statute] and the exemption process for preservation are fact-specific and contested; counsel to confirm before marketing the archive feature.")
    key("6", "Retro 5 V families against 3.3 V and 1.8 V hosts: CMOS-threshold parts need 3.50 V highs, so a bare 3.3 V host misses by 0.20 V and a 1.8 V host by 1.70 V; 5.0 V into a 3.3 V card is 1.40 V over the assumed abs max.")
    key("6", "Write protection during archive is placed in hardware (gate in the data path, default-off write lines), not in the micro-controller firmware alone.")
    left("6", "Measure the real supply voltage and idle current of one sacrificial card per family before freezing the translator and rail design.")
    left("6", "Replay the card protocol with the gate in place and confirm the card is unchanged by hash after 50 archive runs.")
    left("6", "Verify which save formats carry original dates; counsel review of the legal boundary list.")


# =====================================================================================
# LOOP 7 - cross-subsystem combinations and leftovers
# =====================================================================================
def loop7():
    h2("LOOP 7 - Cross-subsystem combinations and leftovers to watch")
    rows = RES["l1rows"]
    gap_c = RES["gap_c"]
    comp_top = RES["comp_top"]
    P("Combination improvements found across Loops 1 to 6, each with the number that supports it:")
    combos = [
        ("Silicone perimeter gasket + keyed alignment bosses + hard-stop magnet seating on vent cartridges, reused on the intake filter",
         f"Floating cartridge on a soft gasket has fn {RES['gasket'][('soft 8 kPa', 8)][3]:.1f} Hz, in the blade-pass range; hard-stop preload with 8 magnets leaves net {RES['gasket'][('soft 8 kPa', 8)][2]:.1f} N vs a 0.5 g dynamic force of {0.110 * 0.5 * G:.3f} N [MODELED/DERIVED]."),
        ("Aerogel-class strip under the Qi pad plus a lateral spreader outside the coil",
         f"Plenum 55.0 C, 3.0 mm aerogel, Qi 0 W: {RES['padtab'][('C: + 3.0 mm aerogel blanket, k 0.020', 55.0, 0.0)]:.2f} C; Qi 5 W without spreader {RES['padtab'][('C: + 3.0 mm aerogel blanket, k 0.020', 55.0, 5.0)]:.2f} C vs with spreader {RES['spread'][('C: + 3.0 mm aerogel blanket, k 0.020', 55.0, 5.0)]:.2f} C [MODELED]."),
        ("Hardware write-gate in the Legacy Memory Card Hub with default-off write lines and low-supply block",
         "Removes the firmware-bug path to a card write; gate decision is far faster than one byte time [DERIVED]."),
        ("Magnet + tapered alignment pins + two bayonet hooks on the Morph seam",
         f"Magnet-only shear {RES['seam']['shear']:.1f} N vs {RES['seam']['F_in']:.0f} N drop inertia (ratio {RES['seam']['shear'] / RES['seam']['F_in']:.4f}); 4 pins at 480 N each plus hooks give shear SF {4 * 480.0 / RES['seam']['F_in']:.2f} [DERIVED]; two bayonet hooks add tension retention."),
        ("Cartridge shell clamped to the front plate and cooled by the lower-band intake of the solid front wall",
         "Uses the intake the 5-wall layout already keeps on the front face; steady NVMe junction falls from the sealed-plastic case [MODELED, Loop 4]."),
        ("Pogo data + power on Morph halves and screen rails, wireless only as fallback",
         "1.0 ms full-speed frame vs 7.5 ms shortest BLE interval [PUBLISHED], 7.5x [DERIVED]."),
        ("Pad compound mu >= 0.50 on keyboard halves, screen feet and kickstand tips",
         f"A single 0.20 kg half needs mu {RES['mu_half']:.3f} [DERIVED] at a 0.6 N horizontal key push [ASSUMED]; compound target 0.50 plus wipe-clean texture."),
    ]
    for a, b in combos:
        P(f"- {a}: {b}")
    h3("7.1 Cross-loop conflicts caught")
    P(f"- Height budget: center plenum gap at 12 deg is {gap_c:.2f} mm; adding the 3.0 mm aerogel strip under the Qi pad leaves {gap_c - 3.0:.2f} mm [DERIVED]; the fan lives in the {comp_top:.2f} mm component zone, not the ceiling plenum.")
    P("- A 200 mm axial fan raises flow and pressure over 180 mm by factors 1.3717 and 1.2346 [DERIVED], but its 30.0 mm thickness consumes the component-zone slack (see 1.4) and its square frame corners meet the cartridge faces; a round shroud ring is the fix.")
    P("- Dock-free shell removes side controller docks, so controller pogo and rail loads sit entirely on the screen rails (Loop 3); the console itself carries only the Qi pad and USB-C ports.")
    P("- Pro tier: liquid block lowers die temperature but the exhaust-air limit in Loop 1 still governs total sustained watts.")
    h3("7.2 Leftovers to watch (open physical-prototype tests, with exact gaps)")
    for lp, txt in LEFT:
        P(f"- Loop {lp}: {txt}")
    P("- Near-miss kept on the list: the 200 mm axial fan beats the 180 mm on flow and pressure but misses by a small slack in the stack and corner gap; recheck with the real fin stack height and a round shroud ring [DERIVED gap, assumed stack].")
    P("- Near-miss kept on the list: the best ring size from Loop 2 sits at the edge of the XL clearance and the small-thumb reach margin; recheck after thumb-mold testing and with a swappable cap height.")


def ledger():
    h2("ITERATION LEDGER (each step: bottleneck caught, fix applied, rerun result)")
    rows = RES["l1rows"]
    fit = RES["fit"]
    k18 = ("180 mm axial", 20.0, "mesh + intake filter 30% clogged")
    k200 = ("200 mm axial", 20.0, "mesh + intake filter 30% clogged")
    k0 = ("180 mm axial", 0.0, "mesh + intake filter 30% clogged")
    kb = ("180 mm radial blower", 20.0, "mesh + intake filter 30% clogged")
    pt, sp = RES["padtab"], RES["spread"]
    gs = RES["gasket"]
    out = RES["l3"]
    tt = RES["l4tt"]
    names = list(tt.keys())
    F_in = RES["seam"]["F_in"]
    L = [
        ("1", 1, f"vent-only model has a core lump of {hv.CORE_REF_DP:.4f} Pa, so the 180 mm axial looks easy ({rows[k0][1]:.2f} C at 350 W, worst dust)", "add 8.0 and 20.0 Pa core cases and 30% clogging", f"180 mm axial at 20.0 Pa: {rows[k18][1]:.2f} C / {rows[k18][2]:.2f} C ({meets(rows[k18][1] <= 50.0)} / {meets(rows[k18][2] <= 55.0)})"),
        ("1", 2, "180 mm axial misses at dense core", "swap to 200 mm axial", f"{rows[k200][1]:.2f} C / {rows[k200][2]:.2f} C; fit slack {fit['200 mm axial'][0]:+.2f} mm height, corner gap {fit['200 mm axial'][1]:+.2f} mm"),
        ("1", 3, "200 mm axial height and square corners do not fit", f"round shroud ring; recover at least {max(0.0, -fit['200 mm axial'][0]):.2f} mm of stack height (for example a thinner base plate)", f"round ring gap {fit['200 mm axial'][2]:+.2f} mm; radial blower stays {-fit['180 mm radial blower'][0]:.2f} mm too tall ({rows[kb][1]:.2f} C / {rows[kb][2]:.2f} C)"),
        ("1", 4, "Qi pad above 38.0 C from plenum heat", "3.0 mm aerogel-class barrier", f"Qi 0 W at 50.0 C plenum {pt[('C: + 3.0 mm aerogel blanket, k 0.020', 50.0, 0.0)]:.2f} C; at 55.0 C {pt[('C: + 3.0 mm aerogel blanket, k 0.020', 55.0, 0.0)]:.2f} C"),
        ("1", 5, "Qi self-heating dominates at 5 W", "6.0 mm barrier plus 3.0x lateral spreader", f"5 W at 55.0 C plenum {sp[('D: + 6.0 mm aerogel blanket, k 0.020', 55.0, 5.0)]:.2f} C; 15 W {sp[('D: + 6.0 mm aerogel blanket, k 0.020', 55.0, 15.0)]:.2f} C (open item)"),
        ("1", 6, "firm gasket out-pushes the magnets; floating cartridge sits in resonance", f"soft gasket on hard-stop bosses with a magnet count chosen from the 1.7 window search (8 magnets at 6.0 N nets {gs[('soft 8 kPa', 8)][2]:.2f} N, above the 25 N comfort band)", f"preload ratio {gs[('soft 8 kPa', 8)][2] / (0.110 * 0.5 * G):.1f} against 0.5 g"),
        ("2", 1, "stated 28.0 mm well and 30.0-32.0 mm collar too small", "cap 16.0 mm, travel limited to 4.5 mm", "27.0 mm well and 31.0 mm collar needed"),
        ("2", 2, "ring 46.0 mm: XL flank force 34.62 gf over the 32.5 gf target", "grid search of ring and button sizes", f"margin sum fixed at {RES['l2sums'][(5.0, 8.0)][0]:+.2f} mm (travel 5.0) or {RES['l2sums'][(4.5, 8.0)][0]:+.2f} mm (travel 4.5); combinations with both margins >= 0: {RES['l2cnt'][0]}"),
        ("2", 3, f"magnet-only seam {RES['seam']['shear']:.1f} N shear vs {F_in:.0f} N drop inertia", "4 tapered pins, then 2 bayonet hooks for rebound tension", f"pin shear SF {4 * 480.0 / F_in:.2f}; hook tension SF {2 * 480.0 / (0.30 * F_in):.2f}"),
        ("3", 1, f"screen alone tips back at {out[(25.0, 'screen only')][3]:.2f} N top-edge force at 25 deg vs 4.0 N touch", "docked halves and keyboard lower and move the center of mass", f"{out[(25.0, 'screen + 2 halves')][3]:.2f} N with halves, {out[(25.0, 'screen + halves + keyboard')][3]:.2f} N with keyboard"),
        ("3", 2, f"handheld mass {out[(25.0, 'screen + 2 halves')][0]:.2f} kg", "mass budget: halves <= 140 g each at a 0.62 kg screen", "needs real masses (open item)"),
        ("3", 3, f"single keyboard half needs mu {RES['mu_half']:.3f}", "pad compound mu >= 0.50 with wipe-clean texture", f"{0.50 / RES['mu_half']:.2f}x margin"),
        ("4", 1, f"sealed plastic cartridge {tt[names[0]][0]:.1f} C steady, throttle at {tt[names[0]][2]:.1f} s", "aluminum shell", f"{tt[names[1]][0]:.1f} C steady, throttle at {tt[names[1]][2]:.1f} s"),
        ("4", 2, "still-air aluminum still throttles", "cage clamped to front plate, then front-plate intake air", f"{tt[names[2]][0]:.1f} C then {tt[names[3]][0]:.1f} C steady"),
        ("4", 3, "M.2 50 cycles vs 7300 swaps", "high-cycle cartridge contact set plus replaceable console-side contact module", "10,000-cycle class contact (SD-class reference)"),
        ("4", 4, "64 MB cache needs 32.0 ms vs 10.0 ms pin-sequence window", "latch until unmount plus flush-on-idle", "window no longer binding"),
        ("5", 1, "uncompressed 4K 120 Hz 8-bit return 23.888 Gbps vs assumed 22.0 to 32.0 Gbps tunnel", "3:1 compression or dedicated display path; OCuLink for return", "OCuLink usable share 37.9% raw, USB4 low tunnel 36.2% compressed"),
        ("5", 2, "PD EPR 240 W vs 350 W console", "treat cable power as a top-up only", "separate supplies for OCuLink"),
        ("6", 1, "bare 3.3 V host misses 3.50 V CMOS threshold by 0.20 V; 5.0 V into a 3.3 V card is 1.40 V over", "per-family keyed shell, ID resistor, rail off by default, translators in high impedance until rail good", "ordered power-up"),
        ("6", 2, "firmware-only write protection during archive", "hardware gate, default-off write lines, low-supply block", "gate decision 6400x faster than one byte"),
    ]
    for lp, n, b, fx, rs in L:
        P(f"- Loop {lp}, iteration {n}: bottleneck: {b}; fix: {fx}; rerun: {rs}.")


def main():
    P("# Console C-tier max-ceiling improvement and stress-test loop (the project, private)")
    P("Ordinary commercial hardware only. No claim text. First-pass screens, not CFD or prototype data. Every figure carries a tag: [PUBLISHED], [MODELED], [DERIVED], [ASSUMED].")
    P("Cross-referenced filed items used only in their ordinary-parts modes: PN-3 64/209,221 (lowest-class liquid block), PPA-FS-E 64/205,075 (modular, repairable units), PPA-FS-G 64/205,090 (hex enclosure menu), PN-8A 64/209,401 section 8.40 (ordinary-parts folding screen).")
    loop1()
    loop2()
    loop3()
    loop4()
    loop5()
    loop6()
    loop7()
    ledger()
    h2("KEY FINDINGS (top bottlenecks caught)")
    for lp, txt in KEY:
        P(f"- Loop {lp}: {txt}")


if __name__ == "__main__":
    main()
