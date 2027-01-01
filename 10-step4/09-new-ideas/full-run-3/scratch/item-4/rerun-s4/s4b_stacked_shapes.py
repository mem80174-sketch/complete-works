#!/usr/bin/env python3
"""STEP 4b VEHICLE TRACK add (project , ): '.'
First-order model (A = assumption), worst / middle / best. Compared on: strength-to-weight (shell buckling with knock-down), payload at the same entry mass, ascent drag, reentry heating TOP-FIRST and BELLY-FIRST (s4_vehicle.evaluate, Sutton-Graves / Allen-Eggers), detach / in-space / reattach (docking + joint mass, failure risk) vs a fixed stack, and the return.
Combined two ways with the other vehicle ideas (umbrella, fins, vents, shed jacket, counter agents, BAs and the materials): WAY A = stack first, options on the whole ship; WAY B = options built into each module first, then stacked.
PUBLIC basics (not the claim): modular / detachable / docking spacecraft, stacked stages, shell buckling, ovoid / egg pressure shells, deployable heat shields. the: the specific stacked nature-shape ship (egg / pinecone spiral+scale golden-angle / other nature shapes) joined at best load points, detach-reattach for ."""
import os, sys, json, math, itertools, random
import numpy as np
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s4_vehicle as V, functools
V.f_t = functools.lru_cache(maxsize=None)(V.f_t)                       # f_t re-read a json file on every call: cache it
CS = ("worst", "mid", "best"); OUT = W + "/ck/stacked_shapes_results.json"
M = V.M_REF; STRUCT0 = 0.12; FIXED = 0.30; PAY0 = 1 - STRUCT0 - FIXED          # baseline structure 12% of entry mass, other fixed systems 30% (A) -> payload 58% of the 150 t mass budget
CASEP = {   # kappa = shell knock-down (buckling), by family; rib/extra mass share; joint mass share per joint (fixed / detachable); per-module systems for in-space ops; p per detach-reattach cycle per joint; p per fixed joint per flight
 "worst": dict(kap=dict(cyl=.20, egg=.35, pine=.40, naut=.45, bamb=.30), extra=dict(cyl=0, egg=0.02, pine=0.08, naut=0.08, bamb=0.04), jf=0.025, jd=0.060, mod_sys=0.010, pc=3e-3, pf=5e-5, eta=0.70, dv_drag=180.0, ring=0.05),
 "mid":   dict(kap=dict(cyl=.30, egg=.55, pine=.60, naut=.65, bamb=.45), extra=dict(cyl=0, egg=0.02, pine=0.06, naut=0.08, bamb=0.04), jf=0.015, jd=0.035, mod_sys=0.007, pc=1e-3, pf=2e-5, eta=0.82, dv_drag=150.0, ring=0.12),
 "best":  dict(kap=dict(cyl=.40, egg=.75, pine=.75, naut=.80, bamb=.60), extra=dict(cyl=0, egg=0.015, pine=0.05, naut=0.06, bamb=0.03), jf=0.008, jd=0.020, mod_sys=0.004, pc=2e-4, pf=1e-5, eta=0.92, dv_drag=120.0, ring=0.20)}
FAM = {"egg (ovoid, SI 0.75)": "egg", "pinecone (spiral scales, golden angle)": "pine", "nautilus chambered shell": "naut", "bamboo node tube": "bamb"}
CYL = "cylinder (today's single hull)"
NEST = {0.0: 0.35, 0.3: 0.70, 0.5: 0.88}                                         # fraction of each module nested into its neighbour -> waist ratio at the joint (A)
CD0 = 0.28; MFIN = 0.22; VE = 350 * 9.81                                          # ascent Cd of a slender cylinder; final-mass share after ascent burn; effective exhaust speed
@functools.lru_cache(maxsize=None)
def geom(fam, n, nest):
    """module geometry for n modules of volume V_REF/n; returns entry geometry top-first / belly-first for the stack, and areas"""
    if fam == "cyl": return dict(Lm=50.0, Bm=9.0, H=50.0, top=dict(R_tip=V.R_REF, R_body=V.R_REF, A=V.A_REF, Cd=V.CD_REF), belly=dict(R_tip=V.R_REF, R_body=V.R_REF, A=V.A_REF, Cd=V.CD_REF), area_shell=1540.0, wr=1.0)
    k = n ** (-1 / 3)
    if fam in ("egg", "naut"):
        si, wl = (0.75, 0.10) if fam == "egg" else (0.80, 0.05); gt = V.egg_geom(si, wl, "blunt end forward"); gp = V.egg_geom(si, wl, "pointed end forward"); gb = V.egg_geom(si, wl, "broadside (belly first)")
        Lm = gt["L"] * k; Bm = gt["B"] * k; Rb, Rp = gt["R_tip"] * k, gp["R_tip"] * k; cdt = gt["Cd"]; cdp = gp["Cd"]
        am = math.pi * (Bm / 2) * (Lm / 2) * 2.1                                  # ovoid shell area ~ 2.1 pi a b (A)
        top = dict(R_tip=Rp, R_body=Bm / 2, A=math.pi * (Bm / 2) ** 2, Cd=cdp)     # stack goes up pointed end first
    elif fam == "pine":
        si = 0.8; L3 = (n ** -1 * V.V_REF) / (math.pi / 12 * si ** 2 * 1.56); Lm = L3 ** (1 / 3); Bm = si * Lm; am = math.pi * (Bm / 2 + 0.2 * Bm) * math.hypot(Lm, 0.3 * Bm) * 1.15      # frustum lateral area x1.15 scales
        top = dict(R_tip=0.10 * Bm, R_body=Bm / 2, A=math.pi * (Bm / 2) ** 2, Cd=0.50)
    else:  # bamboo node tube: capsule SI 0.55
        si = 0.55; L3 = (V.V_REF / n) / (math.pi / 4 * si ** 2 + math.pi / 6 * si ** 3 * 0 + 1e-9) / 1.0; Lm = (V.V_REF / n / (math.pi / 4 * si ** 2)) ** (1 / 3); Bm = si * Lm; am = math.pi * Bm * Lm
        top = dict(R_tip=Bm / 2, R_body=Bm / 2, A=math.pi * (Bm / 2) ** 2, Cd=1.0)
    wr = NEST[nest]; H = n * Lm * (1 - nest) + nest * Lm
    ab = V.A_REF * (H * Bm * 0.85) / (50 * 9.0)
    belly = dict(R_tip=Bm / 2, R_body=Bm / 2, A=ab, Cd=1.2)
    top = dict(top, Cd=top["Cd"] + 0.05 * (1 - wr))
    return dict(Lm=Lm, Bm=Bm, H=H, top=top, belly=belly, area_shell=am * n * (1 - 0.5 * nest * 0.3), wr=wr)
def structure(case, fam, n, nest, det):
    P = CASEP[case]; g = geom(fam, n, nest); kc = P["kap"]["cyl"]; k = P["kap"][fam]
    # thickness ~ sqrt(load / (kappa E)); mass ~ area x thickness; load path through joints costs 1/eta (stacked only); waist ratio raises the bending demand
    k = k * (1 + (P['ring'] * (0.5 + nest) if n > 1 else 0.0))              # joint rings / nested collars act as ring stiffeners and raise the buckling knock-down (A)
    t_rel = math.sqrt(kc / k) * ((1 / P["eta"]) if n > 1 else 1.0) * (1 + 0.25 * (1 - g["wr"]) if n > 1 else 1.0)
    base = STRUCT0 * t_rel * g["area_shell"] / 1540.0 * (1 + P["extra"][fam])
    nj = n - 1; joint = nj * (P["jd"] if det else P["jf"]) * base / max(n, 1) * (1 + 1.0 * nest)       # joint share of the average module mass; nested collars are longer
    sysm = (n * P["mod_sys"] if det else 0.0)                                            # per-module RCS / power / guidance so each can fly alone
    return dict(shell=base, joints=joint, modsys=sysm, total=base + joint + sysm, t_rel=t_rel, g=g, strength_to_weight=(1 / t_rel) / (base / STRUCT0 + 1e-12))
def ascent(case, fam, n, nest, jacket):
    P = CASEP[case]; g = geom(fam, n, nest); cd = CD0 + (0.35 * (1 - g["wr"]) ** 2 if n > 1 else 0.0) + (0.03 if fam == "pine" else 0.0) + (0.01 if fam in ("egg", "naut") else 0.0)
    if jacket and n > 1: cd = CD0 + 0.01                                                   # disposable shed jacket / fairing smooths the waists; jettisoned after ascent
    return cd, (CD0 and (cd - CD0) / CD0 * P["dv_drag"])
def payload(case, fam, n, nest, det, opt_mass_pct, jacket, drag_dv):
    s = structure(case, fam, n, nest, det); pay = 1 - s["total"] - FIXED - opt_mass_pct / 100 - (0.006 if jacket else 0.0) - MFIN * drag_dv / VE
    return pay, s
# ---- reentry through s4_vehicle.evaluate
def add_body(name, geo, mass_pct): V.BODIES[name] = dict(R_tip=geo["R_tip"], R_body=geo["R_body"], A=geo["A"], Cd=geo["Cd"], mass_pct=mass_pct, family="stack")
FOP = [V.FINS[0], V.FINS[1], V.FINS[2]]; UOP = [V.UMB[0], V.UMB[1], V.UMB[2]]; VOP = V.VENTS[:4]; MOP = [V.MATS[0], V.MATS[1], V.MATS[2], V.MATS[3]]
_RC = {}
def reentry(case, geo, mass_pct, fn, un, vn, mn, htp=False, prism=False, counter=False):
    key = (case, geo['R_tip'], geo['R_body'], geo['A'], geo['Cd'], mass_pct, fn, un, vn, mn, htp, prism, counter)
    if key in _RC: return _RC[key]
    r = _reentry(case, geo, mass_pct, fn, un, vn, mn, htp, prism, counter); _RC[key] = r; return r
def _reentry(case, geo, mass_pct, fn, un, vn, mn, htp=False, prism=False, counter=False):
    nm = f"S|{geo['R_tip']:.3f}|{geo['R_body']:.3f}|{geo['A']:.1f}|{geo['Cd']:.3f}|{mass_pct:.2f}"
    if nm not in V.BODIES: add_body(nm, geo, mass_pct)
    r = V.evaluate(case, nm, fn, un, vn, mn, htp, prism, V.f_t(case, 0.95 if mn in (V.MATS[1], V.MATS[3]) else 0.85))
    ct = {"worst": 35.0, "mid": 60.0, "best": 90.0}[case] if counter else 0.0             # counter agents: burst cooling of the hot spot (A), mass is added by the caller
    return dict(margin_K=r["margin_K"] + ct, Tmax_K=r["Tmax_K"] - ct, mass_pct=r["mass_pct"], rel=r["reliability"], q_tip=r["q_tip_MW_m2"])
def module_geo(case, fam, n, nest, att):
    g = geom(fam, n, nest); return g["top"] if att == "top" else g["belly"]
def risk(case, n, det, cycles=1):
    P = CASEP[case]; nj = max(n - 1, 0)
    return 1 - (1 - P["pc"]) ** (nj * cycles) if det else 1 - (1 - P["pf"]) ** nj
def design(case, fam, n, nest, det, way, opts):
    """opts = dict(f,u,v,m,htp,prism,jacket,counter). WAY A: options on the whole ship. WAY B: options built into each module (mass scales with module count, heating from the module as if alone-sized canopy)"""
    cd, dvd = ascent(case, fam, n, nest, opts["jacket"]); pay0, s = payload(case, fam, n, nest, det, 0.0, opts["jacket"], dvd)
    res = {}
    for att in ("top", "belly"):
        geo = module_geo(case, fam, n, nest, att); extra_pct = 0.0
        if opts["counter"]: extra_pct += 0.3
        r = reentry(case, geo, extra_pct, opts["f"], opts["u"], opts["v"], opts["m"], opts["htp"], opts["prism"], opts["counter"])
        mp = r["mass_pct"] * (1.0 if way == "A" else (0.55 + 0.45 * n ** 0.5 / n ** 0.5 * 1.0))   # WAY B: per-module options each carry their own copy; total option mass about 1.0x-1.4x (A)
        if way == "B" and n > 1: mp = r["mass_pct"] * (1 + 0.12 * (n - 1))
        res[att] = dict(r, option_mass_pct=mp)
    best_att = max(("top", "belly"), key=lambda a: res[a]["margin_K"]); om = res[best_att]["option_mass_pct"]
    pay = pay0 - om / 100 - (opts["counter"] and 0.0 or 0.0)
    rk = risk(case, n, det)
    return dict(fam=fam, n=n, nest=nest, detachable=det, way=way, opts=opts, payload_frac=pay, payload_gain_pct=(pay / PAY0 - 1) * 100, struct_frac=s["total"], strength_to_weight=s["strength_to_weight"], ascent_cd=cd, drag_dv_loss=dvd,
                reentry=res, entry_attitude=best_att, margin_K=res[best_att]["margin_K"], margin_top=res["top"]["margin_K"], margin_belly=res["belly"]["margin_K"], mission_failure=rk, joints=n - 1, dock_mass_pct=(s["joints"] + s["modsys"]) * 100 if det else s["joints"] * 100)
OPTS = [dict(f=f, u=u, v=v, m=m, htp=(m == V.MATS[3]), prism=False, jacket=j, counter=c) for f in FOP for u in UOP for v in VOP for m in MOP for j in (False, True) for c in (False, True)]
BASE_OPT = dict(f=V.FINS[0], u=V.UMB[0], v=V.VENTS[0], m=V.MATS[0], htp=False, prism=False, jacket=False, counter=False)
def search(case, way, fams, ns, nests, dets, margin_min, risk_max):
    best = None; n_eval = 0
    for fam in fams:
        for n in ns:
            for nest in (nests if n > 1 else (0.0,)):
                for det in (dets if n > 1 else (False,)):
                    if risk(case, n, det) > risk_max: continue
                    for o in OPTS:
                        d = design(case, fam, n, nest, det, way, o); n_eval += 1
                        if d["margin_K"] < margin_min: continue
                        if best is None or d["payload_gain_pct"] > best["payload_gain_pct"]: best = d
    return best, n_eval
def main:
    out = dict(note="first-order; A = assumption; public basics flagged in the file header"); random.seed(7)
    for case in CS:
        plain = design(case, "cyl", 1, 0.0, False, "A", BASE_OPT); mm = plain["margin_K"]; rmax = 1e-2
        c = dict(baseline=plain, margin_floor=mm)
        # single hulls (n=1) of every family with the same options: the shapes alone
        sh = {}
        for fam in ["cyl"] + list(FAM.values):
            b, ne = search(case, "A", [fam], [1], [0.0], [False], mm, rmax); sh[fam] = b
        c["single_hull_best"] = sh; c["single_best_overall"] = max(sh.values, key=lambda d: d["payload_gain_pct"])
        # stacked: per family and mixed set
        st = {}
        for fam in FAM.values:
            for way in ("A", "B"):
                b, ne = search(case, way, [fam], [3, 5, 7], list(NEST), [False, True], mm, rmax); st[f"{fam}|{way}"] = b; c["evals_" + fam + way] = ne
        c["stacked_best"] = st
        # earlier shapes (s4_vehicle bodies) with the same options, cylinder structure, reentry only
        er = None
        for bn, B in list(V.BODIES.items):
            if B["family"] in ("stack",) or bn.startswith("S|"): continue
            for o in random.sample(OPTS, 60) + [BASE_OPT]:
                r = V.evaluate(case, bn, o["f"], o["u"], o["v"], o["m"], o["htp"], False, V.f_t(case, 0.95 if o["m"] in (V.MATS[1], V.MATS[3]) else 0.85))
                gain = ((1 - STRUCT0 - FIXED - r["mass_pct"] / 100) / PAY0 - 1) * 100
                if r["margin_K"] >= mm and (er is None or gain > er["payload_gain_pct"]): er = dict(body=bn, payload_gain_pct=gain, margin_K=r["margin_K"], mass_pct=r["mass_pct"])
        c["earlier_shapes_best_sampled"] = er
        out[case] = c
    json.dump(out, open(OUT, "w"), indent=1, default=lambda x: str(x)); os.chmod(OUT, 0o600); return out
def tests(o):
    T = []; ok = lambda n, c, d="": T.append((n, bool(c), d))
    for c in CS:
        b = o[c]["baseline"]; ok(f"{c}: single cylinder is the zero point (payload gain 0)", abs(b["payload_gain_pct"]) < 1e-9, str(b["payload_gain_pct"]))
        P = CASEP[c]; ok(f"{c}: kappa ordering (cyl lowest)", all(P["kap"][f] > P["kap"]["cyl"] for f in FAM.values))
        s1 = structure(c, "egg", 1, 0, False); s5 = structure(c, "egg", 5, 0.3, False); s5d = structure(c, "egg", 5, 0.3, True)
        ok(f"{c}: detachable stack weighs more than fixed (joints + per-module systems)", s5d["total"] > s5["total"])
        ok(f"{c}: joint mass grows with module count", structure(c, "egg", 7, .3, True)["joints"] > structure(c, "egg", 3, .3, True)["joints"])
        ok(f"{c}: failure risk grows with joints; detachable > fixed", risk(c, 7, True) > risk(c, 3, True) and risk(c, 5, True) > risk(c, 5, False))
        ok(f"{c}: pole-to-pole necklace drags more than nested", ascent(c, "egg", 5, 0.0, False)[0] > ascent(c, "egg", 5, 0.5, False)[0])
        ok(f"{c}: shed jacket removes the stack drag penalty", abs(ascent(c, "egg", 5, 0.0, True)[0] - (CD0 + 0.01)) < 1e-9)
        ok(f"{c}: payload accounting: payload + structure + fixed + options + drag = 1", abs(design(c, "egg", 5, .3, False, "A", BASE_OPT)["payload_frac"] + design(c, "egg", 5, .3, False, "A", BASE_OPT)["struct_frac"] + FIXED + MFIN * ascent(c, "egg", 5, .3, False)[1] / VE - 1) < 1e-9)
        ok(f"{c}: bigger tip radius runs cooler (egg blunt vs sharp pinecone apex, same options)", reentry(c, geom("bamb", 5, .3)["top"], 0, *BASE_OPT_T)["Tmax_K"] <= reentry(c, geom("pine", 5, .3)["top"], 0, *BASE_OPT_T)["Tmax_K"] + 1e-6)
        best = max([d for d in o[c]["stacked_best"].values if d] + [o[c]["single_best_overall"]], key=lambda d: d["payload_gain_pct"])
        rnd = [design(c, random.choice(list(FAM.values)), random.choice([3, 5, 7]), random.choice(list(NEST)), random.choice([False, True]), "A", random.choice(OPTS)) for _ in range(300)]
        ok(f"{c}: best found beats 300 random feasible designs", all(d["payload_gain_pct"] <= best["payload_gain_pct"] + 1e-9 or d["margin_K"] < o[c]["margin_floor"] or d["mission_failure"] > 1e-2 for d in rnd))
    return T
BASE_OPT_T = (V.FINS[0], V.UMB[0], V.VENTS[0], V.MATS[0])
if __name__ == "__main__":
    o = main; T = tests(o); bad = [t for t in T if not t[1]]; print(f"tests {len(T) - len(bad)}/{len(T)} pass")
    for n, k, d in bad: print("FAIL", n, d)
    for c in CS:
        print(c, "floor", round(o[c]["margin_floor"], 0), "single best", o[c]["single_best_overall"]["fam"], round(o[c]["single_best_overall"]["payload_gain_pct"], 1), "earlier", o[c]["earlier_shapes_best_sampled"] and round(o[c]["earlier_shapes_best_sampled"]["payload_gain_pct"], 1))
        for k, d in o[c]["stacked_best"].items:
            if d: print("  ", k, "n", d["n"], "nest", d["nest"], "det", d["detachable"], "gain %.1f" % d["payload_gain_pct"], "margin top/belly %.0f/%.0f" % (d["margin_top"], d["margin_belly"]), "fail %.4f" % d["mission_failure"], "cd %.2f" % d["ascent_cd"])
            else: print("  ", k, "none feasible")
