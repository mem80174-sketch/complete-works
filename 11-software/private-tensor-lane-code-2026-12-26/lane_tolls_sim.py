#!/usr/bin/env python3
"""
PRIVATE - the project - lane tolls + residual-carry bucket prototype.
Strictly local. Not for publication. Syldrun-free.

Model (digital data-level residual reuse, NOT physical leakage energy):
  * A value is squeezed into a low-bit slot (quantized). The part that does not
    fit in the slot is the "dropped remainder".
  * Standard round-to-nearest / truncation throw that remainder away.
  * the bucket keeps the dropped remainder, adds it up across the stream,
    and when the bucket holds a whole unit (threshold T quanta, signed +/-T)
    it releases that whole unit back into the stream.

"Whole unit" here means one quantum = one low-bit slot step (1 LSB), not the
real number 1.0, unless the slot step happens to be 1.0.

Run:  python3 lane_tolls_sim.py
"""
import math
import numpy as np

SEED = 20261226


def q_round(v, step, qmax):
    return np.clip(np.rint(v / step), -qmax, qmax) * step


def q_trunc(v, step, qmax):
    # truncation toward zero
    return np.clip(np.trunc(v / step), -qmax, qmax) * step


def bucket_release(bucket, T, step):
    """Release whole chunks of T quanta once |bucket| >= T*step.
    Returns (released_amount, new_bucket)."""
    thr = T * step
    if bucket >= thr:
        n = math.floor(bucket / thr + 1e-9)
        rel = n * thr
        return rel, bucket - rel
    if bucket <= -thr:
        n = math.floor(-bucket / thr + 1e-9)
        rel = -n * thr
        return rel, bucket - rel
    return 0.0, bucket


def carry_stream(exact, base_q, step, qmax, T=1.0, extra=None, hold_if_full=True):
    """Residual-carry bucket along a sequential stream.
    dropped = exact - base_q (+ optional output-referred intermediate remainders)
    goes into the bucket; released whole units are added to the current element.
    hold_if_full: if adding the released unit would push the element past the
    slot range, keep it in the bucket instead of clipping it away (held).
    """
    out = np.empty_like(exact)
    bucket = 0.0
    releases = 0
    held_full = 0
    lim = qmax * step
    for i in range(len(exact)):
        if extra is None:
            dropped = exact[i] - base_q[i]
        else:
            # extra already holds the output-referred remainder from every toll
            dropped = extra[i]
        bucket += dropped
        rel, new_bucket = bucket_release(bucket, T, step)
        val = base_q[i] + rel
        if rel != 0.0 and (val > lim + 1e-12 or val < -lim - 1e-12) and hold_if_full:
            held_full += 1
            rel = 0.0
            val = base_q[i]
            # bucket unchanged: the whole unit stays held
        else:
            bucket = new_bucket
            if rel != 0.0:
                releases += 1
            if val > lim or val < -lim:
                val = min(max(val, -lim), lim)
        out[i] = val
    return out, bucket, releases, held_full


def metrics(out, truth, step):
    err = out - truth
    drift = float(out.sum() - truth.sum())
    return {
        "sum_drift": drift,
        "sum_drift_quanta": drift / step,
        "mae": float(np.mean(np.abs(err))),
        "rmse": float(np.sqrt(np.mean(err ** 2))),
        "max_abs": float(np.max(np.abs(err))),
    }


def fmt_row(name, m):
    return ("  %-46s sum_drift=%12.5f (%9.2f quanta)  MAE=%.6f  RMSE=%.6f  max|err|=%.6f"
            % (name, m["sum_drift"], m["sum_drift_quanta"], m["mae"], m["rmse"], m["max_abs"]))


def worse_better(new, base, truth):
    en = np.abs(new - truth)
    eb = np.abs(base - truth)
    worse = int(np.sum(en > eb + 1e-12))
    better = int(np.sum(en < eb - 1e-12))
    return worse, better, int(en.size - worse - better)


# ================================================================ WORKLOAD A
A_, B_, C_, D_ = 0.37, 1.15, 0.22, 1.07


def toll_chain_fused(x):
    # fused: +, *, -, / in one pass; intermediates stay in FP64, never stored out
    return ((x + A_) * B_ - C_) / D_


def toll_chain_pertoll_lowbit(x, step, qmax, quant):
    """Unfused low-bit lane: the result after EVERY toll is squeezed into the slot.
    Intermediate remainders are converted to output units (the chain is affine):
      remainder after '+a'  -> * b / d
      remainder after '*b'  -> / d
      remainder after '-c'  -> / d
    """
    t1 = x + A_
    q1 = quant(t1, step, qmax)
    r1 = t1 - q1
    t2 = q1 * B_
    q2 = quant(t2, step, qmax)
    r2 = t2 - q2
    t3 = q2 - C_
    q3 = quant(t3, step, qmax)
    r3 = t3 - q3
    t4 = q3 / D_
    q4 = quant(t4, step, qmax)
    r4 = t4 - q4
    # output-referred remainder dropped at every toll, including the last
    extra = r1 * B_ / D_ + r2 / D_ + r3 / D_ + r4
    return q4, extra


def workload_a():
    print("=" * 124)
    print("WORKLOAD A - Single-lane fused toll chain (+, -, *, /), 10,000 streamed numbers")
    print("  chain: y = ((x + 0.37) * 1.15 - 0.22) / 1.07")
    print("  fused    = all four tolls in one pass, intermediates stay FP64, one squeeze into the slot at the output")
    print("  unfused  = result squeezed into the slot after every toll")
    print("  quantum  = one slot step (1 LSB). sum_drift = sum(outputs) - sum(FP64 truth)")
    print("=" * 124)
    rng = np.random.default_rng(SEED)
    N = 10000
    streams = [
        ("positive stream x ~ U[0.05, 4.0]", rng.uniform(0.05, 4.0, N)),
        ("signed stream   x ~ U[-4.0, 4.0]", rng.uniform(-4.0, 4.0, N)),
    ]
    for sname, x in streams:
        truth = toll_chain_fused(x)
        for bits, qmax in ((4, 7), (8, 127)):
            step = float(np.max(np.abs(truth)) / qmax)
            print()
            print("--- %s | %d-bit signed slots (-%d..%d) | quantum step = %.6f ---"
                  % (sname, bits, qmax, qmax, step))
            rnd = q_round(truth, step, qmax)
            trn = q_trunc(truth, step, qmax)
            c1, b1, rel1, ch1 = carry_stream(truth, rnd, step, qmax, T=1.0)
            c1t, b1t, rel1t, ch1t = carry_stream(truth, trn, step, qmax, T=1.0)
            c2, b2, rel2, ch2 = carry_stream(truth, rnd, step, qmax, T=2.0)
            c2t, b2t, rel2t, ch2t = carry_stream(truth, trn, step, qmax, T=2.0)
            q4r, extra_r = toll_chain_pertoll_lowbit(x, step, qmax, q_round)
            q4t, extra_t = toll_chain_pertoll_lowbit(x, step, qmax, q_trunc)
            pc, pb, prel, pch = carry_stream(truth, q4r, step, qmax, T=1.0, extra=extra_r)
            pct, pbt, prelt, pcht = carry_stream(truth, q4t, step, qmax, T=1.0, extra=extra_t)

            rows = [
                ("Standard round-to-nearest (drops remainder)", rnd),
                ("Standard truncation toward zero", trn),
                ("project carry bucket T=1, base=round", c1),
                ("project carry bucket T=1, base=trunc", c1t),
                ("project carry bucket T=2 (hold to 2), base=round", c2),
                ("project carry bucket T=2 (hold to 2), base=trunc", c2t),
                ("Unfused per-toll low-bit, round (no carry)", q4r),
                ("Unfused per-toll low-bit, trunc (no carry)", q4t),
                ("Unfused per-toll round + carry T=1 (toll rem.)", pc),
                ("Unfused per-toll trunc + carry T=1 (toll rem.)", pct),
            ]
            for name, out in rows:
                print(fmt_row(name, metrics(out, truth, step)))
            print("  carry releases fired (elements): fused T=1 round=%d, fused T=1 trunc=%d, T=2 round=%d, T=2 trunc=%d"
                  % (rel1, rel1t, rel2, rel2t))
            print("  leftover bucket at end, quanta: T=1 round=%.3f, T=1 trunc=%.3f, T=2 round=%.3f, T=2 trunc=%.3f"
                  % (b1 / step, b1t / step, b2 / step, b2t / step))
            print("  releases held because the slot was already full: T=1 round=%d, T=1 trunc=%d, T=2 round=%d, T=2 trunc=%d"
                  % (ch1, ch1t, ch2, ch2t))
            print("  unfused carry leftover bucket, quanta: round=%.3f, trunc=%.3f" % (pb / step, pbt / step))
            w, b, u = worse_better(c1, rnd, truth)
            print("  per-element vs round baseline (carry T=1 round): worse=%d, better=%d, unchanged=%d" % (w, b, u))
            w, b, u = worse_better(c1t, trn, truth)
            print("  per-element vs trunc baseline (carry T=1 trunc): worse=%d, better=%d, unchanged=%d" % (w, b, u))
            w, b, u = worse_better(c2, rnd, truth)
            print("  per-element vs round baseline (carry T=2 round): worse=%d, better=%d, unchanged=%d" % (w, b, u))


# ================================================================ WORKLOAD B
def sym_quant(M, bits):
    qmax = 7 if bits == 4 else 127
    s = float(np.max(np.abs(M)) / qmax)
    return np.clip(np.rint(M / s), -qmax, qmax) * s


def lane_carry_outputs(exact_out, base_q, step, qmax, lanes, T=1.0):
    """Independent per-lane buckets. Row-major layout; each of the 8 lanes owns
    a contiguous block of rows and streams its own elements, carrying its own
    bucket. No cross-lane communication, no cross-lane stall."""
    n, m = exact_out.shape
    fe = exact_out.reshape(-1)
    fb = base_q.reshape(-1)
    out = fb.copy()
    per_lane = (n // lanes) * m
    leftovers = []
    releases = 0
    lim = qmax * step
    for L in range(lanes):
        bucket = 0.0
        for i in range(L * per_lane, (L + 1) * per_lane):
            bucket += fe[i] - fb[i]
            rel, bucket = bucket_release(bucket, T, step)
            if rel != 0.0:
                releases += 1
            out[i] = min(max(fb[i] + rel, -lim), lim)
        leftovers.append(bucket)
    return out.reshape(n, m), leftovers, releases


def pooled_carry_outputs(exact_out, base_q, step, qmax, lanes, T=1.0):
    """Pooled cross-lane bucket at sync boundaries.
    The 8 lanes run in parallel; at each sync step every lane finishes one
    output element (one row from each lane's row block, same column). Each lane
    drops its remainder into one shared pool at that boundary. Whole units
    released from the pool are given to the boundary elements whose remainder
    points most strongly in the release direction (largest-remainder rule)."""
    n, m = exact_out.shape
    out = base_q.copy()
    pool = 0.0
    released_quanta = 0
    rows_per_lane = n // lanes
    lim = qmax * step
    for col in range(m):
        for sub in range(rows_per_lane):
            idx = [L * rows_per_lane + sub for L in range(lanes)]
            rem = np.array([exact_out[r, col] - base_q[r, col] for r in idx])
            pool += float(rem.sum())
            rel, pool = bucket_release(pool, T, step)
            if rel == 0.0:
                continue
            units = int(round(rel / step))
            released_quanta += abs(units)
            direction = 1 if units > 0 else -1
            order = np.argsort(-direction * rem, kind="stable")
            for j in range(abs(units)):
                r = idx[order[j % lanes]]
                out[r, col] = min(max(out[r, col] + direction * step, -lim), lim)
    return out, pool, released_quanta


def workload_b():
    print()
    print("=" * 124)
    print("WORKLOAD B - TPU-style multi-lane matmul / dot-product stream, 64x64, 8 parallel lanes")
    print("  inputs quantized to low-bit; each dot product accumulated exactly; each output squeezed to a low-bit slot")
    print("=" * 124)
    rng = np.random.default_rng(SEED + 1)
    n = 64
    lanes = 8
    A = rng.normal(0, 1, (n, n))
    B = rng.normal(0, 1, (n, n))
    truth = A @ B
    for bits in (4, 8):
        qmax = 7 if bits == 4 else 127
        Aq = sym_quant(A, bits)
        Bq = sym_quant(B, bits)
        Cq = Aq @ Bq
        step = float(np.max(np.abs(Cq)) / qmax)
        print()
        print("--- %d-bit inputs, %d-bit output slots (-%d..%d) | output quantum step = %.6f ---"
              % (bits, bits, qmax, qmax, step))
        print("  input quantization alone: relative error ||Aq@Bq - A@B|| / ||A@B|| = %.5f"
              % (np.linalg.norm(Cq - truth) / np.linalg.norm(truth)))

        rnd = q_round(Cq, step, qmax)
        trn = q_trunc(Cq, step, qmax)
        ind, left_i, rel_i = lane_carry_outputs(Cq, rnd, step, qmax, lanes, 1.0)
        pool, left_p, rel_p = pooled_carry_outputs(Cq, rnd, step, qmax, lanes, 1.0)
        ind_t, left_it, rel_it = lane_carry_outputs(Cq, trn, step, qmax, lanes, 1.0)
        pool_t, left_pt, rel_pt = pooled_carry_outputs(Cq, trn, step, qmax, lanes, 1.0)
        ind2, _, rel_i2 = lane_carry_outputs(Cq, rnd, step, qmax, lanes, 2.0)
        pool2, _, rel_p2 = pooled_carry_outputs(Cq, rnd, step, qmax, lanes, 2.0)

        methods = [
            ("Standard low-bit matmul, round (no carry)", rnd),
            ("Standard low-bit matmul, trunc (no carry)", trn),
            ("Independent per-lane buckets T=1, base=round", ind),
            ("Pooled cross-lane bucket T=1, base=round", pool),
            ("Independent per-lane buckets T=1, base=trunc", ind_t),
            ("Pooled cross-lane bucket T=1, base=trunc", pool_t),
            ("Independent per-lane buckets T=2, base=round", ind2),
            ("Pooled cross-lane bucket T=2, base=round", pool2),
        ]
        print("  [1] vs FP64 truth of ORIGINAL matrices A@B (includes input quantization error):")
        for name, out in methods:
            print(fmt_row(name, metrics(out, truth, step)))
        print("  [2] vs FP64 exact accumulation of QUANTIZED inputs Aq@Bq (isolates output-slot rounding):")
        for name, out in methods:
            print(fmt_row(name, metrics(out, Cq, step)))

        print("  releases fired: independent T=1 round=%d elements, pooled T=1 round=%d quanta, "
              "independent T=1 trunc=%d elements, pooled T=1 trunc=%d quanta"
              % (rel_i, rel_p, rel_it, rel_pt))
        print("  leftover per-lane buckets (T=1 round), in quanta: %s ; pooled leftover = %.3f quanta"
              % ([round(float(v) / step, 3) for v in left_i], left_p / step))
        rd_std = np.abs(rnd.sum(axis=1) - Cq.sum(axis=1)) / step
        rd_ind = np.abs(ind.sum(axis=1) - Cq.sum(axis=1)) / step
        rd_pool = np.abs(pool.sum(axis=1) - Cq.sum(axis=1)) / step
        print("  per-row |sum drift| vs Aq@Bq, mean over 64 rows, quanta: round=%.3f, independent=%.3f, pooled=%.3f"
              % (rd_std.mean(), rd_ind.mean(), rd_pool.mean()))
        w, b, u = worse_better(ind, rnd, Cq)
        print("  per-element vs round (independent T=1), against Aq@Bq: worse=%d, better=%d, unchanged=%d" % (w, b, u))
        w, b, u = worse_better(pool, rnd, Cq)
        print("  per-element vs round (pooled T=1), against Aq@Bq: worse=%d, better=%d, unchanged=%d" % (w, b, u))
        w, b, u = worse_better(ind, rnd, truth)
        print("  per-element vs round (independent T=1), against original A@B: worse=%d, better=%d, unchanged=%d" % (w, b, u))
        w, b, u = worse_better(pool, rnd, truth)
        print("  per-element vs round (pooled T=1), against original A@B: worse=%d, better=%d, unchanged=%d" % (w, b, u))


# ================================================================ WORKLOAD C
def workload_c():
    print()
    print("=" * 124)
    print("WORKLOAD C (extra) - low-bit ACCUMULATOR inside each dot product, 64x64")
    print("  after every multiply-add along k, the running sum is squeezed into a low-bit accumulator slot")
    print("  (this is where step-by-step drift builds up inside a dot product)")
    print("=" * 124)
    rng = np.random.default_rng(SEED + 1)
    n = 64
    A = rng.normal(0, 1, (n, n))
    B = rng.normal(0, 1, (n, n))
    truth = A @ B
    for bits in (4, 8):
        qmax = 7 if bits == 4 else 127
        Aq = sym_quant(A, bits)
        Bq = sym_quant(B, bits)
        Cq = Aq @ Bq
        # Scale the accumulator slot to the largest partial sum actually reached,
        # so the low-bit accumulator uses its range. A worst-case bound of
        # max|Aq|*max|Bq|*n is so coarse at 4 bits that every partial sum is 0.
        peak = 0.0
        for i in range(n):
            for j in range(n):
                run = 0.0
                for k in range(n):
                    run += Aq[i, k] * Bq[k, j]
                    peak = max(peak, abs(run))
        step = peak / qmax
        print()
        print("--- %d-bit accumulator slots (-%d..%d) | accumulator quantum = %.6f ---" % (bits, qmax, qmax, step))
        labels = [
            ("round", "Low-bit accumulator, round each k (no carry)"),
            ("trunc", "Low-bit accumulator, trunc each k (no carry)"),
            ("carry_round", "Low-bit accumulator + carry bucket T=1, round"),
            ("carry_trunc", "Low-bit accumulator + carry bucket T=1, trunc"),
        ]
        res = {}
        leftovers = {}
        clip_total = 0
        for mode, _ in labels:
            out = np.zeros((n, n))
            left_sum = 0.0
            for i in range(n):
                for j in range(n):
                    acc = 0.0
                    bucket = 0.0
                    for k in range(n):
                        exact_next = acc + Aq[i, k] * Bq[k, j]
                        if mode == "round":
                            acc = float(q_round(exact_next, step, qmax))
                        elif mode == "trunc":
                            acc = float(q_trunc(exact_next, step, qmax))
                        else:
                            base = q_round if mode == "carry_round" else q_trunc
                            qb = float(base(exact_next, step, qmax))
                            # bucket holds remainder relative to the exact running sum;
                            # because acc already includes earlier releases, the dropped
                            # part is measured against the carried exact_next.
                            bucket += exact_next - qb
                            rel, bucket = bucket_release(bucket, 1.0, step)
                            val = qb + rel
                            if abs(val) > qmax * step:
                                clip_total += 1
                                val = min(max(val, -qmax * step), qmax * step)
                            acc = val
                    out[i, j] = acc
                    left_sum += bucket
            res[mode] = out
            leftovers[mode] = left_sum
        print("  vs FP64 truth of ORIGINAL matrices A@B:")
        for mode, lab in labels:
            print(fmt_row(lab, metrics(res[mode], truth, step)))
        print("  vs FP64 exact accumulation of QUANTIZED inputs Aq@Bq:")
        for mode, lab in labels:
            print(fmt_row(lab, metrics(res[mode], Cq, step)))
        print("  accumulator clip hits in carry modes: %d" % clip_total)
        print("  leftover bucket abandoned at the end of each dot product, summed, quanta:"
              " carry round=%.3f, carry trunc=%.3f"
              % (leftovers["carry_round"] / step, leftovers["carry_trunc"] / step))
        print("  note: each dot product keeps its own bucket; a leftover below T is held and"
              " is not written into that output, so output-sum drift can include those held leftovers.")


def conservation_check():
    rng = np.random.default_rng(7)
    x = rng.uniform(-3, 3, 5000)
    truth = toll_chain_fused(x)
    step = float(np.max(np.abs(truth)) / 7)
    base = q_round(truth, step, 7)
    out, bucket, rel, ch = carry_stream(truth, base, step, 7, T=1.0)
    gap = float(out.sum() + bucket - truth.sum())
    print("=" * 124)
    print("CONSERVATION CHECK (carry T=1, signed stream, 4-bit, 5,000 values):")
    print("  sum(output) + leftover bucket - sum(exact) = %.3e   (releases held because slot full=%d)" % (gap, ch))
    print("  If this is ~0, the bucket really keeps every dropped remainder until it is released.")
    print("=" * 124)


if __name__ == "__main__":
    print("PRIVATE prototype - lane tolls + residual-carry bucket - seed %d" % SEED)
    print("numpy %s" % np.__version__)
    conservation_check()
    workload_a()
    workload_b()
    workload_c()

