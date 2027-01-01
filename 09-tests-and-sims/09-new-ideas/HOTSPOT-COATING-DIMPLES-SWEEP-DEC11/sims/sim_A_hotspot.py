import sys, math
sys.path.insert(0, "sims")
import numpy as np
from common import *

R = 0.05; L = 0.20; AP = 0.006
NTH, NZ, NRB, NTC = 48, 40, 6, 24
NW = NTH * NZ; NCAP = NRB * NTC; NCELL = NW + 2 * NCAP
RHO_BARE = 0.5          # [ASSUMED] diffuse bare wall
RHO_C = R_CNT           # [ASSUMED] CNT black, same input as the diode run
RHO_THIN = 0.02         # [ASSUMED] thin uniform black coat
MASS_C, MASS_THIN = 10.0, 1.0   # g/m^2 [ASSUMED]
COST_C, COST_THIN = 2000.0, 50.0  # USD/m^2 [ASSUMED]
A_AP = math.pi * AP ** 2
area = np.zeros(NCELL)
area[:NW] = (2 * math.pi * R / NTH) * (L / NZ)
area[NW:] = math.pi * (R ** 2 - AP ** 2) / NRB / NTC
WALL_AREA = float(area.sum())

def cell_index(typ, x, y, z):
    th = np.arctan2(y, x) % (2 * math.pi)
    out = np.zeros(x.shape, dtype=int)
    w = typ == 0
    out[w] = (np.minimum((th[w] / (2 * math.pi) * NTH).astype(int), NTH - 1)) * NZ + np.minimum((z[w] / L * NZ).astype(int), NZ - 1)
    for t, off in ((1, NW), (2, NW + NCAP)):
        c = typ == t
        r2 = x[c] ** 2 + y[c] ** 2
        rb = np.minimum(((r2 - AP ** 2) / (R ** 2 - AP ** 2) * NRB).astype(int), NRB - 1)
        tb = np.minimum((th[c] / (2 * math.pi) * NTC).astype(int), NTC - 1)
        out[c] = off + rb * NTC + tb
    return out

def lambert(nrm, rng):
    helper = np.where(np.abs(nrm[:, [0]]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    u = np.cross(nrm, helper); u /= np.linalg.norm(u, axis=1, keepdims=True)
    v = np.cross(nrm, u)
    u1 = rng.random(nrm.shape[0]); u2 = rng.random(nrm.shape[0])
    r = np.sqrt(u1); a = 2 * math.pi * u2
    return r[:, None] * np.cos(a)[:, None] * u + r[:, None] * np.sin(a)[:, None] * v + np.sqrt(1 - u1)[:, None] * nrm

def trace(pos, dirs, rho_cell, seed, record=None, maxb=400, wmin=1e-13):
    rng = np.random.default_rng(seed)
    n = pos.shape[0]
    P = pos.copy(); D = dirs.copy(); W = np.ones(n); NB = np.zeros(n, dtype=int); ID = np.arange(n)
    exit_w = np.zeros(n); back_w = 0.0; exit_total = 0.0
    paths = []
    for it in range(maxb):
        if ID.size == 0: break
        px, py, pz = P[:, 0], P[:, 1], P[:, 2]; dx, dy, dz = D[:, 0], D[:, 1], D[:, 2]
        A = dx * dx + dy * dy; B = px * dx + py * dy; C = px * px + py * py - R * R
        disc = np.maximum(B * B - A * C, 0)
        with np.errstate(divide="ignore", invalid="ignore"):
            tcyl = np.where(A > 1e-18, (-B + np.sqrt(disc)) / A, np.inf)
            t0 = np.where(dz < 0, -pz / dz, np.inf)
            tL = np.where(dz > 0, (L - pz) / dz, np.inf)
        tcyl = np.where(tcyl <= 1e-12, np.inf, tcyl); t0 = np.where(t0 <= 1e-12, np.inf, t0); tL = np.where(tL <= 1e-12, np.inf, tL)
        T = np.stack([tcyl, t0, tL], 1); typ = np.argmin(T, 1); t = T[np.arange(ID.size), typ]
        q = P + D * t[:, None]
        r2 = q[:, 0] ** 2 + q[:, 1] ** 2
        ap = ((typ == 1) | (typ == 2)) & (r2 < AP ** 2)
        # aperture events
        ex = ap & (typ == 2); bk = ap & (typ == 1)
        if ex.any():
            c = ex & (NB >= 1)
            exit_total += float(W[c].sum()); exit_w[ID[c]] += W[c]
        if bk.any():
            c = bk & (NB >= 1)
            back_w += float(W[c].sum())
        wall = ~ap
        idx = np.where(wall)[0]
        if idx.size == 0:
            break
        q2 = q[idx]; ty = typ[idx]
        cell = cell_index(ty, q2[:, 0], q2[:, 1], np.clip(q2[:, 2], 0, L))
        W2 = W[idx] * rho_cell[cell]
        nrm = np.zeros((idx.size, 3))
        c0 = ty == 0
        nrm[c0] = np.stack([-q2[c0, 0] / R, -q2[c0, 1] / R, np.zeros(c0.sum())], 1)
        nrm[ty == 1] = [0, 0, 1.0]; nrm[ty == 2] = [0, 0, -1.0]
        nd = lambert(nrm, rng)
        if record is not None:
            paths.append((ID[idx].copy(), cell.copy(), q2.copy(), nrm.copy(), W[idx].copy()))
        keep = W2 > wmin
        P = q2[keep] + nrm[keep] * 1e-9; D = nd[keep]; W = W2[keep]; NB = NB[idx][keep] + 1; ID = ID[idx][keep]
    return dict(exit=exit_total, back=back_w, exit_w=exit_w, paths=paths)

# launch generators --------------------------------------------------------------
TH_MAX = math.radians(85.0)
def launch_from_u(u):
    n = u.shape[0]
    r = AP * np.sqrt(u[:, 0]); ph = 2 * math.pi * u[:, 1]
    s2 = u[:, 2] * math.sin(TH_MAX) ** 2; st = np.sqrt(s2); ct = np.sqrt(1 - s2); az = 2 * math.pi * u[:, 3]
    pos = np.stack([r * np.cos(ph), r * np.sin(ph), np.zeros(n)], 1)
    dr = np.stack([st * np.cos(az), st * np.sin(az), ct], 1)
    return pos, dr

def u_mc(n, seed): return np.random.default_rng(seed).random((n, 4))
def u_logistic(n):
    x = 0.1234567
    for _ in range(100): x = 4 * x * (1 - x)
    out = np.zeros((n, 4)); 
    for i in range(n):
        for j in range(4):
            for _ in range(7): x = 4 * x * (1 - x)
            out[i, j] = (2 / math.pi) * math.asin(math.sqrt(min(max(x, 0.0), 1.0)))
    return out
def u_tent(n):
    a = 0.7; x = 0.3141592653
    for _ in range(100): x = x / a if x < a else (1 - x) / (1 - a)
    out = np.zeros((n, 4))
    for i in range(n):
        for j in range(4):
            for _ in range(7): x = x / a if x < a else (1 - x) / (1 - a)
            out[i, j] = x
    return out
def u_cat(n):
    M = 2 ** 31 - 1
    s1 = (123456789, 987654321); s2 = (192837465, 564738291)
    def step(s): return ((2 * s[0] + s[1]) % M, (s[0] + s[1]) % M)
    out = np.zeros((n, 4))
    for i in range(n):
        for _ in range(3): s1 = step(s1); s2 = step(s2)
        out[i] = [s1[0] / M, s1[1] / M, s2[0] / M, s2[1] / M]
    return out
def u_fib(n):
    psi = (math.sqrt(5) - 1) / 2
    i = np.arange(n)
    j = (i * 377) % n
    return np.stack([(i + 0.5) / n, (i * psi) % 1.0, (j + 0.5) / n, (j * psi) % 1.0], 1)

# next-event score: expected exit power through each cell
CE = np.array([0, 0, L])
def nee_scores(paths, nray):
    score = np.zeros(NCELL)
    for ids, cell, q, nrm, w in paths:
        v = CE - q; d = np.linalg.norm(v, axis=1)
        cosb = np.maximum((nrm * v).sum(1) / d, 0); cosa = np.maximum(v[:, 2] / d, 0)
        val = w * RHO_BARE * cosb / math.pi * cosa * A_AP / d ** 2
        np.add.at(score, cell, val)
    return score / nray

def onebounce_density():
    # deterministic one-bounce path weight per unit area at each cell center (entrance Lambertian source, exit aperture)
    dens = np.zeros(NCELL)
    for ci in range(NW):
        ith, iz = ci // NZ, ci % NZ
        th = (ith + 0.5) / NTH * 2 * math.pi; z = (iz + 0.5) / NZ * L
        q = np.array([R * math.cos(th), R * math.sin(th), z]); n = np.array([-math.cos(th), -math.sin(th), 0.0])
        v1 = q - np.array([0, 0, 0.0]); d1 = np.linalg.norm(v1); cosa1 = v1[2] / d1; cosb1 = max(float(n @ (-v1)) / d1, 0)
        E = cosa1 * cosb1 / (math.pi * d1 ** 2)
        v2 = CE - q; d2 = np.linalg.norm(v2); cosb2 = max(float(n @ v2) / d2, 0); cosa2 = v2[2] / d2
        dens[ci] = E * cosb2 * cosa2 * A_AP / (math.pi * d2 ** 2)
    return dens

def select(order_score, frac, tie=None):
    d = order_score / area
    key = np.lexsort((tie / area if tie is not None else np.zeros(NCELL), d))[::-1]
    mask = np.zeros(NCELL, dtype=bool); a = 0.0
    for c in key:
        if a >= frac * WALL_AREA: break
        mask[c] = True; a += area[c]
    return mask

def rho_of(mask, rho_on=RHO_C):
    return np.where(mask, rho_on, RHO_BARE)

# evaluation scenarios --------------------------------------------------------------
NEV = 60000
def sc_S1(seed):
    pos, d = launch_from_u(np.random.default_rng(seed).random((NEV, 4))); return pos, d
def sc_S2(seed):
    rng = np.random.default_rng(seed)
    r = AP * np.sqrt(rng.random(NEV)); ph = 2 * math.pi * rng.random(NEV)
    s2 = math.sin(math.radians(75)) ** 2 + rng.random(NEV) * (math.sin(math.radians(89)) ** 2 - math.sin(math.radians(75)) ** 2)
    st = np.sqrt(s2); ct = np.sqrt(1 - s2); az = 2 * math.pi * rng.random(NEV)
    return np.stack([r * np.cos(ph), r * np.sin(ph), np.zeros(NEV)], 1), np.stack([st * np.cos(az), st * np.sin(az), ct], 1)
def sc_S3(seed):
    rng = np.random.default_rng(seed)
    th0, z0 = 1.0, 0.12
    q = np.array([R * math.cos(th0), R * math.sin(th0), z0]); n = np.array([[-math.cos(th0), -math.sin(th0), 0.0]])
    nn = np.repeat(n, NEV, 0); d = lambert(nn, rng)
    return np.tile(q + n[0] * 1e-9, (NEV, 1)), d

res = {"setup": {}, "strategies": {}, "bare": {}}
res["setup"] = dict(radius_m=V(R, "ASSUMED"), length_m=V(L, "ASSUMED"), aperture_radius_m=V(AP, "ASSUMED"),
    cells=V(NCELL, "DERIVED"), wall_area_m2=V(WALL_AREA, "DERIVED"), rho_bare=V(RHO_BARE, "ASSUMED"), rho_cnt=V(RHO_C, "ASSUMED"),
    rho_thin=V(RHO_THIN, "ASSUMED"), mass_cnt_g_m2=V(MASS_C, "ASSUMED"), mass_thin_g_m2=V(MASS_THIN, "ASSUMED"),
    cost_cnt_usd_m2=V(COST_C, "ASSUMED"), cost_thin_usd_m2=V(COST_THIN, "ASSUMED"),
    direct_line_of_sight_half_angle_deg=V(math.degrees(math.atan(2 * AP / L)), "DERIVED"),
    eval_rays_per_scenario=V(NEV, "ASSUMED"), pilot_rays=V(4096, "ASSUMED"))
SC = {"S1_mapped_cos_law_to_85deg": sc_S1, "S2_unexpected_grazing_75_to_89deg": sc_S2, "S3_unexpected_wall_spot_scatter": sc_S3}
def evaluate(mask_or_rho):
    rho = mask_or_rho
    out = {}
    for i, (nm, f) in enumerate(SC.items()):
        pos, d = f(777 + i)
        r = trace(pos, d, rho, 5000 + i)
        out[nm] = dict(exit_fraction=V(r["exit"] / NEV, "MODELED"), back_fraction=V(r["back"] / NEV, "MODELED"))
    return out

bare = evaluate(np.full(NCELL, RHO_BARE)); res["bare"] = bare
full_c = evaluate(np.full(NCELL, RHO_C)); res["full_cnt"] = full_c
thin_full = evaluate(np.full(NCELL, RHO_THIN)); res["full_thin"] = thin_full

# pilots
NP = 4096
launches = {"chaos_logistic": u_logistic(NP), "chaos_tent": u_tent(NP), "chaos_arnold_cat": u_cat(NP), "fibonacci_lattice": u_fib(NP), "random_mc": u_mc(NP, 4242)}
scores = {}
for nm, u in launches.items():
    pos, d = launch_from_u(u)
    r = trace(pos, d, np.full(NCELL, RHO_BARE), 99, record=True)
    scores[nm] = nee_scores(r["paths"], NP)
dens = onebounce_density()
scores["one_bounce_bound"] = dens * area
ref_scores = None
# reference high-count map to measure how much true leak each pilot captured
pos, d = launch_from_u(u_mc(60000, 31337))
rr = trace(pos, d, np.full(NCELL, RHO_BARE), 98, record=True)
ref = nee_scores(rr["paths"], 60000)
rng = np.random.default_rng(2026)
perm_score = rng.random(NCELL) * area
scores["random_patches"] = perm_score
res["pilot_map_quality"] = {}
for nm, s in scores.items():
    # fraction of reference leak weight contained in the top 25% area chosen by this map
    m = select(s, 0.25, tie=scores["one_bounce_bound"])
    res["pilot_map_quality"][nm] = V(float(ref[m].sum() / ref.sum()), "MODELED")
FR = [0.10, 0.25, 0.50]
for nm, s in scores.items():
    res["strategies"][nm] = {}
    for f in FR:
        m = select(s, f, tie=scores["one_bounce_bound"])
        ev = evaluate(rho_of(m))
        ev["area_fraction_actual"] = V(float(area[m].sum() / WALL_AREA), "DERIVED")
        res["strategies"][nm][str(f)] = ev
# multi-bounce pocket case: coat the top 25% per the Fibonacci map but with the one-bounce bound ignored for ties, plus thin-uniform mass match
res["mass_cost"] = {}
for f in [0.10, 0.25, 0.50, 1.0]:
    res["mass_cost"][str(f)] = dict(cnt_mass_g=V(MASS_C * f * WALL_AREA, "DERIVED"), cnt_cost_usd=V(COST_C * f * WALL_AREA, "DERIVED"))
res["mass_cost"]["thin_full"] = dict(mass_g=V(MASS_THIN * WALL_AREA, "DERIVED"), cost_usd=V(COST_THIN * WALL_AREA, "DERIVED"))
# sweep of wall reflectance of the coated patches: where does thin uniform win
res["thin_vs_pocket"] = {}
mfib = select(scores["fibonacci_lattice"], 0.10, tie=scores["one_bounce_bound"])
res["thin_vs_pocket"]["fib_10pct_cnt"] = evaluate(rho_of(mfib))
res["thin_vs_pocket"]["fib_10pct_cnt_actual_area"] = V(float(area[mfib].sum() / WALL_AREA), "DERIVED")
dump(res, "results/sim_A_hotspot.json")
print("done A")
