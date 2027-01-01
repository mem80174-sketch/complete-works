#!/usr/bin/env python3
"""Part IV upgrade-2 private benchmarks (Dec 27, 2026, -):
  A. Every-lane interleaved sub-1 rounding lanes with Y-splits vs the triad layout
  B. Prime-sized bank strides vs power-of-2 bank strides for cluster packing
  C. Multiples-of-4 (Mobius mu = 0) alignment / pre-padding vs Collatz spike and steps
  D. Fibonacci / golden-ratio chunk-window scheduling vs fixed 8/16-bit chunks
All exactness checks use integer / dyadic arithmetic. First-order models only.
"""
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sim_part4 as base

os.umask(0o077)
SEED = 20261227

# ---------------------------------------------------------------------------
# A. Every-lane interleaved sub-1 vs triad
# ---------------------------------------------------------------------------
def layout_triad(n_primary):
    """[F, S, W, F, S, W, ...] : one sub-1 per (F, W) pair."""
    lanes = []
    for i in range(n_primary):
        lanes.append("F" if i % 2 == 0 else "W")
        if i % 2 == 1:
            lanes.append("S")
    return lanes

def layout_every(n_primary):
    """[F, S, W, S, F, S, W, S, ...] : a sub-1 rounding lane after EVERY primary lane."""
    lanes = []
    for i in range(n_primary):
        lanes.append("F" if i % 2 == 0 else "W")
        lanes.append("S")
    return lanes

def layout_every_wide_only(n_primary):
    """Variant: sub-1 after every wide lane and after every second fast lane is NOT used;
    instead keep triad plus extra sub-1 only beside wide lanes -> [F, S, W, S, ...]."""
    lanes = []
    for i in range(n_primary):
        lanes.append("F" if i % 2 == 0 else "W")
        lanes.append("S")
    return lanes

def nearest_sub1_hops(lanes):
    idx_s = [i for i, t in enumerate(lanes) if t == "S"]
    hops = {}
    for kind in ("F", "W"):
        hs = [min(abs(i - j) for j in idx_s) for i, t in enumerate(lanes) if t == kind]
        hops[kind] = sum(hs) / len(hs)
    allh = [min(abs(i - j) for j in idx_s) for i, t in enumerate(lanes) if t != "S"]
    hops["all_primary"] = sum(allh) / len(allh)
    return hops

def simulate_fabric(lanes, ops, sub1_capacity=1, rounding_share=0.5):
    """ops: list of (kind, needs_sub1_rounding) assigned round-robin to matching primary lanes.
    Sub-1 operands are Y-split from the receiving primary lane to the nearest sub-1 lane
    with queue space preference: choose sub-1 minimizing (queue_len + hop).
    Each sub-1 lane serves sub1_capacity operands per cycle.
    Returns cycles to drain, contention stats, hop stats.
    """
    prim = {"F": [i for i, t in enumerate(lanes) if t == "F"],
            "W": [i for i, t in enumerate(lanes) if t == "W"]}
    subs = [i for i, t in enumerate(lanes) if t == "S"]
    rr = {"F": 0, "W": 0}
    arrivals = {}  # cycle -> list of (primary_index)
    cyc = 0
    per_cycle_issue = max(1, len(prim["F"]) + len(prim["W"]))
    issued = 0
    routed = []
    direct_primary = 0
    for kind, needs in ops:
        lane_list = prim[kind]
        p = lane_list[rr[kind] % len(lane_list)]
        rr[kind] += 1
        if kind == "F" or needs:
            routed.append((cyc, p))
        else:
            direct_primary += 1
        issued += 1
        if issued % per_cycle_issue == 0:
            cyc += 1
    issue_cycles = cyc + 1

    # Event-driven queue simulation
    queues = {s: 0 for s in subs}
    pending = sorted(routed)
    t = 0
    pi = 0
    total_hops = 0
    waits = []
    arrival_time = {}
    max_q = 0
    conflict_events = 0
    served = 0
    inflight_done_time = []
    n_routed = len(pending)
    queue_enter = {s: [] for s in subs}
    while served < n_routed:
        while pi < n_routed and pending[pi][0] <= t:
            _, p = pending[pi]
            # Y-split choice: nearest sub-1 lane, tie -> shorter queue
            best = min(subs, key=lambda s: (queues[s] + abs(s - p), abs(s - p)))
            if queues[best] > 0:
                conflict_events += 1
            queues[best] += 1
            queue_enter[best].append(t)
            total_hops += abs(best - p)
            pi += 1
        for s in subs:
            for _ in range(sub1_capacity):
                if queues[s] > 0:
                    t0 = queue_enter[s].pop(0)
                    waits.append(t - t0)
                    queues[s] -= 1
                    served += 1
        max_q = max(max_q, max(queues.values()) if queues else 0)
        t += 1
        if t > 10_000_000:
            raise RuntimeError("drain did not finish")
    drain_cycles = max(t, issue_cycles)
    return {
        "total_lanes": len(lanes),
        "primary_lanes": len(lanes) - len(subs),
        "sub1_lanes": len(subs),
        "sub1_routed_ops": n_routed,
        "issue_cycles": issue_cycles,
        "drain_cycles": drain_cycles,
        "mean_wait_cycles": round(sum(waits) / len(waits), 4),
        "max_wait_cycles": max(waits),
        "queued_fraction": round(conflict_events / n_routed, 4),
        "max_sub1_queue": max_q,
        "mean_lateral_hops": round(total_hops / n_routed, 4),
    }

def bench_every_lane_sub1(n_ops=20000, n_primary=16):
    rng = random.Random(SEED + 11)
    out = {}
    workloads = {
        "ai_sub1_heavy": (0.82, 0.12, 0.06, 0.50),
        "highbit_cluster_pack": (0.30, 0.10, 0.60, 0.70),
    }
    for wname, (p_sub, p_fast, p_wide, p_round) in workloads.items():
        ops = []
        vals = []
        for _ in range(n_ops):
            r = rng.random()
            if r < p_sub:
                v = max(-0.9999, min(0.9999, rng.gauss(0.0, 0.15 if rng.random() < 0.6 else 0.008)))
                ops.append(("F", True)); vals.append(("sub1", v))
            elif r < p_sub + p_fast:
                ops.append(("F", rng.random() < p_round)); vals.append(("fast", rng.randint(1, 255)))
            else:
                ops.append(("W", rng.random() < p_round)); vals.append(("wide", rng.getrandbits(512) | (1 << 511)))
        tri = layout_triad(n_primary)
        evr = layout_every(n_primary)
        res_tri = simulate_fabric(tri, ops)
        res_evr = simulate_fabric(evr, ops)
        # Equal lane budget: triad pattern repeated to the same 32 lanes as every-lane (22 primary + 11 sub-1 -> use 21 lanes? )
        tri_eq = layout_triad(22)[:32]
        while len([t for t in tri_eq if t != "S"]) % 2 == 1:
            tri_eq = tri_eq[:-1]
        res_tri_eq = simulate_fabric(tri_eq, ops)
        # Equal sub-1 capacity: triad with 16 sub-1 lanes (32 primaries) -> more primary issue bandwidth
        res_tri_cap = simulate_fabric(layout_triad(32), ops)
        hops_tri = nearest_sub1_hops(tri)
        hops_evr = nearest_sub1_hops(evr)

        # Accuracy: sub-1 values quantized Q1.15 on sub-1 lane with HoldGate residual carry.
        sub_vals = [v for k, v in vals if k == "sub1"]
        scale = 1 << 15
        carry = 0.0
        errs = []
        s_exact = 0.0
        s_hg = 0.0
        for v in sub_vals:
            s_exact += v
            ve = v + carry
            q = round(ve * scale) / scale
            carry = ve - q
            errs.append(abs(v - q))
            s_hg += q
        s_hg += carry
        mae = sum(errs) / len(errs)

        # Wire energy proxy per operand: hop energy 0.05 units per lateral hop; lane static energy
        # proportional to lane count (fast/sub1 = 1.0, wide = 4.0 static units per cycle).
        def static_units(lanes):
            return sum(4.0 if t == "W" else 1.0 for t in lanes)
        e_tri = static_units(tri) * res_tri["drain_cycles"] + 0.05 * res_tri["mean_lateral_hops"] * res_tri["sub1_routed_ops"]
        e_evr = static_units(evr) * res_evr["drain_cycles"] + 0.05 * res_evr["mean_lateral_hops"] * res_evr["sub1_routed_ops"]
        out[wname] = {
            "n_ops": n_ops,
            "triad": {**res_tri, "nearest_sub1_hops": {k: round(v, 3) for k, v in hops_tri.items()},
                      "energy_proxy": round(e_tri, 1),
                      "throughput_ops_per_cycle": round(n_ops / res_tri["drain_cycles"], 3)},
            "every_lane_interleaved": {**res_evr, "nearest_sub1_hops": {k: round(v, 3) for k, v in hops_evr.items()},
                      "energy_proxy": round(e_evr, 1),
                      "throughput_ops_per_cycle": round(n_ops / res_evr["drain_cycles"], 3)},
            "triad_equal_sub1_capacity_32_primary": {**res_tri_cap,
                      "throughput_ops_per_cycle": round(n_ops / res_tri_cap["drain_cycles"], 3)},
            "triad_equal_total_lanes": {**res_tri_eq,
                      "throughput_ops_per_cycle": round(n_ops / res_tri_eq["drain_cycles"], 3)},
            "drain_cycle_change_every_vs_triad_pct": round((res_evr["drain_cycles"] / res_tri["drain_cycles"] - 1) * 100, 2),
            "energy_change_every_vs_triad_pct": round((e_evr / e_tri - 1) * 100, 2),
            "sub1_lane_mae_q15": round(mae, 8),
            "holdgate_sum_drift": abs(s_exact - s_hg),
            "lane_area_overhead_every_vs_triad_pct": round((len(evr) / len(tri) - 1) * 100, 2),
        }
    return out

# ---------------------------------------------------------------------------
# B. Prime vs power-of-2 bank strides for cluster packing
# ---------------------------------------------------------------------------
def bank_conflicts(n_banks, stride, n_parallel, offset=0):
    banks = [((offset + i * stride) % n_banks) for i in range(n_parallel)]
    counts = {}
    for b in banks:
        counts[b] = counts.get(b, 0) + 1
    return max(counts.values())  # serialization depth (1 = conflict free)

def bench_bank_strides(n_parallel=16, n_clusters=4000):
    rng = random.Random(SEED + 12)
    configs = [("pow2_16", 16), ("prime_17", 17), ("pow2_32", 32), ("prime_31", 31),
               ("pow2_64", 64), ("prime_61", 61)]
    strides = [1, 2, 3, 4, 8, 16, 32, 64]
    res = {}
    for name, nb in configs:
        per_stride = {}
        for st in strides:
            depths = [bank_conflicts(nb, st, min(n_parallel, nb), offset=rng.randrange(nb)) for _ in range(200)]
            per_stride[str(st)] = round(sum(depths) / len(depths), 3)
        # Random cluster strides produced by Collatz-folded cluster sizes (mixed)
        depths_mixed = []
        for _ in range(n_clusters):
            st = rng.choice(strides) if rng.random() < 0.5 else rng.randrange(1, 65)
            depths_mixed.append(bank_conflicts(nb, st, min(n_parallel, nb), offset=rng.randrange(nb)))
        res[name] = {
            "banks": nb,
            "mean_serialization_by_stride": per_stride,
            "mixed_mean_serialization_depth": round(sum(depths_mixed) / len(depths_mixed), 4),
            "mixed_conflict_free_pct": round(100.0 * sum(1 for d in depths_mixed if d == 1) / len(depths_mixed), 2),
            "relative_fill_rate": round(1.0 / (sum(depths_mixed) / len(depths_mixed)), 4),
        }
    pairs = {}
    for p2, pr in (("pow2_16", "prime_17"), ("pow2_32", "prime_31"), ("pow2_64", "prime_61")):
        pairs[f"{pr}_vs_{p2}"] = {
            "fill_rate_gain_pct": round((res[pr]["relative_fill_rate"] / res[p2]["relative_fill_rate"] - 1) * 100, 2),
            "conflict_free_gain_pts": round(res[pr]["mixed_conflict_free_pct"] - res[p2]["mixed_conflict_free_pct"], 2),
            "bank_count_overhead_pct": round((res[pr]["banks"] / res[p2]["banks"] - 1) * 100, 2),
        }
    return {"parallel_accesses": n_parallel, "configs": res, "pairwise": pairs,
            "note": "Prime bank counts need modulo addressing (not a bit-slice); cost not modeled in fill rate."}

# ---------------------------------------------------------------------------
# C. Multiples-of-4 / Mobius mu = 0 alignment and Collatz
# ---------------------------------------------------------------------------
def mobius(n):
    if n == 1:
        return 1
    m = n
    primes = 0
    p = 2
    while p * p <= m:
        if m % p == 0:
            cnt = 0
            while m % p == 0:
                m //= p; cnt += 1
            if cnt > 1:
                return 0
            primes += 1
        p += 1
    if m > 1:
        primes += 1
    return -1 if primes % 2 else 1

def collatz_stats(n):
    steps = 0
    peak = n
    x = n
    while x != 1:
        x = 3 * x + 1 if x & 1 else x >> 1
        peak = max(peak, x)
        steps += 1
    return steps, peak

def bench_mobius_alignment(n_samples=3000):
    rng = random.Random(SEED + 13)
    groups = {"mult_of_4_mu0": [], "mu0_not_mult4": [], "mu_nonzero": []}
    for _ in range(n_samples):
        n = rng.randrange(3, 1 << 20)
        st, pk = collatz_stats(n)
        rec = (st, pk / n)
        if n % 4 == 0:
            groups["mult_of_4_mu0"].append(rec)
        elif mobius(n) == 0:
            groups["mu0_not_mult4"].append(rec)
        else:
            groups["mu_nonzero"].append(rec)
    summ = {}
    for g, rows in groups.items():
        summ[g] = {"count": len(rows),
                   "mean_steps": round(sum(r[0] for r in rows) / len(rows), 2),
                   "mean_peak_over_start": round(sum(r[1] for r in rows) / len(rows), 3),
                   "max_peak_over_start": round(max(r[1] for r in rows), 2)}
    # Pre-padding: shift left by 2 (multiply by 4) so value is a multiple of 4; record 2 pad bits.
    pad = {"steps_added": [], "peak_ratio_change": [], "exact": 0, "n": 0}
    for _ in range(1000):
        n = rng.randrange(3, 1 << 20) | 1  # odd starts
        st0, pk0 = collatz_stats(n)
        n4 = n << 2
        st4, pk4 = collatz_stats(n4)
        pad["steps_added"].append(st4 - st0)
        pad["peak_ratio_change"].append((pk4 / n4) / (pk0 / n))
        # exact recovery: undo padding by right shift 2 (pad bits known)
        if (n4 >> 2) == n:
            pad["exact"] += 1
        pad["n"] += 1
    # Upward pad to next multiple of 4 (add 0..3), store pad amount (2 bits)
    up_exact = 0
    up_steps_delta = []
    for _ in range(1000):
        n = rng.randrange(3, 1 << 20)
        add = (4 - n % 4) % 4
        n4 = n + add
        st0, _ = collatz_stats(n)
        st4, _ = collatz_stats(n4)
        up_steps_delta.append(st4 - st0)
        if n4 - add == n:
            up_exact += 1
    # 512-bit sample
    big = {"mult4_steps": [], "odd_steps": []}
    for _ in range(400):
        n = rng.getrandbits(512) | (1 << 511)
        st, _ = collatz_stats(n)
        (big["mult4_steps"] if n % 4 == 0 else big["odd_steps"]).append(st)
    return {
        "groups_random_below_2^20": summ,
        "left_shift_2_padding": {
            "mean_steps_added": round(sum(pad["steps_added"]) / len(pad["steps_added"]), 3),
            "mean_peak_over_start_ratio_change": round(sum(pad["peak_ratio_change"]) / len(pad["peak_ratio_change"]), 4),
            "exact_recovery": f"{pad['exact']}/{pad['n']}",
        },
        "round_up_to_multiple_of_4": {
            "mean_step_change": round(sum(up_steps_delta) / len(up_steps_delta), 3),
            "exact_recovery_with_2bit_pad_record": f"{up_exact}/1000",
        },
        "bits512_mean_steps": {k: (round(sum(v) / len(v), 1) if v else None, len(v)) for k, v in big.items()},
    }

# ---------------------------------------------------------------------------
# D. Fibonacci / golden chunk scheduling
# ---------------------------------------------------------------------------
def fold_variable(n, schedule, tables):
    cur = n
    traces = []
    lookups = 0
    i = 0
    while cur > 1 and not (cur.bit_length() <= 64 and n.bit_length() > 64):
        k = schedule[i % len(schedule)]
        i += 1
        mask = (1 << k) - 1
        r = cur & mask
        q = cur >> k
        c_odd, b_r, tr = tables[k][r]
        cur = (3 ** c_odd) * q + b_r
        traces.append((k, tr))
        lookups += 1
        if lookups > 5000:
            break
    return cur, traces, lookups

def bench_fib_golden():
    rng = random.Random(SEED + 14)
    fib = [8, 13, 21]
    ks = sorted(set([8, 13, 16, 21]))
    tables = {k: base.build_collatz_chunk_table(k) for k in ks}
    scheds = {
        "fixed_8": [8],
        "fixed_16": [16],
        "fib_8_13_21": fib,
        "golden_alt_13_21": [13, 21],
    }
    vecs = [27, 6147, 6174] + [rng.getrandbits(512) | (1 << 511) for _ in range(50)] + \
           [rng.getrandbits(1024) | (1 << 1023) for _ in range(20)]
    res = {}
    for name, sch in scheds.items():
        lookups_512 = []
        exact = 0
        for v in vecs:
            f, tr, lk = fold_variable(v, sch, tables)
            rec = base.collatz_unfold_exact(f, tr)
            exact += (rec == v)
            if v.bit_length() == 512:
                lookups_512.append(lk)
        table_entries = sum(1 << k for k in set(sch))
        res[name] = {
            "schedule": sch,
            "mean_lookups_512b_to_64b": round(sum(lookups_512) / len(lookups_512), 2),
            "exact_roundtrip": f"{exact}/{len(vecs)}",
            "table_entries_total": table_entries,
        }
    # sub-1 fractions
    sub_exact = 0
    for _ in range(200):
        m = rng.randint(1, (1 << 24) - 1)
        f, tr, _ = fold_variable(m, fib, tables)
        if base.collatz_unfold_exact(f, tr) == m:
            sub_exact += 1
    res["fib_sub1_fraction_exact"] = f"{sub_exact}/200"
    return res

def main():
    results = {
        "benchA_every_lane_sub1_vs_triad": bench_every_lane_sub1(),
        "benchB_prime_vs_pow2_banks": bench_bank_strides(),
        "benchC_mobius_mult4_alignment": bench_mobius_alignment(),
        "benchD_fibonacci_golden_chunks": bench_fib_golden(),
    }
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PART4-UPGRADE2-SIM-RESULTS.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    os.chmod(out, 0o600)
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
