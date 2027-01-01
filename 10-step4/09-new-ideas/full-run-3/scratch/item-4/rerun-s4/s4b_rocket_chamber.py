#!/usr/bin/env python3
"""STEP 4b PART A2 (rocket side): COMBUSTION-CHAMBER / THROAT-WALL head-to-head, the ideas vs the best PUBLIC practice, same physics module as step 4 (s4_rocket.wall, read-only import).
Note (honest): in step 4 the 'chamber trails the best public design' weak spot was the BAs growth chamber (see s4b_chamber.py). The rocket chamber had no weak spot flagged; this pass is added because it was asked.
PUBLIC design space: plain channels, film cooling (public practice), steady transpiration (public concept), thinner wall, higher chamber pressure. the options: coated tree / vein / helix / web channels, pulsed transpiration (), lattice jacket (web / root idea),
BAs buried spreader, burst counter agents at the throat ( / , hot-spot-aimed, effect from s4b_counter). Each design picks its own best chamber pressure (0.8-1.6x of 300 bar) with margin >= the plain baseline margin and relative life >= plain.
Score as step 4 priority: (1+margin/100) x life x (1+Isp gain/350) / mass / pump^0.3. First-order, (A) assumptions, worst / middle / best."""
import os, sys, json, math, itertools
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s4_rocket as R
CS = ("worst", "mid", "best")
def isp_v(AR):
    M_, pr = R.isentropic(AR); Gm = math.sqrt(R.GAM) * (2 / (R.GAM + 1)) ** ((R.GAM + 1) / (2 * (R.GAM - 1)))
    return (Gm * math.sqrt(2 * R.GAM / (R.GAM - 1) * (1 - pr ** ((R.GAM - 1) / R.GAM))) + pr * R.AR_chk) * R.CST / R.G0 if False else (Gm * math.sqrt(2 * R.GAM / (R.GAM - 1) * (1 - pr ** ((R.GAM - 1) / R.GAM))) + pr * AR) * R.CST / R.G0
def cag_factor(cs):
    c = json.load(open(W + "/ck/counter_mass_results.json"))["per_loc"]["throat"][cs]
    b = c["budgets"]["10.0"]["best_by_mode"].get("sensor-triggered bursts, hot-spot only") or c["budgets"]["10.0"]["best_by_mode"].get("sensor-triggered bursts (step-4 form, corrected mass)")
    if not b: return 1.0, None
    return max(0.85, 1.0 - 0.5 * (c["baseline_T_peak_K"] - b["T_peak_K"]) / max(c["baseline_T_peak_K"] - 180.0, 1.0)), b
def evaluate(cs, pcx, opt, film, transp, thick, jacket, cag, bas, m_exp):
    i = R.IDX[cs]; lim = 1000.0 * R.CASEP[cs]["Tlim_scale"]
    fl = dict(worst=0.06, mid=0.10, best=0.15)[cs] if film else 0.0; pulsedsave = dict(worst=0.10, mid=0.25, best=0.40)[cs]
    bf = {0: 0.0, 1: 0.005, 2: 0.005 * (1 - pulsedsave)}[transp]
    kw = R.json.load(open(W + "/ck/mold_results.json"))["seeded"][cs]["best_rate"]["k_W_mK"] if bas else 330.0
    hgx = cag_factor(cs)[0] if cag else 1.0
    w = R.wall(cs, Pc=R.PUB["Pc"] * pcx, thick=thick, kw=kw, opt=opt, film=fl, blow_frac=bf, hg_x=hgx)
    w0 = R.wall(cs); dTw0 = w0["q_MW_m2"] * 1e6 * 0.7e-3 / 330.0; dTw = w["q_MW_m2"] * 1e6 * thick / kw
    life = (dTw0 / dTw) ** m_exp
    margin = lim - w["Twg_K"]
    AR0 = R.AR_chk; isp = isp_v(AR0 * pcx) - isp_v(AR0)
    pen_pct = (dict(worst=0.8, mid=0.5, best=0.3)[cs] if film else 0.0) + {0: 0.0, 1: dict(worst=0.4, mid=0.25, best=0.15)[cs], 2: dict(worst=0.4, mid=0.25, best=0.15)[cs] * (1 - pulsedsave)}[transp]
    isp_net = isp - pen_pct / 100 * isp_v(AR0)
    mass = (0.4 + 0.6 / pcx) * (0.5 * (1 + 0.5) if jacket else 1.0) if False else (0.4 + 0.6 / pcx) * ((0.5 * (1 + (0.35 / 1.0))) if jacket else 1.0)
    pump = R.CHAN[opt]["dp"][i] * (1 + 0.4 * (pcx - 1) / 0.6 if pcx > 1 else 1.0) * (1.0 if not transp else 1.02)
    return dict(margin_K=margin, life=life, isp_gain_s=isp_net, mass=mass, pump=pump, Twg_K=w["Twg_K"], q_MW_m2=w["q_MW_m2"], pc_x=pcx)
def score(v): return (1 + max(v["margin_K"], 0) / 100.0) * v["life"] * (1 + v["isp_gain_s"] / 350.0) / v["mass"] / v["pump"] ** 0.3
LIFE_CAP = 10.0
PRIOS = {"more push (net vacuum Isp gain, s)": ("isp_gain_s", +1), "many flights (relative low-cycle fatigue life, capped x10)": ("life_c", +1), "light weight (engine mass ratio)": ("mass", -1)}
def main:
    out = {}
    for cs in CS:
        m_exp = dict(worst=1.7, mid=2.0, best=2.3)[cs]; base = evaluate(cs, 1.0, "plain channels (baseline)", 0, 0, 0.7e-3, 0, 0, 0, m_exp); mfloor = base["margin_K"]
        PUBCH = ["plain channels (baseline)"]; HISCH = [c for c in R.CHAN if c != "plain channels (baseline)"]
        res = {"public": [], "the": []}
        for kind, chans, tr, jk, cg, bs in (("public", PUBCH, (0, 1), (0,), (0,), (0,)), ("the", PUBCH + HISCH, (0, 1, 2), (0, 1), (0, 1), (0, 1))):
            for opt, film, t, th, jc, ca, ba in itertools.product(chans, (0, 1), tr, (0.7e-3, 0.5e-3), jk, cg, bs):
                for pcx in (1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6):
                    v = evaluate(cs, pcx, opt, film, t, th, jc, ca, ba, m_exp); v["life_c"] = min(v["life"], LIFE_CAP)
                    if v["margin_K"] >= mfloor - 1e-9 and v["life"] >= 1.0 - 1e-9 and v["isp_gain_s"] >= -1e-9 and v["mass"] <= 1.0 + 1e-9:
                        res[kind].append(dict(v, opt=opt, film=film, transpiration=["none", "steady", "pulsed"][t], thick_mm=th * 1e3, lattice_jacket=jc, counter_agent_bursts=ca, BAs_spreader=ba))
        pr = {}
        for pn, (k, sg) in PRIOS.items:
            bp = max(res["public"], key=lambda x: (sg * x[k], x["life_c"], x["margin_K"])); bh = max(res["the"], key=lambda x: (sg * x[k], x["life_c"], x["margin_K"]))
            hs = [x for x in res["the"] if x["film"] == 0 and x["transpiration"] == "none" and x["thick_mm"] == 0.7]; ba_ = max(hs, key=lambda x: (sg * x[k], x["life_c"], x["margin_K"])) if hs else None
            vp, vh = bp[k], bh[k]; edge = (vh - vp) if k == "isp_gain_s" else ((vh / vp - 1) if k == "life_c" else (vp / vh - 1))
            small = (abs(vh - vp) < 0.03 * max(abs(vp), 1e-9)) if k != "isp_gain_s" else (abs(vh - vp) < 0.5)
            pr[pn] = dict(public_best=bp, his_best=bh, his_alone_best=ba_, edge=edge, verdict=("TIES" if small else ("BEATS" if edge > 0 else "TRAILS")))
        out[cs] = dict(baseline=base, baseline_margin_floor_K=mfloor, priorities=pr, feasible_public=len(res["public"]), feasible_his=len(res["the"]), counter_agent_factor=cag_factor(cs)[0])
    out["note"] = ["PUBLIC: regenerative channel cooling, film cooling, transpiration, thinner walls, higher chamber pressure (all public practice)", "the: coated tree / vein / helix / web channels, pulsed transpiration, lattice jacket, BAs spreader, burst counter agents",
                   "A design must keep at least the plain-baseline wall margin, relative life >= 1, no Isp loss and no mass gain to count; the three priorities then pick the best of each side. Wall strength of 0.5 mm copper alloy is NOT modelled (flag); life above x10 is capped (other failure modes dominate)",
                   "No engine-specific proprietary data used; baseline calibrated to a 900 K wall at 300 bar; (A) throughout"]
    json.dump(out, open(W + "/ck/rocket_chamber_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/rocket_chamber_results.json", 0o600); return out
if __name__ == "__main__":
    o = main
    for cs in CS:
        for pn, v in o[cs]["priorities"].items:
            f = lambda x: (x["opt"][:14], x["film"], x["transpiration"], x["thick_mm"], x["lattice_jacket"], x["counter_agent_bursts"], x["BAs_spreader"], "Pc", x["pc_x"], "isp", round(x["isp_gain_s"], 2), "life", round(x["life_c"], 2), "mass", round(x["mass"], 3), "margin", round(x["margin_K"]))
            print(cs, pn[:14], v["verdict"], round(v["edge"], 3)); print("   pub", f(v["public_best"])); print("   the", f(v["his_best"]))
