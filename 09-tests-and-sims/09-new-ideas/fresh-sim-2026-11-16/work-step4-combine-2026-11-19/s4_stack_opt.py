#!/usr/bin/env python3
"""STEP 4 improvement loop on the FULL stacked set (project  / : everything in, improve, then check). Takes every optional add-on found in step 4 (the prism / optical data, radiative control, heat store, coated channels, heat conversion, plus the ones added in the inclusion pass: pump-free thermosiphon, ultrasound
streaming, ion-wind, hydrogen store for wasted recovery) as an on / off knob for each of the 16 inventions and worst / middle / best, with COSTS and OVERLAPS, and finds the best subset by ascent (one-flip and two-flip rounds until a round gains under 0.5% twice) and checks it against all 32768 subsets (exhaustive).
Savings multiply on the running outside energy (as in the ladder). Local numerics only; (A) = assumption."""
import os, sys, json, itertools
W = os.path.dirname(os.path.abspath(__file__)); CS = ("worst", "mid", "best")
J = lambda n: json.load(open(W + "/ck/" + n))
FL = J("flow_results.json")["E5_net_balance"]; EN = J("enable_results.json")["C"]; HL = J("heatlight_results.json")["C"]; CH = J("channels_results.json")["all_inventions"]; IS = J("incl_sims.json"); VS = J("vessel_results.json"); PU = J("pulse_results.json")["inventions"]
KN = ["optical_data", "radiative_control", "heat_store", "coated_channels", "heat_conversion", "thermosiphon", "ultrasound", "ion_wind", "hydrogen_store", "pulsed_data", "pulsed_power", "pulsed_laser_magnet", "pulsed_flow", "heat_driven_cooling", "conduit_fluid", "staged_levels"]
NK = len(KN)
SPACE = ("PPA-5 Sunreach orbital",)           # no gravity for a thermosiphon
def savings(dn, cs):
    f, e, h, c = FL[dn][cs], EN[dn][cs], HL[dn][cs], CH[dn][cs]; p = c["pump_share"]; wst = h["waste_share"]
    base = dict(optical_data=e["saving_optical_data"], radiative_control=e["saving_radiative_control"], heat_store=e["saving_heat_store"], heat_conversion=h["incremental"])
    r_ch = c["pump_saving"]; r_ts = 0.0 if dn in SPACE else dict(worst=0.10, mid=0.25, best=0.50)[cs] * min(1.0, IS["gravity"][cs]["passive_heat_W"] / 1e3 + 0.5)   # share of pumping a passive loop can carry (A)
    enh = IS["sound"][cs]["acoustic_streaming_nu_gain"]; r_us = 1 - enh ** -0.5; cost_us = IS["sound"][cs]["acoustic_power_cost_share_of_heat"] * wst   # lower flow needed for same dT (flow ~ Nu^-0.5, A)
    ion = IS["superfluid_ion"][cs]; r_ion = 1 - ion["ion_wind_nu_gain"] ** -0.5; cost_ion = ion["ion_wind_power_cost_share"] * wst
    h2 = IS["superfluid_ion"][cs]["hydrogen_round_trip"] * f["recovered_wasted"]
    pu = PU[dn][cs]; base.update(pulsed_data=pu["pulsed_data"], pulsed_power=pu["pulsed_power"], pulsed_laser_magnet=pu["pulsed_laser_magnet"], heat_driven_cooling=pu["heat_driven_cooling"])
    sp = VS["staged_paths"]; k_ = {a: b for a, b in zip(("cooling", "power", "data"), list(sp))}; base["staged_levels"] = 0.85 * (0.05 * sp[k_["cooling"]][cs]["saving_vs_one_stage"] + 0.08 * sp[k_["power"]][cs]["saving_vs_one_stage"] + 0.05 * sp[k_["data"]][cs]["saving_vs_one_stage"])   # canal-and-lock staging (): share of energy lost in conversion / exergy / buffer steps x saving, 15% haircut for overlap with pulsed power (A)
    return dict(base=base, pump=dict(share=p, coated_channels=r_ch, thermosiphon=r_ts, ultrasound=r_us, ion_wind=r_ion, pulsed_flow=pu["pulsed_flow_pump_change"], conduit_fluid=pu["conduit_fluid_pump_change"]), costs=dict(ultrasound=cost_us, ion_wind=cost_ion), hydrogen=h2)
def factor(sv, on):
    """multiplier on outside energy for the chosen set"""
    k = dict(zip(KN, on)); keep = 1.0
    for n in ("optical_data", "radiative_control", "pulsed_data", "pulsed_power", "pulsed_laser_magnet", "staged_levels"):
        if k[n]: keep *= 1 - sv["base"][n]
    st = sv["base"]["heat_store"] if k["heat_store"] else 0.0; cv = sv["base"]["heat_conversion"] if k["heat_conversion"] else 0.0
    if k["heat_store"] and k["heat_conversion"]: cv *= 0.5                       # same waste joules (A: half overlap)
    if k["heat_driven_cooling"]:
        cv *= 0.5; st *= 0.7                                                       # all three draw on the same captured waste heat (A)
        avail = max(0.1, 0.7 - 0.4 * (1 if k["heat_store"] else 0) - 0.5 * (1 if k["heat_conversion"] else 0))   # 0.3 of it is already recovered in the flow model
        keep *= 1 - sv["base"]["heat_driven_cooling"] * avail
    keep *= (1 - st) * (1 - cv)
    rem = 1.0; P = sv["pump"]
    for n in ("coated_channels", "thermosiphon", "ultrasound", "ion_wind", "pulsed_flow", "conduit_fluid"):
        if k[n]: rem *= 1 - P[n] * (0.85 if (n in ("ultrasound", "ion_wind", "pulsed_flow", "conduit_fluid") and P[n] > 0) else 1.0)  # enhancement gains partly overlap channel gains; penalties are not haircut (A)
    keep *= 1 - P["share"] * (1 - rem)
    for n in ("ultrasound", "ion_wind"):
        if k[n]: keep *= 1 + sv["costs"][n]
    if k["hydrogen_store"]: keep *= 1 - sv["hydrogen"] + 0.002                    # 0.2% of load for the electrolyser's own standing loss (A)
    return keep
def cut(dn, cs, on):
    f = FL[dn][cs]; full0 = f["outside_baseline"] * (1 - f["cut_in_outside_energy"]); return 1 - full0 * factor(SV[(dn, cs)], on) / f["outside_baseline"]
SV = {(d, c): savings(d, c) for d in FL for c in CS}
def ascent(dn, cs, start=False):
    on = [start] * NK; hist = [cut(dn, cs, on)]; flat = 0
    while flat < 2:
        best = (hist[-1], None)
        for i in range(NK):
            for j in range(i, NK):                                                  # one-flip and two-flip moves (add-ons overlap, so single flips can stall)
                t = on[:]; t[i] = not t[i]
                if j != i: t[j] = not t[j]
                v = cut(dn, cs, t)
                if v > best[0] + 1e-12: best = (v, t)
        if best[1] is None: break
        on = best[1]; gain = (best[0] - hist[-1]) / max(1e-9, 1 - hist[-1]); hist.append(best[0]); flat = flat + 1 if gain < 0.005 else 0
    return on, hist
def main:
    out = {}; agree = 0; tot = 0
    for dn in FL:
        out[dn] = {}
        for cs in CS:
            on, hist = ascent(dn, cs); on2, hist2 = ascent(dn, cs, True)
            if hist2[-1] > hist[-1] + 1e-12: on, hist = on2, hist2                    # two starts: all off and all on
            allm = max(itertools.product([False, True], repeat=NK), key=lambda t: cut(dn, cs, list(t))); ex = cut(dn, cs, list(allm)); tot += 1; agree += abs(ex - hist[-1]) < 1e-9
            allon = cut(dn, cs, [True] * NK); f0 = FL[dn][cs]["cut_in_outside_energy"]
            out[dn][cs] = dict(chosen=[n for n, o in zip(KN, on) if o], dropped=[n for n, o in zip(KN, on) if not o], rounds=len(hist) - 1, cut_flow_only=f0, cut_best_subset=hist[-1], cut_exhaustive=ex, cut_all_on=allon, gain_vs_all_on=hist[-1] - allon, ascent_equals_exhaustive=abs(ex - hist[-1]) < 1e-9, ladder_cut=CH[dn][cs]["cut_with_channels"],
                               sustainable=dict(self_run=FL[dn][cs]["self_run_fraction"]))
    out["_summary"] = dict(cells=tot, ascent_matches_exhaustive=agree, mean_cut_best={c: sum(out[d][c]["cut_best_subset"] for d in FL) / len(FL) for c in CS}, mean_cut_ladder={c: sum(out[d][c]["ladder_cut"] for d in FL) / len(FL) for c in CS}, mean_cut_all_on={c: sum(out[d][c]["cut_all_on"] for d in FL) / len(FL) for c in CS},
                           knob_use={n: {c: sum(1 for d in FL if n in out[d][c]["chosen"]) for c in CS} for n in KN})
    json.dump(out, open(W + "/ck/stack_opt.json", "w"), indent=1, default=str); os.chmod(W + "/ck/stack_opt.json", 0o600); return out
if __name__ == "__main__":
    o = main; print(json.dumps(o["_summary"], indent=1)); d = "AI-stack combine flagship"; print({c: (o[d][c]["chosen"], round(o[d][c]["cut_best_subset"], 4), round(o[d][c]["ladder_cut"], 4), round(o[d][c]["cut_all_on"], 4)) for c in CS})
