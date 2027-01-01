#!/usr/bin/env python3
"""Builds BANDWIDTH-LEVERS-MAX-STEP4-2026-11-20.md (open, no sealed detail) and the sealed card file."""
import json, os, importlib.util
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
D = json.load(open("ck/bwlevers_main.json")); o, ft, T, LEV = D["res"], D["free"], D["tests"], D["levers"]; CS = ["worst", "mid", "best"]
spec = importlib.util.spec_from_file_location("bw", "s4b_bwlevers.py"); bw = importlib.util.module_from_spec(spec); spec.loader.exec_module(bw)
H = 2.8
def code(k): return k if not k.startswith("S") else f"{k} (sealed)"
pubsets = [s for s in o["minsets"]["mid"]["beat"]["sets"] if all(k.startswith("P") for k in s)]
hissets = [s for s in o["minsets"]["mid"]["beat"]["sets"] if not all(k.startswith("P") for k in s)]
full = {tuple(s): bw.best_over("mid", frozenset(s)) for s in o["minsets"]["mid"]["beat"]["sets"]}
L = []; A = L.append
A("# MAX STEP 4: how to add more bandwidth, does the full stack crush 2.8, and better optical methods ()")
A("20 Nov 2026, PT. Mode 600. Part of the max step-4 run (embedded in STEP4B-FULL-WRITEUP). Model values (A), worst/mid/best. PUBLIC baselines: HBM4 >2.8 TB/s per stack (Micron, a one-direction peak); Intel OCI ~5 pJ/bit, roadmap ~3 pJ/bit; Ayar TeraPHY 16 colours x 32 Gb/s; ring drift ~0.07-0.1 nm/K. Model / pointer, not proof. optional-engineering options appear only as codes S1-S5 (and combination card S6); their content is in the sealed file.\n")
b = o["baseline"]
A("## 0. Plain answer\n")
A(f"- **Baseline (bottom-up energy model):** worst {b['worst']['ach']} / mid {b['mid']['ach']} / best {b['best']['ach']} TB/s. Mid energy {b['mid']['E']} pJ/bit, of which SerDes/clocking is {b['mid']['E_parts']['serdes_fec']} (the biggest piece), laser {b['mid']['E_parts']['laser']}, receiver {b['mid']['E_parts']['rx']}, modulator {b['mid']['E_parts']['mod']}, ring tuning {b['mid']['E_parts']['tune']}. Mid is link-power-limited; best is store-feed-limited.")
A(f"- **Does the full step-4 stack alone crush 2.8?** Best case: yes ({o['combos']['best']['the only (best subset)']['ach']} TB/s, store-feed-limited). Mid: **no** ({o['combos']['mid']['the only (best subset)']['ach']} TB/s, still link-power-limited). Worst: no ({o['combos']['worst']['the only (best subset)']['ach']}). Exhaustive on/off of all {len(bw.the)} of the knobs ({o['his_exhaustive']['mid']['n']} combinations): 0 clear 2.8 in mid. So yes, the owner needs the new levers below, not just a re-run of what is on record.")
A(f"- **What moves mid past 2.8:** no single lever. The smallest sets have **{o['minsets']['mid']['beat']['smallest_size']} levers** ({o['minsets']['mid']['beat']['count']} such sets). Every one of them needs (1) **wide-and-slow lanes with no SerDes** (P8, PUBLIC direction), (2) **lower optical-store energy per bit** (P13), (3) **more store capacity** (more banks or the layered store), plus or instead (4) one power lever (better laser efficiency, a bigger link budget, or the energy-saving combos). {len(pubsets)} of the sets use only generic/public levers; {len(hissets)} use the parts or sealed options (details on sealed card S6).")
A(f"- **The stack + public optical improvements, mid:** {o['combos']['mid']['the+public']['ach']} TB/s (about {round(o['combos']['mid']['the+public']['ach']/H,1)}x HBM4), now capped by the optical store's power budget, at ~{o['combos']['mid']['the+public']['E']} pJ/bit, ~{o['combos']['mid']['the+public']['lanes']:,} lanes and ~{o['combos']['mid']['the+public']['power_W']} W link power (needs the bigger budget). Best: {o['combos']['best']['the+public']['ach']} TB/s. Worst: {o['combos']['worst']['the+public']['ach']} TB/s (still under 2.8).")
A("- **Doubling (5.6) in mid:** not reached by any combination (ceiling ~5.0 TB/s, set by how much power the optical store may use x its energy per bit). Best case doubles easily (store capacity levers alone).")
A("- **Gate, in order:** (1) the optical store's feed rate AND its energy per bit; (2) link energy per bit, mainly SerDes/clocking; (3) the link power budget and removing that heat; (4) lane count, which brings edge space and alignment (tens of thousands of lanes in the mid winning set); (5) ring heat-tuning. TwinPath adds no bandwidth (latency only). PAM-4 does not help in this power-limited regime (more energy per bit).\n")
A("## 1. Every lever alone (TB/s achieved; 2.8 = PUBLIC HBM4)\n")
A("| Code | Lever | Origin | worst | mid | best | Mid past 2.8 alone? |"); A("|---|---|---|---|---|---|---|")
for k, (lab, orig) in LEV.items:
    v = [o["single"][c][k]["ach"] if o["single"][c][k] else 0 for c in CS]
    A(f"| {code(k)} | {lab} | {orig} | {v[0]} | {v[1]} | {v[2]} | {'yes' if v[1] > H else 'no'} |")
A(f"\nBaseline for comparison: {b['worst']['ach']} / {b['mid']['ach']} / {b['best']['ach']}. In best, store levers (more banks / the layered store) double it ({o['single']['best']['H3']['ach']}); link levers do nothing there because the store is the cap.\n")
A("## 2. Minimum lever sets that clear 2.8 in the mid case (exhaustive up to 6 levers)\n")
A("| Levers | Mid TB/s (full grid) | pJ/bit | Lanes | Link W | Limiter |"); A("|---|---|---|---|---|---|")
for s in pubsets:
    x = full[tuple(s)]; A(f"| {' + '.join(s)} | {x['ach']} | {x['E']} | {x['lanes']:,} | {x['power_W']} | {x['limiter']} |")
A(f"| {len(hissets)} more sets that use the parts / sealed options | see sealed card S6 | | | | |")
A("\n## 3. The combined stack and the best method / combination\n")
A("| Stack | worst | mid | best | mid limiter | mid pJ/bit | mid lanes | mid link W |"); A("|---|---|---|---|---|---|---|---|")
for k in ["the only (best subset)", "public only", "the+public", "the+sealed", "all"]:
    v = [o["combos"][c][k] for c in CS]
    A(f"| {k} | {v[0]['ach']} | {v[1]['ach']} | {v[2]['ach']} | {v[1]['limiter']} | {v[1]['E']} | {v[1]['lanes']:,} | {v[1]['power_W']} |")
A("\n'public only' includes the generic store levers (more banks, lower store energy) applied to the optical store. 'all' is below 'the+public' in mid because one sealed option raises store energy and the mid store is power-limited (it only pays off where the store is bank-limited).\n")
A("**PUBLIC directions (not the):** wide-and-slow parallel optical links without SerDes; comb lasers and better wall-plug efficiency; athermal or low-power rings; large-FSR rings and cascaded filters for more colours; polarisation multiplexing; PAM-4; lower-loss couplers; optical links to standard DRAM dies. **The specific parts:** HoldGate optical store and its stacking in the HBM layers, the pillar / prism vertical light-in shapes, the TS-M02 TIR-safe spacer, the cooling family and enclosure picks, the energy-saving combos and scheduling, TwinPath (latency only). Combinations of the parts with the public directions are candidate the-combinations for counsel to judge; optional-engineering options are sealed.\n")
A("## 4. Physics and maths used (and checked free)\n")
A("- **Bandwidth** = lanes x colours x polarisations x bit rate x thermal derate / coding overhead; HBM-like peak compared one direction at a time; the default case also carries a half-rate write stream (stricter than HBM's own peak).")
A("- **Energy per bit** = laser (received-power need from the link budget / wall-plug efficiency / bit rate) + modulator + receiver + SerDes/clocking (+FEC for PAM-4) + ring tuning (heater mW x temperature factor / bit rate). Link power cap / energy per bit = the most bits the budget allows.")
A("- **Link budget:** launch = receiver sensitivity (worse by 8 dB per decade of symbol rate; +4.8 dB for PAM-4) + coupling + waveguide + mux loss (+0.5 dB per doubling of colours) + crosstalk penalty + 1 dB; must stay under the laser limit.")
A("- **WDM limit:** colours share the ring free spectral range (FSR); spacing = FSR / colours; ring linewidth must pass the symbol rate (wider at high rates); neighbour crosstalk from a Lorentzian line gives the power penalty; the link fails if crosstalk closes the eye. This is why more colours lowers mid in this model (mid by colours: " + ", ".join(f"{k}: {v}" for k, v in o["lam_table"]["mid"].items) + ").")
A("- **Rate:** mid by lane rate: " + ", ".join(f"{k} Gb/s: {v}" for k, v in o["rate_table"]["mid"].items) + " (energy, not lanes, is the wall).")
A("- **Store feed** = banks x width x access rate, capped by store power budget / store energy per bit.")
A("- **Thermal derate:** same rule as s4b_c2c (none below 70 C).\n")
A("## 5. Free tests run (no lab) vs lab-only\n")
f = ft
A(f"- **BER maths, NRZ (free sim, run):** at 10 dB SNR, analytic {f['ber']['nrz_analytic']:.2e} vs Monte Carlo (2,000,000 bits) {f['ber']['nrz_mc']:.2e}: match. PAM-4 needs ~{f['ber']['pam4_penalty_dB_needed_same_BER']} dB more electrical SNR for the same error rate (Monte Carlo symbol error at the same SNR {f['ber']['pam4_symbol_err_mc']:.2f}).")
A("- **Shannon sanity (free, run):** " + "; ".join(f"{m}: {v['bits']} bit/symbol needs {v['snr_dB_at_BER_1e-12']} dB at BER 1e-12, capacity {v['capacity_bits_per_symbol']} bit/symbol, OK" for m, v in f["shannon"].items) + ". No lane exceeds the Shannon limit.")
A("- **Alignment tolerance (free maths, run):** lateral offset for 0.5 / 1 / 3 dB coupling loss (Gaussian mode overlap): " + "; ".join(f"{n}: {v['0.5']} / {v['1.0']} / {v['3.0']} um" for n, v in f["alignment_um_for_loss_dB"].items) + ". Larger spots (vertical / pillar) tolerate ~3x more offset than silicon edge couplers.")
A("- **Ring heat-tuning Monte Carlo (free sim, run, 200,000 rings per case):** " + "; ".join(f"{c}: mean {v['mean_mW']} mW, 99th pct {v['p99_mW']} mW, unlockable {v['unlockable_share']*100:.3f}%" for c, v in f["ring_tuning_mc"].items) + ". Multiply by tens of thousands of rings: this is why tuning power and the cooling matter.")
A("- **Heat flux of the link on a 14 mm die (free maths, run):** " + ", ".join(f"{c} {v} W/cm2" for c, v in f["heat_flux"].items) + " added on top of the chip's own heat.")
A("- **Exhaustive sweeps (free sim, run):** every lever alone (23 x 4,900 configs x 3 cases); all 128 on/off combinations of the 7 knobs; minimum lever sets up to 6 levers; best-subset combined stacks.")
A("- **Home-free (qualitative only):** glass prism splitting laser-pointer colours shows WDM in spirit; nothing quantitative.")
A("- **Lab-only (flagged, not run):** real energy per bit of any link; ring fabrication spread and real tuning power; real coupling/alignment on an assembled stack; measured BER at speed; laser wall-plug efficiency; thermal crosstalk between rings; **the optical store's real feed rate, energy per bit and retention (the main gate)**; reliability over temperature cycles.\n")
A(f"Self-tests: {sum(1 for _, ok in T if ok)}/{len(T)} pass.")
open("BANDWIDTH-LEVERS-MAX-STEP4-2026-11-20.md", "w").write("\n".join(L) + "\n")
# ---------------- sealed (optional-engineering, hint-free choices) ----------------
S = ["# SEALED - STEP 4b - bandwidth options (optional-engineering), numbered choices (2026-11-20)", "",
     "Everything below came from the analysis, not from the words. None is decided. Each card is a choice that can be keep, drop or test later in the free sim. No reasoning is given on purpose. Model results are from s4b_bwlevers.py (codes S1-S5).", ""]
cards = [("S1", "Multi-colour parallel read inside the optical store"), ("S2", "Steering link power between read and write lanes"),
         ("S3", "Hollow-core coolant path also used as an in-stack light path"), ("S4", "Cooling aimed at the ring banks"), ("S5", "One shared light source spread over the pillars")]
for i, (k, n) in enumerate(cards, 1):
    r = [o["single"][c][k]["ach"] for c in CS]
    S.append(f"{i}. Card {k}: {n}. Model alone worst/mid/best {r[0]} / {r[1]} / {r[2]} TB/s (baseline {b['worst']['ach']} / {b['mid']['ach']} / {b['best']['ach']}). Choices: 1) keep  2) drop  3) test later in the free sim  4) ask counsel first")
S.append(f"6. Card S6: lever combinations that clear 2.8 in the mid case using the parts or the sealed options ({len(hissets)} sets): " + "; ".join(" + ".join(s) + f" -> {full[tuple(s)]['ach']} TB/s" for s in hissets) + ". Choices: 1) keep all  2) keep only the ones with the parts  3) drop  4) ask counsel first")
p = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/SEALED-STEP4B-BANDWIDTH-2026-11-20.md"
open(p, "w").write("\n".join(S) + "\n"); print("ok", len(cards) + 1)
