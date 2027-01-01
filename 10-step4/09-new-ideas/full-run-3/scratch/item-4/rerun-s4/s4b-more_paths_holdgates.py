#!/usr/bin/env python3
""" illustration only. Not a measured close. No invented headline ev()."""

def useful_throughput(C, u, r):
    """PUBLIC first-order: T = C * u * (1-r), with 0 < u <= 1 and 0 <= r < 1.
    More lanes may raise C. T remains bounded. Rotating does not raise C by itself."""
    if not (0 < u <= 1):
        raise ValueError("utilization must be in (0, 1]")
    if not (0 <= r < 1):
        raise ValueError("residual fraction must be in [0, 1)")
    if C < 0:
        raise ValueError("capacity cannot be negative")
    return C * u * (1 - r)

def main():
    print("HQUADPATH1 / HIMPHG1 / HSTACKROT1 illustration only — not measured, not a headline close.")
    print("T = C * u * (1-r); adding lanes can raise C; T stays bounded.")
    print("Stacking concentrates heat. Rotating does not add capacity by itself.")
    u, r = 0.80, 0.10
    for n_lanes, C in ((2, 2.0), (4, 4.0)):
        T = useful_throughput(C, u, r)
        print(f"  ILLUSTRATION not measured: {n_lanes} lanes, C={C:.1f}, u={u:.2f}, r={r:.2f} -> T={T:.3f}")
    print("Verdict: direction only. Does NOT close path cap 1.167, energy door 1.875 vs 2.8,")
    print("or store-feed 1.198/1.258.")

if __name__ == "__main__":
    main()
