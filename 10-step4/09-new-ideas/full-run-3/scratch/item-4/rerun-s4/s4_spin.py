#!/usr/bin/env python3
"""STEP 4 SPIN module (project : spin the entire engine on side bearings and / or a giant crankshaft in the middle, spin the lower sections, rotate the nozzles; spinning could displace gas / heat / pool it to flush or siphon;
: ''). Phases run separately: ASCENT (full-thrust boost), LANDING BURN (relight, low throttle, flip, catch) and REENTRY (engines off, aft base heating). Worst / middle / best on everything; ALL combinations are tested.
PUBLIC physics: centrifugal acceleration w^2 r; swirl number S = v_t / u_axial (swirl-stabilised chambers, vortex cold-wall chambers); rotating cooling channels (Coriolis / centrifugal-buoyancy heat-transfer change);
gyroscopic torque I w x (gimbal rate); spin stabilisation; counter-rotation to cancel net angular momentum; 'rotisserie' averaging of one-sided heating, amplitude / sqrt(1 + (w tau)^2). The combinations stay the. First-order pointers (A).
Earliest earlier related words (master log): 'spin the magnets super fast' (power / heat, line 4431), 'spinning and n power lines' (line 4443), spin ring / gravity (earlier sets), rifled screw throat , 'a spin ring device that spins and generates power' (line 4416)."""
import os, sys, json, math, itertools, time
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s4_rocket as R
CS = R.CS; PH = ["ascent", "landing burn", "reentry (engines off)"]
PARTS = ["whole engine on side bearings", "central crankshaft drive", "lower sections spin", "nozzle rotates"]
RPM = [0, 300, 1000, 3000, 6000]; CHANN = ["plain channels (baseline)", "tree / vein channels", "root / web lattice-core channels"]
PHASE = dict(ascent=dict(thr=1.0, burn_s=160.0, g_axial=3.5, gimbal_rate=0.10, despin_s=None, share=0.85, shock_g=4.0),
             landing=dict(thr=0.5, burn_s=25.0, g_axial=1.5, gimbal_rate=0.60, despin_s=3.0, share=0.15, shock_g=10.0),
             reentry=dict(thr=0.0, burn_s=0.0, g_axial=0.0, gimbal_rate=0.20, despin_s=3.0, share=0.0, shock_g=6.0))
KEYS = ["ascent", "landing", "reentry"]
RC = 0.225; RT = 0.113; RN = 0.65; M_ENG = 1600.0; RG_ENG = 0.5; U_CH = 150.0; U_TH = 1300.0      # chamber / throat / nozzle-exit radii m, engine mass kg, gyration radius, axial speeds m/s (A)
GIM_TORQUE = 1.0e5                                                                                  # gimbal actuator torque capacity per engine, N m (A)
def cfg_params(cs):
    return dict(gas_cut=dict(worst=0.05, mid=0.15, best=0.25)[cs], nu_gain=dict(worst=0.02, mid=0.06, best=0.12)[cs], streak=dict(worst=4.0, mid=8.0, best=14.0)[cs],
                bear_fail=dict(worst=0.02, mid=0.008, best=0.002)[cs], soak_tau=dict(worst=60.0, mid=30.0, best=15.0)[cs], flush=dict(worst=0.5, mid=1.0, best=2.0)[cs])
def evaluate(cs, ph, parts, rpm, chan, wall_swirl, suction, flush, counter):
    P = cfg_params(cs); pp = PHASE[ph]; w = rpm * 2 * math.pi / 60.0; spin = rpm > 0 and any(parts)
    whole, crank, lower, noz = parts
    thr = pp["thr"] if pp["thr"] > 0 else 0.3
    base = R.wall(cs, Pc=R.PUB["Pc"] * thr, opt=chan, hg_x=1.0)
    # which radius spins: whole / lower sections -> chamber and throat; nozzle only -> nozzle exit
    vt_ch = w * RC if (whole or lower) else 0.0; vt_th = w * RT if (whole or lower) else (w * RT * 0.5 if noz else 0.0)
    S_ch = vt_ch / (U_CH * thr ** 0.5); S_th = vt_th / (U_TH * thr ** 0.5)
    a_c = w * w * RT / 9.81 if (whole or lower or noz) else 0.0                      # centripetal acceleration at the throat wall, in g
    cut = P["gas_cut"] * S_ch / (1.0 + S_ch) + (P["gas_cut"] * 0.3 * S_th / (1.0 + S_th))      # dense cooler gas pools at the wall -> insulating layer (A)
    if wall_swirl: cut += 0.05                                                       # the rifled wall adds its own swirl (see throat module 2)
    nu = 1.0 + P["nu_gain"] * math.sqrt(a_c / 1000.0) if spin else 1.0
    if crank and spin: nu *= 1.0 + 0.2 * P["nu_gain"]                                # the crank drives coolant circulation a little (A)
    su = (dict(worst=0.95, mid=0.85, best=0.70)[cs] if suction else 1.0)
    c = R.CASEP[cs]; Rg = 1 / (base["hg"] * (1 - min(cut, 0.6))); Rw = 0.7e-3 / 330.0; Rc = 1 / (base["hc"] * nu)
    q = (c["Taw"] - c["Tcool"]) / (Rg + Rw + Rc) * su; Twg = c["Taw"] - q * Rg / su * 1.0
    Twg = c["Tcool"] + (c["Taw"] - c["Tcool"]) * (Rw + Rc) / (Rg + Rw + Rc) * 0 + (q * (Rw + Rc)) + (c["Tcool"] - c["Tcool"])      # wall temperature on the gas side = Tcool + q (Rw + Rc)
    dwell = 1.0 + (P["streak"] * 0.5) * S_th * (1 if (whole or lower) else 0.5 if noz else 0)       # hot-spot spreading around the circumference
    # reentry: no firing; aft base is heated on one side; rotisserie averaging
    amp = 1.0
    if ph == "reentry": amp = 1.0 / math.sqrt(1.0 + (w * P["soak_tau"]) ** 2) if spin else 1.0
    # penalties
    I = M_ENG * RG_ENG ** 2 * (1.0 if whole else 0.5 if lower else 0.12 if noz else 0.0); L = I * w; gyro = L * pp["gimbal_rate"]; gyro_ratio = gyro / GIM_TORQUE
    ctrl = max(0.0, 1.0 - gyro_ratio) if spin else 1.0
    KE = 0.5 * I * w * w; spinup_MW = KE / 10.0 / 1e6                              # 10 s spin-up
    despin = 1.0
    if spin and pp["despin_s"]: t_need = L / (0.3 * GIM_TORQUE); despin = 1.0 if t_need <= pp["despin_s"] else max(0.0, pp["despin_s"] / t_need)    # must be stopped for the catch / landing (A: 30% of gimbal torque as brake)
    n_if = (1 if whole else 0) + (1 if crank else 0) + (1 if lower else 0) + (1 if noz else 0)
    rel = (1 - P["bear_fail"] * (pp["shock_g"] / 4.0) * (max(pp["burn_s"], 30.0) / 160.0) ** 0.3) ** (2 * n_if if spin else 0)
    if counter and spin: rel *= 0.995 ; netL = 0.0
    else: netL = L * (33 if spin else 0)
    roll_ok = 1.0 if (counter or not spin) else max(0.0, 1.0 - netL / (4.0e6))       # vehicle roll authority ~4e6 N m s (A)
    mass_pct = 100 * ((0.02 if whole else 0) + (0.01 if crank else 0) + (0.008 if lower else 0) + (0.006 if noz else 0)) * (1 if spin else 0)
    ref = R.wall(cs, Pc=R.PUB["Pc"] * thr, opt=CHANN[0]); Tref = ref["Twg_K"]
    Q = 1.5e5; RG = 8.314
    Teff = Twg if ph != "reentry" else None
    if ph == "reentry":
        T0 = 1750.0; dTa = dict(worst=300.0, mid=200.0, best=120.0)[cs]; Tref = T0 + dTa; Teff = T0 + dTa * amp
        wear = (Teff / Tref) ** 8 / dwell if False else math.exp(-Q / RG * (1 / Teff - 1 / Tref)); expo = 1.0
        flush_gain = 1.0 + (a_c / 100.0) ** 0.3 * P["flush"] * 0.5 if (spin and flush) else 1.0
    else:
        wear = math.exp(-Q / RG * (1 / Twg - 1 / Tref)) / dwell; flush_gain = 1.0 + (a_c / 100.0) ** 0.3 * P["flush"] * (1.0 if ph == "landing" else 0.5) if (spin and flush) else 1.0
        expo = pp["burn_s"] * thr ** 0.8
    gain = min(1.0 / max(wear, 1e-9), 1000.0)
    # exposure-weighted benefit: how much of the flight's engine wear this phase carries
    carry = pp["share"]
    benefit = (1 + math.log10(gain)) * flush_gain ** 0.5
    score = (benefit if ph != "reentry" else (1 + math.log10(gain)) * flush_gain ** 0.5) * ctrl * despin * rel * roll_ok / (1 + mass_pct / 5.0) / (1 + spinup_MW / 20.0)
    if not spin: score = 1.0
    return dict(score=score, wear_x=wear, Twg_K=Teff, S_chamber=S_ch, S_throat=S_th, a_g=a_c, flux_cut=cut, gyro_ratio=gyro_ratio, ctrl=ctrl, despin_ok=despin, rel=rel, roll_ok=roll_ok, spinup_MW=spinup_MW, mass_pct=mass_pct, flush_gain=flush_gain, carry=carry, spin=spin)
def run:
    out = {}; t0 = time.time; SUB = list(itertools.product((0, 1), repeat=4))
    for cs in CS:
        res = {ph: [] for ph in KEYS}; n = 0
        for ph, parts, rpm, ch, ws, su, fl, co in itertools.product(KEYS, SUB, RPM, CHANN, (0, 1), (0, 1), (0, 1), (0, 1)):
            if (rpm == 0) != (not any(parts)) : continue
            r = evaluate(cs, ph, parts, rpm, ch, ws, su, fl, co); n += 1
            res[ph].append((r["score"], parts, rpm, ch, ws, su, fl, co, r))
        per = {}
        for ph in KEYS:
            rows = sorted(res[ph], key=lambda x: -x[0]); base = next(x for x in rows if not any(x[1]) and x[3] == CHANN[0] and x[4] == 0 and x[5] == 0 and x[6] == 0 and x[7] == 0)
            d = lambda x: dict(score=x[0], parts=[PARTS[i] for i, v in enumerate(x[1]) if v], rpm=x[2], channels=x[3], wall_swirl=bool(x[4]), suction=bool(x[5]), flush=bool(x[6]), counter_rotate=bool(x[7]), wear_x=x[8]["wear_x"], Twg_K=x[8]["Twg_K"], S_throat=x[8]["S_throat"], ctrl=x[8]["ctrl"], despin_ok=x[8]["despin_ok"], rel=x[8]["rel"], gyro_ratio=x[8]["gyro_ratio"], flush_gain=x[8]["flush_gain"])
            spun = [x for x in rows if any(x[1])]
            by_rpm = {r_: max(x[0] for x in spun if x[2] == r_) for r_ in RPM[1:]}; by_part = {PARTS[i]: max(x[0] for x in spun if x[1][i]) for i in range(4)}
            per[ph] = dict(configs=len(rows), best=d(rows[0]), best_spun=d(spun[0]), baseline_score=base[0], spun_beating_baseline=sum(1 for x in spun if x[0] > 1.0 + 1e-9), spun=len(spun), top10=[d(x) for x in rows[:10]], worst5=[d(x) for x in spun[-5:]], by_rpm=by_rpm, by_part=by_part, mean_spun=sum(x[0] for x in spun) / len(spun))
        # hypothesis: ascent beats landing; paired comparison over every matched configuration
        A = {(x[1], x[2], x[3], x[4], x[5], x[6], x[7]): x[0] for x in res["ascent"]}; Lh = {(x[1], x[2], x[3], x[4], x[5], x[6], x[7]): x[0] for x in res["landing"]}; Rn = {(x[1], x[2], x[3], x[4], x[5], x[6], x[7]): x[0] for x in res["reentry"]}
        keys = [k for k in A if any(k[0])]; wins_al = sum(1 for k in keys if A[k] > Lh[k] + 1e-9); wins_ar = sum(1 for k in keys if A[k] > Rn[k] + 1e-9); ties = sum(1 for k in keys if abs(A[k] - Lh[k]) <= 1e-9)
        wa = sum(1 for k in keys if PHASE['ascent']['share'] * (A[k] - 1) > PHASE['landing']['share'] * (Lh[k] - 1) + 1e-12); mw_a = sum(PHASE['ascent']['share'] * (A[k] - 1) for k in keys) / len(keys); mw_l = sum(PHASE['landing']['share'] * (Lh[k] - 1) for k in keys) / len(keys)
        out[cs] = dict(weighted_ascent_beats_landing=wa, mean_weighted_ascent=mw_a, mean_weighted_landing=mw_l, per_phase=per, configs=n, matched=len(keys), ascent_beats_landing=wins_al, ascent_beats_reentry=wins_ar, ties_ascent_landing=ties, mean_ascent=sum(A[k] for k in keys) / len(keys), mean_landing=sum(Lh[k] for k in keys) / len(keys), mean_reentry=sum(Rn[k] for k in keys) / len(keys),
                       best_ascent=per["ascent"]["best_spun"]["score"], best_landing=per["landing"]["best_spun"]["score"], best_reentry=per["reentry"]["best_spun"]["score"], hypothesis_holds_per_config=wins_al > len(keys) / 2, hypothesis_holds_mean=(sum(A[k] for k in keys) > sum(Lh[k] for k in keys)), hypothesis_holds_best=(per['ascent']['best_spun']['score'] > per['landing']['best_spun']['score']), hypothesis_holds_per_flight=wa > len(keys) / 2)
    tot = sum(v["configs"] for v in out.values)
    res = dict(total_configs=tot, per_case=out, phases=PH, parts=PARTS, rpm=RPM, wall_s=time.time - t0, public=["PUBLIC: swirl-stabilised and vortex-cooled chambers, rotating cooling channels, gyroscopic coupling, counter-rotation, spin stabilisation, rotisserie heat averaging; no rocket engine spins its whole engine in public practice (turbopumps do spin, at 20-30 krpm, as separate machines)", "the: spinning the entire engine on side bearings or a central crankshaft, spinning lower sections, rotating the nozzles, to displace gas / heat and flush or siphon, and the ascent-versus-landing hypothesis ()"],
               carry_forward=[dict(item="Rotating hot-gas seals, propellant rotary joints and bearings at 3000+ K and 300 bar", why="no public rotating-chamber rocket engine flies; the failure probabilities are assumed", test_later="subscale spinning-chamber rig"), dict(item="Gyroscopic and roll-control coupling with 33 engines, flip and catch", why="first-order torque numbers only", test_later="6-DOF simulation of ascent and landing with spinning engines"), dict(item="Rotisserie averaging during reentry for the aft section", why="thermal time constant and heating asymmetry assumed", test_later="arc-jet with a rotating aft-section model")])
    json.dump(res, open(W + "/ck/spin_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/spin_results.json", 0o600); return res
if __name__ == "__main__":
    r = run; print("configs", r["total_configs"], round(r["wall_s"]))
    for cs in CS:
        o = r["per_case"][cs]; print(cs, "matched", o["matched"], "ascent>landing", o["ascent_beats_landing"], "ascent>reentry", o["ascent_beats_reentry"], "means", round(o["mean_ascent"], 2), round(o["mean_landing"], 2), round(o["mean_reentry"], 2), "best", round(o["best_ascent"], 2), round(o["best_landing"], 2), round(o["best_reentry"], 2))
        for ph in KEYS: p = o["per_phase"][ph]; print("   ", ph, p["configs"], "spun>1:", p["spun_beating_baseline"], "/", p["spun"], "best", [x[:14] for x in p["best_spun"]["parts"]], p["best_spun"]["rpm"], p["best_spun"]["channels"][:10], round(p["best_spun"]["score"], 2))
