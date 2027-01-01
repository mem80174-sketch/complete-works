#!/usr/bin/env python3
"""Flipped-hex (bipyramid frustum) airflow / thermal / volume / tip-over parametric sim.
Private concept screening, modeled only. Tags: [PUBLISHED] [MODELED] [DERIVED] [ASSUMED].
Fixed foundation: flat hex base = locked 150 mm Hex Cupola base (flat-to-flat 318.697 mm).
"""
import json, math, os
import numpy as np
from scipy.optimize import brentq

OUT = os.path.dirname(os.path.abspath(__file__))
S3 = math.sqrt(3.0)

RHO, CP = 1.165, 1007.0               # [ASSUMED, same as locked model]
MU, KAIR, PR = 1.86e-5, 0.0263, 0.71  # air near 300 K [PUBLISHED]
RC = RHO * CP
H0 = 150.0
A_BASE = 159.3486742963367            # mm base apothem, flat-to-flat 318.697 [DERIVED, locked geom]
A_TOP = 191.218 / 2.0                 # mm top apothem [DERIVED, locked geom]
R_BASE_EQ = math.sqrt(2 * S3 * A_BASE ** 2 / math.pi)  # equal-area circle radius [DERIVED]
WALL_T, SLAB, ROOF = 5.0, 20.0, 3.0    # mm [ASSUMED, locked geom]
Z_FIN0, Z_FIN1 = 25.6, 85.34          # fin ring span [DERIVED, locked stack]
RING_IN, RING_OUT = 45.0, 75.0        # mm [ASSUMED, locked model]
BETA, ETA_FIN = 400.0, 0.85           # [ASSUMED, locked model]
R_DIE_FIN = 0.06                      # K/W die to fin base [ASSUMED, locked model]
FIN_AREA = BETA * math.pi * (0.075 ** 2 - 0.045 ** 2) * ((Z_FIN1 - Z_FIN0) / 1000)
S_GAP = 0.0035                        # m fin channel gap [ASSUMED dense stack]
A_FACE = 2 * math.pi * 0.075 * ((Z_FIN1 - Z_FIN0) / 1000) * 0.70   # fin free-flow face [ASSUMED porosity 0.70]
DP_FIN_REF, DEPTH_REF = 20.0, 0.040   # dense fin law [ASSUMED, locked model]
V_REF = 0.0298 / 0.0141               # m/s [DERIVED, locked model]
FIN_DEPTH = 0.030                     # m [DERIVED]

FANS = {92: dict(pmax=28.0, qmax=0.0250, dba=29.0),
        140: dict(pmax=22.0, qmax=0.0560, dba=27.0)}   # generic quadratic P-Q [ASSUMED retail class, locked model]
R_MIN = 0.30
CHIN_A = 0.00616                      # m2 [DERIVED, locked]
K_CHIN = 1.5                          # [ASSUMED]
K_TOP_GRILLE = 1.6                    # [ASSUMED]
K_REAR_EXIT = 1.2                     # [ASSUMED]
SEP_DEG = 8.0                         # diffuser half-angle separation onset [PUBLISHED, Idelchik ~7-10 deg]
NU_LAM = 7.54                         # laminar fully developed parallel-plate Nu, both walls, const T [PUBLISHED]
SWIRL_COEF, SWIRL_CAP = 0.60, 1.35     # cyclone Nu gain [ASSUMED]
EDGE_COEF, EDGE_CAP = 0.12, 1.25       # facet-edge corner vortex Nu gain [ASSUMED]
K_EDGE_DISS = 0.010                   # [ASSUMED]
CFM = 2118.88

def hex_area(a): return 2.0 * S3 * a * a

def sect_area(kind, a):
    if kind == "cone":
        R = R_BASE_EQ * a / A_BASE
        return math.pi * R * R
    return hex_area(a)

def profile(kind, hw=None, alpha=None, H=H0):
    if kind in ("cupola", "cone"):
        return [(0.0, A_BASE), (H, A_TOP)]
    if kind == "inverted":
        return [(0.0, A_TOP), (H, A_BASE)]
    if kind == "bipyramid":
        return [(0.0, A_BASE), (hw, A_BASE + hw * math.tan(math.radians(alpha))), (H, A_TOP)]
    raise ValueError(kind)

def a_of(bp, z):
    for (z0, a0), (z1, a1) in zip(bp[:-1], bp[1:]):
        if z0 - 1e-9 <= z <= z1 + 1e-9:
            return a0 + (a1 - a0) * (z - z0) / (z1 - z0)
    return bp[-1][1]

def segments(bp):
    return [dict(z0=z0, z1=z1, a0=a0, a1=a1, ang=math.degrees(math.atan2(a1 - a0, z1 - z0)))
            for (z0, a0), (z1, a1) in zip(bp[:-1], bp[1:])]

def geom(kind, bp, H):
    zs = np.linspace(0, H, 3001)
    A_out = np.array([sect_area(kind, a_of(bp, z)) for z in zs])
    A_in = np.array([sect_area(kind, max(a_of(bp, z) - WALL_T, 1.0)) for z in zs])
    m = (zs >= SLAB) & (zs <= H - ROOF)
    V_env = np.trapezoid(A_out, zs) / 1e6
    usable = np.trapezoid(A_in[m], zs[m]) / 1e6
    zcg_u = np.trapezoid(A_out * zs, zs) / np.trapezoid(A_out, zs)
    # mass-weighted CG [ASSUMED masses]: base assembly 3000 g at z 11.6, fin ring 900 g at fin mid,
    # shell 700 g at envelope centroid, top plate + 140 fan 350 g at top
    zcg_m = (3000 * (SLAB / 2 + 1.6) + 900 * 0.5 * (Z_FIN0 + Z_FIN1) + 700 * zcg_u + 350 * (H - ROOF / 2)) / 4950.0
    if kind == "cone":
        a_sup = R_BASE_EQ                      # circular base: support distance = radius
    else:
        a_sup = bp[0][1]                       # hex base: tip over a flat, support = apothem
    return dict(volume_env_L=float(V_env), usable_L=float(usable), zcg_uniform_mm=float(zcg_u), zcg_mass_mm=float(zcg_m),
                tip_uniform_deg=math.degrees(math.atan(a_sup / zcg_u)), tip_mass_deg=math.degrees(math.atan(a_sup / zcg_m)),
                base_area_cm2=sect_area(kind, bp[0][1]) / 100.0, widest_area_cm2=max(sect_area(kind, a) for _, a in bp) / 100.0,
                footprint_eff_L_per_m2=usable / (sect_area(kind, bp[0][1]) / 1e6),
                overhang_flat_mm=2 * (max(a for _, a in bp) - bp[0][1]) if kind != "cone" else 0.0)

def diffuser_K(A1, A2, half_deg):
    """Idelchik diffuser: expansion shock + friction, on inlet velocity [PUBLISHED form]."""
    n = A2 / A1
    if n <= 1.0:
        return 0.0
    full = math.radians(2 * max(half_deg, 0.05))
    phi = min(3.2 * math.tan(full / 2) ** 1.25, 1.0)
    k_exp = phi * (1 - 1 / n) ** 2
    k_fr = 0.02 / (8 * math.sin(full / 2)) * (1 - 1 / n ** 2)
    return k_exp + k_fr

def contraction_K(A1, A2, half_deg):
    """Smooth contraction, on outlet velocity [PUBLISHED Idelchik range]."""
    if A2 >= A1:
        return 0.0
    return 0.5 * (1 - A2 / A1) ** 0.75 * 0.6 * math.sin(math.radians(min(half_deg, 90))) + 0.02

def shell_losses(kind, bp, Q):
    segs = segments(bp)
    dP = 0.0; res = {}
    for s in segs:
        A1 = sect_area(kind, s["a0"] - WALL_T) / 1e6
        A2 = sect_area(kind, s["a1"] - WALL_T) / 1e6
        if s["ang"] > 0.05:
            K = diffuser_K(A1, A2, s["ang"]); v = Q / A1
        elif s["ang"] < -0.05:
            K = contraction_K(A1, A2, -s["ang"]); v = Q / A2
        else:
            K, v = 0.0, 0.0
        dP += K * 0.5 * RHO * v * v
    if len(segs) == 2:
        delta = segs[0]["ang"] - segs[1]["ang"]
        Kb = 0.5 * (0.946 * math.sin(math.radians(delta / 2)) ** 2 + 2.05 * math.sin(math.radians(delta / 2)) ** 4)  # Weisbach bend, rounded ridge relief 0.5 [PUBLISHED form, ASSUMED relief]
        v = Q / (sect_area(kind, segs[0]["a1"] - WALL_T) / 1e6)
        dP += Kb * 0.5 * RHO * v * v
        res["waist_turn_deg"] = delta
    if kind != "cone":
        stretch = sum(abs(s["a1"] - s["a0"]) / s["a0"] for s in segs)
        v = Q / (sect_area(kind, min(s["a0"] for s in segs)) / 1e6)
        dP += K_EDGE_DISS * 6 * stretch * 0.5 * RHO * v * v
    res["dP"] = dP
    return res

def fin_dp(Q):
    v = Q / A_FACE
    return DP_FIN_REF * (FIN_DEPTH / DEPTH_REF) * (v / V_REF) ** 2

def fan_dp(size, r, q):
    f = FANS[size]
    qm = f["qmax"] * r
    return f["pmax"] * r * r * (1 - (q / qm) * abs(q / qm))

K_RECIRC = 2.0   # reversed top-fan branch resistance multiplier [ASSUMED]

def solve_flow(kind, bp, H, r):
    """Front 92 mm intake fan (series with chin) feeding the chamber; chamber exhausted by
    top 140 mm fan and 3 rear 92 mm fans in parallel. Plenum gauge = chamber pressure above the fin ring."""
    def q_branch(size, Kexit, D, p_pl):
        Af = math.pi / 4 * (D / 1000.0) ** 2
        kf = Kexit * 0.5 * RHO / Af ** 2
        def f(q):
            k = kf * (K_RECIRC if q < 0 else 1.0)
            return p_pl + fan_dp(size, r, q) - k * q * abs(q)
        return brentq(f, -0.3, 0.3, xtol=1e-13)
    def exhaust(p_pl):
        qt = q_branch(140, K_TOP_GRILLE, 140, p_pl)
        qr = q_branch(92, K_REAR_EXIT, 92, p_pl)
        return qt + 3 * qr, qt, qr
    kchin = K_CHIN * 0.5 * RHO / CHIN_A ** 2
    def q_intake(p_pl):
        def f(Q):
            return fan_dp(92, r, Q) - kchin * Q * abs(Q) - shell_losses(kind, bp, Q)["dP"] - fin_dp(Q) - p_pl
        return brentq(f, -0.3, 0.3, xtol=1e-13)
    p_pl = brentq(lambda p: q_intake(p) - exhaust(p)[0], -60, 60, xtol=1e-11)
    Qe, qt, qr = exhaust(p_pl)
    return dict(Q=q_intake(p_pl), Q_top=qt, Q_rear_each=qr, p_plenum=p_pl)

def sep_penalty(bp):
    return sum(0.25 * (s["ang"] - SEP_DEG) for s in segments(bp) if s["ang"] > SEP_DEG)  # [ASSUMED] 0.25 dB per deg

def noise_at_speed(r, bp):
    L = [FANS[92]["dba"] + 50 * math.log10(r)] * 4 + [FANS[140]["dba"] + 50 * math.log10(r)]
    return 10 * math.log10(sum(10 ** (x / 10) for x in L)) + sep_penalty(bp)

def speed_for_dba(bp, target):
    f = lambda r: noise_at_speed(r, bp) - target
    if f(R_MIN) > 0:
        return R_MIN
    return brentq(f, R_MIN, 1.0, xtol=1e-12)

def gnielinski_nu(Re):
    fr = (0.790 * math.log(Re) - 1.64) ** -2
    return (fr / 8) * (Re - 1000) * PR / (1 + 12.7 * math.sqrt(fr / 8) * (PR ** (2 / 3) - 1))

def base_nu(v):
    Dh = 2 * S_GAP
    Re = RHO * v * Dh / MU
    if Re < 2300:
        Nu = NU_LAM
    elif Re < 4000:
        w = (Re - 2300) / 1700
        Nu = (1 - w) * NU_LAM + w * gnielinski_nu(4000)
    else:
        Nu = gnielinski_nu(Re)
    return Nu * KAIR / Dh, Re, Nu

def overlap(z0, z1):
    return max(0.0, min(Z_FIN1, z1) - max(Z_FIN0, z0)) / (Z_FIN1 - Z_FIN0)

def enhancement(kind, bp, H):
    segs = segments(bp)
    # corner vortices: each segment's stretch weighted by its overlap with the fin zone, doubled share at a waist ridge [MODELED]
    Ec = 1.0; stretch_w = 0.0
    if kind != "cone":
        ridge = 1.0 if len(segs) == 2 else 0.0
        for s in segs:
            stretch_w += abs(s["a1"] - s["a0"]) / s["a0"] * overlap(s["z0"], s["z1"])
        Ec = min(1.0 + EDGE_COEF * stretch_w * (1 + 0.5 * ridge), EDGE_CAP)
    # cyclone swirl: converging crown amplifies fan swirl by angular momentum (radius ratio), weighted by fin overlap [MODELED]
    Es = 1.0; ratio = 1.0
    top = segs[-1]
    if top["ang"] < -0.05:
        ov = overlap(top["z0"], top["z1"])
        ratio = top["a0"] / top["a1"]
        Es = min(1.0 + SWIRL_COEF * (ratio ** 2 - 1.0) * math.sin(math.radians(-top["ang"])) * ov, SWIRL_CAP)
    Esep = 1.0
    for s in segs:
        if s["ang"] > SEP_DEG:
            Esep *= 1.0 - 0.006 * (s["ang"] - SEP_DEG) * overlap(s["z0"], s["z1"])
    return dict(E_corner=Ec, E_swirl=Es, E_sep=Esep, E_total=Ec * Es * Esep, stretch_finzone=stretch_w, swirl_ratio=ratio)

def thermal(kind, bp, H, Q, P):
    v = Q / A_FACE
    h, Re, Nu = base_nu(v)
    E = enhancement(kind, bp, H)
    he = h * E["E_total"] * ETA_FIN
    m = RC * Q
    ntu = he * FIN_AREA / m
    eps = 1 - math.exp(-ntu)
    dTs = P / (m * eps)
    return dict(h_plain=h, Re=Re, Nu=Nu, h_eff=he, ntu=ntu, eps=eps, dT_air=P / m, dT_fin_surface=dTs,
                dT_junction=dTs + P * R_DIE_FIN, **E)

def evaluate(kind, label, hw=None, alpha=None, H=H0, dba=30.0):
    bp = profile(kind, hw, alpha, H)
    r = speed_for_dba(bp, dba)
    fl = solve_flow(kind, bp, H, r)
    Q = fl["Q"]
    kchin = K_CHIN * 0.5 * RHO / CHIN_A ** 2
    sl = shell_losses(kind, bp, Q)
    out = dict(label=label, kind=kind, H_mm=H, waist_h_mm=hw, flare_deg=alpha, fan_speed=r,
               noise_dba=noise_at_speed(r, bp), sep_penalty_dba=sep_penalty(bp),
               Q_m3s=Q, CFM=Q * CFM, Q_top_m3s=fl["Q_top"], Q_rear_each_m3s=fl["Q_rear_each"], p_plenum_Pa=fl["p_plenum"],
               dP_chin_Pa=kchin * Q * Q, dP_fin_Pa=fin_dp(Q), dP_shell_Pa=sl["dP"],
               dP_total_Pa=kchin * Q * Q + fin_dp(Q) + sl["dP"], profile=bp, segments=segments(bp))
    if kind == "bipyramid":
        out["inward_deg"] = -out["segments"][1]["ang"]
        out["waist_flat_to_flat_mm"] = 2 * bp[1][1]
        out["waist_h_in"] = hw / 25.4
        out["waist_overhang_each_side_mm"] = bp[1][1] - A_BASE
    for P in (220.0, 300.0):
        out["thermal_%dW" % int(P)] = thermal(kind, bp, H, Q, P)
    out.update(geom(kind, bp, H))
    return out

def main():
    key = lambda d: d["thermal_300W"]["dT_junction"]
    refs = [evaluate("cupola", "Current 150 mm Hex Cupola"),
            evaluate("cone", "Pure upward-converging circular frustum"),
            evaluate("inverted", "Pure inverted truncated hex frustum (flipped cupola)")]
    hws = np.unique(np.concatenate([np.round(np.arange(50.0, 100.01, 2.5), 3), [76.2]]))
    als = np.round(np.arange(4.0, 22.01, 1.0), 3)
    sweep = [evaluate("bipyramid", "project bipyramid", float(hw), float(al)) for hw in hws for al in als]
    win = min(sweep, key=key)
    # fine refinement around the coarse selection, 0.5 mm x 0.25 deg, still inside 50-100 mm and 4-22 deg
    fine = [evaluate("bipyramid", "project bipyramid", float(hw), float(al))
            for hw in np.arange(max(50, win["waist_h_mm"] - 2.5), min(100, win["waist_h_mm"] + 2.5) + 1e-9, 0.5)
            for al in np.arange(max(4, win["flare_deg"] - 1.0), min(22, win["flare_deg"] + 1.0) + 1e-9, 0.25)]
    winf = min(fine, key=key)
    if key(winf) < key(win):
        win = winf
    heights = [min([evaluate("bipyramid", "project bipyramid", float(hw), float(al), H) for hw in hws for al in als], key=key)
               for H in (150.0, 155.0, 160.0, 165.0)]
    target = key(refs[0])
    def dba_for_dT(kind, hw=None, al=None):
        bp = profile(kind, hw, al)
        def f(dba):
            r = speed_for_dba(bp, dba)
            return key_thermal(kind, bp, solve_flow(kind, bp, H0, r)["Q"]) - target
        lo, hi = noise_at_speed(R_MIN, bp) + 1e-6, noise_at_speed(1.0, bp)
        if f(hi) > 0: return None
        if f(lo) < 0: return lo
        return brentq(f, lo, hi, xtol=1e-7)
    def key_thermal(kind, bp, Q):
        return thermal(kind, bp, H0, Q, 300.0)["dT_junction"]
    matched = dict(target_dT_300W=target, cupola=dba_for_dT("cupola"), cone=dba_for_dT("cone"), inverted=dba_for_dT("inverted"),
                   bipyramid=dba_for_dT("bipyramid", win["waist_h_mm"], win["flare_deg"]))
    band = {str(db): dict(cupola=key(evaluate("cupola", "c", dba=db)),
                          winner=key(evaluate("bipyramid", "w", win["waist_h_mm"], win["flare_deg"], dba=db))) for db in (28.0, 32.0)}
    near = sorted([dict(waist_h_mm=d["waist_h_mm"], waist_h_in=d["waist_h_mm"] / 25.4, flare_deg=d["flare_deg"],
                        inward_deg=d["inward_deg"], dT_300W=key(d), gap_C=key(d) - key(win))
                   for d in sweep if 0 < key(d) - key(win) <= 0.30], key=lambda x: x["gap_C"])
    j76 = [d for d in sweep if abs(d["waist_h_mm"] - 76.2) < 1e-6]
    j76best = min(j76, key=key)
    # boundary check: does dT keep falling past 100 mm waist at the selected flare?
    beyond = [dict(waist_h_mm=hw, dT_300W=key(evaluate("bipyramid", "x", hw, win["flare_deg"]))) for hw in (100.0, 105.0, 110.0, 115.0, 120.0)]
    # coefficient sensitivity: re-evaluate ranking under +/- changes is not re-run here; report gains instead
    res = dict(meta=dict(title="Flipped-hex bipyramid frustum airflow, thermal, volume and tip-over parametric sim",
                         date="2026-12-12", version="v2: top-fan direction, laminar fin Nu, fin-zone overlap weighting",
                         fixed_foundation="flat hex base flat-to-flat 318.697 mm (locked Hex Cupola base) [DERIVED, locked]",
                         fans="front 92 mm intake + 3 rear 92 mm exhaust + top 140 mm exhaust, generic quadratic P-Q [ASSUMED class, locked model]",
                         acoustic_match_dba=30.0, loads_W=[220, 300]),
               references=refs, sweep=sweep, fine_refinement=fine, selected=win, design_76mm_best=j76best,
               height_check=heights, matched_cooling_dba_300W=matched, acoustic_band_check_300W=band,
               leftovers_within_0p30C=near, beyond_sweep_check=beyond,
               sweep_grid=dict(waist_h_mm=[float(x) for x in hws], flare_deg=[float(x) for x in als]))
    with open(os.path.join(OUT, "flipped_hex_results.json"), "w") as f:
        json.dump(res, f, indent=1, default=float)
    for d in refs + [win, j76best] + heights:
        t3, t2 = d["thermal_300W"], d["thermal_220W"]
        print("%-44s H %.0f hw %s al %s | r %.4f | CFM %.2f top %.4f rear %.4f ppl %.2f | dP %.2f shell %.4f | dT300 %.2f dT220 %.2f | E %.3f c %.3f s %.3f | Re %.0f Nu %.2f | useL %.3f env %.3f | tipU %.2f tipM %.2f | inw %s" % (
            d["label"], d["H_mm"], d["waist_h_mm"], d["flare_deg"], d["fan_speed"], d["CFM"], d["Q_top_m3s"], d["Q_rear_each_m3s"], d["p_plenum_Pa"],
            d["dP_total_Pa"], d["dP_shell_Pa"], t3["dT_junction"], t2["dT_junction"], t3["E_total"], t3["E_corner"], t3["E_swirl"],
            t3["Re"], t3["Nu"], d["usable_L"], d["volume_env_L"], d["tip_uniform_deg"], d["tip_mass_deg"],
            None if "inward_deg" not in d else round(d["inward_deg"], 2)))
    print("matched", matched); print("band", band); print("beyond", beyond)
    print("near", [(n["waist_h_mm"], n["flare_deg"], round(n["gap_C"], 3)) for n in near[:15]])

if __name__ == "__main__":
    main()
