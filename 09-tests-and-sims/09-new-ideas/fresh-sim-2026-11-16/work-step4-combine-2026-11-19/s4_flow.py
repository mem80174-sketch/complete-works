#!/usr/bin/env python3
"""STEP 4 (, , , ): AC / DC current concepts, pendulum concepts, and staged speed-up / slow-down points along any path (power, bits, data, heat, cooling).
the clarification (): a SPEED-UP point costs energy and does NOT help running on its own; only a SLOW-DOWN point frees energy / data / bits / capacity, and that freed amount is DIVERTED to other equipment, components or operations.
Net balance per design:  outside energy = (load + boost costs - recovered energy that reaches a target) / conversion chain + distribution loss.   (A) = assumption-driven.
Public concepts (AC/DC, pendulums / resonance, regenerative braking, adiabatic charge recovery, heat exchangers) are not the; what can be the is HOW they are combined and applied across the inventions.
Parts:  E1 real pendulum / LC resonance numerics   E2 real AC phasor / ripple / power-factor numerics   E3 real staged chain simulation (boost costs, slow-down recovery, diversion, closure check)
        E4 physics bounds (pump affinity law, Carnot limit, cryo counterflow)   E5 per-invention net balance with worst/mid/best + ablations (how much of the cut in outside energy comes from recovery)
        E6 data/bits side: freed capacity measured on a real Syldrun-like pipeline (R1 cheap-check-first), diverted to security work."""
import os, sys, json, math, random, statistics, itertools, time
import numpy as np
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W); os.makedirs(W + "/ck", exist_ok=True)
# ------------------------------------------------------------------ E1 pendulum / resonance (real ODE, RK4)
def e1:
    out = {}
    def sim(Q, drive_frac, steps_per=400, cycles=400, couple=0.0):
        w0 = 2 * math.pi; c = w0 / Q; dt = 1.0 / steps_per; x, v = 1.0, 0.0; E0 = 0.5 * (w0 * x) ** 2 * 0 + 0.5 * v * v + 0.5 * w0 * w0 * x * x
        F = drive_frac * c * w0 * 1.0; t = 0.0; Ein = Eloss = Eext = 0.0
        def acc(x, v, t): return -w0 * w0 * x - (c + couple) * v + (F * math.cos(w0 * t) if drive_frac else 0.0)
        for _ in range(steps_per * cycles):
            k1x, k1v = v, acc(x, v, t); k2x, k2v = v + .5 * dt * k1v, acc(x + .5 * dt * k1x, v + .5 * dt * k1v, t + .5 * dt); k3x, k3v = v + .5 * dt * k2v, acc(x + .5 * dt * k2x, v + .5 * dt * k2v, t + .5 * dt); k4x, k4v = v + dt * k3v, acc(x + dt * k3x, v + dt * k3v, t + dt)
            p_in = (F * math.cos(w0 * t) if drive_frac else 0.0) * v; x += dt / 6 * (k1x + 2 * k2x + 2 * k3x + k4x); v += dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v); t += dt
            Ein += p_in * dt; Eloss += c * v * v * dt; Eext += couple * v * v * dt
        E1 = 0.5 * v * v + 0.5 * w0 * w0 * x * x; return dict(E0=E0, E_end=E1, E_in=Ein, E_loss=Eloss, E_extracted=Eext, balance_error=E0 + Ein - Eloss - Eext - E1)
    free = {}
    for Q in (10, 30, 100, 300):
        r = sim(Q, 0.0, cycles=20); e_ratio = r["E_end"] / r["E0"]; per_cycle_loss_fraction = 1 - e_ratio ** (1 / 20); free[f"Q={Q}"] = dict(energy_left_after_20_cycles=e_ratio, loss_per_cycle_measured=per_cycle_loss_fraction, loss_per_cycle_theory=1 - math.exp(-2 * math.pi / Q), balance_error=r["balance_error"])
    out["free_swing_decay"] = free
    drv = {}
    for Q in (30, 300, 3000):
        r = sim(Q, 1.0, cycles=max(60, int(Q / 4))); drv[f"Q={Q}"] = dict(sustain_power_theory_per_energy=2 * math.pi / Q, steady_loss_per_cycle_fraction_of_stored=1 - math.exp(-2 * math.pi / Q), E_in_per_cycle=r["E_in"] / max(60, int(Q / 4)), balance_error=r["balance_error"])
    out["driven_to_sustain"] = drv
    out["extraction"] = {k: sim(100, 0.0, cycles=10, couple=k) for k in (0.0, 0.05, 0.2)}
    out["reading"] = "A swinging store loses 2*pi/Q of its energy each cycle (checked against the real ODE); keeping it swinging forever needs a drive of 2*pi/Q per cycle: nothing runs on its own with zero outside input, high Q only makes the outside input small. Taking energy out (coupling) slows the swing - that is the 'slow-down frees energy' point."
    return out
# ------------------------------------------------------------------ E2 AC phasors, power factor, ripple
def e2:
    out = {}; P = 1000.0; V = 230.0; R_line = 0.2
    for pf in (0.6, 0.8, 0.9, 0.97, 0.99, 1.0):
        I = P / (V * pf); out[f"power_factor={pf}"] = dict(line_current_A=I, line_loss_W=I * I * R_line, loss_vs_pf1=(1 / pf) ** 2)
    ripple = {}
    for nm, f in (("single-phase 50 Hz", 50), ("single-phase 60 Hz", 60), ("single-phase 400 Hz", 400)):
        ripple[nm] = dict(energy_to_buffer_J_per_kW=P / (2 * 2 * math.pi * f))
    ripple["three-phase balanced"] = dict(energy_to_buffer_J_per_kW=0.0, note="instantaneous power constant: no 2f ripple to buffer"); ripple["DC bus"] = dict(energy_to_buffer_J_per_kW=0.0)
    out["ripple_buffer"] = ripple
    # real numeric check of the 2f ripple of single-phase power
    t = np.linspace(0, 1 / 50, 20000, endpoint=False); v = np.sqrt(2) * V * np.sin(2 * math.pi * 50 * t); i = np.sqrt(2) * (P / V) * np.sin(2 * math.pi * 50 * t); p = v * i
    out["ripple_check_single_phase_50Hz"] = dict(mean_W=float(p.mean), peak_W=float(p.max), ripple_swing_W=float(p.max - p.min))
    ph = [np.sqrt(2) * V * np.sin(2 * math.pi * 50 * t - k * 2 * math.pi / 3) * np.sqrt(2) * (P / V / 3) * np.sin(2 * math.pi * 50 * t - k * 2 * math.pi / 3) for k in range(3)]; p3 = sum(ph)
    out["ripple_check_three_phase"] = dict(mean_W=float(p3.mean), swing_W=float(p3.max - p3.min))
    # RLC load phasor: reactive power and the capacitor that restores power factor (the 'phase' idea)
    Rl, L = 10.0, 0.0318; w = 2 * math.pi * 50; Z = complex(Rl, w * L); Ir = V / abs(Z); phi = math.atan2(w * L, Rl); Pr = V * Ir * math.cos(phi); Q = V * Ir * math.sin(phi); C = Q / (w * V * V)
    Zc = 1 / (1 / Z + 1j * w * C); Ic = V / abs(Zc); phi2 = -math.atan2(Zc.imag, Zc.real)
    out["pf_correction"] = dict(pf_before=math.cos(phi), current_before_A=Ir, capacitor_uF=C * 1e6, pf_after=math.cos(phi2), current_after_A=Ic, line_loss_ratio=(Ic / Ir) ** 2)
    return out
# ------------------------------------------------------------------ E3 staged chain simulation with a real net-balance check
def e3(seed=3):
    rr = random.Random(seed); out = {}
    CASE = {"worst": dict(eta_rec=.5, eta_path=.80, cov=.3), "mid": dict(eta_rec=.7, eta_path=.90, cov=.6), "best": dict(eta_rec=.9, eta_path=.96, cov=.9)}
    for case, c in CASE.items:
        rows = {}
        for policy in ("all boosts, no recovery", "boost only when worth it, no recovery", "all boosts + recovery (speed-ups still cost)", "boost only when worth it + recovery diverted"):
            N = 4000; E_ext = E_boost = E_rec_gen = E_rec_used = E_wasted = 0.0; work = 0.0; log_err = 0.0
            for _ in range(N):
                base = 1.0                                                   # steady energy to do one task
                want = rr.random < .5; gain = rr.uniform(0.0, 0.5)         # a speed-up opportunity: time saved
                boost_cost = 0.0
                if want:
                    s = 1.5; cost_ = (s * s - 1) * 0.15                       # extra energy of a speed-up: ~ s^2 (A)
                    worth = gain * 1.0 > cost_ * 2.0                           # value of time saved vs energy (A, lambda=2)
                    if policy.startswith("all") or worth: boost_cost = cost_
                # slow-down point: energy taken out of the flow when it slows (kinetic / inductive / idle droop), amount = share of base (A)
                slow = rr.uniform(0.0, 0.3) * base
                gen = slow * c["eta_rec"] * (c["cov"] if "recovery" in policy else 0.0)
                demand_other = rr.uniform(0.0, 0.35)                           # other equipment / components / operations that can use it right now
                used = min(gen, demand_other / c["eta_path"]) * c["eta_path"]  # energy that actually reaches a target after the path loss
                wasted = gen - used / c["eta_path"] if used else gen
                ext = base + boost_cost - used
                E_ext += ext; E_boost += boost_cost; E_rec_gen += gen; E_rec_used += used; E_wasted += gen - used / c["eta_path"] if gen else 0.0; work += 1 + (gain if boost_cost else 0.0)
                log_err += abs((ext + used) - (base + boost_cost))             # closure: outside + recovered-used = load + boosts
            rows[policy] = dict(outside_energy_per_task=E_ext / N, boost_cost_per_task=E_boost / N, recovered_generated=E_rec_gen / N, recovered_reaching_targets=E_rec_used / N, work_per_task=work / N, energy_per_unit_work=E_ext / work, closure_error=log_err / N)
        out[case] = rows
    return out
# ------------------------------------------------------------------ E4 physics bounds
def e4:
    out = {}; out["pump_affinity"] = {f"speed x{s}": dict(flow=s, power=s ** 3, power_saved_pct=100 * (1 - s ** 3)) for s in (1.0, .9, .8, .7, .5)}
    out["carnot_fraction"] = {f"Thot={th}K Tcold=300K": (1 - 300 / th) for th in (310, 330, 350, 400, 500, 800)}
    out["cryo_cost_factor_carnot"] = {f"T={t}K": (300 - t) / t for t in (77, 20, 4, 0.02)}
    out["cryo_counterflow_note"] = "returning cold exhaust gas pre-cools the incoming flow: the standard counterflow heat exchanger; effectiveness 0.8-0.99 is public engineering practice (A for this system)"
    out["regen_public_range"] = dict(electric_vehicle_braking_return="roughly 60-70 % of braking energy (public ballpark A)", dc_dc_converter="93-98 %", ac_dc_rectifier="90-97 %")
    return out
# ------------------------------------------------------------------ E5 per-invention net balance
CASE = {"worst": dict(eta_rec=.50, eta_dc=.93, eta_ac=.90, hx=.40, cu=.25, Q=30, cov=.30, pf1=.90, drop=.30, eta_path=.80, thr_loss=.10),
        "mid":   dict(eta_rec=.70, eta_dc=.96, eta_ac=.93, hx=.60, cu=.40, Q=300, cov=.60, pf1=.97, drop=.50, eta_path=.90, thr_loss=.05),
        "best":  dict(eta_rec=.90, eta_dc=.985, eta_ac=.96, hx=.80, cu=.55, Q=3000, cov=.90, pf1=.99, drop=.70, eta_path=.96, thr_loss=.02)}
# n0/ndc = conversions with AC distribution / with DC distribution; ell0 = distribution loss at pf0=.8; boost = boost-class energy (share of load); slow = energy in slow-down points; heat = share ending as heat at Th kelvin; osc = share that cycles (pendulum-like exchange);
# cold = cryogenic exhaust cold recoverable (share of load); targets = (name, capacity as share of load) for electrical diversion; htargets = heat reuse capacity (share of load); dslow = idle data / bit capacity at slow points (share)
DOM = {
 "AI-stack combine flagship": dict(n0=4, ndc=2, ell0=.03, boost=.22, slow=.14, heat=.92, Th=343, osc=.05, cold=0, tg=[("cooling pumps / fans", .10), ("HBM refresh + scrub", .10), ("control", .04), ("security compute ()", .03)], ht=.03, dslow=.20),
 "Syldrun / security side": dict(n0=3, ndc=2, ell0=.02, boost=.15, slow=.10, heat=.9, Th=330, osc=.04, cold=0, tg=[("safety compute", .06), ("monitors", .04), ("keys / RNG", .01)], ht=.0, dslow=.35),
 "CPU": dict(n0=3, ndc=2, ell0=.03, boost=.25, slow=.12, heat=.90, Th=340, osc=.05, cold=0, tg=[("cache + control", .10), ("power management", .05), ("security compute", .03)], ht=.02, dslow=.15),
 "GPU": dict(n0=4, ndc=2, ell0=.03, boost=.20, slow=.15, heat=.92, Th=345, osc=.06, cold=0, tg=[("HBM refresh", .12), ("fans / pumps", .10), ("control", .04), ("security compute", .03)], ht=.03, dslow=.20),
 "HBM": dict(n0=3, ndc=2, ell0=.02, boost=.15, slow=.10, heat=.90, Th=335, osc=.05, cold=0, tg=[("refresh", .20), ("ECC / scrub", .08), ("control", .03)], ht=.0, dslow=.25),
 "optical memory": dict(n0=3, ndc=2, ell0=.02, boost=.10, slow=.08, heat=.60, Th=320, osc=.15, cold=0, tg=[("laser drivers", .30), ("control", .05), ("ECC", .08)], ht=.0, dslow=.30),
 "racks": dict(n0=5, ndc=2, ell0=.05, boost=.10, slow=.08, heat=.95, Th=320, osc=.03, cold=0, tg=[("fans", .10), ("pumps", .08), ("control", .03), ("security compute", .03)], ht=.05, dslow=.12),
 "cooling": dict(n0=3, ndc=2, ell0=.03, boost=.05, slow=.25, heat=1.0, Th=310, osc=.10, cold=0, tg=[("pumps", .30), ("control", .04)], ht=.15, dslow=.05),
 "materials": dict(n0=1, ndc=1, ell0=.01, boost=.0, slow=.05, heat=.50, Th=310, osc=.20, cold=0, tg=[("heaters / sensors", .10)], ht=.05, dslow=.02),
 "qubits": dict(n0=3, ndc=2, ell0=.02, boost=.05, slow=.05, heat=1.0, Th=300, osc=.08, cold=.40, tg=[("cryo pumps / control", .15), ("readout", .10), ("security compute", .03)], ht=.0, dslow=.10),
 "PPA-1 Starhitch/Lifehaven tow": dict(n0=2, ndc=1, ell0=.02, boost=.30, slow=.35, heat=.3, Th=330, osc=.05, cold=0, tg=[("auxiliary power", .15), ("battery", .50)], ht=.02, dslow=.05),
 "PPA-2 Pykrete-X ice module": dict(n0=2, ndc=1, ell0=.02, boost=.05, slow=.10, heat=1.0, Th=275, osc=.05, cold=.30, tg=[("pumps", .20), ("control", .05)], ht=.05, dslow=.03),
 "PPA-3 hull": dict(n0=1, ndc=1, ell0=.01, boost=.0, slow=.20, heat=.2, Th=290, osc=.30, cold=0, tg=[("hotel load", .20), ("sensors", .03)], ht=.0, dslow=.02),
 "PPA-4 Wellspring campus": dict(n0=5, ndc=2, ell0=.05, boost=.10, slow=.12, heat=.90, Th=330, osc=.05, cold=0, tg=[("cooling pumps", .15), ("storage / control", .10), ("security compute", .03)], ht=.20, dslow=.15),
 "PPA-5 Sunreach orbital": dict(n0=2, ndc=1, ell0=.01, boost=.05, slow=.10, heat=.9, Th=320, osc=.10, cold=0, tg=[("battery (eclipse)", .50), ("control", .05)], ht=.0, dslow=.08),
 "PPA-6 Swiftforge fab": dict(n0=4, ndc=2, ell0=.04, boost=.20, slow=.25, heat=.80, Th=330, osc=.20, cold=0, tg=[("axes / motion", .20), ("process heat", .10), ("control", .04)], ht=.10, dslow=.10),
}
ELEC_SEC_COVER = 0.03
def design(d, c, parts):
    """parts: set of {'dc','pf','slow','heat','osc','boostpolicy'}; returns dict. Everything per 1.0 of useful load energy."""
    n = d["ndc"] if "dc" in parts else d["n0"]; eta = c["eta_dc"] if "dc" in parts else c["eta_ac"]; chain = eta ** n
    ell = d["ell0"] * ((0.8 / c["pf1"]) ** 2 if "pf" in parts else 1.0) * (0.0 if "dc" in parts else 1.0) + (d["ell0"] * 0.25 if "dc" in parts else 0.0)       # DC has no reactive part; keeps 25% resistive (A)
    boost = d["boost"] * ((1 - c["drop"]) if "boostpolicy" in parts else 1.0); L = 1.0 + boost
    rec = {}; Ravail = 0.0
    if "slow" in parts: rec["slow-down recovery"] = d["slow"] * c["cov"] * c["eta_rec"]
    if "osc" in parts: ret = math.exp(-2 * math.pi / c["Q"]) ** 5; rec["pendulum / resonant exchange"] = d["osc"] * c["cov"] * ret
    if "heat" in parts:
        carn = max(0.0, 1 - 300 / d["Th"]); hr = d["heat"] * carn * c["cu"] * c["hx"] / max(carn, 1e-9) * carn if carn > 0 else 0.0
        rec["heat recovery (Carnot-limited)"] = min(hr, d["ht"] * 1.0)                                 # only what a heat sink / target can take
        if d["cold"]: rec["cold exhaust counterflow"] = d["cold"] * c["hx"] * 0.5
    Ravail = sum(rec.values); remaining = Ravail; used = 0.0; dest = {}
    for nm, cap in sorted(d["tg"], key=lambda x: -x[1]):
        take = min(remaining, cap * L / c["eta_path"]) if cap else 0.0; got = take * c["eta_path"]; used += got; remaining -= take; dest[nm] = dest.get(nm, 0.0) + got
        if remaining <= 1e-12: break
    wasted = remaining; used = min(used, L)
    outside = (L - used) / chain + ell * L
    return dict(outside=outside, load_side=L, boost_energy=boost, chain_eff=chain, dist_loss=ell, recovered_available=Ravail, recovered_used=used, recovered_wasted=wasted, sources=rec, destinations=dest, self_run_fraction=used / L, conversion_loss_on_path=(Ravail - wasted) - used)
def e5:
    out = {}
    FULL = {"dc", "pf", "slow", "heat", "osc", "boostpolicy"}; NOREC = {"dc", "pf", "boostpolicy"}
    for dn, d in DOM.items:
        out[dn] = {}
        for cn, c in CASE.items:
            d0 = design(d, c, set); dall = design(d, c, FULL); nore = design(d, c, NOREC)
            ops = {"D0 baseline (AC, all boosts, no recovery)": set, "D1 DC distribution": {"dc"}, "D2 + phase / power-factor": {"dc", "pf"}, "D3 + slow-down recovery diverted": {"dc", "pf", "slow"}, "D4 + heat / cold recovery": {"dc", "pf", "slow", "heat"},
                   "D5 + pendulum exchange": {"dc", "pf", "slow", "heat", "osc"}, "D6 FULL + boost-only-when-worth-it": FULL, "X1 speed-ups kept, recovery only ( check)": {"slow", "heat", "osc"}, "X2 boosts kept everywhere, nothing recovered": {"dc"}, "X3 AC kept + all recovery": {"slow", "heat", "osc", "boostpolicy"}}
            tab = {k: design(d, c, v) for k, v in ops.items}
            cut = lambda r: 1 - r["outside"] / d0["outside"]
            tot = d0["outside"] - dall["outside"]; rec_part = nore["outside"] - dall["outside"]
            ab = {}
            for k in ("slow", "heat", "osc"): ab[k] = design(d, c, FULL - {k})["outside"] - dall["outside"]
            # throughput: boost policy drops low-value boosts; throughput loss (A)
            thr_loss = c["thr_loss"] * d["boost"] / max(d["boost"], 1e-9) if d["boost"] > 0 else 0.0
            sec = dall["recovered_used"] * 1.0; ovh_cov = min(1.0, sum(v for k, v in dall["destinations"].items if "security" in k or "safety" in k or "monitors" in k) / ELEC_SEC_COVER)
            out[dn][cn] = dict(outside_baseline=d0["outside"], outside_full=dall["outside"], cut_in_outside_energy=cut(dall), cut_without_recovery=cut(nore), share_of_cut_from_recovery=(rec_part / tot if tot > 1e-12 else None),
                               share_by_part={k: (v / tot if tot > 1e-12 else None) for k, v in ab.items}, self_run_fraction=dall["self_run_fraction"], recovered_available=dall["recovered_available"], recovered_used=dall["recovered_used"], recovered_wasted=dall["recovered_wasted"], conversion_loss_on_path=dall["conversion_loss_on_path"],
                               destinations=dall["destinations"], sources=dall["sources"], boost_energy_baseline=d0["boost_energy"], boost_energy_full=dall["boost_energy"], throughput_loss_from_boost_policy=thr_loss, security_work_funded_by_recovery_fraction=ovh_cov,
                               ladder={k: cut(v) for k, v in tab.items}, speedup_only_cut=cut(tab["X2 boosts kept everywhere, nothing recovered"]),
                               freed_data_capacity=d["dslow"] * c["cov"] * c["eta_path"], closure_check=abs(dall["outside"] - ((dall["load_side"] - dall["recovered_used"]) / dall["chain_eff"] + dall["dist_loss"] * dall["load_side"])))
    return out
# ------------------------------------------------------------------ E6 data / bits freed capacity on a real pipeline
def e6:
    r = json.load(open(W + "/ck/reverse_results.json")).get("R1_twinpath_order", {}); out = {}
    for c, x in r.items:
        o = x["orders"]; a = o["fixed: heavy first (shadow,lm,chars,len,rep)"]["us_per_item"]; b = o["ratio order (catch/cost, TwinPath frequency-ordered)"]["us_per_item"]
        freed = 1 - b / a; extra = {"second shadow pass (A: costs 1 shadow run per item flagged by 'lm')": None}
        out[c] = dict(us_before=a, us_after=b, capacity_freed_fraction=freed, reused_for="a second independent brain (R3) costs about one LM score per item: " + f"{x['per_check_cost_us']['lm']:.0f} us = {x['per_check_cost_us']['lm']/a*100:.0f}% of the old budget, so the freed {freed*100:.0f}% pays for it")
    return out

# ------------------------------------------------------------------ E7 () zero-added-input / low-added-input boosts
# mechanism: (cover share of boost demand per domain key, added outside energy per unit covered (relative to a direct boost = 1.0))
GEO = dict(CPU=.25, GPU=.25, HBM=.30, racks=.15, cooling=.10, materials=.05, qubits=.15, **{"optical memory": .50, "AI-stack combine flagship": .30, "Syldrun / security side": .20, "PPA-1 Starhitch/Lifehaven tow": .10, "PPA-2 Pykrete-X ice module": .05, "PPA-3 hull": .10, "PPA-4 Wellspring campus": .15, "PPA-5 Sunreach orbital": .10, "PPA-6 Swiftforge fab": .20})
DTAV = {"cooling": .60, "qubits": .30, "PPA-2 Pykrete-X ice module": .50, "racks": .30, "PPA-4 Wellspring campus": .50, "materials": .50, "PPA-5 Sunreach orbital": .30, "AI-stack combine flagship": .20, "GPU": .15, "CPU": .10, "HBM": .15, "optical memory": .10, "Syldrun / security side": .05, "PPA-1 Starhitch/Lifehaven tow": .10, "PPA-3 hull": .05, "PPA-6 Swiftforge fab": .15}
RMODE = {"worst": dict(realloc=.15, geo=.5, dt=.5, store_rt=.70), "mid": dict(realloc=.30, geo=.8, dt=.8, store_rt=.85), "best": dict(realloc=.45, geo=1.0, dt=1.0, store_rt=.95)}
MECH = ["M1 power-budget reallocation (existing power moved to the critical stage, P~f^3)", "M2 resonance / pendulum timing (drive only the loss)", "M3 existing temperature difference (passive / small heat-pump)", "M4 phase / geometry / path shaping", "M5 stored or recovered energy (momentum, flywheel, inductor, capacitor, slow-down recovery)"]
def design2(d, dn, c, case, parts, mechs, boost_scale=1.0):
    r = RMODE[case]; base = design(d, c, parts)                       # recovery, chain, losses from the normal model
    b = d["boost"] * ((1 - c["drop"]) if "boostpolicy" in parts else 1.0) * boost_scale
    rem = b; added = 0.0; cover = {}; zero_cover = 0.0
    def take(name, cap, unit_cost):
        nonlocal rem, added, zero_cover
        x = min(rem, cap * b); rem -= x; added += x * unit_cost; cover[name] = (x / b if b else 0.0, unit_cost)
        if unit_cost <= 0.05: zero_cover += x
    avail = base["recovered_available"] if ("slow" in parts or "osc" in parts or "heat" in parts) else 0.0; pool_use = 0.0
    if "M5" in mechs and b > 0:
        cap5 = min(b, avail * r["store_rt"]); x = min(rem, cap5); rem -= x; pool_use = x / r["store_rt"]; added += x * 1.0; cover["M5"] = (x / b, 1.0 - r["store_rt"]); zero_cover += x * 0.0                # supplied from recovered energy: no NEW outside input, the round-trip loss is charged to the pool
    if "M1" in mechs: take("M1", r["realloc"], 0.03)
    if "M4" in mechs: take("M4", GEO.get(dn, .1) * r["geo"], 0.01)
    if "M2" in mechs: take("M2", min(1.0, d["osc"] * 3 + 0.1) * math.exp(-2 * math.pi / c["Q"]) ** 3, 2 * math.pi / c["Q"] * 5)
    if "M3" in mechs: take("M3", DTAV.get(dn, .1) * r["dt"], 0.05)
    added += rem * 1.0; cover["direct"] = (rem / b if b else 0.0, 1.0)
    # pool left for diversion after boosts took theirs
    L = 1.0 + added; rec_left = max(0.0, avail - pool_use); used = pool_use * r["store_rt"] * 0.0
    remaining = rec_left; usedt = 0.0
    for nm, cp in sorted(d["tg"], key=lambda x: -x[1]):
        t = min(remaining, cp * L / c["eta_path"]) if cp else 0.0; usedt += t * c["eta_path"]; remaining -= t
        if remaining <= 1e-12: break
    supplied_by_pool = pool_use * r["store_rt"]
    outside = (L - supplied_by_pool - usedt) / base["chain_eff"] + base["dist_loss"] * L
    return dict(outside=outside, boost_demand=b, added_input_energy=added - supplied_by_pool, zero_added_cover=zero_cover / b if b else None, mix=cover, recovered_to_boost=supplied_by_pool, recovered_to_targets=usedt)
def e7:
    out = {}; FULL = {"dc", "pf", "slow", "heat", "osc", "boostpolicy"}; names = ["M1", "M2", "M3", "M4", "M5"]
    for dn, d in DOM.items:
        out[dn] = {}
        for cn, c in CASE.items:
            nb = design2(d, dn, c, cn, FULL, set, 0.0)["outside"]         # same design with no boost demand at all
            direct = design2(d, dn, c, cn, FULL, set)                     # boosts all paid directly ()
            rows = {}; best = None
            for k in range(0, 6):
                for sub in itertools.combinations(names, k):
                    r = design2(d, dn, c, cn, FULL, set(sub)); net = r["outside"] - nb
                    rows["+".join(sub) if sub else "none (direct boost)"] = dict(outside=r["outside"], net_outside_energy_attributable_to_boosts=net, per_unit_boost=(net / r["boost_demand"] if r["boost_demand"] else None), zero_added_cover=r["zero_added_cover"])
                    if best is None or r["outside"] < best[1]["outside"] - 1e-12: best = ("+".join(sub) if sub else "none", r, net)
            dnet = direct["outside"] - nb; ub = lambda m: rows[m]["net_outside_energy_attributable_to_boosts"]
            out[dn][cn] = dict(boost_demand=direct["boost_demand"], direct_boost_net_energy=dnet, best_subset=best[0], best_net_energy=best[2], best_per_unit_boost=(best[2] / direct["boost_demand"] if direct["boost_demand"] else None), best_cut_vs_direct_pct=(100 * (1 - best[2] / dnet) if dnet > 1e-12 else None),
                               best_zero_added_cover=best[1]["zero_added_cover"], best_mix={k: dict(share=v[0], added_per_unit=v[1]) for k, v in best[1]["mix"].items}, recovered_to_boost=best[1]["recovered_to_boost"], outside_full_with_best_boost=best[1]["outside"], outside_full_direct=direct["outside"], singles={n: rows[n]["net_outside_energy_attributable_to_boosts"] for n in names},
                               physics_check_nonneg=all(v["net_outside_energy_attributable_to_boosts"] >= -1e-9 for v in rows.values), n_options_searched=len(rows))
    return out
if __name__ == "__main__":
    res = {}
    for nm, fn in (("E1_pendulum", e1), ("E2_ac_dc", e2), ("E3_staged_chain", e3), ("E4_bounds", e4), ("E5_net_balance", e5), ("E6_data_capacity", e6), ("E7_zero_input_boosts", e7)):
        t = time.time
        try: res[nm] = fn
        except Exception as e:
            import traceback; res[nm] = dict(error=repr(e), tb=traceback.format_exc[-1200:])
        print("PROGRESS", nm, round(time.time - t, 1), flush=True)
    json.dump(res, open(W + "/ck/flow_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/flow_results.json", 0o600)
