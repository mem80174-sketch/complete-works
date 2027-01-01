import sys, math, json
sys.path.insert(0, "sims")
import numpy as np
from common import *

# Sunken parabola well, absorber at focus; layers added one at a time (063 optical section).
F = 0.015; HV = 0.045; RW = 0.03; ZB = -0.03   # focal length, vertex depth, sidewall radius, sidewall base (paraboloid rim)
SL = math.tan(math.radians(15.0))               # internal reflector collar tilt
R0 = RW - 0.015 * SL                            # collar cone r(z) = R0 - SL*z, z in [-0.015, 0]
RA = R0                                         # aperture radius at z = 0 (same for every layer) = RW - 0.015*tan(15 deg)
RAB = 0.001                                     # pinpoint absorber sphere radius at the focus
FOC = np.array([0, 0, -HV + F])
RHO_MIRROR = 0.95       # [ASSUMED] specular mirror
RHO_WALL = 0.5          # [ASSUMED] bare diffuse wall
RHO_C = R_CNT           # [ASSUMED]
ABS_ABSORBER = 0.999868 # [MODELED, prior 063 diode-cone run, diamond-backed crystal trap]
NTH, NZB = 24, 12
ND = 40000

def rho_eff_dimple():
    d = json.load(open("results/sim_C_dimples.json"))["optics"]["fib|concave|0.3"]["theta_45"]["rho_eff_cnt_black_3p5e-4"]["v"]
    return d
RHO_C_DIMPLE = rho_eff_dimple()

def lambert(nrm, rng):
    helper = np.where(np.abs(nrm[:, [0]]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    u = np.cross(nrm, helper); u /= np.linalg.norm(u, axis=1, keepdims=True)
    v = np.cross(nrm, u)
    u1 = rng.random(nrm.shape[0]); u2 = rng.random(nrm.shape[0])
    r = np.sqrt(u1); a = 2 * math.pi * u2
    return r[:, None] * np.cos(a)[:, None] * u + r[:, None] * np.sin(a)[:, None] * v + np.sqrt(1 - u1)[:, None] * nrm

def quad_hit(P, D, A, B, C, zlo, zhi):
    px, py, pz = P[:, 0], P[:, 1], P[:, 2]; dx, dy, dz = D[:, 0], D[:, 1], D[:, 2]
    a = dx * dx + dy * dy - A * dz * dz
    b = px * dx + py * dy - dz * (A * pz + B / 2.0)
    c = px * px + py * py - (A * pz * pz + B * pz + C)
    n = P.shape[0]; best = np.full(n, np.inf)
    with np.errstate(divide="ignore", invalid="ignore"):
        disc = b * b - a * c
        sq = np.sqrt(np.where(disc >= 0, disc, np.nan))
        t1 = (-b - sq) / a; t2 = (-b + sq) / a
        tl = -c / (2 * b)
    lin = np.abs(a) < 1e-14
    for t in (t1, t2):
        tt = np.where(lin, tl, t)
        z = pz + tt * dz
        good = np.isfinite(tt) & (tt > 1e-10) & (z >= zlo - 1e-12) & (z <= zhi + 1e-12)
        best = np.where(good & (tt < best), tt, best)
    return best

def sphere_hit(P, D, C0, r):
    oc = P - C0; b = (oc * D).sum(1); c = (oc * oc).sum(1) - r * r
    disc = b * b - c; n = P.shape[0]; best = np.full(n, np.inf)
    with np.errstate(invalid="ignore"):
        sq = np.sqrt(np.where(disc >= 0, disc, np.nan))
    t1 = -b - sq; t2 = -b + sq
    for t in (t1, t2):
        good = np.isfinite(t) & (t > 1e-10)
        best = np.where(good & (t < best), t, best)
    return best

def make_surfaces(collar):
    S = []
    S.append(dict(name="mirror", A=0.0, B=4 * F, C=4 * F * HV, zlo=-HV, zhi=ZB))
    if collar:
        S.append(dict(name="wall", A=0.0, B=0.0, C=RW * RW, zlo=ZB, zhi=-0.015))
        S.append(dict(name="collar", A=SL * SL, B=-2 * SL * R0, C=R0 * R0, zlo=-0.015, zhi=0.0))
    else:
        S.append(dict(name="wall", A=0.0, B=0.0, C=RW * RW, zlo=ZB, zhi=0.0))
    return S

def trace(P0, D0, cfg, seed, record=False, maxb=300, wmin=1e-13):
    """cfg: collar(bool), wall_rho (scalar or per-cell array), mirror_black_r (None or radius beyond which mirror is black), absorber(bool)."""
    rng = np.random.default_rng(seed)
    S = make_surfaces(cfg["collar"])
    n = P0.shape[0]
    P = P0.copy(); D = D0.copy(); W = np.ones(n); ID = np.arange(n)
    out = dict(escape=0.0, absorber=0.0, wall_abs=0.0, mirror_abs=0.0, sph_back=0.0)
    paths = []
    wr = cfg["wall_rho"]
    for it in range(maxb):
        if ID.size == 0: break
        m = ID.size
        ts = [quad_hit(P, D, s["A"], s["B"], s["C"], s["zlo"], s["zhi"]) for s in S]
        tsph = sphere_hit(P, D, FOC, RAB) if cfg["absorber"] else np.full(m, np.inf)
        T = np.stack(ts + [tsph], 1); k = np.argmin(T, 1); t = T[np.arange(m), k]
        none = ~np.isfinite(t)
        out["escape"] += float(W[none].sum())    # ray leaves through the top aperture (or exits upward)
        h = ~none
        idx = np.where(h)[0]
        if idx.size == 0: break
        q = P[idx] + D[idx] * t[idx][:, None]; kk = k[idx]; w = W[idx]; dd = D[idx]
        newW = w.copy(); newD = np.zeros((idx.size, 3)); newP = q.copy()
        alive = np.ones(idx.size, dtype=bool)
        # sphere absorber
        isph = kk == len(S)
        if isph.any():
            out["absorber"] += float((w[isph] * ABS_ABSORBER).sum())
            nrm = (q[isph] - FOC); nrm /= np.linalg.norm(nrm, axis=1, keepdims=True)
            newW[isph] = w[isph] * (1 - ABS_ABSORBER); newD[isph] = lambert(nrm, rng)
        for si, s in enumerate(S):
            sel = kk == si
            if not sel.any(): continue
            x, y, z = q[sel, 0], q[sel, 1], q[sel, 2]
            g = np.stack([2 * x, 2 * y, -(2 * s["A"] * z + s["B"])], 1)
            g /= np.linalg.norm(g, axis=1, keepdims=True)
            flip = (g * dd[sel]).sum(1) > 0
            g[flip] *= -1
            if s["name"] in ("mirror", "collar"):
                rho = np.full(sel.sum(), RHO_MIRROR)
                if s["name"] == "mirror" and cfg.get("mirror_black_r") is not None:
                    rho = np.where(np.hypot(x, y) > cfg["mirror_black_r"], RHO_C, RHO_MIRROR)
                if s["name"] == "mirror" and cfg.get("mirror_black_r") is not None:
                    blk = np.hypot(x, y) > cfg["mirror_black_r"]
                    spec = dd[sel] - 2 * (dd[sel] * g).sum(1)[:, None] * g
                    dif = lambert(g, rng)
                    nd = np.where(blk[:, None], dif, spec)
                else:
                    nd = dd[sel] - 2 * (dd[sel] * g).sum(1)[:, None] * g
                out["mirror_abs"] += float((w[sel] * (1 - rho)).sum())
                newW[sel] = w[sel] * rho; newD[sel] = nd
            else:
                if isinstance(wr, np.ndarray):
                    th = np.arctan2(y, x) % (2 * math.pi)
                    ci = np.minimum((th / (2 * math.pi) * NTH).astype(int), NTH - 1) * NZB + np.minimum(((z - ZB) / (-ZB) * NZB).astype(int), NZB - 1)
                    rho = wr[np.clip(ci, 0, NTH * NZB - 1)]
                    if record: paths.append((ID[idx][sel].copy(), ci.copy()))
                else:
                    rho = np.full(sel.sum(), wr)
                out["wall_abs"] += float((w[sel] * (1 - rho)).sum())
                newW[sel] = w[sel] * rho; newD[sel] = lambert(g, rng)
            newP[sel] = q[sel] + g * 1e-9
        keep = newW > wmin
        out["wall_abs"] += float(newW[~keep].sum())  # truncated tail counted as absorbed (negligible, below wmin per ray)
        P = newP[keep]; D = newD[keep]; W = newW[keep]; ID = ID[idx][keep]
    return out, paths

def stray_launch(n, seed, thmax=80.0):
    rng = np.random.default_rng(seed)
    r = RA * np.sqrt(rng.random(n)); ph = 2 * math.pi * rng.random(n)
    s2 = rng.random(n) * math.sin(math.radians(thmax)) ** 2; st = np.sqrt(s2); ct = np.sqrt(1 - s2); az = 2 * math.pi * rng.random(n)
    return np.stack([r * np.cos(ph), r * np.sin(ph), np.zeros(n)], 1), np.stack([-st * np.cos(az), -st * np.sin(az), -ct], 1)
def beam_launch(n, seed, div_deg, tilt_deg):
    rng = np.random.default_rng(seed)
    r = RA * np.sqrt(rng.random(n)); ph = 2 * math.pi * rng.random(n)
    # direction: tilt about x axis plus uniform cone of half-angle div
    s2 = rng.random(n) * math.sin(math.radians(div_deg)) ** 2; st = np.sqrt(s2); ct = np.sqrt(1 - s2); az = 2 * math.pi * rng.random(n)
    d = np.stack([st * np.cos(az), st * np.sin(az), -ct], 1)
    tt = math.radians(tilt_deg); c, s = math.cos(tt), math.sin(tt)
    dx = d[:, 0]; dz = d[:, 2]
    d2 = np.stack([dx * c + dz * (-s) * -1 * 0 + (-dz) * s * -1 * 0, d[:, 1], dz], 1)
    # rotate about y: x' = x cos + z sin, z' = -x sin + z cos
    d2 = np.stack([d[:, 0] * c + d[:, 2] * s, d[:, 1], -d[:, 0] * s + d[:, 2] * c], 1)
    return np.stack([r * np.cos(ph), r * np.sin(ph), np.zeros(n)], 1), d2

THMAX = 80.0
FWD_DIODE = 0.891251   # [MODELED, prior 063 diode run] single-stage 0.5 dB insertion loss
REV_DIODE_DB = 38.0    # [ASSUMED] single stage isolation
EDGE_LEAK = 1e-6       # [ASSUMED]
THETA_ACC = 2.0        # [ASSUMED] diode acceptance half-angle, deg
N_FUSED = 1.45
FRES = ((N_FUSED - 1) / (N_FUSED + 1)) ** 2
AR_RES = 5e-4          # [ASSUMED] AR coat residual per surface

# hotspot pilot for the well: Fibonacci-lattice stray launch on the bare-wall well, score cells by returned weight
def pilot_mask(frac):
    pos, d = stray_launch(8192, 11)
    out, paths = trace(pos, d, dict(collar=False, wall_rho=RHO_WALL, mirror_black_r=None, absorber=True), 12, record=True)
    sc = np.zeros(NTH * NZB)
    for ids, ci in paths:
        np.add.at(sc, ci, 1.0)
    # attribute by count of bounces (leak ~ hit density); area equal per cell except none
    order = np.argsort(-sc, kind="stable")
    mask = np.zeros(NTH * NZB, dtype=bool); mask[order[:int(round(frac * NTH * NZB))]] = True
    return mask

LAYERS = [
    ("L0_mirror_well_bare_walls", dict(collar=False, wall_rho=RHO_WALL, mirror_black_r=None, absorber=True), False),
    ("L1_plus_ultra_black_walls_100pct", dict(collar=False, wall_rho=RHO_C, mirror_black_r=None, absorber=True), False),
    ("L1h_hotspot_pattern_25pct_walls", dict(collar=False, wall_rho=np.where(pilot_mask(0.25), RHO_C, RHO_WALL), mirror_black_r=None, absorber=True), False),
    ("L2_plus_concave_dimples_on_black_walls", dict(collar=False, wall_rho=RHO_C_DIMPLE, mirror_black_r=None, absorber=True), False),
    ("L3_plus_internal_reflector_collar", dict(collar=True, wall_rho=RHO_C_DIMPLE, mirror_black_r=None, absorber=True), False),
    ("L4_plus_black_outer_mirror_ring", dict(collar=True, wall_rho=RHO_C_DIMPLE, mirror_black_r=0.018, absorber=True), False),
    ("L5_plus_diode_window", dict(collar=True, wall_rho=RHO_C_DIMPLE, mirror_black_r=0.018, absorber=True), True),
]
res = dict(setup=dict(focal_m=V(F, "ASSUMED"), vertex_depth_m=V(HV, "ASSUMED"), sidewall_radius_m=V(RW, "ASSUMED"), aperture_radius_m=V(RA, "DERIVED"),
    absorber_radius_m=V(RAB, "ASSUMED"), mirror_rho=V(RHO_MIRROR, "ASSUMED"), wall_bare_rho=V(RHO_WALL, "ASSUMED"), wall_cnt_rho=V(RHO_C, "ASSUMED"),
    dimpled_cnt_rho_eff=V(RHO_C_DIMPLE, "MODELED"), absorber_absorptance=V(ABS_ABSORBER, "MODELED"),
    collar_tilt_deg=V(15.0, "ASSUMED"), diode_accept_half_angle_deg=V(THETA_ACC, "ASSUMED"), fresnel_uncoated_fused_silica=V(FRES, "DERIVED"),
    ar_residual_per_surface=V(AR_RES, "ASSUMED"), rays=V(ND, "ASSUMED")), layers={})
etendue = dict(max_half_angle_full_capture_deg=V(math.degrees(math.asin(2 * RAB / RA)), "DERIVED"),
    max_stray_capture_fraction=V(4 * RAB ** 2 / (RA ** 2 * math.sin(math.radians(THMAX)) ** 2), "DERIVED"),
    diode_accepted_stray_fraction=V(math.sin(math.radians(THETA_ACC)) ** 2 / math.sin(math.radians(THMAX)) ** 2, "DERIVED"),
    window_two_surface_fresnel_loss_uncoated=V(1 - (1 - FRES) ** 2, "DERIVED"), window_two_surface_loss_ar=V(1 - (1 - AR_RES) ** 2, "DERIVED"))
res["etendue"] = etendue
seed = 100
for name, cfg, diode in LAYERS:
    rec = {}
    pos, d = stray_launch(ND, 1000 + seed)
    o, _ = trace(pos, d, cfg, 2000 + seed)
    tot = o["escape"] + o["absorber"] + o["wall_abs"] + o["mirror_abs"]
    stray_return = o["escape"] / ND
    rec["stray"] = dict(return_fraction=V(stray_return, "MODELED"), absorber_fraction=V(o["absorber"] / ND, "MODELED"),
        wall_absorbed=V(o["wall_abs"] / ND, "MODELED"), mirror_absorbed=V(o["mirror_abs"] / ND, "MODELED"), energy_residual=V(tot / ND - 1.0, "DERIVED"))
    if diode:
        T_acc = etendue["diode_accepted_stray_fraction"]["v"]
        face = RHO_C   # blackened isolator housing face [ASSUMED same coat]
        rev = 10 ** (-REV_DIODE_DB / 10.0)
        r_in = T_acc["v"] if isinstance(T_acc, dict) else T_acc
        rec["stray"]["return_fraction_with_diode"] = V(face * (1 - r_in) + r_in * (stray_return * rev + EDGE_LEAK), "MODELED")
        rec["stray"]["without_diode_return"] = V(stray_return, "MODELED")
    # directional pinpoint beam
    for div in (0.1, 0.5, 2.0):
        pos, d = beam_launch(ND, 3000 + seed, div, 0.0)
        o, _ = trace(pos, d, cfg, 4000 + seed)
        a = o["absorber"] / ND
        if diode: a = a * FWD_DIODE * (1 - AR_RES) ** 2
        rec["beam_div_%g" % div] = dict(absorber_fraction=V(a, "MODELED"), return_fraction=V(o["escape"] / ND, "MODELED"))
    for tilt in (0.5, 1.0, 2.0, 4.0, 8.0):
        pos, d = beam_launch(ND, 5000 + seed, 0.1, tilt)
        o, _ = trace(pos, d, cfg, 6000 + seed)
        a = o["absorber"] / ND
        if diode: a = a * FWD_DIODE * (1 - AR_RES) ** 2
        rec["beam_tilt_%g" % tilt] = dict(absorber_fraction=V(a, "MODELED"), return_fraction=V(o["escape"] / ND, "MODELED"))
    res["layers"][name] = rec
    seed += 1
dump(res, "results/sim_B_well.json")
print("done B")
