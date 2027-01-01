#!/usr/bin/env python3
""" / : diamond replacements, singly and AS COMBOS (layers, composites, filler blends) against diamond baselines, worst/middle/best.
Uses: U1 TIM filler, U2 bond-fill film between dies, U3 top spreader foil, U4 5 mm base plate (group-2 flag: a 5 mm bulk diamond base is not buildable at area).
Public handbook-order values (H) rounded, NOT measurements; thin-film and lab-crystal values are the doubtful ones (flagged). Provenance: the = named in the words/registry; public = public candidate added by the screen."""
import sys, os, json, math, itertools
OLD = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "work-race-2026-11-18")); sys.path.insert(0, OLD)
import race_tasks as T
CASE = {"worst": dict(kf=0.8, cost=1.3, size=0.7), "mid": dict(kf=1.0, cost=1.0, size=1.0), "best": dict(kf=1.1, cost=0.85, size=1.2)}
# id: (name, kxy, kz, rho g/cc, CTE ppm/K, HV, $/kg, max_dia mm, max_t mm, laminate?, safety 1-5, provenance, note)
P = {
 "diamond": ("CVD diamond plate (baseline)", 1500, 1500, 3.52, 1.0, 9000, 12000, 120, 2.0, False, 1, "baseline", "5 mm thick only in small pieces (<=25 mm); >2 mm at area is not made"),
 "cu": ("Copper", 400, 400, 8.96, 17, 100, 10, 600, 50, True, 1, "the", ""), "ag": ("Silver", 429, 429, 10.5, 19, 80, 1200, 300, 20, True, 1, "the", ""),
 "al": ("Aluminium", 237, 237, 2.7, 23, 30, 2.5, 800, 80, True, 1, "public", ""),
 "pgs": ("Pyrolytic graphite sheet / graphite foil", 1500, 15, 2.1, -1, 5, 1500, 400, 0.1, True, 1, "the", "laminated to thickness with adhesive; through-plane poor"),
 "hopg": ("HOPG / pyrolytic graphite block", 1800, 8, 2.26, -1, 5, 8000, 100, 12, False, 1, "public", "through-plane poor"),
 "graphene": ("Graphene film (lab)", 1400, 5, 2.0, -1, 5, 3000, 200, 0.05, True, 1, "the", "doubtful: lab films, k varies widely"),
 "aln": ("AlN ceramic", 200, 200, 3.26, 4.5, 1100, 300, 300, 25, False, 1, "the", ""), "bn": ("h-BN hot-pressed", 60, 30, 2.1, 1, 20, 500, 300, 50, False, 1, "the", "soft"),
 "bas": ("Cubic BAs (the word) crystal/sintered", 1000, 1000, 5.2, 4, 1500, 50000, 5, 1.0, False, 3, "the", "doubtful: mm-size lab crystals only; arsenic compound"),
 "sic": ("CVD / sintered SiC", 300, 300, 3.2, 4.0, 2700, 400, 400, 20, False, 1, "public", ""), "cbn": ("cBN sintered compact", 200, 200, 3.45, 4.7, 4500, 6000, 60, 6, False, 1, "public", "single-crystal 700+ only at mm size"),
 "gan": ("GaN wafer", 230, 230, 6.1, 5.6, 1200, 8000, 150, 1.0, False, 2, "public", ""), "sapphire": ("Sapphire", 35, 35, 3.98, 5.3, 2200, 100, 300, 50, False, 1, "public", "low k, very hard, optical"),
 "beo": ("BeO ceramic", 270, 270, 3.0, 7.5, 1200, 800, 100, 10, False, 5, "public", "beryllium dust is toxic: excluded by the safety gate"),
 "bp": ("Boron phosphide", 400, 400, 2.9, 3.5, 3000, 40000, 5, 1.0, False, 2, "public", "doubtful: mm-size lab crystals"),
 "cugr": ("Cu-graphite flake composite (aligned)", 600, 150, 5.5, 8, 80, 150, 300, 20, False, 1, "public", ""), "alsic": ("Al-SiC metal-matrix", 190, 190, 3.0, 7.5, 600, 60, 400, 30, False, 1, "public", "CTE-matched to ceramics"),
 "cumo": ("Cu-Mo / Cu-W", 220, 220, 9.9, 6.5, 200, 100, 200, 10, False, 1, "public", "heavy"), "si": ("Silicon", 150, 150, 2.33, 2.6, 1000, 5, 300, 20, False, 1, "public", ""),
 "si3n4": ("Si3N4 ceramic", 90, 90, 3.2, 3.0, 1500, 300, 300, 10, False, 1, "public", ""),
 "vapor": ("Vapor chamber plate (the loops idea, effective k)", 5000, 100, 2.5, 17, 50, 100, 300, 3.0, False, 1, "the", "effective value; orientation, dry-out and 3 mm minimum thickness limits; not a solid"),
}
def feas(m, dia, t, case):
    n = P[m]; sz = CASE[case]["size"]
    if n[10] >= 4: return False
    if m == "vapor" and t < 3.0: return False
    if m == "diamond": return (t <= 2.0 * sz and dia <= 120 * sz) or (t <= 5 and dia <= 25 * sz)
    if n[9]: return dia <= n[7] * sz                                       # laminate / sheet: thickness built up
    return dia <= n[7] * sz and t <= n[8] * sz
INT_R = 5e-6                                                               # bonded interface resistance m2K/W (A)
def stack(layers, t_mm, case):
    """layers: [(id, frac)]; returns (kxy, kz, rho, cost_per_kg, cte)."""
    kf = CASE[case]["kf"]; kxy = sum(P[m][1] * f for m, f in layers) * kf; invkz = sum(f / (P[m][2] * kf) for m, f in layers) + INT_R * (len(layers) - 1) / (t_mm * 1e-3)
    rho = sum(P[m][3] * f for m, f in layers); cost = sum(P[m][6] * P[m][3] * f for m, f in layers) / rho * CASE[case]["cost"]; return kxy, 1.0 / invkz, rho, cost
def song(kxy, kz, t_mm, a_mm, b_mm, h):
    k = math.sqrt(kxy * kz); t = t_mm * 1e-3 * math.sqrt(kxy / kz); a, b = a_mm * 1e-3, b_mm * 1e-3; e = a / b; tau = t / b; Bi = h * b / k
    lam = math.pi + 1 / (math.sqrt(math.pi) * e); th = math.tanh(lam * tau); Phi = (th + lam / Bi) / (1 + lam / Bi * th)
    psi = e * tau / math.sqrt(math.pi) + 0.5 * (1 - e) ** 1.5 * Phi / math.sqrt(math.pi) * 2 ** 0 if False else (e * tau / math.sqrt(math.pi) + (1 - e) * Phi / math.sqrt(math.pi))
    return psi / (k * a * math.sqrt(math.pi))
USES = {"U3 top spreader foil (40 mm, 0.5 mm, source 20 mm square, h 20 kW/m2K)": dict(t=0.5, dia=40, a=11.3, b=20, h=20000),
        "U4 base plate (5 mm, 100 mm dia, source 30 mm, h 5 kW/m2K) - group-2 flag": dict(t=5.0, dia=100, a=15, b=50, h=5000)}
def plates(use, case):
    u = USES[use]; ids = [m for m in P if P[m][10] < 4 and m != "diamond"]; out = []
    cands = []
    for k in (1, 2, 3):
        for combo in itertools.combinations(ids, k):
            fr = [(1.0,)] if k == 1 else ([(f, 1 - f) for f in (0.2, 0.4, 0.5, 0.6, 0.8)] if k == 2 else [(0.4, 0.3, 0.3), (0.6, 0.2, 0.2), (0.2, 0.4, 0.4), (0.34, 0.33, 0.33)])
            for f in fr: cands.append(list(zip(combo, f)))
    def ev(layers):
        if not all(feas(m, u["dia"], u["t"] * f, case) for m, f in layers): return None
        kxy, kz, rho, cost = stack(layers, u["t"], case); R = song(kxy, kz, u["t"], u["a"], u["b"], u["h"]); mass = rho * math.pi * (u["dia"] / 20) ** 2 * (u["t"] / 10) / 1000; usd = mass * cost
        cte = sum(P[m][4] * f for m, f in layers); return dict(layers=[(m, round(f, 2)) for m, f in layers], R=R, kxy=kxy, kz=kz, mass_kg=mass, usd=usd, cte=cte, J=1 / R / (1 + usd / 1000.0))
    base = [("diamond", 1.0)]; bd = None
    d = P["diamond"]; kxy, kz, rho, cost = stack(base, u["t"], case); R = song(kxy, kz, u["t"], u["a"], u["b"], u["h"]); mass = rho * math.pi * (u["dia"] / 20) ** 2 * (u["t"] / 10) / 1000
    bd = dict(R=R, usd=mass * cost, feasible=feas("diamond", u["dia"], u["t"], case), J=1 / R / (1 + mass * cost / 1000.0))
    res = [r for r in (ev(c) for c in cands) if r]; res.sort(key=lambda r: -r["J"])
    # also best without the cost term (pure thermal) so the swap is judged on heat first
    for r in res: r["prov"] = "the+the" if all(P[m][11] == "the" for m, _ in r["layers"]) and len(r["layers"]) > 1 else ("the" if all(P[m][11] == "the" for m, _ in r["layers"]) else ("public" if all(P[m][11] == "public" for m, _ in r["layers"]) else "the+public"))
    return dict(baseline=bd, best_thermal=sorted(res, key=lambda r: r["R"])[:5], top=res[:40], top_solid=[r for r in res if all(m != "vapor" for m, _ in r["layers"])][:40], n=len(res), best_his_only=[r for r in res if r["prov"] in ("the", "the+the")][:5])
def tim(case):
    C, L, CAL = T._media; RK, RC = T.T3_RK[case], T.T3_RC[case]; mats = ["[REDACTED media A]", "silicone", "epoxy", "paraffin", "peg", "beeswax"]
    fl = [f for f in C.FILLERS if f in ("aln", "bn", "sic", "graphite", "gnp", "cnt", "cu", "ag", "al", "al2o3", "zno", "mgo")]
    def one(mx, f1, d, phi, f2=None, phi2=0.0):
        if mx == "[REDACTED media A]" and (f1 in ("cu", "ag", "al", "zno") or f2 in ("cu", "ag", "al", "zno")): return None
        s1 = L.FSHAPES[f1][0]; k = L.mix_k(C.MATS[mx]["k"], C.MATS[f1]["k"], phi, s1, d, Rk=RK)
        if k is None or L.eta_rel(phi, s1) > C.PASTE_ETA_REL_MAX: return None
        blt = L.blt_um(d, phi, s1)
        if f2:
            s2 = L.FSHAPES[f2][0]; k2 = L.mix_k(k, C.MATS[f2]["k"], phi2, s2, d, Rk=RK)
            if k2 is None or L.eta_rel(phi + phi2, s2) > C.PASTE_ETA_REL_MAX: return None
            k = k2; blt = max(blt, L.blt_um(d, phi2, s2))
        return L.r_tim(k * CASE[case]["kf"] / 1.0 if False else k, blt, RC) + CAL
    out = []; D = [0.3, 1, 3, 10, 30]; PH = [0.1, 0.2, 0.3, 0.4, 0.5]
    for mx in mats:
        for d in D:
            for p1 in PH:
                r = one(mx, "diampow", d, p1)
                if r: out.append(dict(layers=[(mx, 1.0), ("diampow", p1)], R=r, J=1 / r, prov="baseline"))
                for f1 in fl:
                    r = one(mx, f1, d, p1)
                    if r: out.append(dict(layers=[(mx, 1.0), (f1, p1)], R=r, J=1 / r, prov="single"))
                    for f2 in fl:
                        if f2 <= f1: continue
                        for p2 in (0.1, 0.2, 0.3):
                            r = one(mx, f1, d, p1, f2, p2)
                            if r: out.append(dict(layers=[(mx, 1.0), (f1, p1), (f2, p2)], R=r, J=1 / r, prov="blend"))
    base = max((o for o in out if o["prov"] == "baseline"), key=lambda o: o["J"]); non = sorted((o for o in out if o["prov"] != "baseline"), key=lambda o: -o["J"])
    the = {"aln", "bn", "graphite", "gnp", "cu", "ag", "[REDACTED media A]", "silicone", "epoxy", "paraffin", "peg", "beeswax"}
    for o in non: o["his_only"] = all(m in the for m, _ in o["layers"])
    seen = set; top = []
    for o in non:
        key = (o["layers"][0][0], tuple(sorted(m for m, _ in o["layers"][1:])))
        if key in seen: continue
        seen.add(key); top.append(o)
        if len(top) >= 12: break
    return dict(baseline=base, top=top, n=len(non))
def film(case):
    # U2 bond-fill film between dies: film through-plane k (thin-film values (A), doubtful) x pillar fraction (the Cu pillars take signal area 5-20 %)
    kfilm = {"thin CVD diamond film": (300, "baseline"), "diamond-like film (the saved ceiling)": (8, "the"), "Si3N4 film (the saved near)": (20, "the"), "AlN sputtered film": (35, "the"), "SiC film": (60, "public"), "BN film": (15, "the"),
             "graphene stack (through-plane)": (5, "the"), "Al2O3 ALD": (2.5, "public"), "BAs thin film (lab)": (200, "the"), "cBN film": (100, "public"), "GaN film": (60, "public"), "AlN+Cu pillars+BN layered": (None, "the+the")}
    out = []
    for nme, (k, pv) in kfilm.items:
        if k is None: continue
        for pil in (0.0, 0.05, 0.10, 0.20):
            G = (pil * 400 + (1 - pil) * k * CASE[case]["kf"]) * (1 - pil); out.append(dict(layers=[(nme, 1 - pil), ("Cu pillars", pil)], G=G, J=G, prov=pv))
    # combos: two films stacked in series is worse than the best single; mixed in parallel areas (pillar + two film regions)
    for (n1, (k1, p1)), (n2, (k2, p2)) in itertools.combinations([(a, b) for a, b in kfilm.items if b[0] and b[1] != "baseline"], 2):
        for pil in (0.05, 0.10):
            for w in (0.3, 0.5, 0.7):
                G = (pil * 400 + (1 - pil) * (w * k1 + (1 - w) * k2) * CASE[case]["kf"]) * (1 - pil); out.append(dict(layers=[(n1, round((1 - pil) * w, 3)), (n2, round((1 - pil) * (1 - w), 3)), ("Cu pillars", pil)], G=G, J=G, prov="the+the" if p1 == p2 == "the" else "the+public"))
    base = max([o for o in out if o["prov"] == "baseline"], key=lambda o: o["J"]); his_dl = max([o for o in out if o["layers"][0][0].startswith("diamond-like") and len(o["layers"]) == 2], key=lambda o: o["J"])
    ranked = sorted([o for o in out if o["prov"] != "baseline"], key=lambda o: -o["J"]); seen = set; top = []
    for o in ranked:
        key = tuple(sorted(m for m, _ in o["layers"]))
        if key in seen: continue
        seen.add(key); top.append(o)
        if len(top) >= 8: break
    return dict(baseline=base, his_saved=his_dl, top=top)
if __name__ == "__main__":
    out = {}
    for case in CASE:
        out[case] = {"U1 TIM filler (diamond powder baseline)": tim(case), "U2 bond-fill film": film(case)}
        for use in USES: out[case][use] = plates(use, case)
    json.dump(dict(P={k: list(v) for k, v in P.items}, res=out), open(os.path.join(HERE := os.path.dirname(os.path.abspath(__file__)), "ck", "diamond_all.json"), "w"), indent=1, default=str)
    for case, v in out.items:
        for use, r in v.items:
            b = r["baseline"]; t = r["top"][0]; print(case, use[:30], "base", {k: (round(x, 5) if isinstance(x, float) else x) for k, x in b.items if k in ("R", "G", "J", "usd", "feasible")}, "| top", [m for m, _ in t["layers"]], round(t.get("R", t.get("G", 0)), 5), t.get("prov"))
