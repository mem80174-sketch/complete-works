import json, math
import numpy as np

GOLDEN_ANGLE = math.pi * (3.0 - math.sqrt(5.0))
R_CNT = 1.0 - 0.99965       # CNT black wall reflectance, same input as the 063 diode run [ASSUMED]
R_TREE_CNT = 3.03171e-05    # Christmascene CNT tile return from the 063 diode run [MODELED, prior run]

def V(x, tag):
    return {"v": x, "tag": tag}

def dump(obj, path):
    with open(path, "w") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True, default=float)

def pattern_centers(kind, p, rmax):
    """Dimple centers inside radius rmax. grid = square lattice pitch p; fib = Vogel phyllotaxis with the same count and same mean area per point."""
    pts = []
    n = int(rmax / p) + 2
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x, y = i * p, j * p
            if math.hypot(x, y) <= rmax:
                pts.append((x, y))
    count = len(pts)
    if kind == "grid":
        return np.array(pts)
    c = p / math.sqrt(math.pi)
    out = []
    for k in range(count):
        r = c * math.sqrt(k + 0.5)
        th = k * GOLDEN_ANGLE
        out.append((r * math.cos(th), r * math.sin(th)))
    return np.array(out)

def height_map(kind, typ, p, D, hratio, M=480, rmax_pts=5.0, half=5.75):
    """Height field of spherical-cap dimples (typ=concave) or bumps (typ=convex). Returns Z, dx, half-width."""
    Rm = half * p
    dx = 2 * Rm / M
    xs = -Rm + (np.arange(M) + 0.5) * dx
    X, Y = np.meshgrid(xs, xs)
    Z = np.zeros((M, M))
    if kind == "smooth":
        return Z, dx, Rm, 0
    cen = pattern_centers(kind, p, rmax_pts * p)
    a = D / 2.0
    h = hratio * D
    Rs = (a * a + h * h) / (2.0 * h)
    for (cx, cy) in cen:
        ix0 = max(0, int((cx - a + Rm) / dx) - 1); ix1 = min(M, int((cx + a + Rm) / dx) + 2)
        iy0 = max(0, int((cy - a + Rm) / dx) - 1); iy1 = min(M, int((cy + a + Rm) / dx) + 2)
        sx = X[iy0:iy1, ix0:ix1] - cx; sy = Y[iy0:iy1, ix0:ix1] - cy
        r2 = sx * sx + sy * sy
        inside = r2 < a * a
        cap = Rs - np.sqrt(np.maximum(Rs * Rs - r2, 0.0))
        sub = Z[iy0:iy1, ix0:ix1]
        if typ == "concave":
            prof = np.where(inside, -h + cap, 0.0)
            Z[iy0:iy1, ix0:ix1] = np.minimum(sub, prof)
        else:
            prof = np.where(inside, h - cap, 0.0)
            Z[iy0:iy1, ix0:ix1] = np.maximum(sub, prof)
    return Z, dx, Rm, len(cen)

def map_stats(Z, dx, Rm, p):
    M = Z.shape[0]
    xs = -Rm + (np.arange(M) + 0.5) * dx
    X, Y = np.meshgrid(xs, xs)
    core = np.hypot(X, Y) < 4.6 * p
    gy, gx = np.gradient(Z, dx)
    area_ratio = float(np.mean(np.sqrt(1 + gx * gx + gy * gy)[core]))
    coverage = float(np.mean((np.abs(Z) > 1e-12)[core]))
    return coverage, area_ratio
