#!/usr/bin/env python3
"""Bundle 11 PRIVATE first-order model: modular geometric routing library (X/H/W/Y/V/K/F/E/D/P)
and the 3D intersecting-X hub (project , , Dec 27, 2026).

Modeled, NOT taped-out silicon, NOT measured hardware. Pointers, not proof.
Civilian commercial/industrial compute only.

Same constants and conventions as sim_bundle11_conical.py / sim_cone_htree_w.py:
  100 ps/mm wire delay; 90-deg corner +5% delay / +3% energy; via 2 ps per layer transition;
  mild 45/60-deg bend (W bends) +1.5% delay / +1% energy; lateral pitch 1.0 mm, layer pitch 0.05 mm;
  energy proxy = per-endpoint path-length sum (shared trunks counted once per endpoint, as before).
"""
import os, math, json, itertools
os.umask(0o077)
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PS_PER_MM = 100.0
CORNER_DELAY = 0.05
CORNER_ENERGY = 0.03
VIA_PS = 2.0
BEND_DELAY = 0.015     # mild 45/60/120-deg bend
BEND_ENERGY = 0.01
PZ = 0.05              # layer pitch mm
TSV_PITCH = 0.010      # mm, assumed conservative stacked-via / hybrid-bond landing pitch (assumption)
TRACK_PITCH = 0.001    # mm, assumed local routing track pitch incl. spacing (assumption)
KEEPOUT_R = 0.050      # mm, assumed hub-center keep-out radius (assumption)
OUT = []
RES = {}

def P(s=""):
    OUT.append(s)

def pct(a, b):
    return (1 - a / b) * 100.0

# ============================================================================
# TEST 1. Local hub shootout
# ============================================================================
def cluster(nx, ny, nz, px=1.0, py=1.0, pz=PZ):
    pts = []
    for i, j, k in itertools.product(range(nx), range(ny), range(nz)):
        pts.append(((i - (nx - 1) / 2) * px, (j - (ny - 1) / 2) * py, (k - (nz - 1) / 2) * pz))
    return np.array(pts)

def stats(name, L, d, e, hops, extra=None):
    r = {
        "mean_path_mm": float(np.mean(L)),
        "max_path_mm": float(np.max(L)),
        "arrival_skew_ps": float(np.max(d) - np.min(d)),
        "mean_arrival_ps": float(np.mean(d)),
        "wire_energy_proxy": float(np.sum(e)),
        "mean_hops_from_hub": float(np.mean(hops)),
    }
    if extra:
        r.update(extra)
    return r

def hub_capacity(n_spokes, n_vias, wires_per_spoke):
    tracks = math.floor(2 * math.pi * KEEPOUT_R / TRACK_PITCH)
    via_sites = math.floor(math.pi * KEEPOUT_R ** 2 / TSV_PITCH ** 2)
    need = n_spokes * wires_per_spoke
    return {
        "hub_spokes": int(n_spokes),
        "hub_vias": int(n_vias),
        "tracks_around_keepout": tracks,
        "via_sites_in_keepout": via_sites,
        "track_use_1wire": round(n_spokes / tracks, 3),
        "track_use_wide512": round(n_spokes * 512 / tracks, 2),
        "via_use_1wire": round(n_vias / via_sites, 3),
        "via_use_wide512": round(n_vias * 512 / via_sites, 2),
        "wires_per_spoke_assumed": wires_per_spoke,
    }

def test1_cluster(nx, ny, nz):
    pts = cluster(nx, ny, nz)
    N = len(pts)
    ax, ay, az = np.abs(pts[:, 0]), np.abs(pts[:, 1]), np.abs(pts[:, 2])
    vias = np.round(az / PZ)
    n_cols = nx * ny
    # layers served away from hub layer: vias land at hub if vertical distribution is centralised
    hub_vias_central = int(vias.sum())
    out = {}

    # --- Local balanced H-tree (Manhattan), padded to zero skew ---
    Lh = ax + ay + az
    c90 = ((ax > 1e-12).astype(int) + (ay > 1e-12).astype(int))  # turns at hub exit and at column
    dh = PS_PER_MM * Lh * (1 + CORNER_DELAY * c90) + VIA_PS * vias
    # tree: hub -> x split (2) -> y split (4 arms) -> column -> layer. Hops = branch levels passed.
    hops_h = 1 + (ay > 1e-12) + (az > 1e-12) + 1
    padL = Lh.max() - Lh
    Lb = np.full(N, Lh.max())
    db = np.full(N, dh.max())
    eb = Lb * (1 + CORNER_ENERGY * c90.max())
    out["H_tree_balanced"] = stats("H", Lb, db, eb, hops_h, {
        "raw_skew_before_padding_ps": float(dh.max() - dh.min()),
        "padding_wire_mm_sum": float(padL.sum()),
        "hub_degree_branches": 2 if nx > 1 else 1,
    })
    out["H_tree_balanced"].update(hub_capacity(4 if (nx > 1 and ny > 1) else 2, hub_vias_central, 1))

    # --- 2D X-tree: planar octilinear (45-deg) from hub, then vertical vias at the column ---
    oct_xy = np.maximum(ax, ay) + (math.sqrt(2) - 1) * np.minimum(ax, ay)
    bend45 = ((ax > 1e-12) & (ay > 1e-12) & (np.abs(ax - ay) > 1e-12)).astype(int)
    Lx = oct_xy + az
    dx = PS_PER_MM * Lx * (1 + BEND_DELAY * bend45) + VIA_PS * vias
    hops_x = 1 + (bend45 > 0) + (az > 1e-12)
    Lxb = np.full(N, Lx.max() + 0.0)
    # padding to equal DELAY (not just length): pad length = delay gap / (ps per mm incl mild bends)
    gap = dx.max() - dx
    pad_x = gap / (PS_PER_MM * (1 + 4 * BEND_DELAY))
    Lxb = Lx + pad_x
    dxb = np.full(N, dx.max())
    exb = Lx * (1 + BEND_ENERGY * bend45) + pad_x * (1 + 4 * BEND_ENERGY)
    out["X_tree_2D_balanced"] = stats("X", Lxb, dxb, exb, hops_x, {
        "raw_skew_before_padding_ps": float(dx.max() - dx.min()),
        "padding_wire_mm_sum": float(pad_x.sum()),
        "unpadded_mean_path_mm": float(Lx.mean()),
        "hub_degree_branches": 4,
    })
    out["X_tree_2D_balanced"].update(hub_capacity(4, hub_vias_central, 1))

    # --- Direct star spokes (unpadded): straight planar spoke on its layer + vertical at hub ---
    Ls = np.sqrt(ax ** 2 + ay ** 2) + az
    ds = PS_PER_MM * Ls + VIA_PS * vias   # straight, no corners
    # 3D straight lower bound (needs a sloped vertical conductor; TSV/hybrid bonds are vertical only)
    L3 = np.sqrt(ax ** 2 + ay ** 2 + az ** 2)

    def star(label, planes):
        # planes available: XY diagonals always; XZ gives x-z diagonals; YZ gives y-z diagonals.
        # Stacked-feasible: vertical travel only by vias, so a diagonal in XZ/YZ is a staircase
        # whose length is >= planar run + vertical. So feasible length = straight planar + |dz|.
        L = Ls.copy()
        d = ds.copy()
        e = L.copy()
        spokes = N  # direct star: one spoke per endpoint
        r = stats(label, L, d, e, np.ones(N), {
            "ideal_3D_straight_lower_bound_mean_mm": float(L3.mean()),
            "ideal_3D_straight_saving_vs_feasible_pct": float(pct(L3.mean(), L.mean())),
            "planes": planes,
            "distinct_3D_exit_headings_diagonal": 8 if planes == "XY+XZ" else 12,
            "exit_headings_note": "2-plane XY+XZ: 4 XY + 4 XZ diagonals = 8; 3-plane adds 4 YZ diagonals = 12. More headings help reach off-axis exits without a detour, but with vertical-only vias the feasible wire length is the same.",
            "note": "direct star is NOT zero skew; skew equals raw spread",
        })
        r.update(hub_capacity(spokes, hub_vias_central, 1))
        return r

    out["X_hub_3D_2plane_direct_star"] = star("2p", "XY+XZ")
    out["X_star_3D_3plane_direct_star"] = star("3p", "XY+XZ+YZ")

    # balanced versions of the direct stars (padded with W meander to zero skew)
    gap_s = ds.max() - ds
    pad_s = gap_s / (PS_PER_MM * (1 + 4 * BEND_DELAY))
    for key in ("X_hub_3D_2plane_direct_star", "X_star_3D_3plane_direct_star"):
        out[key]["balanced_mean_path_mm"] = float((Ls + pad_s).mean())
        out[key]["balanced_energy_proxy"] = float((Ls + pad_s * (1 + 4 * BEND_ENERGY)).sum())
        out[key]["balanced_arrival_ps"] = float(ds.max())

    # --- Hierarchical 2-level scaled X-hub: sub-hubs are 2x2 lateral groups, layers split in blocks of 4 ---
    gx, gy = nx // 2, ny // 2
    gz = max(1, nz // 4)
    sub = []
    L_top = []
    L_loc = []
    vias_top = []
    vias_loc = []
    for (x, y, z) in pts:
        # sub-hub centre
        ix = int(round(x / 1.0 + (nx - 1) / 2)); iy = int(round(y / 1.0 + (ny - 1) / 2)); iz = int(round(z / PZ + (nz - 1) / 2))
        sx = ((2 * (ix // 2) + 0.5) - (nx - 1) / 2)
        sy = ((2 * (iy // 2) + 0.5) - (ny - 1) / 2)
        blk_h = 4 if nz >= 8 else 2   # 2x2x4 splits into two layer blocks of 2
        blk = iz // blk_h
        z0 = blk * blk_h
        z1 = min(nz, z0 + blk_h) - 1
        sz = ((z0 + z1) / 2 - (nz - 1) / 2) * PZ
        sub.append((sx, sy, sz))
    sub = np.array(sub)
    top_planar = np.sqrt(sub[:, 0] ** 2 + sub[:, 1] ** 2)
    top_v = np.abs(sub[:, 2])
    loc_planar = np.sqrt((pts[:, 0] - sub[:, 0]) ** 2 + (pts[:, 1] - sub[:, 1]) ** 2)
    loc_v = np.abs(pts[:, 2] - sub[:, 2])
    Lhier = top_planar + top_v + loc_planar + loc_v
    vhier = np.round(top_v / PZ) + np.round(loc_v / PZ)
    dhier = PS_PER_MM * Lhier + VIA_PS * vhier
    n_sub = len({tuple(np.round(s, 6)) for s in sub})
    gap_hh = dhier.max() - dhier
    pad_hh = gap_hh / (PS_PER_MM * (1 + 4 * BEND_DELAY))
    r = stats("hier", Lhier, dhier, Lhier, np.full(N, 2.0), {
        "sub_hubs": n_sub,
        "raw_skew_ps": float(dhier.max() - dhier.min()),
        "balanced_mean_path_mm": float((Lhier + pad_hh).mean()),
        "balanced_energy_proxy": float((Lhier + pad_hh * (1 + 4 * BEND_ENERGY)).sum()),
        "balanced_arrival_ps": float(dhier.max()),
    })
    cap_top = hub_capacity(n_sub, int(np.round(top_v / PZ).sum() / max(1, N / n_sub)), 1)
    # worst sub-hub: endpoints per sub-hub
    per_sub = N // n_sub
    cap_sub = hub_capacity(per_sub, int(np.round(loc_v / PZ).sum() / n_sub), 1)
    r["top_hub"] = cap_top
    r["each_sub_hub"] = cap_sub
    out["X_hub_3D_hierarchical_2level"] = r
    out["_meta"] = {"endpoints": N, "shape": f"{nx}x{ny}x{nz}", "columns": n_cols,
                    "hub_via_landings_if_centralised": hub_vias_central}
    return out

def test1():
    res = {}
    for (nx, ny, nz) in [(2, 2, 4), (4, 4, 8)]:
        res[f"{nx}x{ny}x{nz}"] = test1_cluster(nx, ny, nz)
    return res

# ============================================================================
# TEST 2. Lane-split geometry: fast + sub-1 rounding + wide 512b+
# ============================================================================
def lane_layouts():
    # Layout A: three lane endpoints side by side, 0.5 mm apart, 1.0 mm ahead of the split feed point.
    A = {"fast": (0.0, 1.0), "sub1": (-0.5, 1.0), "wide512": (0.5, 1.0)}
    # Layout B: hex-like, three endpoints 120 degrees apart on a 1.0 mm radius (Y's natural fit).
    B = {}
    for name, ang in (("fast", 90.0), ("sub1", 210.0), ("wide512", 330.0)):
        B[name] = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
    return {"A_parallel_lanes": A, "B_hex_120deg": B}

def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])

def test2_layout(lanes):
    S = (0.0, 0.0)
    res = {}
    # V: direct forward spread, straight from feed point to each endpoint
    L = {k: dist(S, p) for k, p in lanes.items()}
    d = {k: PS_PER_MM * v for k, v in L.items()}
    res["V_direct_fanout"] = pack2(L, d, {k: v for k, v in L.items()}, corners=0, bends=0)

    # Y: 120-degree split. Find the Steiner point (each pair of branches 120 deg) by iteration,
    # then straight branches. If an endpoint is reached directly, branch is straight.
    J = steiner(S, list(lanes.values()))
    L = {}
    dd = {}
    for k, p in lanes.items():
        L[k] = dist(S, J) + dist(J, p)
        bends = 0 if point_on_segment(J, S, p) else 1
        dd[k] = PS_PER_MM * L[k] * (1 + BEND_DELAY * bends)
    # feed segment S->J is shared; energy counts it per branch (same per-endpoint convention)
    res["Y_120deg_split"] = pack2(L, dd, L, corners=0, bends=1)
    res["Y_120deg_split"]["junction"] = [round(J[0], 4), round(J[1], 4)]
    angs = branch_angles(J, list(lanes.values()))
    res["Y_120deg_split"]["branch_angles_deg"] = [round(a, 1) for a in angs]

    # K: straight fast spine continues to fast lane; angled side taps leave the spine toward sub-1 and wide.
    # Tap leaves at 45 deg to the spine; choose tap point on spine so the tap runs at 45 deg if possible,
    # else the tap is the straight line from the best spine point (still one mild bend at the tap).
    fast = lanes["fast"]
    spine_len = dist(S, fast)
    L = {"fast": spine_len}
    dd = {"fast": PS_PER_MM * spine_len}
    for k in ("sub1", "wide512"):
        p = lanes[k]
        # spine direction
        ux, uy = fast[0] / spine_len, fast[1] / spine_len
        # projection of p on spine
        t = p[0] * ux + p[1] * uy
        perp = abs(-p[0] * uy + p[1] * ux)
        # 45-deg tap: runs back along spine by 'perp' so angle to spine is 45 deg
        t_tap = t - perp
        if t_tap < 0:
            t_tap = 0.0
        tap = (ux * t_tap, uy * t_tap)
        L[k] = t_tap + dist(tap, p)
        dd[k] = PS_PER_MM * L[k] * (1 + BEND_DELAY)  # one angled tap junction
    res["K_spine_angled_taps"] = pack2(L, dd, L, corners=0, bends=1)
    res["K_spine_angled_taps"]["fast_lane_extra_vs_straight_ps"] = 0.0

    # F/E comb: spine with 90-degree taps at successive stations (sub-1 first, wide next), fast at spine end.
    ux, uy = fast[0] / spine_len, fast[1] / spine_len
    L = {"fast": spine_len}
    dd = {"fast": PS_PER_MM * spine_len * (1 + CORNER_DELAY)}  # spine end turn into lane
    stations = {}
    for k in ("sub1", "wide512"):
        p = lanes[k]
        t = p[0] * ux + p[1] * uy
        stations[k] = t
    order = sorted(stations, key=lambda k: stations[k])
    for k in order:
        p = lanes[k]
        t = max(0.0, stations[k])
        foot = (ux * t, uy * t)
        L[k] = t + dist(foot, p)
        dd[k] = PS_PER_MM * L[k] * (1 + CORNER_DELAY * 1)  # one 90-deg tap
    res["FE_comb_90deg_taps"] = pack2(L, dd, {k: L[k] * (1 + CORNER_ENERGY) for k in L}, corners=1, bends=0)
    # F/E comb with W meander / HoldGate fence to equalise arrival
    dmax = max(dd.values())
    res["FE_comb_plus_W_or_HoldGate_equalised"] = {
        "mean_arrival_ps": dmax,
        "arrival_skew_ps": 0.0,
        "note": "equalised to slowest tap; adds W padding wire or a HoldGate wait",
    }
    return res

def pack2(L, d, e, corners, bends):
    vals_d = list(d.values())
    return {
        "per_lane_path_mm": {k: round(v, 4) for k, v in L.items()},
        "per_lane_arrival_ps": {k: round(v, 2) for k, v in d.items()},
        "mean_path_mm": float(np.mean(list(L.values()))),
        "total_wire_mm": float(np.sum(list(L.values()))),
        "arrival_skew_ps": float(max(vals_d) - min(vals_d)),
        "mean_arrival_ps": float(np.mean(vals_d)),
        "max_arrival_ps": float(max(vals_d)),
        "fast_lane_arrival_ps": float(d["fast"]),
        "wire_energy_proxy": float(np.sum(list(e.values()))),
    }

def point_on_segment(J, S, p):
    return dist(S, J) + dist(J, p) - dist(S, p) < 1e-9

def steiner(S, pts):
    # geometric median-like Steiner point for S + 3 endpoints, Weiszfeld, then it is the 120-deg junction
    allp = [S] + pts
    x = np.mean([p[0] for p in allp]); y = np.mean([p[1] for p in allp])
    for _ in range(5000):
        num = np.zeros(2); den = 0.0
        for p in allp:
            dd = math.hypot(x - p[0], y - p[1])
            if dd < 1e-12:
                continue
            num += np.array(p) / dd; den += 1 / dd
        nx_, ny_ = num / den
        if math.hypot(nx_ - x, ny_ - y) < 1e-12:
            break
        x, y = nx_, ny_
    return (float(x), float(y))

def branch_angles(J, pts):
    v = [np.array(p) - np.array(J) for p in pts]
    angs = []
    for a, b in itertools.combinations(v, 2):
        c = np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-15)
        angs.append(math.degrees(math.acos(max(-1, min(1, c)))))
    return angs

def test2():
    return {name: test2_layout(l) for name, l in lane_layouts().items()}

# ============================================================================
# TEST 3. Direct vs power-gated D/P fault-bypass loop
# ============================================================================
def test3():
    rng = np.random.default_rng(11)
    NL = 64
    CYC = 6000
    DIRECT_PS = 400.0          # assumed direct lane flight, 4 mm at 100 ps/mm
    GATE_INSERT_PS = 2.0       # assumed pass-gate / mux insertion on the direct path for the bypass tap
    STUB_ENERGY = 0.01         # assumed gated stub loading, 1% of direct-path energy
    UNGATED_LOOP_LOAD = 0.15   # assumed always-on loop stub + ring loading, fraction of direct energy
    DETECT_CYC = 2             # assumed fault/hotspot detect
    HOLD_CYC = 1               # HoldGate hold + release decision
    BYPASS_EXTRA_CYC = 2       # detour around a neighbour lane
    HOT_SLOW = 3               # hotspot lane serves 1 packet every 3 cycles
    RETRY_CYC = DETECT_CYC + HOLD_CYC
    out = {}
    normal = {
        "direct_only_ps": DIRECT_PS,
        "gated_D_or_P_normal_ps": DIRECT_PS + GATE_INSERT_PS,
        "normal_latency_overhead_pct": GATE_INSERT_PS / DIRECT_PS * 100,
        "gated_energy_overhead_pct": STUB_ENERGY * 100,
        "ungated_always_on_loop_energy_overhead_pct": UNGATED_LOOP_LOAD * 100,
        "ungated_always_on_loop_latency_overhead_ps": GATE_INSERT_PS + 0.15 * DIRECT_PS * 0.2,
    }
    out["normal_mode"] = normal

    def run(mode, nf, kind, load=0.6):
        # Separate RNG per case so every mode sees the same fault set and traffic.
        rng = np.random.default_rng(1000 + nf * 10 + (0 if kind == "fault" else 1))
        fault = set(rng.choice(NL, nf, replace=False).tolist()) if nf else set()
        inj_t = [[] for _ in range(NL)]
        next_free = np.zeros(NL)
        delivered = 0; offered = 0
        lat = []; rerouted_lat = []
        flight = 4
        for t in range(CYC):
            inj = rng.random(NL) < load
            for i in range(NL):
                if inj[i]:
                    offered += 1
                    inj_t[i].append(t)
            used = set()
            # healthy lanes first
            for i in range(NL):
                if i in fault:
                    continue
                if inj_t[i] and t >= next_free[i]:
                    t0 = inj_t[i].pop(0)
                    delivered += 1
                    lat.append(t - t0 + flight)
                    next_free[i] = t + 1
                    used.add(i)
            for i in sorted(fault):
                if kind == "hot":
                    # hotspot lane still works, but serves only 1 packet per HOT_SLOW cycles
                    if inj_t[i] and t % HOT_SLOW == 0 and t >= next_free[i]:
                        t0 = inj_t[i].pop(0)
                        delivered += 1
                        lat.append(t - t0 + flight)
                        next_free[i] = t + 1
                        used.add(i)
                if mode == "direct" or not inj_t[i]:
                    continue
                # bypass only when the packet has waited past the detect + HoldGate retry time,
                # or (hotspot) when the queue is backing up
                t0 = inj_t[i][0]
                ready = (t - t0) >= RETRY_CYC
                if kind == "hot" and len(inj_t[i]) <= 2:
                    ready = False
                if not ready:
                    continue
                for nb in ((i + 1) % NL, (i - 1) % NL):
                    if nb in fault or nb in used or t < next_free[nb]:
                        continue
                    # neighbour spare slot: it has no packet of its own waiting
                    if inj_t[nb]:
                        continue
                    inj_t[i].pop(0)
                    extra = BYPASS_EXTRA_CYC + (1 if mode == "P" else 0)
                    L = t - t0 + flight + extra
                    delivered += 1
                    lat.append(L); rerouted_lat.append(L)
                    next_free[nb] = t + 1
                    used.add(nb)
                    break
        held = sum(len(x) for x in inj_t)
        held_bad = sum(len(inj_t[i]) for i in fault)
        la = np.array(lat) if lat else np.array([0.0])
        return {
            "offered": offered, "delivered": delivered, "held_or_lost_at_end": held,
            "held_on_affected_lanes": held_bad,
            "delivery_pct": round(100.0 * delivered / max(1, offered), 2),
            "mean_latency_cycles": round(float(la.mean()), 3),
            "p99_latency_cycles": round(float(np.percentile(la, 99)), 2),
            "rerouted_packets": len(rerouted_lat),
            "rerouted_mean_latency_cycles": round(float(np.mean(rerouted_lat)), 3) if rerouted_lat else None,
        }

    for kind in ("fault", "hot"):
        for nf in (1, 2):
            for mode in ("direct", "D", "P"):
                out[f"{kind}_{nf}_lanes_{mode}"] = run(mode, nf, kind)
    out["assumptions"] = {
        "lanes": NL, "cycles": CYC, "load_per_lane": 0.6, "direct_flight_cycles": 4,
        "detect_cycles": DETECT_CYC, "holdgate_cycles": HOLD_CYC, "bypass_extra_cycles": BYPASS_EXTRA_CYC,
        "P_return_extra_cycles": 1, "hotspot_service": "1 packet per 3 cycles",
        "seed": 11,
    }
    return out

# ============================================================================
# TEST 4. Full-chip combos, 256 and 2048 endpoints
# ============================================================================
def endpoints(nx, ny, nz, px=1.0, py=1.0, pz=PZ):
    pts = []
    for i, j, k in itertools.product(range(nx), range(ny), range(nz)):
        pts.append(((i - (nx - 1) / 2) * px, j * py, k * pz))
    return np.array(pts)

def w_pad(delta_d):
    has = (delta_d > 1.0).astype(float)
    return np.where(has > 0, delta_d / (PS_PER_MM * (1 + 4 * BEND_DELAY)), 0.0)

def test4(nx, ny, nz):
    pts = endpoints(nx, ny, nz)
    N = len(pts)
    setback = 1.0
    zmid = pts[:, 2].mean()
    apex = np.array([0.0, -setback, zmid])
    side = np.abs(pts[:, 0]); fwd = setback + pts[:, 1]; vert = np.abs(pts[:, 2])
    L_flat = side + fwd + vert
    c_flat = (side > 1e-12).astype(float) + 1.0
    v_flat = np.round(vert / PZ)
    d_flat = PS_PER_MM * L_flat * (1 + CORNER_DELAY * c_flat) + VIA_PS * v_flat
    e_flat = L_flat * (1 + CORNER_ENERGY * c_flat)
    L_cone = np.linalg.norm(pts - apex, axis=1)
    d_cone = PS_PER_MM * L_cone
    res = {}
    def put(name, L, d, e, skew_note=""):
        res[name] = {"mean_path_mm": float(np.mean(L)), "max_path_mm": float(np.max(L)),
                     "arrival_skew_ps": float(np.max(d) - np.min(d)), "mean_arrival_ps": float(np.mean(d)),
                     "wire_energy_proxy": float(np.sum(e)), "note": skew_note}
    put("Flat 90-deg T-bus", L_flat, d_flat, e_flat)
    put("Pure 3D Cone", L_cone, d_cone, L_cone)
    put("Full Balanced H-Tree", np.full(N, L_flat.max()), np.full(N, d_flat.max()), np.full(N, e_flat.max()))

    # cluster hubs: 2x2 lateral groups spanning all layers, hub at cluster centre mid-height (as sim_cone_htree_w.py)
    hubs = []
    idx = []
    for i, j, k in itertools.product(range(nx), range(ny), range(nz)):
        hubs.append((((2 * (i // 2) + 0.5) - (nx - 1) / 2), (2 * (j // 2) + 0.5), zmid))
        idx.append((i, j, k))
    hubs = np.array(hubs)
    L_trunk = np.linalg.norm(hubs - apex, axis=1)
    d_trunk = PS_PER_MM * L_trunk

    # local mini H (Manhattan) balanced, identical to sim_cone_htree_w.py
    L_locH = 0.5 + 0.5 + (nz - 1) * PZ / 2.0
    d_locH = PS_PER_MM * L_locH * (1 + CORNER_DELAY) + VIA_PS * round(((nz - 1) * PZ / 2.0) / PZ)
    e_locH = L_locH * (1 + CORNER_ENERGY)

    # local balanced 2D X-tree: diagonal planar 0.5*sqrt(2) + vertical, mild bends none (exact diagonal), pad to max delay
    dz_max = (nz - 1) * PZ / 2.0
    L_locX_far = 0.5 * math.sqrt(2) + dz_max
    d_locX = PS_PER_MM * L_locX_far + VIA_PS * round(dz_max / PZ)
    e_locX = L_locX_far  # balanced: every endpoint padded to farthest local delay; diagonal has no corner

    # local direct 3D X-hub star, balanced to farthest endpoint (same farthest distance as X-tree here,
    # because every 2x2 corner sits on a 45-deg diagonal)
    L_star = L_locX_far
    d_star = d_locX
    e_star = L_star

    def combo(name, Ll, dl, el, zones):
        if zones == "global":
            target = np.full(N, d_trunk.max())
        elif zones == "2zone":
            med = np.median(d_trunk)
            target = np.where(d_trunk <= med, d_trunk[d_trunk <= med].max(), d_trunk.max())
        else:
            target = d_trunk
        pad = w_pad(target - d_trunk) if zones else np.zeros(N)
        L = L_trunk + pad + Ll
        d = target + dl
        e = L_trunk + pad * (1 + 4 * BEND_ENERGY) + el
        note = {"global": "0 skew global", "2zone": "0 skew inside each zone; zones staggered", None: "no W; cone skew remains"}[zones]
        put(name, L, d, e, note)

    combo("Cone + Mini-H + Global W", L_locH, d_locH, e_locH, "global")
    combo("Cone + Mini-H + 2-Zone W", L_locH, d_locH, e_locH, "2zone")
    combo("Cone + Local 2D X-tree + Global W", L_locX_far, d_locX, e_locX, "global")
    combo("Cone + Local 2D X-tree + 2-Zone W", L_locX_far, d_locX, e_locX, "2zone")
    combo("Cone + Scaled 3D X-Hub (balanced) + Global W", L_star, d_star, e_star, "global")
    combo("Cone + Scaled 3D X-Hub (balanced) + 2-Zone W", L_star, d_star, e_star, "2zone")
    combo("Cone + Scaled 3D X-Hub (direct, unpadded)", 0, 0, 0, None)
    # fix direct unpadded: local direct lengths vary; recompute properly
    locL = []; locD = []
    for (i, j, k), h in zip(idx, hubs):
        p = pts[len(locL)]
        planar = math.hypot(p[0] - h[0], p[1] - h[1])
        dz = abs(p[2] - h[2])
        locL.append(planar + dz)
        locD.append(PS_PER_MM * (planar + dz) + VIA_PS * round(dz / PZ))
    locL = np.array(locL); locD = np.array(locD)
    L = L_trunk + locL; d = d_trunk + locD
    put("Cone + Scaled 3D X-Hub (direct, unpadded)", L, d, L, "not zero skew")
    # Full combo: cone + scaled 3D X-hub balanced + W + K/Y lane taps + gated D/P + hollow-hex pairings + 8-door exit
    # Lane taps and bypass are inside the endpoint cluster: add K tap overhead only on side lanes.
    # Model: 1/3 of endpoints are side lanes reached by a K angled tap; tap adds no length beyond the local spoke
    # if the spoke already ends at that lane. Count only the angled-junction bend.
    k_bend_d = PS_PER_MM * L_star * BEND_DELAY / 3.0
    k_bend_e = L_star * BEND_ENERGY / 3.0
    gate_d = 2.0  # gated bypass tap insertion, ps
    for zones, zn in (("global", "Global W"), ("2zone", "2-Zone W")):
        if zones == "global":
            target = np.full(N, d_trunk.max())
        else:
            med = np.median(d_trunk)
            target = np.where(d_trunk <= med, d_trunk[d_trunk <= med].max(), d_trunk.max())
        pad = w_pad(target - d_trunk)
        L = L_trunk + pad + L_star
        d = target + d_star + k_bend_d + gate_d
        e = L_trunk + pad * (1 + 4 * BEND_ENERGY) + e_star + k_bend_e + STUB
        put(f"FULL: Cone + Scaled 3D X-Hub + {zn} + K/Y taps + gated D/P + hollow-hex pairings + 8-door HoldGate exit",
            L, d, e, "0 skew global" if zones == "global" else "0 skew inside each zone")
    return res

STUB = 0.0  # set below per endpoint: 1% stub on local segment
STUB = 0.01 * (0.5 * math.sqrt(2) + 0.075)

def fmt_row(name, r):
    return (f"  {name:<92} | path={r['mean_path_mm']:7.3f} | max={r['max_path_mm']:7.3f} | "
            f"skew={r['arrival_skew_ps']:7.1f} | arrival={r['mean_arrival_ps']:7.1f} | energy={r['wire_energy_proxy']:9.1f}")

# ============================================================================
# TEST 5. Right-sized branch exits and dynamically morphing universal exits ()
# ============================================================================
def test5():
    global RECONF_CYC
    # Hub with 8 branch exits. Slice = 64 bits (assumed atomic micro-slice). Budget = 32 slices = 2048 bits.
    # Lane widths assumed: sub-1 rounding = 1 slice (64b), fast = 4 slices (256b), wide = 8 slices (512b).
    rng = np.random.default_rng(9004)
    E = 8
    BUDGET = 32
    W = {"sub1": 1, "fast": 4, "wide": 8}
    CYC = 6000
    PHASE = 500
    SW_DELAY_PS = 3.0        # assumed mux/switch insertion per morphing exit
    SW_ENERGY = 0.02         # assumed switch energy, fraction of one slice transfer
    RECONF_CYC = 0           # regrouping charged as switch delay/energy, not a lost cycle (sensitivity below sets 1)
    phases = [
        {"sub1": 0.70, "fast": 0.20, "wide": 0.10},
        {"sub1": 0.10, "fast": 0.70, "wide": 0.20},
        {"sub1": 0.10, "fast": 0.20, "wide": 0.70},
        {"sub1": 0.34, "fast": 0.33, "wide": 0.33},
    ]
    LOAD = 0.75  # offered transfers per exit per cycle

    def gen():
        req = []
        for t in range(CYC):
            ph = phases[(t // PHASE) % len(phases)]
            row = []
            for e in range(E):
                if rng.random() < LOAD:
                    r = rng.random(); acc = 0; kind = "wide"
                    for k, p in ph.items():
                        acc += p
                        if r < acc:
                            kind = k; break
                    row.append(kind)
                else:
                    row.append(None)
            req.append(row)
        return req
    req = gen()

    def run(mode):
        q = [[] for _ in range(E)]
        delivered_bits = 0; offered_bits = 0; transfers = 0
        waits = []
        slice_cycles_powered = 0
        switch_events = 0
        prev_w = [None] * E
        reconf_until = [0] * E
        # static right-sized assignment: exits fixed in proportion to average mix.
        # average share: sub1 .31, fast .36, wide .43 -> assign 3 sub1, 3 fast, 2 wide = 3+12+16 = 31 slices
        static_w = [1, 1, 1, 4, 4, 4, 8, 8]
        fixed_w = [BUDGET // E] * E   # 4 slices each = 256b, over-provisioned for sub-1, too small for wide
        for t in range(CYC):
            for e in range(E):
                if req[t][e]:
                    q[e].append((t, req[t][e]))
                    offered_bits += W[req[t][e]] * 64
            if mode == "fixed":
                widths = fixed_w
            elif mode == "static":
                widths = static_w
            else:
                # morph: give every waiting exit the width its head needs if the 32-slice pool allows;
                # if short, serve the longest-waiting heads first at full needed width.
                waiting = [e for e in range(E) if q[e]]
                need = {e: W[q[e][0][1]] for e in waiting}
                widths = [0] * E
                if sum(need.values()) <= BUDGET:
                    for e in waiting:
                        widths[e] = need[e]
                else:
                    pool = BUDGET
                    for e in sorted(waiting, key=lambda e: q[e][0][0]):
                        if need[e] <= pool:
                            widths[e] = need[e]
                            pool -= need[e]
            for e in range(E):
                w = widths[e]
                slice_cycles_powered += w
                if not q[e] or w <= 0:
                    continue
                if mode == "morph":
                    if prev_w[e] not in (None, 0) and w != 0 and prev_w[e] != w:
                        reconf_until[e] = t + RECONF_CYC
                        switch_events += 1
                    prev_w[e] = w
                    if RECONF_CYC and t < reconf_until[e]:
                        continue
                t0, kind = q[e][0][0], q[e][0][1]
                need = W[kind]
                if mode == "static" and need > w:
                    # wrong-size exit: cannot carry this class; reroute not modeled, so it waits for...
                    # honest: a static narrow exit serializes a wider transfer over several cycles only if
                    # the protocol allows width adaptation; a fixed-width exit does not. Count as blocked
                    # unless we allow serialization. Allow serialization: takes ceil(need / w) cycles.
                    pass
                cyc_needed = math.ceil(need / w)
                # serve multi-cycle transfers by countdown stored on the queue head
                head = q[e][0]
                if len(head) == 2:
                    q[e][0] = (t0, kind, cyc_needed)
                left = q[e][0][2] - 1
                if left <= 0:
                    q[e].pop(0)
                    delivered_bits += need * 64
                    transfers += 1
                    waits.append(t - t0 + 1)
                else:
                    q[e][0] = (t0, kind, left)
        backlog_bits = sum(W[x[1]] * 64 for qq in q for x in qq)
        wa = np.array(waits) if waits else np.array([0.0])
        extra_ps = SW_DELAY_PS if mode == "morph" else 0.0
        return {
            "offered_bits": offered_bits,
            "delivered_bits": delivered_bits,
            "delivered_pct_bits": round(100.0 * delivered_bits / offered_bits, 2),
            "backlog_bits_at_end": backlog_bits,
            "mean_wait_cycles": round(float(wa.mean()), 3),
            "p99_wait_cycles": round(float(np.percentile(wa, 99)), 2),
            "slice_cycles_powered": slice_cycles_powered,
            "switch_reconfig_events": switch_events,
            "extra_delay_ps_per_exit": extra_ps,
            "switch_energy_fraction": SW_ENERGY if mode == "morph" else 0.0,
        }
    res = {m: run(m) for m in ("fixed", "static", "morph")}
    RECONF_CYC = 1
    res["morph_if_regroup_costs_1_cycle"] = run("morph")
    RECONF_CYC = 0
    base = res["fixed"]["slice_cycles_powered"]
    for m in res:
        res[m]["powered_slice_cycles_vs_fixed"] = round(res[m]["slice_cycles_powered"] / base, 3)
    res["assumptions"] = {
        "exits": E, "slice_bits": 64, "budget_slices": BUDGET,
        "widths_slices": W, "cycles": CYC, "phase_cycles": PHASE, "load": LOAD,
        "fixed": "every exit 4 slices (256b): sub-1 over-served, wide needs 2 cycles",
        "static": "right-sized fixed exits: 3x1 + 3x4 + 2x8 slices; a transfer of another class is serialized over ceil(need/width) cycles",
        "morph": "slices ganged on demand from the 32-slice pool, each waiting exit gets its needed width if the pool allows, else longest-waiting first; regroup charged as 3 ps mux + 2% switch energy; sensitivity charges 1 lost cycle per regroup",
        "phases": phases,
    }
    return res

def main():
    P("BUNDLE 11 PRIVATE BENCHMARK: 3D INTERSECTING-X HUB + MODULAR GEOMETRIC ROUTING HYBRIDS")
    P("project -, Dec 27, 2026. First-order modeled numbers, not taped-out silicon, not measured.")
    P("Civilian commercial/industrial compute only.")
    P("Constants: 100 ps/mm; 90-deg corner +5% delay/+3% energy; via 2 ps/layer; mild bend +1.5% delay/+1% energy;")
    P("pitch 1.0 mm lateral, 0.05 mm layer. Energy proxy = per-endpoint path sum (same convention as earlier Bundle 11 sims).")
    P("")
    P("=" * 100)
    P("TEST 1. LOCAL HUB SHOOTOUT")
    t1 = test1()
    RES["test1"] = t1
    for cname, c in t1.items():
        m = c["_meta"]
        P(f"--- cluster {cname} ({m['endpoints']} endpoints), hub via landings if vertical fanout is centralised: {m['hub_via_landings_if_centralised']}")
        for k, r in c.items():
            if k.startswith("_"):
                continue
            P(f"  {k}")
            P(f"     mean_path={r['mean_path_mm']:.4f} mm max_path={r['max_path_mm']:.4f} mm skew={r['arrival_skew_ps']:.1f} ps "
              f"mean_arrival={r['mean_arrival_ps']:.1f} ps energy={r['wire_energy_proxy']:.3f} mean_hops_from_hub={r['mean_hops_from_hub']:.2f}")
            for kk in ("raw_skew_before_padding_ps", "raw_skew_ps", "padding_wire_mm_sum", "unpadded_mean_path_mm",
                       "balanced_mean_path_mm", "balanced_energy_proxy", "balanced_arrival_ps",
                       "ideal_3D_straight_lower_bound_mean_mm", "ideal_3D_straight_saving_vs_feasible_pct", "sub_hubs"):
                if kk in r:
                    P(f"     {kk}={r[kk]:.4f}" if isinstance(r[kk], float) else f"     {kk}={r[kk]}")
            if "hub_spokes" in r:
                P(f"     hub_spokes={r['hub_spokes']} hub_vias={r['hub_vias']} tracks_around_keepout={r['tracks_around_keepout']} "
                  f"via_sites_in_keepout={r['via_sites_in_keepout']} track_use_1wire={r['track_use_1wire']} "
                  f"track_use_wide512={r['track_use_wide512']} via_use_1wire={r['via_use_1wire']} via_use_wide512={r['via_use_wide512']}")
            if "top_hub" in r:
                for lab in ("top_hub", "each_sub_hub"):
                    h = r[lab]
                    P(f"     {lab}: spokes={h['hub_spokes']} vias={h['hub_vias']} track_use_1wire={h['track_use_1wire']} "
                      f"track_use_wide512={h['track_use_wide512']} via_use_1wire={h['via_use_1wire']} via_use_wide512={h['via_use_wide512']}")
    P("  Assumptions for congestion: keep-out radius 0.050 mm, track pitch 0.001 mm, via landing pitch 0.010 mm.")
    P("  Use > 1.0 means the hub centre cannot fit the wires/vias inside the keep-out; congestion has started.")
    P("")
    P("=" * 100)
    P("TEST 2. LANE-SPLIT GEOMETRY (fast + sub-1 rounding + wide 512b+)")
    t2 = test2()
    RES["test2"] = t2
    for lname, lr in t2.items():
        P(f"--- {lname}")
        for k, r in lr.items():
            if "per_lane_path_mm" in r:
                P(f"  {k:<38} mean_path={r['mean_path_mm']:.4f} mm total_wire={r['total_wire_mm']:.4f} mm skew={r['arrival_skew_ps']:.1f} ps "
                  f"mean_arrival={r['mean_arrival_ps']:.1f} ps fast_lane={r['fast_lane_arrival_ps']:.1f} ps energy={r['wire_energy_proxy']:.4f}")
                P(f"     paths={r['per_lane_path_mm']} arrivals={r['per_lane_arrival_ps']}")
                if "branch_angles_deg" in r:
                    P(f"     junction={r['junction']} branch_angles_deg={r['branch_angles_deg']}")
            else:
                P(f"  {k:<38} arrival={r['mean_arrival_ps']:.1f} ps skew=0.0 ps ({r['note']})")
    P("")
    P("=" * 100)
    P("TEST 3. DIRECT vs POWER-GATED D/P FAULT-BYPASS / HOLDGATE RETRY")
    t3 = test3()
    RES["test3"] = t3
    n = t3["normal_mode"]
    for k, v in n.items():
        P(f"  normal {k} = {v:.3f}" if isinstance(v, float) else f"  normal {k} = {v}")
    for k, v in t3.items():
        if k in ("normal_mode", "assumptions"):
            continue
        P(f"  {k:<28} offered={v['offered']} delivered={v['delivered']} held_or_lost={v['held_or_lost_at_end']} "
          f"delivery={v['delivery_pct']}% mean_lat={v['mean_latency_cycles']} cyc p99={v['p99_latency_cycles']} cyc")
    P(f"  assumptions: {t3['assumptions']}")
    P("")
    P("=" * 100)
    P("TEST 4. FULL-CHIP COMBOS AND HYBRIDS")
    t4 = {}
    for label, (nx, ny, nz) in (("256 endpoints 8x8x4", (8, 8, 4)), ("2048 endpoints 16x16x8", (16, 16, 8))):
        r = test4(nx, ny, nz)
        t4[label] = r
        P(f"--- {label}")
        for k, v in r.items():
            P(fmt_row(k, v) + f" | {v['note']}")
        base_h = r["Full Balanced H-Tree"]
        base_mh = r["Cone + Mini-H + Global W"]
        for k, v in r.items():
            if k.startswith(("Cone + Local 2D X", "Cone + Scaled", "FULL")):
                P(f"     {k}: vs Full H-Tree energy {pct(v['wire_energy_proxy'], base_h['wire_energy_proxy']):+.1f}%, "
                  f"path {pct(v['mean_path_mm'], base_h['mean_path_mm']):+.1f}%, arrival {pct(v['mean_arrival_ps'], base_h['mean_arrival_ps']):+.1f}%; "
                  f"vs Cone+Mini-H+Global W energy {pct(v['wire_energy_proxy'], base_mh['wire_energy_proxy']):+.1f}%, "
                  f"arrival {pct(v['mean_arrival_ps'], base_mh['mean_arrival_ps']):+.1f}%")
    RES["test4"] = t4
    P("")
    P("=" * 100)
    P("TEST 5. RIGHT-SIZED BRANCH EXITS vs DYNAMICALLY MORPHING UNIVERSAL EXITS ()")
    t5r = test5()
    RES["test5"] = t5r
    for m in ("fixed", "static", "morph", "morph_if_regroup_costs_1_cycle"):
        r = t5r[m]
        P(f"  {m:<7} delivered_bits={r['delivered_bits']}/{r['offered_bits']} ({r['delivered_pct_bits']}%) backlog_bits={r['backlog_bits_at_end']} "
          f"mean_wait={r['mean_wait_cycles']} cyc p99_wait={r['p99_wait_cycles']} cyc powered_slice_cycles={r['slice_cycles_powered']} "
          f"(x{r['powered_slice_cycles_vs_fixed']} of fixed) reconfig_events={r['switch_reconfig_events']} extra_delay={r['extra_delay_ps_per_exit']} ps")
    P(f"  assumptions: {t5r['assumptions']}")
    txt = "\n".join(OUT) + "\n"
    with open(os.path.join(HERE, "BENCHMARK-3D-XHUB-HYBRIDS.txt"), "w") as f:
        f.write(txt)
    with open(os.path.join(HERE, "BENCHMARK-3D-XHUB-HYBRIDS.json"), "w") as f:
        json.dump(RES, f, indent=2)
    print(txt)

if __name__ == "__main__":
    main()
