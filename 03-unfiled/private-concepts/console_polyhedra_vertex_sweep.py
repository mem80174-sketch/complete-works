#!/usr/bin/env python3
"""Console chassis 3D polyhedra and vertex push/pull geometry sweep (owner notes, 2026-12-12).
Ordinary commercial (C-tier) hardware only. First-pass voxel screens, not CFD, not prototype data.
Tags: [PUBLISHED] [MODELED] [DERIVED] [ASSUMED]. No claim text.
"""
import time
import numpy as np
from scipy.spatial import ConvexHull
from scipy.ndimage import gaussian_filter, uniform_filter
from scipy.optimize import brentq

T0 = time.time()
# ---------------- constants ----------------
H = 6.0                      # voxel edge, mm [ASSUMED screen resolution]
V_TARGET = 3 * 3**0.5 / 2 * 160.0**2 * 120.0   # mm3, baseline hex 320 mm across corners x 120 mm [DERIVED]
SHELF = 150.0                # mm shelf height limit from prior run [ASSUMED]
RHO, CP = 1.184, 1007.0      # air at 25 C [PUBLISHED]
T_AMB = 25.0                 # [ASSUMED]
T_BASE_350 = 47.59           # prior baseline exhaust at 350 W, 200 mm fan, 20 Pa core, 30% dust [MODELED prior run]
DP_CORE = 20.0               # dense radiator at baseline flow, Pa [ASSUMED]
CLOG = 0.30                  # dust clogging of mesh open area [ASSUMED]
CART_W, CART_H = 90.0, 60.0  # standard pop-out cartridge, mm [ASSUMED]
CART_A = CART_W * CART_H
OPEN = 0.50                  # nylon mesh/louver open fraction [ASSUMED]
CD, K_LOUVER = 0.60, 2.5     # discharge coefficient, louver loss [ASSUMED]
P_MAX, Q_MAX = 35.0, 0.060   # 200 mm fan curve, Pa and m3/s [ASSUMED]
LW_FULL = 48.0               # 200 mm fan sound power at full speed, dBA [ASSUMED]
RIB_WALL_SHARE, RIB_GAIN = 0.02740, 0.06   # wall friction share [MODELED prior], riblet gain mid of 4-8% [PUBLISHED]
U_PLAYER = np.array([0.0, -1.0, 0.30]) / np.linalg.norm([0.0, -1.0, 0.30])  # front player, seated ear above desk [ASSUMED]
FAN_R, FAN_T = 105.0, 30.0   # 200 mm fan + round shroud ring radius and thickness, mm [ASSUMED]
FILTER_R, TRAY_WD = 70.0, (100.0, 110.0)   # underside filter radius, tray width x depth [ASSUMED prior]
WEIGHTS = dict(thermal=0.30, acoustic=0.20, packaging=0.20, cartridge=0.15, tooling=0.15)

# ---------------- unit shapes ----------------
PHI = (1 + 5**0.5) / 2

def cyc(v):
    a, b, c = v
    return [(a, b, c), (b, c, a), (c, a, b)]

def signs(v):
    out = set()
    for sx in (1, -1):
        for sy in (1, -1):
            for sz in (1, -1):
                out.add((v[0] * sx, v[1] * sy, v[2] * sz))
    return list(out)

def rot_a_to_b(a, b):
    a, b = a / np.linalg.norm(a), b / np.linalg.norm(b)
    v, c = np.cross(a, b), float(np.dot(a, b))
    if np.linalg.norm(v) < 1e-12:
        return np.eye(3) if c > 0 else np.diag([1.0, -1.0, -1.0])
    k = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return np.eye(3) + k + k @ k * (1.0 / (1.0 + c))

def rz(deg):
    t = np.radians(deg)
    return np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])

def normalize_verts(V):
    V = np.asarray(V, float)
    V = V - [0, 0, V[:, 2].min()]
    r = np.hypot(V[:, 0], V[:, 1]).max()
    return V / r

def rest_on_face(V):
    V = np.asarray(V, float)
    hull = ConvexHull(V)
    V = V @ rot_a_to_b(hull.equations[0][:3], np.array([0, 0, -1.0])).T
    eq = ConvexHull(V).equations
    side = eq[np.abs(eq[:, 2]) < 0.9]
    n = side[np.argmax(np.hypot(side[:, 0], side[:, 1]))][:3]
    V = V @ rz(-90.0 - np.degrees(np.arctan2(n[1], n[0]))).T
    return normalize_verts(V)

def hull_occ(V, zmin=None, zmax=None):
    eq = ConvexHull(V).equations
    def f(P):
        m = np.all(P @ eq[:, :3].T + eq[:, 3] <= 1e-9, axis=1)
        if zmin is not None:
            m &= P[:, 2] >= zmin
        if zmax is not None:
            m &= P[:, 2] <= zmax
        return m
    return f

def hexv(R, z, sx=1.0):
    return [(R * np.cos(np.radians(a)) * sx, R * np.sin(np.radians(a)), z) for a in range(0, 360, 60)]

def build_shapes():
    S = {}
    S["hex prism (baseline)"] = (hull_occ(normalize_verts(hexv(1, 0) + hexv(1, 0.75)))), dict(nonconvex=False)
    S["elongated hex prism"] = (hull_occ(normalize_verts(hexv(1, 0, 1.4) + hexv(1, 0.75, 1.4)))), dict(nonconvex=False)
    S["hex cupola / truncated hex pyramid"] = (hull_occ(normalize_verts(hexv(1, 0) + hexv(0.6, 0.75)))), dict(nonconvex=False)
    to = []
    for p in [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]:
        to += signs(p)
    S["truncated octahedron (tetradecahedron)"] = (hull_occ(normalize_verts(np.array(sorted(set(to)), float)))), dict(nonconvex=False)
    octa = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    S["octahedron (on face)"] = (hull_occ(rest_on_face(octa))), dict(nonconvex=False)
    dod = signs((1, 1, 1))
    for v in cyc((0, 1 / PHI, PHI)):
        dod += signs(v)
    S["dodecahedron (on face)"] = (hull_occ(rest_on_face(sorted(set(dod))))), dict(nonconvex=False)
    ico = []
    for v in cyc((0, 1, PHI)):
        ico += signs(v)
    S["icosahedron (on face)"] = (hull_occ(rest_on_face(sorted(set(ico))))), dict(nonconvex=False)
    S["cube (control)"] = (hull_occ(normalize_verts(signs((1, 1, 1))))), dict(nonconvex=False)
    S["cuboid (control)"] = (hull_occ(normalize_verts(signs((1.25, 1.0, 0.5))))), dict(nonconvex=False)
    t1 = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)], float)
    a1, a2 = hull_occ(t1), hull_occ(-t1)
    rs = np.hypot(1, 1)
    def stella(P):
        Q = P * [rs, rs, rs] - [0, 0, 0.6]
        return (a1(Q) | a2(Q)) & (Q[:, 2] >= -0.6)
    S["double tetrahedron / notched (stella, flat base)"] = stella, dict(nonconvex=True, scatter=True)
    oc = hull_occ(np.array(octa, float))
    pockets = []
    for n in [(1, 1, 1), (-1, -1, 1), (1, -1, -1), (-1, 1, -1)]:
        n = np.array(n, float)
        tri = np.array([[n[0], 0, 0], [0, n[1], 0], [0, 0, n[2]]])
        cen = tri.mean(0)
        pk = np.vstack([cen + 0.75 * (tri - cen), 0.35 * n / np.linalg.norm(n)])
        pockets.append(hull_occ(pk + 0.02 * n))   # tiny outward shift so pocket mouth opens
    Rq = rz(45.0)
    def pocket_shell(P):
        Q = (P - [0, 0, 0.6]) @ Rq.T
        m = oc(Q) & (np.abs(Q[:, 2]) <= 0.6)
        for pk in pockets:
            m &= ~pk(Q)
        return m
    S["tetrahemihexahedron-style recessed pocket shell"] = pocket_shell, dict(nonconvex=True, scatter=True)
    return S

# ---------------- vertex push/pull morphs ----------------
EDGE_TH = np.radians(np.arange(30, 360, 60))

def hexnorm(x, y):
    return np.max(np.stack([x * np.cos(t) + y * np.sin(t) for t in EDGE_TH]), axis=0) / np.cos(np.radians(30))

def morph(base, kind, a, Hu):
    def f(P):
        x, y, z = P[:, 0], P[:, 1], P[:, 2]
        rn = np.clip(hexnorm(x, y), 0, 1)
        th = np.arctan2(y, x)
        if kind == "center-raised":
            m = 1 + a * (1 - rn)
        elif kind == "sides-raised":
            m = 1 + a * (rn - 0.5)
        elif kind == "rear-amphitheater":
            m = 1 + a * np.clip(np.ceil(y * 3) / 3, 0, 1)      # 3 stepped treads over rear half
        elif kind == "wavy rim":
            m = 1 + a * 0.5 * rn * np.cos(3 * th)              # alternating vertex lift/drop
        else:
            m = np.ones_like(x)
        k = np.ones_like(x)
        if kind == "notched pocket":                           # pull rear and side edge vertices inward (front stays solid)
            ang = np.degrees(th) % 360
            for v in (0, 60, 120, 180):
                d = np.abs((ang - v + 180) % 360 - 180)
                k += 0.8 * a * np.clip(1 - d / 15.0, 0, 1) * np.clip((z / Hu - 0.25) / 0.25, 0, 1)
        return base(np.column_stack([x * k, y * k, z / m]))
    return f

# ---------------- voxel evaluation ----------------
def unit_stats(f):
    g = np.linspace(-1.5, 1.5, 51)
    zg = np.linspace(0.0, 2.6, 56)
    X, Y, Z = np.meshgrid(g, g, zg, indexing="ij")
    m = f(np.column_stack([X.ravel(), Y.ravel(), Z.ravel()])).reshape(X.shape)
    dv = (g[1] - g[0]) ** 2 * (zg[1] - zg[0])
    return m.sum() * dv, Z[m].max() + (zg[1] - zg[0]) / 2, np.hypot(X[m], Y[m]).max()

def fib_dirs(n=400):
    i = np.arange(n) + 0.5
    z = 1 - 2 * i / n
    r = np.sqrt(1 - z * z)
    t = np.pi * (1 + 5**0.5) * i
    return np.column_stack([r * np.cos(t), r * np.sin(t), z])
DIRS = fib_dirs()

def patches(nrm, w):
    idx = np.concatenate([np.argmax(nrm[i:i + 20000] @ DIRS.T, axis=1) for i in range(0, len(nrm), 20000)])
    binA = np.bincount(idx, weights=w, minlength=len(DIRS))
    lab = -np.ones(len(DIRS), int)
    out, total = [], w.sum()
    for b in np.argsort(-binA):
        if lab[b] >= 0 or binA[b] < 0.004 * total:
            continue
        near = (DIRS @ DIRS[b] > np.cos(np.radians(12))) & (lab < 0)
        lab[near] = len(out)
        out.append(b)
    el = lab[idx]
    res = []
    for k in range(len(out)):
        sel = el == k
        A = w[sel].sum()
        n = (nrm[sel] * w[sel, None]).sum(0)
        res.append(dict(area=A, n=n / np.linalg.norm(n), sel=sel))
    return res, el

def evaluate(name, f, meta):
    Vu, Hu, Ru = unit_stats(f)
    s0 = (V_TARGET / Vu) ** (1 / 3)
    native_h = s0 * Hu
    sxy = sz = s0
    if s0 * Hu > SHELF:
        sz = SHELF / Hu
        sxy = (V_TARGET / (Vu * sz)) ** 0.5
    xs = np.arange(-Ru * sxy - 2 * H, Ru * sxy + 2 * H, H) + H / 2
    zs = np.arange(0, Hu * sz + 2 * H, H) + H / 2
    X, Y, Z = np.meshgrid(xs, xs, zs, indexing="ij")
    occ = f(np.column_stack([X.ravel() / sxy, Y.ravel() / sxy, Z.ravel() / sz])).reshape(X.shape)
    vol = occ.sum() * H**3
    zc = np.where(occ.any((0, 1)))[0]
    height = (zc.max() + 1) * H
    fp = occ.any(2)
    width_x = np.ptp(X[:, :, 0][fp]) + H
    depth_y = np.ptp(Y[:, :, 0][fp]) + H
    # surface elements from smoothed indicator (coarea)
    phi = gaussian_filter(occ.astype(np.float32), 1.0)
    gx, gy, gz = np.gradient(phi, H)
    mag = np.sqrt(gx * gx + gy * gy + gz * gz)
    sm = mag > 1e-4
    w = mag[sm] * H**3
    nrm = -np.column_stack([gx[sm], gy[sm], gz[sm]]) / mag[sm][:, None]
    pos = np.column_stack([X[sm], Y[sm], Z[sm]])
    area = w.sum()
    pts, el = patches(nrm, w)
    panels = sum(p["area"] > 0.02 * area for p in pts)
    # exhaust-eligible planar patches with cartridge slots (front solid, bottom is intake/filter)
    ncart, elig_sel, sizes = 0, np.zeros(len(w), bool), []
    for p in pts:
        n, zbar = p["n"], (pos[p["sel"], 2] * w[p["sel"]]).sum() / p["area"]
        if -n[1] > 0.6 or n[2] < -0.3 or zbar < 15.0:
            continue
        k = int(min(np.floor(p["area"] / (1.5 * CART_A)), 4))
        if k >= 1:
            ncart += k
            elig_sel |= p["sel"]
            sizes.append(round(np.log(p["area"]) / np.log(1.10)))
    distinct = len(set(sizes))
    a_open = ncart * CART_A * OPEN * 1e-6
    zex = (pos[elig_sel, 2] * w[elig_sel]).sum() / max(w[elig_sel].sum(), 1e-9)
    # line of sight from vent elements to the front player (recess / notch shielding)
    P0 = pos[elig_sel] + nrm[elig_sel] * 9.0
    hit = np.zeros(len(P0), bool)
    for k in range(1, 50):
        Q = P0 + U_PLAYER * (6.0 * k)
        ix = np.floor((Q - [xs[0] - H / 2, xs[0] - H / 2, 0]) / H).astype(int)
        inb = (ix >= 0).all(1) & (ix[:, 0] < len(xs)) & (ix[:, 1] < len(xs)) & (ix[:, 2] < len(zs))
        hit[inb] |= occ[ix[inb, 0], ix[inb, 1], ix[inb, 2]]
    c = nrm[elig_sel] @ U_PLAYER
    g = ((1 + c) / 2) ** 2 * np.where(hit, 0.1, 1.0)            # 10 dB barrier when line of sight blocked [ASSUMED]
    D = (w[elig_sel] * g).sum() / max(w[elig_sel].sum(), 1e-9) / (1 / 3) if ncart else 1.0
    shielded = (w[elig_sel] * hit).sum() / max(w[elig_sel].sum(), 1e-9)
    # packaging: opening with a 45 mm box removes acute unusable corners
    er = uniform_filter(occ.astype(np.float32), 7) > 0.999
    usable = ((uniform_filter(er.astype(np.float32), 7) > 1e-6) & occ).sum() * H**3 / vol
    # 200 mm fan + round shroud: best centered radius over a 30 mm layer stack
    rr = np.hypot(X[:, :, 0], Y[:, :, 0])
    nz = int(np.ceil(FAN_T / H))
    fan_r = 0.0
    for k in range(0, len(zs) - nz):
        lay = occ[:, :, k:k + nz].all(2)
        out = rr[~lay]
        fan_r = max(fan_r, out.min() - H / 2 if out.size else 1e9)
    # underside: filter circle and slide-out tray side by side inside base slab
    base = occ[:, :, :int(np.ceil(20.0 / H))].all(2)
    tray_fit, best_gap = False, -1e9
    Xb, Yb = X[:, :, 0], Y[:, :, 0]
    for yf in np.arange(0, 160, 5.0):
        cf = np.hypot(Xb, Yb - yf) <= FILTER_R
        if not base[cf].all():
            continue
        for yt in np.arange(yf - FILTER_R - TRAY_WD[1] / 2, -200, -5.0):
            ct = (np.abs(Xb) <= TRAY_WD[0] / 2) & (Yb <= yt + TRAY_WD[1] / 2) & (Yb >= yt - TRAY_WD[1] / 2)
            if base[ct].all():
                gap = (yf - FILTER_R) - (yt + TRAY_WD[1] / 2)
                tray_fit, best_gap = True, max(best_gap, gap)
    # stability: tip angle about weakest base edge
    b0 = occ[:, :, 0]
    zcom = Z[occ].mean()
    cx, cy = X[occ].mean(), Y[occ].mean()
    d_out = np.hypot(Xb[~b0] - cx, Yb[~b0] - cy).min() - H / 2
    tip = np.degrees(np.arctan2(d_out, zcom))
    # nonconvexity / undercut
    shell_v = occ & ~(uniform_filter(occ.astype(np.float32), 3) > 0.999)
    hv = ConvexHull(np.column_stack([X[shell_v], Y[shell_v], Z[shell_v]])).volume
    convexity = vol / hv
    nonconvex = meta.get("nonconvex", False) or convexity < 0.97
    return dict(name=name, native_h=native_h, vol=vol, height=height, wx=width_x, dy=depth_y, squash=sz / sxy, area=area, panels=panels,
                ncart=ncart, distinct=distinct, a_open=a_open, zex=zex, D=D, shielded=shielded, usable=usable,
                fan_margin=fan_r - FAN_R, tray_fit=tray_fit, tray_gap=best_gap, tip=tip, convexity=convexity,
                nonconvex=nonconvex, scatter=meta.get("scatter", False), cost=panels + 2 * distinct + 6 * nonconvex)

# ---------------- thermal + acoustic network ----------------
def vent_dp(Q, a_open):
    v = Q / (CD * a_open * (1 - CLOG))
    return (1 + K_LOUVER) * 0.5 * RHO * v * v

def chimney(Q, zex, P=350.0):
    dT = P / (RHO * CP * Q)
    return RHO * 9.81 * (zex * 1e-3) * dT / (T_AMB + 273.15)

def sys_dp(Q, r, K):
    rib = 1 - RIB_WALL_SHARE * RIB_GAIN
    return (DP_CORE * (Q / Q_BASE) ** 2 + K * Q * Q) * rib + vent_dp(Q, r["a_open"]) - chimney(Q, r["zex"])

def thermal(r, K):
    Q = brentq(lambda q: P_MAX * (1 - (q / Q_MAX) ** 2) - sys_dp(q, r, K), 1e-4, Q_MAX)
    q_need = 350.0 / (RHO * CP * (50.0 - T_AMB))
    s = np.sqrt(q_need**2 / Q_MAX**2 + sys_dp(q_need, r, K) / P_MAX)
    v = q_need / (r["a_open"] * (1 - CLOG))
    lw = 10 * np.log10(10 ** ((LW_FULL + 50 * np.log10(s)) / 10) + 10 ** ((10 + 60 * np.log10(max(v, 0.1))) / 10))
    spl = lw - 11.0 + 10 * np.log10(max(r["D"], 1e-3)) - (1.0 if r["scatter"] else 0.0)
    r.update(Q=Q, t350=T_AMB + 350 / (RHO * CP * Q), t420=T_AMB + 420 / (RHO * CP * Q),
             w50=RHO * CP * Q * 25.0, w55=RHO * CP * Q * 30.0, speed=s, spl=spl,
             rib_pa=(DP_CORE + K * Q_BASE**2) * RIB_WALL_SHARE * RIB_GAIN, chim=chimney(Q, r["zex"]))
    return r

def norm(v, inv=False):
    v = np.asarray(v, float)
    n = (v - v.min()) / max(np.ptp(v), 1e-12)
    return 1 - n if inv else n

def score(rows):
    th = norm([r["w50"] for r in rows])
    ac = norm([r["spl"] for r in rows], inv=True)
    pk = norm([r["usable"] * (1 if r["fan_margin"] >= 0 else 0.7) * (1 if r["tray_fit"] else 0.85) for r in rows])
    ca = 0.6 * norm([r["ncart"] for r in rows]) + 0.4 * norm([r["distinct"] for r in rows], inv=True)
    to = 0.6 * norm([r["cost"] for r in rows], inv=True) + 0.4 * norm([r["tip"] for r in rows])
    for i, r in enumerate(rows):
        r["score"] = 100 * (WEIGHTS["thermal"] * th[i] + WEIGHTS["acoustic"] * ac[i] + WEIGHTS["packaging"] * pk[i]
                            + WEIGHTS["cartridge"] * ca[i] + WEIGHTS["tooling"] * to[i])
    return sorted(rows, key=lambda r: -r["score"])

HDR = "%-66s %6s %5s %4s %4s %3s %8s %8s %8s %7s %6s %7s %8s %5s %5s %6s"
def row(r):
    return HDR % (r["name"][:66], "%.1f" % r["score"], "%.0f" % r["height"], "%.0f" % r["wx"], "%.0f" % r["dy"],
                  r["ncart"], "%.2f" % r["w50"], "%.2f" % r[""], "%.2f" % r[""], "%.2f" % r["spl"],
                  "%.3f" % r["usable"], "%.1f" % r["fan_margin"], ("y+%.0f" % r["tray_gap"]) if r["tray_fit"] else "n",
                  r["panels"], r["distinct"], "%.1f" % r["tip"])

if __name__ == "__main__":
    shapes = build_shapes()
    base_rows = [evaluate(n, f, m) for n, (f, m) in shapes.items()]
    # calibrate the rest-of-system loss so the baseline hex prism matches the prior 47.59 C at 350 W
    b = base_rows[0]
    Q_BASE = 350.0 / (RHO * CP * (T_BASE_350 - T_AMB))
    K_REST = (P_MAX * (1 - (Q_BASE / Q_MAX) ** 2) - DP_CORE - vent_dp(Q_BASE, b["a_open"]) + chimney(Q_BASE, b["zex"])) / Q_BASE**2
    print("Console polyhedra + vertex push/pull sweep, 2026-12-12 (C-tier commercial hardware only)")
    print("Target volume %.1f L [DERIVED], shelf %.1f mm [ASSUMED], voxel %.1f mm, calibration flow %.3f L/s [DERIVED], K_rest %.1f Pa/(m3/s)^2" % (V_TARGET / 1e6, SHELF, H, Q_BASE * 1e3, K_REST))
    base_rows = score([thermal(r, K_REST) for r in base_rows])
    cols = ("shape", "score", "H", "W", "D", "nc", "W@50C", "T@350", "T@420", "dBA1m", "usable", "fanmm", "tray", "pan", "dis", "tip")
    print("\n== Stage 1: base polyhedra (all [MODELED]; dims mm) ==")
    print(HDR % cols)
    for r in base_rows:
        print(row(r))
    for r in base_rows:
        print("  %-55s native H %.1f mm, squash %.3f, vol %.2f L, convexity %.4f, shielded vent %.4f, vent open %.0f cm2, chimney %.4f Pa, fan speed %.4f" % (
            r["name"][:55], r["native_h"], r["squash"], r["vol"] / 1e6, r["convexity"], r["shielded"], r["a_open"] * 1e4, r["chim"], r["speed"]))
    tops = [r["name"] for r in base_rows if not r["name"].startswith(("hex prism", "cube", "cuboid"))][:2]
    targets = ["hex prism (baseline)"] + tops
    mrows = []
    for t in targets:
        f, m = shapes[t]
        Hu = unit_stats(f)[1]
        for kind in ("center-raised", "sides-raised", "rear-amphitheater", "wavy rim", "notched pocket"):
            for a in (0.15, 0.30):
                meta = dict(m)
                meta["scatter"] = meta.get("scatter", False) or kind in ("wavy rim", "notched pocket")
                meta["nonconvex"] = meta.get("nonconvex", False) or kind in ("sides-raised", "notched pocket", "rear-amphitheater")
                mrows.append(thermal(evaluate("%s | %s a=%.2f" % (t.split(" (")[0], kind, a), morph(f, kind, a, Hu), meta), K_REST))
    allrows = score(base_rows + mrows)
    print("\n== Stage 2: vertex push/pull morphs on %s (scored jointly with stage 1) ==" % ", ".join(targets))
    print(HDR % cols)
    for r in allrows:
        print(row(r))
    print("\n== Morph family averages (score, W@50C, dBA, usable) [MODELED] ==")
    for kind in ("center-raised", "sides-raised", "rear-amphitheater", "wavy rim", "notched pocket"):
        g = [r for r in allrows if kind in r["name"]]
        print("  %-18s score %.2f  W50 %.2f  dBA %.2f  usable %.4f  best: %s (%.2f)" % (
            kind, np.mean([r["score"] for r in g]), np.mean([r["w50"] for r in g]), np.mean([r["spl"] for r in g]),
            np.mean([r["usable"] for r in g]), max(g, key=lambda r: r["score"])["name"], max(r["score"] for r in g)))
    print("\n== Leftovers to watch (near-misses, exact gaps) ==")
    for r in allrows:
        if -15.0 < r["fan_margin"] < 5.0:
            print("  fan: %s radius margin %.2f mm vs 105.0 mm shroud" % (r["name"], r["fan_margin"]))
        if r[""] > 49.0 and r[""] <= 51.0:
            print("  thermal: %s exhaust %.4f C at 350 W vs 50.0 C" % (r["name"], r[""]))
        if r["tray_fit"] and r["tray_gap"] < 5.0:
            print("  tray: %s filter-to-tray gap %.1f mm" % (r["name"], r["tray_gap"]))
        if 0.0 < r["native_h"] - SHELF <= 10.0:
            print("  shelf: %s native height %.2f mm, %.2f mm over the %.1f mm shelf (squashed to fit)" % (r["name"], r["native_h"], r["native_h"] - SHELF, SHELF))
    print("\nRuntime %.2f s" % (time.time() - T0))
