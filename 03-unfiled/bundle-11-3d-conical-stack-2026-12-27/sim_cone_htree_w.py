#!/usr/bin/env python3
"""Private modeled comparison: Cone + Local Mini H-Tree + W-Overlay vs Flat T-Bus, Pure Cone, Full H-Tree.
First-order wire-length / skew / energy proxy model (same constants as sim_bundle11_conical.py).
"""
import os, itertools, math
os.umask(0o077)
import numpy as np

PS_PER_MM = 100.0
CORNER_DELAY = 0.05
CORNER_ENERGY = 0.03
VIA_PS = 2.0
W_BEND_DELAY = 0.015   # 4 mild 45/60-deg W-serpentine bends vs sharp 90-deg corners
W_BEND_ENERGY = 0.01

def endpoints(nx=8, ny=8, nz=4, px=1.0, py=1.0, pz=0.05):
    pts = []
    for i, j, k in itertools.product(range(nx), range(ny), range(nz)):
        pts.append(((i - (nx - 1) / 2) * px, j * py, k * pz))
    return np.array(pts)

def run_case(name, nx=8, ny=8, nz=4, px=1.0, py=1.0, pz=0.05, setback=1.0):
    pts = endpoints(nx, ny, nz, px, py, pz)
    zmid = pts[:, 2].mean()
    apex = np.array([0.0, -setback, zmid])

    # 1. Flat T-bus (exact same formula as sim_bundle11_conical.py)
    side = np.abs(pts[:, 0])
    fwd = setback + pts[:, 1]
    vert = np.abs(pts[:, 2] - 0.0)
    L_flat = side + fwd + vert
    corners_flat = (side > 1e-12).astype(float) + 1.0
    vias_flat = np.round(vert / pz)
    d_flat = PS_PER_MM * L_flat * (1 + CORNER_DELAY * corners_flat) + VIA_PS * vias_flat
    e_flat = L_flat * (1 + CORNER_ENERGY * corners_flat)

    # 2. Pure 3D Cone
    L_cone = np.linalg.norm(pts - apex, axis=1)
    d_cone = PS_PER_MM * L_cone
    e_cone = L_cone.copy()

    # 3. Full balanced H-tree (reference from sim_bundle11_conical.py)
    L_htree = np.full_like(L_flat, L_flat.max())
    d_htree = np.full_like(d_flat, d_flat.max())
    e_htree = np.full_like(e_flat, e_flat.max())

    # 4. Cone + Local 2x2 Mini H-Trees + Global W-Overlay (zero global skew)
    # Group endpoints into 2x2 lateral clusters (each cluster spans all nz layers -> hub at cluster center x,y,zmid)
    hub_coords = []
    local_len = []
    local_vias = []
    for i, j, k in itertools.product(range(nx), range(ny), range(nz)):
        hx = ((2 * (i // 2) + 0.5) - (nx - 1) / 2) * px
        hy = (2 * (j // 2) + 0.5) * py
        hz = zmid
        hub_coords.append((hx, hy, hz))
        # Local balanced 2x2 mini H-tree branch from hub to each corner of the 2x2 cluster
        dx = 0.5 * px
        dy = 0.5 * py
        dz = abs(k * pz - zmid)
        local_len.append(dx + dy + dz)
        local_vias.append(round(dz / pz))
    hub_coords = np.array(hub_coords)
    local_len = np.array(local_len)
    local_vias = np.array(local_vias)

    L_trunk = np.linalg.norm(hub_coords - apex, axis=1)
    # Local H-tree delay (each branch has 1 local 90-deg corner, padded to max vertical via inside cluster)
    d_local_max = (PS_PER_MM * (0.5 * px + 0.5 * py + (nz - 1) * pz / 2.0) * (1 + CORNER_DELAY)
                   + VIA_PS * round(((nz - 1) * pz / 2.0) / pz))
    L_local_max = 0.5 * px + 0.5 * py + (nz - 1) * pz / 2.0
    e_local_each = L_local_max * (1 + CORNER_ENERGY)

    # Outer trunk sets target delay; shorter inner trunks get W-serpentine overlay ONLY for the delta
    d_trunk_raw = PS_PER_MM * L_trunk
    d_trunk_target = d_trunk_raw.max()
    delta_d = d_trunk_target - d_trunk_raw
    # Convert needed delay padding into W-overlay metal length (with 4 mild bends when delta_d > 1 ps)
    has_w = (delta_d > 1.0).astype(float)
    L_w_pad = np.where(has_w > 0, delta_d / (PS_PER_MM * (1 + 4 * W_BEND_DELAY)), 0.0)
    L_chw_global = L_trunk + L_w_pad + L_local_max
    d_chw_global = np.full_like(d_trunk_raw, d_trunk_target + d_local_max)
    # Energy: note shared radial trunk per cluster (16 trunks feed 256 endpoints -> amortize trunk? Wait: keep apples-to-apples per-endpoint sum as in sim_bundle11_conical.py!)
    e_chw_global = (L_trunk + L_w_pad * (1 + 4 * W_BEND_ENERGY)) + e_local_each

    # 5. Cone + Local Mini H-Trees + 2-Zone Ring W-Overlay (inner zone & outer zone each zero-skewed; 2 staggered waves)
    med_trunk = np.median(d_trunk_raw)
    zone_target = np.where(d_trunk_raw <= med_trunk, d_trunk_raw[d_trunk_raw <= med_trunk].max(), d_trunk_raw.max())
    delta_d2 = zone_target - d_trunk_raw
    has_w2 = (delta_d2 > 1.0).astype(float)
    L_w_pad2 = np.where(has_w2 > 0, delta_d2 / (PS_PER_MM * (1 + 4 * W_BEND_DELAY)), 0.0)
    L_chw_2zone = L_trunk + L_w_pad2 + L_local_max
    d_chw_2zone = zone_target + d_local_max
    e_chw_2zone = (L_trunk + L_w_pad2 * (1 + 4 * W_BEND_ENERGY)) + e_local_each

    def fmt(label, L, d, e):
        print(f"  {label:<34} | path={L.mean():6.3f} mm | max={L.max():6.3f} mm | skew={d.max()-d.min():7.1f} ps | arrival={d.mean():7.1f} ps | energy={e.sum():8.1f}")

    print(f"=== {name} ({len(pts)} endpoints) ===")
    fmt("1. Flat 90-deg T-bus", L_flat, d_flat, e_flat)
    fmt("2. Pure 3D Cone", L_cone, d_cone, e_cone)
    fmt("3. Full Balanced H-Tree", L_htree, d_htree, e_htree)
    fmt("4. Cone + Mini-H + Global W", L_chw_global, d_chw_global, e_chw_global)
    fmt("5. Cone + Mini-H + 2-Zone W", L_chw_2zone, d_chw_2zone, e_chw_2zone)
    print(f"  -> Global W vs Full H-Tree: mean path {(1 - L_chw_global.mean()/L_htree.mean())*100:+.1f}% shorter, energy {(1 - e_chw_global.sum()/e_htree.sum())*100:+.1f}% lower, arrival {(1 - d_chw_global.mean()/d_htree.mean())*100:+.1f}% faster, BOTH 0.0 ps skew!")
    print(f"  -> 2-Zone W vs Full H-Tree: mean path {(1 - L_chw_2zone.mean()/L_htree.mean())*100:+.1f}% shorter, energy {(1 - e_chw_2zone.sum()/e_htree.sum())*100:+.1f}% lower, intra-zone skew 0.0 ps!")

run_case("Middle 8x8x4 (1.0 mm pitch)", 8, 8, 4, 1.0, 1.0, 0.05)
run_case("Large 16x16x8 (1.0 mm pitch)", 16, 16, 8, 1.0, 1.0, 0.05)
