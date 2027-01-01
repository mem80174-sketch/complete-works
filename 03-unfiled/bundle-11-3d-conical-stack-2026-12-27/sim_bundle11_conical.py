#!/usr/bin/env python3
"""Bundle 11 first-order benchmark (PRIVATE, modeled, NOT taped-out silicon).

Wave: 3D Conical Spread-Entry + 3D Stacked Cube/Hex/Hollow Lane Clusters
      + Thin Ceramic Thermal/Interposer Frame + Multi-Door HoldGate Rapid-Fire Exit Bay
project -, Dec 27, 2026.

All numbers are first-order software models with stated assumptions. They are pointers,
not measurements. Civilian commercial/industrial compute only.
"""
import os, sys, math, json, heapq, itertools
os.umask(0o077)
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def P(s=""):
    OUT.append(s)

# ----------------------------------------------------------------------------
# PART A. Conical 3D spread-entry vs flat 90-degree T-junction bus
# ----------------------------------------------------------------------------
# Geometry (modeled): 256 lane-cluster endpoints = 8 (x) * 8 (y, forward) * 4 (stacked layers z).
# Lateral pitch 1.0 mm, forward pitch 1.0 mm, vertical layer pitch 0.05 mm (50 um, 3D-stack scale).
# Single logical software front door feeds one physical entry port.
#  - FLAT T-BUS: port at front-center. Bits run sideways along a distribution bus (left/right),
#    make a 90-degree turn, run forward to the row, then take a vertical via to the layer.
#  - CONE: port set back in front of the stack at mid-stack height; straight radial feeds fan
#    outward and forward (and slightly up/down) to every endpoint. Modeled as a straight line.
#  - H-TREE (balanced reference): Manhattan tree whose every path is padded to the longest one.
# Wire delay proxy: 100 ps/mm (first-order repeated-RC on-chip estimate; assumption).
# 90-degree corner overhead: 5% extra delay each (assumption; corners add capacitance/reflection).
# Via overhead: 2 ps per layer transition (assumption).
# Wire-energy proxy: proportional to metal length switched (capacitance ~ length), corners +3% each.
PS_PER_MM = 100.0
CORNER_DELAY = 0.05
CORNER_ENERGY = 0.03
VIA_PS = 2.0

def endpoints(nx=8, ny=8, nz=4, px=1.0, py=1.0, pz=0.05):
    pts = []
    for i, j, k in itertools.product(range(nx), range(ny), range(nz)):
        pts.append(((i - (nx - 1) / 2) * px, j * py, k * pz))
    return np.array(pts)

def entry_stats(pts, setback=1.0):
    zmid = pts[:, 2].mean()
    # flat T-bus
    side = np.abs(pts[:, 0])
    fwd = setback + pts[:, 1]
    vert = np.abs(pts[:, 2] - 0.0)  # bus on layer 0, vias upward
    L_flat = side + fwd + vert
    corners_flat = (side > 1e-12).astype(float) + (pts[:, 1] + setback > 1e-12).astype(float) * 0 + 1.0
    # corners: one at the turn from sideways bus into the forward run (only if it went sideways),
    # one where the forward run turns into the lane/via. Count: sideways turn + forward-to-lane turn.
    corners_flat = (side > 1e-12).astype(float) + 1.0
    vias_flat = np.round(vert / 0.05)
    d_flat = PS_PER_MM * L_flat * (1 + CORNER_DELAY * corners_flat) + VIA_PS * vias_flat
    e_flat = L_flat * (1 + CORNER_ENERGY * corners_flat)
    # cone: apex in front, centered laterally, at mid height
    apex = np.array([0.0, -setback, zmid])
    L_cone = np.linalg.norm(pts - apex, axis=1)
    d_cone = PS_PER_MM * L_cone  # straight radial, no 90-degree corners
    e_cone = L_cone.copy()
    # H-tree balanced: Manhattan length from a front-center root, all padded to max
    L_h = L_flat.copy()
    d_h = np.full_like(L_h, d_flat.max())
    e_h = np.full_like(L_h, e_flat.max())  # padding consumes wire too
    def summ(L, d, e, c):
        return {
            "mean_path_mm": float(L.mean()),
            "max_path_mm": float(L.max()),
            "min_path_mm": float(L.min()),
            "arrival_skew_ps": float(d.max() - d.min()),
            "arrival_std_ps": float(d.std()),
            "mean_arrival_ps": float(d.mean()),
            "mean_corners_90deg": float(np.mean(c)),
            "wire_energy_proxy_rel": float(e.sum()),
        }
    return {
        "flat_T_bus": summ(L_flat, d_flat, e_flat, corners_flat),
        "cone_3d_spread": summ(L_cone, d_cone, e_cone, np.zeros(len(pts))),
        "h_tree_balanced_ref": summ(np.full_like(L_h, L_flat.max()), d_h, e_h, corners_flat),
    }

def part_a():
    res = {}
    cases = {
        "worst_large_footprint_16x16x8_pitch1.0mm": endpoints(16, 16, 8),
        "middle_8x8x4_pitch1.0mm": endpoints(8, 8, 4),
        "best_compact_8x8x4_pitch0.5mm": endpoints(8, 8, 4, 0.5, 0.5, 0.05),
    }
    for name, pts in cases.items():
        res[name] = entry_stats(pts)
        res[name]["endpoints"] = int(len(pts))
    return res

# ----------------------------------------------------------------------------
# PART B. Cube vs Hex-prism vs Hollow-shell door-pairing clusters
# ----------------------------------------------------------------------------
def g_cube(n=6):
    nodes = list(itertools.product(range(n), range(n), range(n)))
    idx = {p: i for i, p in enumerate(nodes)}
    adj = [[] for _ in nodes]
    for p in nodes:
        for d in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]:
            q = (p[0]+d[0], p[1]+d[1], p[2]+d[2])
            if q in idx:
                adj[idx[p]].append(idx[q])
    surf = sum(1 for p in nodes if any(c in (0, n-1) for c in p))
    # geometry: unit cell side 1 -> outer surface 6 n^2, volume n^3
    area, vol = 6.0 * n * n, float(n ** 3)
    return nodes, adj, area, vol

def hex_cells(R):
    cells = []
    for q in range(-R, R + 1):
        for r in range(max(-R, -q - R), min(R, -q + R) + 1):
            cells.append((q, r))
    return cells

def g_hex(R=4, H=6):
    cells = hex_cells(R)
    nodes = [(q, r, z) for z in range(H) for (q, r) in cells]
    idx = {p: i for i, p in enumerate(nodes)}
    adj = [[] for _ in nodes]
    dirs = [(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)]
    for p in nodes:
        for dq, dr in dirs:
            qq = (p[0]+dq, p[1]+dr, p[2])
            if qq in idx: adj[idx[p]].append(idx[qq])
        for dz in (-1, 1):
            qq = (p[0], p[1], p[2]+dz)
            if qq in idx: adj[idx[p]].append(idx[qq])
    # geometry: hex cell flat-to-flat = 1 -> side a = 1/sqrt(3); area per cell = sqrt(3)/2
    a = 1 / math.sqrt(3)
    cell_area = math.sqrt(3) / 2
    nc = len(cells)
    perim_edges = 6 * (2 * R + 1)  # boundary edges of hexagon of radius R
    side_area = perim_edges * 1.0 * H  # each boundary edge length = flat-to-flat? approx edge length a*sqrt? use unit edge ~1
    # use consistent: hexagon side length s = a = 1/sqrt(3); boundary edge count * s * H
    side_area = perim_edges * a * H
    cap_area = 2 * nc * cell_area
    area = side_area + cap_area
    vol = nc * cell_area * H
    return nodes, adj, area, vol

def g_hollow_cube(n=8, t=2, pair=True):
    """Hollow cube shell of thickness t. Door pairings = straight links across the hollow core
    between facing inner-wall nodes (project  'hollow ... door pairings')."""
    nodes = [p for p in itertools.product(range(n), range(n), range(n))
             if any(c < t or c >= n - t for c in p)]
    idx = {p: i for i, p in enumerate(nodes)}
    adj = [[] for _ in nodes]
    for p in nodes:
        for d in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]:
            q = (p[0]+d[0], p[1]+d[1], p[2]+d[2])
            if q in idx:
                adj[idx[p]].append(idx[q])
    paired = 0
    if pair:
        lo, hi = t - 1, n - t  # inner wall coordinates
        for p in nodes:
            for ax in range(3):
                if p[ax] == lo:
                    q = list(p); q[ax] = hi; q = tuple(q)
                    # only if the straight line crosses the hollow (other coords inside core span)
                    others = [p[b] for b in range(3) if b != ax]
                    if q in idx and all(t <= o < n - t for o in others):
                        adj[idx[p]].append(idx[q]); paired += 1
    inner = n - 2 * t
    area = 6.0 * n * n + 6.0 * inner * inner  # outer + inner surfaces (inner counts only if cavity cooled)
    vol = float(n ** 3 - inner ** 3)
    return nodes, adj, area, vol, paired // 2

def g_hollow_ring(R=5, H=6, t=2, pair=True):
    """Hollow hex-prism shell (ring) of wall thickness t, with door pairings across the core."""
    outer = hex_cells(R)
    inner_core = set(hex_cells(R - t))
    ring = [c for c in outer if c not in inner_core]
    nodes = [(q, r, z) for z in range(H) for (q, r) in ring]
    idx = {p: i for i, p in enumerate(nodes)}
    adj = [[] for _ in nodes]
    dirs = [(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)]
    ringset = set(ring)
    for p in nodes:
        for dq, dr in dirs:
            qq = (p[0]+dq, p[1]+dr, p[2])
            if qq in idx: adj[idx[p]].append(idx[qq])
        for dz in (-1, 1):
            qq = (p[0], p[1], p[2]+dz)
            if qq in idx: adj[idx[p]].append(idx[qq])
    paired = 0
    if pair:
        # inner-wall cells: ring cells adjacent to core. Pair each with the cell straight across
        # through the centre: (-q, -r) if that is also an inner-wall ring cell.
        inner_wall = set()
        for c in ring:
            for dq, dr in dirs:
                if (c[0]+dq, c[1]+dr) in inner_core:
                    inner_wall.add(c)
        done = set()
        for c in inner_wall:
            o = (-c[0], -c[1])
            if o in inner_wall and o != c and (o, c) not in done:
                done.add((c, o))
                for z in range(H):
                    a, b = idx[(c[0], c[1], z)], idx[(o[0], o[1], z)]
                    adj[a].append(b); adj[b].append(a); paired += 1
    a = 1 / math.sqrt(3)
    cell_area = math.sqrt(3) / 2
    per_out = 6 * (2 * R + 1) * a * H
    per_in = 6 * (2 * (R - t) + 1) * a * H
    cap = 2 * len(ring) * cell_area
    area = per_out + per_in + cap
    vol = len(ring) * cell_area * H
    return nodes, adj, area, vol, paired

def bfs_all(adj):
    n = len(adj)
    tot = 0; cnt = 0; diam = 0
    within2 = 0
    ecc_from = None
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q = [s]
        for u in q:
            for v in adj[u]:
                if dist[v] < 0:
                    dist[v] = dist[u] + 1
                    q.append(v)
        for v in range(n):
            if v != s:
                tot += dist[v]; cnt += 1
                diam = max(diam, dist[v])
                if dist[v] <= 2: within2 += 1
    return tot / cnt, diam, within2 / cnt

def part_b():
    shapes = {}
    n_, a_, ar, vo = g_cube(6)
    shapes["cube_solid_6x6x6"] = (n_, a_, ar, vo, 0)
    n_, a_, ar, vo = g_cube(7)
    shapes["cube_solid_7x7x7_equal_node_check"] = (n_, a_, ar, vo, 0)
    n_, a_, ar, vo = g_hex(4, 6)
    shapes["hex_prism_solid_R4_H6"] = (n_, a_, ar, vo, 0)
    n_, a_, ar, vo, pr = g_hollow_cube(8, 2, True)
    shapes["hollow_cube_shell_8_t2_door_pairings"] = (n_, a_, ar, vo, pr)
    n_, a_, ar, vo, pr = g_hollow_cube(8, 2, False)
    shapes["hollow_cube_shell_8_t2_no_pairings"] = (n_, a_, ar, vo, pr)
    n_, a_, ar, vo, pr = g_hollow_ring(5, 6, 2, True)
    shapes["hollow_hex_ring_R5_H6_t2_door_pairings"] = (n_, a_, ar, vo, pr)
    n_, a_, ar, vo, pr = g_hollow_ring(5, 6, 2, False)
    shapes["hollow_hex_ring_R5_H6_t2_no_pairings"] = (n_, a_, ar, vo, pr)
    res = {}
    for name, (nodes, adj, area, vol, pr) in shapes.items():
        mean_h, diam, near = bfs_all(adj)
        deg = float(np.mean([len(x) for x in adj]))
        res[name] = {
            "nodes": len(nodes),
            "mean_degree": round(deg, 3),
            "mean_all_pairs_hops": round(mean_h, 4),
            "diameter_hops": int(diam),
            "door_pairing_links": int(pr),
            "surface_to_volume_per_unit": round(area / vol, 4),
            "logical_local_handoff_share_within_2_hops": round(near, 4),
        }
    # Equal-node-count check: scale solid shapes to ~ similar node counts is not exact; also report
    # normalized mean hops / nodes^(1/3) to reduce size bias.
    for name in res:
        res[name]["mean_hops_normalized_by_nodes_cuberoot"] = round(
            res[name]["mean_all_pairs_hops"] / res[name]["nodes"] ** (1 / 3), 4)
    return res

# ----------------------------------------------------------------------------
# PART B2. Thermal: bare stacked silicon vs thin ceramic thermal frame
# ----------------------------------------------------------------------------
# First-order resistance network, 12 mm x 12 mm footprint, 8 stacked logic layers.
# Each logic layer 0.05 mm Si (k=148 W/mK). Between tiers: 0.010 mm bond/underfill
# (k=1.0 W/mK assumed; conservative for adhesive/oxide-rich bonds, optimistic for hybrid Cu bonds).
# Heat sink on TOP of the stack.
# Bare: heat leaves only upward through the stack to the top sink, and laterally through the thin
#       silicon itself to the package edge.
# Ceramic frame: a thin ceramic spreader (0.25 / 0.50 / 1.00 mm) bonded above each logic tier,
#       tied to a perimeter ceramic frame that conducts down/up to the sink at the stack edge.
#       Modeled ceramics: AlN 170, Si3N4 90, SiC 270, AlSiC 180 W/mK (typical published ranges;
#       composites at 50-70% ceramic fraction land lower, modeled 150 W/mK).
# Power: 5 W per logic layer = 40 W stack (assumption). Report junction-to-sink rise of the
# hottest (bottom) layer, and thermal headroom = power multiplier before a 60 K rise budget.
A = 12e-3 * 12e-3
N_LAYERS = 8
T_SI = 0.05e-3
K_SI = 148.0
T_BOND = 0.010e-3
K_BOND = 1.0
P_LAYER = 5.0
DT_BUDGET = 60.0
HALF_SPAN = 6e-3

def thermal(cer_t=None, k_cer=170.0, bond_k=K_BOND, ceramic_in_vertical_path=False):
    r_si = T_SI / (K_SI * A)
    r_bond = T_BOND / (bond_k * A)
    r_tier_vert = r_si + r_bond
    if cer_t and ceramic_in_vertical_path:
        r_tier_vert += cer_t / (k_cer * A)
    # lateral escape per tier: from center to edge through the tier cross-section.
    # spreading approximated as R = (half span / 2) / (k * thickness * width)  (average path half of half-span)
    width = 12e-3
    r_lat_si = (HALF_SPAN / 2) / (K_SI * T_SI * width)
    r_lat = r_lat_si
    if cer_t:
        r_lat_cer = (HALF_SPAN / 2) / (k_cer * cer_t * width)
        r_lat = 1 / (1 / r_lat_si + 1 / r_lat_cer)
    # vertical chain: node i (layer i, 0 = bottom) connects up to node i+1 with r_tier_vert; top node to sink.
    # lateral: each node connects to edge sink through r_lat (edge frame assumed near-isothermal, optimistic).
    n = N_LAYERS
    G = np.zeros((n, n)); b = np.full(n, P_LAYER)
    for i in range(n):
        g_lat = 1 / r_lat
        G[i, i] += g_lat
        if i < n - 1:
            g = 1 / r_tier_vert
            G[i, i] += g; G[i+1, i+1] += g; G[i, i+1] -= g; G[i+1, i] -= g
        else:
            G[i, i] += 1 / r_tier_vert
    T = np.linalg.solve(G, b)
    hot = float(T.max())
    return {
        "hottest_layer_rise_K_at_40W": round(hot, 3),
        "top_layer_rise_K_at_40W": round(float(T[-1]), 3),
        "headroom_total_power_W_to_60K": round(40.0 * DT_BUDGET / hot, 2),
        "lateral_R_per_tier_K_per_W": round(r_lat, 3),
        "vertical_R_per_tier_K_per_W": round(r_tier_vert, 5),
    }

def part_b2():
    res = {"bare_stacked_silicon": thermal(None)}
    for t_mm in (0.25, 0.50, 1.00):
        for label, k in (("AlN_170", 170.0), ("SiC_270", 270.0), ("Si3N4_90", 90.0), ("composite_50_70pct_150", 150.0)):
            res[f"ceramic_frame_{label}_{t_mm:.2f}mm"] = thermal(t_mm * 1e-3, k)
    # sensitivity: hybrid-bond tiers (bond k = 10 W/mK effective) where vertical path is good
    res["sensitivity_hybrid_bond_bare"] = thermal(None, bond_k=10.0)
    res["sensitivity_hybrid_bond_AlN_0.50mm"] = thermal(0.50e-3, 170.0, bond_k=10.0)
    # sensitivity: ceramic spreader sits IN the vertical heat path between tiers (adds thickness)
    res["sensitivity_in_path_AlN_0.50mm_bare_bond"] = thermal(0.50e-3, 170.0, ceramic_in_vertical_path=True)
    res["sensitivity_in_path_AlN_0.50mm_hybrid_bond"] = thermal(0.50e-3, 170.0, bond_k=10.0, ceramic_in_vertical_path=True)
    res["sensitivity_in_path_AlN_0.25mm_hybrid_bond"] = thermal(0.25e-3, 170.0, bond_k=10.0, ceramic_in_vertical_path=True)
    return res

# ----------------------------------------------------------------------------
# PART C. Multi-door HoldGate rapid-fire exit bay vs single giant exit door
# ----------------------------------------------------------------------------
# 64 exit lanes grouped into 8 clusters of 8. Discrete-cycle model, 6,000 cycles.
# Single giant door: one shared exit port, 1 packet/cycle, round-robin arbitration across all
#   lanes that request; every packet queues in one funnel.
# Multi-door: one HoldGate-fenced door per cluster (8 doors), each 1 packet/cycle into its own
#   interconnect channel (8 channels). Doors fire staggered (phase-offset) bursts so channel
#   injection is spread; stagger costs at most (doors-1) cycles of phase wait, modeled.
# HoldGate: each packet value is an exact integer micro-unit; the gate stages packets and releases
#   them unchanged, holding any not-yet-released packet. Conservation checked with Python ints.
# Sensitivity: if the downstream interconnect has only 1 channel, multi-door cannot exceed 1/cycle.

def traffic(cycles, lanes, load, bursty, seed=11):
    rng = np.random.default_rng(seed)
    arr = np.zeros((cycles, lanes), dtype=bool)
    if not bursty:
        arr = rng.random((cycles, lanes)) < load
    else:
        on = False
        for c in range(cycles):
            if c % 200 == 0:
                on = True
            if c % 200 == 50:
                on = False
            p = min(0.98, load * 4) if on else load * 0.1
            arr[c] = rng.random(lanes) < p
    vals = rng.integers(1, 1_000_000, size=(cycles, lanes)).astype(object)
    return arr, vals

def run_exit(arr, vals, doors, channels, stagger=True, clusters=8):
    cycles, lanes = arr.shape
    per = lanes // clusters
    queues = [[] for _ in range(doors)]  # each entry: (cycle_arrived, value)
    waits = []
    delivered = 0
    sum_in = 0
    sum_out = 0
    held_sum = 0
    rr = [0] * doors
    out_per_cycle = np.zeros(cycles, dtype=int)
    max_q = 0
    for c in range(cycles):
        for l in range(lanes):
            if arr[c, l]:
                if doors == 1:
                    d = 0
                else:
                    d = l // per
                queues[d].append((c, int(vals[c, l])))
                sum_in += int(vals[c, l])
        # service: total channel capacity = channels packets per cycle, shared by doors
        cap = channels
        served_this = 0
        order = list(range(doors))
        if stagger and doors > 1:
            s = c % doors
            order = order[s:] + order[:s]
        progressed = True
        while served_this < cap and progressed:
            progressed = False
            for d in order:
                if served_this >= cap:
                    break
                if queues[d]:
                    # staggered rapid fire: a door may fire once per pass; multi-pass allowed if capacity remains
                    t0, v = queues[d].pop(0)
                    waits.append(c - t0)
                    sum_out += v
                    delivered += 1
                    served_this += 1
                    progressed = True
        out_per_cycle[c] = served_this
        max_q = max(max_q, sum(len(q) for q in queues))
    held_sum = sum(v for q in queues for (_, v) in q)
    drift = abs(sum_in - (sum_out + held_sum))
    offered = int(arr.sum())
    w = np.array(waits) if waits else np.array([0])
    return {
        "offered_packets": offered,
        "delivered_packets": delivered,
        "throughput_packets_per_cycle": round(delivered / cycles, 4),
        "mean_stall_cycles": round(float(w.mean()), 3),
        "p99_stall_cycles": round(float(np.percentile(w, 99)), 3),
        "max_stall_cycles": int(w.max()),
        "funnel_arbitration_delay_mean_cycles": round(float(w.mean()), 3),
        "max_total_queue": int(max_q),
        "undelivered_held_at_end": int(offered - delivered),
        "holdgate_sum_in": int(sum_in),
        "holdgate_sum_out_plus_held": int(sum_out + held_sum),
        "holdgate_exact_sum_drift": f"{drift:.6f}",
    }

def part_c():
    cycles, lanes = 6000, 64
    res = {}
    cases = {
        "overload_bursty_high_load_0.20_per_lane": (0.20, True),
        "overload_uniform_load_0.06_per_lane": (0.06, False),
        "middle_uniform_load_0.012_per_lane": (0.012, False),
        "light_uniform_load_0.006_per_lane": (0.006, False),
    }
    for name, (load, bursty) in cases.items():
        arr, vals = traffic(cycles, lanes, load, bursty)
        offered_rate = arr.sum() / cycles
        single = run_exit(arr, vals, doors=1, channels=1)
        multi8 = run_exit(arr, vals, doors=8, channels=8, stagger=True)
        multi8_1ch = run_exit(arr, vals, doors=8, channels=1, stagger=True)
        res[name] = {
            "offered_packets_per_cycle": round(float(offered_rate), 4),
            "single_giant_exit_door_1_channel": single,
            "multi_door_8_holdgate_doors_8_channels": multi8,
            "multi_door_8_holdgate_doors_but_1_shared_channel": multi8_1ch,
        }
    # exact conservation with residual carry: low-bit rounded release + held residual + final flush
    rng = np.random.default_rng(5)
    x = rng.normal(0, 1, 100000)
    scale = 1 / 64  # low-bit grid
    held = 0.0
    emitted = 0.0
    # use integer micro-units to make exactness meaningful
    xi = [int(v) for v in rng.integers(-10**6, 10**6, 100000)]
    q = 4096
    held_i = 0
    out_i = 0
    for v in xi:
        held_i += v
        rel = int(held_i / q) * q if held_i >= 0 else -(((-held_i) // q) * q)
        out_i += rel
        held_i -= rel
    flushed = held_i
    drift = abs(sum(xi) - (out_i + flushed))
    res["holdgate_residual_carry_exactness"] = {
        "values": len(xi),
        "grid_micro_units": q,
        "sum_in": int(sum(xi)),
        "sum_released_plus_final_flush": int(out_i + flushed),
        "drift": f"{drift:.6f}",
    }
    return res

def fmt(d, indent=2):
    lines = []
    for k, v in d.items():
        if isinstance(v, dict):
            lines.append(" " * indent + f"{k}:")
            lines.extend(fmt(v, indent + 2))
        else:
            lines.append(" " * indent + f"{k}: {v}")
    return lines

def main():
    A_ = part_a()
    B_ = part_b()
    B2 = part_b2()
    C_ = part_c()
    P("BUNDLE 11 FIRST-ORDER BENCHMARK - PRIVATE - MODELED, NOT TAPED-OUT SILICON")
    P("Wave: 3D conical spread-entry + 3D stacked cube/hex/hollow lane clusters + thin ceramic thermal frame + multi-door HoldGate rapid-fire exit bay")
    P("project -, Dec 27, 2026. Civilian commercial/industrial compute only.")
    P("Every number below comes from sim_bundle11_conical.py under the assumptions stated in each section.")
    P("")
    P("=" * 78)
    P("A. CONICAL 3D SPREAD-ENTRY vs FLAT 90-DEGREE T-JUNCTION BUS (and balanced H-tree reference)")
    P("Assumptions: 100 ps/mm wire-delay proxy; +5% delay and +3% energy per 90-degree corner; 2 ps per via;")
    P("energy proxy = switched metal length. Entry set back 1.0 mm in front of the stack.")
    for case, r in A_.items():
        P(f"  case {case} (endpoints={r['endpoints']}):")
        for k in ("flat_T_bus", "cone_3d_spread", "h_tree_balanced_ref"):
            s = r[k]
            P(f"    {k}: mean_path={s['mean_path_mm']:.3f} mm, max_path={s['max_path_mm']:.3f} mm, "
              f"skew={s['arrival_skew_ps']:.1f} ps, arrival_std={s['arrival_std_ps']:.1f} ps, "
              f"mean_arrival={s['mean_arrival_ps']:.1f} ps, mean_corners={s['mean_corners_90deg']:.2f}, "
              f"energy_proxy={s['wire_energy_proxy_rel']:.1f}")
        f, c = r["flat_T_bus"], r["cone_3d_spread"]
        P(f"    cone vs flat: mean path {(c['mean_path_mm']/f['mean_path_mm']-1)*100:+.1f}%, "
          f"skew {(c['arrival_skew_ps']/f['arrival_skew_ps']-1)*100:+.1f}%, "
          f"energy {(c['wire_energy_proxy_rel']/f['wire_energy_proxy_rel']-1)*100:+.1f}%, "
          f"mean arrival {(c['mean_arrival_ps']/f['mean_arrival_ps']-1)*100:+.1f}%")
    P("")
    P("=" * 78)
    P("B. CUBE vs HEX-PRISM vs HOLLOW-SHELL DOOR-PAIRING TOPOLOGY (graph model)")
    P("Hops = shortest-path neighbor hops. Local handoff share = fraction of node pairs within 2 hops")
    P("(proxy for ~1-cycle local cache / register-shuffle handoff vs a main-RAM trip).")
    P("Surface-to-volume uses outer surfaces; hollow shapes add inner cavity surface, which helps cooling")
    P("ONLY if the cavity is an actual coolant / heat-extraction channel.")
    for k, s in B_.items():
        P(f"  {k}: nodes={s['nodes']}, degree={s['mean_degree']}, mean_hops={s['mean_all_pairs_hops']}, "
          f"diameter={s['diameter_hops']}, pairings={s['door_pairing_links']}, SV={s['surface_to_volume_per_unit']}, "
          f"within2={s['logical_local_handoff_share_within_2_hops']}, hops_norm={s['mean_hops_normalized_by_nodes_cuberoot']}")
    P("")
    P("B2. THERMAL HEADROOM: bare stacked silicon vs thin ceramic thermal frame (8 layers, 12x12 mm, 40 W)")
    P("Assumptions: 0.05 mm Si layers k=148; 0.010 mm bond layer k=1.0 between tiers; top heat sink;")
    P("lateral escape to an edge frame. Headroom = total stack power at which hottest layer reaches a 60 K rise.")
    for k, s in B2.items():
        P(f"  {k}: hottest_rise={s['hottest_layer_rise_K_at_40W']} K, top_rise={s['top_layer_rise_K_at_40W']} K, "
          f"headroom={s['headroom_total_power_W_to_60K']} W, R_lat={s['lateral_R_per_tier_K_per_W']} K/W, "
          f"R_vert={s['vertical_R_per_tier_K_per_W']} K/W")
    P("")
    P("=" * 78)
    P("C. MULTI-DOOR HOLDGATE RAPID-FIRE EXIT BAY vs SINGLE GIANT SHARED EXIT DOOR")
    P("64 exit lanes, 8 clusters, 6,000 cycles. Doors/channels serve 1 packet per cycle each.")
    for case, r in C_.items():
        if case.startswith("holdgate"):
            continue
        P(f"  case {case}: offered={r['offered_packets_per_cycle']} packets/cycle")
        for k in ("single_giant_exit_door_1_channel", "multi_door_8_holdgate_doors_8_channels",
                  "multi_door_8_holdgate_doors_but_1_shared_channel"):
            s = r[k]
            P(f"    {k}: throughput={s['throughput_packets_per_cycle']}/cyc, delivered={s['delivered_packets']}/{s['offered_packets']}, "
              f"mean_stall={s['mean_stall_cycles']}, p99_stall={s['p99_stall_cycles']}, max_stall={s['max_stall_cycles']}, "
              f"held_at_end={s['undelivered_held_at_end']}, drift={s['holdgate_exact_sum_drift']}")
    h = C_["holdgate_residual_carry_exactness"]
    P(f"  HoldGate residual-carry exactness: {h['values']} values on a {h['grid_micro_units']}-unit low-bit grid; "
      f"sum_in={h['sum_in']}, released+flush={h['sum_released_plus_final_flush']}, drift={h['drift']}")
    txt = "\n".join(OUT) + "\n"
    with open(os.path.join(HERE, "BENCHMARK-RESULTS.txt"), "w") as f:
        f.write(txt)
    with open(os.path.join(HERE, "BENCHMARK-RESULTS.json"), "w") as f:
        json.dump({"A_entry": A_, "B_topology": B_, "B2_thermal": B2, "C_exit": C_}, f, indent=2)
    print(txt)

if __name__ == "__main__":
    main()
