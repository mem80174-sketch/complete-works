#!/usr/bin/env python3
"""Rev 5 Upside-Down Hex Diamond console: parametric geometry, fan layout, riblet/liner,
cooled foot pad, mode envelope and full-feature packaging sweep.
Private concept screening, modeled only (lumped network, not CFD, not prototype data).
C-tier public-safe consumer gaming hardware only. No claim text.
Tags: [PUBLISHED] published data or correlation form, [MODELED] model output,
[DERIVED] computed from other values, [ASSUMED] modeling assumption.
Shared physics is imported unchanged from the Rev 4 basis (flipped_hex_sim.py) so Rev 4 numbers reproduce.
"""
import json, math, os, sys, itertools
import numpy as np
from scipy.optimize import brentq
from scipy.spatial import ConvexHull

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/workspace/legal/private-concepts/flipped-hex-airflow-sim-2026-12-12")
import flipped_hex_sim as fs   # Rev 4 shared model (fan curves, shell losses, fin law, thermal)

S3 = math.sqrt(3.0)
CFM = fs.CFM
RHO, CP, MU, KAIR = fs.RHO, fs.CP, fs.MU, fs.KAIR

# ---------------------------------------------------------------- baseline (Rev 4 locked)
REV4 = dict(F2F=318.6973485926734, H=150.0, hw=50.0, flare=8.0, top_F2F=191.218,
            r92=0.7546000000000002, r140=0.850169282928963)
REV4_STACK = dict(feet=6.0, bay=10.0, plate=3.0, pcb=1.6, pad=1.0, vc=4.0)   # sums to z_vc_top 25.6 [locked geom JSON]
FIN_TOP_GAP = 64.66        # mm, H - fin top (150 - 85.34) [DERIVED from locked stack]
TOP_FAN_Y, TOP_FAN_FRAME_HALF = 15.0, 72.0   # mm [locked Rev 4]
T_AMB, TJ_LIM = 25.0, 95.0                   # C [ASSUMED locked]

# ---------------------------------------------------------------- fan classes
# 92 and 140 are the locked Rev 4 class [ASSUMED]; 80 and 120 interpolated log-log in diameter [ASSUMED]
def _interp(D, v92, v140, log=True):
    n = math.log(v140 / v92) / math.log(140 / 92)
    return v92 * (D / 92.0) ** n
FANS = {92: dict(fs.FANS[92]), 140: dict(fs.FANS[140])}
for D in (80, 120):
    FANS[D] = dict(pmax=_interp(D, 28.0, 22.0), qmax=_interp(D, 0.0250, 0.0560),
                   dba=29.0 + (27.0 - 29.0) * math.log(D / 92.0) / math.log(140 / 92.0))
DN = {D: _interp(D, 92 * 2500.0, 140 * 1400.0) for D in (80, 92, 120, 140)}
RPM_MAX = {D: DN[D] / D for D in DN}         # 92: 2500, 140: 1400 locked [ASSUMED]; 80/120 interpolated
fs.FANS.update({80: FANS[80], 120: FANS[120]})

def fan_dp(D, r, q):
    return fs.fan_dp(D, r, q)                 # affinity-scaled quadratic P-Q (extends to r > 1 for boost SKU)

def fan_db(D, r):
    return FANS[D]["dba"] + 50.0 * math.log10(r)

def dbsum(levels):
    return 10.0 * math.log10(sum(10.0 ** (x / 10.0) for x in levels))

# ---------------------------------------------------------------- geometry
def apothems(F2F, H, hw, flare, top_F2F=REV4["top_F2F"]):
    ab = F2F / 2.0
    aw = ab + hw * math.tan(math.radians(flare))
    at = top_F2F / 2.0
    return ab, aw, at

def hexv(a, z, rot_deg=0.0):
    R = 2 * a / S3
    return [(R * math.cos(math.radians(rot_deg + 60 * k)), R * math.sin(math.radians(rot_deg + 60 * k)), z) for k in range(6)]

def a_at(z, F2F, H, hw, flare):
    ab, aw, at = apothems(F2F, H, hw, flare)
    if z <= hw:
        return ab + (aw - ab) * z / hw
    return aw + (at - aw) * (z - hw) / (H - hw)

def polygon_area(pts):
    hull = ConvexHull(np.array(pts)); return float(hull.volume)

def geometry(F2F, H, hw, flare, tri_crown):
    """Flats at front/back (y = -a front, +a rear); vertices of base/waist at 0,60.. deg -> rot 0 puts vertices on x axis.
    tri_crown: top hex rotated 30 deg so the crown breaks into 12 triangular facets (diamond option)."""
    ab, aw, at = apothems(F2F, H, hw, flare)
    rot_t = 30.0 if tri_crown else 0.0
    V = hexv(ab, 0.0) + hexv(aw, hw) + hexv(at, H, rot_t)
    hull = ConvexHull(np.array(V))
    vol = hull.volume / 1e6
    facets = []
    for eq in hull.equations:
        n = eq[:3]
        if abs(n[2]) > 0.999: continue
        incl_h = math.degrees(math.acos(abs(n[2])))   # facet surface angle from horizontal
        facets.append(dict(nz=float(n[2]), from_horizontal_deg=incl_h, from_vertical_deg=90.0 - incl_h, up=bool(n[2] > 0)))
    uniq = {}
    for f in facets:
        k = (round(f["from_horizontal_deg"], 4), f["up"])
        uniq[k] = uniq.get(k, 0) + 1
    # crown triangle facet angles from exact 3D normals (only the triangulated crown)
    crown = sorted({round(f["from_horizontal_deg"], 6) for f in facets if f["up"]})
    flare_face = sorted({round(f["from_horizontal_deg"], 6) for f in facets if not f["up"]})
    trap_crown_from_vertical = math.degrees(math.atan((aw - at) / (H - hw)))
    base_area = 2 * S3 * ab ** 2
    waist_area = 2 * S3 * aw ** 2
    return dict(F2F_base=F2F, H=H, hw=hw, flare_deg=flare, tri_crown=tri_crown,
                a_base=ab, a_waist=aw, a_top=at, F2F_waist=2 * aw, across_corners_base=4 * ab / S3,
                across_corners_waist=4 * aw / S3, envelope_L=vol, facet_count=len(facets),
                crown_facet_from_horizontal_deg=crown, flare_facet_from_horizontal_deg=flare_face,
                trapezoid_crown_from_vertical_deg=trap_crown_from_vertical,
                trapezoid_crown_from_horizontal_deg=90.0 - trap_crown_from_vertical,
                footprint_base_cm2=base_area / 100.0, footprint_waist_cm2=waist_area / 100.0,
                base_edge_mm=2 * ab / S3, waist_edge_mm=2 * aw / S3)

def facet_edge_at(z, g):
    return 2 * a_at(z, g["F2F_base"], g["H"], g["hw"], g["flare_deg"]) / S3

def front_face_width(z, g):
    """Horizontal width of the front-facing face at height z. Trapezoid crown: hex edge at z.
    Triangular crown: up-pointing triangle, base = waist front edge, apex at top front vertex."""
    if z <= g["hw"] or not g["tri_crown"]:
        return facet_edge_at(z, g)
    t = (z - g["hw"]) / (g["H"] - g["hw"])
    return g["waist_edge_mm"] * (1 - t)

def front_skin_y(z, g):
    """Distance from center to the front skin along -y at height z (both crown types)."""
    if z <= g["hw"] or not g["tri_crown"]:
        return a_at(z, g["F2F_base"], g["H"], g["hw"], g["flare_deg"])
    t = (z - g["hw"]) / (g["H"] - g["hw"])
    Rt = 2 * g["a_top"] / S3          # top vertex points front when rotated 30 deg
    return g["a_waist"] * (1 - t) + Rt * t

# ---------------------------------------------------------------- stack and fin
def stack(bay):
    s = dict(REV4_STACK); s["bay"] = bay
    z_vc_top = sum(s.values())
    return s, z_vc_top

def set_fin(H, bay):
    _, z0 = stack(bay)
    z1 = H - FIN_TOP_GAP
    fin_h = z1 - z0
    fs.Z_FIN0, fs.Z_FIN1 = z0, z1
    fs.FIN_AREA = fs.BETA * math.pi * (0.075 ** 2 - 0.045 ** 2) * (fin_h / 1000.0)
    fs.A_FACE = 2 * math.pi * 0.075 * (fin_h / 1000.0) * 0.70
    return dict(z_fin0=z0, z_fin1=z1, fin_h_mm=fin_h, fin_area_m2=fs.FIN_AREA, fin_face_m2=fs.A_FACE)

def profile(g):
    return [(0.0, g["a_base"]), (g["hw"], g["a_waist"]), (g["H"], g["a_top"])]

# ---------------------------------------------------------------- fan layouts
WALL_GAP = 75.0      # mm, rear of console to room wall [ASSUMED user placement]
def k_wall_flat(D, n, s=WALL_GAP):
    Af = math.pi * D * D / 4; Aesc = 2 * D * (n + 1) * s / n   # shared escape band of a row of n pods [MODELED]
    return (Af / Aesc) ** 2
def k_wall_facet(D, s=WALL_GAP, off_deg=60.0):
    Af = math.pi * D * D / 4; seff = s / math.cos(math.radians(off_deg)) if off_deg < 89 else 10 * s
    return (Af / (math.pi * D * seff)) ** 2
def k_wall_center(D, s=WALL_GAP):
    Af = math.pi * D * D / 4; return (Af / (math.pi * D * s)) ** 2

CHIN = dict(D=92, K=fs.K_CHIN, A=fs.CHIN_A)
SIDE80_A, SIDE80_K = 0.0050, 1.5        # m2 free area, K of each lower-side assist louver [ASSUMED]

def layouts(wall=True):
    L = {}
    w = (lambda v: v) if wall else (lambda v: 0.0)
    L["A"] = dict(name="A: flat-back 3x92 rear pods + 140 top (Rev 4 baseline)", rear=[(92, w(k_wall_flat(92, 3)))] * 3, side_in=[], row_mm=3 * 92 + 2 * 4 + 2 * 4, distributed=False, center_bay=False)
    L["B"] = dict(name="B: distributed 3x92, one per rear facet (rear-left, rear, rear-right) + 140 top", rear=[(92, w(k_wall_facet(92))), (92, w(k_wall_center(92))), (92, w(k_wall_facet(92)))], side_in=[], row_mm=0, distributed=True, center_bay=False)
    L["C"] = dict(name="C: flat-back 2x120 rear pods + 140 top", rear=[(120, w(k_wall_flat(120, 2)))] * 2, side_in=[], row_mm=2 * 120 + 4 + 8, distributed=False, center_bay=False)
    L["D"] = dict(name="D: distributed 2x120 on rear-left and rear-right facets + center I/O bay on the middle rear facet + 140 top", rear=[(120, w(k_wall_facet(120)))] * 2, side_in=[], row_mm=0, distributed=True, center_bay=True)
    L["E"] = dict(name="E: flat-back 4x80 rear pods + 140 top", rear=[(80, w(k_wall_flat(80, 4)))] * 4, side_in=[], row_mm=4 * 80 + 3 * 4 + 8, distributed=False, center_bay=False)
    L["F"] = dict(name="F: flat-back 3x92 rear + 2x80 lower-side assist intakes + 140 top", rear=[(92, w(k_wall_flat(92, 3)))] * 3, side_in=[80, 80], row_mm=3 * 92 + 16, distributed=False, center_bay=False)
    L["G"] = dict(name="G (combo leftover): D plus 2x80 lower-side assist intakes", rear=[(120, w(k_wall_facet(120)))] * 2, side_in=[80, 80], row_mm=0, distributed=True, center_bay=True)
    return L

def solve_net(lay, r_in, r_r, r_t, r_s, bp, extra_top_K=0.0, foot_gap=None):
    """Intakes (front 92 behind chin, optional side 80s, optional foot-gap parallel path) feed lower plenum p_low;
    shell + fin loss to upper plenum p_pl; exhaust = top 140 (grille K 1.6) + rear fans in parallel. Gauge Pa."""
    kchin = CHIN["K"] * 0.5 * RHO / CHIN["A"] ** 2
    ks = SIDE80_K * 0.5 * RHO / SIDE80_A ** 2
    def q_fan_branch(D, r, kser, p, sign):
        # sign=+1 intake: fan_dp(q) - k q|q| - p = 0 ; sign=-1 exhaust: p + fan_dp(q) - k q|q| = 0
        def f(q):
            k = kser * (fs.K_RECIRC if (sign < 0 and q < 0) else 1.0)
            return (fan_dp(D, r, q) - k * q * abs(q) - p) if sign > 0 else (p + fan_dp(D, r, q) - k * q * abs(q))
        return brentq(f, -0.4, 0.4, xtol=1e-12)
    def inlet_suction(q):
        # chin (turbulent K) in parallel with the laminar foot-pad gap slot, both feeding the front fan inlet
        if foot_gap is None:
            return kchin * q * abs(q), q, 0.0
        if q <= 0:
            return kchin * q * abs(q), q, 0.0
        s = brentq(lambda s: math.sqrt(s / kchin) + foot_gap["C"] * s - q, 0.0, kchin * q * q + 1e-9, xtol=1e-13)
        return s, math.sqrt(s / kchin), foot_gap["C"] * s
    def intake(p_low):
        q = brentq(lambda q: fan_dp(92, r_in, q) - inlet_suction(q)[0] - p_low, -0.4, 0.4, xtol=1e-12)
        _, qc, qg = inlet_suction(q)
        qs = [q_fan_branch(80, r_s, ks, p_low, +1) for _ in lay["side_in"]]
        return q + sum(qs), q, qs, qg
    At = math.pi / 4 * 0.140 ** 2
    kt = (fs.K_TOP_GRILLE + extra_top_K) * 0.5 * RHO / At ** 2
    def exhaust(p_pl):
        qt = q_fan_branch(140, r_t, kt, p_pl, -1)
        qr = []
        cache = {}
        for D, kw in lay["rear"]:
            key = (D, round(kw, 12))
            if key not in cache:
                Af = math.pi / 4 * (D / 1000.0) ** 2
                cache[key] = q_fan_branch(D, r_r, (fs.K_REAR_EXIT + kw) * 0.5 * RHO / Af ** 2, p_pl, -1)
            qr.append(cache[key])
        return qt + sum(qr), qt, qr
    def resid(p_low):
        Q = intake(p_low)[0]
        p_pl = p_low - fs.shell_losses("bipyramid", bp, Q)["dP"] - fs.fin_dp(Q)
        return exhaust(p_pl)[0] - Q
    p_low = brentq(resid, -80, 80, xtol=1e-10)
    Q, qf, qs, qg = intake(p_low)
    p_pl = p_low - fs.shell_losses("bipyramid", bp, Q)["dP"] - fs.fin_dp(Q)
    Qe, qt, qr = exhaust(p_pl)
    return dict(Q=Q, Q_front=qf, Q_side=qs, Q_gap=qg, Q_top=qt, Q_rear=qr, p_low=p_low, p_pl=p_pl,
                dP_chin=inlet_suction(qf)[0], dP_fin=fs.fin_dp(Q), dP_shell=fs.shell_losses("bipyramid", bp, Q)["dP"])

# ---------------------------------------------------------------- acoustics, liner, riblets
LINER = dict(alpha=[0.45, 0.65, 0.85],   # 1-4 kHz absorption of 10 mm open-cell micro-ribbed matting [ASSUMED range]
             band_frac=0.55,              # share of A-weighted fan energy in 1-4 kHz [ASSUMED]
             inside_share=0.5,            # half of each fan's sound power radiates into the chassis [ASSUMED]
             L_plenum=0.12, L_chin=0.040) # m lined path lengths [ASSUMED]
def sivian_dB_per_m(alpha, P, S):
    return 1.05 * alpha ** 1.4 * P / S    # Sivian lined-duct attenuation form [PUBLISHED form, approximate]
def liner_IL(g, alpha):
    a_in = g["a_waist"] - 5.0
    S = 2 * S3 * (a_in / 1000.0) ** 2; P = 6 * (2 * a_in / S3) / 1000.0
    chin_P = 2 * (0.140 + 0.044); chin_S = CHIN["A"]
    return sivian_dB_per_m(alpha, P, S) * LINER["L_plenum"] + sivian_dB_per_m(alpha, chin_P, chin_S) * LINER["L_chin"]
def noise(lay, r_in, r_r, r_t, r_s, bp, liner_il=0.0):
    fans = [(92, r_in)] + [(D, r_r) for D, _ in lay["rear"]] + [(140, r_t)] + [(80, r_s) for _ in lay["side_in"]]
    L = []
    for D, r in fans:
        lv = fan_db(D, r)
        if liner_il > 0:
            ins = lv + 10 * math.log10(LINER["inside_share"])
            out = lv + 10 * math.log10(1 - LINER["inside_share"])
            ins += 10 * math.log10((1 - LINER["band_frac"]) + LINER["band_frac"] * 10 ** (-liner_il / 10))
            L += [ins, out]
        else:
            L.append(lv)
    return dbsum(L) + fs.sep_penalty(bp)

RIBLET = dict(dr_range=[0.05, 0.08], s_plus=15.0)   # 5-8% turbulent skin-friction cut near s+ ~15 [PUBLISHED, Walsh 1983; Bechert et al. 1997]
def riblet_effect(Q, g):
    out = {}
    a_in = g["a_waist"] - 5.0
    S = 2 * S3 * (a_in / 1000.0) ** 2; P = 6 * (2 * a_in / S3) / 1000.0; Dh = 4 * S / P
    for name, A, Ph, L in (("plenum", S, P, (g["H"] - 25.0) / 1000.0), ("chin_duct", CHIN["A"], 2 * (0.140 + 0.044), 0.040)):
        v = Q / A; Dh = 4 * A / Ph; Re = RHO * v * Dh / MU
        f = 0.316 * Re ** -0.25 if Re > 4000 else (64.0 / Re)
        dp = f * L / Dh * 0.5 * RHO * v * v
        utau = v * math.sqrt(f / 8); s_opt = RIBLET["s_plus"] * (MU / RHO) / utau if Re > 4000 else None
        out[name] = dict(v_ms=v, Re=Re, turbulent=Re > 4000, dP_wall_Pa=dp, riblet_spacing_mm=None if s_opt is None else s_opt * 1000,
                         dP_saved_Pa=[dp * d if Re > 4000 else 0.0 for d in RIBLET["dr_range"]])
    return out

# ---------------------------------------------------------------- cooled foot pad
FOOT = dict(gap_mm=6.0, gap_len_m=0.20, T_src=50.0, R_path=0.50, fin_mult=1.8, aux_frac=0.12, plate_t_mm=3.0)
# gap = locked 6.0 mm feet; T_src VRM/PSU spreader interface [ASSUMED, near the 41.27-49.41 C modeled VRM range];
# R_path pads + rails to plate [ASSUMED]; underside micro-fin area multiplier [ASSUMED]; VRM+PSU share of load [ASSUMED]
def foot_pad(g, drawer_area_m2):
    a_in = g["a_base"] - 5.0
    A_base = 2 * S3 * (a_in / 1000.0) ** 2
    A_spread = max(A_base - drawer_area_m2, 0.0)
    h = FOOT["gap_mm"] / 1000.0
    width = 2 * (2 * a_in / S3) / 1000.0 * 0.75    # front-half perimeter feeding the chin [ASSUMED 0.75 of 2 edges]
    C = width * h ** 3 / (12 * MU * FOOT["gap_len_m"])   # laminar slot conductance m3/s per Pa [PUBLISHED form]
    Nu = 5.385                                      # parallel plates, one side heated, other insulated [PUBLISHED]
    hconv = Nu * KAIR / (2 * h)
    R_conv = 1.0 / (hconv * A_spread * FOOT["fin_mult"]) if A_spread > 0 else float("inf")
    return dict(A_base_m2=A_base, A_spread_m2=A_spread, C=C, h_W_m2K=hconv, R_conv_KW=R_conv, R_total_KW=R_conv + FOOT["R_path"])

# ---------------------------------------------------------------- thermal envelope
def dT_per_W(bp, H, Q):
    return fs.thermal("bipyramid", bp, H, Q, 1.0)["dT_junction"]
def envelope(bp, H, sol, fp=None):
    """Max sustained P with Tj <= 95 C at 25 C ambient. Foot pad sheds min(aux share, (T_src - T_in)/R) of P
    and pre-heats the intake by shed/(rho cp Q)."""
    Q = sol["Q"]; k = dT_per_W(bp, H, Q)
    budget = TJ_LIM - T_AMB
    if fp is None:
        return dict(P_max_W=budget / k, shed_W=0.0, preheat_K=0.0, K_per_W=k)
    def tj(P):
        shed = min(FOOT["aux_frac"] * P, max(FOOT["T_src"] - T_AMB, 0.0) / fp["R_total_KW"])
        pre = shed / (RHO * CP * Q)
        return T_AMB + pre + k * (P - shed) - TJ_LIM, shed, pre
    P = brentq(lambda P: tj(P)[0], 1.0, 5000.0, xtol=1e-9)
    _, shed, pre = tj(P)
    return dict(P_max_W=P, shed_W=shed, preheat_K=pre, K_per_W=k)

# ---------------------------------------------------------------- optimizer
MIN_EXH_CFM = 3.0
def rt_for(lay, r_in, r_r, r_s, bp, ceiling, liner_il, rmax):
    lo, hi = fs.R_MIN, rmax
    f = lambda rt: noise(lay, r_in, r_r, rt, r_s, bp, liner_il) - ceiling
    if f(lo) > 0: return None
    if f(hi) <= 0: return hi
    return brentq(f, lo, hi, xtol=1e-10)

def optimize(lay, bp, ceiling, rmax=1.0, liner_il=0.0, step=0.025, foot_gap=None, extra_top_K=0.0, refine=True):
    grid = np.arange(fs.R_MIN, rmax + 1e-9, step)
    sgrid = grid if lay["side_in"] else [fs.R_MIN]
    best = None
    def ev(ri, rr, rs):
        rt = rt_for(lay, ri, rr, rs, bp, ceiling, liner_il, rmax)
        if rt is None: return None
        try:
            s = solve_net(lay, ri, rr, rt, rs, bp, extra_top_K, foot_gap)
        except ValueError:
            return None
        if s["Q_top"] * CFM < MIN_EXH_CFM or min(s["Q_rear"]) * CFM < MIN_EXH_CFM: return None
        if any(q <= 0 for q in s["Q_side"]): return None
        s.update(r_in=ri, r_r=rr, r_t=rt, r_s=rs if lay["side_in"] else None, dba=noise(lay, ri, rr, rt, rs, bp, liner_il))
        return s
    for ri in grid:
        for rr in grid:
            for rs in sgrid:
                s = ev(float(ri), float(rr), float(rs))
                if s and (best is None or s["Q"] > best["Q"]): best = s
    if best and refine:
        for _ in range(2):
            st = step / 5 if _ == 0 else step / 25
            c = best
            rng = lambda x: [min(max(x + k * st, fs.R_MIN), rmax) for k in range(-5, 6)]
            for ri in rng(c["r_in"]):
                for rr in rng(c["r_r"]):
                    for rs in (rng(c["r_s"]) if lay["side_in"] else [fs.R_MIN]):
                        s = ev(ri, rr, rs)
                        if s and s["Q"] > best["Q"]: best = s
    return best

def summarize(s, bp, H, lay, fp=None):
    if s is None: return None
    env = envelope(bp, H, s, fp)
    rpm = dict(front_92=s["r_in"] * RPM_MAX[92], rear_each=s["r_r"] * RPM_MAX[lay["rear"][0][0]], top_140=s["r_t"] * RPM_MAX[140])
    if lay["side_in"]: rpm["side_80"] = s["r_s"] * RPM_MAX[80]
    return dict(total_CFM=s["Q"] * CFM, top_CFM=s["Q_top"] * CFM, rear_CFM_each=[q * CFM for q in s["Q_rear"]],
                side_CFM_each=[q * CFM for q in s["Q_side"]], foot_gap_CFM=s["Q_gap"] * CFM,
                dBA=s["dba"], ratios=dict(r_in=s["r_in"], r_rear=s["r_r"], r_top=s["r_t"], r_side=s["r_s"]), rpm=rpm,
                p_low_Pa=s["p_low"], p_plenum_Pa=s["p_pl"], dP_chin_Pa=s["dP_chin"], dP_fin_Pa=s["dP_fin"], dP_shell_Pa=s["dP_shell"],
                dT300_C=dT_per_W(bp, H, s["Q"]) * 300.0, dT220_C=dT_per_W(bp, H, s["Q"]) * 220.0,
                P_max_W_at_Tj95=env["P_max_W"], foot_shed_W=env["shed_W"], foot_preheat_K=env["preheat_K"], K_per_W=env["K_per_W"],
                dT_die_amb_at_Pmax_C=TJ_LIM - T_AMB)

# ---------------------------------------------------------------- packaging
SCREENS = {"locked_270x190x12": dict(L=270.0, W=190.0, T=12.0, note="locked companion screen [locked geom JSON]"),
           "alt_8in_190x125x9": dict(L=190.0, W=125.0, T=9.0, note="8.0 in 16:10 handheld, panel 172.3 x 107.7 mm active [DERIVED], body [ASSUMED]")}
def drawer(sc):
    W = sc["W"] + 2 * (1.0 + 2.0); D = sc["L"] + 1.0 + 8.0; T = sc["T"] + 2.0 + 2.0   # clearance, rails, pogo/USB4 dock block, floor [ASSUMED]
    return dict(W=W, D=D, T=T, area_m2=W * D / 1e6)
CARTS = {"universal_60x45x8": dict(W=60.0, D=45.0, T=8.0, note="locked cartridge, aluminum shell, fits console slot AND the 12.0 mm screen-edge slot"),
         "xl_68x88x13": dict(W=68.0, D=88.0, T=13.0, note="thicker console-only option evaluated [ASSUMED envelope]")}
CART_EXTRA_D = 10.0    # push-push spring eject 4 mm + blind-mate connector 6 mm [ASSUMED]
PORTS = [("HDMI 2.1", 15.0, 6.0), ("DisplayPort 2.1", 17.0, 6.5), ("OCuLink tandem", 12.0, 5.0), ("USB4 #1", 9.0, 3.5), ("USB4 #2", 9.0, 3.5),
         ("Ethernet 2.5/10GbE", 16.0, 14.0), ("Unified accessory/legacy port 1", 12.0, 6.0), ("Unified accessory/legacy port 2", 12.0, 6.0),
         ("Unified accessory/legacy port 3", 12.0, 6.0), ("All-in-One Legacy Converter dock port", 30.0, 10.0), ("Optical TOSLINK", 10.0, 10.0),
         ("3.5 mm audio", 8.0, 8.0), ("AC inlet", 12.0, 7.0)]   # cutout sizes [ASSUMED; first 8 from locked geom JSON]
PORT_GAP = 3.0

def inside_hex(px, py, a_in):
    for ang in (90, 30, -30, -90, 150, 210):
        nx, ny = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        if px * nx + py * ny > a_in + 1e-9: return False
    return True
def rect_in_hex(x0, x1, y0, y1, a_in):
    return all(inside_hex(x, y, a_in) for x in (x0, x1) for y in (y0, y1))
def circ_in_hex(cx, cy, r, a_in):
    for ang in (90, 30, -30, -90, 150, 210):
        nx, ny = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        if cx * nx + cy * ny > a_in - r + 1e-9: return False
    return True
def rect_rect_clear(a, b, gap):
    return a[1] + gap <= b[0] or b[1] + gap <= a[0] or a[3] + gap <= b[2] or b[3] + gap <= a[2]
def circ_rect_clear(cx, cy, r, R, gap):
    dx = max(R[0] - cx, 0, cx - R[1]); dy = max(R[2] - cy, 0, cy - R[3])
    return math.hypot(dx, dy) >= r + gap

def underside(g, sc_key, filter_on_underside):
    a_in = g["a_base"] - 5.0
    dr = drawer(SCREENS[sc_key])
    # drawer exits the middle rear facet (+y), centered on x
    D_rect = (-dr["W"] / 2, dr["W"] / 2, a_in - dr["D"], a_in)
    drawer_in = rect_in_hex(*D_rect, a_in)
    tray_opts = [(100.0, 110.0), (110.0, 100.0)]
    found = None
    ys = np.arange(-a_in, a_in + 1e-9, 4.0); xs = np.arange(-a_in * 1.2, a_in * 1.2 + 1e-9, 4.0)
    for tw, td in tray_opts:
        for x in xs:
            for y in ys:
                T = (x - tw / 2, x + tw / 2, y - td / 2, y + td / 2)
                if not rect_in_hex(*T, a_in) or not rect_rect_clear(T, D_rect, 5.0): continue
                if not filter_on_underside:
                    found = dict(tray=T, filter=None); break
                for fx in xs[::3]:
                    for fy in ys[::3]:
                        if circ_in_hex(fx, fy, 70.0, a_in) and circ_rect_clear(fx, fy, 70.0, D_rect, 5.0) and circ_rect_clear(fx, fy, 70.0, T, 5.0):
                            found = dict(tray=T, filter=(fx, fy)); break
                    if found: break
                if found: break
            if found: break
        if found: break
    exit_edge = facet_edge_at(FOOT["gap_mm"], g)
    return dict(drawer=dr, drawer_inside_base=drawer_in, drawer_exit_needs_mm=dr["W"] + 10.0, rear_facet_edge_at_drawer_mm=exit_edge,
                drawer_exit_margin_mm=exit_edge - (dr["W"] + 10.0), tray_and_filter=found,
                tray_fits_beside_drawer=found is not None)

def cartridge(g, ck, z_top):
    c = CARTS[ck]; need = c["D"] + CART_EXTRA_D
    width = front_face_width(z_top, g); skin = front_skin_y(z_top, g)
    above_fin = (z_top - c["T"] - 1.0) - (g["H"] - FIN_TOP_GAP)
    top_fan_bot = g["H"] - 40.0
    under_fan = z_top + 1.0 <= top_fan_bot
    if under_fan:   # bay runs inside the exhaust plenum below the top fan: projected overlap with the fan disk
        y_end = -skin + need + 2.0
        ov = max(0.0, y_end - (TOP_FAN_Y - 70.0))
        depth_room = float("inf")
    else:
        y_end = -skin + need + 2.0; ov = 0.0
        depth_room = skin - (TOP_FAN_FRAME_HALF - TOP_FAN_Y)
    return dict(cart=ck, z_range=[z_top - c["T"], z_top], face_width_mm=width, slot_needs_mm=c["W"] + 2.0,
                width_margin_mm=width - (c["W"] + 2.0), depth_needed_mm=need, depth_room_mm=depth_room,
                depth_margin_mm=depth_room - need, above_fin_top_mm=above_fin, fan_disk_overlap_mm=ov)

def best_cart_z(g, ck):
    """Highest slot (closest to the original upper-front pocket) that passes width, depth and fin clearance."""
    c = CARTS[ck]
    zt = g["H"] - 24.0
    while zt > g["H"] - FIN_TOP_GAP + c["T"] + 1.0:
        r = cartridge(g, ck, zt)
        if r["width_margin_mm"] >= 0 and r["depth_margin_mm"] >= 0 and r["above_fin_top_mm"] >= 0 and r["fan_disk_overlap_mm"] <= 0:
            return r
        zt -= 0.5
    return cartridge(g, ck, g["H"] - 24.0) | dict(no_fit=True)

def io_check(g, lay):
    row = sum(p[1] for p in PORTS) + PORT_GAP * (len(PORTS) + 1)
    rear_mid_edge = facet_edge_at(40.0, g)
    low_band_edge = facet_edge_at(17.0, g) - 2 * 10.0
    if lay["center_bay"]:
        rows = math.ceil(row / (rear_mid_edge - 20.0))
        return dict(ports=len(PORTS), single_row_mm=row, placement="middle rear facet center bay", usable_mm=rear_mid_edge - 20.0, rows=rows,
                    fits=rows <= 3, shares_with_drawer_exit=True)
    return dict(ports=len(PORTS), single_row_mm=row, placement="low 16 mm band under the rear pods", usable_mm=low_band_edge, rows=1,
                fits=row <= low_band_edge, shares_with_drawer_exit=False,
                conflict_with_drawer_exit=True)

# ---------------------------------------------------------------- run
def main():
    R = dict(meta=dict(title="Rev 5 Upside-Down Hex Diamond console sweep", date="2026-12-12", tier="C-tier public-safe consumer gaming hardware only",
                       basis="Rev 4 shared lumped model (flipped_hex_sim.py) reused unchanged; new pieces tagged",
                       T_amb_C=T_AMB, Tj_limit_C=TJ_LIM, min_exhaust_CFM=MIN_EXH_CFM, wall_gap_mm=WALL_GAP))
    # 0. Rev 4 reproduction and the 42.037 vs 42.637 check
    g4 = geometry(REV4["F2F"], REV4["H"], REV4["hw"], REV4["flare"], False)
    set_fin(REV4["H"], REV4_STACK["bay"])
    bp4 = profile(g4)
    L0 = layouts(wall=False)
    s4 = solve_net(L0["A"], REV4["r92"], REV4["r92"], REV4["r140"], fs.R_MIN, bp4)
    R["rev4_reproduction"] = dict(total_CFM=s4["Q"] * CFM, top_CFM=s4["Q_top"] * CFM, rear_CFM_each=s4["Q_rear"][0] * CFM,
                                  dBA=noise(L0["A"], REV4["r92"], REV4["r92"], REV4["r140"], fs.R_MIN, bp4),
                                  dT300_C=dT_per_W(bp4, 150.0, s4["Q"]) * 300, dT220_C=dT_per_W(bp4, 150.0, s4["Q"]) * 220,
                                  json_total_cfm=42.636825854864085, json_dT220_C=42.04456959124748,
                                  verdict="42.637 CFM is the Rev 4 script value; 42.037 appears in no Rev 4 file; 42.04 C is dT220, a different quantity")
    print("REV4 repro", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in R["rev4_reproduction"].items()})

    # 1. Fan layouts on Rev 4 geometry and stack, wall proximity on, no liner, three modes
    L = layouts(wall=True)
    modes = [("whisper", 30.0, 1.0), ("performance", 33.5, 1.0), ("overclock_boost", 37.0, 1.2)]
    fanres = {}
    for k, lay in L.items():
        fanres[k] = dict(name=lay["name"], row_width_mm=lay["row_mm"], distributed=lay["distributed"], center_io_bay=lay["center_bay"],
                         rear_K_wall=[kw for _, kw in lay["rear"]])
        for m, ceil, rmax in modes:
            st = 0.05 if lay["side_in"] else 0.025
            s = optimize(lay, bp4, ceil, rmax, step=st)
            fanres[k][m] = summarize(s, bp4, 150.0, lay)
        w = fanres[k]["whisper"]; b = fanres[k]["overclock_boost"]
        print(k, "whisper", None if w is None else (round(w["total_CFM"], 3), round(w["top_CFM"], 3), round(w["dBA"], 3), round(w["P_max_W_at_Tj95"], 2)),
              "boost", None if b is None else (round(b["total_CFM"], 3), round(b["top_CFM"], 3), round(b["dBA"], 3), round(b["P_max_W_at_Tj95"], 2)))
    # fan fit per layout
    for k, lay in L.items():
        fit = {}
        if lay["distributed"]:
            D = lay["rear"][0][0]
            fit["facet_edge_at_fan_center_mm"] = facet_edge_at(58.0, g4); fit["needs_mm"] = D + 8.0
            fit["margin_mm"] = fit["facet_edge_at_fan_center_mm"] - fit["needs_mm"]
        else:
            fit["row_mm"] = lay["row_mm"]; fit["rear_flat_edge_at_waist_mm"] = g4["waist_edge_mm"]
            fit["overhang_each_side_mm"] = (lay["row_mm"] - g4["waist_edge_mm"]) / 2
        fanres[k]["fit"] = fit
    R["fan_layouts_rev4_geometry"] = fanres
    order = sorted(fanres, key=lambda k: -(fanres[k]["whisper"] or {}).get("P_max_W_at_Tj95", 0))
    R["fan_layout_rank_whisper"] = [(k, fanres[k]["whisper"]["P_max_W_at_Tj95"]) for k in order if fanres[k]["whisper"]]
    print("rank", [(k, round(v, 2)) for k, v in R["fan_layout_rank_whisper"]])

    F2Fs = [300.0, REV4["F2F"], 340.0, 360.0, 380.0]
    Hs = [135.0, 140.0, 145.0, 150.0, 155.0, 160.0, 165.0]
    flares = [6.0, 8.0, 10.0]
    return R, L, modes, F2Fs, Hs, flares

def geometry_sweep(R, L, modes, F2Fs, Hs, flares, lay_keys):
    out = []
    for sc_key in SCREENS:
        bay = drawer(SCREENS[sc_key])["T"]
        for F2F in F2Fs:
            for H in Hs:
                for fl in flares:
                    g = geometry(F2F, H, 50.0, fl, True)
                    gt = geometry(F2F, H, 50.0, fl, False)
                    fin = set_fin(H, bay)
                    bp = profile(g)
                    geomfs = fs.geom("bipyramid", bp, H)
                    us = underside(g, sc_key, filter_on_underside=False)
                    cart = best_cart_z(g, "universal_60x45x8")
                    rec = dict(screen=sc_key, F2F=F2F, H=H, flare=fl, bay_mm=bay, geometry=g, envelope_L_trapezoid_crown=gt["envelope_L"],
                               fin=fin, usable_L=geomfs["usable_L"], tip_mass_deg=geomfs["tip_mass_deg"],
                               underside=us, cartridge=cart)
                    rec["packaging_pass"] = bool(us["drawer_inside_base"] and us["drawer_exit_margin_mm"] >= 0 and not cart.get("no_fit")
                                                 and rec["tip_mass_deg"] >= 70.0)
                    res = {}
                    for k in lay_keys:
                        s = optimize(L[k], bp, 30.0, 1.0, step=(0.1 if L[k]["side_in"] else 0.05), refine=False)
                        res[k] = None if s is None else dict(total_CFM=s["Q"] * CFM, top_CFM=s["Q_top"] * CFM,
                                                             P_max_W=envelope(bp, H, s)["P_max_W"], dT300_C=dT_per_W(bp, H, s["Q"]) * 300)
                    rec["whisper_coarse"] = res
                    out.append(rec)
    return out


# ---------------------------------------------------------------- full-feature spec content (restored from Dec 11-12 files)
FEATURES = [
 ("Shell", "Upside-down hex diamond: flat hex base, 8.0 deg outward flare to a 50.0 mm girdle waist, inward faceted crown to the flat top hex (191.218 mm F2F) holding the 140 mm top exhaust", "rev4 JSON + flipped-hex sim"),
 ("Shell", "Rev 5 diamond option: top hex rotated 30 deg so the crown breaks into 12 triangular facets (render look project approved )", "Rev 5 new"),
 ("Shell", "Solid front face, zero exhaust aimed at the player; vents only on rear, sides and top", "flagship lock "),
 ("Shell", "Tool-free pop-out magnetic vent cartridges (keyed bosses, 8 x 4.0-5.0 N or 6 x 6.0 N magnets, 10-25 N net retention), side vent cartridge 120 x 50 mm on front-left/right facets", "max-ceiling fix 3 + full-system verify"),
 ("Shell", "Original faceted-hex industrial design language, golden-interval vent perforation and micro-riblet spacing", "concept note "),
 ("Cooling", "Center Hot Core: APU/CPU, GPU, VRM, PSU, NVMe on one central hex FR-4 board with central vapor chamber plus fin ring (r 45-75 mm)", "flagship B + hex motherboard note"),
 ("Cooling", "Front 92 mm intake behind the 140.0 x 44.0 mm chin louver on the 8.0 deg flare facet (z 4.0-48.0 mm), fan tilted 1.0 deg", "rev4 approvals "),
 ("Cooling", "140 mm round-frame top exhaust fan shifted 5.0 mm rearward, 45 deg rear-pointing top louvers, positive flow enforced (>= +3.0 CFM) in every mode", "rev4 + Rev 5 check"),
 ("Cooling", "Rear exhaust fan pods (layout chosen by the Rev 5 sweep; Rev 4 had 3 x 92 mm vertical box pods at the 168.0 mm pod plane)", "rev4 + Rev 5"),
 ("Cooling", "Internal streamwise micro-riblets on duct walls (aligned to the swirl helix 71.99-73.71 deg) plus micro-ribbed / ripple acoustic matting liner", "concept note  + Rev 5"),
 ("Cooling", "Cooled bottom foot pad: elevated perimeter feet (6.0 mm air gap) with an aluminum base spreader taking VRM/PSU heat into the intake air sweeping under the base", "concept note  feet collars + Rev 5"),
 ("Cooling", "Inverted-bowl / flattened-tent internal ceiling guiding heat to the perimeter", "concept note "),
 ("Cooling", "Active dust control: snap-out magnetic intake filter (Rev 5: moved into the chin louver as a pop-out filter cartridge), positive internal pressure, reverse-pulse fan purge on boot/shutdown, cyclonic lint pocket", "concept note "),
 ("Cooling", "Optional shrouded, vaned overlapping fan swirl (+61.5 to +198.4 W headroom in the earlier run)", "flagship B"),
 ("Cooling", "Structural load-node reinforcement ribs under predictable load nodes", "rev4 approvals "),
 ("Modes", "Whisper Gaming Mode 30.0 dBA, Performance Mode 33.5 dBA, Overclock Boost Mode 37.0 dBA with hardware boost switch, boost-SKU fans (1.2 x nominal RPM), VRM and PSU headroom", "Rev 5 (project : overclock boost)"),
 ("Storage", "Massive built-in local storage; digital purchases auto-download to an offline library; open USB/SD save backup", "concept note"),
 ("Cartridges", "Durable reusable blank multi-game solid-state storage + game cartridges, aluminum shell 60 x 45 x 8 mm (M.2 2242-class NVMe inside), push-push spring eject, blind-mate 10,000-cycle contact set, unmount-hold latch, separate WP# flash for Museum Saves; same cartridge fits the companion screen edge slot", "locked geom JSON + max-ceiling fix 7"),
 ("Cartridges", "Front cartridge bay on the upper-front face, flush face, thermal clamp to the front spreader, wall to the plenum", "rev2/rev4"),
 ("Underside", "Underneath pop-out / slide-out companion screen dock drawer with pogo + USB4 dock block and thermal barrier (Rev 5)", "project "),
 ("Underside", "Slide-out fully detachable charging tray 100 x 110 mm (pogo + USB-C tether; Qi pad 29.73-39.20 C at 5-15 W detached)", "flagship C"),
 ("I/O", "HDMI 2.1, DisplayPort 2.1, 2 x USB4, OCuLink tandem port, Ethernet 2.5/10GbE, optical TOSLINK, 3.5 mm audio, AC inlet", "locked geom JSON + Rev 5"),
 ("I/O", "Front strip: cartridge slot, 2 x USB-C play-and-charge, power button", "full-system verify"),
 ("Legacy", "2-3 Unified high-speed accessory ports for the 3 optional legacy converters: Universal Memory Card Converter, Physical Game Reader Converter (cartridges/discs), Legacy Wire / AV Hookup (older system) converter", "concept note 11:01-"),
 ("Legacy", "All-in-One Legacy Systems Converter Unit option on one dedicated dock port (memory cards + physical games + older-console pass-through/upscaler), or ganged onto the 3 unified ports", "project "),
 ("Legacy", "Converter safety: keyed shells, ID resistor read first, rails off by default, gated level translators (Hi-Z until rail good + 10.0 ms), hardware write-block gate", "max-ceiling fix 9"),
 ("Legacy", "One-Last-Boot Legacy Archive and Preservation Mode, Read-Only Museum Saves, Heirloom Trophy Vault, multi-stream upscaling for 2-3 legacy systems at once", "concept note 1:54-"),
 ("PC", "Two-way PC tandem booster over one cable (OCuLink primary, uncompressed 4K120 8-bit 23.888 Gbps = 37.9% of 63.015 Gbps; USB4 path needs compression); open PC/Steam-style library", "max-ceiling loop 5"),
 ("OS", "Offline-first plug-and-play OS, no required account/email/online boot; offline local multiplayer by cord and local wireless; optional online over Starlink, Wi-Fi, Ethernet", "concept note"),
 ("Controllers", "Tank (solid) and Morph (split) controllers; Morph halves 138 g each, handheld total 0.900 kg; magnetic seam with 4 tapered pins + 2 bayonet hooks", "rev2/rev4"),
 ("Controllers", "Dock-free charging: slide-out charging tray, wireless charging, USB-C play-and-charge (side magnetic docks dropped )", "concept note"),
 ("Controllers", "Inverted-V handle-grip Rev 4 (32 inputs, mirrored 8-wedge rings with icon colors, platinum bumpers/triggers, 8 satin-nickel grip buttons, grip-size clips) - next controller revision is the twin fighter-stick concept in progress", "rev4 JSON + "),
 ("Screen", "Universal companion screen 270 x 190 x 12 mm, two-full-systems (onboard M.2 2230 NVMe, own cartridge slot, offline library sync), 180 mm sideways kickstand + 74 mm front stop foot, mouse/keyboard parity", "flagship E + rev2"),
 ("Screen", "Optional commercial 5G / Direct-to-Cell satellite transceiver + eSIM in the detachable handheld display", "rev4 approvals "),
 ("Keyboard", "3-in-1 extendable / detachable low-profile sculpted-slope split keyboard, trackless flush-magnetic rails, per-half grip pads, USB-C mouse pass-through", "concept note"),
 ("Business", "Pick Your Play a-la-carte bundles (Solid / Split / Hybrid packs), white-label C-tier ecosystem (no desktop PC bundle), teardown-safe / export-safe rule, American-made", "concept note + rev4 approvals"),
 ("Build chain", "Tier 1 today (off-the-shelf APU/GPU, PCIe 5.0 NVMe, air cooling) -> Tier 2 modular serviceable -> Tier 3 Pro/Booster with PN-3 lowest-class liquid block (filed 64/209,221)", "provisional outline section 3"),
]

PSU = dict(rating_W=650.0, eff=0.90)          # [ASSUMED Gold-class]
VRM = dict(phases=12, A_per_phase=60.0, derate=0.70, vcore=1.05, core_share=0.75)   # [ASSUMED]

def headroom(P):
    p_dc = P * PSU["eff"]
    i_core = p_dc * VRM["core_share"] / VRM["vcore"]
    cap = VRM["phases"] * VRM["A_per_phase"] * VRM["derate"]
    return dict(psu_dc_W=p_dc, psu_load_frac=p_dc / PSU["rating_W"], core_A=i_core, vrm_cap_A=cap, vrm_load_frac=i_core / cap)

def full_eval(g, sc_key, lay_key, L, liner_alpha=0.65, feet=True, liner=True, step=0.025):
    bay = drawer(SCREENS[sc_key])["T"]
    set_fin(g["H"], bay)
    bp = profile(g)
    il = liner_IL(g, liner_alpha) if liner else 0.0
    dr = drawer(SCREENS[sc_key])
    fp = foot_pad(g, dr["area_m2"]) if feet else None
    out = dict(liner_IL_dB=il, liner_alpha=liner_alpha if liner else None, foot=fp)
    for m, ceil, rmax in (("whisper", 30.0, 1.0), ("performance", 33.5, 1.0), ("overclock_boost", 37.0, 1.2)):
        st = step * 2 if L[lay_key]["side_in"] else step
        s = optimize(L[lay_key], bp, ceil, rmax, liner_il=il, step=st, foot_gap=fp)
        out[m] = summarize(s, bp, g["H"], L[lay_key], fp)
        if out[m]:
            out[m]["headroom_at_Pmax"] = headroom(out[m]["P_max_W_at_Tj95"])
            out[m]["riblets"] = riblet_effect(s["Q"], g)
            out[m]["plenum_air_rise_at_Pmax_K"] = out[m]["P_max_W_at_Tj95"] / (RHO * CP * s["Q"])
    return out

def run_all():
    R, L, modes, F2Fs, Hs, flares = main()
    fr = R["fan_layouts_rev4_geometry"]
    # G on Rev 4 geometry too
    g4 = geometry(REV4["F2F"], REV4["H"], REV4["hw"], REV4["flare"], False); set_fin(150.0, REV4_STACK["bay"]); bp4 = profile(g4)
    fr["G"] = dict(name=L["G"]["name"], distributed=True, center_io_bay=True, rear_K_wall=[kw for _, kw in L["G"]["rear"]])
    for m, ceil, rmax in modes:
        fr["G"][m] = summarize(optimize(L["G"], bp4, ceil, rmax, step=0.05), bp4, 150.0, L["G"])
    R["fan_layout_rank_whisper"] = sorted([(k, v["whisper"]["P_max_W_at_Tj95"], v["whisper"]["total_CFM"]) for k, v in fr.items() if v.get("whisper")], key=lambda x: -x[1])
    print("rank+G", [(k, round(p, 2), round(q, 3)) for k, p, q in R["fan_layout_rank_whisper"]])
    # geometry sweep, whisper, layouts D and G (packaging-driven candidates) on the Rev 5 stack
    geo = geometry_sweep(R, L, modes, F2Fs, Hs, flares, ["D", "G"])
    R["geometry_sweep"] = geo
    print("geometry cases", len(geo))
    picks = {}
    for sc in SCREENS:
        for lk in ("D", "G"):
            cand = [c for c in geo if c["screen"] == sc and c["packaging_pass"] and c["whisper_coarse"].get(lk)]
            if not cand: picks[sc + "/" + lk] = None; continue
            best = max(cand, key=lambda c: (round(c["whisper_coarse"][lk]["P_max_W"], 1), -c["geometry"]["footprint_waist_cm2"]))
            b150 = [c for c in cand if c["H"] == 150.0]
            best150 = max(b150, key=lambda c: (round(c["whisper_coarse"][lk]["P_max_W"], 1), -c["geometry"]["footprint_waist_cm2"])) if b150 else None
            picks[sc + "/" + lk] = dict(best=(best["F2F"], best["H"], best["flare"], best["whisper_coarse"][lk]["P_max_W"]),
                                       best_at_150=None if best150 is None else (best150["F2F"], best150["H"], best150["flare"], best150["whisper_coarse"][lk]["P_max_W"]))
    R["geometry_picks"] = picks
    print("picks", picks)
    # packaging summary for baseline 318.7 x 150 with both screens
    base_pack = [dict(screen=c["screen"], flare=c["flare"], drawer_exit_margin_mm=c["underside"]["drawer_exit_margin_mm"],
                      tray_fits=c["underside"]["tray_fits_beside_drawer"], cart=c["cartridge"], pass_=c["packaging_pass"])
                 for c in geo if abs(c["F2F"] - REV4["F2F"]) < 1e-6 and c["H"] == 150.0]
    R["baseline_318p7x150_packaging"] = base_pack
    for b in base_pack: print("base", b["screen"], b["flare"], round(b["drawer_exit_margin_mm"], 3), b["tray_fits"], b["pass_"], round(b["cart"]["z_range"][1], 2))
    # minimum F2F for the locked screen drawer exit
    dr = drawer(SCREENS["locked_270x190x12"])
    need_edge = dr["W"] + 10.0
    a_need = need_edge * S3 / 2 - FOOT["gap_mm"] * math.tan(math.radians(8.0))
    R["locked_screen_min_F2F_mm"] = 2 * a_need
    print("min F2F locked screen", round(2 * a_need, 3))
    return R, L



# ---------------------------------------------------------------- final stage: Rev 5 candidates, ablations, outputs
SCREENS["locked_270x190x12_tray_stacked"] = dict(SCREENS["locked_270x190x12"], note="locked screen drawer with the 100 x 110 charging tray stacked under it (+10.0 mm bay)")
_drawer_base = drawer
def drawer(sc):
    d = _drawer_base(sc)
    if "stacked" in sc.get("note", ""):
        d = dict(d, T=d["T"] + 10.0)
    return d

def liner_only_drop(g, lay, sol, alpha):
    bp = profile(g)
    il = liner_IL(g, alpha)
    r = sol["ratios"]
    bare = noise(lay, r["r_in"], r["r_rear"], r["r_top"], r["r_side"] or fs.R_MIN, bp, 0.0)
    lined = noise(lay, r["r_in"], r["r_rear"], r["r_top"], r["r_side"] or fs.R_MIN, bp, il)
    return dict(IL_dB=il, dBA_bare=bare, dBA_lined=lined, drop_dBA=bare - lined)

def top_fan_fit(g):
    a_in = g["a_top"] - 5.0
    if g["tri_crown"]:
        # rotated top: offset +15 mm along y now points at a vertex direction (30 deg off the nearest flat normal)
        worst = a_in - TOP_FAN_Y * math.cos(math.radians(30.0))
    else:
        worst = a_in - TOP_FAN_Y
    return dict(inner_apothem_mm=a_in, worst_edge_distance_mm=worst, frame_half_mm=TOP_FAN_FRAME_HALF, margin_mm=worst - TOP_FAN_FRAME_HALF)

def final_stage(R, L):
    cands = {
      "R5_hold_318p7x150_8in": (REV4["F2F"], 150.0, "alt_8in_190x125x9"),
      "R5_stretch_360x150_locked_screen_tray_stacked": (360.0, 150.0, "locked_270x190x12_tray_stacked"),
      "R5_stretch_360x150_locked_screen_tray_external": (360.0, 150.0, "locked_270x190x12"),
      "R5_tall_318p7x165_8in": (REV4["F2F"], 165.0, "alt_8in_190x125x9"),
    }
    out = {}
    for name, (F2F, H, sc) in cands.items():
        g = geometry(F2F, H, 50.0, 8.0, True)
        rec = dict(geometry=g, screen=sc, drawer=drawer(SCREENS[sc]), underside=underside(g, sc if sc in SCREENS else sc, False),
                   cartridge_universal=best_cart_z(g, "universal_60x45x8"), cartridge_xl=best_cart_z(g, "xl_68x88x13"),
                   top_fan=top_fan_fit(g), io_D=io_check(g, L["D"]), io_A=io_check(g, L["A"]),
                   fin=set_fin(H, drawer(SCREENS[sc])["T"]))
        bp = profile(g); gf = fs.geom("bipyramid", bp, H)
        rec["usable_L"] = gf["usable_L"]; rec["tip_mass_deg"] = gf["tip_mass_deg"]; rec["tip_uniform_deg"] = gf["tip_uniform_deg"]
        rec["layouts"] = {}
        for lk in (["A", "D", "F", "G"] if name.startswith("R5_hold") else ["D", "G"]):
            rec["layouts"][lk] = full_eval(g, sc, lk, L, step=0.05)
            w = rec["layouts"][lk]["whisper"]; b = rec["layouts"][lk]["overclock_boost"]
            print(name, lk, "W", round(w["total_CFM"], 3), round(w["top_CFM"], 3), round(w["P_max_W_at_Tj95"], 2), "B", round(b["total_CFM"], 3), round(b["top_CFM"], 3), round(b["P_max_W_at_Tj95"], 2), round(b["dBA"], 3))
        out[name] = rec
    # ablations on the hold candidate, layout G and D
    g = geometry(REV4["F2F"], 150.0, 50.0, 8.0, True); sc = "alt_8in_190x125x9"
    abl = {}
    for lk in ("D", "G"):
        abl[lk] = {}
        abl[lk]["bare"] = full_eval(g, sc, lk, L, feet=False, liner=False, step=0.05)
        for a in LINER["alpha"]:
            abl[lk]["liner_%.2f" % a] = full_eval(g, sc, lk, L, liner_alpha=a, feet=False, liner=True, step=0.05)
        abl[lk]["foot_only"] = full_eval(g, sc, lk, L, feet=True, liner=False, step=0.05)
        abl[lk]["liner_drop_at_fixed_speed"] = {("%.2f" % a): liner_only_drop(g, L[lk], abl[lk]["bare"]["whisper"], a) for a in LINER["alpha"]}
        for k in ("bare", "liner_0.65", "foot_only"):
            w = abl[lk][k]["whisper"]
            print("abl", lk, k, round(w["total_CFM"], 3), round(w["P_max_W_at_Tj95"], 3), round(w["foot_shed_W"], 3), round(w["foot_gap_CFM"], 3))
    R["final_candidates"] = out
    R["ablations_hold_318p7x150"] = abl
    return R

def write_outputs(R):
    with open(os.path.join(HERE, "rev5_hex_diamond_results.json"), "w") as f:
        json.dump(R, f, indent=1, default=float)

if __name__ == "__main__":
    R, L = run_all()
    R = final_stage(R, L)
    R["features_restored"] = [dict(group=a, feature=b, source=c) for a, b, c in FEATURES]
    write_outputs(R)
    print("WROTE results")
