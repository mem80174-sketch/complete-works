#!/usr/bin/env python3
""" HMAXSWEEP1 / HUNITIMP1 illustration only.
Not a measured close. No invented headline ev. Does not move 1.167."""

def useful_throughput(C_lane, N, u, r):
    """PUBLIC first-order: T = (N * C_lane) * u * (1-r),
    with N >= 1, 0 < u <= 1, 0 <= r < 1.
    Raw C scales with N. T stays bounded. The per-lane limit is not beaten.
    """
    if N < 1:
        raise ValueError("count must be >= 1")
    if not (0 < u <= 1):
        raise ValueError("utilization must be in (0, 1]")
    if not (0 <= r < 1):
        raise ValueError("residual fraction must be in [0, 1)")
    if C_lane < 0:
        raise ValueError("per-lane capacity cannot be negative")
    return (N * C_lane) * u * (1 - r)


def diminishing_u(u0, N, alpha):
    """ILLUSTRATION ONLY, not measured.
    A qualitative heat/area tax: effective utilization falls as count grows.
    alpha is a teaching parameter, not a measured the number, not an ev."""
    return u0 / (1.0 + alpha * (N - 1))


def main:
    print("HMAXSWEEP1 / HUNITIMP1 illustration only — not measured, not a headline close.")
    print("T = C * u * (1-r) with C = N * C_lane. Raw C can scale; T stays bounded.")
    print("Diminishing returns; added area/heat/power per lane; per-lane limit unbeaten.")
    print("No invented max N. A practical max is packaging- and heat-limited, needs_measurement.")
    print
    # Teaching numbers only. Not claimed as the measured door, eta, or leftover ev.
    C_lane, u0, r = 1.0, 0.80, 0.10
    counts = (2, 4, 6, 7, 8, 12, 16)
    print("Ideal (constant u, r) — ILLUSTRATION not measured:")
    for N in counts:
        T = useful_throughput(C_lane, N, u0, r)
        print(f"  N={N:2d}  C={N*C_lane:.1f}  u={u0:.2f}  r={r:.2f}  T={T:.3f}")
    print
    # Qualitative diminishing-returns band. alpha is NOT a measured value.
    alpha = 0.08
    print(f"Qualitative diminishing-returns band (alpha={alpha} teaching only, NOT measured):")
    for N in counts:
        u = diminishing_u(u0, N, alpha)
        T = useful_throughput(C_lane, N, u, r)
        print(f"  N={N:2d}  u_eff={u:.3f}  T={T:.3f}")
    print
    print("Unit-improvement direction (ILLUSTRATION not measured):")
    print("  A better TwinPath or HoldGate unit can raise u or cut r, always under 100%.")
    T_base = useful_throughput(C_lane, 8, u0, r)
    T_better_u = useful_throughput(C_lane, 8, 0.90, r)
    T_better_r = useful_throughput(C_lane, 8, u0, 0.05)
    print(f"  At N=8 teaching only: baseline T={T_base:.3f}; higher u T={T_better_u:.3f}; lower r T={T_better_r:.3f}")
    print("  These deltas are not measured and are not a leftover close.")
    print
    print("Verdict: max-count sweep — direction only; does NOT close path cap 1.167.")
    print("Verdict: unit-level improvement — direction only; needs_measurement; does NOT close 1.167.")
    print("Neither moves energy door 1.875 vs 2.8 or store-feed 1.198/1.258.")
    print("No invented ev. No over-unity. Headlines unchanged.")

if __name__ == "__main__":
    main
