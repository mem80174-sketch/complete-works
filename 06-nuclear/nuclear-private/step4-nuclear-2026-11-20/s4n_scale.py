#!/usr/bin/env python3
"""NUCLEAR SIZE / MASS SCALE SWEEP, PRIVATE, CONCEPTUAL ONLY (project ): from large stationary down to the smallest / lightest versions, aimed at spacecraft- and rocket-usable mass and volume.
Level: balance of plant only (heat -> conversion -> heat rejection -> structure) with the heat source and its shielding as BLACK-BOX mass lumps. NOT modelled and flagged for the lawyer / licensed people: reactor core design, fuel and enrichment, criticality, weapons-relevant anything,
specific shield design, safety / control systems, launch-safety analysis. All coefficients are assumptions (A) calibrated only against public system-level anchors (see report)."""
import json, math, itertools, os
import numpy as np
SIG = 5.670e-8; CS = ("worst", "mid", "best"); PE = [1e3, 1e4, 1e5, 1e6, 1e7, 1e8, 1e9]
CASE = dict(worst=dict(k=70., m0=30., sf=.9, convx=1.3, rho=8., fin=.80, eps=.80, st=.20, dT_pub=110, dT_his=60), mid=dict(k=48., m0=20., sf=.6, convx=1.0, rho=6., fin=.85, eps=.85, st=.15, dT_pub=80, dT_his=45), best=dict(k=30., m0=10., sf=.3, convx=.8, rho=4.5, fin=.90, eps=.90, st=.12, dT_pub=60, dT_his=30))
# conversion options: name, Th (K), fraction of Carnot, kg per kWe, min Pe
CONV = [("thermoelectric", 1000, .20, 30., 0), ("Stirling-class", 1050, .55, 15., 0), ("Brayton-class", 1300, .55, 4., 1e5), ("Rankine-class", 900, .60, 6., 1e6)]
DENS = dict(hs=2500., sh=5000., conv=600., st=300.)                 # kg/m3, stowed densities (A)
the = dict(worst=dict(rad_rho=.75, fin_add=.04, st_save=.08), mid=dict(rad_rho=.58, fin_add=.08, st_save=.15), best=dict(rad_rho=.50, fin_add=.10, st_save=.20))    # umbrella / non-rigid deployable radiator, BAs spreader fins, nature-shape stacked + curved structure (A)
def design(Pe, c, the, case, Ts=3.0):
    best = None
    for nm, Th0, fc, kgkwe, pmin in CONV:
        if Pe < pmin: continue
        h = the[case] if the else None; Th = Th0 - (c["dT_his"] if the else c["dT_pub"])
        for fr in np.linspace(.40, .85, 19):
            Tr = fr * Th; eta = fc * (1 - Tr / Th)
            if eta <= .02: continue
            Q = Pe / eta; Qrej = Q - Pe; fin = min(.95, c["fin"] + (h["fin_add"] if the else 0)); rho = c["rho"] * (h["rad_rho"] if the else 1.0)
            A = Qrej / (c["eps"] * SIG * (Tr ** 4 - Ts ** 4) * 2 * fin)                       # two-sided panels
            m_hs = c["k"] * (Q / 1e3) ** .65 + c["m0"]; m_sh = c["sf"] * m_hs; m_cv = c["convx"] * kgkwe * Pe / 1e3; m_r = rho * A
            base = m_hs + m_sh + m_cv + m_r; st = c["st"] * (1 - (h["st_save"] if the else 0)); m_tot = base * (1 + st) * 1.0
            if best is None or m_tot < best["mass"]:
                vol = (m_hs / DENS["hs"] + m_sh / DENS["sh"] + m_cv / DENS["conv"] + (m_r / (150. if not the else 300.)) / 1.0 + (base * st) / DENS["st"] * 1.0)
                parts = dict(heat_source=m_hs, shielding=m_sh, conversion=m_cv, radiator=m_r, structure=base * st)
                best = dict(mass=m_tot, vol_m3=vol, tech=nm, eta=eta, Tr=Tr, Th=Th, area=A, parts=parts, limiter=max(parts, key=parts.get), spec_w_kg=Pe / m_tot, w_per_l=Pe / (vol * 1000))
    return best
STAT = dict(worst=700., mid=400., best=250.)          # kg per kWe for a large stationary plant (containment, shield, turbine, buildings) (A)
def stationary(Pe, case):
    m = STAT[case] * Pe / 1e3; vol = 1e6 * (Pe / 1e9) ** .9; return dict(mass=m, vol_m3=vol, tech="stationary steam plant", eta=.33, Tr=300, Th=600, area=0, parts=dict(whole_plant=m), limiter="whole plant (containment, shield, buildings)", spec_w_kg=Pe / m, w_per_l=Pe / (vol * 1000))
CLS = [("small probe (<= 1,500 kg)", 1500.), ("medium spacecraft (<= 5,000 kg)", 5000.), ("heavy-lift single launch (<= 20,000 kg)", 20000.)]
def verdict(r):
    if r["tech"].startswith("stationary"): return "stationary only"
    ok = [n for n, lim in CLS if r["mass"] <= lim]; ep = r["spec_w_kg"] >= 20; mn = r["spec_w_kg"] >= 5
    if not ok: return "too heavy for one launch" + (" (but specific power would be electric-propulsion grade)" if ep else "")
    return f"fits {ok[0]}" + ("; electric-propulsion-grade specific power" if ep else ("; marginal specific power (>=5 W/kg)" if mn else "; specific power too low to be useful"))
def run:
    out = {}
    for case in CS:
        for pe in PE:
            if pe >= 1e9: pub = stationary(pe, case); the = stationary(pe, case)
            else: pub = design(pe, CASE[case], False, case); the = design(pe, CASE[case], True, case)
            out[f"{case}|{int(pe)}"] = dict(pub=pub, the=the, saved_kg=pub["mass"] - the["mass"], saved_pct=(pub["mass"] - the["mass"]) / pub["mass"] * 100)
    return out
def tests(o):
    t = []
    t.append(("mass rises with power (public, mid)", all(o[f"mid|{int(a)}"]["pub"]["mass"] < o[f"mid|{int(b)}"]["pub"]["mass"] for a, b in zip(PE, PE[1:]))))
    t.append(("the never heavier than public (all scales and cases)", all(v["the"]["mass"] <= v["pub"]["mass"] + 1e-9 for v in o.values)))
    t.append(("worst heavier than mid heavier than best (public, every scale)", all(o[f"worst|{int(p)}"]["pub"]["mass"] > o[f"mid|{int(p)}"]["pub"]["mass"] > o[f"best|{int(p)}"]["pub"]["mass"] for p in PE)))
    k1 = o["mid|1000"]["pub"]["mass"]; k10 = o["mid|10000"]["pub"]["mass"]; t.append((f"public anchors: model {k1:.0f} kg at 1 kWe vs published ~400 kg; {k10:.0f} kg at 10 kWe vs published ~1,500 kg (within a factor 2)", .5 < k1 / 400 < 2 and .5 < k10 / 1500 < 2))
    t.append(("the saving is between 0 and 60% of system mass at every scale (not a free lunch)", all(0 <= v["saved_pct"] < 60 for v in o.values)))
    return t
if __name__ == "__main__":
    o = run; T = tests(o); json.dump(dict(res=o, tests=[(a, bool(b)) for a, b in T]), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ck/nuclear_scale.json"), "w"), indent=1, default=float)
    for a, b in T: print("PASS" if b else "FAIL", a)
    for case in CS:
        for pe in PE: v = o[f"{case}|{int(pe)}"]; print(case, int(pe), "pub %.0f kg %.1f W/kg %.2f W/L %s | the %.0f kg %.1f W/kg | %s | %s" % (v["pub"]["mass"], v["pub"]["spec_w_kg"], v["pub"]["w_per_l"], v["pub"]["tech"], v["the"]["mass"], v["the"]["spec_w_kg"], v["pub"]["limiter"], verdict(v["the"])))
