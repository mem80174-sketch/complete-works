#!/usr/bin/env python3
"""C-tier amphitheater back half, 3D hex multi-face vortex fan core, detachable slide-out charger,
and Layout A vs Layout B vs Hybrid comparison for the project hexagon console (owner notes).
Ordinary commercial physics and hardware only. No claim text. First-pass lumped fluid-network,
thermal, acoustic and packaging screens, not CFD, not a prototype test.
Tags: [PUBLISHED] literature or standards value, [MODELED] model output, [DERIVED] arithmetic from
tagged inputs, [ASSUMED] chosen input to be replaced by a bench measurement.
Builds on console_heatfirst_vent_mesh_study.py (locked vent model) and the console max-ceiling loop
(200 mm axial, 20 Pa dense core, 30% mesh plus intake clogging: 47.59 C / 52.10 C).
Run: python3 console_amphitheater_vortex_study.py
"""
import io
import contextlib
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO):
    import console_heatfirst_vent_mesh_study as hv

OUT = []


def P(s=""):
    OUT.append(s)


def h2(t):
    P("")
    P("## " + t)


def h3(t):
    P("")
    P("### " + t)


LEFT = []
KEY = []
G = 9.80665                      # m/s^2 [PUBLISHED]
RHO, CP = hv.RHO_AIR, hv.CP_AIR  # 1.165 kg/m3, 1007 J/kgK [ASSUMED in locked model]
RC = RHO * CP
NU = hv.MU_AIR / RHO             # m2/s [DERIVED]
T_AMB = 25.0                     # C [ASSUMED, same as prior loop]
Q18 = hv.flow_m3s(350.0)         # m3/s at 350 W / 18 K [DERIVED]
CFG = (5, 12.0, 5.76, 1.25, "B65", 0.10)

# ------------------------------------------------------------------ locked vent model, decomposed
S0 = hv.model(Q18, *CFG)


def sys_dp_prior(Q, mesh_clog, intake_clog, core_extra):
    s = hv.model(Q, *CFG)
    tot = s["total"]
    if mesh_clog > 0:
        ks, _ = hv.k_screen(0.65 * (1.0 - mesh_clog), s["v_gross"], hv.NY_WIRE)
        tot += ks * hv.qdyn(s["v_gross"]) - s["media"]
    if intake_clog > 0:
        tot += s["intake"] * (1.0 / (1.0 - intake_clog) ** 2 - 1.0)
    tot += core_extra * (Q / Q18) ** 2
    return tot


ks_d, _ = hv.k_screen(0.65 * 0.70, S0["v_gross"], hv.NY_WIRE)
MEDIA_DUSTY = ks_d * hv.qdyn(S0["v_gross"])
Q2 = Q18 ** 2
K_WALL_CLEAN = 25.0 * (S0["exh"] + S0["media"]) / Q2          # one wall, no ceiling turn [DERIVED]
K_WALL_DUSTY = 25.0 * (S0["exh"] + MEDIA_DUSTY) / Q2          # one wall, mesh 30% clogged [DERIVED]
K_INT_CLEAN = S0["intake"] / Q2                                # underside + side intake 211.51 cm2 [DERIVED]
INT_DUST = 1.0 / 0.70 ** 2                                     # 30% intake clogging factor [DERIVED, prior rule]
A_INT_BASE = S0["a_int"]                                       # cm2
BAND0 = 82.825                                                 # mm vent band [DERIVED, locked]
H0 = 125.76                                                    # mm outer height [DERIVED, locked]
ZONE0 = 70.50                                                  # mm component zone at H0 [DERIVED, prior loop]
A0_CORE = 0.200 * 0.0705                                       # m2 baseline dense core face [ASSUMED]
V_REF = Q18 / A0_CORE                                          # m/s [DERIVED]
DEPTH0 = 0.040                                                 # m baseline fin depth [ASSUMED]

# ------------------------------------------------------------------ fans
# Generic quadratic P-Q curves at 100% speed [ASSUMED retail class values, 25 mm frames unless noted];
# dBA at 1 m free field at 100% speed [ASSUMED class]; 200 mm from the prior loop (affinity from 180 mm).
FANS = {
    60:  dict(pmax=35.0, qmax=0.0100, dba=33.0, rpm=4500.0, thick=25.0),
    80:  dict(pmax=30.0, qmax=0.0190, dba=30.0, rpm=3000.0, thick=25.0),
    92:  dict(pmax=28.0, qmax=0.0250, dba=29.0, rpm=2700.0, thick=25.0),
    120: dict(pmax=25.0, qmax=0.0420, dba=28.0, rpm=2000.0, thick=25.0),
    140: dict(pmax=22.0, qmax=0.0560, dba=27.0, rpm=1700.0, thick=25.0),
    200: dict(pmax=12.0 * (200.0 / 180.0) ** 2, qmax=0.060 * (200.0 / 180.0) ** 3, dba=26.0, rpm=1200.0, thick=30.0),
}
R_MIN = 0.30                     # lowest stable PWM fraction [ASSUMED]
SIGMA_SWIRL = 0.35               # fan exit swirl speed / tip speed [ASSUMED]
ETA_VANE = 0.40                  # stator / tangential vane swirl-to-pressure efficiency [ASSUMED]
PHI_OVERLAP = 0.10               # disk overlap fraction at hex core corners [ASSUMED]
REC_PER_PHI = 1.5                # unbaffled recirculation = 1.5 x overlap [ASSUMED]
MIX = {"none": 0.0, "unbaffled": 0.15, "shrouded": 0.30}       # branch heat mixing by swirl [ASSUMED]
TONE = {"none": 0.0, "unbaffled": 3.0, "shrouded": 0.5}        # dB added per overlapping fan [ASSUMED]


def fan_dp(f, r, Q, gain=0.0):
    qm = f["qmax"] * r
    return f["pmax"] * r * r * (1.0 - (Q / qm) * abs(Q / qm)) + gain


def swirl_gain(size, r):
    f = FANS[size]
    u = math.pi * size / 1000.0 * f["rpm"] * r / 60.0
    return ETA_VANE * 0.5 * RHO * (SIGMA_SWIRL * u) ** 2


# ------------------------------------------------------------------ network solver
def el_flow(el, p_up, p_dn):
    kind = el["kind"]
    k = el["k"]
    if kind == "passive":
        d = p_up - p_dn
        return math.copysign(math.sqrt(abs(d) / k), d)
    f = el["fan"]
    lo, hi = -1.0, 1.0
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        res = p_up + fan_dp(f, el["r"], mid, el.get("gain", 0.0)) - k * mid * abs(mid) - p_dn
        if res > 0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def solve(els, has_n2):
    def pressures(node, p):
        return 0.0 if node == "amb" else p[node]

    def net(node, p):
        s = 0.0
        for e in els:
            q = el_flow(e, pressures(e["up"], p), pressures(e["dn"], p))
            if e["dn"] == node:
                s += q
            if e["up"] == node:
                s -= q
        return s

    def solve_n2(p1):
        lo, hi = -300.0, 300.0
        for _ in range(36):
            mid = 0.5 * (lo + hi)
            if net("n2", {"n1": p1, "n2": mid}) > 0:
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)

    lo, hi = -300.0, 300.0
    p = {}
    for _ in range(36):
        mid = 0.5 * (lo + hi)
        p = {"n1": mid}
        if has_n2:
            p["n2"] = solve_n2(mid)
        if net("n1", p) > 0:
            lo = mid
        else:
            hi = mid
    p = {"n1": 0.5 * (lo + hi)}
    if has_n2:
        p["n2"] = solve_n2(p["n1"])
    flows = {e["name"]: el_flow(e, pressures(e["up"], p), pressures(e["dn"], p)) for e in els}
    return flows, p


# ------------------------------------------------------------------ geometry
F_IN = 289.4                     # mm inner flat-to-flat [DERIVED, prior loop]
APO = F_IN / 2.0
SIDE = F_IN / math.sqrt(3.0)
A_HEX = math.sqrt(3.0) / 2.0 * F_IN ** 2          # mm2
FRONT_ZONE = 45.0                # mm depth for cartridge slot, ports, power button [ASSUMED]
WALL_GAP = 15.0                  # mm wall air gap [ASSUMED]
FAN_CLR = 4.0                    # mm fan-to-roof/floor clearance total [ASSUMED]
STACK_ABOVE = H0 - ZONE0         # 55.26 mm of shell height that is not component zone [DERIVED]
# faces of a flat-front hex: outward normals in plan, x right, y rearward
FACES = {"F": 270.0, "FR": 330.0, "BR": 30.0, "B": 90.0, "BL": 150.0, "FL": 210.0}

SHELLS = {
    "S1 flat (locked 125.76 mm)":               dict(front=125.76, rear=[125.76, 125.76, 125.76], rim=0.0),
    "S2 rear-only amphitheater (3 x 10 mm steps)": dict(front=125.76, rear=[135.76, 145.76, 155.76], rim=0.0),
    "S3 all sides raised, rear higher":          dict(front=140.76, rear=[145.76, 150.76, 155.76], rim=15.0),
    "S4 taller uniform (155.76 mm)":             dict(front=155.76, rear=[155.76, 155.76, 155.76], rim=0.0),
    "S5 taller + rear amphitheater":             dict(front=155.76, rear=[165.76, 175.76, 185.76], rim=0.0),
}
SHELF_H = 150.0                  # mm shelf clearance [ASSUMED, prior chassis study]


def shell_h(sh, y):
    if y < 0:
        return sh["front"]
    i = min(2, int(y / (APO / 3.0)))
    return sh["rear"][i]


def wall_h(sh, face):
    if face in ("F", "FL", "FR"):
        return sh["front"]
    if face == "B":
        return sh["rear"][2]
    return sum(sh["rear"]) / 3.0


def in_hex(x, y, inset=0.0):
    for ang in FACES.values:
        a = math.radians(ang)
        if x * math.cos(a) + y * math.sin(a) > APO - inset:
            return False
    return True


def wall_k(sh, face, dusty):
    band = BAND0 + (wall_h(sh, face) - H0)
    k = K_WALL_DUSTY if dusty else K_WALL_CLEAN
    return k * (BAND0 / band) ** 2


def k_fin(area, depth, dp_ref):
    return dp_ref * (depth / DEPTH0) / (area * V_REF) ** 2


def r_vel(R0, V):
    return R0 * (max(V, 0.10) / V_REF) ** -0.5


H_REF = 45.0                     # W/m2K fin film coefficient at V_REF [ASSUMED]
BETA = 400.0                     # m2 fin area per m3 of fin volume [ASSUMED dense stack]
ETA_FIN = 0.85                   # [ASSUMED]


def fin_surface_T(Q_w, T_in, Q_air, area_face, fin_area):
    V = max(Q_air, 1e-6) / area_face
    h = H_REF * (max(V, 0.10) / V_REF) ** 0.5
    ntu = h * fin_area * ETA_FIN / (RC * max(Q_air, 1e-6))
    eps = 1.0 - math.exp(-ntu)
    return T_in + Q_w / (RC * max(Q_air, 1e-6) * eps)


R0 = dict(VRM=0.9, PSU=0.8, NVME=2.0)               # K/W case-to-air at V_REF [ASSUMED]
R_UNDER = dict(SOC=0.8, VRM=1.2, PSU=1.5, NVME=2.5)  # K/W pad + underside channel path [ASSUMED]
LIMIT = dict(SOC=95.0, VRM=105.0, PSU=90.0, NVME=70.0)  # C [ASSUMED class limits]
R_BASE = dict(A=0.10, B=0.06)                        # K/W die to fins: heat pipes to 2 remote stacks vs direct vapor chamber [ASSUMED]


def par(Q_w, Ta, R1, Tb, R2):
    return (Q_w + Ta / R1 + Tb / R2) / (1.0 / R1 + 1.0 / R2)


def split(Pw):
    extra = Pw - 350.0
    return dict(SOC=250.0 + 0.85 * extra, VRM=30.0 + 0.10 * extra, PSU=35.0 + 0.05 * extra, NVME=20.0, BOARD=15.0)


# ------------------------------------------------------------------ layouts
def core_hex_size(fan_d):
    s_c = fan_d + FAN_CLR
    return s_c, math.sqrt(3.0) * s_c


LAYOUTS = {}


def add_layout(name, **kw):
    LAYOUTS[name] = kw


add_layout("BASE", label="Prior 5-wall single 200 mm baseline", kind="BASE", shell="S1 flat (locked 125.76 mm)")
add_layout("A-tall", label="Layout A taller/uniform (hex fan core: 92 mm faces, 92 mm top)", kind="A", side=92, top=92, front=92, shell="S4 taller uniform (155.76 mm)")
add_layout("A-flat", label="Layout A flatter (hex fan core: 60 mm faces, top passive)", kind="A", side=60, top=None, front=60, shell="S1 flat (locked 125.76 mm)")
add_layout("B-tall", label="Layout B taller/uniform (center hot core, 5 x 92 mm perimeter, 120 mm top)", kind="B", per=[(92, 1)] * 5, top=120, front=92, fin_h=60.0, shell="S4 taller uniform (155.76 mm)")
add_layout("B-flat", label="Layout B flatter (center hot core, 5 walls x 2 x 60 mm, 120 mm top)", kind="B", per=[(60, 2)] * 5, top=120, front=60, fin_h=35.0, shell="S1 flat (locked 125.76 mm)")
add_layout("H-tall", label="Hybrid taller (center hot core + 140 mm top chimney + 3 rear 92 mm, FL/FR passive intake)", kind="H", per=[(92, 1)] * 3, top=140, front=92, fin_h=60.0, shell="S4 taller uniform (155.76 mm)")
add_layout("H-flat", label="Hybrid flatter (center hot core + 120 mm top + 3 rear walls x 2 x 60 mm, FL/FR passive intake)", kind="H", per=[(60, 2)] * 3, top=120, front=60, fin_h=35.0, shell="S1 flat (locked 125.76 mm)")
SIDE_FACES_A = ["FL", "BL", "B", "BR", "FR"]
PER_FACES_B = ["FL", "BL", "B", "BR", "FR"]
PER_FACES_H = ["BL", "B", "BR"]
FRONT_GRILLE = 60.0              # cm2 front intake grille gross area [ASSUMED]
A_UNDER = S0["a_bot"]            # cm2 underside filter area, same as locked bottom intake [DERIVED]
RING_ID, RING_OD = 0.090, 0.150  # m radial fin ring [ASSUMED]
B_CORE_Y = 10.0                  # mm core center y (rear of hex center) [ASSUMED]


def zone_at(sh, y0, y1):
    ys = [y0 + (y1 - y0) * i / 40.0 for i in range(41)]
    return min(shell_h(sh, y) for y in ys) - STACK_ABOVE


def fit(L, shname):
    sh = SHELLS[shname]
    k = L["kind"]
    if k == "BASE":
        need = 70.60  # 200 mm axial stack misses 70.50 by 0.10 mm [DERIVED, prior loop]
        return need, zone_at(sh, -APO, APO)
    if k == "A":
        s_c, Fc = core_hex_size(L["side"])
        y0 = -APO + FRONT_ZONE
        need = L["side"] + FAN_CLR
        if L["top"] is not None and L["top"] > Fc - 2 * 25.0 - FAN_CLR:
            need += FANS[L["top"]]["thick"]
        return need, zone_at(sh, y0, y0 + Fc)
    need_core = L["fin_h"] + FANS[L["top"]]["thick"] + 10.0
    zc = zone_at(sh, B_CORE_Y - RING_OD * 500, B_CORE_Y + RING_OD * 500)
    per_d = L["per"][0][0]
    faces = PER_FACES_B if k == "B" else PER_FACES_H
    zw = min(wall_h(sh, f) - STACK_ABOVE for f in faces)
    # report the binding of core and wall needs as one margin
    m_core = zc - need_core
    m_wall = zw - (per_d + FAN_CLR)
    if m_core <= m_wall:
        return need_core, zc
    return per_d + FAN_CLR, zw


def build(L, dusty, mode, r, r_cool=None, shname=None):
    """Return (elements, has_n2, meta)."""
    sh = SHELLS[shname or L["shell"]]
    k = L["kind"]
    kint = K_INT_CLEAN * (INT_DUST if dusty else 1.0)
    els = []
    meta = {}
    rc = r if r_cool is None else r_cool
    rec = REC_PER_PHI * PHI_OVERLAP if mode == "unbaffled" else 0.0
    meta["rec"] = rec
    if k == "BASE":
        f = FANS[200]
        return None, False, dict(fan=f)
    zone = fit(L, shname or L["shell"])[1]
    if k == "A":
        s_c, Fc = core_hex_size(L["side"])
        k_under = kint * (A_INT_BASE / A_UNDER) ** 2
        k_front = kint * (A_INT_BASE / FRONT_GRILLE) ** 2
        g_front = swirl_gain(L["front"], r) if mode == "shrouded" else 0.0
        els.append(dict(name="front intake fan", kind="fan", fan=FANS[L["front"]], r=r, k=k_front, up="amb", dn="n1", gain=0.0, size=L["front"], face="F"))
        els.append(dict(name="underside filter", kind="passive", k=k_under, up="amb", dn="n1"))
        fin_area_face = 0.140 * (zone - 6.0) / 1000.0
        heat_branch = {"BL": ["SOC/2", "VRM"], "B": ["SOC/2"], "BR": ["PSU"], "FL": ["NVME"], "FR": [], "TOP": []}
        meta["fin_area_face"] = fin_area_face
        for face in SIDE_FACES_A:
            dense = face in ("BL", "B")
            dp_ref = 20.0 if dense else 8.0
            depth = 0.045
            kb = wall_k(sh, face, dusty) + k_fin(fin_area_face, depth, dp_ref)
            rr = r if face in ("BL", "B") else rc
            gain = swirl_gain(L["side"], rr) if mode == "shrouded" else 0.0
            kshr = 0.3 / (0.6 * FANS[L["side"]]["qmax"]) ** 2 if mode == "shrouded" else 0.0
            els.append(dict(name=face, kind="fan", fan=FANS[L["side"]], r=rr, k=kb + kshr, up="n1", dn="amb", gain=gain, size=L["side"], face=face))
        k_top = K_WALL_DUSTY if dusty else K_WALL_CLEAN
        if L["top"] is not None:
            gain = swirl_gain(L["top"], rc) if mode == "shrouded" else 0.0
            els.append(dict(name="TOP", kind="fan", fan=FANS[L["top"]], r=rc, k=k_top, up="n1", dn="amb", gain=gain, size=L["top"], face="TOP"))
        else:
            els.append(dict(name="TOP", kind="passive", k=k_top, up="n1", dn="amb"))
        meta.update(heat_branch=heat_branch, Fc=Fc, s_c=s_c)
        return els, False, meta
    # B and H: n1 = inner core, n2 = outer annulus
    fin_h = L["fin_h"] / 1000.0
    a_rad = math.pi * 0.5 * (RING_ID + RING_OD) * fin_h
    a_top = math.pi / 4.0 * (RING_OD ** 2 - RING_ID ** 2)
    k_rad = k_fin(a_rad, (RING_OD - RING_ID) / 2.0, 20.0)
    k_topfin = k_fin(a_top, fin_h, 20.0)
    k_under = kint * (A_INT_BASE / A_UNDER) ** 2
    k_front = kint * (A_INT_BASE / FRONT_GRILLE) ** 2
    els.append(dict(name="front intake fan", kind="fan", fan=FANS[L["front"]], r=r, k=k_front, up="amb", dn="n1", gain=0.0, size=L["front"], face="F"))
    els.append(dict(name="underside filter", kind="passive", k=k_under, up="amb", dn="n1"))
    els.append(dict(name="radial fins", kind="passive", k=k_rad, up="n1", dn="n2"))
    k_topv = K_WALL_DUSTY if dusty else K_WALL_CLEAN
    gtop = swirl_gain(L["top"], r) if mode == "shrouded" else 0.0
    els.append(dict(name="TOP", kind="fan", fan=FANS[L["top"]], r=r, k=k_topv + k_topfin, up="n1", dn="amb", gain=gtop, size=L["top"], face="TOP"))
    faces = PER_FACES_B if k == "B" else PER_FACES_H
    for face, (d, n) in zip(faces, L["per"]):
        fan = dict(FANS[d])
        fan["qmax"] = fan["qmax"] * n          # n identical fans in parallel on one wall
        gain = swirl_gain(d, r) if mode == "shrouded" else 0.0
        kshr = 0.3 / (0.6 * fan["qmax"]) ** 2 if mode == "shrouded" else 0.0
        els.append(dict(name=face, kind="fan", fan=fan, r=r, k=wall_k(sh, face, dusty) + kshr, up="n2", dn="amb", gain=gain, size=d, n=n, face=face))
    if k == "H":
        for face in ("FL", "FR"):
            els.append(dict(name=face + " passive intake", kind="passive", k=wall_k(sh, face, dusty) * INT_DUST if dusty else wall_k(sh, face, dusty), up="amb", dn="n2"))
    meta.update(a_rad=a_rad, a_top=a_top, fin_area=BETA * math.pi / 4.0 * (RING_OD ** 2 - RING_ID ** 2) * fin_h)
    return els, True, meta


def evaluate(name, dusty=True, mode="none", r=1.0, r_cool=None, Pw=350.0, pads=True, shname=None):
    L = LAYOUTS[name]
    k = L["kind"]
    sp = split(Pw)
    out = dict(name=name)
    if k == "BASE":
        f = FANS[200]
        fn = lambda Q: sys_dp_prior(Q, 0.30 if dusty else 0.0, 0.30 if dusty else 0.0, 20.0)
        lo, hi = 0.0, f["qmax"] * r
        for _ in range(100):
            mid = 0.5 * (lo + hi)
            if fan_dp(f, r, mid) > fn(mid):
                lo = mid
            else:
                hi = mid
        Q = 0.5 * (lo + hi)
        Tmix = T_AMB + Pw / (RC * Q)
        out.update(Qtot=Q, Tmix=Tmix, Thot=Tmix, branches={"single path": (Q, Pw, Tmix)})
        # baseline hotspots: one dense core, SoC on 200 x 70.5 face, VRM/PSU/NVMe in the same stream
        fin_area = BETA * A0_CORE * DEPTH0
        Ts = fin_surface_T(sp["SOC"], T_AMB, Q, A0_CORE, fin_area)
        V = Q / A0_CORE
        Tdown = T_AMB + (sp["SOC"] + sp["VRM"]) / (RC * Q)
        hs = dict(SOC=Ts + sp["SOC"] * R_BASE["B"],
                  VRM=T_AMB + sp["VRM"] * r_vel(R0["VRM"], V),
                  PSU=Tdown + sp["PSU"] * r_vel(R0["PSU"], V),
                  NVME=T_AMB + sp["NVME"] * r_vel(R0["NVME"], V * 0.5))
        if pads:
            hs = dict(SOC=par(sp["SOC"], Ts, R_BASE["B"] * 0 + 1e9, T_AMB, 1e9) if False else hs["SOC"],
                      VRM=par(sp["VRM"], T_AMB, r_vel(R0["VRM"], V), T_AMB, R_UNDER["VRM"]),
                      PSU=par(sp["PSU"], Tdown, r_vel(R0["PSU"], V), T_AMB, R_UNDER["PSU"]),
                      NVME=par(sp["NVME"], T_AMB, r_vel(R0["NVME"], V * 0.5), T_AMB, R_UNDER["NVME"]))
        out["hot"] = hs
        out["fans"] = [dict(size=200, r=r, face="TOP_INNER", n=1)]
        return out
    ck = (name, dusty, mode, round(r, 6), None if r_cool is None else round(r_cool, 6), shname, str(L))
    if ck not in CACHE:
        els, n2, meta = build(L, dusty, mode, r, r_cool, shname)
        CACHE[ck] = (els, n2, meta, solve(els, n2))
    els, n2, meta, (flows, p) = CACHE[ck]
    rec = meta["rec"]
    eff = {kk: v * (1.0 - rec) for kk, v in flows.items}
    Qin = sum(v for e, v in ((e, eff[e["name"]]) for e in els) if e["up"] == "amb" and v > 0) + \
        sum(-v for e, v in ((e, eff[e["name"]]) for e in els) if e["dn"] == "amb" and v < 0)
    m = MIX[mode]
    hs = {}
    branches = {}
    if k == "A":
        fa = meta["fin_area_face"]
        heat = {"BL": sp["SOC"] / 2 + sp["VRM"], "B": sp["SOC"] / 2, "BR": sp["PSU"], "FL": sp["NVME"], "FR": sp["BOARD"] / 2, "TOP": sp["BOARD"] / 2}
        if eff["TOP"] <= 0:
            heat["FR"] += heat.pop("TOP")   # passive top vent runs backward and acts as an intake [MODELED]
            out["top_reverse"] = eff["TOP"]
        Qex = {f: max(eff[f], 1e-6) for f in heat}
        Qtot = sum(max(eff[f], 0.0) for f in heat)
        Tmix = T_AMB + Pw / (RC * Qtot)
        for f in heat:
            Tb = T_AMB + heat[f] / (RC * Qex[f])
            Tb = (1 - m) * Tb + m * Tmix
            branches[f] = (eff[f], heat[f], Tb)
        fin_area = BETA * fa * 0.045
        Ts = max(fin_surface_T(sp["SOC"] / 2, T_AMB, Qex[f], fa, fin_area) for f in ("BL", "B"))
        soc = Ts + sp["SOC"] * R_BASE["A"]
        V = {f: Qex[f] / fa for f in heat}
        vrm_r = r_vel(R0["VRM"], V["BL"])
        psu_r = r_vel(R0["PSU"], V["BR"])
        nv_r = r_vel(R0["NVME"], V["FL"])
        if pads:
            hs = dict(SOC=par(sp["SOC"], Ts + 0.0, R_BASE["A"], T_AMB, R_UNDER["SOC"] + 0.0),
                      VRM=par(sp["VRM"], T_AMB, vrm_r, T_AMB, R_UNDER["VRM"]),
                      PSU=par(sp["PSU"], T_AMB, psu_r, T_AMB, R_UNDER["PSU"]),
                      NVME=par(sp["NVME"], T_AMB, nv_r, T_AMB, R_UNDER["NVME"]))
        else:
            hs = dict(SOC=soc, VRM=T_AMB + sp["VRM"] * vrm_r, PSU=T_AMB + sp["PSU"] * psu_r, NVME=T_AMB + sp["NVME"] * nv_r)
        Thot = max(b[2] for b in branches.values)
    else:
        Qcore = max(eff["radial fins"], 0.0) + max(eff["TOP"], 0.0)
        Qside = sum(max(eff[e["name"]], 0.0) for e in els if "passive intake" in e["name"])
        core_heat = sp["SOC"] + sp["VRM"]
        Tcore_out = T_AMB + core_heat / (RC * max(Qcore, 1e-6))
        Qann = max(eff["radial fins"], 0.0) + Qside
        Tann = (Tcore_out * max(eff["radial fins"], 0.0) + T_AMB * Qside) / max(Qann, 1e-6)
        faces = PER_FACES_B if k == "B" else PER_FACES_H
        Qtot = max(eff["TOP"], 0.0) + sum(max(eff[f], 0.0) for f in faces)
        Tmix = T_AMB + Pw / (RC * Qtot)
        loc = {f: 0.0 for f in faces}
        loc["B"] += sp["PSU"]
        loc[faces[0]] += sp["BOARD"]
        branches["TOP"] = (eff["TOP"], core_heat * eff["TOP"] / max(Qcore, 1e-6), Tcore_out)
        for f in faces:
            Tb = Tann + loc[f] / (RC * max(eff[f], 1e-6))
            Tb = (1 - m) * Tb + m * Tmix
            branches[f] = (eff[f], loc[f], Tb)
        a_face = meta["a_rad"] + meta["a_top"]
        Ts = fin_surface_T(sp["SOC"], T_AMB, Qcore, a_face, meta["fin_area"])
        Vc = Qcore / a_face
        Vb = max(eff["B"], 1e-6) / (math.pi / 4.0 * (LAYOUTS[name]["per"][0][0] / 1000.0) ** 2 * LAYOUTS[name]["per"][0][1])
        Vf = max(eff["front intake fan"], 1e-6) / (FRONT_GRILLE / 1e4)
        vrm_r = r_vel(R0["VRM"], Vc)
        psu_r = r_vel(R0["PSU"], Vb)
        nv_r = r_vel(R0["NVME"], Vf)
        if pads:
            hs = dict(SOC=par(sp["SOC"], Ts, R_BASE["B"], T_AMB, R_UNDER["SOC"]),
                      VRM=par(sp["VRM"], T_AMB, vrm_r, T_AMB, R_UNDER["VRM"]),
                      PSU=par(sp["PSU"], Tann, psu_r, T_AMB, R_UNDER["PSU"]),
                      NVME=par(sp["NVME"], T_AMB, nv_r, T_AMB, R_UNDER["NVME"]))
        else:
            hs = dict(SOC=Ts + sp["SOC"] * R_BASE["B"], VRM=T_AMB + sp["VRM"] * vrm_r, PSU=Tann + sp["PSU"] * psu_r, NVME=T_AMB + sp["NVME"] * nv_r)
        Thot = max(b[2] for b in branches.values)
        out["Tann"] = Tann
        out["Tcore_out"] = Tcore_out
    out.update(Qtot=Qtot, Qin=Qin, Tmix=Tmix, Thot=Thot, branches=branches, hot=hs, p=p, flows=flows)
    out["fans"] = [dict(size=e["size"], r=e["r"], face=e["face"], n=e.get("n", 1)) for e in els if e["kind"] == "fan"]
    return out


def headroom(name, target, mode="none", dusty=True, r=1.0, r_cool=None, hottest=True):
    lo, hi = 100.0, 1500.0
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        o = evaluate(name, dusty, mode, r, r_cool, mid)
        t = o["Thot"] if hottest else o["Tmix"]
        if t <= target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def passes(o):
    return o["Thot"] <= 50.0 and all(o["hot"][kk] <= LIMIT[kk] for kk in LIMIT)


def min_speed(name, mode, zoned=False):
    lo, hi = R_MIN, 1.0
    rc = (lambda r: max(R_MIN, 0.6 * r)) if zoned else (lambda r: None)
    if not passes(evaluate(name, True, mode, 1.0, rc(1.0))):
        return None
    if passes(evaluate(name, True, mode, R_MIN, rc(R_MIN))):
        return R_MIN
    for _ in range(14):
        mid = 0.5 * (lo + hi)
        if passes(evaluate(name, True, mode, mid, rc(mid))):
            hi = mid
        else:
            lo = mid
    return hi


# ------------------------------------------------------------------ acoustics
EAR = (0.0, -(APO + 2.5) - 1000.0)   # 1 m in front of the outer front face [ASSUMED]
EAR_UP = 300.0                        # mm above console top [ASSUMED seated ear offset]
D_FLOOR = 0.20                        # directivity floor (room reflections) [ASSUMED]
REFL_PER_MM = 0.005                   # forward-facing riser intercept per mm of rear rise [ASSUMED]
R_HARD = 0.90                         # hard plastic reflection energy coefficient [ASSUMED]
F_AC = 1000.0                         # Hz representative broadband band [ASSUMED]


def directivity(nvec, src, ear):
    d = [ear[i] - src[i] for i in range(3)]
    dist = math.sqrt(sum(c * c for c in d))
    c = sum(nvec[i] * d[i] for i in range(3)) / dist
    return 10.0 * math.log10(D_FLOOR + (1.0 - D_FLOOR) * max(0.0, c)), dist / 1000.0


def maekawa(src, rim, ear):
    a = math.dist(src, rim) + math.dist(rim, ear)
    b = math.dist(src, ear)
    delta = a - b
    # sign: positive when the rim breaks line of sight
    t = (rim[0] - src[0]) / (ear[0] - src[0])
    z_line = src[1] + t * (ear[1] - src[1])
    blocked = rim[1] > z_line
    lam = 343.0 / F_AC
    N = 2.0 * delta / lam * (1 if blocked else -1)
    if N <= -0.1:
        return 0.0, N, z_line
    if N < 0:
        return 10.0 * math.log10(3.0 + 20.0 * N) * (1 + N / 0.1) if 3.0 + 20.0 * N > 1 else 0.0, N, z_line
    return 10.0 * math.log10(3.0 + 20.0 * N), N, z_line


def top_normal(option, sh):
    if option == "flat top":
        return (0.0, 0.0, 1.0)
    rise = sh["rear"][2] - sh["front"]
    alpha = math.atan2(rise, APO)
    if option == "on rear slope":
        return (0.0, -math.sin(alpha), math.cos(alpha))
    if option == "on step riser":
        return (0.0, -1.0, 0.0)
    if option == "on tread, 45 deg rearward louvers":
        return (0.0, math.sin(math.radians(45.0)), math.cos(math.radians(45.0)))
    raise ValueError(option)


def spl(name, o, mode, shname, top_option, front_lined=False):
    sh = SHELLS[shname]
    top_h = max([sh["front"]] + sh["rear"])
    ear = (EAR[0], EAR[1], top_h + EAR_UP)
    parts = []
    for f in o["fans"]:
        fan = FANS[f["size"]]
        L = fan["dba"] + 50.0 * math.log10(max(f["r"], 1e-3)) + 10.0 * math.log10(f["n"])
        face = f["face"]
        if face == "TOP_INNER":
            # prior baseline: single internal fan exhausting through 5 walls, front wall solid
            sub = []
            for fc in ("FL", "BL", "B", "BR", "FR"):
                a = math.radians(FACES[fc])
                src = (APO * math.cos(a), APO * math.sin(a), 60.0)
                dB, dist = directivity((math.cos(a), math.sin(a), 0.0), src, ear)
                sub.append(L - 10.0 * math.log10(5.0) + dB - 20.0 * math.log10(dist))
            parts.append(("200 mm via 5 walls", 10.0 * math.log10(sum(10 ** (s / 10.0) for s in sub))))
            continue
        tone = TONE[mode] if face not in ("F",) else 0.0
        if face == "TOP":
            y = -APO + FRONT_ZONE + 83.0 if LAYOUTS[name]["kind"] == "A" else B_CORE_Y
            if top_option != "flat top":
                y = APO * 0.6
            src = (0.0, y, shell_h(sh, y))
            nvec = top_normal(top_option, sh)
            dB, dist = directivity(nvec, src, ear)
            lvl = L + tone + dB - 20.0 * math.log10(dist)
            rise = sh["rear"][2] - sh["front"]
            if rise > 0 and top_option in ("flat top", "on rear slope"):
                fi = min(0.5, REFL_PER_MM * rise)
                lvl_ref = L + tone - 20.0 * math.log10(dist)
                lvl = 10.0 * math.log10(10 ** (lvl / 10.0) + R_HARD * fi * 10 ** (lvl_ref / 10.0))
            if sh["rim"] > 0:
                il, N, zl = maekawa((src[1], src[2]), (-APO - 2.5, src[2] + sh["rim"]), (ear[1], ear[2]))
                lvl -= il
            parts.append(("top " + str(f["size"]) + " mm", lvl))
            continue
        a = math.radians(FACES[face])
        src = (APO * math.cos(a), APO * math.sin(a), 0.5 * wall_h(sh, face))
        dB, dist = directivity((math.cos(a), math.sin(a), 0.0), src, ear)
        lvl = L + tone + dB - 20.0 * math.log10(dist)
        if face == "F" and front_lined:
            lvl -= 6.0   # lined 90 deg intake bend behind the front tech [ASSUMED insertion loss]
        parts.append((face + " " + str(f["size"]) + " mm" + (" x" + str(f["n"]) if f["n"] > 1 else ""), lvl))
    tot = 10.0 * math.log10(sum(10 ** (v / 10.0) for _, v in parts))
    return tot, parts


# ------------------------------------------------------------------ packaging
GRID = 2.0


def grid_cells:
    n = int(F_IN / GRID) + 2
    xs = [-SIDE + GRID * (i + 0.5) for i in range(int(2 * SIDE / GRID) + 1)]
    ys = [-APO + GRID * (j + 0.5) for j in range(n)]
    return xs, ys


def in_core_hex(x, y, cy, Fc, off):
    ap = Fc / 2.0 + off
    for ang in FACES.values:
        a = math.radians(ang)
        if x * math.cos(a) + (y - cy) * math.sin(a) > ap:
            return False
    return True


def allowed_mask(L):
    xs, ys = grid_cells
    k = L["kind"]
    M = []
    for y in ys:
        row = []
        for x in xs:
            ok_ = in_hex(x, y, WALL_GAP) and y > -APO + FRONT_ZONE
            if ok_ and k == "A":
                s_c, Fc = core_hex_size(L["side"])
                cy = -APO + FRONT_ZONE + Fc / 2.0
                if in_core_hex(x, y, cy, Fc, 20.0):
                    ok_ = False
            if ok_ and k in ("B", "H"):
                faces = PER_FACES_B if k == "B" else PER_FACES_H
                for fc in faces:
                    a = math.radians(FACES[fc])
                    if x * math.cos(a) + y * math.sin(a) > APO - (25.0 + WALL_GAP):
                        ok_ = False
            row.append(1 if ok_ else 0)
        M.append(row)
    return M, xs, ys


def max_rect(M):
    best = 0
    w = len(M[0])
    hgt = [0] * w
    for row in M:
        for i in range(w):
            hgt[i] = hgt[i] + 1 if row[i] else 0
        st = []
        for i in range(w + 1):
            cur = hgt[i] if i < w else 0
            start = i
            while st and st[-1][1] >= cur:
                s, hh = st.pop
                best = max(best, hh * (i - s))
                start = s
            st.append((start, cur))
    return best * GRID * GRID


def shell_volume(sh):
    xs, ys = grid_cells
    v = 0.0
    for y in ys:
        hh = shell_h(sh, y) - 5.0
        for x in xs:
            if in_hex(x, y):
                v += hh * GRID * GRID
    return v / 1000.0  # cm3


# ------------------------------------------------------------------ report body
def fmt_branches(o):
    return "; ".join(f"{k} {v[0] * 1000:.3f} L/s, {v[1]:.2f} W, {v[2]:.2f} C" for k, v in o["branches"].items)


def main:
    P("# Console amphitheater back half, 3D hex multi-face vortex fan core, detachable slide-out charger, Layout A vs B vs Hybrid (the project, owner notes)")
    P("Ordinary commercial hardware only. No claim text. First-pass lumped screens, not CFD or prototype data. Every figure carries a tag: [PUBLISHED], [MODELED], [DERIVED], [ASSUMED].")
    P("the new ideas tested here (the inventorship, 2026-12-12): free the top face by moving the wireless charger into a slide-out tray that can detach fully; raise the back half in steps or a slope like an amphitheater (and compare raising all sides with the back higher); a 3D hex-shaped fan core behind the front tech with an inverted front intake fan, outward fans on the other 5 faces plus the top, and slight overlap for extra push and swirl; adjusted interior wall angles with ripple riblets; targeted underside cooling pads and channels; and the choice between center fan core with hot parts around the sides (Layout A) or center hot core with fans around (Layout B), plus a Hybrid.")

    # -------------------------------------------------------------- 0 calibration
    h2("0. Calibration against the prior max-ceiling loop")
    b = evaluate("BASE", True, "none", 1.0)
    P(f"Prior baseline rebuilt from the locked vent model: 200 mm axial, dense core 20.0 Pa [ASSUMED], mesh plus intake filter 30% clogged: flow {b['Qtot'] * 1000:.3f} L/s, exhaust {b['Tmix']:.2f} C at 350 W [MODELED]; prior loop printed 13.209 L/s and 47.59 C, so the network here starts from the same numbers.")
    b420 = evaluate("BASE", True, "none", 1.0, Pw=420.0)
    P(f"Same baseline at 420 W: {b420['Tmix']:.2f} C [MODELED] (prior 52.10 C).")
    P(f"Locked vent pieces at 350 W / 18 K ({Q18 * 1000:.3f} L/s): exhaust louvers {S0['exh']:.5f} Pa, mesh {S0['media']:.5f} Pa (30% clogged {MEDIA_DUSTY:.5f} Pa), intake {S0['intake']:.5f} Pa over {A_INT_BASE:.2f} cm2, ceiling turn {S0['turn']:.5f} Pa [MODELED, locked study]. One wall alone (no ceiling turn) k = {K_WALL_CLEAN:.1f} Pa/(m3/s)^2 clean, {K_WALL_DUSTY:.1f} dusty [DERIVED].")
    P(f"Dense fin law used for every new stack [ASSUMED]: 20.0 Pa (dense) or 8.0 Pa (mid) at face velocity {V_REF:.4f} m/s and 40 mm depth, scaling with velocity squared and linearly with depth; baseline face 200 x 70.5 mm [ASSUMED].")
    P(f"Heat split at 350 W [ASSUMED]: SoC 250.0 W, VRM 30.0 W, PSU loss 35.0 W, NVMe + RAM 20.0 W, board/IO/wireless 15.0 W. Above 350 W the extra goes 85% SoC, 10% VRM, 5% PSU [ASSUMED]. Limits [ASSUMED class]: SoC 95.0 C, VRM 105.0 C, PSU hotspot 90.0 C, NVMe 70.0 C.")
    P("Targets kept from the prior loop [ASSUMED]: exhaust <= 50.0 C at 350 W, <= 55.0 C at 420 W and at the 500 W stress case. New in this study: the hottest single exhaust branch is checked, not only the mixed average, because a multi-fan layout can hide one hot branch.")

    # -------------------------------------------------------------- 1 fit
    h2("1. Fit check: which core fits which shell (component zone height)")
    P(f"Shell height outside the component zone is {STACK_ABOVE:.2f} mm (125.76 - 70.50) [DERIVED]; every shell raise adds 1:1 to the zone [ASSUMED]. Fan needs dia + {FAN_CLR:.1f} mm [ASSUMED]. A 3D hex core whose top fan is wider than the free center (core flat-to-flat - 2 x 25 mm frames - 4 mm) must stack the top fan above the side fans and adds its 25 mm thickness [DERIVED].")
    P(f"Shelf clearance {SHELF_H:.1f} mm [ASSUMED, prior chassis study].")
    P("")
    P("| Layout | " + " | ".join(SHELLS.keys) + " |")
    P("|---|" + "---|" * len(SHELLS))
    FITS = {}
    for nm, L in LAYOUTS.items:
        cells = []
        for shn in SHELLS:
            need, zone = fit(L, shn)
            mg = zone - need
            FITS[(nm, shn)] = mg
            cells.append(f"need {need:.2f} / zone {zone:.2f} mm -> {'fits' if mg >= 0 else 'does not fit'} ({mg:+.2f} mm)")
        P(f"| {L['label']} | " + " | ".join(cells) + " |")
    P("")
    for shn, sh in SHELLS.items:
        top = max([sh["front"]] + sh["rear"])
        P(f"- {shn}: tallest point {top:.2f} mm, {'fits' if top <= SHELF_H else 'over'} the {SHELF_H:.1f} mm shelf ({SHELF_H - top:+.2f} mm) [DERIVED].")
    s_t, Fc_t = core_hex_size(92)
    s_f, Fc_f = core_hex_size(60)
    P(f"- 3D hex fan core sizes [DERIVED]: 92 mm faces -> core side {s_t:.2f} mm, flat-to-flat {Fc_t:.2f} mm, free center {Fc_t - 54.0:.2f} mm (a 120 mm top fan would stack and need {92 + FAN_CLR + 25:.2f} mm, over the 100.50 mm tall zone; the 92 mm top fan nests inside). 60 mm faces -> flat-to-flat {Fc_f:.2f} mm, free center {Fc_f - 54.0:.2f} mm, so any top fan stacks and needs {60 + FAN_CLR + 25:.2f} mm against a 70.50 mm zone: the flatter Layout A gets a passive top vent.")
    P("- Finding: the taller core variants need the S4 or S5 shell (zone 100.50 mm). In the S2 and S3 amphitheater shells the core straddles the lower front half, so the zone over the core is the front-half value (70.50 mm or 85.50 mm). A stepped core (short front faces, tall rear faces) is the way to pair a tall core with a rear-raised shell; it is kept as a leftover to test.")
    m = FITS[("A-flat", "S1 flat (locked 125.76 mm)")]
    LEFT.append(f"Layout A flatter: 60 mm side fans fit the 70.50 mm zone with {m:+.2f} mm; the inverted front fan and the top fan cannot grow without a taller zone.")
    m = FITS[("B-flat", "S1 flat (locked 125.76 mm)")]
    LEFT.append(f"Layout B and Hybrid flatter: 35 mm radial fin + 25 mm top fan + 10 mm gap stack against the 70.50 mm zone leaves {m:+.2f} mm (near-miss).")
    m = FITS[("A-tall", "S4 taller uniform (155.76 mm)")]
    LEFT.append(f"Taller shells (155.76 mm and up) exceed the {SHELF_H:.1f} mm shelf by {155.76 - SHELF_H:.2f} mm or more; taller variants need a shelf note or a lower stack.")

    # -------------------------------------------------------------- 2 thermal headroom
    h2("2. Thermal headroom at full fan speed (dense 20 Pa class stacks, mesh + intake 30% clogged)")
    P("Headroom is the largest total power that keeps (a) the mixed exhaust and (b) the hottest single branch at or under the target [MODELED]. Overlap mode 'none' first; vortex modes in section 4.")
    P("")
    P("| Layout | Total flow (dusty) | Mixed exhaust @350 W | Hottest branch @350 W | Mixed headroom @50 C | Hottest-branch headroom @50 C | Hottest-branch headroom @55 C | 420 W hottest | 500 W hottest |")
    P("|---|---|---|---|---|---|---|---|---|")
    HR = {}
    for nm, L in LAYOUTS.items:
        o = evaluate(nm, True, "none", 1.0)
        hm = headroom(nm, 50.0, hottest=False)
        hh = headroom(nm, 50.0)
        h55 = headroom(nm, 55.0)
        o4 = evaluate(nm, True, "none", 1.0, Pw=420.0)
        o5 = evaluate(nm, True, "none", 1.0, Pw=500.0)
        HR[nm] = dict(o=o, hm=hm, hh=hh, h55=h55, o4=o4, o5=o5)
        P(f"| {L['label']} | {o['Qtot'] * 1000:.3f} L/s ({o['Qtot'] * 2118.88:.2f} CFM) | {o['Tmix']:.2f} C | {o['Thot']:.2f} C | {hm:.1f} W | {hh:.1f} W | {h55:.1f} W | {o4['Thot']:.2f} C | {o5['Thot']:.2f} C |")
    P("")
    if "top_reverse" in HR["A-flat"]["o"]:
        P(f"- A-flat: the passive top vent runs backward at {HR['A-flat']['o']['top_reverse'] * 1000:.3f} L/s (acts as an intake), because the 60 mm outward faces pull the core below room pressure; its 7.50 W is moved to the FR branch [MODELED].")
    for nm in LAYOUTS:
        if nm == "BASE":
            continue
        P(f"- {nm} branches at 350 W dusty [MODELED]: {fmt_branches(HR[nm]['o'])}.")
    for nm in ("B-tall", "B-flat", "H-tall", "H-flat"):
        o = HR[nm]["o"]
        P(f"- {nm}: air leaving the center hot core {o['Tcore_out']:.2f} C, annulus air feeding the perimeter parts {o['Tann']:.2f} C [MODELED].")
    for nm, d in HR.items:
        for tgt, val, tag in ((350.0, d["hh"], "350 W at 50 C"), (420.0, d["h55"], "420 W at 55 C"), (500.0, d["h55"], "500 W at 55 C")):
            gap = val - tgt
            if -25.0 < gap < 25.0:
                LEFT.append(f"{nm}: hottest-branch headroom {val:.1f} W against {tag}, gap {gap:+.1f} W.")

    # -------------------------------------------------------------- 3 hotspots
    h2("3. Component hotspots at 350 W and 500 W, with and without targeted underside pads/channels (full speed, dusty)")
    P(f"Underside path [ASSUMED]: thermal pad to a ribbed bottom plate in the underside intake channel at {T_AMB:.1f} C; pad + channel resistance SoC backside {R_UNDER['SOC']} K/W, VRM {R_UNDER['VRM']} K/W, PSU {R_UNDER['PSU']} K/W, NVMe {R_UNDER['NVME']} K/W. Case-to-air at {V_REF:.4f} m/s [ASSUMED]: VRM 0.9, PSU 0.8, NVMe 2.0 K/W, scaling with velocity^-0.5. Die to fins: Layout A 0.10 K/W (heat pipes to two remote perimeter stacks), Layout B/Hybrid 0.06 K/W (direct vapor chamber) [ASSUMED]. In B and Hybrid the NVMe and cartridge zone sit in the front intake stream, the VRM in the core inlet, the PSU in the annulus.")
    P("")
    P("| Layout | Power | Pads | SoC | VRM | PSU | NVMe | Any part over limit |")
    P("|---|---|---|---|---|---|---|---|")
    HS = {}
    for nm, L in LAYOUTS.items:
        for Pw in (350.0, 500.0):
            for pads in (False, True):
                o = evaluate(nm, True, "none", 1.0, Pw=Pw, pads=pads)
                hs = o["hot"]
                HS[(nm, Pw, pads)] = hs
                over = [kk for kk in LIMIT if hs[kk] > LIMIT[kk]]
                P(f"| {nm} | {Pw:.0f} W | {'with' if pads else 'without'} | {hs['SOC']:.2f} C | {hs['VRM']:.2f} C | {hs['PSU']:.2f} C | {hs['NVME']:.2f} C | {', '.join(over) if over else 'none'} |")
                for kk in LIMIT:
                    gap = LIMIT[kk] - hs[kk]
                    if 0 <= gap < 3.0 and pads:
                        LEFT.append(f"{nm} at {Pw:.0f} W with pads: {kk} {hs[kk]:.2f} C sits {gap:.2f} K under its {LIMIT[kk]:.1f} C limit.")
    P("")
    for nm in ("A-tall", "B-tall", "H-tall"):
        a = HS[(nm, 350.0, False)]
        bb = HS[(nm, 350.0, True)]
        P(f"- {nm} pad/channel drop at 350 W [MODELED]: SoC {a['SOC'] - bb['SOC']:.2f} K, VRM {a['VRM'] - bb['VRM']:.2f} K, PSU {a['PSU'] - bb['PSU']:.2f} K, NVMe {a['NVME'] - bb['NVME']:.2f} K.")

    # -------------------------------------------------------------- 4 vortex
    h2("4. Vortex swirl and fan overlap: unbaffled vs shrouded tangential stagger")
    P(f"Overlap {PHI_OVERLAP * 100:.1f}% of disk area at the hex core corners [ASSUMED]. Unbaffled: each fan's inlet edge draws {REC_PER_PHI * PHI_OVERLAP * 100:.1f}% of its neighbor's discharge (recirculation) [ASSUMED], tonal +{TONE['unbaffled']:.1f} dB per fan from blade-tip interaction [ASSUMED], branch heat mixing {MIX['unbaffled'] * 100:.1f}% [ASSUMED]. Shrouded with tangential stagger and stator vanes: no recirculation, swirl turned to static pressure at {ETA_VANE * 100:.1f}% of the exit swirl head (swirl {SIGMA_SWIRL} x tip speed) [ASSUMED], shroud loss 0.3 Pa at 60% of free flow [ASSUMED], tonal +{TONE['shrouded']:.1f} dB, mixing {MIX['shrouded'] * 100:.1f}% [ASSUMED].")
    for d in (60, 92, 120, 140):
        P(f"- Swirl pressure gain at full speed, {d} mm: tip speed {math.pi * d / 1000 * FANS[d]['rpm'] / 60:.3f} m/s, gain {swirl_gain(d, 1.0):.3f} Pa against Pmax {FANS[d]['pmax']:.1f} Pa ({swirl_gain(d, 1.0) / FANS[d]['pmax'] * 100:.2f}%) [DERIVED].")
    P("")
    P("| Layout | Mode | Total flow | Hottest branch @350 W | Hottest-branch headroom @50 C | Change vs no overlap |")
    P("|---|---|---|---|---|---|")
    VX = {}
    for nm in ("A-tall", "A-flat", "B-tall", "B-flat", "H-tall", "H-flat"):
        base_h = headroom(nm, 50.0, "none")
        for mode in ("none", "unbaffled", "shrouded"):
            o = evaluate(nm, True, mode, 1.0)
            hh = headroom(nm, 50.0, mode)
            VX[(nm, mode)] = (o, hh)
            P(f"| {nm} | {mode} | {o['Qtot'] * 1000:.3f} L/s | {o['Thot']:.2f} C | {hh:.1f} W | {hh - base_h:+.1f} W |")
    P("")
    P("- Reading: the useful part of the overlap idea is the swirl turned into pressure by shrouds and tangential vanes and the extra mixing that pulls the hottest branch toward the average. Bare overlap recirculates air between neighbors and adds tone. Swirl that is not turned by vanes leaves the vents as lost spin.")
    dTb = 0.0
    for H in (0.10, 0.15):
        dp = RHO * G * H * (25.0 / (273.15 + 37.5))
        P(f"- Chimney (buoyancy) push over {H * 1000:.0f} mm at 25 K rise: {dp:.4f} Pa [DERIVED, rho g H dT/T]. Against the 13 to 25 Pa fan heads this is under 1%: the 'heat goes up' benefit of the raised back is a fan-off / idle benefit, not a full-load one.")

    # -------------------------------------------------------------- 5 riblets
    h2("5. Interior wall riblets along the helical swirl path")
    P("[PUBLISHED] Riblet drag reduction in turbulent flow: practical range about 4-8% (Walsh, NASA Langley, V-groove riblets about 8% near s+ = 15; Bechert et al. 1997, blade riblets 9.9% best case). Benefit falls with yaw: largely kept to about 15 deg misalignment and mostly gone by about 30 deg [PUBLISHED class, approximate]. Riblets do nothing in laminar flow (pipe transition near Re 2300 [PUBLISHED]).")
    P("Model [ASSUMED]: DR(yaw) = DR0 x (1 - (yaw/30)^2) for yaw <= 30 deg, -0.25 x DR0 beyond (drag penalty). Wall friction by Blasius f = 0.316 Re^-0.25 [PUBLISHED]. Swirl decays as exp(-0.04 x/Dh) [ASSUMED].")
    o = VX[("A-tall", "shrouded")][0]
    Qb = o["branches"]["BL"][0]
    fa = 0.140 * (100.50 - 6.0) / 1000.0
    Dh = 4 * fa / (2 * (0.140 + 0.0945))
    Vax = Qb / fa
    u_tip = math.pi * 0.092 * FANS[92]["rpm"] / 60.0
    Vth0 = SIGMA_SWIRL * u_tip * (1 - ETA_VANE)
    P(f"Branch used: A-tall BL (SoC) branch, shrouded, {Qb * 1000:.3f} L/s through {fa * 1e4:.2f} cm2, Dh {Dh * 1000:.2f} mm, axial {Vax:.4f} m/s, residual swirl after vanes {Vth0:.4f} m/s [DERIVED].")
    L_path = 0.30
    P("")
    P("| Station x (mm) | Swirl (m/s) | Helix angle (deg) | Re | Regime | Riblet spacing for s+ 15 (mm) | DR if riblets follow helix | DR if riblets straight (streamwise) |")
    P("|---|---|---|---|---|---|---|---|")
    wall_dp = 0.0
    dr_follow = []
    dr_straight = []
    for i in range(5):
        x = L_path * i / 4
        vth = Vth0 * math.exp(-0.04 * x / Dh)
        V = math.hypot(Vax, vth)
        ang = math.degrees(math.atan2(vth, Vax))
        Re = V * Dh / NU
        f = 0.316 * Re ** -0.25
        u_tau = V * math.sqrt(f / 8.0)
        s = 15.0 * NU / u_tau * 1000
        yaw_s = ang
        def dr(yaw, d0):
            return d0 * (1 - (yaw / 30.0) ** 2) if yaw <= 30.0 else -0.25 * d0
        turb = Re > 4000
        f_lo, f_hi = (dr(0, 0.04), dr(0, 0.08)) if turb else (0.0, 0.0)
        s_lo, s_hi = (dr(yaw_s, 0.04), dr(yaw_s, 0.08)) if turb else (0.0, 0.0)
        dr_follow.append((f_lo, f_hi))
        dr_straight.append((s_lo, s_hi))
        P(f"| {x * 1000:.1f} | {vth:.4f} | {ang:.2f} | {Re:.0f} | {'turbulent' if Re > 4000 else ('transitional' if Re > 2300 else 'laminar')} | {s:.3f} | {f_lo * 100:.2f}% to {f_hi * 100:.2f}% | {s_lo * 100:.2f}% to {s_hi * 100:.2f}% |")
        wall_dp += f * (L_path / 4) / Dh * 0.5 * RHO * V * V
    els, _, _ = build(LAYOUTS["A-tall"], True, "shrouded", 1.0)
    kb = [e for e in els if e["name"] == "BL"][0]["k"]
    br_dp = kb * Qb * Qb
    share = wall_dp / br_dp
    P("")
    P(f"- Wall friction along 300 mm of wall: {wall_dp:.5f} Pa against the branch loss {br_dp:.4f} Pa (fins + vent), share {share * 100:.3f}% [DERIVED]. Even 8% riblet reduction on that share is {share * 8:.4f}% of the branch loss [DERIVED].")
    P("- Finding: the flow is turbulent here (Re about 18,000 to 20,000) but wall friction is a small share of the branch loss, so riblets give almost nothing on pressure; the wall angle work that matters is turning the flow (vane and wall angle that follow the swirl) so swirl becomes pressure instead of lost spin. Riblets stay on the list for the faster top exhaust throat and for dust shedding, and must follow the local helix angle if used, because straight riblets at the computed helix angles lose most of the benefit.")
    LEFT.append(f"Riblets: wall friction is {share * 100:.3f}% of the A-tall SoC branch loss, so a 4-8% riblet gain is {share * 4:.4f}% to {share * 8:.4f}% of branch loss; recheck in the top exhaust throat at full speed where Re is highest.")

    # -------------------------------------------------------------- 6 acoustics at equal cooling
    h2("6. Acoustics at the front player (1 m in front, 0.3 m above the top), each layout at the slowest speed that meets 350 W dusty")
    P(f"Rules [ASSUMED unless tagged]: fan level = dBA at 100% + 50 log10(speed) [PUBLISHED fan-law rule of thumb] + 10 log10(fans on that wall); directivity 10 log10({D_FLOOR} + {1 - D_FLOOR:.2f} cos) toward the player per vent face; 1/r spreading; minimum stable speed {R_MIN}. A raised rear riser facing forward reflects {REFL_PER_MM * 1000:.1f}% per 10 mm of rise of the top fan's sound toward the player at {R_HARD} energy. The S3 front rim (15 mm above the top vent plane) is scored as a Maekawa barrier at {F_AC:.0f} Hz [PUBLISHED IL = 10 log10(3 + 20 N)]. Speed search requires hottest branch <= 50.0 C and every part under its limit with pads.")
    P("")
    P("| Layout | Mode | Speed needed | Total flow at that speed | SPL at player, flat top vent | Loudest contributor |")
    P("|---|---|---|---|---|---|")
    AC = {}
    for nm in LAYOUTS:
        for mode in (("none",) if nm == "BASE" else ("none", "unbaffled", "shrouded")):
            for zoned in ((False, True) if nm.startswith("A-") and mode == "shrouded" else (False,)):
                r = min_speed(nm, mode, zoned)
                lab = mode + (" + zoned (cool faces at 0.6x speed)" if zoned else "")
                if r is None:
                    P(f"| {nm} | {lab} | not met at 100% | - | - | - |")
                    AC[(nm, lab)] = None
                    continue
                rc = max(R_MIN, 0.6 * r) if zoned else None
                o = evaluate(nm, True, mode, r, rc)
                tot, parts = spl(nm, o, mode, LAYOUTS[nm]["shell"], "flat top")
                loud = max(parts, key=lambda t: t[1])
                AC[(nm, lab)] = (r, o, tot, parts)
                P(f"| {nm} | {lab} | {r:.4f} | {o['Qtot'] * 1000:.3f} L/s | {tot:.2f} dBA | {loud[0]} {loud[1]:.2f} dBA |")
    P("")
    P("- The inverted front intake fan points straight at the player. Same layouts with that intake behind a lined 90 deg bend (6.0 dB insertion loss [ASSUMED]):")
    for nm in ("A-tall", "B-tall", "H-tall", "A-flat", "B-flat", "H-flat"):
        v = AC.get((nm, "shrouded"))
        if not v:
            continue
        r, o, tot, parts = v
        t2, _ = spl(nm, o, "shrouded", LAYOUTS[nm]["shell"], "flat top", front_lined=True)
        P(f"  - {nm} shrouded: {tot:.2f} dBA -> {t2:.2f} dBA [MODELED].")

    h3("6.1 Shell shape and top-vent placement (Hybrid flatter at its shrouded speed, and Hybrid taller)")
    P("| Layout | Shell | Top vent placement | SPL at player | Top fan contribution |")
    P("|---|---|---|---|---|")
    SH_AC = {}
    for nm in ("H-flat", "H-tall", "A-flat", "B-flat"):
        v = AC.get((nm, "shrouded"))
        if not v:
            continue
        r, o, _, _ = v
        for shn in SHELLS:
            if FITS[(nm, shn)] < 0:
                continue
            for opt in ("flat top", "on rear slope", "on step riser", "on tread, 45 deg rearward louvers"):
                sh = SHELLS[shn]
                if opt != "flat top" and sh["rear"][2] == sh["front"]:
                    continue
                o2 = evaluate(nm, True, "shrouded", r, None, shname=shn)
                tot, parts = spl(nm, o2, "shrouded", shn, opt)
                topc = [p_ for p_ in parts if p_[0].startswith("top")]
                SH_AC[(nm, shn, opt)] = tot
                P(f"| {nm} | {shn} | {opt} | {tot:.2f} dBA | {topc[0][1] if topc else float('nan'):.2f} dBA |")
    P("")
    P("- Reading: a slope or step riser that rises toward the back faces the front player, so vents placed on it aim exhaust and noise forward. The raised back half helps when its openings are on the rear walls and on treads with rearward louvers, and when the rear wall adds vent area facing away from the player. A front rim (S3) only blocks the top fan if it rises above the line from the top vent to the player's ear.")
    sh = SHELLS["S3 all sides raised, rear higher"]
    src = (B_CORE_Y, sh["front"])
    ear = (EAR[1], max([sh["front"]] + sh["rear"]) + EAR_UP)
    il, N, zl = maekawa(src, (-APO - 2.5, sh["front"] + sh["rim"]), ear)
    need_rim = zl - sh["front"]
    P(f"- S3 rim check [DERIVED]: line from the top vent to the ear passes {need_rim:.2f} mm above the top plane at the front edge; a 15.0 mm rim gives Fresnel N {N:.4f}, insertion loss {il:.2f} dB. The rim must exceed {need_rim:.2f} mm to start blocking.")
    LEFT.append(f"S3 front rim: 15.0 mm against {need_rim:.2f} mm needed to break line of sight from the top vent to the player's ear (gap {need_rim - 15.0:.2f} mm).")

    h3("6.2 Many small fans vs fewer large fans (same layout, same targets)")
    P("| Variant | Speed needed | SPL at player (shrouded, flat top) |")
    P("|---|---|---|")
    saved = dict(LAYOUTS)
    variants = [
        ("B-tall, 5 x 92 mm perimeter (as built)", "B-tall", {}),
        ("B-tall, 5 x 80 mm perimeter", "B-tall", {"per": [(80, 1)] * 5}),
        ("B-tall, 5 walls x 2 x 60 mm", "B-tall", {"per": [(60, 2)] * 5}),
        ("H-tall, 140 mm top + 3 x 92 mm rear (as built)", "H-tall", {}),
        ("H-tall, 120 mm top + 3 x 92 mm rear", "H-tall", {"top": 120}),
        ("H-tall, 140 mm top + 3 x 80 mm rear", "H-tall", {"per": [(80, 1)] * 3}),
        ("A-tall, 92 mm faces (as built)", "A-tall", {}),
        ("A-tall, 80 mm faces", "A-tall", {"side": 80, "front": 80}),
    ]
    for lab, base, ch in variants:
        L = dict(saved[base])
        L.update(ch)
        LAYOUTS["_v"] = L
        r = min_speed("_v", "shrouded")
        if r is None:
            P(f"| {lab} | not met at 100% | - |")
            continue
        o = evaluate("_v", True, "shrouded", r)
        tot, _ = spl("_v", o, "shrouded", L["shell"], "flat top")
        P(f"| {lab} | {r:.4f} | {tot:.2f} dBA |")
    LAYOUTS.pop("_v", None)
    P("- A 5 x 120 mm perimeter for Layout B needs a 124.00 mm wall zone; the tallest shell here gives 100.50 mm at the front-half walls, so it does not fit [DERIVED].")

    # -------------------------------------------------------------- 7 packaging
    h2("7. Packaging: internal volume, largest single PCB, fin area")
    P(f"Inner hex area {A_HEX / 100:.2f} cm2 (flat-to-flat {F_IN} mm, side {SIDE:.2f} mm) [DERIVED]. Inner height = outer - 5.0 mm [ASSUMED]. Reserved: front tech zone {FRONT_ZONE:.1f} mm deep, wall air gap {WALL_GAP:.1f} mm, Layout A core + 20.0 mm discharge gap, perimeter fan band 25.0 mm + gap on fan walls [ASSUMED].")
    P("")
    P("| Shell | Inner volume |")
    P("|---|---|")
    VOL = {}
    for shn, sh in SHELLS.items:
        VOL[shn] = shell_volume(sh)
        P(f"| {shn} | {VOL[shn]:.1f} cm3 ({VOL[shn] / VOL['S1 flat (locked 125.76 mm)'] * 100 - 100:+.2f}% vs S1) |")
    P("")
    P("| Layout (own shell) | Largest single rectangular PCB | Share of inner hex | Fan + air reserve volume | Volume left for parts | Hot fin area |")
    P("|---|---|---|---|---|---|")
    PK = {}
    for nm, L in LAYOUTS.items:
        shn = L["shell"]
        if L["kind"] == "BASE":
            rect = 0.67 * A_HEX
            reserve = (200 * 200 * 30) / 1000 + 0.0
            fin = BETA * A0_CORE * DEPTH0
            note = " (prior study share 0.67)"
        else:
            M, xs, ys = allowed_mask(L)
            rect = max_rect(M)
            zone = fit(L, shn)[1]
            if L["kind"] == "A":
                s_c, Fc = core_hex_size(L["side"])
                reserve = math.sqrt(3) / 2 * (Fc + 40) ** 2 * (L["side"] + FAN_CLR) / 1000
                fin = 2 * BETA * 0.140 * (zone - 6.0) / 1000 * 0.045
            else:
                faces = PER_FACES_B if L["kind"] == "B" else PER_FACES_H
                reserve = len(faces) * SIDE * (25.0 + WALL_GAP) * zone / 1000 + math.pi / 4 * 150 ** 2 * 35 / 1000
                fin = BETA * math.pi / 4 * (RING_OD ** 2 - RING_ID ** 2) * L["fin_h"] / 1000
            note = ""
        front = FRONT_ZONE * SIDE * (fit(L, shn)[1] if L["kind"] != "BASE" else ZONE0) / 1000
        left_v = VOL[shn] - reserve - front - (6 * SIDE * WALL_GAP * 60.0 / 1000)
        PK[nm] = (rect, left_v, fin)
        P(f"| {nm} ({shn.split(' ')[0]}) | {rect / 100:.1f} cm2{note} | {rect / A_HEX:.4f} | {reserve:.1f} cm3 | {left_v:.1f} cm3 | {fin:.4f} m2 |")
    P("- Layout A splits the board into a ring around the core (largest single board is a perimeter strip); Layouts B and Hybrid keep one center board under the hot core, which also shortens SoC-to-VRM-to-memory traces.")

    # -------------------------------------------------------------- 8 charger tray
    h2("8. Slide-out, fully detachable charger tray")
    TRAY_W, TRAY_D, TRAY_T = 100.0, 110.0, 9.0
    P(f"Tray envelope [ASSUMED]: {TRAY_W:.1f} x {TRAY_D:.1f} x {TRAY_T:.1f} mm (pad 90 x 90 x 6 mm, rails 1.5 mm, pogo dock contacts at the inner end, USB-C tether socket at the outer end). Underside hex dust filter disk {140.0:.1f} mm diameter centered under the core [ASSUMED]. Clearance target 5.0 mm [ASSUMED].")

    def tray_clear(face, cy, inset_x=0.0):
        a = math.radians(FACES[face])
        nx, ny = math.cos(a), math.sin(a)
        tx, ty = -ny, nx
        best = 1e9
        for i in range(41):
            for j in range(41):
                u = -TRAY_W / 2 + TRAY_W * i / 40 + inset_x
                v = TRAY_D * j / 40
                px = APO * nx - v * nx + u * tx
                py = APO * ny - v * ny + u * ty
                best = min(best, math.hypot(px, py - cy) - 70.0)
        return best

    P("")
    P("| Insertion face | Layout A core center (y = %.2f mm) | Layout B / Hybrid core center (y = %.2f mm) |" % (-APO + FRONT_ZONE + Fc_t / 2, B_CORE_Y))
    P("|---|---|---|")
    TR = {}
    for face in ("F", "FL", "FR", "BL", "BR", "B"):
        ca = tray_clear(face, -APO + FRONT_ZONE + Fc_t / 2)
        cb = tray_clear(face, B_CORE_Y)
        TR[face] = (ca, cb)
        P(f"| {face} | {ca:+.2f} mm | {cb:+.2f} mm |")
    P("- Negative means the tray footprint overlaps the filter disk in plan. A floor-pocket tray over the filter blocks intake; a tray in the foot gap under the filter blocks the underside air path. Pick a face with positive clearance, or move the filter.")
    best_face = max(TR, key=lambda f: TR[f][1])
    P(f"- Best insertion face for Layout B / Hybrid: {best_face} ({TR[best_face][1]:+.2f} mm) [DERIVED]. Front-face insertion overlaps by {TR['F'][1]:.2f} mm (B) and {TR['F'][0]:.2f} mm (A).")
    for face, (ca, cb) in TR.items:
        if 0 <= cb < 10.0:
            LEFT.append(f"Charger tray from {face} face clears the Layout B / Hybrid filter by only {cb:.2f} mm.")
    P("")
    P("Detached pad temperature beside the player (room 25.0 C, both faces in still air) [ASSUMED Qi transmitter efficiency 0.75, half of the loss in the pad, h = 8.0 W/m2K natural convection, PUBLISHED range 5-10 W/m2K]; Qi profiles 5 W BPP and 15 W EPP [PUBLISHED, WPC]:")
    A_pad = 2 * 0.110 * 0.100
    for Wout in (5.0, 7.5, 10.0, 15.0):
        loss = Wout / 0.75 - Wout
        Tpad = T_AMB + 0.5 * loss / (8.0 * A_pad)
        P(f"- {Wout:.1f} W out: pad loss {0.5 * loss:.4f} W, surface {Tpad:.2f} C ({'inside' if Tpad <= 38.0 else 'outside'} the 38.0 C pad target) [MODELED]; prior on-top result at 15 W was 52.26 C.")
        if 0 < Tpad - 38.0 < 5.0:
            LEFT.append(f"Detached pad at {Wout:.1f} W: {Tpad:.2f} C, {Tpad - 38.0:.2f} K over the 38.0 C target; a thin aluminum spreader plate or phone-side airflow may close it.")
    buf = 15.0 / 0.75
    P(f"- Buffer battery: one 15 W hour of charging draws {buf:.2f} Wh [DERIVED]; a thin tray cell of 3.7 V x 1.0 Ah = 3.70 Wh [ASSUMED] gives {3.70 / buf * 60:.2f} min at 15 W, so the USB-C tether is the main power path and the cell only bridges a move.")
    P("- Thermal effect on the console: the top face no longer carries the 3.0 to 6.0 mm aerogel barrier, so the full top area is open for the top exhaust fan, and the center plenum regains that 3.0 to 6.0 mm [DERIVED from prior loop].")

    # -------------------------------------------------------------- 9 verdict
    h2("9. Head-to-head summary")
    rows = []
    for nm in LAYOUTS:
        d = HR[nm]
        vx = VX.get((nm, "shrouded"))
        ac = AC.get((nm, "shrouded")) or AC.get((nm, "none"))
        rows.append((nm, d["hh"], vx[1] if vx else d["hh"], d["h55"], ac[2] if ac else float("nan"), PK[nm][0] / A_HEX, HS[(nm, 500.0, True)]["SOC"]))
    P("| Layout | Hottest-branch headroom @50 C (no overlap) | Same with shrouded vortex | Headroom @55 C | SPL at player (shrouded, slowest passing speed) | Largest PCB share | SoC at 500 W with pads |")
    P("|---|---|---|---|---|---|---|")
    for r_ in rows:
        P(f"| {r_[0]} | {r_[1]:.1f} W | {r_[2]:.1f} W | {r_[3]:.1f} W | {r_[4]:.2f} dBA | {r_[5]:.4f} | {r_[6]:.2f} C |")
    RES["rows"] = rows

    h2("Leftovers to watch (near-misses with exact gaps)")
    seen = set
    for t in LEFT:
        if t not in seen:
            P("- " + t)
            seen.add(t)

    h2("Prototype bench checks")
    for t in [
        "Measure real P-Q curves and dBA for the 60, 80, 92, 120, 140 mm candidates at 30-100% PWM; replace every [ASSUMED] fan value.",
        "Build the 3D hex core in two versions (bare overlap and shrouded with tangential vanes); measure net flow with a flow box, smoke-trace recirculation at the corners, and record tonal peaks at blade-pass harmonics.",
        "Measure dense fin stack pressure drop and h at 0.5-3 m/s for the perimeter stacks (Layout A) and the radial ring (Layout B / Hybrid).",
        "Thermocouple the SoC lid, VRM, PSU hotspot and NVMe with and without underside pads and channels at 350 W, 420 W, 500 W, clean and with 30% filter loading.",
        "Sound meter at 1 m in front at seated ear height: flat vs stepped rear vs all-sides raised shells, top vent flat vs rear tread with rearward louvers, front intake straight vs lined bend.",
        "Print riblet wall coupons at the computed spacing and helix angles; test in the top exhaust throat where Re is highest.",
        "Charger tray: slide-cycle the rails and pogo dock (10,000 cycles), check filter clearance in the chosen face, and log detached pad temperature with real phones at 5, 7.5, 10 and 15 W.",
    ]:
        P("- " + t)


CACHE = {}
RES = {}
if __name__ == "__main__":
    main
    txt = "\n".join(OUT) + "\n"
    print(txt)
