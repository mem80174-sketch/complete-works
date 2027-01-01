#!/usr/bin/env python3
"""STEP 4 cycle-in for the rocket / throat track (, , ): until now each of the ideas was tested ALONE or in a few hand-picked stacks. project: anything left out only for volume must be tested.
This runs EVERY combination of the options below (full product, worst / middle / best), so nothing is skipped for budget. Combinations that score badly stay in the appendix with their scores.
Axes (the ideas marked): channel shape (plain, helix, tree/vein, root/web, coated tree+helix), BAs (none / buried layer / BAs wall), film cooling (PUBLIC), transpiration (none / steady / pulsed (the pulsing)), self-sealing sheets (), swirl / rifled wall,
magnets, thin wall, multi-chamber, higher chamber pressure, suction () and five system add-ons (heat to power, prism light channels, sound / optical / Syldrun monitor lane, AC/DC-pendulum recovery, radiative skirt).
Score = (1 + log10 of the capped wear gain) x sqrt of the capped life x (1 - thrust loss) x (1 + push gain) / sqrt(pump pressure drop) / mass x small add-on factors; infeasible walls score 0. First-order pointers, not proof."""
import os, sys, json, math, itertools, time
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s4_rocket as R
CS = R.CS; M = json.load(open(W + "/ck/mold_results.json"))["seeded"]
CH = list(R.CHAN); BAS = ["none", "BAs 0.2 mm buried layer", "BAs wall (seeded k)"]; FILM = ["no film", "film cooling (PUBLIC)"]; TR = ["no transpiration", "steady transpiration (PUBLIC)", "pulsed transpiration (the pulsing)"]
SH = ["no sheets", "self-sealing sheets (the, Cu 0.1 mm)"]; SW = [0.0, 0.05, 0.10]; MG = ["no magnets", "3 T seeded (the magnets)", "5 T seeded (the magnets)"]; TW = [0.7e-3, 0.5e-3]; MC = [1, 4, 7]; PC = [1.0, 1.2, 1.4]
SU = ["no suction", "boundary-layer suction through a porous throat wall ()"]
ADD = ["heat to power", "prism light channels", "sound / optical / Syldrun monitor lane", "AC/DC pendulum recovery", "radiative skirt"]
GAM = R.GAM
def isp_v(AR):
    M_, pr = R.isentropic(AR); Gm = math.sqrt(GAM) * (2 / (GAM + 1)) ** ((GAM + 1) / (2 * (GAM - 1)))
    return (Gm * math.sqrt(2 * GAM / (GAM - 1) * (1 - pr ** ((GAM - 1) / GAM))) + pr * AR) * R.CST / R.G0
def main:
    out = {}; t0 = time.time; Q = 1.5e5; RG = 8.314; lab = lambda t: t
    for cs in CS:
        i = R.IDX[cs]; c = R.CASEP[cs]; ref = R.wall(cs); T0 = ref["Twg_K"]; m = dict(worst=1.7, mid=2.0, best=2.3)[cs]; dT0 = ref["q_MW_m2"] * 1e6 * 0.7e-3 / 330.0
        kb = M[cs]["best_rate"]["k_W_mK"]; a_streak = dict(worst=0.25, mid=0.20, best=0.15)[cs]; lim = 1000.0 * c["Tlim_scale"]
        fi = dict(worst=0.06, mid=0.10, best=0.15)[cs]; fp = dict(worst=0.8, mid=0.5, best=0.3)[cs]; tr_loss = dict(worst=0.4, mid=0.25, best=0.15)[cs]; pul = dict(worst=0.10, mid=0.25, best=0.40)[cs]
        # sheets: seal wins (copper 0.1 mm) from throat_modules
        TM = R.throat_modules[cs]; seal = TM["3 thin sacrificial / self-sealing sheet layers over breaches, liquid fed through the channel shapes"]["rows"]["copper sheet, 0.10 mm"]["seal_wins"]
        mc_flux = {n: n ** 0.1 for n in MC}; sysr = R.system[cs]; isp0 = isp_v(R.AR_chk); p_share = min(0.05, sysr["heat_to_power_share_of_pump"] * 0.05)
        # cache wall results (hg-dependent axes)
        cache = {}
        for ch, b, f, tr, tw, mc, pc in itertools.product(CH, BAS, FILM, TR, TW, MC, PC):
            kw = 330.0; liner = None
            if b == BAS[1]: liner = dict(t=0.2e-3, k=kb)
            if b == BAS[2]: kw = kb
            blow = 0.0 if tr == TR[0] else 0.005 * (1 - (pul if tr == TR[2] else 0.0))
            w = R.wall(cs, Pc=R.PUB["Pc"] * pc, thick=tw, kw=kw, opt=ch, film=(fi if f == FILM[1] else 0.0), blow_frac=blow, liner=liner, hg_x=mc_flux[mc])
            Rr = (w["Twg_K"] - c["Tcool"]) / (w["q_MW_m2"] * 1e6); cache[(ch, b, f, tr, tw, mc, pc)] = (w, Rr, kw)
        rows = []; n = 0; feas = 0
        mg_par = {MG[0]: 0.0, MG[1]: 10.0 * 9 * 0.2 / (R.PUB["mdot"] / R.AT), MG[2]: 100.0 * 25 * 0.2 / (R.PUB["mdot"] / R.AT)}
        base_score = None
        for (ch, b, f, tr, tw, mc, pc), (w, Rr, kw) in cache.items:
            for sh, S, mg, su, ad in itertools.product(SH, SW, MG, SU, itertools.product((0, 1), repeat=5)):
                n += 1
                qred = 1.0 / (1.0 + 5.0 * mg_par[mg]) if ad[1] == 0 else 1.0 / (1.0 + 5.0 * mg_par[mg])
                su_q = dict(worst=0.95, mid=0.85, best=0.70)[cs] if su == SU[1] else 1.0
                dTg = (w["Twg_K"] - c["Tcool"]) * qred * su_q * (1 - 0.0003 * ad[1])             # prism light channel removes ~0.03% of throat flux
                red = 1.0 / (1.0 + dict(worst=4.0, mid=8.0, best=14.0)[cs] * S); hgu = 1.0 + dict(worst=0.35, mid=0.25, best=0.15)[cs] * S * 5
                Tpk = c["Tcool"] + dTg * hgu * (1 + a_streak * red) / (1 + a_streak)     # the calibrated 900 K baseline already contains today's streaks
                dwell = 1.0 + dict(worst=2.0, mid=5.0, best=10.0)[cs] * S
                okT = Tpk <= lim and not (b != BAS[0] and Tpk > 1200.0)
                if not okT: rows.append((0.0, ch, b, f, tr, sh, S, mg, tw, mc, pc, ad, Tpk, None, None, None, su)); continue
                feas += 1
                wear = math.exp(-Q / RG * (1 / Tpk - 1 / T0)) / dwell
                dTw = (w["q_MW_m2"] * 1e6 * qred * su_q * hgu) * tw / kw; life = (dT0 / dTw) ** m
                loss = (dict(worst=0.5, mid=0.3, best=0.2)[cs] if su == SU[1] else 0.0) + (fp if f == FILM[1] else 0.0) + (0.0 if tr == TR[0] else tr_loss * (1 - (pul if tr == TR[2] else 0.0))) + 100 * dict(worst=0.6, mid=0.4, best=0.25)[cs] * (S ** 2) * 10
                push = 100 * (isp_v(R.AR_chk * pc) / isp0 - 1)
                mass = (1.003 if su == SU[1] else 1.0) * (0.4 + 0.6 / pc) * (1 + 0.03 * (math.sqrt(mc) - 1)) * (1.005 if sh == SH[1] else 1.0) * (1 + (0.0, 0.015, 0.03)[MG.index(mg)])
                sc = (1 + math.log10(min(1 / max(wear, 1e-9), 1000.0))) * math.sqrt(min(life, 10.0)) * max(0.0, 1 - loss / 100) * (1 + push / 100) / math.sqrt(w["dp_mult"]) / mass
                sc *= (1 + 0.01 * ad[0] * p_share * 20) * (1.02 if ad[2] else 1.0) * (1.005 if ad[3] else 1.0) * (1.003 if ad[4] else 1.0) * (1 + 0.05 * (1 - 1 / mc)) * ((1.05 if seal else 0.98) if sh == SH[1] else 1.0)
                rows.append((sc, ch, b, f, tr, sh, S, mg, tw, mc, pc, ad, Tpk, wear, life, loss, su))
        rows.sort(key=lambda r: -r[0]); base = next(r for r in rows if r[1] == CH[0] and r[2] == BAS[0] and r[3] == FILM[0] and r[4] == TR[0] and r[5] == SH[0] and r[6] == 0.0 and r[7] == MG[0] and r[8] == 0.7e-3 and r[9] == 1 and r[10] == 1.0 and r[11] == (0, 0, 0, 0, 0) and r[16] == SU[0])
        def d(r): return dict(score=r[0], channel=r[1], bas=r[2], film=r[3], transp=r[4], sheets=r[5], swirl=r[6], magnets=r[7], suction=r[16], wall_mm=r[8] * 1e3, chambers=r[9], pc_x=r[10], addons=[ADD[k] for k, v in enumerate(r[11]) if v], Twg_peak_K=r[12], wear_x=r[13], life_x=r[14], thrust_loss_pct=r[15])
        # option table: for every option value the best / mean score among configs containing it, its rank, and whether it is in the best config
        opts = {}
        fields = [("channel", 1, CH), ("bas", 2, BAS), ("film", 3, FILM), ("transp", 4, TR), ("sheets", 5, SH), ("swirl", 6, SW), ("magnets", 7, MG), ("wall_mm", 8, TW), ("chambers", 9, MC), ("pc_x", 10, PC), ("suction", 16, SU)]
        for name, ix, vals in fields:
            for v in vals:
                sub = [r[0] for r in rows if r[ix] == v]; opts[f"{name} = {v if not isinstance(v, float) or name != 'wall_mm' else v*1e3}"] = dict(configs=len(sub), best=max(sub), mean=sum(sub) / len(sub), feasible=sum(1 for x in sub if x > 0), in_best=rows[0][ix] == v, best_over_baseline=max(sub) / base[0])
        for k, nm in enumerate(ADD):
            sub = [r[0] for r in rows if r[11][k]]; opts[f"add-on: {nm}"] = dict(configs=len(sub), best=max(sub), mean=sum(sub) / len(sub), feasible=sum(1 for x in sub if x > 0), in_best=bool(rows[0][11][k]), best_over_baseline=max(sub) / base[0])
        beat = sum(1 for r in rows if r[0] > base[0])
        out[cs] = dict(configs=n, feasible=feas, infeasible=n - feas, beat_baseline=beat, baseline_score=base[0], best=d(rows[0]), best_over_baseline=rows[0][0] / base[0], top10=[d(r) for r in rows[:10]], worst_feasible=[d(r) for r in [x for x in rows if x[0] > 0][-5:]], options=opts)
        top100 = rows[:100]
        out[cs]["top100_counts"] = {f"{name} = {v if not (isinstance(v, float) and name == 'wall_mm') else v*1e3}": sum(1 for r in top100 if r[ix] == v) for name, ix, vals in fields for v in vals}
        out[cs]["top100_counts"].update({f"add-on: {nm}": sum(1 for r in top100 if r[11][k]) for k, nm in enumerate(ADD)})
    tot = sum(v["configs"] for v in out.values)
    res = dict(total_configs_tested=tot, per_case=out, axes=dict(channel=CH, bas=BAS, film=FILM, transp=TR, sheets=SH, swirl=SW, magnets=MG, suction=SU, wall=[x * 1e3 for x in TW], chambers=MC, pc=PC, addons=ADD), wall_s=time.time - t0,
               note="every combination of every option was scored (full product): none skipped for volume; scores are first-order pointers, not proof")
    json.dump(res, open(W + "/ck/allcombos_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/allcombos_results.json", 0o600); return res
if __name__ == "__main__":
    r = main; print("configs tested", r["total_configs_tested"], "wall", round(r["wall_s"]))
    for cs in CS:
        o = r["per_case"][cs]; print(cs, o["configs"], "feasible", o["feasible"], "beat baseline", o["beat_baseline"], "best x", round(o["best_over_baseline"], 2), o["best"]["channel"][:25], o["best"]["bas"][:20], o["best"]["film"][:8], o["best"]["transp"][:12], o["best"]["sheets"][:8], o["best"]["swirl"], o["best"]["magnets"][:8], o["best"]["wall_mm"], o["best"]["chambers"], o["best"]["pc_x"], o["best"]["addons"], o["best"]["suction"][:12])
