#!/usr/bin/env python3
"""STEP 4b PART A3: MASS-LIMITED counter-agent pass (project  counter agents,  controlled bursts; asked again in ).
Same physics module as step 4 (s4_counter.evaluate, read-only import) but every option is capped by a REALISTIC agent mass budget per flight:
 heat shield (whole belly, ~1000 m2 modelled area, 600 s): 100 kg / 500 kg / 2 t / 8 t / 20 t   (PUBLIC context: a Starship-class vehicle carries ~1,200 t of propellant; 8 t is under 1% of that; 20 t is a visible payload hit) (A)
 throat (per engine, ring ~1 m2 modelled, 185 s): 0.5 kg / 2 kg / 10 kg / 50 kg / 200 kg  (engine dry mass is ~1.6 t; 33 engines on the booster) (A)
 nozzle skirt (per engine, 500 m2 modelled wetted area, 185 s): 20 kg / 100 kg / 500 kg / 2 t
Intensity is solved so mass = the budget (or less, if 3.0 is reached first); a lower-intensity fraction is also tested. Agents carried only for this job count against the budget; propellant bleed / pressurant
(nitrogen, methane) counts against the PROPELLANT budget (flagged, not free). worst / middle / best on the physics; pulses vs continuous vs sensor-triggered bursts compared AT THE SAME MASS.
All first-order pointers (A); PUBLIC overlaps: film / transpiration cooling, spray and gel fire-fighting, ablative layers, ice-composite (pykrete) shields, pulsed film cooling."""
import os, sys, json, math, itertools, time
import numpy as np
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s4_counter as C
CS = C.CS
BUD = {"heat shield": (100.0, 500.0, 2000.0, 8000.0, 20000.0), "throat": (0.5, 2.0, 10.0, 50.0, 200.0), "nozzle skirt": (20.0, 100.0, 500.0, 2000.0)}
ONBOARD = ("nitrogen gas (pressurant on board)", "methane bleed (propellant, endothermic cracking)", "liquid nitrogen", "liquid methane (propellant)")
FRAC = (1.0, 0.5, 0.25)

HOT = "sensor-triggered bursts, hot-spot only (no agent elsewhere)"
MODES = C.MODES + [HOT]
def evaluate(cs, loc, ag, mode, inten, chan, jkt):
    """step-4 physics (s4_counter.evaluate) with CORRECTED mass accounting. Step 4 reported the sensor-burst mass as inten*G0*area*dur*0.3 while its temperature model also gave the agent to the other 95% of the area at the base intensity; the corrected mass is
    inten*G0*area*dur*((1-ahot)+f_on) for that mode. The new HOT mode sprays only at detected hot spots (mass = inten*G0*area*dur*f_on); the rest of the wall gets no agent. Same temperature, hole and warp formulas."""
    if mode != HOT:
        r = C.evaluate(cs, loc, ag, mode, inten, chan, jkt); r = dict(r)
        if mode == C.MODES[-1]:
            L = C.LOC[loc]; G0 = L["hg"] / 4000.0; r["mass_kg"] = inten * G0 * L["area"] * L["dur"] * ((1 - 0.05) + 0.3); r["cost_usd"] = r["mass_kg"] * C.AG[ag][4]
        return r
    L = C.LOC[loc]; H, lat, cpe, tres, usd, ph, _ = C.AG[ag]; q0 = L["q"][cs]; null = ag.startswith("supersolid"); cold_only = ag.startswith("superfluid")
    ftrans = 0.55 if L["rad"] else 1.0; chan_k = (0.88 if chan == C.CHAN[1] and not L["rad"] else 1.0); jk = (0.85 if jkt == C.JKT[1] and L["rad"] else (0.9 if jkt == C.JKT[1] else 1.0)); q_eff = q0 * jk
    G0 = L["hg"] / 4000.0; ueff = dict(worst=0.5, mid=0.7, best=0.9)[cs]
    B_eff = 0.0 if (null or cold_only) else inten * (cpe / 4000.0); latent_frac = 0.0 if (null or cold_only) else 1.0
    def net(Bx, ix): return max(0.05 * q_eff, q_eff * C.fB(Bx) - ix * G0 * lat * ueff * latent_frac)
    tau_w = L["rc"] * L["tw"] ** 2 / L["k"]; pdet = dict(worst=0.5, mid=0.7, best=0.85)[cs]; lat_s = dict(worst=0.05, mid=0.02, best=0.005)[cs]; ahot = 0.05; f_on = 0.3
    detect = pdet * math.exp(-lat_s / max(tau_w, 1e-6)); miss = 1.0 - detect
    q_hot_c = net(B_eff / ahot * f_on, inten / ahot * f_on); q_mean = q_eff * (1 - ahot) + (q_eff * miss + (1 - miss) * q_hot_c) * ahot
    Tm = (ftrans * q_mean / (0.85 * C.SIG)) ** 0.25 if L["rad"] else L["Tc"] + q_mean * L["Rref"] * chan_k
    ahs = dict(worst=0.30, mid=0.20, best=0.12)[cs]
    # the HOT spots are what the agent hits; the rest of the wall stays at the no-agent temperature. Peak = max(untreated peak of the rest, treated hot spot)
    T_ref = (ftrans * q_eff / (0.85 * C.SIG)) ** 0.25 if L["rad"] else L["Tc"] + q_eff * L["Rref"] * chan_k; T_ref_pk = T_ref + ahs * (T_ref - L["Tc"])
    Thot_treated = (T_ref_pk - (T_ref_pk - T_ref) * 0.0)                              # hot spot before treatment
    qh = (q_eff * miss + (1 - miss) * q_hot_c); Thot = ((ftrans * qh / (0.85 * C.SIG)) ** 0.25 if L["rad"] else L["Tc"] + qh * L["Rref"] * chan_k)
    Thot_pk = Thot + ahs * (Thot - L["Tc"]) * 0.4                                      # hot spot has the excess, partly cooled in place (A)
    Tpk = max(Thot_pk, T_ref + 0.0 * (T_ref_pk - T_ref) + 0.5 * (T_ref_pk - T_ref))     # untreated rest keeps half the hot-spot excess (A)
    hole = max(math.exp(-C.Q / C.RG * (1 / Tpk - 1 / T_ref_pk)), 1e-3)
    dTg = q_mean * L["tw"] / L["k"] if not L["rad"] else (Tm - L["Tc"]) * 0.1; dTg0 = q_eff * L["tw"] / L["k"] if not L["rad"] else (T_ref - L["Tc"]) * 0.1
    warp = (dTg + (Tpk - Tm)) / max(dTg0 + (T_ref_pk - T_ref), 1e-9)
    mass = inten * G0 * L["area"] * L["dur"] * f_on; ok = (not null) and (not cold_only)
    return dict(T_mean_K=Tm, T_peak_K=Tpk, T_ref_peak_K=T_ref_pk, warp_x=warp, hole_rate_x=hole, mass_kg=mass, cost_usd=mass * usd, feasible=Tpk <= L["lim"], effective=ok and hole < 1.0, osc_K=0.0, tau_wall_s=tau_w)

def inten_for(loc, ag, mode, budget):
    L = C.LOC[loc]; G0 = L["hg"] / 4000.0; f_on = {C.MODES[-1]: 1.25, HOT: 0.3}.get(mode, 1.0)
    return budget / (G0 * L["area"] * L["dur"] * f_on)
def baseline(cs, loc):
    r = C.evaluate(cs, loc, "nitrogen gas (pressurant on board)", C.MODES[0], 0.0, C.CHAN[0], C.JKT[0]); return r
def run():
    t0 = time.time(); out = {}; n_eval = 0
    for loc, bl in BUD.items():
        out[loc] = {}
        for cs in CS:
            base = baseline(cs, loc); b0 = dict(T_peak_K=base["T_peak_K"], hole_rate_x=1.0, warp_x=1.0)
            per_b = {}; allr = []
            for B in bl:
                rows = []
                for ag, mode, chan, jkt, fr in itertools.product(C.AG, MODES, C.CHAN, C.JKT, FRAC):
                    ii = min(3.0, inten_for(loc, ag, mode, B)) * fr
                    if ii < 1e-6: continue
                    r = evaluate(cs, loc, ag, mode, ii, chan, jkt); n_eval += 1
                    if r["mass_kg"] > B * 1.0001: continue
                    rows.append((ag, mode, chan, jkt, fr, ii, r))
                score = lambda t: t[6]["hole_rate_x"] * t[6]["warp_x"]
                eff = [t for t in rows if t[6]["effective"] and t[6]["feasible"]]
                d = lambda t: dict(agent=t[0], mode=t[1], channels=t[2], jacket=t[3], intensity=round(t[5], 5), hole_rate_x=t[6]["hole_rate_x"], warp_x=t[6]["warp_x"], T_peak_K=t[6]["T_peak_K"], mass_kg=t[6]["mass_kg"], cost_usd=t[6]["cost_usd"], onboard_propellant=t[0] in ONBOARD)
                best = min(eff, key=score) if eff else None
                kinds = {"continuous": lambda m: m == C.MODES[0], "open-loop pulses": lambda m: m.startswith("open-loop"), "sensor-triggered bursts (step-4 form, corrected mass)": lambda m: m == C.MODES[-1], "sensor-triggered bursts, hot-spot only": lambda m: m == HOT}
                bk = {}
                for k, sel in kinds.items():
                    sub = [t for t in eff if sel(t[1])]; bk[k] = d(min(sub, key=score)) if sub else None
                # matched comparison at the same mass: same agent / intensity-fraction / channels / jacket
                idx = {(t[0], t[1], t[2], t[3], t[4]): t for t in rows}
                n = wb = wp = 0
                for (a, m, c, j, f), t in idx.items():
                    if m.startswith("sensor"):
                        tc = idx.get((a, C.MODES[0], c, j, f))
                        if tc: n += 1; wb += t[6]["hole_rate_x"] < tc[6]["hole_rate_x"] - 1e-12
                n2 = w2 = 0
                for (a, m, c, j, f), t in idx.items():
                    if m.startswith("open-loop"):
                        tc = idx.get((a, C.MODES[0], c, j, f))
                        if tc: n2 += 1; w2 += t[6]["hole_rate_x"] < tc[6]["hole_rate_x"] - 1e-12
                allr += [(t[1], t[0], t[6]) for t in eff]
                prac = [t for t in eff if t[0] not in ONBOARD and not t[0].startswith("lithium")]
                per_b[str(B)] = dict(budget_kg=B, options=len(rows), effective_feasible=len(eff), best=d(best) if best else None, best_non_propellant_non_hazard=d(min(prac, key=score)) if prac else None, best_by_mode=bk,
                                     bursts_vs_continuous_same_agent=dict(n=n, bursts_better=wb), pulses_vs_continuous_same_agent=dict(n=n2, pulses_better=w2),
                                     top5=[d(t) for t in sorted(eff, key=score)[:5]], feasible_share=len(eff) / max(1, len(rows)))
            kindof = lambda m: "continuous" if m == C.MODES[0] else ("open-loop pulses" if m.startswith("open-loop") else ("bursts (step-4 form)" if m == C.MODES[-1] else "bursts hot-spot only"))
            minm = {}
            for tgt, key in ((0.5, "hole_rate_x"), (0.1, "hole_rate_x"), (0.8, "warp_x")):
                for k in ("continuous", "open-loop pulses", "bursts (step-4 form)", "bursts hot-spot only"):
                    c_ = [(t[2]["mass_kg"], t[1]) for t in allr if kindof(t[0]) == k and t[2][key] <= tgt and t[1] not in ONBOARD and not t[1].startswith("lithium")]
                    minm[f"{k} | {key} <= {tgt}"] = min(c_) if c_ else None
            out[loc][cs] = dict(no_agent=b0, baseline_T_peak_K=base["T_peak_K"], min_mass_for_targets=minm, budgets=per_b)
    res = dict(budgets_kg=BUD, onboard_agents=list(ONBOARD), evaluations=n_eval, per_loc=out, wall_s=time.time() - t0,
               public=["PUBLIC: film / transpiration / sweat cooling, spray and gel fire-fighting, ablative and ice-composite layers, supercritical coolants, pulsed film cooling, active hot-spot control"],
               flags=["propellant bleed and pressurant are drawn from the propellant budget, not free", "lithium / reactive metals listed but excluded from the practical column (hazard)", "mass budgets are assumptions (A) chosen to be realistic for a Starship-class vehicle; the owner can change them"])
    json.dump(res, open(W + "/ck/counter_mass_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/counter_mass_results.json", 0o600); return res
if __name__ == "__main__":
    r = run(); print("evals", r["evaluations"], "wall", round(r["wall_s"]))
    for loc in BUD:
        for cs in CS:
            for B, v in r["per_loc"][loc][cs]["budgets"].items():
                b = v["best_non_propellant_non_hazard"]; print(loc, cs, B, "eff", v["effective_feasible"], "/", v["options"], (b["agent"][:22], b["mode"][:14], round(b["hole_rate_x"], 3), round(b["warp_x"], 3), round(b["T_peak_K"]), round(b["mass_kg"], 1)) if b else None)
