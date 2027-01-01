#!/usr/bin/env python3
"""STEP-4 SAFE SUMMARY (one line per item, generic labels, middle case, no methods, no secrets; BAs growth method stays private per the 1:49 AM card answer). usage: s4_safe.py <final combine round>"""
import json, sys, os, subprocess
W = os.path.dirname(os.path.abspath(__file__)); R = sys.argv[1] if len(sys.argv) > 1 else "11"; J = lambda p: json.load(open(W + "/" + p))
rows = J(f"combine/ck/combine_f1_r{R}.json")["rows"]; SO = J("ck/stack_opt.json"); VE = J("ck/vessel_results.json"); MO = J("ck/mold_results.json"); GR = J("ck/growth_results.json"); FI = J("ck/fill_results.json")
def fx(r):
    if abs(r - 1) < 0.0049: return "equal to today's best"
    return (f"{r:.2f}x better" if r >= 1 else f"{1/r:.2f}x worse") + " than today's best"
out = []; add = lambda c, t: out.append((c, t))
k = lambda wl, o="speed": rows[f"{wl}|m up to 8 (free)|{o}"]["mid"]
for wl in ("decode-70B-b256-8k", "decode-405B-b256-8k", "decode-MoE671B-b1024-8k", "train-70B"): r = k(wl); add("AI speed", fx(r["x_vs_baseline"] / r["today_x"]))
add("AI energy", fx(1 + k("decode-70B-b256-8k", "energy")["ept_gain_vs_today"])); add("AI energy", fx(1 + rows["train-70B|m up to 2|energy"]["mid"]["ept_gain_vs_today"]))
for dn in [d for d in SO if isinstance(SO[d], dict) and 'mid' in SO[d] and 'cut_best_subset' in SO[d]['mid']]: add("Energy saving", f"{SO[dn]['mid']['cut_best_subset']*100:.0f}% less outside energy with the full stack")
add("Materials", "growth losses cut " + f"{1/max(GR['dosing']['mid']['loss_factor_with_dosing'],1e-9):.0f}x with the best option")
add("Materials", f"gap fills: {100*(FI['recipes']['mid']['candidates'][FI['recipes']['mid']['best_filler']]['k_eff_recipe']/FI['recipes']['mid']['unfilled_k']-1):.1f}% better conductivity")
a = VE["architectures"]["mid"]; add("Design idea", ("best chamber design: " + (f"{a['his_over_public']:.2f}x better" if a['his_over_public'] >= 1 else f"{1/a['his_over_public']:.2f}x worse") + " than the best public design (it wins only in the best case)"))
cn = VE["canals"]["mid"]; add("Design idea", f"gated stages: {100*cn['staged_transfer'][str(cn['best_N'])]['good_after_transfer']:.0f}% of parts survive the cool-down vs {100*cn['staged_transfer']['1']['good_after_transfer']:.0f}% in one step")
rt = MO["routes"]["mid"]; add("Design idea", f"mold with 2 ports: {100*rt['liquid']['block 5 mm']['best']['good']:.0f}% of a 5 mm part fills in {rt['liquid']['block 5 mm']['time_to_fill_h']:.0f} h")
sd = MO["seeded"]["mid"]; add("Design idea", f"large seed: {sd['speedup_30mm_seed_vs_unseeded']:.1f}x faster to a big piece")
RK = J("ck/rocket_results.json"); g1 = RK["goals"]["mid"]["1 hottest part from melting"]; hs = RK["heatshield"]["mid"]
add("Engine (public basics)", f"throat wall: {g1['baseline_margin_K']:.0f} K margin under the limit plain, {g1['his_best_margin_K']:.0f} K with coated channels plus public film cooling")
add("Engine (public basics)", f"re-entry tile: back face {hs['baseline']['backface_peak_K']:.0f} K plain, {hs['BAs / graphite spreading layer (hot-spot fins)']['backface_peak_K']:.0f} K with a spreading layer")
add("Engine (public basics)", "throat wear: it thins and bulges toward the hot gas at the narrowest point; a cooler wall wears much slower")
add("Engine (public basics)", "light-channel cooling is a tiny share of throat heat (about 0.03%); not worth it alone")
VR = J("ck/vehicle_results.json"); SPR = J("ck/spin_results.json"); ACR = J("ck/allcombos_results.json"); EV = VR["exhaustive"]["per_case"]["mid"]; ES = VR["egg_sweep"]["mid"]
add("Vehicle shape (public basics)", f"best of {VR['exhaustive']['total_configs_tested']:,} tested shape / shield / vent combinations: surface peak {EV['best']['Tmax_K']:.0f} K vs {EV['baseline']['Tmax_K']:.0f} K today (umbrella-type shield and nose jet lead)")
add("Vehicle shape (public basics)", f"egg shapes: blunt end forward or belly first beat pointed end forward; {ES['better_than_baseline']} of {ES['n']} plain eggs beat the baseline")
add("Engine spin", "spin helps per flight on ascent more than on landing in the middle and best cases; not in the worst case; nozzle-only spin is the cheapest")
add("Engine and throat combinations", f"{ACR['total_configs_tested']:,} option combinations tested; the best beats the plain baseline by about {ACR['per_case']['mid']['best_over_baseline']:.0f}x on the score (a pointer, not a prediction)")
SHR = J("ck/shed_results.json"); sh = SHR["per_app"]["heat shield"]["mid"]["sweet_spot"]
add("Shed jacket", f"disposable jacket on the heat shield: sweet spot about ${sh['cost_per_flight']:,.0f} per flight and {sh['weight_kg']:,.0f} kg for effectiveness {sh['effectiveness']:.2f}; not useful on the throat")
CTR = J("ck/counter_results.json"); cm = CTR["per_loc"]["throat"]["mid"]["compare"]["open-loop pulses"]; hm = CTR["per_loc"]["heat shield"]["mid"]["compare"]["controlled bursts"]
add("Counter agents and pulsed injection", f"{CTR['total_configs']:,} combinations tested; pulsing the same amount of agent beats continuous injection in only about {cm['better_hole']/cm['n']*100:.0f}% of throat combinations, but sensor-triggered bursts aimed at hot spots beat it in about {hm['better_hole']/hm['n']*100:.0f}% of heat-shield combinations")
from collections import OrderedDict
cnt = OrderedDict(); L = ["# STEP 4 SAFE SUMMARY (20 Nov 2026)", "", "Model estimates, middle case. Compared with today's best (or the plain standard option where there is no best).", ""]
for c, t in out: cnt[c] = cnt.get(c, 0) + 1; L.append(f"- {c} {cnt[c]}: {t}")
L += ["", "Estimates until measured. Nothing sent, filed or bought."]
open(W + "/SAFE-SUMMARY-STEP4-2026-11-20.md", "w").write("\n".join(L) + "\n"); os.chmod(W + "/SAFE-SUMMARY-STEP4-2026-11-20.md", 0o600); print("\n".join(L))
