"""Tiny BA seed: axisymmetric finite-volume conduction model of a hot spot on a spreader,
optionally with a thermoelectric (TEG) converter layer under the spreader and a cold-side sink.
Steady state, linear conduction, sparse solve. Heat balance checked."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spla

def solve(layers, R, a, Q, h_top_out=0.0, T_ref=300.0, h_bottom=None, nr=120, nz_per_mm=8, contact=None):
    """layers: list of (thickness_m, k_r, k_z) from bottom (cold side) upward.
    Bottom face: fixed temperature T_ref (cold side held by sink), except handled by caller via layers.
    Top face: uniform heat flux Q over r<a (hot spot), convection h_top_out outside.
    Returns dict with peak top temperature rise, arrays."""
    zs = [0.0]
    ks = []
    for (t, kr, kz) in layers:
        n = max(2, int(round(t * 1000 * nz_per_mm)))
        for i in range(n):
            zs.append(zs[-1] + t / n)
            ks.append((kr, kz))
    z = np.array(zs); nz = len(ks)
    # radial grid refined near hot spot edge
    r1 = np.linspace(0, a, int(nr * 0.5), endpoint=False)
    r2 = np.linspace(a, R, nr - len(r1) + 1)
    rf = np.unique(np.concatenate([r1, r2]))
    rc = 0.5 * (rf[:-1] + rf[1:]); nr_ = len(rc)
    dz = np.diff(z)
    def idx(i, j): return j * nr_ + i
    N = nr_ * nz
    rows, cols, vals = [], [], []
    b = np.zeros(N)
    A_ring = np.pi * (rf[1:] ** 2 - rf[:-1] ** 2)
    def add(p, q, v):
        rows.append(p); cols.append(q); vals.append(v)
    for j in range(nz):
        kr, kz = ks[j]
        for i in range(nr_):
            p = idx(i, j)
            diag = 0.0
            # radial neighbours
            if i + 1 < nr_:
                G = kr * 2 * np.pi * rf[i + 1] * dz[j] / (rc[i + 1] - rc[i])
                add(p, idx(i + 1, j), -G); diag += G
            if i - 1 >= 0:
                G = kr * 2 * np.pi * rf[i] * dz[j] / (rc[i] - rc[i - 1])
                add(p, idx(i - 1, j), -G); diag += G
            # vertical neighbours
            if j + 1 < nz:
                G = A_ring[i] / (dz[j] / (2 * kz) + dz[j + 1] / (2 * ks[j + 1][1]))
                add(p, idx(i, j + 1), -G); diag += G
            if j - 1 >= 0:
                G = A_ring[i] / (dz[j] / (2 * kz) + dz[j - 1] / (2 * ks[j - 1][1]))
                add(p, idx(i, j - 1), -G); diag += G
            else:
                G = A_ring[i] / (dz[j] / (2 * kz))  # bottom face at T_ref
                if h_bottom is not None:
                    G = 1.0 / (1.0 / G + 1.0 / (h_bottom * A_ring[i]))  # convection in series
                diag += G; b[p] += G * T_ref
            if j == nz - 1:
                if rf[i] < a - 1e-12 or (rf[i] < a + 1e-12 and rf[i + 1] <= a + 1e-12):
                    b[p] += Q * A_ring[i] / (np.pi * a ** 2)
                elif h_top_out > 0:
                    G = h_top_out * A_ring[i]
                    diag += G; b[p] += G * T_ref
            add(p, p, diag)
    A = sp.csr_matrix((vals, (rows, cols)), shape=(N, N))
    T = spla.spsolve(A, b).reshape(nz, nr_)
    top = T[-1].copy()
    # extrapolate from top cell centre to the top surface
    kzt = ks[-1][1]
    qtop = np.where(rc < a, Q / (np.pi * a ** 2), 0.0)
    top = top + qtop * dz[-1] / (2 * kzt)
    # heat leaving bottom
    kr0, kz0 = ks[0]
    Qb = np.sum(A_ring * kz0 * (T[0] - T_ref) / (dz[0] / 2))
    hot = rc < a
    return dict(T_peak=float(top.max()), T_hot_mean=float(np.sum(top[hot] * A_ring[hot]) / np.sum(A_ring[hot])),
                T_top_min=float(top.min()), Q_bottom=float(Qb), T=T, rc=rc, z=z, A_ring=A_ring)

def teg_keff(k_leg=1.5, fill=0.35, ceramic_k=25.0, t_cer=0.7e-3, t_leg=1.6e-3):
    """Through-thickness conductivity of a Bi2Te3 module: legs in parallel with gaps, plus two ceramic plates."""
    k_core = fill * k_leg + (1 - fill) * 0.03
    t = t_leg + 2 * t_cer
    return t / (t_leg / k_core + 2 * t_cer / ceramic_k), t

def teg_eff(Th, Tc, ZT):
    if Th <= Tc: return 0.0
    M = np.sqrt(1 + ZT)
    return (Th - Tc) / Th * (M - 1) / (M + Tc / Th)
