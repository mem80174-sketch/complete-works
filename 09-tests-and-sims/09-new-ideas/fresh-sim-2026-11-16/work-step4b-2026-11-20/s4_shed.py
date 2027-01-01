#!/usr/bin/env python3
"""STEP 4 SHED-JACKET + SNAKE-DESIGN module (project : ' its skin; find the ').
Applications: heat shield, nozzle skirt, throat, fin leading edge, catch-arm / pad surface (and the snake features on the vehicle shape). Jacket = cheap outer layer replaced after each flight (or each use).
Pareto optimisation (cost per flight, weight, effectiveness) over every combination of material x thickness x layers x attachment x 256 snake-feature subsets, in worst / middle / best.
SNAKE biology (public): overlapping (imbricate) scales; belly scutes (grip); skin microtexture (friction / wear); layered shedding (ecdysis, outer layer separates along a release layer); heat-sensing pit organs (infrared); body undulation (serpentine flex);
coiling (spiral wrap, constriction); sidewinding (alternating contact patches). PUBLIC overlaps: ablative / sacrificial TPS (PICA, cork-phenolic, carbon-phenolic), peel-off / tear-off layers, snake-scale biomimetic surfaces (friction, kirigami skins),
serpentine and coiled heat-exchanger channels, infrared bolometer arrays, roll-averaged heating. The: the disposable shed jacket on shield / throat / nozzle / fins with layered shedding and snake features combined, and the cost-weight-effectiveness sweet spot.
First-order pointers; (A) = assumed. Earliest earlier words: ablative / sacrificial layers none; 'jacket' coolant jackets (#0394 copper / base changes), heat shield , TPS #0647."""
import os, sys, json, math, itertools, time
import numpy as np
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
CS = ("worst", "mid", "best"); SIG = 5.670e-8
MAT = {  # k W/mK, rho kg/m3, H effective heat of ablation / mass-loss J/kg, T_use K, $ per kg, public note (A)
 "stainless foil": (20.0, 7900.0, 6.0e6, 1700.0, 5.0, "cheap, melts / oxidises"), "ceramic felt (alumina-silica)": (0.15, 150.0, 3.0e6, 1900.0, 200.0, "reusable-grade felt used as a throwaway"),
 "cork-phenolic": (0.10, 500.0, 1.0e7, 1500.0, 20.0, "PUBLIC launch-vehicle / pad ablator"), "carbon-phenolic": (0.5, 1450.0, 2.5e7, 3000.0, 100.0, "PUBLIC ablator; chars"),
 "carbon felt": (1.0, 100.0, 2.0e7, 2800.0, 50.0, "sublimates; oxidises in oxygen-rich gas"), "silica paper": (0.05, 200.0, 2.0e6, 1600.0, 30.0, "cheap insulation"),
 "aluminium foil + aerogel": (0.05, 300.0, 1.0e6, 900.0, 15.0, "melts early; only for cool zones"), "cheap foil with a thin BAs-class coating": (200.0, 5000.0, 1.0e7, 1200.0, 400.0, "spreader jacket; BAs decomposes above ~1200 K")}
THK = [0.2e-3, 0.5e-3, 1e-3, 2e-3, 5e-3, 10e-3]; LAY = [1, 2, 3, 5]; ATT = {"bonded (glued)": 400.0, "mechanical clips": 150.0, "peel-off over a release layer": 60.0}     # handling cost $ per m2 per flight (A)
APPS = {"heat shield": dict(area=1000.0, q=dict(worst=1.2e6, mid=0.8e6, best=0.5e6), dur=dict(worst=500, mid=600, best=700), Rref=0.04 / 0.15, Tc=300.0, rad=True, w_cost=1.0),
        "nozzle skirt": dict(area=500.0, q=dict(worst=12e6, mid=8e6, best=4e6), dur=dict(worst=185, mid=185, best=185), Rref=4.3e-6 * 20, Tc=500.0, rad=False, w_cost=1.0),
        "throat": dict(area=1.0, q=dict(worst=200e6, mid=170e6, best=120e6), dur=dict(worst=185, mid=185, best=185), Rref=4.3e-6, Tc=180.0, rad=False, w_cost=1.0),
        "fin leading edge": dict(area=20.0, q=dict(worst=4.0e6, mid=2.5e6, best=1.5e6), dur=dict(worst=400, mid=400, best=400), Rref=0.04 / 0.15, Tc=300.0, rad=True, w_cost=1.0),
        "catch-arm / pad surface": dict(area=60.0, q=dict(worst=4e6, mid=2e6, best=1e6), dur=dict(worst=20, mid=12, best=8), Rref=2e-3, Tc=300.0, rad=True, w_cost=1.0)}
SNK = ["overlapping scales", "belly scutes (grip / catch)", "skin microtexture (wear)", "layered shedding (peel one layer)", "heat-sensing pit organs (IR)", "body undulation (serpentine flex)", "coiling (spiral wrap)", "sidewinding (alternating contact / roll)"]
EFF = dict(  # per case: (worst, mid, best) effect sizes (A)
    scales_gap=(0.05, 0.10, 0.15), micro=(0.10, 0.20, 0.30), pit_detect=(0.50, 0.70, 0.85), flex_life=(0.05, 0.15, 0.30), coil_nu=(0.10, 0.20, 0.30), side_spread=(0.10, 0.30, 0.60), grip=(0.0, 0.5, 1.0))
def snake_sets:
    return list(itertools.product((0, 1), repeat=8))
def base(app, cs, mat, t, nl, att):
    A = APPS[app]; i = CS.index(cs); k, rho, H, Tu, usd, _ = MAT[mat]; q = A["q"][cs]; dur = A["dur"][cs]; eps = 0.85
    ft = 0.55 if A["rad"] else 1.0                                       # transient factor for the shield-type cases (A)
    Tt = t * nl                                                           # total jacket thickness
    Rj = Tt / k; qcond = (Tu - A["Tc"]) / (Rj + A["Rref"]); qrad = eps * SIG * Tu ** 4 if A["rad"] else 0.0
    exc = max(0.0, q * ft - qcond - qrad)                                 # flux that has to be eaten by ablation / mass loss
    rec = exc * dur / (rho * H) * (0.5 if A["rad"] else 1.0)             # recession depth per flight, triangular pulse halves it on shield-type cases
    surv = min(1.0, Tt / rec) if rec > 0 else 1.0
    fins = Rj / (Rj + A["Rref"])
    mass_a = rho * Tt; mass = mass_a * A["area"]; cost_mat = mass * usd
    handle = ATT[att] * A["area"]
    return dict(rec=rec, surv=surv, fins=fins, mass=mass, mass_a=mass_a, cost_mat=cost_mat, handle=handle, Tt=Tt, area=A["area"], usd=usd, rho=rho, layer_t=t)
def run:
    t0 = time.time; SS = np.array(snake_sets, dtype=float); nS = len(SS); out = {}; combos = 0
    sc, bs, mt, ls, pt, un, co, sw = [SS[:, j] for j in range(8)]
    for app in APPS:
        out[app] = {}
        for cs in CS:
            i = CS.index(cs); E = {k: v[i] for k, v in EFF.items}; pts = []
            for mat, t, nl, att in itertools.product(MAT, THK, LAY, ATT):
                b = base(app, cs, mat, t, nl, att)
                if ls.any is False: pass
                # snake effects (vectorised over the 256 subsets); layered shedding only meaningful if more than one layer
                edge = 1.0 + 0.15 * (1 - sc * E["scales_gap"] / 0.15 * 1.0) if False else 1.0 + 0.15 - sc * E["scales_gap"]       # gap / edge loss share
                rec = b["rec"] * (1 - E["micro"] * mt) * edge / (1 + E["side_spread"] * sw * (1 if app in ("throat", "nozzle skirt", "fin leading edge", "heat shield") else 0))
                surv = np.where(rec > 0, np.minimum(1.0, b["Tt"] / np.maximum(rec, 1e-12)), 1.0)
                shed = np.where((ls > 0) & (nl > 1), np.minimum(1.0, np.ceil(np.maximum(rec, 1e-12) / b["layer_t"]) / nl), 1.0)    # share of the jacket replaced after the flight
                shed = np.where(rec <= 0, np.where((ls > 0) & (nl > 1), 1.0 / nl, 1.0), shed)
                mass = b["mass"] * (1 + 0.03 * sc + 0.02 * bs + 0.01 * mt + 0.05 * (ls > 0) * (nl > 1) + 0.002 * pt + 0.01 * un + 0.01 * co + 0.0 * sw)
                cost = (b["cost_mat"] * shed * (1 + 0.05 * sc + 0.03 * bs + 0.08 * mt + 0.05 * ((ls > 0) & (nl > 1)) * nl + 0.01 * pt + 0.04 * un + 0.05 * co) + b["handle"] * (1 + 0.1 * shed * 0) * np.where(ls > 0, 0.5 + 0.5 * shed, 1.0))
                mult = (1 + E["flex_life"] * un) * (1 + 0.5 * E["coil_nu"] * co * (1 if app in ("throat", "nozzle skirt") else 0.3)) * (1 + 0.1 * E["pit_detect"] * pt) * (1 + 0.2 * E["grip"] * bs * (1 if app in ("fin leading edge", "catch-arm / pad surface") else 0.0))
                eff = np.minimum(1.0, b["fins"] * surv * mult)
                for s in range(nS): pts.append((cost[s], mass[s], eff[s], mat, t, nl, att, s))
            combos += len(pts)
            arr = np.array([(p[0], p[1], p[2]) for p in pts])
            c_, m_, e_ = arr[:, 0], arr[:, 1], arr[:, 2]
            # Pareto front (minimise cost, mass; maximise effectiveness): sort by cost then sweep
            order = np.lexsort((-e_, m_, c_)); front = []; best_m_for_e = []
            # exact 3-D front by filtering with a skyline on a coarse effectiveness grid
            idx = order; fr = []
            ys = []  # list of (mass, eff) of kept points, we keep a staircase per cost ascending
            for j in idx:
                dom = False
                for (mm, ee) in ys:
                    if mm <= m_[j] and ee >= e_[j]: dom = True; break
                if not dom:
                    fr.append(j); ys = [(mm, ee) for (mm, ee) in ys if not (m_[j] <= mm and e_[j] >= ee)] + [(m_[j], e_[j])]
                if len(fr) > 4000: break
            fr = np.array(fr); cn = c_[fr] / max(c_[fr].max, 1e-9); mn = m_[fr] / max(m_[fr].max, 1e-9); en = e_[fr] / max(e_[fr].max, 1e-9)
            dist = np.sqrt(cn ** 2 + mn ** 2 + (1 - en) ** 2); sw_ = fr[int(np.argmin(dist))]
            # utility sweet spot restricted to effective jackets (effectiveness >= 0.5 of the best)
            ok = fr[e_[fr] >= 0.5 * e_[fr].max]
            kn = ok[int(np.argmin(np.sqrt((c_[ok] / c_[ok].max) ** 2 + (m_[ok] / m_[ok].max) ** 2 + (1 - e_[ok] / e_[ok].max) ** 2)))] if len(ok) else sw_
            def d(j): p = pts[j]; return dict(cost_per_flight=p[0], weight_kg=p[1], effectiveness=p[2], material=p[3], thickness_mm=p[4] * 1e3, layers=p[5], attachment=p[6], snake=[SNK[q] for q in range(8) if SS[p[7]][q]])
            none = [j for j, p in enumerate(pts) if p[7] == 0]; plain_best = max(none, key=lambda j: pts[j][2] / (1 + pts[j][0] / 1e5) / (1 + pts[j][1] / 1e3))
            out[app][cs] = dict(configs=len(pts), pareto=len(fr), feasible_effective=int(np.sum(e_ > 0.5)), sweet_spot=d(kn), sweet_spot_raw=d(sw_), best_effectiveness=d(int(np.argmax(e_))), cheapest_effective=d(int(np.argmin(np.where(e_ > 0.5 * e_.max, c_, 1e18)))), lightest_effective=d(int(np.argmin(np.where(e_ > 0.5 * e_.max, m_, 1e18)))),
                                best_without_snake=d(plain_best), snake_gain_at_sweet_spot=pts[kn][2] / max(max(pts[j][2] for j in none if True), 1e-9) if False else None,
                                zero_effect=int(np.sum(e_ <= 0.05)), jacket_survives_share=float(np.mean(e_ > 0.5)), max_eff=float(e_.max))
            # feature value: best effectiveness among sets containing each snake feature vs none, and share of the Pareto front that uses it
            fv = {}
            sidx = np.array([p[7] for p in pts])
            for q, nm in enumerate(SNK):
                sel = SS[sidx][:, q] > 0; fv[nm] = dict(best_eff=float(e_[sel].max), mean_eff=float(e_[sel].mean), in_pareto_share=float(np.mean(SS[sidx[fr]][:, q] > 0)), mean_cost=float(c_[sel].mean), mean_weight=float(m_[sel].mean))
            fv["no snake feature"] = dict(best_eff=float(e_[sidx == 0].max), mean_eff=float(e_[sidx == 0].mean), in_pareto_share=float(np.mean(sidx[fr] == 0)), mean_cost=float(c_[sidx == 0].mean), mean_weight=float(m_[sidx == 0].mean))
            out[app][cs]["features"] = fv
            # permanent (non-disposable) comparison: same material, one-time cost spread over 10 flights is not applicable here: report how many flights the sweet-spot jacket must last to beat a 10-flight reusable alternative at 1.5x cost
            sp = pts[kn]; out[app][cs]["break_even_note"] = f"sweet-spot jacket costs ${sp[0]:,.0f} per flight for {sp[1]:,.0f} kg"
            out[app][cs]["rec_mm_sweet"] = base(app, cs, sp[3], sp[4], sp[5], sp[6])["rec"] * 1e3
    # robust sweet spot: the middle-case sweet spot evaluated in worst and best (same configuration)
    res = dict(total_configs=combos, per_app=out, snake=SNK, materials={k: dict(zip(("k", "rho", "H", "T_use", "usd_per_kg", "note"), v)) for k, v in MAT.items}, wall_s=time.time - t0)
    res["vehicle_snake"] = vehicle_snake
    res["public"] = ["PUBLIC: ablative / sacrificial TPS (PICA, cork-phenolic, carbon-phenolic), peel-off and tear-off layers, snake-scale biomimetic surfaces (friction, kirigami), serpentine and coiled heat-exchanger channels, infrared pit-style bolometers, roll-averaged heating", "the: the cheap disposable jacket shed after each flight on shield / nozzle / throat / fins, layered shedding, snake features combined with the channels and shapes, and the cost-weight-effectiveness sweet spot"]
    res["carry_forward"] = [dict(item="Real ablation / mass-loss rates and heat of ablation of cheap jacket materials in the engine gas (not in the public record at this flux)", why="a single effective heat of ablation per material is assumed; throat and nozzle fluxes are 10-100x shield fluxes", test_later="arc-jet and hot-gas rig coupons of each jacket material"), dict(item="Jacket attachment and release (peel-off) behaviour at temperature and in a pressure field", why="handling cost per m2 is assumed", test_later="peel / pull tests after thermal cycling"), dict(item="Snake-feature effect sizes (microtexture wear, scale overlap gap heating, pit sensing, undulation flex, coiling, sidewinding)", why="assumed from public biomimetics trends only", test_later="coupon tests per feature"), dict(item="Disposal / debris from shed jackets (launch pad, catch arm) and environmental limits", why="not modelled", test_later="lawyer / environmental review"), dict(item="Export control (ITAR / EAR) for thermal-protection jackets", why="same as the engine and vehicle tracks", test_later="lawyer / export-control review")]
    json.dump(res, open(W + "/ck/shed_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/shed_results.json", 0o600); return res
def vehicle_snake:
    import s4_vehicle as VH
    out = {}
    f = dict(scales=(0.99, 0.97, 0.94), roll=(0.99, 0.95, 0.90), ir=(1.0, 1.0, 1.0))
    # snake-like elongated bodies added temporarily
    sb = {"snake-like long thin body SI 0.25, pointed end forward": ("pointed end forward", 0.25), "snake-like long thin body SI 0.25, belly first": ("broadside (belly first)", 0.25), "elongated egg SI 0.40, belly first": ("broadside (belly first)", 0.40)}
    for nm, (o, si) in sb.items:
        g = VH.egg_geom(si, 0.1, o); VH.BODIES[nm] = dict(R_tip=g["R_tip"], R_body=g["R_body"], A=g["A"], Cd=g["Cd"], mass_pct=0.5, family="snake-body")
    for ci, cs in enumerate(CS):
        rows = {}
        for bn in [list(VH.BODIES)[0]] + list(sb):
            r0 = VH.evaluate(cs, bn, VH.FINS[0], VH.UMB[0], VH.VENTS[0], VH.MATS[0], 0, 0, 0); q_f = f["scales"][ci] * f["roll"][ci]
            rows[bn] = dict(Tmax_K=r0["Tmax_K"], Tmax_with_scales_and_roll_K=r0["Tmax_K"] * q_f ** 0.25, margin_K=r0["margin_K"], margin_with_snake_K=1920.0 - r0["Tmax_K"] * q_f ** 0.25)
        best = VH.exhaustive_best(cs) if hasattr(VH, "exhaustive_best") else None
        out[cs] = dict(rows=rows, scales_factor=f["scales"][ci], roll_factor=f["roll"][ci], note="scale overlap lowers gap / edge heating and sidewinding-style roll averages the hot side; a snake-like thin body has a small frontal area and a small nose radius, so it heats more (public blunt-body rule)")
    for nm in sb: VH.BODIES.pop(nm, None)
    return out
if __name__ == "__main__":
    r = run; print("configs", r["total_configs"], round(r["wall_s"]))
    for app in APPS:
        for cs in CS:
            o = r["per_app"][app][cs]; s = o["sweet_spot"]; print(app, cs, "pareto", o["pareto"], "eff>0.5", o["feasible_effective"], "sweet", s["material"][:18], round(s["thickness_mm"], 1), s["layers"], s["attachment"][:6], "$%.0f" % s["cost_per_flight"], "%.0f kg" % s["weight_kg"], "E %.2f" % s["effectiveness"], len(s["snake"]), "maxE %.2f" % o["max_eff"])
