#!/usr/bin/env python3
"""Open-problem additions (-, ADDITIONS-RESEARCH-2026-11-20.md). Each item: the PUBLIC open problem (not the invention) with the best public approach as 'before',
and the specific coupling mechanism (tied to the existing inventions) as 'after', worst / middle / best, improvement loop (coordinate ascent until a round gains < 1%).
All stand-in models with stated assumptions; not proof. Higher 'good' = better. No exploit code; defensive / engineering only."""
import json, math, itertools, os, sys
import numpy as np
CS = ["worst", "mid", "best"]; W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng0 = lambda s: np.random.default_rng(s)
Phi = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
ESC = {"worst": 0.256, "mid": 0.12, "best": 0.05}   # residual escape once inside the endless (from the prestage/depth runs)

# ---------- A1 collusion tell-tale tied to containment ----------
A1P = {"worst": dict(d_ind=0.15, d_pair=0.30, k=2, Tact=3), "mid": dict(d_ind=0.40, d_pair=0.60, k=4, Tact=5), "best": dict(d_ind=0.80, d_pair=1.00, k=6, Tact=8)}
def _first_pass(mu, thr, T, n, rng):
    x = rng.normal(mu, 1, (n, T)).cumsum(1) / np.sqrt(np.arange(1, T + 1)); hit = x > thr
    return np.where(hit.any(1), hit.argmax(1) + 1, 10 ** 6)
def a1(c, cfg, seed=1):
    p = A1P[c]; rng = rng0(seed); T = 12; n = 4000
    if cfg["mode"] == "public":
        mu = p["d_ind"]; lat = 3
    else:
        mu = math.sqrt(p["k"]) * p["d_ind"] * 0.5 + p["d_pair"] * (p["k"] - 1) / 2 * 0.5
        mu *= min(1.4, 1 + 0.08 * cfg["passes"]); lat = 0 if cfg["prestage"] else 3
    fa = cfg.get("fa", 0.01); b = _first_pass(0.0, 0, T, n, rng)  # calibrate threshold on benign
    xs = rng.normal(0, 1, (20000, T)).cumsum(1) / np.sqrt(np.arange(1, T + 1)); thr = float(np.quantile(xs.max(1), 1 - fa))
    t = _first_pass(mu, thr, T, n, rng); caught_in_time = (t + lat) < p["Tact"]
    esc = ESC[c] if (cfg["mode"] != "public" and cfg["prestage"]) else 0.0
    harm = 1 - caught_in_time.mean * (1 - esc)
    if cfg["mode"] != "public" and cfg["over3"] and p["k"] > 3: harm = min(harm, ESC[c])
    staged_benign = fa if cfg["mode"] != "public" else 0.0
    cost = 1 + (0.15 * cfg.get("passes", 0) if cfg["mode"] != "public" else 0) + (0.03 if cfg.get("over3") else 0)
    return dict(good=1 - harm - 0.5 * staged_benign, harm=harm, benign_staged=staged_benign, cost=cost)
A1K = dict(mode=["the"], passes=[0, 2, 4, 6], prestage=[False, True], over3=[False, True], fa=[0.005, 0.01, 0.03, 0.1])
A1PUB = [dict(mode="public", fa=f) for f in (0.005, 0.01, 0.03, 0.1)]

# ---------- A2 trap realism vs evaluation awareness ----------
A2P = {"worst": dict(auc0=0.95, floor=0.15), "mid": dict(auc0=0.83, floor=0.08), "best": dict(auc0=0.70, floor=0.03)}
def a2(c, cfg):
    p = A2P[c]; e = 1.2 * cfg["mirror"] + 0.8 * cfg["refresh"] + 0.6 * cfg["check"] + 0.4 * cfg["proc"]
    auc = 0.5 + max(p["floor"], (p["auc0"] - 0.5) * math.exp(-e)); realism = 1 - 2 * (auc - 0.5)
    cost = 1 + cfg["mirror"] + 0.5 * cfg["refresh"] + 0.3 * cfg["check"] + 0.2 * cfg["proc"]; leak = cfg["mirror"] * (1 - cfg["sanitize"]) * 0.2
    return dict(good=realism - 0.05 * (cost - 1) - leak, attacker_auc=auc, realism=realism, cost=cost, privacy_leak=leak)
A2K = dict(mirror=[0, 0.25, 0.5, 1.0], refresh=[0, 0.5, 1.0], check=[0, 1], proc=[0, 1], sanitize=[0.5, 0.9, 0.99])
A2PUB = [dict(mirror=0, refresh=r, check=0, proc=0, sanitize=0.9) for r in (0, 0.5)] + [dict(mirror=0, refresh=0, check=0, proc=1, sanitize=0.9)]  # public: prompt rewriting / static honeypot

# ---------- A4 self-hardening sandbox ----------
A4P = {"worst": dict(q=0.35, learn=0.04, det=0.5), "mid": dict(q=0.2, learn=0.02, det=0.7), "best": dict(q=0.1, learn=0.01, det=0.9)}
def a4(c, cfg, n=100):
    p = A4P[c]; h = 1.0; surv = 1.0
    for t in range(n):
        q = min(0.95, p["q"] * (1 + p["learn"] * min(t, 25)) * h)   # attacker learning saturates
        pe = q ** cfg["L"] * (1 - cfg["decoy"] * 0.5); surv *= (1 - pe)
        if cfg["adapt"]: h *= (1 - p["det"] * cfg["adapt"] * 0.03)
    cost = 1 + 0.15 * cfg["L"] + 0.3 * cfg["adapt"] + 0.4 * cfg["decoy"]
    return dict(good=surv - 0.01 * (cost - 1), p_no_escape=surv, cost=cost)
A4K = dict(L=[3, 5, 8, 12], adapt=[0, 0.5, 1.0], decoy=[0, 0.5, 1.0])
A4PUB = [dict(L=l, adapt=0, decoy=0) for l in (2, 3, 5, 8)]  # deeper static stacks are public practice too

# ---------- A5 weight egress throttle in the memory / optical path ----------
A5P = {"worst": dict(pb=0.5, Td_days=30, need_MBs=10, phw=0.05), "mid": dict(pb=0.2, Td_days=3, need_MBs=5, phw=0.02), "best": dict(pb=0.05, Td_days=1, need_MBs=2, phw=0.005)}
WB = 1.6e12
def a5(c, cfg):
    p = A5P[c]; td = p["Td_days"] * 86400
    if cfg["hw"] == 0: lost = p["pb"] * min(1, 50e9 * td / WB) + (1 - p["pb"]) * min(1, 1e6 * td / WB); ops = 0
    else:
        R = cfg["R_MBs"] * 1e6; lost_hw = min(1, R * td / WB); lost = p["phw"] * min(1, 50e9 * td / WB) + (1 - p["phw"]) * lost_hw
        need = p["need_MBs"] * (0.2 if cfg["sep_channels"] else 1.0); ops = max(0, need - cfg["R_MBs"]) / need
    return dict(good=1 - lost - 0.5 * ops, weights_lost=lost, ops_penalty=ops)
A5K = dict(hw=[1], R_MBs=[0.1, 0.2, 0.5, 1, 2, 5, 10, 50], sep_channels=[0, 1])
A5PUB = [dict(hw=0)]

# ---------- B1 QEC decode deadline via optical change-only syndrome path ----------
B1P = {"worst": dict(dec=800, sd=0.6), "mid": dict(dec=400, sd=0.5), "best": dict(dec=200, sd=0.4)}
def b1(c, cfg, seed=2):
    p = B1P[c]; r = rng0(seed); trans = {"copper": 300, "optical": 120}[cfg["link"]] * (0.5 if cfg["coloc"] else 1)
    comp = 1 - 0.5 * cfg["change_only"]; dec = r.lognormal(math.log(p["dec"]), p["sd"], 20000) * (1 - 0.15 * cfg["change_only"])
    lat = 2 * trans * comp + dec; ok = (lat <= 1000).mean; cost = 1 + 0.5 * (cfg["link"] == "optical") + 0.8 * cfg["coloc"]
    return dict(good=ok - 0.02 * (cost - 1), within_1us=ok, cost=cost)
B1K = dict(link=["copper", "optical"], coloc=[0, 1], change_only=[0, 1])
B1PUB = [dict(link="copper", coloc=cl, change_only=0) for cl in (0, 1)]

# ---------- B2 cryo control wiring heat load ----------
B2P = {"worst": dict(coax_mW=1.5, det_uW=200, budget_W=1.0), "mid": dict(coax_mW=1.0, det_uW=100, budget_W=1.5), "best": dict(coax_mW=0.6, det_uW=50, budget_W=2.0)}
def b2(c, cfg):
    p = B2P[c]; per = (p["coax_mW"] * 1e-3 * (1 - cfg["photonic_share"]) + p["det_uW"] * 1e-6 * cfg["photonic_share"] * (1 - 0.5 * cfg["pulsed"])) * (1 - 0.2 * cfg["his_insul"])
    n = p["budget_W"] / per; return dict(good=math.log10(n) / 6, qubits_at_4K=n)
B2K = dict(photonic_share=[0, 0.5, 1.0], pulsed=[0, 1], his_insul=[0, 1])
B2PUB = [dict(photonic_share=s, pulsed=0, his_insul=0) for s in (0, 0.5, 1.0)]

# ---------- B3 adaptive redundancy for Sunreach compute packs ----------
B3P = {"worst": dict(f=[0.70, 0.20, 0.10], lam=[1e-3, 2e-2, 2e-1], lat=0.3), "mid": dict(f=[0.85, 0.12, 0.03], lam=[5e-4, 1e-2, 1e-1], lat=0.15), "best": dict(f=[0.92, 0.07, 0.01], lam=[2e-4, 5e-3, 5e-2], lat=0.05)}
def b3(c, cfg):
    p = B3P[c]; s = 1 - 0.4 * cfg["shield"]; tp = 0; sdc = 0
    modes = {"none": (1.0, 1.0), "DMR": (0.5, 0.05), "TMR": (0.33, 0.003)}
    for i, (fr, lam) in enumerate(zip(p["f"], p["lam"])):
        m = cfg["static"] if cfg["static"] else (["none", "DMR", "TMR"][i] if cfg["aggr"] else ["none", "none", "TMR"][i])
        if not cfg["static"] and i > 0:  # detection latency: part of the high state is spent in the low mode
            mlow = "none"; tp += fr * (p["lat"] * modes[mlow][0] + (1 - p["lat"]) * modes[m][0]); sdc += fr * lam * s * (p["lat"] * modes[mlow][1] + (1 - p["lat"]) * modes[m][1]); continue
        tp += fr * modes[m][0]; sdc += fr * lam * s * modes[m][1]
    mass = 1 + 0.3 * cfg["shield"]
    return dict(good=tp * (1 - min(1, 20 * sdc)) / mass ** 0.3, throughput=tp, sdc_rate=sdc, mass=mass)
B3K = dict(static=[None], aggr=[0, 1], shield=[0, 0.5, 1.0])
B3PUB = [dict(static=m, aggr=0, shield=0) for m in ("none", "DMR", "TMR")]

# ---------- B5 analog in-memory drift with an optical reference ----------
B5P = {"worst": dict(nu=0.1, sref=0.02), "mid": dict(nu=0.05, sref=0.01), "best": dict(nu=0.02, sref=0.005)}
def b5(c, cfg):
    p = B5P[c]; hours = 24.0
    if cfg["optical_ref"]: err = math.sqrt(p["sref"] ** 2 + (p["nu"] * 0.1 * math.log10(1 + hours)) ** 2); over = 0.03
    else:
        Ti = cfg["recal_h"]; err = p["nu"] * math.log10(1 + Ti) / 2; over = 0.2 / Ti
    return dict(good=1 - err * 5 - over, rel_error=err, overhead=over)
B5K = dict(optical_ref=[1], recal_h=[1])
B5PUB = [dict(optical_ref=0, recal_h=h) for h in (0.25, 1, 4, 24)]

# ---------- C1 optical phase-change memory at scale ----------
C1P = {"worst": dict(dB=0.3, xt=-30, ebit=5.0), "mid": dict(dB=0.15, xt=-35, ebit=2.0), "best": dict(dB=0.08, xt=-40, ebit=1.0)}
def c1(c, cfg):
    p = C1P[c]; budget = 20.0; zipf_short = 1 - 0.45 * cfg["twinpath"]; wdm = cfg["wdm"]
    nmax = budget / (p["dB"] * zipf_short) * math.sqrt(wdm)  # crossings per path shrink with wavelength-parallel lanes
    xt_ok = 10 ** (p["xt"] / 10) * nmax / wdm < 0.01; n = nmax if xt_ok else nmax * 0.5
    e = p["ebit"] * (1 - 0.4 * cfg["holdgate"]) * (1 - 0.3 * cfg["pulsed"]) * (1 + 0.05 * (wdm - 1))
    cap = (n ** 2) * wdm; heat = e * (1 - 0.2 * cfg["holdgate"])
    return dict(good=math.log10(cap) / 6 - 0.05 * e, array_dim=n, bits=cap, pj_per_bit=e, heat_rel=heat)
C1K = dict(twinpath=[0, 1], wdm=[1, 2, 4, 8], holdgate=[0, 1], pulsed=[0, 1])
C1PUB = [dict(twinpath=0, wdm=w, holdgate=0, pulsed=0) for w in (1, 2, 4, 8)]

# ---------- D1 fibre-reinforced ice creep (Pykrete-X) ----------
D1P = {"worst": dict(fib=2, T=-5, sig=0.3), "mid": dict(fib=5, T=-10, sig=0.15), "best": dict(fib=10, T=-15, sig=0.08)}
def d1(c, cfg):
    p = D1P[c]; T = p["T"] - cfg["cool_K"]; A = 2.4e-24 * math.exp(-60000 / 8.314 * (1 / (273.15 + T) - 1 / 263.15))
    rate = A * (p["sig"] * 1e6) ** 3 / (p["fib"] if cfg["fibre"] else 1) * (1 - 0.3 * cfg["his_insul"]); yrs = 0.01 / rate / 3.15e7
    power = cfg["cool_K"] * 0.05 * (1 - 0.5 * cfg["his_insul"])
    return dict(good=min(1, math.log10(1 + yrs) / 3) - 0.05 * power, years_to_1pct=yrs, cool_power_rel=power)
D1K = dict(fibre=[1], cool_K=[0, 5, 10, 15], his_insul=[0, 1])
D1PUB = [dict(fibre=f, cool_K=0, his_insul=0) for f in (0, 1)]

# ---------- D2 self-healing heat-shield coating + E2 embedded damage sensing ----------
D2P = {"worst": dict(pc=0.08, heal=0.3), "mid": dict(pc=0.04, heal=0.5), "best": dict(pc=0.02, heal=0.7)}
def d2(c, cfg):
    p = D2P[c]; pc = p["pc"] * (1 - p["heal"] * cfg["selfheal"]); det = 0.9 if cfg["inspect"] == "manual" else cfg["sense"]
    pfail = pc * (1 - det); flights = 1 / max(pfail, 1e-4); turn = 5.0 if cfg["inspect"] == "manual" else 0.3
    return dict(good=min(1, math.log10(flights) / 3) - 0.03 * turn - 0.1 * cfg["selfheal"] * 0.5, flights_before_loss=flights, turnaround_days=turn)
D2K = dict(selfheal=[0, 1], inspect=["embedded"], sense=[0.8, 0.9, 0.97])
D2PUB = [dict(selfheal=s, inspect="manual", sense=0) for s in (0, 1)]
E2P = {"worst": dict(flaw_mm=5, fa=0.05), "mid": dict(flaw_mm=10, fa=0.02), "best": dict(flaw_mm=20, fa=0.01)}
def e2(c, cfg):
    p = E2P[c]
    if cfg["mode"] == "manual": det, turn, fa = 0.9, 5.0, 0.0
    else:
        s = cfg["spacing_mm"]; det = 1 - math.exp(-(p["flaw_mm"] / s) ** 2) * (0.5 if cfg["acoustic"] else 1); turn = 0.3; fa = p["fa"] * (1 - 0.5 * cfg["learn"])
    mass = 0.002 * (100 / cfg.get("spacing_mm", 100))
    return dict(good=det - 0.03 * turn - fa - mass, detect=det, turnaround_days=turn, false_alarm=fa, mass_frac=mass)
E2K = dict(mode=["embedded"], spacing_mm=[2.5, 5, 10, 20, 40], acoustic=[0, 1], learn=[0, 1])
E2PUB = [dict(mode="manual")]

# ---------- E1 tumbling debris capture (Starhitch) ----------
E1P = {"worst": dict(w=30), "mid": dict(w=10), "best": dict(w=3)}
def e1(c, cfg):
    w0 = E1P[c]["w"]
    t = 0.0; w = w0
    if cfg["detumble"] == "eddy": t = w0 / (2.0 * cfg["eddy_k"]) * 3600; w = 1.0
    elif cfg["detumble"] == "contact_brush": t = w0 / 4.0 * 3600; w = 2.0
    grip = {"rigid": 1 / (1 + (w / 2.0) ** 2), "net": 1 / (1 + (w / 8.0) ** 2), "compliant_magnet": 1 / (1 + (w / 6.0) ** 2) * 0.97}[cfg["grip"]]
    timeok = 1 / (1 + (t / 3600.0 / 24) ** 2); dv = 0.5 * (cfg["detumble"] == "eddy") * cfg["eddy_k"] + 2 * (cfg["detumble"] == "contact_brush")
    return dict(good=grip * timeok - 0.02 * dv, capture=grip * timeok, hours=t / 3600, dv_rel=dv)
E1K = dict(detumble=["eddy", "none"], eddy_k=[1, 2, 3], grip=["compliant_magnet", "net", "rigid"])  # eddy_k > 1 = the magnet stack (assumed stronger field per kg)
E1PUB = [dict(detumble=d, eddy_k=1, grip=g) for d in ("none", "contact_brush", "eddy") for g in ("rigid", "net")]

# ---------- E3 zero boil-off ----------
E3P = {"worst": dict(q=3.0, lift=100), "mid": dict(q=2.0, lift=70), "best": dict(q=1.2, lift=50)}
def e3(c, cfg):
    p = E3P[c]; q = p["q"] / cfg["R_mult"] * (1 - 0.4 * cfg["vapor_cooled"]); boil = q * 0.9 / 1.0
    power = q * p["lift"] * cfg["active"]; boil_eff = boil * (1 - cfg["active"]); mass = 1 + 0.3 * (cfg["R_mult"] - 1)
    return dict(good=1 - 0.2 * boil_eff - 0.002 * power - 0.05 * (mass - 1), boiloff_rel=boil_eff, cooler_W_rel=power)
E3K = dict(R_mult=[1, 1.5, 2], vapor_cooled=[0, 1], active=[0, 0.5, 1])
E3PUB = [dict(R_mult=1, vapor_cooled=v, active=a) for v in (0, 1) for a in (0, 1)]

# ---------- E4 ice / fibre radiation wall ----------
E4P = {"worst": dict(res=0.65, lam=20), "mid": dict(res=0.55, lam=15), "best": dict(res=0.45, lam=12)}
def e4(c, cfg):
    p = E4P[c]; x = cfg["gcm2"]; lam = p["lam"] * (0.85 if cfg["fibre"] else 1); D = p["res"] + (1 - p["res"]) * math.exp(-x / lam)
    credit = 0.3 if cfg["structural"] else 0.0; net_mass = x * (1 - credit)
    return dict(good=(1 - D) - 0.004 * net_mass, dose_rel=D, net_mass_gcm2=net_mass)
E4K = dict(gcm2=[10, 20, 30, 50], fibre=[0, 1], structural=[0, 1])
E4PUB = [dict(gcm2=g, fibre=0, structural=0) for g in (10, 20, 30, 50)]

# ---------- E5 ice-regolith composite ----------
E5P = {"worst": dict(s0=3, s1=8), "mid": dict(s0=5, s1=15), "best": dict(s0=8, s1=25)}
def e5(c, cfg):
    p = E5P[c]
    if cfg["route"] == "sinter": strength, kwh = p["s1"], 1.0
    else: strength = p["s0"] + 0.6 * p["s1"] * (1 - math.exp(-cfg["ice"] / 0.15)) * (1.3 if cfg["fibre"] else 1); kwh = 0.15 + 0.3 * cfg["ice"]
    return dict(good=min(1, strength / 20) - 0.2 * kwh, MPa=strength, kWh_rel=kwh)
E5K = dict(route=["ice"], ice=[0.1, 0.2, 0.3, 0.5], fibre=[0, 1])
E5PUB = [dict(route="sinter"), dict(route="ice", ice=0.3, fibre=0)]

# ---------- E6 momentum-exchange tether ----------
E6P = {"worst": dict(sig=0.5, dmg=0.1), "mid": dict(sig=0.25, dmg=0.05), "best": dict(sig=0.1, dmg=0.02)}
def e6(c, cfg):
    p = E6P[c]; win = cfg["window_s"]; catch = math.erf(win / (p["sig"] * math.sqrt(2)) / 2 * 2) if win else 0
    hm = 0.5 if cfg["health"] == "periodic" else cfg["sense"]; surv = 1 - p["dmg"] * (1 - hm)
    mass = 1 + 0.1 * win
    return dict(good=catch * surv - 0.05 * (mass - 1), catch=catch, survive=surv)
E6K = dict(window_s=[0.25, 0.5, 1.0], health=["embedded"], sense=[0.8, 0.95])
E6PUB = [dict(window_s=w, health="periodic", sense=0) for w in (0.25, 0.5, 1.0)]

# ---------- F2 beamed power with compute as the dispatchable sink ----------
F2P = {"worst": dict(duty=0.4, defer=0.2), "mid": dict(duty=0.6, defer=0.4), "best": dict(duty=0.8, defer=0.6)}
def f2(c, cfg):
    p = F2P[c]; base = 1 - p["duty"]; flex = p["defer"] * cfg["dispatch"]
    used = min(1, (1 - base * (1 - cfg["batt_h"] / 12)) + flex * base); batt_cost = cfg["batt_h"] * 0.02
    return dict(good=used - batt_cost, used_share=used)
F2K = dict(dispatch=[0, 0.5, 1], batt_h=[0, 2, 4])
F2PUB = [dict(dispatch=0, batt_h=b) for b in (0, 2, 4, 8)]

# ---------- F3 data-centre waste heat + seasonal ice / pykrete store (Wellspring) ----------
F3P = {"worst": dict(demand=0.3, loss=0.3), "mid": dict(demand=0.45, loss=0.2), "best": dict(demand=0.6, loss=0.1)}
def f3(c, cfg):
    p = F3P[c]; heat_reuse = p["demand"] * (1 + 0.2 * cfg["hp"])
    cold = cfg["ice_store"] * 0.25 * (1 - p["loss"] * (0.5 if cfg["pykrete_insul"] else 1)); capex = 0.1 * cfg["ice_store"] + 0.05 * cfg["hp"]
    return dict(good=min(1, heat_reuse) + cold - capex, heat_reused=min(1, heat_reuse), chiller_saved=cold)
F3K = dict(hp=[0, 1], ice_store=[0, 0.5, 1.0], pykrete_insul=[0, 1])
F3PUB = [dict(hp=h, ice_store=s, pykrete_insul=0) for h in (0, 1) for s in (0, 0.5)]

ITEMS = {
 "A1": ("Swarm collusion tell-tale tied to containment (Syldrun, over-3 rule)", a1, A1K, A1PUB, "harm", "1 - harm from colluding teams - 0.5 x benign staged"),
 "A2": ("Decoy realism vs evaluation awareness (mirror-houses, phantoms, rainbow decoy)", a2, A2K, A2PUB, "attacker_auc", "realism (1 = attacker cannot tell) - cost - privacy leak"),
 "A4": ("Self-hardening sandbox: layered endless adapts to escape attempts", a4, A4K, A4PUB, "p_no_escape", "P(no escape in 100 attempts) - cost"),
 "A5": ("Hardware egress throttle on model weights in the memory/optical path + separate update channel", a5, A5K, A5PUB, "weights_lost", "1 - share of weights out before detection - ops penalty"),
 "B1": ("QEC decode deadline: optical change-only syndrome path (TwinPath / pulsed)", b1, B1K, B1PUB, "within_1us", "share of rounds decoded within 1 us"),
 "B2": ("Cryo control wiring: photonic link + pulsed + the insulation", b2, B2K, B2PUB, "qubits_at_4K", "log10(qubits supportable at 4 K)/6"),
 "B3": ("Radiation-adaptive redundancy for Sunreach compute packs + the shielding", b3, B3K, B3PUB, "sdc_rate", "useful throughput x (1 - error penalty) / mass^0.3"),
 "B5": ("Analog in-memory drift: optical (HoldGate) reference", b5, B5K, B5PUB, "rel_error", "1 - 5 x error - overhead"),
 "C1": ("Optical phase-change memory scaling: prism WDM + TwinPath + HoldGate + pulsed", c1, C1K, C1PUB, "pj_per_bit", "log10(bits)/6 - 0.05 x pJ/bit"),
 "D1": ("Fibre-reinforced ice creep with active cooling + the insulation (Pykrete-X)", d1, D1K, D1PUB, "years_to_1pct", "log10(1+years to 1% creep)/3 - cooling power"),
 "D2": ("Self-healing heat-shield coating + built-in sensing", d2, D2K, D2PUB, "flights_before_loss", "log10(flights before a missed critical flaw)/3 - turnaround"),
 "E1": ("Tumbling debris capture: magnet/eddy detumble then compliant grip (Starhitch)", e1, E1K, E1PUB, "capture", "capture success - delta-v"),
 "E2": ("In-shield post-flight damage sensing (fibre grid + acoustic + learning)", e2, E2K, E2PUB, "detect", "detection - turnaround - false alarms - mass"),
 "E3": ("Zero boil-off cryo storage with the insulation + vapour cooling", e3, E3K, E3PUB, "boiloff_rel", "1 - boil-off - cooler power - mass"),
 "E4": ("Ice / fibre radiation wall with structural credit (Pykrete-X / Lifehaven)", e4, E4K, E4PUB, "dose_rel", "dose reduction - net mass"),
 "E5": ("Ice-regolith composite for shadowed regions (Swiftforge / Pykrete-X)", e5, E5K, E5PUB, "MPa", "strength/20 - energy"),
 "E6": ("Momentum-exchange tether catch window + embedded health sensing (Starhitch)", e6, E6K, E6PUB, "catch", "catch x survival - mass"),
 "F2": ("Beamed power with compute as the dispatchable sink (Sunreach / Wellspring)", f2, F2K, F2PUB, "used_share", "share of beamed energy used - battery cost"),
 "F3": ("Data-centre waste heat + seasonal ice / pykrete store (Wellspring)", f3, F3K, F3PUB, "chiller_saved", "heat reused + chiller energy saved - capex"),
}
FLAGGED = {
 "A3": ("AI-agent traps / honeypots (general concept)", "Radware US 12,688,284 B2 overlaps the basic endless-core / trap concept: counsel must compare Syldrun filings before filing. Not in the fileable-additions set."),
 "A6": ("On-chip compute governance / accelerator killswitch", "NXP US 12,694,079 B2 (disable accelerator on failed watermark check); flexHEG open design is prior art. Not in the fileable set."),
 "B4": ("Co-packaged optics laser reliability", "Heavily patented (TSMC, Intel, Huawei, Cisco, Broadcom, Ayar Labs...). Prior-art caution only."),
 "C2": ("HBM 12-16-high stack cooling", "Crowded (Micron, SK hynix, Samsung). Prior-art caution only."),
 "F4": ("Water from air with MOFs / waste heat", "Core occupied (WaHa / UC Berkeley MOF families, US 12,343,672 B2). Prior-art caution only."),
 "F1": ("Fusion tritium-breeding blankets / first wall", "Export-control and government-sensitive (EAR / 10 CFR 810): flagged for the lawyer, not modelled; nuclear-adjacent items stay out of the public run."),
}
def improve(fn, c, K):
    keys = list(K); cfg = {k: K[k][0] for k in keys}; best = fn(c, cfg)["good"]; hist = [best]; rnd = 0
    while True:
        rnd += 1; old = best
        for k in keys:
            for v in K[k]:
                t = dict(cfg); t[k] = v; g = fn(c, t)["good"]
                if g > best + 1e-12: best, cfg = g, t
        hist.append(best)
        if abs(best - old) <= 0.01 * max(abs(old), 1e-9) or rnd >= 8: break
    full = max((dict(zip(keys, vs)) for vs in itertools.product(*K.values)), key=lambda d: fn(c, d)["good"])  # exhaustive check
    gf = fn(c, full)["good"]
    if gf > best + 1e-12: cfg, best = full, gf; hist.append(best)
    return cfg, hist, rnd
def run:
    out = {}
    for k, (name, fn, K, PUB, key, defn) in ITEMS.items:
        out[k] = dict(name=name, metric=defn, key=key, res={})
        for c in CS:
            pb = max(PUB, key=lambda d: fn(c, d)["good"]); before = fn(c, pb); start = fn(c, {kk: v[0] for kk, v in K.items})
            cfg, hist, rnd = improve(fn, c, K); after = fn(c, cfg)
            out[k]["res"][c] = dict(before_cfg=pb, before=before, his_start=start, after_cfg=cfg, after=after, loop=hist, rounds=rnd, gain=after["good"] - before["good"])
    out["_flagged"] = FLAGGED
    return out
def conv(o):
    if isinstance(o, dict): return {str(k): conv(v) for k, v in o.items}
    if isinstance(o, (list, tuple)): return [conv(v) for v in o]
    if isinstance(o, (np.floating, np.integer)): return o.item
    if isinstance(o, np.bool_): return bool(o)
    return o
if __name__ == "__main__":
    r = conv(run); json.dump(r, open(W + "/ck/openadds_main.json", "w"), indent=1); print("ok", len(r) - 1)
