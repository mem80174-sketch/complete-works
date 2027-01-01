#!/usr/bin/env python3
"""STEP 4 VEHICLE-SHAPE track: whole-vehicle shapes for re-entry heating. project  (new vehicle design: larger-area top, reverse cone / bullet, fins that spread heat and catch, diamond / double-cone, fins that extend in flight or space,
angled vents),  (umbrella-shaped deployable heat shield / aerobrake),  (egg shapes: use every egg). Worst / middle / best on everything; first-order pointers, not proof. (A) = assumed.
PUBLIC physics (free information, not the claim): Sutton-Graves stagnation heating q ~ sqrt(rho / Rn) v^3 (blunt bodies lower the peak heat flux, sharp points concentrate it); Allen-Eggers ballistic entry (peak flux ~ sqrt(beta / Rn), beta = m / (Cd A));
Newtonian hypersonic drag; radiative equilibrium wall temperature; radiating-fin conduction; film / transpiration / suction / opposing-jet cooling; deployable decelerators (NASA ADEPT umbrella, HIAD inflatable); Starship's existing flaps and catch pins;
egg shape: Hugelschaffer ovoid y = +-(B/2) sqrt((L^2 - 4x^2) / (L^2 + 8wx + 4w^2)) (Narushin et al. 2021 use it for hen eggs, w/L about 0.02-0.25, shape index B/L about 0.70-0.78; wider across birds, about 0.6-1.0).
The pyriform (pear-shaped) term of the universal formula is NOT implemented (only reached through low shape index and large w): flagged.
The specific combinations (umbrella + the channels + BAs + suction + vents + prisms + heat to power + fins) stay on record. Earliest earlier related words: Starship power pack #0080, TPS on Starship #0647, heat shield , rocket engines ."""
import os, sys, json, math, itertools, time
import numpy as np
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
CS = ("worst", "mid", "best"); SIG = 5.670e-8
# ---- baseline vehicle (PUBLIC-style numbers, assumed): belly-first broadside entry of a stainless cylinder, 9 m x 50 m, entry mass 150 t
V_REF = math.pi / 4 * 9.0 ** 2 * 50.0; M_REF = 1.5e5; A_REF = 300.0; CD_REF = 1.3; R_REF = 4.5
BETA_REF = M_REF / (CD_REF * A_REF)
Q_PEAK = dict(worst=1.2e6, mid=0.8e6, best=0.5e6)          # same as the tile model
T_BASE = dict(worst=None, mid=1767.0, best=None)           # tile model surface peak (mid) used to calibrate the transient factor
T_LIM = 1920.0                                             # tile surface limit K (A)
NEXP = dict(worst=0.35, mid=0.5, best=0.5)                 # Sutton-Graves exponent in practice: 0.5; worst assumes real-gas / 3-D effects weaken the benefit of blunting
def f_t(cs, eps=0.85):                                       # transient factor so the baseline surface peak matches the tile model in each case
    tile = json.load(open(W + "/ck/rocket_results.json"))["heatshield"][cs]["baseline"]["surface_peak_K"]
    return (tile ** 4 * eps * SIG) / Q_PEAK[cs]
# ---------------- egg profile
def egg_profile(SI, wL, n=2001):
    L = 1.0; B = SI * L; w = wL * L; x = np.linspace(-L / 2, L / 2, n)
    y = B / 2 * np.sqrt(np.maximum(L * L - 4 * x * x, 0.0) / (L * L + 8 * w * x + 4 * w * w)); return x, y, L, B, w
def egg_geom(SI, wL, orient):
    x, y, L, B, w = egg_profile(SI, wL); vol = math.pi * np.trapezoid(y * y, x); k = (V_REF / vol) ** (1 / 3); L *= k; B *= k; x = x * k; y = y * k
    R_blunt = B * B * L / (2 * (L - 2 * w * k) ** 2); R_point = B * B * L / (2 * (L + 2 * w * k) ** 2)   # radius of curvature at the two poles (w scaled)
    # the pointed pole is +x; blunt is -x
    def cd_front(fwd):
        if fwd == "point": xs, ys = x[::-1], y[::-1]
        else: xs, ys = x, y
        im = int(np.argmax(ys)); ds = np.gradient(ys[:im + 1], xs[:im + 1] if False else np.arange(im + 1)); idx = np.arange(im + 1)
        dy = np.diff(ys[:im + 1]); dx = np.abs(np.diff(xs[:im + 1])); sin2 = dy ** 2 / (dy ** 2 + dx ** 2 + 1e-30); ym = 0.5 * (ys[:im + 1][1:] + ys[:im + 1][:-1])
        return float(16 / (2 * ys.max) ** 2 * np.sum(sin2 * ym * dy))
    Bm = float(2 * y.max)
    if orient == "blunt end forward": return dict(R_tip=R_blunt, R_body=Bm / 2, A=math.pi * (Bm / 2) ** 2, Cd=cd_front("blunt"), L=L, B=Bm)
    if orient == "pointed end forward": return dict(R_tip=R_point, R_body=Bm / 2, A=math.pi * (Bm / 2) ** 2, Cd=cd_front("point"), L=L, B=Bm)
    a, b = L / 2, Bm / 2; R1 = a * a / b; R2 = b; Rb = 2 * R1 * R2 / (R1 + R2)               # broadside (belly first): principal radii of the side
    return dict(R_tip=Rb, R_body=Rb, A=math.pi * a * b, Cd=1.1, L=L, B=Bm)
SIS = [0.60, 0.70, 0.75, 0.84, 1.00]; WLS = [0.0, 0.05, 0.10, 0.15, 0.25]; ORI = ["blunt end forward", "pointed end forward", "broadside (belly first)"]
BODIES = {"baseline: stainless cylinder, belly first (Starship-like)": dict(R_tip=R_REF, R_body=R_REF, A=A_REF, Cd=CD_REF, mass_pct=0.0, family="baseline", tipsharp=False),
          "larger-area blunter upper section / nose ()": dict(R_tip=9.0, R_body=9.0, A=390.0, Cd=1.4, mass_pct=2.0, family="blunt-top"),
          "reverse cone / bullet, wide blunt face ()": dict(R_tip=3.0, R_body=5.0, A=113.0, Cd=1.1, mass_pct=1.0, family="bullet"),
          "diamond / double cone, sharp tips ()": dict(R_tip=0.15, R_body=5.0, A=95.0, Cd=0.5, mass_pct=1.5, family="diamond"),
          "diamond / double cone, blunted tip r = 0.6 m ()": dict(R_tip=0.6, R_body=5.0, A=95.0, Cd=0.6, mass_pct=1.5, family="diamond-blunted"),
          "double cone, points both ends, sharp ()": dict(R_tip=0.10, R_body=4.0, A=64.0, Cd=0.45, mass_pct=1.0, family="double-cone")}
for si in SIS:
    for wl in WLS:
        for o in ORI:
            g = egg_geom(si, wl, o); BODIES[f"egg SI {si:.2f}, w/L {wl:.2f}, {o} ()"] = dict(R_tip=g["R_tip"], R_body=g["R_body"], A=g["A"], Cd=g["Cd"], mass_pct=0.5, family="egg", SI=si, wL=wl, orient=o, L=g["L"], B=g["B"])
FINS = ["no fins", "fixed rear fins, tile-covered, catch pins kept (PUBLIC flaps / pins;  spreaders)", "fins that extend after entry / in space ()"]
UMB = ["no umbrella", "umbrella canopy 2x the body diameter ()", "umbrella canopy 3x the body diameter ()"]
VENTS = ["no vents", "transpiration through the nose (PUBLIC)", "aft-facing shallow film vents, 25 deg (PUBLIC; the angled vents)", "45 deg angled vents ()", "normal (90 deg) ejection (PUBLIC, worst direction)", "forward-facing opposing jet at the nose (PUBLIC concept; the vents)", "boundary-layer suction (the suction)"]
MATS = ["tile as today", "high-emissivity coating 0.95", "BAs / graphite spreading layer behind the tile", "the channels (tree / vein) coolant plate + BAs layer + coating"]
CASE = dict(worst=dict(vent=dict(zip(VENTS, (1.0, 0.85, 0.90, 0.93, 0.98, 0.90, 0.95))), cost=dict(zip(VENTS, (0, .010, .006, .007, .012, .015, .008))), rel=dict(fins=1.0, ext=0.97, umb=0.95), lat=0.90, eta_p=0.03, prism=0.0003, ext_gain=1.5, aft_soak_MW=20.0, shadow=0.35, ke_mass=dict(worst=1)),
            mid=dict(vent=dict(zip(VENTS, (1.0, 0.70, 0.80, 0.85, 0.96, 0.60, 0.80))), cost=dict(zip(VENTS, (0, .008, .004, .005, .010, .012, .006))), rel=dict(fins=1.0, ext=0.99, umb=0.98), lat=0.75, eta_p=0.06, prism=0.003, ext_gain=2.0, aft_soak_MW=10.0, shadow=0.25),
            best=dict(vent=dict(zip(VENTS, (1.0, 0.55, 0.65, 0.75, 0.94, 0.45, 0.60))), cost=dict(zip(VENTS, (0, .006, .003, .004, .008, .010, .005))), rel=dict(fins=1.0, ext=0.998, umb=0.995), lat=0.60, eta_p=0.10, prism=0.01, ext_gain=3.0, aft_soak_MW=5.0, shadow=0.15))
def evaluate(cs, bn, fn, un, vn, mn, htp, prism, ft):
    B = BODIES[bn]; C = CASE[cs]; n = NEXP[cs]; mass_pct = B["mass_pct"]; rel = 1.0
    eps = 0.95 if mn in (MATS[1], MATS[3]) else 0.85; A = B["A"]; Cd = B["Cd"]; Rt = B["R_tip"]; Rb = B["R_body"]; ar = 1.0 + (0.15 if B["family"] in ("diamond", "diamond-blunted", "double-cone") else 0.0)
    if un != UMB[0]:
        mult = 2.0 if un == UMB[1] else 3.0; Dbody = 2 * math.sqrt(A / math.pi) if B["family"] != "baseline" else 9.0
        Du = mult * Dbody; Au = math.pi * Du * Du / 4; Rt = max(Rt, 0.7 * Du); Rb = max(Rb, 0.7 * Du); A = Au; Cd = 1.4; ar *= Au / B["A"] if Au / B["A"] < 4 else 4; mass_pct += 3.0 * Au * 1.0 / M_REF * 100 * 2.0; rel *= C["rel"]["umb"]
    beta = M_REF * (1 + mass_pct / 100) / (Cd * A)
    base_q = Q_PEAK[cs]
    def qloc(R): return base_q * math.sqrt(beta / BETA_REF) * (R_REF / R) ** n
    vf = C["vent"][vn]; q_tip = qloc(Rt) * vf; q_body = qloc(Rb) * vf
    if vn == VENTS[5] and True: q_body *= 1.0
    lat = C["lat"] if mn in (MATS[2], MATS[3]) else 1.0
    q_tip *= lat if Rt < 1.5 else (1 + (lat - 1) * 0.3)
    mass_pct += {"tile as today": 0, MATS[1]: 0.1, MATS[2]: 0.5, MATS[3]: 2.0}[mn] + (0.4 if vn != VENTS[0] else 0.0)
    ftr = f_t(cs, eps); eta = 0.0
    if htp and mn == MATS[3]: eta = C["eta_p"]
    if prism: eta += C["prism"]
    q_tip *= (1 - eta); q_body *= (1 - eta)
    # fins: pumped-channel radiators only when the channels are used; otherwise conduction-limited (small)
    Tb0 = (ftr * q_body / (eps * SIG)) ** 0.25
    fin_relief = 0.0; fin_LE_T = 0.0
    if fn != FINS[0]:
        L_f = 3.0 * (C["ext_gain"] if fn == FINS[2] else 1.0); wd = 8.0; nf = 2; area = nf * wd * L_f * 2
        pumped = mn == MATS[3]; Tf = 0.8 * Tb0 if pumped else 0.0
        if pumped: Qf = area * (eps * SIG * Tf ** 4 - ftr * q_body * C["shadow"]) * 0.5
        else:
            k = 25.0 if mn in (MATS[0], MATS[1]) else 400.0; t = 0.05; hr = 4 * eps * SIG * (0.6 * Tb0) ** 3; m = math.sqrt(2 * hr / (k * t)); Qf = nf * wd * math.sqrt(2 * hr * k * t) * (Tb0 - 300) * math.tanh(m * L_f) * 0.6
        Qin = ftr * q_body * A * 1.0 if A > 0 else 1.0; fin_relief = max(0.0, min(0.25, Qf / max(Qin, 1.0)))
        rle = 0.25; fin_LE_T = (ftr * q_body * C["shadow"] * math.sqrt(max(Rb, 0.1) / rle) / (eps * SIG)) ** 0.25
        mass_pct += (area * 40.0 / M_REF * 100) * (1.4 if fn == FINS[2] else 1.0); rel *= C["rel"]["ext"] if fn == FINS[2] else 1.0
    Tbody = (ftr * q_body * (1 - fin_relief) / (eps * SIG * ar)) ** 0.25; Ttip = (ftr * q_tip / (eps * SIG)) ** 0.25
    Tmax = max(Tbody, Ttip, fin_LE_T if fn != FINS[0] else 0.0)
    lim = T_LIM + (60.0 if eps > 0.9 else 0.0)
    margin = lim - Tmax; cost = C["cost"][vn]
    score = max(margin, 0.0) / (1 + mass_pct / 10.0) * rel * (1 - 5 * cost)
    return dict(score=score, margin_K=margin, Tmax_K=Tmax, T_tip_K=Ttip, T_body_K=Tbody, T_fin_LE_K=fin_LE_T, q_tip_MW_m2=q_tip / 1e6, q_body_MW_m2=q_body / 1e6, beta=beta, Cd=Cd, area_m2=A, mass_pct=mass_pct, reliability=rel, vent_propellant_share=cost, fin_relief=fin_relief, heat_load_rel=q_tip / qloc(R_REF) if False else q_tip / Q_PEAK[cs])
def vent_direction:
    out = {}
    for cs in CS:
        wid = dict(worst=25.0, mid=35.0, best=45.0)[cs]; eta_max = dict(worst=0.15, mid=0.30, best=0.45)[cs]; cf = dict(worst=0.10, mid=0.40, best=0.55)[cs]
        rows = {}
        for a in (0, 15, 25, 35, 45, 60, 90, 135, 180):
            if a <= 90: e = eta_max * math.exp(-((a - 25.0) / wid) ** 2); where = "wall film along the surface (attached film)"
            else: e = cf * (1 - (a - 90.0) / 180.0 * 0.0); where = "nose only: opposing jet pushes the shock out (PUBLIC research concept)"
            rows[f"{a} deg"] = dict(heat_flux_reduction=e, where=where)
        best = max(rows, key=lambda k: rows[k]["heat_flux_reduction"]); out[cs] = dict(rows=rows, best=best, note="angle measured from the surface tangent pointing aft (0) to normal (90) to forward-facing (180); shallow downstream angles keep the film attached; normal ejection lifts off the wall; forward jets work only at the nose and cost propellant (A)")
    return out
def egg_sweep:
    out = {}
    for cs in CS:
        rows = {}
        for si in SIS:
            for wl in WLS:
                for o in ORI:
                    bn = f"egg SI {si:.2f}, w/L {wl:.2f}, {o} ()"; r = evaluate(cs, bn, FINS[0], UMB[0], VENTS[0], MATS[0], 0, 0, 0); rows[bn] = dict(r, SI=si, wL=wl, orient=o)
        base = evaluate(cs, list(BODIES)[0], FINS[0], UMB[0], VENTS[0], MATS[0], 0, 0, 0)
        by_o = {o: sorted([v for v in rows.values if v["orient"] == o], key=lambda v: v["Tmax_K"])[0] for o in ORI}
        out[cs] = dict(rows=rows, baseline=base, best_by_orientation=by_o, n=len(rows), feasible=sum(1 for v in rows.values if v["margin_K"] > 0), better_than_baseline=sum(1 for v in rows.values if v["Tmax_K"] < base["Tmax_K"]))
    return out
def fin_engine:
    out = {}
    for cs in CS:
        C = CASE[cs]; rows = {}
        for fn in FINS[1:]:
            for mn in (MATS[0], MATS[2], MATS[3]):
                r = evaluate(cs, list(BODIES)[0], fn, UMB[0], VENTS[0], mn, 0, 0, 0); rows[f"{fn[:30]} | {mn[:32]}"] = dict(fin_relief_pct=100 * r["fin_relief"], T_fin_LE_K=r["T_fin_LE_K"], mass_pct=r["mass_pct"])
        out[cs] = dict(rows=rows, aft_heat_soak_MW=C["aft_soak_MW"], note="fins as plain conductors carry almost nothing at these temperatures (radiating-fin limit); with the pumped channels a fin is a radiator that also pulls heat out of the aft / engine section; fin leading edges concentrate heat (about 1/sqrt(radius)), so fins sit in the shadow or use a blunt edge")
    return out
def exhaustive:
    out = {}; t0 = time.time
    for cs in CS:
        rows = []; n = 0
        for bn, fn, un, vn, mn, htp, pr in itertools.product(BODIES, FINS, UMB, VENTS, MATS, (0, 1), (0, 1)):
            r = evaluate(cs, bn, fn, un, vn, mn, htp, pr, 0); n += 1; rows.append((r["score"], r["Tmax_K"], r["margin_K"], bn, fn, un, vn, mn, htp, pr, r["mass_pct"]))
        rows.sort(key=lambda x: -x[0]); base = next(r for r in rows if r[3] == list(BODIES)[0] and r[4] == FINS[0] and r[5] == UMB[0] and r[6] == VENTS[0] and r[7] == MATS[0] and r[8] == 0 and r[9] == 0)
        d = lambda r: dict(score=r[0], Tmax_K=r[1], margin_K=r[2], body=r[3], fins=r[4], umbrella=r[5], vents=r[6], materials=r[7], heat_to_power=bool(r[8]), prisms=bool(r[9]), mass_pct=r[10])
        fam = {}
        for r in rows:
            f = BODIES[r[3]]["family"]; fam.setdefault(f, []).append(r)
        fams = {f: dict(configs=len(v), best=d(v[0]), mean_score=sum(x[0] for x in v) / len(v), feasible=sum(1 for x in v if x[2] > 0)) for f, v in fam.items}
        opts = {}
        for name, ix, vals in (("fins", 4, FINS), ("umbrella", 5, UMB), ("vents", 6, VENTS), ("materials", 7, MATS)):
            for v in vals:
                sub = [r[0] for r in rows if r[ix] == v]; opts[f"{name}: {v}"] = dict(configs=len(sub), best=max(sub), mean=sum(sub) / len(sub), feasible=sum(1 for r in rows if r[ix] == v and r[2] > 0), best_over_baseline=max(sub) / max(base[0], 1e-9))
        for nm, ix in (("heat to power", 8), ("prisms", 9)):
            for v in (0, 1):
                sub = [r[0] for r in rows if r[ix] == v]; opts[f"{nm} = {v}"] = dict(configs=len(sub), best=max(sub), mean=sum(sub) / len(sub), feasible=sum(1 for r in rows if r[ix] == v and r[2] > 0), best_over_baseline=max(sub) / max(base[0], 1e-9))
        top100 = rows[:100]; cnt = {}
        for r in top100:
            for k in (r[4], r[5], r[6], r[7], BODIES[r[3]]["family"]): cnt[k] = cnt.get(k, 0) + 1
        out[cs] = dict(configs=n, feasible=sum(1 for r in rows if r[2] > 0), beat_baseline=sum(1 for r in rows if r[0] > base[0]), baseline=d(base), best=d(rows[0]), top10=[d(r) for r in rows[:10]], worst_feasible=[d(r) for r in [x for x in rows if x[2] > 0][-5:]], families=fams, options=opts, top100_counts=cnt, bodies_in_top100=len({r[3] for r in top100}))
    tot = sum(v["configs"] for v in out.values)
    return dict(total_configs_tested=tot, per_case=out, bodies=len(BODIES), axes=dict(fins=FINS, umbrella=UMB, vents=VENTS, materials=MATS), wall_s=time.time - t0)
def public_notes:
    return ["PUBLIC: blunt bodies lower the peak stagnation heat flux (Sutton-Graves, about 1/sqrt(nose radius)) and sharp points concentrate it; a sharp tip needs a blunted or ablative cap",
            "PUBLIC: a lower ballistic coefficient (more drag per mass) decelerates higher up and lowers the peak flux (Allen-Eggers); umbrella / inflatable decelerators (NASA ADEPT, HIAD) do exactly this",
            "PUBLIC: deployable radiators and extendable fins are used on spacecraft; Starship already has flaps and (on the tower) catch pins; film, transpiration, suction and opposing-jet cooling are published concepts",
            "PUBLIC: egg shapes are spheres, ellipsoids, ovoids and pyriform forms (Hugelschaffer / Narushin); egg strength comes from curvature, which is not the reentry question here",
            "the: the combinations (umbrella + tree / vein channels + BAs + suction + angled vents + prisms + heat to power + egg or bullet bodies + extendable fins) and the wording stay the"]
def main:
    o = dict(public=public_notes, vent_direction=vent_direction, egg_sweep=egg_sweep, fin_engine=fin_engine, exhaustive=exhaustive, calib={cs: dict(f_t=f_t(cs), q_peak=Q_PEAK[cs], T_base=1767.0, beta_ref=BETA_REF, exponent=NEXP[cs]) for cs in CS})
    o["carry_forward"] = [dict(item="Real Starship re-entry trajectory, heating map and tile limits (not published here)", why="a single triangular heating pulse, Sutton-Graves scaling and a calibrated transient factor stand in for the real trajectory", test_later="trajectory + CFD for each shape; arc-jet tests"),
                          dict(item="Egg pyriform term and real egg strength under aerodynamic load", why="only the Hugelschaffer ovoid is implemented; no structural or stability analysis", test_later="CFD of the egg family including angle of attack and stability"),
                          dict(item="Sharp-tip and fin leading-edge survival", why="a 1/sqrt(radius) heating rule gives infeasible tips; real caps (ablative or UHTC) not modelled", test_later="arc-jet coupons of blunted tips and fin edges"),
                          dict(item="Umbrella / canopy material, deployment and opening shock", why="canopy areal mass, reliability and temperature limit are assumed; NASA ADEPT and HIAD give public precedents only", test_later="deployment tests and arc-jet tests of the canopy"),
                          dict(item="Vent direction effectiveness, suction and opposing-jet performance", why="effectiveness curves are assumed from published trends; real flow is 3-D and unsteady", test_later="wind-tunnel / CFD with blowing and suction"),
                          dict(item="Export control (ITAR / EAR) for re-entry vehicle shapes and thermal protection", why="same as the engine track", test_later="lawyer / export-control review")]
    json.dump(o, open(W + "/ck/vehicle_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/vehicle_results.json", 0o600); return o
if __name__ == "__main__":
    o = main; e = o["exhaustive"]; print("bodies", e["bodies"], "configs", e["total_configs_tested"], "wall", round(e["wall_s"]))
    for cs in CS:
        c = e["per_case"][cs]; print(cs, c["configs"], "feasible", c["feasible"], "beat base", c["beat_baseline"], "baseline", round(c["baseline"]["Tmax_K"]), round(c["baseline"]["margin_K"]), "best", c["best"]["body"][:45], "|", c["best"]["fins"][:12], "|", c["best"]["umbrella"][:14], "|", c["best"]["vents"][:20], "|", c["best"]["materials"][:14], c["best"]["Tmax_K"], c["best"]["score"])
        for f, v in c["families"].items: print("   ", f, v["configs"], v["feasible"], round(v["best"]["Tmax_K"]), round(v["best"]["score"], 1))
        s = o["egg_sweep"][cs]; print("   egg", s["n"], "feasible", s["feasible"], "better", s["better_than_baseline"], {k: (round(v["Tmax_K"]), v["SI"], v["wL"]) for k, v in s["best_by_orientation"].items})
