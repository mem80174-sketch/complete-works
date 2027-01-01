import sys, math, json
sys.path.insert(0, "sims")
import numpy as np
from common import *

P = 1.0; D = 0.9
HR = [0.05, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50]
THETAS = [(0.0, [0.0]), (45.0, [0.0, 45.0]), (75.0, [0.0, 45.0])]
RHOS = {"bare_diffuse_0p5": 0.5, "dark_0p04": 0.04, "cnt_black_3p5e-4": R_CNT}
NR = 6000; MAXB = 30; STEP = 0.04

def trace(Z, dx, Rm, zmax, theta, az, n, seed):
    rng = np.random.default_rng(seed)
    M = Z.shape[0]
    gy, gx = np.gradient(Z, dx)
    th = math.radians(theta); azr = math.radians(az)
    r = 0.45 * Rm * np.sqrt(rng.random(n)); ph = 2 * math.pi * rng.random(n)
    pos = np.stack([r * np.cos(ph), r * np.sin(ph), np.full(n, zmax + 1e-6)], 1)
    d0 = np.array([math.sin(th) * math.cos(azr), math.sin(th) * math.sin(azr), -math.cos(th)])
    dirs = np.tile(d0, (n, 1))
    nb = np.zeros(n, dtype=int)
    counts = np.zeros(MAXB + 1)
    ids = np.arange(n)
    def surf(x, y):
        ix = np.clip(((x + Rm) / dx).astype(int), 0, M - 1); iy = np.clip(((y + Rm) / dx).astype(int), 0, M - 1)
        return Z[iy, ix], ix, iy
    while ids.size:
        p = pos[ids]; d = dirs[ids]
        cur = p.copy()
        state = np.zeros(ids.size, dtype=int)   # 0 marching, 1 hit, 2 escaped
        hit_lo = cur.copy(); hit_hi = cur.copy()
        for it in range(6000):
            m = np.where(state == 0)[0]
            if m.size == 0: break
            nxt = cur[m] + d[m] * (STEP * P)
            sz, _, _ = surf(nxt[:, 0], nxt[:, 1])
            below = nxt[:, 2] <= sz
            side = np.hypot(nxt[:, 0], nxt[:, 1]) > Rm * 0.97
            up = (nxt[:, 2] > zmax + 1e-6) & (d[m, 2] > 0)
            esc = (side | up) & ~below
            # hits
            hm = m[below]
            hit_lo[hm] = cur[hm]; hit_hi[hm] = nxt[below]; state[hm] = 1
            em = m[esc]; state[em] = 2
            go = m[~below & ~esc]
            cur[go] = nxt[~below & ~esc]
        # unresolved marching rays count as escaped-at-limit
        state[state == 0] = 2
        esc_i = np.where(state == 2)[0]
        for k in esc_i:
            pass
        np.add.at(counts, np.minimum(nb[ids[esc_i]], MAXB), 1.0)
        hi_i = np.where(state == 1)[0]
        if hi_i.size == 0: break
        lo = hit_lo[hi_i].copy(); hi = hit_hi[hi_i].copy()
        for _ in range(12):
            mid = 0.5 * (lo + hi)
            sz, _, _ = surf(mid[:, 0], mid[:, 1])
            bel = mid[:, 2] <= sz
            hi = np.where(bel[:, None], mid, hi); lo = np.where(bel[:, None], lo, mid)
        q = lo
        sz, ix, iy = surf(hi[:, 0], hi[:, 1])
        nrm = np.stack([-gx[iy, ix], -gy[iy, ix], np.ones(hi_i.size)], 1)
        nrm /= np.linalg.norm(nrm, axis=1, keepdims=True)
        # Lambertian reflection about nrm
        helper = np.where(np.abs(nrm[:, [0]]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
        u = np.cross(nrm, helper); u /= np.linalg.norm(u, axis=1, keepdims=True)
        v = np.cross(nrm, u)
        u1 = rng.random(hi_i.size); u2 = rng.random(hi_i.size)
        rr = np.sqrt(u1); ang = 2 * math.pi * u2
        nd = rr[:, None] * np.cos(ang)[:, None] * u + rr[:, None] * np.sin(ang)[:, None] * v + np.sqrt(1 - u1)[:, None] * nrm
        sel = ids[hi_i]
        pos[sel] = q + nrm * 1e-7; dirs[sel] = nd; nb[sel] += 1
        keep = nb[sel] < MAXB
        np.add.at(counts, MAXB, float((~keep).sum()))
        ids = sel[keep]
    return counts

def rho_eff(counts, rho):
    n = np.arange(counts.size)
    return float(np.sum(counts * rho ** n) / counts.sum())

res = {"optics": {}, "geometry": {}, "acoustics": {}}
KINDS = ["smooth", "grid", "fib"]
maps = {}
for kind in KINDS:
    for typ in (["concave"] if kind == "smooth" else ["concave", "convex"]):
        for hr in ([0.2] if kind == "smooth" else HR):
            Z, dx, Rm, npts = height_map(kind, typ, P, D, hr)
            maps[(kind, typ, hr)] = (Z, dx, Rm)
            cov, ar = map_stats(Z, dx, Rm, P)
            res["geometry"]["%s|%s|%g" % (kind, typ, hr)] = dict(
                points=V(npts, "DERIVED"), coverage=V(cov, "MODELED"), area_ratio=V(ar, "MODELED"))
# nearest-neighbor spacing of the two lattices
for kind in ["grid", "fib"]:
    c = pattern_centers(kind, P, 5.0 * P)
    dd = np.sqrt(((c[:, None, :] - c[None, :, :]) ** 2).sum(-1)); np.fill_diagonal(dd, 1e9)
    nn = dd.min(1)
    res["geometry"]["nn_" + kind] = dict(min_nn=V(float(nn.min()), "DERIVED"), mean_nn=V(float(nn.mean()), "DERIVED"),
                                         max_nn=V(float(nn.max()), "DERIVED"), pairs_closer_than_D=V(int((dd < D).sum() // 2), "DERIVED"),
                                         points=V(int(c.shape[0]), "DERIVED"))
# optical traces
seed = 20261211
for key, (Z, dx, Rm) in sorted(maps.items(), key=lambda kv: (kv[0][0], kv[0][1], kv[0][2])):
    kind, typ, hr = key
    zmax = float(Z.max())
    rec = {}
    for th, azs in THETAS:
        cts = np.zeros(MAXB + 1)
        for az in azs:
            seed += 1
            cts += trace(Z, dx, Rm, zmax, th, az, NR, seed)
        rec["theta_%g" % th] = dict(
            unresolved_no_hit_fraction=V(float(cts[0] / cts.sum()), "MODELED"),
            mean_bounces=V(float(np.sum(cts * np.arange(cts.size)) / cts.sum()), "MODELED"),
            **{("rho_eff_" + nm): V(rho_eff(cts, r), "MODELED") for nm, r in RHOS.items()})
    res["optics"]["%s|%s|%g" % key] = rec

# acoustics: Kirchhoff far field in the x-z plane, rigid patch, normal incidence
KD = [0.5, 1.0, 2.0, 4.0, 8.0]
ANG = np.radians(np.arange(-80, 81, 5.0))
def far_field(Z, dx, Rm, k):
    Zs = Z[::2, ::2]; M = Zs.shape[0]; d2 = 2 * dx
    xs = -Rm + (np.arange(M) + 0.5) * d2
    X, _ = np.meshgrid(xs, xs)
    out = []
    for t in ANG:
        ph = k * (Zs * (1 + math.cos(t)) - X * math.sin(t))
        out.append(abs(np.sum(np.exp(1j * ph))) ** 2)
    return np.array(out)
def diffusion(I):
    n = I.size
    return float((I.sum() ** 2 - (I ** 2).sum()) / ((n - 1) * (I ** 2).sum()))
smooth = maps[("smooth", "concave", 0.2)]
for kd in KD:
    k = kd / D
    Is = far_field(*smooth, k)
    res["acoustics"]["smooth|kD=%g" % kd] = dict(diffusion=V(diffusion(Is), "MODELED"), spec_I=V(float(Is[len(ANG) // 2]), "MODELED"))
    for key, (Z, dx, Rm) in sorted(maps.items(), key=lambda kv: (kv[0][0], kv[0][1], kv[0][2])):
        kind, typ, hr = key
        if kind == "smooth" or hr not in (0.05, 0.15, 0.30): continue
        I = far_field(Z, dx, Rm, k)
        res["acoustics"]["%s|%s|%g|kD=%g" % (kind, typ, hr, kd)] = dict(
            diffusion=V(diffusion(I), "MODELED"),
            specular_change_dB=V(float(10 * math.log10(I[len(ANG) // 2] / Is[len(ANG) // 2])), "MODELED"),
            peak_offspec_vs_smooth_specular_dB=V(float(10 * math.log10(I[np.abs(ANG) >= math.radians(10)].max() / Is[len(ANG) // 2])), "MODELED"))
dump(res, "results/sim_C_dimples.json")
print("done C", len(res["optics"]))
