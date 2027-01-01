#!/usr/bin/env python3
"""
PRIVATE - the project - Benchmark Round 2.
Strictly local. Not for publication. Syldrun-free.

Tests the follow-up architecture ideas against FP64 ground truth and
against Round 1's T=1 carry (no flush), on the same seed 20261226.

Digital data-level model only. No speed measurement: cost below is a
bit-width estimate, not a timing result.

Run: python3 lane_tolls_round2.py
"""
import math
import numpy as np

SEED = 20261226
LANES = 8


def qmax_of(bits):
    return (1 << (bits - 1)) - 1


def q_round(v, step, qmax):
    return np.clip(np.rint(np.asarray(v, dtype=float) / step), -qmax, qmax) * step


def bucket_release(bucket, T, step):
    thr = T * step
    if bucket >= thr:
        n = math.floor(bucket / thr + 1e-9)
        return n * thr, bucket - n * thr
    if bucket <= -thr:
        n = math.floor(-bucket / thr + 1e-9)
        return -n * thr, bucket + n * thr
    return 0.0, bucket


def sym_quant(M, bits):
    qmax = qmax_of(bits)
    s = float(np.max(np.abs(M)) / qmax)
    return np.clip(np.rint(M / s), -qmax, qmax) * s


def metrics(out, truth):
    out = np.asarray(out, dtype=float)
    truth = np.asarray(truth, dtype=float)
    err = out - truth
    return {
        "drift": float(out.sum() - truth.sum()),
        "mae": float(np.mean(np.abs(err))),
        "rmse": float(np.sqrt(np.mean(err ** 2))),
        "max": float(np.max(np.abs(err))),
    }


def row(name, m):
    return ("  %-54s drift=%12.5f  MAE=%10.6f  RMSE=%10.6f  max|err|=%10.6f"
            % (name, m["drift"], m["mae"], m["rmse"], m["max"]))


def accum_dot(products, step, qmax, carry=True, flush=None, T=1.0):
    """Running low-bit accumulator.
    flush None: hold leftover.
    flush 'grid': at the end, round leftover to nearest whole quantum and add it.
    flush 'exact': at the end, add the leftover itself (leaves the low-bit grid).
    """
    acc = 0.0
    bucket = 0.0
    clips = 0
    lim = qmax * step
    for p in products:
        exact_next = acc + p
        if not carry:
            acc = float(q_round(exact_next, step, qmax))
            continue
        qb = float(q_round(exact_next, step, qmax))
        bucket += exact_next - qb
        rel, bucket = bucket_release(bucket, T, step)
        val = qb + rel
        if abs(val) > lim + 1e-12:
            clips += 1
            val = min(max(val, -lim), lim)
        acc = val
    if carry and flush == "grid":
        add = float(np.rint(bucket / step)) * step
        val = acc + add
        if abs(val) > lim + 1e-12:
            clips += 1
            val = min(max(val, -lim), lim)
        acc = val
        bucket -= add
    elif carry and flush == "exact":
        acc = acc + bucket
        bucket = 0.0
    return acc, bucket, clips


def peak_partial(products):
    run = 0.0
    peak = 0.0
    for p in products:
        run += float(p)
        peak = max(peak, abs(run))
    return peak


def matmul_products(Aq, Bq):
    n = Aq.shape[0]
    P = np.empty((n, n, n))
    for i in range(n):
        for j in range(n):
            P[i, j, :] = Aq[i, :] * Bq[:, j]
    return P


def global_peak(P):
    peak = 0.0
    n = P.shape[0]
    for i in range(n):
        for j in range(n):
            peak = max(peak, peak_partial(P[i, j]))
    return peak


def run_matrix(P, step, qmax, carry=True, flush=None, k_exit=None):
    n = P.shape[0]
    out = np.zeros((n, n))
    left = 0.0
    clips = 0
    for i in range(n):
        for j in range(n):
            seg = P[i, j] if k_exit is None else P[i, j, :k_exit]
            o, b, c = accum_dot(seg, step, qmax, carry, flush)
            out[i, j] = o
            left += b
            clips += c
    return out, left, clips


def scaled_dot(products, scaled_step, scaled_qmax, carry=True, flush="grid", k_exit=None):
    """HoldGate scale-down / boost.
    Scale comes from the partial sums seen up to the exit, so an early exit
    does not use later values. Divide by that peak into [-1, 1], accumulate on
    the scaled grid with carry, boost once at the exit gate.
    """
    prods = products if k_exit is None else products[:k_exit]
    peak = peak_partial(prods)
    if peak == 0.0:
        return 0.0, 0.0, 0
    scaled = [float(p) / peak for p in prods]
    o, b, c = accum_dot(scaled, scaled_step, scaled_qmax, carry, flush)
    return o * peak, b * peak, c


def run_scaled_matrix(P, scaled_step, scaled_qmax, carry=True, flush="grid", k_exit=None):
    n = P.shape[0]
    out = np.zeros((n, n))
    clips = 0
    for i in range(n):
        for j in range(n):
            o, b, c = scaled_dot(P[i, j], scaled_step, scaled_qmax, carry, flush, k_exit)
            out[i, j] = o
            clips += c
    return out, clips


def long_scaled(prods, scaled_step, sq):
    """Long accumulation with dynamic scale from the running peak seen so far."""
    acc = 0.0
    bucket = 0.0
    peak = 0.0
    scale = None
    traj = np.empty(len(prods))
    for t, p in enumerate(prods):
        p = float(p)
        peak = max(peak, abs(acc + p), abs(p))
        new_scale = peak if peak > 0 else 1.0
        if scale is not None and new_scale != scale:
            bucket = bucket * scale / new_scale
        scale = new_scale
        exact_next_scaled = (acc + p) / scale + bucket
        qb = float(q_round(exact_next_scaled, scaled_step, sq))
        bucket = exact_next_scaled - qb
        rel, bucket = bucket_release(bucket, 1.0, scaled_step)
        acc = (qb + rel) * scale
        traj[t] = acc
    return traj


def test1():
    print("=" * 136)
    print("TEST 1 - End-of-dot-product HoldGate flush + HoldGate dynamic scale-down / boost")
    print("  running low-bit accumulator: running sum squeezed into the low-bit slot after every multiply-add")
    print("  baseline B = Round 1 T=1 carry, leftover held (not flushed) at the end of each dot product")
    print("  flush to grid = round the held leftover to the nearest whole quantum and add it, output stays low-bit")
    print("  exact flush = add the held leftover itself, output can leave the low-bit grid")
    print("=" * 136)
    rng = np.random.default_rng(SEED + 1)
    n = 64
    A = rng.normal(0, 1, (n, n))
    B = rng.normal(0, 1, (n, n))
    truth = A @ B

    for bits in (4, 8):
        qmax = qmax_of(bits)
        Aq = sym_quant(A, bits)
        Bq = sym_quant(B, bits)
        Cq = Aq @ Bq
        P = matmul_products(Aq, Bq)
        step = global_peak(P) / qmax
        print()
        print("--- 64x64 matmul, 8 lanes | %d-bit inputs, %d-bit accumulator | accumulator quantum = %.6f ---"
              % (bits, bits, step))
        results = {}
        results["A  standard round, no carry"] = run_matrix(P, step, qmax, carry=False)
        results["B  Round 1 T=1 carry, no flush"] = run_matrix(P, step, qmax, True, None)
        results["1A T=1 carry + HoldGate flush to grid"] = run_matrix(P, step, qmax, True, "grid")
        results["1A T=1 carry + HoldGate exact flush"] = run_matrix(P, step, qmax, True, "exact")
        sc02, cl02 = run_scaled_matrix(P, 0.02, 50, True, "grid")
        sc02_rt, _ = run_scaled_matrix(P, 0.02, 50, False, None)
        scbits, clbits = run_scaled_matrix(P, 1.0 / qmax, qmax, True, "grid")
        scbits_nf, _ = run_scaled_matrix(P, 1.0 / qmax, qmax, True, None)

        for ref, refname in ((truth, "ORIGINAL A@B"), (Cq, "quantized-input Aq@Bq")):
            print("  vs FP64 %s:" % refname)
            for name, (out, left, clips) in results.items():
                print(row(name, metrics(out, ref)))
            print(row("1B scale-down, 0.02 step (50 levels), carry+flush", metrics(sc02, ref)))
            print(row("1B scale-down, 0.02 step, round only (no carry)", metrics(sc02_rt, ref)))
            print(row("1B scale-down, %d-bit levels, carry+flush" % bits, metrics(scbits, ref)))
            print(row("1B scale-down, %d-bit levels, carry, no flush" % bits, metrics(scbits_nf, ref)))
        print("  held leftover summed over outputs, baseline B: %.5f" % results["B  Round 1 T=1 carry, no flush"][1])
        print("  clip events: " + ", ".join("%s=%d" % (k.strip(), v[2]) for k, v in results.items())
              + ", 1B 0.02=%d, 1B same-levels=%d" % (cl02, clbits))
        peaks = np.array([peak_partial(P[i, j]) for i in range(n) for j in range(n)])
        print("  1B 0.02-step effective real quantum = 0.02 * per-dot peak: mean %.6f, min %.6f, max %.6f (fixed %d-bit quantum %.6f)"
              % (0.02 * float(peaks.mean()), 0.02 * float(peaks.min()), 0.02 * float(peaks.max()), bits, step))
        print("  1B same-levels effective real quantum = (1/%d) * per-dot peak: mean %.6f"
              % (qmax, float(peaks.mean()) / qmax))
        ex = results["1A T=1 carry + HoldGate exact flush"][0]
        off = np.abs(ex / step - np.rint(ex / step))
        print("  exact-flush outputs that are NOT on the low-bit grid: %d of %d"
              % (int(np.sum(off > 1e-9)), ex.size))

        print("  early-exit branch test (lane leaves at k, rescales at the early-exit gate):")
        for kx in (16, 32, 48):
            part_truth = np.zeros((n, n))
            part_q = np.zeros((n, n))
            for i in range(n):
                for j in range(n):
                    part_truth[i, j] = float(np.sum(A[i, :kx] * B[:kx, j]))
                    part_q[i, j] = float(np.sum(P[i, j, :kx]))
            fixed, _, _ = run_matrix(P, step, qmax, True, None, k_exit=kx)
            fixed_flush, _, _ = run_matrix(P, step, qmax, True, "grid", k_exit=kx)
            early02, _ = run_scaled_matrix(P, 0.02, 50, True, "grid", k_exit=kx)
            earlybits, _ = run_scaled_matrix(P, 1.0 / qmax, qmax, True, "grid", k_exit=kx)
            print("   k=%d vs FP64 partial sum of ORIGINAL inputs:" % kx)
            print(row("    fixed-scale carry, no flush", metrics(fixed, part_truth)))
            print(row("    fixed-scale carry + flush", metrics(fixed_flush, part_truth)))
            print(row("    early-exit scale, 0.02 step, carry+flush", metrics(early02, part_truth)))
            print(row("    early-exit scale, same bit-width levels, carry+flush", metrics(earlybits, part_truth)))
            print("   k=%d vs exact partial sum of QUANTIZED inputs:" % kx)
            print(row("    fixed-scale carry, no flush", metrics(fixed, part_q)))
            print(row("    fixed-scale carry + flush", metrics(fixed_flush, part_q)))
            print(row("    early-exit scale, 0.02 step, carry+flush", metrics(early02, part_q)))
            print(row("    early-exit scale, same bit-width levels, carry+flush", metrics(earlybits, part_q)))

    print()
    print("--- 10,000-element MAC stream: 125 dot products of length 80, 8 lanes ---")
    rng2 = np.random.default_rng(SEED)
    L = 80
    G = 125
    a = rng2.normal(0, 1, (G, L))
    b = rng2.normal(0, 1, (G, L))
    for bits in (4, 8):
        qmax = qmax_of(bits)
        aq = sym_quant(a, bits)
        bq = sym_quant(b, bits)
        prods = aq * bq
        truth_g = np.sum(a * b, axis=1)
        cq_g = np.sum(prods, axis=1)
        peak = max(peak_partial(prods[g]) for g in range(G))
        step = peak / qmax
        outs = {}
        for name, carry, flush in (
            ("A  standard round, no carry", False, None),
            ("B  Round 1 T=1 carry, no flush", True, None),
            ("1A T=1 carry + HoldGate flush to grid", True, "grid"),
            ("1A T=1 carry + HoldGate exact flush", True, "exact"),
        ):
            outs[name] = np.array([accum_dot(prods[g], step, qmax, carry, flush)[0] for g in range(G)])
        sc02 = np.array([scaled_dot(prods[g], 0.02, 50, True, "grid")[0] for g in range(G)])
        scb = np.array([scaled_dot(prods[g], 1.0 / qmax, qmax, True, "grid")[0] for g in range(G)])
        print()
        print("  %d-bit | accumulator quantum = %.6f" % (bits, step))
        for ref, refname in ((truth_g, "ORIGINAL products"), (cq_g, "quantized-input products")):
            print("  vs FP64 %s:" % refname)
            for name, o in outs.items():
                print(row(name, metrics(o, ref)))
            print(row("1B scale-down, 0.02 step (50 levels), carry+flush", metrics(sc02, ref)))
            print(row("1B scale-down, %d-bit levels, carry+flush" % bits, metrics(scb, ref)))

    print()
    print("--- one long 10,000-step accumulation (running total checked at every step) ---")
    rng3 = np.random.default_rng(SEED + 2)
    N = 10000
    a = rng3.normal(0, 1, N)
    b = rng3.normal(0, 1, N)
    for bits in (4, 8):
        qmax = qmax_of(bits)
        aq = sym_quant(a, bits)
        bq = sym_quant(b, bits)
        prods = aq * bq
        exact_traj = np.cumsum(prods)
        orig_traj = np.cumsum(a * b)
        peak = float(np.max(np.abs(exact_traj)))
        step = peak / qmax
        print()
        print("  %d-bit | peak |running sum| = %.4f | accumulator quantum = %.6f" % (bits, peak, step))
        for name, carry, flush_end in (
            ("A  standard round, no carry", False, False),
            ("B  Round 1 T=1 carry, no flush", True, False),
            ("1A T=1 carry + flush only at final step", True, True),
        ):
            acc = 0.0
            bucket = 0.0
            traj = np.empty(N)
            for t in range(N):
                exact_next = acc + float(prods[t])
                if not carry:
                    acc = float(q_round(exact_next, step, qmax))
                else:
                    qb = float(q_round(exact_next, step, qmax))
                    bucket += exact_next - qb
                    rel, bucket = bucket_release(bucket, 1.0, step)
                    acc = qb + rel
                traj[t] = acc
            if flush_end:
                traj[-1] = acc + float(np.rint(bucket / step)) * step
            e_q = traj - exact_traj
            e_o = traj - orig_traj
            print("  %-46s vs quantized trajectory: MAE=%.6f RMSE=%.6f final_err=%.6f | vs original: MAE=%.6f final_err=%.6f"
                  % (name, float(np.mean(np.abs(e_q))), float(np.sqrt(np.mean(e_q ** 2))), float(e_q[-1]),
                     float(np.mean(np.abs(e_o))), float(e_o[-1])))
        for scaled_step, sq, lab in ((0.02, 50, "0.02 step (50 levels)"), (1.0 / qmax, qmax, "%d-bit levels" % bits)):
            traj = long_scaled(prods, scaled_step, sq)
            e_q = traj - exact_traj
            e_o = traj - orig_traj
            print("  %-46s vs quantized trajectory: MAE=%.6f RMSE=%.6f final_err=%.6f | vs original: MAE=%.6f final_err=%.6f"
                  % ("1B dynamic running scale, " + lab, float(np.mean(np.abs(e_q))), float(np.sqrt(np.mean(e_q ** 2))),
                     float(e_q[-1]), float(np.mean(np.abs(e_o))), float(e_o[-1])))


def wheel_collect(exact_out, base_q, lanes, fine, medium, unit):
    n, m = exact_out.shape
    out = base_q.copy()
    bins = {"fine": 0.0, "medium": 0.0, "coarse": 0.0}
    deposits = {"fine": 0, "medium": 0, "coarse": 0}
    injections = 0
    boundaries = 0
    pointer = 0
    rows_per_lane = n // lanes
    for col in range(m):
        for sub in range(rows_per_lane):
            boundaries += 1
            idx = [Lx * rows_per_lane + sub for Lx in range(lanes)]
            rem = np.array([exact_out[r, col] - base_q[r, col] for r in idx])
            for v in rem:
                a = abs(float(v))
                if a <= fine + 1e-15:
                    key = "fine"
                elif a <= medium + 1e-15:
                    key = "medium"
                else:
                    key = "coarse"
                bins[key] += float(v)
                deposits[key] += 1
            for key in ("fine", "medium", "coarse"):
                bkt = bins[key]
                if abs(bkt) >= unit - 1e-12:
                    nq = math.floor(abs(bkt) / unit + 1e-9)
                    direction = 1 if bkt > 0 else -1
                    bins[key] = bkt - direction * nq * unit
                    order = sorted(idx, key=lambda r: (-direction * (exact_out[r, col] - base_q[r, col]),
                                                       (idx.index(r) - pointer) % lanes))
                    for j in range(nq):
                        r = order[j % lanes]
                        out[r, col] += direction * unit
                        injections += 1
                    pointer = (pointer + 1) % lanes
    leftover = sum(bins.values())
    return out, bins, deposits, injections, boundaries, leftover


def test2():
    print()
    print("=" * 136)
    print("TEST 2 - Rotating collector wheels / trays (multi-scale ring buffer), 64x64 output-slot rounding, 8 lanes")
    print("  same setup as Round 1 workload B: inputs quantized, dot products accumulated exactly, outputs squeezed to low-bit slots")
    print("  whole unit injected by the wheel = one output quantum")
    print("=" * 136)
    import lane_tolls_sim as r1
    rng = np.random.default_rng(SEED + 1)
    n = 64
    A = rng.normal(0, 1, (n, n))
    B = rng.normal(0, 1, (n, n))
    truth = A @ B
    for bits in (4, 8):
        qmax = qmax_of(bits)
        Aq = sym_quant(A, bits)
        Bq = sym_quant(B, bits)
        Cq = Aq @ Bq
        step = float(np.max(np.abs(Cq)) / qmax)
        base = np.asarray(q_round(Cq, step, qmax), dtype=float)
        ind, left_i, rel_i = r1.lane_carry_outputs(Cq, base, step, qmax, LANES, 1.0)
        pool, left_p, rel_p = r1.pooled_carry_outputs(Cq, base, step, qmax, LANES, 1.0)
        rem = Cq - base
        print()
        print("--- %d-bit | output quantum = %.6f | max |remainder| = %.6f | share |r|<=0.02: %.4f | share |r|<=0.20: %.4f | share |r|<=0.02 quanta: %.4f ---"
              % (bits, step, float(np.max(np.abs(rem))), float(np.mean(np.abs(rem) <= 0.02)),
                 float(np.mean(np.abs(rem) <= 0.20)), float(np.mean(np.abs(rem) <= 0.02 * step))))
        wheels = {}
        wheels["wheel, absolute bins 0.02 / 0.20"] = wheel_collect(Cq, base, LANES, 0.02, 0.20, step)
        wheels["wheel, quantum bins 0.02q / 0.25q"] = wheel_collect(Cq, base, LANES, 0.02 * step, 0.25 * step, step)
        wheels["wheel, one bin (all remainders)"] = wheel_collect(Cq, base, LANES, 0.0, 0.0, step)
        for ref, refname in ((Cq, "quantized-input Aq@Bq"), (truth, "ORIGINAL A@B")):
            print("  vs FP64 %s:" % refname)
            print(row("standard round, no carry", metrics(base, ref)))
            print(row("independent per-lane buckets T=1", metrics(ind, ref)))
            print(row("pooled cross-lane bucket T=1", metrics(pool, ref)))
            for name, w in wheels.items():
                print(row(name, metrics(w[0], ref)))
        for name, w in wheels.items():
            out, bins, deposits, injections, boundaries, leftover = w
            print("  %s: deposits fine/medium/coarse = %d/%d/%d, injections = %d, leftover all bins = %.3f quanta"
                  % (name, deposits["fine"], deposits["medium"], deposits["coarse"], injections, leftover / step))
            print("     bin leftovers quanta: fine=%.3f medium=%.3f coarse=%.3f"
                  % (bins["fine"] / step, bins["medium"] / step, bins["coarse"] / step))
        nb = (n // LANES) * n
        print("  sync overhead (model counts, not time):")
        print("    independent: cross-lane syncs = 0; bucket updates = %d" % (n * n))
        print("    pooled: sync boundaries = %d; remainder transfers into pool = %d; releases = %d quanta"
              % (nb, n * n, rel_p))
        print("    wheel: sync boundaries = %d (same as pooled); bin deposits = %d; plus a bin classification per remainder; 3 bin registers instead of 1 pool"
              % (nb, n * n))
        print("    independent leftover per lane, quanta: %s" % [round(float(v) / step, 3) for v in left_i])
        print("    pooled leftover = %.3f quanta" % (left_p / step))


def tier_quant(v, bits, peak):
    if bits >= 64:
        return float(v)
    qmax = qmax_of(bits)
    step = peak / qmax
    return float(q_round(v, step, qmax))


def pyramid_dot(products, cluster_bits, tier_peaks, cluster_peak, carry=True, out_bits=None, out_peak=None):
    K = len(products)
    csize = 4
    clusters = []
    for c in range(0, K, csize):
        seg = products[c:c + csize]
        qmax = qmax_of(cluster_bits)
        step = cluster_peak / qmax
        o, b, _ = accum_dot(seg, step, qmax, carry, "grid" if carry else None)
        clusters.append(o)
    level = clusters
    tier_order = [8, 16, 32, 64]
    ti = 0
    while len(level) > 1:
        bits = tier_order[min(ti, len(tier_order) - 1)]
        nxt = []
        for k in range(0, len(level), 2):
            s = level[k] + (level[k + 1] if k + 1 < len(level) else 0.0)
            nxt.append(tier_quant(s, bits, tier_peaks[bits]))
        level = nxt
        ti += 1
    v = level[0]
    if out_bits is not None:
        v = tier_quant(v, out_bits, out_peak)
    return v



def mean_width(name, in_bits):
    """Mean bit width across arithmetic ops, counting a multiply at the input width
    and an add at the accumulator/tier width."""
    widths = []
    if name.startswith("FP64"):
        return 64.0
    if name.startswith("pure"):
        accb = 4 if "4-bit" in name else 8
        widths = [in_bits] * 64 + [accb] * 64
        return sum(widths) / len(widths)
    cb = 4 if "4-bit clusters" in name else 8
    widths = [in_bits] * 64 + [cb] * 64
    if "rounding" in name and "no rounding" not in name:
        widths += [cb] * 64
    widths += [8] * 8 + [16] * 4 + [32] * 2 + [64] * 1
    return sum(widths) / len(widths)


def test3():
    print()
    print("=" * 136)
    print("TEST 3 - Mixed-precision pyramid clusters, 64x64 matmul")
    print("  clusters of 4 MACs in narrow width, optional rounding-lane carry, pairwise combine up 8 -> 16 -> 32 -> 64-bit, then step down")
    print("  width multipliers relative to a 4-bit base: 1x=4, 2x=8, 4x=16, 8x=32, 16x=64 bits. '64x' in the notes is read here as the 64-bit top tier.")
    print("=" * 136)
    rng = np.random.default_rng(SEED + 1)
    n = 64
    A = rng.normal(0, 1, (n, n))
    B = rng.normal(0, 1, (n, n))
    truth = A @ B

    for in_bits in (4, 8):
        Aq = sym_quant(A, in_bits)
        Bq = sym_quant(B, in_bits)
        Cq = Aq @ Bq
        P = matmul_products(Aq, Bq)
        print()
        print("--- %d-bit inputs ---" % in_bits)
        cluster_peaks = {}
        for cb in (4, 8):
            pk = 0.0
            for i in range(n):
                for j in range(n):
                    for c in range(0, n, 4):
                        pk = max(pk, peak_partial(P[i, j, c:c + 4]))
            cluster_peaks[cb] = pk
        full_peak = global_peak(P)
        tier_peaks = {8: full_peak, 16: full_peak, 32: full_peak, 64: full_peak}
        print("  cluster peak (4 MACs) = %.6f | full running peak = %.6f" % (cluster_peaks[4], full_peak))

        methods = {}
        for bits in (4, 8):
            qmax = qmax_of(bits)
            step = full_peak / qmax
            methods["pure %d-bit accumulator, round" % bits] = run_matrix(P, step, qmax, False)[0]
            methods["pure %d-bit accumulator, T=1 carry" % bits] = run_matrix(P, step, qmax, True, None)[0]
            methods["pure %d-bit accumulator, carry+flush" % bits] = run_matrix(P, step, qmax, True, "grid")[0]

        out_peak = float(np.max(np.abs(Cq)))
        for cb in (4, 8):
            for carry in (False, True):
                for out_bits in (None, 8, 4):
                    out = np.zeros((n, n))
                    for i in range(n):
                        for j in range(n):
                            out[i, j] = pyramid_dot(P[i, j], cb, tier_peaks, cluster_peaks[cb], carry, out_bits, out_peak)
                    label = "pyramid cluster %d-bit %s, exit %s" % (
                        cb, "with rounding lane" if carry else "no rounding lane",
                        "64-bit" if out_bits is None else "%d-bit" % out_bits)
                    methods[label] = out

        for ref, refname in ((Cq, "quantized-input Aq@Bq"), (truth, "ORIGINAL A@B")):
            print("  vs FP64 %s:" % refname)
            for name, out in methods.items():
                print(row(name, metrics(out, ref)))

        print("  bit-width cost estimate per output dot product (K=64), model only, not measured speed:")
        print("    multiply cost = in_bits * in_bits; add cost = accumulator bits; combine adds counted at the tier width.")

        def mac_cost(inb, accb, count):
            return count * (inb * inb + accb)

        pure64 = 64 * (64 * 64 + 64)
        base4 = mac_cost(in_bits, 4, 64)
        rows = [("FP64 everything", pure64)]
        for bits in (4, 8):
            rows.append(("pure %d-bit accumulator" % bits, mac_cost(in_bits, bits, 64)))
        for cb in (4, 8):
            cost = mac_cost(in_bits, cb, 64)
            comb = 8 * 8 + 4 * 16 + 2 * 32 + 1 * 64
            rows.append(("pyramid %d-bit clusters, no rounding lane" % cb, cost + comb))
            rows.append(("pyramid %d-bit clusters + rounding lane" % cb, cost + 64 * cb + comb))
        for name, cost in rows:
            # ops: 64 multiplies + 64 accumulator adds, plus pyramid combines (15) and rounding-lane adds
            ops = 128
            if name.startswith("pyramid"):
                ops += 15
                if "rounding" in name and "no rounding" not in name:
                    ops += 64
            mean_bits = mean_width(name, in_bits)
            print("    %-48s bit-ops=%7d   bit-ops/op=%7.2f   mean width=%6.2f bits   vs FP64=%6.2f%%   vs pure 4-bit acc=%6.2f%%"
                  % (name, cost, cost / ops, mean_bits, 100.0 * cost / pure64, 100.0 * cost / base4))

    print()
    print("--- 3D cube mapping hop estimate (topology only, not a speed measurement) ---")
    X, Y, Z = 8, 64, 5
    nodes = X * Y * Z
    d3 = (X - 1) + (Y - 1) + (Z - 1)
    side2 = math.ceil(math.sqrt(nodes))
    d2 = 2 * (side2 - 1)
    s3 = math.ceil(nodes ** (1.0 / 3.0))
    d3b = 3 * (s3 - 1)
    print("  layout X=%d lanes, Y=%d toll steps, Z=%d precision layers -> %d nodes" % (X, Y, Z, nodes))
    print("  diameter of this 8 x 64 x 5 mapping (Manhattan) = %d hops" % d3)
    print("  flat 2D square holding the same %d nodes: side %d, diameter = %d hops" % (nodes, side2, d2))
    print("  balanced 3D cube holding the same nodes: side %d, diameter = %d hops" % (s3, d3b))
    print("  note: 8 x 64 x 5 is long in Y, so its diameter is only modestly below the flat grid.")
    print("  diameter is worst-case corner-to-corner hops, not average hops and not measured latency.")


if __name__ == "__main__":
    print("PRIVATE Benchmark Round 2 - seed %d - numpy %s" % (SEED, np.__version__))
    test1()
    test2()
    test3()
