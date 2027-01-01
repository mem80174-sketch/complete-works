#!/usr/bin/env python3
""" HNEWOUTDR1 illustration only. Not a measured close. No invented headline ev."""

def delivered(P_s, eta_door, eta_down):
    """PUBLIC first-order: P_delivered = P_s * eta_door * eta_down, with 0 < eta <= 1.
    A better door may raise eta_door. P_delivered cannot exceed P_s."""
    if not (0 < eta_door <= 1 and 0 < eta_down <= 1):
        raise ValueError("efficiencies must be in (0, 1]")
    if P_s < 0:
        raise ValueError("supplied power cannot be negative")
    return P_s * eta_door * eta_down

def main:
    print("HNEWOUTDR1 illustration only — not measured, not a headline close.")
    print("P_delivered = P_s * eta_door * eta_down; always P_delivered <= P_s.")
    # Hypothetical teaching numbers only, explicitly not claimed as the measured door.
    P_s = 1.0
    for eta_door in (0.80, 0.90, 1.00):
        p = delivered(P_s, eta_door, eta_down=0.90)
        print(f"  ILLUSTRATION not measured: eta_door={eta_door:.2f} -> P_delivered/P_s={p/P_s:.3f}")
    print("Verdict: better door cuts loss and can improve delivery/utilization.")
    print("Cannot create energy beyond what is supplied. Recapture <= unused return.")
    print("Does NOT move energy door 1.875 vs 2.8, path 1.167, or store-feed 1.198/1.258.")

if __name__ == "__main__":
    main
