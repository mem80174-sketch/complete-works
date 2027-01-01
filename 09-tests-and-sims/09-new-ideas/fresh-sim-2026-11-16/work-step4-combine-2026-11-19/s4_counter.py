#!/usr/bin/env python3
"""STEP 4 COUNTER-AGENT module (project : 'counter agents: gas, liquid, solid, supers that keep heat in check better, like spraying a gas or a gel, pykrete, to help';
: '' = pulsed / controlled-burst injection vs continuous). Locations: throat, nozzle skirt, heat shield. Worst / middle / best on everything; ALL combinations tested.
Links to the earlier pulsing idea (Nov 13, #0415 pulsed / change-only;  pulsing instead of constant flow; s4_pulse, s4_rocket pulsed transpiration). PUBLIC overlaps: film / transpiration / sweat cooling, water-spray and gel fire-fighting, ablative layers, ice-composite (pykrete / ice shields),
supercritical coolants, pulsed (burst) film cooling, active hot-spot control. First-order pointers; (A) = assumed. Superfluid helium and supersolids are listed but only valid in cold zones / not engineering materials (flagged, not credited)."""
import os, sys, json, math, itertools, time
import numpy as np
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
CS = ("worst", "mid", "best"); SIG = 5.670e-8; Q = 1.5e5; RG = 8.314
# agent: (H_sink J/kg total over the wall-temperature range (A), latent part J/kg, cp-equivalent for blowing J/kgK, persistence s (layer forming), $/kg, phase, note)
AG = {"helium gas": (3.6e6, 0.0, 5190.0, 0.01, 30.0, "gas", "best light gas; costly; not on the vehicle"), "nitrogen gas (pressurant on board)": (0.73e6, 0.0, 1040.0, 0.01, 0.2, "gas", "on board as pressurant"), "carbon dioxide gas": (0.60e6, 0.0, 850.0, 0.01, 0.1, "gas", "cheap; dissociates"),
      "steam": (1.4e6, 0.0, 2000.0, 0.01, 0.01, "gas", "from water"), "methane bleed (propellant, endothermic cracking)": (2.5e6, 0.0, 3500.0, 0.01, 0.5, "gas", "on board; sooting risk"),
      "water spray": (4.0e6, 2.26e6, 4180.0, 0.05, 0.01, "liquid", "PUBLIC fire-fighting / pad deluge"), "liquid nitrogen": (1.0e6, 0.2e6, 2000.0, 0.05, 0.1, "liquid", "cryogenic, on board"), "liquid methane (propellant)": (3.0e6, 0.51e6, 3500.0, 0.05, 0.5, "liquid", "on board"),
      "lithium / metal vapour-cooling": (2.1e7, 2.1e7, 3500.0, 0.2, 80.0, "liquid", "very high latent heat; reactive, hazardous"), "water gel": (3.8e6, 2.1e6, 4000.0, 5.0, 2.0, "gel", "PUBLIC fire-fighting gel; leaves a char / film layer"),
      "pykrete (ice + cellulose)": (3.5e6, 0.33e6 + 2.0e6, 3000.0, 20.0, 0.5, "solid", "the Pykrete family; ice-composite layer, slow melt"), "dry ice (CO2 solid)": (1.2e6, 0.57e6, 850.0, 0.5, 0.2, "solid", "sublimes quickly"),
      "ceramic powder spray (BN / alumina)": (0.6e6, 0.0, 1100.0, 2.0, 15.0, "solid", "inert radiative layer"), "ablative microballoon powder": (1.5e7, 1.0e7, 1500.0, 2.0, 10.0, "solid", "chars and ablates"),
      "supercritical CO2": (1.5e6, 0.0, 3500.0, 0.01, 0.1, "super", "large cp near the critical point"), "supercritical methane": (3.0e6, 0.0, 4500.0, 0.01, 0.5, "super", "the coolant itself"),
      "superfluid helium (cold zones only)": (0.05e6, 0.0, 20000.0, 0.01, 200.0, "super", "valid near 2 K only; cannot reach a hot wall: effect set to 0 above 100 K (flag)"), "supersolid (lab curiosity)": (0.0, 0.0, 0.0, 0.01, 1e4, "super", "no engineering data: listed, not credited (flag)")}
LOC = {"throat": dict(q=dict(worst=200e6, mid=170e6, best=120e6), dur=185.0, Rref=4.3e-6, Tc=180.0, hg=8.0e4, tw=0.7e-3, rc=3.45e6, k=330.0, lim=1000.0, area=1.0, rad=False),
       "nozzle skirt": dict(q=dict(worst=12e6, mid=8e6, best=4e6), dur=185.0, Rref=8.6e-5, Tc=500.0, hg=4.0e3, tw=1.5e-3, rc=3.9e6, k=25.0, lim=1300.0, area=500.0, rad=False),
       "heat shield": dict(q=dict(worst=1.2e6, mid=0.8e6, best=0.5e6), dur=600.0, Rref=0.27, Tc=300.0, hg=270.0, tw=0.04, rc=2.1e5, k=0.15, lim=1920.0, area=1000.0, rad=True)}
MODES = ["continuous"] + [f"open-loop pulses {f} Hz, duty {d}" for f in (1, 10, 100, 1000) for d in (0.1, 0.25, 0.5)] + ["sensor-triggered controlled bursts at the hot spots"]
INT = [0.3, 1.0, 3.0]; CHAN = ["plain channels / wall", "the tree / vein channels (cooler wall)"]; JKT = ["no jacket", "disposable shed jacket ()"]
def fB(B): return B / math.expm1(B) if B > 1e-9 else 1.0
def evaluate(cs, loc, ag, mode, inten, chan, jkt):
    L = LOC[loc]; i = CS.index(cs); H, lat, cpe, tres, usd, ph, _ = AG[ag]; q0 = L["q"][cs]
    cold_only = ag.startswith("superfluid"); null = ag.startswith("supersolid")
    ftrans = 0.55 if L["rad"] else 1.0
    chan_k = (0.88 if chan == CHAN[1] and not L["rad"] else 1.0)           # the channels: cooler wall (throat section, middle value; same direction as the earlier throat sims)
    jk = (0.85 if jkt == JKT[1] and L["rad"] else (0.9 if jkt == JKT[1] else 1.0))
    q_eff = q0 * jk
    G0 = L["hg"] / 4000.0                                                   # blowing scale: hg / cp_gas, kg/m2/s
    ueff = dict(worst=0.5, mid=0.7, best=0.9)[cs]
    if null or cold_only: B_eff = 0.0; latent_frac = 0.0
    else: B_eff = inten * (cpe / 4000.0); latent_frac = 1.0
    def net(Bx, inten_x):
        qn = q_eff * fB(Bx); ql = inten_x * G0 * lat * ueff * latent_frac
        return max(0.05 * q_eff, qn - ql)
    # wall response
    tau_w = L["rc"] * L["tw"] ** 2 / L["k"]
    d_ = 1.0; fhz = 0.0; detect = 0.0
    if mode == MODES[0]: q_mean = net(B_eff, inten); osc = 0.0; f_on = 1.0
    elif mode == MODES[-1]:
        pdet = dict(worst=0.5, mid=0.7, best=0.85)[cs]; lat_s = dict(worst=0.05, mid=0.02, best=0.005)[cs]; ahot = 0.05
        miss = 1.0 - pdet * math.exp(-lat_s / max(tau_w, 1e-6)); f_on = 0.3        # uses 30% of the budget (A: only on events), spread over the hot-spot area
        q_hot_c = net(B_eff / ahot * f_on, inten / ahot * f_on)
        q_mean = net(B_eff, inten) * (1 - ahot) + (q_eff * miss + (1 - miss) * q_hot_c) * ahot
        osc = 0.0; detect = pdet * math.exp(-lat_s / max(tau_w, 1e-6))
    else:
        parts = mode.split; fhz = float(parts[2]); d_ = float(parts[-1]); P = 1.0 / fhz; toff = (1 - d_) * P; f_on = 1.0
        q_on = net(B_eff / d_, inten / d_); keep = math.exp(-toff / tres) if tres > 0 else 0.0
        q_cont_eq = net(B_eff, inten)
        q_off = q_eff - (q_eff - q_cont_eq) * keep if ph in ("gel", "solid") else q_eff                  # layer-forming agents keep protecting between bursts
        q_mean = d_ * q_on + (1 - d_) * q_off; om = 2 * math.pi * fhz; att = 1.0 / math.sqrt(1.0 + (om * tau_w) ** 2)
        osc = abs(q_off - q_on) * (L["Rref"] if not L["rad"] else 1.0 / (4 * 0.85 * SIG * (1500.0) ** 3 * 1.0)) * att * 2 * d_ * (1 - d_) * 2
    Tm = (ftrans * q_mean / (0.85 * SIG)) ** 0.25 if L["rad"] else L["Tc"] + q_mean * L["Rref"] * chan_k
    if not L["rad"]: Tm = L["Tc"] + (Tm - L["Tc"])
    ahs = dict(worst=0.30, mid=0.20, best=0.12)[cs]                         # hot-spot excess over the mean (A)
    Tpk = Tm + ahs * (Tm - L["Tc"]) * (1.0 - (0.6 * detect if mode == MODES[-1] else 0.0)) + 0.5 * osc
    T_ref_q = q_eff
    T_ref = (ftrans * T_ref_q / (0.85 * SIG)) ** 0.25 if L["rad"] else L["Tc"] + T_ref_q * L["Rref"] * chan_k
    T_ref_pk = T_ref + ahs * (T_ref - L["Tc"])
    hole = math.exp(-Q / RG * (1 / Tpk - 1 / T_ref_pk))
    cyc = (1.0 + (0.5 * osc / max(T_ref - L["Tc"], 1.0)) * 10.0)           # extra cycling damage from burst-driven temperature swings (A)
    hole = max(hole * cyc, 1e-3)                                            # floor: mechanical / other wear paths (A)
    dTgrad = q_mean * L["tw"] / L["k"] if not L["rad"] else (Tm - L["Tc"]) * 0.1
    dTgrad0 = q_eff * L["tw"] / L["k"] if not L["rad"] else (T_ref - L["Tc"]) * 0.1
    warp = (dTgrad + 0.5 * osc + (Tpk - Tm)) / max(dTgrad0 + (T_ref_pk - T_ref), 1e-9)
    mass = (inten * G0 * (ueff if False else 1.0) * L["area"] * L["dur"]) * (f_on if mode == MODES[-1] else 1.0)
    cost = mass * usd
    ok = (not null) and (not cold_only)
    return dict(T_mean_K=Tm, T_peak_K=Tpk, T_ref_peak_K=T_ref_pk, warp_x=warp, hole_rate_x=hole, mass_kg=mass, cost_usd=cost, feasible=Tpk <= L["lim"], effective=ok and hole < 1.0, osc_K=osc, tau_wall_s=tau_w)
def run:
    t0 = time.time; out = {}; tot = 0
    for loc in LOC:
        out[loc] = {}
        for cs in CS:
            rows = []
            for ag, mode, inten, chan, jkt in itertools.product(AG, MODES, INT, CHAN, JKT):
                r = evaluate(cs, loc, ag, mode, inten, chan, jkt); rows.append((ag, mode, inten, chan, jkt, r)); tot += 1
            idx = {(a, m, i, c, j): r for a, m, i, c, j, r in rows}
            # matched comparisons against continuous
            cmp = {}
            for kind, sel in (("open-loop pulses", lambda m: m.startswith("open-loop")), ("controlled bursts", lambda m: m.startswith("sensor"))):
                n = bh = bw = 0
                for (a, m, i, c, j), r in idx.items:
                    if sel(m):
                        rc = idx[(a, MODES[0], i, c, j)]; n += 1; bh += r["hole_rate_x"] < rc["hole_rate_x"] - 1e-12; bw += r["warp_x"] < rc["warp_x"] - 1e-12
                cmp[kind] = dict(n=n, better_hole=bh, better_warp=bw)
            byfreq = {}
            for fhz in (1, 10, 100, 1000):
                sub = [(idx[(a, m, i, c, j)], idx[(a, MODES[0], i, c, j)]) for (a, m, i, c, j) in idx if m.startswith(f"open-loop pulses {fhz} Hz")]
                byfreq[f"{fhz} Hz"] = dict(mean_hole_vs_continuous=float(np.median([r["hole_rate_x"] / max(rc["hole_rate_x"], 1e-12) for r, rc in sub])), mean_warp_vs_continuous=float(np.median([r["warp_x"] / max(rc["warp_x"], 1e-12) for r, rc in sub])), tau_wall_s=sub[0][0]["tau_wall_s"])
            byph = {}
            for ph in ("gas", "liquid", "gel", "solid", "super"):
                sub = [(idx[(a, m, i, c, j)], idx[(a, MODES[0], i, c, j)]) for (a, m, i, c, j) in idx if AG[a][5] == ph and m.startswith("open-loop pulses")]
                byph[ph] = dict(mean_hole_vs_continuous=float(np.median([r["hole_rate_x"] / max(rc["hole_rate_x"], 1e-12) for r, rc in sub])), mean_warp_vs_continuous=float(np.median([r["warp_x"] / max(rc["warp_x"], 1e-12) for r, rc in sub])), better_hole_share=float(np.mean([r["hole_rate_x"] < rc["hole_rate_x"] - 1e-12 for r, rc in sub])))
            score = lambda t: t[5]["hole_rate_x"] * t[5]["warp_x"] * (1.0 + t[5]["mass_kg"] / 1000.0)   # sweet spot: holes x warp x (1 + mass/1 t)
            eff = [t for t in rows if t[5]["effective"] and t[5]["feasible"]]; eff.sort(key=score)
            d = lambda t: dict(agent=t[0], mode=t[1], intensity=t[2], channels=t[3], jacket=t[4], hole_rate_x=t[5]["hole_rate_x"], warp_x=t[5]["warp_x"], T_peak_K=t[5]["T_peak_K"], mass_kg=t[5]["mass_kg"], cost_usd=t[5]["cost_usd"])
            byag = {}
            for a in AG:
                sub = [t for t in rows if t[0] == a]; bt = min(sub, key=score); byag[a] = dict(best=d(bt), best_score=score(bt), mean_hole=float(np.mean([t[5]["hole_rate_x"] for t in sub])), mean_warp=float(np.mean([t[5]["warp_x"] for t in sub])), effective=sum(1 for t in sub if t[5]["effective"]))
            prac=[t for t in eff if not t[0].startswith('lithium')]
            out[loc][cs] = dict(best_practical=d(prac[0]) if prac else None, best_practical_pulsed=d([t for t in prac if t[1].startswith('open-loop')][0]) if any(t[1].startswith('open-loop') for t in prac) else None, configs=len(rows), effective=len(eff), feasible=sum(1 for t in rows if t[5]["feasible"]), best=d(eff[0]) if eff else None, top5=[d(t) for t in eff[:5]], worst5=[d(t) for t in sorted(rows, key=score)[-5:]], compare=cmp, by_freq=byfreq, by_phase=byph, by_agent=byag,
                                best_continuous=d(min([t for t in rows if t[1] == MODES[0] and t[5]["effective"] and t[5]["feasible"]], key=score)) if any(t[1] == MODES[0] and t[5]["effective"] and t[5]["feasible"] for t in rows) else None,
                                best_pulsed=d(min([t for t in rows if t[1].startswith("open-loop") and t[5]["effective"] and t[5]["feasible"]], key=score)) if any(t[1].startswith("open-loop") and t[5]["effective"] and t[5]["feasible"] for t in rows) else None,
                                best_controlled=d(min([t for t in rows if t[1].startswith("sensor") and t[5]["effective"] and t[5]["feasible"]], key=score)) if any(t[1].startswith("sensor") and t[5]["effective"] and t[5]["feasible"] for t in rows) else None)
    res = dict(total_configs=tot, per_loc=out, agents=list(AG), modes=MODES, wall_s=time.time - t0,
               public=["PUBLIC: film / transpiration / sweat cooling, water-spray and gel fire-fighting, ablative and ice-composite layers, supercritical coolants, pulsed (burst) film cooling, active hot-spot control; superfluid helium works only near 2 K; supersolids are not engineering materials", "the: counter agents (gas, liquid, solid and 'supers' such as pykrete, gels, supercritical fluids) sprayed to keep heat in check, and injecting them in controlled bursts to slow warping and holes (links: Nov 13 pulsed / change-only #0415,  pulsing, s4_pulse)"],
               carry_forward=[dict(item="Real spray / gel / pykrete behaviour at engine and re-entry conditions (adhesion, residence time, blow-off)", why="residence times and utilisation are assumed", test_later="hot-gas and arc-jet coupons with sprays and gels"), dict(item="Valve and injector bandwidth for 100-1000 Hz bursts and hot-spot detection latency", why="wall time constants at the throat are milliseconds; detection and valves may be slower", test_later="rig test of burst injection with an IR sensor loop"), dict(item="Agent compatibility (water with copper and steel, lithium hazards, pykrete mass)", why="not modelled", test_later="materials and safety review"), dict(item="Superfluid helium and supersolids", why="no hot-wall role / no engineering data", test_later="none planned"), dict(item="Export control (ITAR / EAR)", why="same as the engine and vehicle tracks", test_later="lawyer / export-control review")])
    json.dump(res, open(W + "/ck/counter_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/counter_results.json", 0o600); return res
if __name__ == "__main__":
    r = run; print("configs", r["total_configs"], round(r["wall_s"]))
    for loc in LOC:
        for cs in CS:
            o = r["per_loc"][loc][cs]; print(loc, cs, "eff", o["effective"], "/", o["configs"], "best", o["best"] and (o["best"]["agent"][:18], o["best"]["mode"][:26], o["best"]["intensity"], round(o["best"]["hole_rate_x"], 3), round(o["best"]["warp_x"], 2)), "cmp", {k: (v["better_hole"], v["better_warp"], v["n"]) for k, v in o["compare"].items})
        print("   by freq (mid)", {k: (round(v["mean_hole_vs_continuous"], 2), round(v["mean_warp_vs_continuous"], 2)) for k, v in r["per_loc"][loc]["mid"]["by_freq"].items})
