#!/usr/bin/env python3
"""STEP 4b PART A2 - THE CHAMBER (weak spot named in the step-4 summary: 'best chamber design: 1.23x worse than the best public design (it wins only in the best case)').
CORRECTION: that weak spot is the BAs-MAKING / GROWTH chamber architecture (s4_vessel architectures: the multi-chamber + canals + locks + funnel lid + web + spin vs PUBLIC cluster tool / cascade reactor / CVD tube / ampoule), NOT a rocket combustion chamber.
It belongs to the TRADE-SECRET catalog (BAs method) - private. A separate ROCKET combustion-chamber pass is in s4b_rocket_chamber.py.
Method: every other idea of the that fits the chamber ( magnetic carrier,  prism split-beam thinning,  heat to power,  coated tree / vein channels,  pulsed feed + magnets,  gas gutters / funnel,  ported mold,  large seed,  templates, Syldrun control) becomes an OPTION with worst / middle / best factors (A), exhaustively searched (2^12 subsets).
FAIRNESS: options flagged public_ok also get applied to the PUBLIC designs (a public operator can use them too), and the verdict is against the STRONGER public benchmark (public design + every public option). Score = good film x throughput / (energy x sqrt(inventory x hazard)) as in step 4."""
import os, sys, json, math, itertools
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s4_vessel as V, s4_growth as GR
CS = ("worst", "mid", "best"); Jf = lambda n: json.load(open(W + "/ck/" + n))
GRO = Jf("growth_results.json"); ENA = Jf("enable_results.json")["A"]
def opts(cs):
    i = CS.index(cs); pr = ENA["prism_laser"][cs]["speedup"]
    thin_share = 0.15; th_prism = 1.0 / ((1 - thin_share) + thin_share / pr)
    sup = GRO["feeding"][cs]["open_chamber"]["intermittent"]["supply_vs_steady"]; nl = GRO["recapture"][cs]["net_loss_factor"]
    # name: (the idea ids, public_ok, (loss, energy, throughput, inventory, hazard, good-film x))
    return {
     "O1 pulsed / intermittent As feed ()": (", #0415", True, (0.9 - 0.05 * i, 1.0, 1.0, sup, (0.92, 0.92, 0.88)[i], 1.0)),
     "O2 As recapture trap + recycle to the source (the gas gutters ; recycle is PUBLIC practice)": ("", True, (nl ** 0.5, 1.0, 1.0, (1.15, 1.15, 1.1)[i], (0.92, 0.9, 0.88)[i], 1.0)),
     "O3 heat to power / heat as light from the exhaust and hot chambers ()": ("", True, (1.0, (0.99, 0.96, 0.92)[i], 1.0, 1.0, 1.0, 1.0)),
     "O4 prism / splitter parallel laser thinning (, #7 prism)": (", #0306", True, (1.0, 1.0, th_prism, 1.0, 1.0, 1.0)),
     "O5 large seed crystal ()": ("", True, (1.0, 0.98, (1.10, 1.25, 1.45)[i], 1.0, 1.0, 1.0)),
     "O6 ported near-net mold ()": (", ", True, (1.0, (0.97, 0.95, 0.93)[i], 1.0, 1.0, 1.0, (1.0, 1.03, 1.05)[i])),
     "O7 magnetic carrier + residue pickup (; the TS-M04 MR fluid)": (", TS-M04", False, ((0.95, 0.9, 0.85)[i], 1.0, 1.0, (0.95, 0.9, 0.85)[i], (0.9, 0.85, 0.8)[i], 1.0)),
     "O8 coated tree / vein channels in the chamber walls (, )": ("", False, (1.0, (0.99, 0.98, 0.97)[i], 1.0, 1.0, 1.0, (1.0, 1.02, 1.03)[i])),
     "O9 magnets steering gas to the one outlet (, #0734)": (", #0734", False, ((0.97, 0.93, 0.9)[i], 1.0, 1.0, 1.0, (0.97, 0.95, 0.92)[i], 1.0)),
     "O10 templates / stencils: grow only where needed ()": ("", False, ((0.95, 0.9, 0.85)[i], 1.0, 1.0, (0.9, 0.85, 0.8)[i], 1.0, 1.0)),
     "O11 pulsed staging heat chain with the canals ( + )": (", ", False, (1.0, (0.97, 0.93, 0.9)[i], 1.0, 1.0, 1.0, 1.0)),
     "O12 Syldrun-controlled stoichiometry and lock timing (Syldrun)": ("Syldrun", False, ((0.9, 0.82, 0.75)[i], 1.0, (1.0, 1.05, 1.1)[i], 1.0, (0.97, 0.94, 0.9)[i], (1.0, 1.02, 1.03)[i])),
    }
def design_score(cs, name, subset, O, rec, t_run, base_loss_base, good_t, d=1000.0, extra_boost=1.0):
    lo, en, th, inv, hz = V.arch_factors(cs, name); gf = 1.0
    for k in subset:
        f = O[k][2]; lo *= f[0]; en *= f[1]; th *= f[2]; inv *= f[3]; hz *= f[4]; gf *= f[5]
    lost = base_loss_base * lo * t_run; good = max(0.0, 1 - lost / d) * (0.9 if "ampoule" in name else 1.0)
    if name.startswith("the"): good *= good_t
    good = min(1.0, good * gf)
    return dict(score=good * th / (en * math.sqrt(inv * hz)), good=good, th=th, en=en, inv=inv, hz=hz, lo=lo)
def best_subset(cs, name, allowed, O, ctx):
    best = None; keys = list(allowed)
    for m in range(1 << len(keys)):
        sub = [k for j, k in enumerate(keys) if m >> j & 1]; r = design_score(cs, name, sub, O, *ctx)
        if best is None or r["score"] > best[0]["score"] + 1e-12: best = (r, sub)
    return best
def main:
    rec = GR.search; out = {}
    for cs in CS:
        O = opts(cs); rc = GR.recapture[cs]; t_run = rc["run_time_h"] * 3600; blb = GR.loss_nm_s(1250.0, dict(worst=1.0, mid=0.3, best=0.1)[cs])
        cn = V.canals[cs]; good_t = cn["staged_transfer"][cn["best_N"]]["good_after_transfer"]; ctx = (rec, t_run, blb, good_t)
        pub_names = [n for n in V.ARCH if V.ARCH[n][0]]; his_names = [n for n in V.ARCH if not V.ARCH[n][0]]
        all_keys = list(O); pub_keys = [k for k in all_keys if O[k][1]]
        rows = {}
        for n in pub_names:
            r0 = design_score(cs, n, [], O, *ctx); r, s = best_subset(cs, n, pub_keys, O, ctx); rows[n] = dict(plain=r0, with_public_options=r, subset=s)
        for n in his_names:
            r0 = design_score(cs, n, [], O, *ctx); rp, sp = best_subset(cs, n, pub_keys, O, ctx); ra, sa = best_subset(cs, n, all_keys, O, ctx); rows[n] = dict(plain=r0, with_public_options=rp, subset_public_only=sp, with_all_options=ra, subset=sa)
        bp0 = max(pub_names, key=lambda n: rows[n]["plain"]["score"]); bp = max(pub_names, key=lambda n: rows[n]["with_public_options"]["score"])
        bh0 = max(his_names, key=lambda n: rows[n]["plain"]["score"]); bh = max(his_names, key=lambda n: rows[n]["with_all_options"]["score"]); bhp = max(his_names, key=lambda n: rows[n]["with_public_options"]["score"])
        sp0 = rows[bp0]["plain"]["score"]; spp = rows[bp]["with_public_options"]["score"]; sh0 = rows[bh0]["plain"]["score"]; sh = rows[bh]["with_all_options"]["score"]
        # ablation of each option on the best the set
        abl = {}
        base = rows[bh]["with_all_options"]["score"]
        for k in rows[bh]["subset"]:
            sub = [x for x in rows[bh]["subset"] if x != k]; abl[k] = design_score(cs, bh, sub, O, *ctx)["score"] / base - 1
        # what extra uniform improvement of the energy factor would tie in this case
        need = max(0.0, spp / sh - 1)
        verdict = "BEATS" if sh > spp * 1.03 else ("TIES (within 3%)" if sh >= spp * 0.97 else "TRAILS")
        out[cs] = dict(rows=rows, best_public_step4=bp0, best_public_step4_score=sp0, best_public_with_public_options=bp, best_public_with_public_options_score=spp, best_his_step4=bh0, best_his_step4_score=sh0,
                       best_his_with_public_options=bhp, best_his_with_public_options_score=rows[bhp]["with_public_options"]["score"], best_his_all=bh, best_his_all_score=sh, his_over_public_step4=sh0 / sp0, his_all_over_public_step4=sh / sp0, his_all_over_public_with_options=sh / spp,
                       verdict_vs_stronger_public=verdict, verdict_vs_step4_public=("BEATS" if sh > sp0 * 1.03 else ("TIES (within 3%)" if sh >= sp0 * 0.97 else "TRAILS")), ablation_drop_pct={k: 100 * v for k, v in abl.items}, extra_score_needed_to_tie_pct=100 * need, options={k: dict(ids=v[0], public_ok=v[1], factors=dict(zip(("loss", "energy", "throughput", "inventory", "hazard", "good_film"), [round(x, 4) for x in v[2]]))) for k, v in O.items})
    out["note"] = ["BAs growth / making chamber = TRADE-SECRET catalog (private). Public designs and public practice are marked PUBLIC; the claim is the combination (liquid canal, staged gradient, funnel-to-one-spot, web layout, magnets, the pulsed / centripetal flows, the prism thinning) not any public element.",
                   "Option factors are assumptions (A) anchored where possible to step-4 results (supply_vs_steady from the feeding sim, net_loss_factor from the recapture sim, prism speed-up from s4_enable); worst / middle / best",
                   "Score is a ranking pointer, not a yield prediction. Real gaps: lock leak per transfer, thermal-shock limit, sticking of arsenic on walls, cost / footprint (not in the score)."]
    json.dump(out, open(W + "/ck/chamber_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/chamber_results.json", 0o600); return out
if __name__ == "__main__":
    o = main
    for cs in CS:
        x = o[cs]; print(cs, "pub4 %.2f(%s) pub+opt %.2f(%s) | his4 %.2f the+pub %.2f the+all %.2f(%s) | x/pub4 %.2f x/pub+opt %.2f -> %s ; needs %.1f%%" % (x["best_public_step4_score"], x["best_public_step4"][:18], x["best_public_with_public_options_score"], x["best_public_with_public_options"][:18], x["best_his_step4_score"], x["best_his_with_public_options_score"], x["best_his_all_score"], x["best_his_all"][:30], x["his_all_over_public_step4"], x["his_all_over_public_with_options"], x["verdict_vs_stronger_public"], x["extra_score_needed_to_tie_pct"]))
        print("   subset:", [k[:3] for k in x["rows"][x["best_his_all"]]["subset"]], "ablation:", {k[:3]: round(v, 1) for k, v in x["ablation_drop_pct"].items})
