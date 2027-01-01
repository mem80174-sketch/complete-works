#!/usr/bin/env python3
"""Step 4 extra sims added by - (SIM-COVERAGE gaps): spin-ring gravity, supply-chain variants, names equation.
Public physics / arithmetic only; (A) = assumed; worst / middle / best on each."""
import json, math, os
CS = ("worst", "mid", "best")
G = 9.81
def spin_ring:
    out = {}
    for cs, (rpm_lim, gt, rho, sig) in dict(worst=(2.0, 1.0, 7800, 250e6), mid=(4.0, 0.7, 2700, 200e6), best=(6.0, 0.38, 1600, 1500e6)).items:
        w = rpm_lim * 2 * math.pi / 60
        r = gt * G / w ** 2
        v = w * r
        hoop = rho * v ** 2
        cor = 2 * w * 1.0 / (gt * G)                       # Coriolis force on a 1 m/s walk relative to the felt weight
        out[cs] = dict(rpm_limit=rpm_lim, target_g=gt, radius_m=r, rim_speed_m_s=v, hoop_stress_MPa=hoop / 1e6, material_strength_MPa=sig / 1e6,
                       hoop_margin=sig / hoop, coriolis_per_1ms_walk=cor, note="rotation-rate limit (comfort) sets the radius; the hoop stress of the bare rim is rho v^2 and does not depend on radius; (A) comfort limits")
    return out
def supply:
    out = {}
    # variants: US-only / allies / world: cost multiplier, availability, schedule multiplier; (A) first-pass, no market data
    V = dict(US_only=(1.45, 0.90, 1.30), allies=(1.18, 0.95, 1.10), world=(1.00, 1.00, 1.00))
    disrupt = dict(worst=dict(US_only=0.10, allies=0.18, world=0.40), mid=dict(US_only=0.06, allies=0.08, world=0.15), best=dict(US_only=0.03, allies=0.03, world=0.05))
    for cs in CS:
        rows = {}
        for k, (c, a, s) in V.items:
            d = disrupt[cs][k]
            exp_cost = c / (1 - d * (1.0 - 0.5 * (1 if k != "world" else 0)))
            rows[k] = dict(cost_x=c, disruption_prob=d, expected_cost_per_good_unit=exp_cost, schedule_x=s, secrecy_ok=(k == "US_only"))
        best = min(rows, key=lambda k: rows[k]["expected_cost_per_good_unit"])
        out[cs] = dict(rows=rows, cheapest_expected=best)
    out["note"] = "(A) multipliers and disruption odds are assumptions, no market data; the knob is the multiplier on cost and on availability that the optimizer can apply to any lock-stack item; market research stays a separate step"
    return out
def names:
    names = ["Aarkion", "Arkion", "Syldrun", "Wardlyte", "Wellspring"]
    def syll(n):
        import re
        return max(1, len(re.findall(r"[aeiouy]+", n.lower)))
    def lev(a, b):
        a, b = a.lower, b.lower; d = list(range(len(b) + 1))
        for i, ca in enumerate(a, 1):
            p, d[0] = d[0], i
            for j, cb in enumerate(b, 1):
                p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (ca != cb))
        return d[-1]
    W = dict(worst=(0.6, 0.2, 0.2), mid=(0.34, 0.33, 0.33), best=(0.2, 0.2, 0.6))     # speed, ingenuity, uniqueness weights
    out = {}
    for cs, (ws, wi, wu) in W.items:
        rows = {}
        for n in names:
            speed = max(0.0, 1 - (syll(n) - 2) * 0.25 - max(0, len(n) - 7) * 0.05)
            others = [lev(n, m) for m in names if m != n]
            uniq = min(1.0, min(others) / 4)
            ing = 0.5                                  # ingenuity needs the judgement of meaning (old words, myths): neutral, flagged
            rows[n] = dict(speed=round(speed, 2), uniqueness=round(uniq, 2), ingenuity_neutral=ing, score=round(ws * speed + wi * ing + wu * uniq, 3))
        out[cs] = dict(weights=dict(speed=ws, ingenuity=wi, uniqueness=wu), rows=rows, top=max(rows, key=lambda n: rows[n]["score"]))
    out["note"] = "equation only: speed (syllables, length) and uniqueness (edit distance to the other names in the log) are computed; ingenuity is neutral until the owner judges meanings; trademark search belongs to the lawyer step; names are not final"
    return out
def main:
    r = dict(spin_ring=spin_ring, supply=supply, names=names)
    json.dump(r, open(os.path.join(os.path.dirname(__file__) or ".", "ck/extra_sims.json"), "w"), indent=1)
    for cs in CS: print(cs, round(r["spin_ring"][cs]["radius_m"]), r["supply"][cs]["cheapest_expected"], r["names"][cs]["top"])
if __name__ == "__main__": main
