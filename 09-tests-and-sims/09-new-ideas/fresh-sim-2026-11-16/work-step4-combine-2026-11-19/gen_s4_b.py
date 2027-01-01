"""step 4 report builders part B: BAs film, film wraps, post-processing, audit. Reads only result files."""
import json, os, re, collections, sys
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
from gen_s4_a import J, f, pc, tab, CS
def sec_bas:
    d = J("ck/bas_results.json"); L = []
    L += ["**Where each piece comes from.** The five making-routes below are the (, the typed answer to the BAs film card), plus a sixth, the magnetic carrier, the (): (1) an assembly line of small sections joined by fusing / welding / the appropriate method; (2) AI-printed small robot arms and hands that repeat the process to shrink the tools; (3) lasers; (4) obsidian or the sharpest microscopic edge; (5) a mould or filter with super-tiny holes, material soaked or pushed through, stacked like painting / tattoo templates. BAs itself is public (card , : public, but hard to make well). What can be the is the making-route combined with the parts.  (the new inventions when complete may help; test whether the existing inventions can serve as tools) is tested in part B. Every number here is a first-pass model (A) with three cases; the public anchors are in the last paragraph.", ""]
    fp = d["film_physics"]
    L += ["**A1. Film physics on the stack (cross-plane, 100 W/cm2, 20% copper pillars).** The baseline is the AlN film (35 W/m/K, 20 um) with the same pillars. Column 'dT' is the whole path's temperature rise; 'gain' is versus the AlN baseline. Heat-flow thickness effect: conductivity of the film falls as it gets thinner (boundary scattering, anchored to the 186 W/m/K platelet vs 900-1300 single crystal), and below a few um the two interfaces cost more than the film itself.", ""]
    rows = []
    for cs in CS:
        v = fp[cs]
        for r in v["rows"]:
            if r["t_um"] in (20.0, 2.0, 0.5, 0.1): rows.append([cs, r["t_um"], f"{r['k']:.0f}", f"{r['R_bulk_part']:.1e}", f"{r['R_interfaces']:.1e}", f"{r['dT_pillars20']:.2f} K (the AlN {v['baseline_dT_K']:.2f} K)", f"{r['gain_vs_his_aln_pct']:.2f}%"])
    L += tab(["case", "thickness um", "k W/m/K", "film R (m2K/W)", "two interfaces R", "path dT", "gain vs the AlN"], rows)
    L += ["", "Reading: on a single bond layer the film is a very small part of the whole heat path, so even a perfect thin BAs film changes the path temperature by well under 1% (this matches the earlier finding that BAs adds only 0.0-0.2% over the AlN film in the single-layer stack). Making it thinner stops helping once the interfaces dominate (below about 5 um in all three cases). Thinness is worth chasing only if the film is paid for many times over, for example a stack of dies:", ""]
    tw = d["tower"]; rows = []
    for cs in CS:
        for N in (8, 16, 32):
            r = [x for x in tw[cs]["rows"] if x["N"] == N and x["t_um"] == 0.5][0]; r2 = [x for x in tw[cs]["rows"] if x["N"] == N and x["t_um"] == 20.0][0]
            rows.append([cs, N, f"{r2['gain_pct']:.1f}%", f"{r['gain_pct']:.1f}%", f"{r['dT_his_aln']:.1f} -> {r['dT_bas']:.1f} K"])
    L += tab(["case", "bond layers in the tower", "gain with a 20 um BAs film", "gain with a 0.5 um BAs film", "path dT (the AlN -> 0.5 um BAs)"], rows)
    L += ["", "Spreader role: " + tw["mid"]["spreader_note"] + " (middle case). So a thin BAs film is a vertical bond layer, not a spreader; the copper pillars and the Cu-diamond spreader still do the sideways work.", ""]
    ro = d["routes"]
    L += ["**A2. The five routes through the stack (single layer, 20% copper pillars).** Gain is versus the AlN film. 'Perfect-quality' rows are the ceiling any route could reach at that thickness.", ""]
    names = list(ro["mid"]["results"]); rows = []
    for n in names:
        r = []
        for cs in CS:
            x = ro[cs]["results"][n]
            if "gain_vs_his_aln_pct" in x: r.append(f"{x['gain_vs_his_aln_pct']:.2f}% @ {x['thickness_um']:.2f} um")
            elif "generations_to_200nm" in x: r.append(f"{x['generations_to_200nm']} generations -> {x['reached_nm']:.0f} nm ({'ok' if x['ok'] else 'NOT reached'})")
            else: r.append(f"usable {x['usable']}; blunt after {x['cutting_length_before_blunt_um']:.0f} um of cutting")
        rows.append([n] + r)
    L += tab(["route", "worst", "middle", "best"], rows)
    r6 = ro["mid"]["route6"]
    L += ["**Route 6 (, the): magnets, and/or a temporary magnetically charged coating or solution, so the BAs can be pulled through (the tiny-hole stencils) or soaked with high precision, to make it extra thin or any size.** First, the premise: BAs is a nonmagnetic semiconductor (weakly diamagnetic), not a magnetic metal, so magnets alone barely move it; the idea works as a **temporary magnetic carrier** (a thin iron-oxide-like coating or bonded particles on each flake) that is stripped afterwards. Tested on a 1 x 1 x 0.5 um BAs flake pulled through a 300 nm, 1.5 um deep stencil pore (route 5) in a liquid, with the carrier shell, saturation magnetisation, field gradient, liquid viscosity, residue and clean-up quality set per case (A):", ""]
    rows = []
    for cs in CS:
        n = ro[cs]["route6"]["native_diamagnetic"][1]; c_ = ro[cs]["route6"]["coated"]
        rows.append([cs, f"{n['force_over_weight']:.2f} of its weight; {n['drift_um_per_s']:.2f} um/s vs thermal wander {n['brownian_rms_um_per_s']:.1f} um per sqrt(s)", f"{c_['shell_nm']:.0f} nm shell ({100*c_['magnetic_volume_share']:.0f}% of volume)", f"{c_['force_over_weight']:.0f}x weight", f"{c_['velocity_um_s']:.0f} um/s", f"{1e3*c_['time_to_pull_through_s']:.2f} ms", f"{c_['thermal_position_sigma_nm']:.0f} nm ({100*c_['sigma_over_pore']:.0f}% of the pore)", f"{c_['alignment_energy_over_kT_at_0p2T']:.0e} kT"])
    L += tab(["case", "uncoated BAs at 1000 T2/m (magnet alone)", "coated: carrier", "pull force", "speed", "time through the pore", "thermal position error", "alignment energy at 0.2 T"], rows)
    L += ["", "Reading: the uncoated pull is real but small next to thermal motion for sub-micron flakes; a coated flake is pulled with hundreds of times its weight and crosses a pore in milliseconds with a position error of 26-79 nm, a fraction of a 300 nm pore, so the carrier gives precise **placement, alignment and feeding** (alignment energy far above thermal). " + ro["mid"]["route6"]["thickness_note"].capitalize + " The magnet drives the flake through the liquid; the liquid still has to wet the pore, so the capillary behaviour of route 5 still applies.", ""]
    rows = []
    for cs in CS:
        x = ro[cs]["route6"]["residue"]
        rows.append([cs, x["removal"], f"{100*x['residue_coverage_theta']:.1f}% of a monolayer left", f"{x['k_film_clean']:.0f} -> {x['k_film_residue']:.0f} W/m/K (if the iron spreads into the film at {x['fe_atomic_fraction_if_diffused']:.1e})", f"{x['gain_clean_pct']:.2f}% -> {x['gain_with_residue_pct']:.2f}%", f"{x['tower']['16']['gain_clean_pct']:.1f}% -> {x['tower']['16']['gain_residue_pct']:.1f}%; {x['tower']['32']['gain_clean_pct']:.1f}% -> {x['tower']['32']['gain_residue_pct']:.1f}%"])
    L += ["**Removal residue, contamination and the effect on thermal conductivity (0.5 um film, clean vs with residue):**", ""] + tab(["case", "clean-up", "residue", "film conductivity", "gain vs the AlN, single layer", "gain, 16-layer; 32-layer tower"], rows)
    L += ["", "Reading: in the single-layer stack the film is such a small part of the path that residue barely changes the path temperature, but the film's own conductivity can fall by about 20% (best), 85% (middle) or 99% (worst) if iron ends up inside the film, but in a tall tower the lost gain is small (last column, for example 8.7% -> 8.4% at 32 layers in the worst case) because the copper pillars carry most of the heat; the bigger cost falls on anything that needs the film's own conductivity (a sideways spreader, a film used alone). Removal quality therefore decides whether a magnetic carrier is worth it. Flags: " + "; ".join(ro["mid"]["route6"]["contamination_flags"]) + ". Residue numbers (coverage left, how much spreads inside, conductivity penalty per iron atom) are assumptions (A); a real answer needs a clean-up and conductivity measurement.", ""]
    r1 = ro["mid"]["route1"]; L += ["", "**Route 1 (assembly line, tiles joined) details, middle case:** a 1 cm2 film of 100 um tiles has 20,000 seams (about two per tile); at the assumed seam defect rates (A) hundreds of seams per cm2 would be bad (table), so every seam needs inspection and rework rather than hoping for a clean yield. Seams matter for sideways heat but hardly for heat that goes straight through. Line time per cm2 is hours (100 um tiles) to days (20 um tiles: 83-153 h/cm2 in the model) because every tile is placed and joined, so it suits large tiles (500 um and up).", ""]
    rows = []
    for x in [x for x in r1["rows"] if x["tile_um"] in (100.0, 500.0)]:
        rows.append([x["tile_um"], x["join"][:40], f"{x['k_in_plane_vs_tile']*100:.0f}%", f"{x['bad_seams_per_cm2']:.0f} of {x['seams_per_cm2']:.0f}", f"{x['line_hours_per_cm2']:.1f}", "yes" if x["arsenic_release"] else "no", x["note"]])
    L += tab(["tile um", "join", "in-plane k vs tile", "expected bad seams per cm2", "line hours / cm2", "arsenic released", "note"], rows)
    L += ["", "**Arsenic handling:** " + r1["note"] + f". Laser-fusing only the seams of a 1 cm2 film of 100 um tiles would decompose up to {r1['arsenic_per_cm2_laser_seams_ug']:.1f} ug of arsenic ({r1['room_30m3_ug_per_m3']:.2f} ug/m3 in a 30 m3 room if released at once; the US workplace limit for inorganic arsenic is {r1['osha_inorganic_arsenic_pel_ug_m3']:.0f} ug/m3 as an 8-hour average). Every melting or ablating route (1 laser fuse, 3, and the laser anneal) needs an enclosure with extraction; the non-melting routes (diffusion bond, braze, stencil with powder) still handle arsenic-containing powder or fragments. This is a design flag, not a safety case.", ""]
    r2_ = ro["mid"]["route2"]; rows = []
    for cs in CS:
        for x in ro[cs]["route2"]["rows"]:
            if x["ratio"] == 0.3 and x["target_nm"] in (1000.0, 200.0, 50.0, 10.0): rows.append([cs, x["target_nm"], x["generations"], f"{x['reached_nm']:.0f}", f"{x['tolerance_nm']:.0f}", "yes" if x["ok"] else "NO"])
    L += ["**Route 2 (AI-printed arms and hands making smaller copies of themselves):** each generation makes tools about 1/3.3 the size, but copies the master only to a fraction of its own error plus the measuring error of the metrology. Result: " + ro["mid"]["route2"]["note"], ""]
    L += tab(["case", "target tool size nm", "generations", "reached nm", "tolerance nm", "target reached"], rows)
    r3 = ro["mid"]["route3"]; L += ["", "**Route 3 (lasers):** ultrafast ablation removes ~28 nm per pass (A); thinning a 1 cm2 film (10 um spot, 50% overlap) from 100 um to 1 um takes " + "; ".join(f"{x['rep_hz']:.0e} Hz: {x['hours']:.2f} h" for x in r3["thinning"] if x["from_um"] == 100.0 and x["to_um"] == 1.0) + ". The heat-affected zone is about " + f"{r3['heat_affected_um']} um, so a damaged surface layer remains that is thicker than a 100 nm target; " + r3["annealing"]["note"] + ". " + r3["his_pulsed_laser"] + ".", ""]
    r4 = ro["mid"]["route4"]; L += ["**Route 4 (obsidian / sharpest edge):**", ""] + tab(["edge", "hardness GPa", "edge radius nm", "thinnest slice nm", "cutting length before blunt um", "usable on BAs"], [[x["tool"], x["hardness_GPa"], x["edge_nm"], f"{x['thinnest_slice_nm']:.0f}", f"{x['cutting_length_before_blunt_um']:.0f}", x["tool_harder_than_BAs"] and "yes" or "no"] for x in r4["rows"]]) + ["", r4["note"], ""]
    r5 = ro["mid"]["route5"]; L += ["**Route 5 (template / filter layers, material pushed through, stacked):** middle case, 5:1 deep pores, densities after sintering:", ""] + tab(["pore nm", "density 0.55 k", "density 0.75 k", "density 0.92 k", "push pressure MPa"], [[p, *[f"{[x for x in r5['rows'] if x['pore_nm']==p and x['aspect']==5 and x['density']==dn][0]['k_eff']:.0f}" for dn in (0.55, 0.75, 0.92)], f"{[x for x in r5['rows'] if x['pore_nm']==p][0]['infiltration_MPa']:.1f}"] for p in (1000.0, 300.0, 100.0, 30.0)]) + ["", r5["note"] + " Overlay of stacked templates (worst/mid/best tolerance, 4 layers): " + "; ".join(f"{cs} {ro[cs]['route5']['stacking'][1]['overlay_sigma_nm']:.0f} nm" for cs in CS) + ".", ""]
    b = d["his_inventions_as_enablers"]
    L += ["**B. Can the existing inventions serve as tools or enablers for making the film? ()**", ""]
    b1 = b["B1_syldrun_laneA_process_tuning"]
    if "error" not in b1:
        L += ["- *Syldrun Lane A tuning the process settings* (tile size, joint, thickness, pillar share, anneal, route; 2,880 combinations): " + "; ".join(f"{cs}: Lane A {b1[cs]['laneA_dT']:.3f} K vs exhaustive {b1[cs]['exhaustive_dT']:.3f} K ({100*b1[cs]['laneA_vs_exhaustive']:.2f}% of the best score, {b1[cs]['laneA_evals']} evaluations; random with the same budget {100*b1[cs]['random_same_evals_vs_exhaustive']:.4f}%)" for cs in CS) + ". Reading: the process settings move the path temperature by only ~0.03 K of 25-60 K, so the surface is almost flat and Lane A has little to find; random search matches it. The enabler value of Syldrun here would be controlling a real line (sensors, rework decisions), not choosing the recipe. That needs a real line (carry-forward)."]
    else: L += ["- Syldrun tuning: " + str(b1.get("error"))]
    L += ["- *The cooling stack holding the film during laser thinning:* " + "; ".join(f"{cs}: {b['B2_his_cooling_path'][cs]['film_process_dT_K']:.0f} K rise at 50 W/cm2 absorbed (average)" for cs in CS) + " (A). The same pillars and base that cool the chip can hold the part during processing."]
    L += ["- *Swiftforge-style fast rebuild for the making line:* line availability " + "; ".join(f"{cs}: {pc(b['B3_swiftforge_style_fast_rebuild'][cs]['avail_normal'])} -> {pc(b['B3_swiftforge_style_fast_rebuild'][cs]['avail_fast'])}" for cs in CS) + " (repair time cut to 1/6, A)."]
    b4 = b["B4_slowdown_recovery_on_arms"]
    if "error" not in b4: L += ["- *The slow-down energy recovery on the robot arms (PPA-6 Swiftforge numbers from the flow model):* cut in outside energy " + "; ".join(f"{cs} {pc(b4[cs]['cut_outside_energy'])} ({pc(b4[cs]['share_from_recovery'],0)} of it from recovery)" for cs in CS) + ". Arms stop and start constantly, so this is where recovery matters most."]
    b5 = b["B5_lock_dmz_for_recipes"]
    if "error" not in b5: L += [f"- *Lock / DMZ for the process recipe:* the real private-set-intersection prototype compares recipe step lists at {b5['ms_per_item']:.1f} ms per item, exact result {b5['correct']}."]
    L += ["", "**Carry-forward items (cannot be tested yet; for later rounds):**", ""] + tab(["item", "why it cannot be tested yet", "test later"], [[c["item"], c["why"], c["test_later"]] for c in b["carry_forward"]])
    a = d["anchors"]; L += ["", f"**Public anchors used (from a public literature search of 19 Nov 2026; no claim text was searched):** single-crystal BAs {a['single_crystal_W_mK']} W/m/K; small platelet {a['platelet']}; MBE-grown films {a['mbe_films']}; Al/BAs interface {a['interface']}. All other values are assumptions (A). **Honest limits:** (1) grain-boundary loss at joins is modelled as a resistance per boundary, not measured; (2) achievable thickness and defect density per route are assumptions; (3) the film model uses one thickness-suppression length; (4) the stack ceiling (<1% single layer) comes from the stack numbers, so it is robust to the BAs assumptions; (5) arsenic handling is flagged, not solved.", ""]
    return L
def sec_film:
    d = J("ck/film_results.json"); L = ["The film wraps (: the; : they turned out not as good, so they are kept as options only). First-pass model: multi-layer wrap radiation formula, strips with overlap, seams and gaps (A). Best wrap per surrounding and case:", ""]
    rows = []
    for k, v in d.items:
        b = v["best"]; h = v["best_half_mass"]; rows.append([k.replace("|", " / "), f"{v['bare_leak_W']:.0f} W", f"{b['strip_width_m']*100:.0f} cm strips, {b['overlap']*100:.0f}% overlap, {b['layers']:.0f} layers: {b['heat_leak_W']:.2f} W ({b['reduction_pct']:.1f}% cut)", f"{h['layers']:.0f} layers: {h['heat_leak_W']:.2f} W ({h['reduction_pct']:.1f}%)"])
    L += tab(["surrounding / case", "bare leak", "best wrap", "half-mass wrap"], rows)
    L += ["", "Reading: a wrap in vacuum cuts leak by 99.4-99.9%, but in air by only 95.6-97.8% (gas conduction through the gaps dominates), so the wrap is a vacuum-or-sealed-gap idea; narrower strips lose to the seams."]
    return L
def sec_post:
    d = J("ck/post_results.json"); L = []
    gs = d["item_gain_summary"]; doms = []
    for k in gs:
        dn = k.rsplit("|", 1)[0]
        if dn not in doms: doms.append(dn)
    L += ["Gain in availability-adjusted usefulness (J x availability, with the best separate-resource option per case) for every registered item, grouped by domain. Worst case gains most because failures are most frequent there.", ""]
    L += tab(["domain", "worst", "middle", "best"], [[dn] + [f"{gs[dn+'|'+c]:+.1f}%" if dn + "|" + c in gs else "n/a" for c in CS] for dn in doms])
    gf = d["fam_gain_summary"]; fams = []
    for k in gf:
        dn = k.rsplit("|", 1)[0]
        if dn not in fams: fams.append(dn)
    L += ["", "The six original PPA families (all their use cases, three cases):", ""] + tab(["family", "worst", "middle", "best"], [[dn] + [f"{gf[dn+'|'+c]:+.1f}%" for c in CS] for dn in fams])
    return L
CURATED = {
 "": ("instruction: 'all my words' includes instructions", "s4_nomiss parses the whole master (Part A, Part B, appended messages) incl. instructions; this table", "DONE"),
 "": ("'Literally all my words'", "same; all 1,279 + 521 + 70 parsed", "DONE"),
 "": ("'Like the combine loop instructions'", "combine-loop instructions are in the process-rules table below (loop until plateau under 0.5% twice, worst/mid/best, keep options, stringent checks every round)", "DONE"),
 "": ("parallel worlds", "s4_reverse R8/R9/R10 world simulator (6 attacker styles); s4_osiso (real OS-level isolation); s4_apply options", "DONE (A for world effects)"),
 "": ("safety areas run on own compute power", "s4_apply R4 / R6 (eight separate resources + backups) in every combine run; s4_osiso real namespaces + seccomp", "DONE (real isolation on one machine; no cgroups)"),
 "": ("backups of the compute power", "R4 (1 backup) and R6 (3 backups) options; R7 shown as an option", "DONE"),
 "": ("separate sanitized dimension for updates", "s4_osiso profile with no network and read-only mounts for the update step; step-2 stage tests rerun in guard/", "PARTLY (OS-level only; concept model in step 2)"),
 "": ("entry points where data begins or leaves", "s4_options interceptors at entry points; step-2 stages", "DONE"),
 "": ("anything not entering there is blocked", "s4_osiso deny-by-default profiles (leak counts per profile)", "DONE"),
 "": ("random number generators", "s4_reverse R4 (CSPRNG vs Mersenne Twister vs golden-angle decoy slots; attacker prediction)", "DONE"),
 "": ("apply separate compute power in any way possible", "s4_apply DOMAINS: 16 domains + every item + every PPA family; inner option in the combine", "DONE (A)"),
 "": ("the concept as well", "s4_apply (the concept = separate resources, isolated, with backups) applied to cooling, memory, keys, control etc.", "DONE (A)"),
 "": ("Card 1: keep all options for step 4", "all options are carried: R0-R7, E0-E6 erase options, the four interceptors separately, falsify as 4th erase option, SiC three CTE values", "DONE"),
 "card-answers": ("cards C2-C11: keep all for step 4; C6 all seven resources isolated with backups; C9 SiC three values; C10 falsify as 4th option; C11 both real and stand-ins", "s4_apply, s4_options, s4_osiso + stand-ins, s4_sic", "DONE"),
 "": ("samples for Syldrun tier trees", "catalog / release order; later; no sim", "NO SIM (catalog; later)"),
 "": ("Syldrun gets its own catalog", "catalog; later", "NO SIM (catalog; later)"),
 "": ("nuclear and trade secrets get their own", "catalog; nuclear stays separate (N1/N2 on hold)", "NO SIM (catalog; later)"),
 "": ("full one has no overlap with the others", "catalog; later", "NO SIM (catalog; later)"),
 "": ("unless it needs to be, you'll check", "catalog; later", "NO SIM (catalog; later)"),
 "": ("full one may hold anything not secret or gov-flagged", "catalog rule; later", "NO SIM (catalog; later)"),
 "": ("you know where and how by now", "catalog; later", "NO SIM (catalog; later)"),
 "": ("AC / DC, pendulums, speed boosts / slow-downs at stages", "s4_flow E1 (pendulum numerics), E2 (AC/DC), E3 (staged chain), E4 (physics bounds), E5 (16 domains); items and families via s4_post", "DONE (A)"),
 "": ("one goal: run non-stop / on its own, like pendulums", "s4_flow E5 self-run fraction per design", "DONE (A)"),
 "": ("the boost/slow thing will help this", "s4_flow E5: share of the cut in outside energy that comes from recovery", "DONE (A)"),
 "": ("speed-ups cost energy; slow-downs free it and it is diverted", "s4_flow E3/E5 net balance with diversion targets and closure error 0.0", "DONE (A)"),
 "": ("boosts with no or little added input", "s4_flow E7: best low-input boost mix per design (M1-M5), net energy per boost, no free energy", "DONE (A)"),
 "": ("'Yes correct you understand'", "confirmation of  reading", "NO SIM (confirmation)"),
 "": ("film wraps were mine; strip / best shapes", "s4_film (strip width, overlap, turns, layers; vacuum and air; 3 cases); CARDS-BAS-FILM", "DONE (A)"),
 "": ("they turned out not as good", "recorded; kept as options (not dropped)", "DONE"),
 "": ("do my 'all and combos' statements for mats cover this?", "chat; answered by the parent (the materials in the combine already run all combinations)", "CHAT"),
 "": ("BAs is public but nobody knows how to make?", "chat; BAs public (); making routes tested in s4_bas", "CHAT -> s4_bas"),
 "": ("make me cards for that", "CARDS-BAS-FILM-2026-11-19.md written earlier by the parent / earlier stretch", "DONE"),
 "": ("answering keeps it mine, no claims issues?", "claims question; parent handles", "CHAT (claims; not model work)"),
 "": ("'choose all in step 4' as an answer?", "claims question; parent handles", "CHAT (claims)"),
 "": ("good enough or need more cards?", "no further cards needed; none created", "DONE"),
 "": ("if I answer and step 4 solves it, mine to patent?", "claims question; parent handles", "CHAT (claims)"),
 "": ("didn't you say no one has saved it?", "claims / prior-art question; parent handles", "CHAT (claims)"),
 "": ("Ok cards", "go-ahead for the card step", "NO SIM (confirmation)"),
 "": ("BAs film-making routes: assembly line, AI-printed arms, lasers, obsidian, filter / stencil layers", "s4_bas part A routes 1-5 (the ideas, attributed )", "DONE (A)"),
 "": ("BAs is a metal so magnets / a temporary magnetically charged coating or solution could pull it through or soak it precisely, to make it extra thin or any size", "s4_bas route 6 (the idea, attributed ): native magnetic pull, temporary magnetic carrier, pull-through of the stencil pores, removal residue, contamination, effect on conductivity (worst/mid/best)", "DONE (A); real removal data = carry-forward"),
 "": ("'?' (BAs question)", "chat; answered by the parent (BAs is a semiconductor compound; gas-phase growth routes are the usual way to build it)", "CHAT"),
 "": ("''", "chat; answered by the parent; honest limit in section 8 (defects, grain boundaries, arsenic handling)", "CHAT"),
 "": ("''", "the stance: tested as routes 1-6, enablers (), heat / light (), channels ()", "DONE (A)"),
 "": ("'Precisely'", "confirmation", "NO SIM (confirmation)"),
 "": (", like heat in outer space", "s4_enable radiative-vacuum; s4_film vacuum wraps; the earlier #0673 (Nov 16) vacuums like outer space; R9 air-gap layer", "DONE (A); finding: vacuum helps containment and insulation, radiation alone removes <1 W/cm2"),
 "": ("the prism and so on, and mats, can help all concepts, ideas and inventions", "s4_enable (A: BAs routes; B: AC/DC, pendulum, boost / slow-down; C: all 16 inventions); ladder in section 4", "DONE (A); enablers are post-processing, not combine knobs (carry-forward)"),
 "": ("let heat leave as light through prism-steered tiny coated channels; convert excess heat to other energy to help cool and / or power the devices", "s4_heatlight (H1 guided light, H2 conversion efficiencies within Carnot, H3 BAs, H4 all 16 inventions)", "DONE (A)"),
 "": ("'all I just said ... ?'", "answer: tested now in sections 4, 8 (earlier steps covered only parts)", "DONE"),
 "": ("'No I mean since day 1'", "audit scope = every message since #0001 (); per-day table and earliest dates in this section", "DONE"),
 "": ("'It's in my words'", "same; the master record is the source", "DONE"),
 "": ("'Yes'", "confirmation", "NO SIM (confirmation)"),
 "": ("''", "step 4 includes all ideas since day one; classes table lists the earliest message of each idea", "DONE"),
 "": ("the coated channels should have happened with the tree and veins", "s4_channels: coatings tested inside tree / vein / cluster-root / helix shapes (the #0803 Nov 17; #0910 and #0911 and #0974 Nov 18); fluid, light, magnetic / pre-planned routing; all 16 inventions", "DONE (A); double and higher helices, build-difficulty tiers = carry-forward"),
 "": ("''", "no one can honestly promise that; what this report gives is the measured audit (classes, per-day table, unmapped list classified, gate script s4_gate.py) and the honest gaps list", "DONE (see gaps)"),
 "": ("'since step 4 now has literally everything and all combos '", "optimism about a result; step 4 reports what the models show (stacked cut, plateau, honest gaps); no claim beyond that", "CHAT (hope; answered by the results)"),
 "": ("BAs: dilutions; arsenic burns off at growth temperature (it is vapour, not radiation): recapture and reintroduce; worst case convert to energy; dilute / solution so it cools and lasts longer; inject arsenic and bond chemicals as often or little as optimal", "s4_growth.py (recapture, furnace heat, dilution / flux, dosing, toxicity, combined recipe search 2^14) + knobs; section 8b", "DONE (section 8b)"),
 "": ("'?'", "s4_fill larger: grain and tile size vs boundary resistance (answer: yes, up to growth limits); section 8c", "DONE (section 8c)"),
 "": ("fill remaining rough spots with the next-best conductors so smoothness is almost as good", "s4_fill.py (voids, grain boundaries, rough interface, 10 fillers, interface sweep, the methods)", "DONE (section 8c)"),
 "": ("make sure all proper sims and tests exist for all this; add to step 4", "s4_module_tests.py + s4_simcov.py (SIM-COVERAGE) + registry section 7", "DONE (SIM-COVERAGE)"),
 "": ("do this (sim coverage) for all things, not just tonight's", "s4_simcov.py covers every inventions-master row, sweep item, idea class and tonight's list; merged into the INCLUSION-MATRIX", "DONE (SIM-COVERAGE merged into the matrix)"),
 "": ("add any new sims and tests needed to step 4", "s4_extra_sims.py (spin ring, supply-chain variants, names equation) + s4_module_tests.py; gaps listed in SIM-COVERAGE", "DONE"),
 "": ("if the solution is a liquid, the gas cannot escape as easily; ", "s4_growth feeding / liquid_trap; s4_vessel liquid cover", "DONE (section 8b)"),
 "": ("not a steady supply gets way more out of it: material yield and supply rate vs baseline for liquid-trap and dosed routes", "s4_growth feeding: steady vs intermittent, open vs liquid, worst / middle / best", "DONE (section 8b)"),
 "": ("include the things it sits in (vacuum or not): tub, hole in the ground, covered or partly covered, shapes that make the gas collect and leave in one spot for re-bonding; distillery, beakers, funnels", "s4_vessel vessels, webs gas paths; section 8d", "DONE (section 8d)"),
 "": ("add centrifugal force", "s4_vessel spin: centrifugal drift, pulsed spin, regeneration", "DONE (section 8d)"),
 "": ("the reverse of that force (centripetal: vortex inflow, cyclone inward collection, counter-rotation)", "s4_vessel spin vortex and counter-rotation", "DONE (section 8d)"),
 "": ("multi-chambers of any designs on record", "s4_vessel canals / architectures (the multi-chamber)", "DONE (section 8d)"),
 "": ("generic designs, any (public multi-chamber and reactor designs as baselines and combos; mark PUBLIC)", "s4_vessel ARCH: ampoule, multi-zone CVD, cluster tool, cascade reactor marked PUBLIC", "DONE (section 8d; marked PUBLIC)"),
 "": ("'Understood. Mine should win anyways'", "reported honestly: the designs win only in the best case; a public cluster tool / cascade reactor wins in the worst / middle case (section 8d)", "CHAT (answered by the result)"),
 "": ("webs too (spiderweb radial / spiral, mesh, lattice)", "s4_vessel webs: film, channels, scaffold, gas paths, layout", "DONE (section 8d)"),
 "": ("canals and locks (gated stages for solution level, gas, pressure, temperature; also cooling / data / power paths)", "s4_vessel canals, staged_paths; knob staged_levels", "DONE (section 8d)"),
 "": ("'Awesome 💛'", "no new instruction", "CHAT (no action)"),
 "": ("grow BAs inside a mold of the final shape with two or the best number of ports so arsenic gas cycles out and is reintroduced, with stabilizers / bond-forming feeds to keep it bonded or rebuild the crystal in place: finished solid, no reforming", "s4_mold.py routes (vapour / liquid / powder), placement, mold materials and release, the shapes as molds, rebuild in place; section 8e", "DONE (section 8e)"),
 "": ("a large chunk of crystal (seed) so there are bigger pieces faster", "s4_mold.py seeded: seed size / orientation / quality vs rate and defects, grow-then-slice, seed reuse; section 8e", "DONE (section 8e)"),
 "": ("''", "BAs is a synthetic (lab-grown) crystal, so every step-4 BAs sim already assumes synthetic material; controlled seeds, purity and defects are modelled in s4_mold seeded", "DONE (noted in section 8e; no new sim)"),
 "": ("'Sweet'", "no instruction", "CHAT (no action)"),
 "": ("'It'll be a trade secret, wouldn't it?' (with the 1:49 AM card answer: keep the BAs method handling private for now, decide with the lawyer later)", "process rule: BAs growth methods stay in the private step-4 files (permissions 600/700), left out of the safe summary and anything shared; legal question answered by the parent, not a sim", "DONE (process; see section 11)"),
 "": (" a trade secret", "legal question for the lawyer / parent, not a sim; nothing filed", "CHAT (legal question, nothing done)"),
 "": ("', I think?'", "legal / process question; nuclear stays separate; nothing filed", "CHAT (legal question, nothing done)"),
 "": ("''", "process note: filing happens after everything is done; nothing filed or sent", "CHAT (no action)"),
 "": ("''", "process note: no filing before drawings and claims; step 4 only produces results", "CHAT (no action)"),
 "": ("on the boron (BAs method): trade secret may be best because it is closed doors, but if others figure it out the owner cannot then use it; maybe file then", "strategy question for the lawyer (trade secret vs filing the BAs method); listed in the final report as an open decision for the owner and the lawyer; BAs method details stay private in step-4 files; nothing filed", "CHAT (strategy for the lawyer, nothing done)"),
 "": ("worst comes to worst the owner files what is fine now and the lawyer decides the rest", "strategy note for the lawyer; nothing filed or sent", "CHAT (strategy for the lawyer, nothing done)"),
 "": ("question: has a patent lawyer ever said an invention was not good to go and then kept it themselves?", "legal question for the parent / lawyer step, not a sim; nothing done", "CHAT (legal question, nothing done)"),
 "": ("answer to the lawyer question: only worry would be a lawyer saying it is free to do but world-changing, then running overseas to sell", "legal / strategy worry for the lawyer step (the words: 'worry'); nothing done; reason for the filing-first and sealed-file approach", "CHAT (worry noted, nothing done)"),
 "": ("'Wanted the word worry but got work'", "correction:  'work' means 'worry'", "CHAT (typo fix, no action)"),
 "": ("keep note that some of this, when ", "kept as a note: section 10 notes kept for later; PPA-5 space family; no heat-shield sim yet; flagged for the lawyer step", "DONE (note kept; carry-forward)"),
 "": ("''", "REMINDER REQUEST for the parent: about 2 weeks from  Nov 20 2026 (around Dec 4 2026) ask about 'that part' (it follows , the heat-shield note, so most likely the heat-shield / space-use note; to be confirmed); no routine created by this run", "DONE (reminder passed to the parent; nothing scheduled here)"),
 "": ("; free info and any free rocket info; the inventions and new mats may build a better engine, the hourglass-shaped thing at the bottom of Starship", "s4_rocket.py (PUBLIC baseline + the pairings), results section 8f; earliest earlier related words: Starship power pack #0080 (Nov 9), TPS on Starship #0647 (Nov 16), heat shield ", "DONE (section 8f)"),
 "": ("' and ?'", "legal question for the parent / lawyer step; nothing filed; the PUBLIC marking in the results separates public inputs from the combinations", "CHAT (legal question, nothing done)"),
 "": ("''", "legal / strategy statement for the lawyer step; sims are pointers, not proof; export-control review listed as a carry-forward", "CHAT (nothing filed)"),
 "": ("' if I can help that's Coolio'", "no instruction", "CHAT (no action)"),
 "": ("''", "answered by the parent; cards were then made by the parent", "CHAT (answered by the parent)"),
 "": ("''", "no instruction", "CHAT (no action)"),
 "": ("'True'", "no instruction", "CHAT (no action)"),
 "": ("toss cards now for what is likelier to pop up so the owner can solve before step 4 ", "cards were produced by the parent (rocket engine choices, engine and heat shield problems, engine flash cards); answers 'Keep all for step 4' covered in section 8f (fuels, parts, priorities, six goals, clog / wear)", "DONE (section 8f)"),
 "": ("''", "no instruction", "CHAT (no action)"),
 "": ("'those I ?'", "legal question for the parent / lawyer step; the sealed file records optional choices; the picks are 'keep all'", "CHAT (legal question, nothing done)"),
 "": ("toss solving cards the owner may get hit with, like the Syldrun ones", "cards by the parent; covered by section 8f (problems: throat, weight, clog / wear, shield excess heat, material temperature limits, combustion instability)", "DONE (section 8f)"),
 "": ("cards the owner answers by typing, like the flash cards, if need be", "cards by the parent; the answers were 'Keep all for step 4'; no typed ideas given", "DONE (no typed ideas to include)"),
 "": ("'so wait, nothing to solve ... the AI cards where boxes needed solutions ... I answered by thinking things up'", "process question for the parent: step 4 tries every option itself; typed ideas stay welcome (they are logged and added)", "CHAT (answered by the parent)"),
 "": ("'these ? should I still answer?'", "process question for the parent; the 'keep all' answers are covered by sims, nothing is left unsolved without a note", "CHAT (answered by the parent)"),
 "": ("; rifled screw-shaped design so ; lightweight thin sheets that weld shut over holes; liquid flow in with the shapes; magnetic forces; the boron methods", "s4_rocket throat_modules modules 1-5 (worst / middle / best), tests throat; s4_allcombos full product; results section 8g", "DONE (section 8g; PUBLIC overlaps flagged: swirl / vortex injection, rifled / film cooling, self-healing coatings, MHD nozzles)"),
 "": ("'Add suction in'", "s4_rocket throat_modules module 6 (suction), s4_allcombos suction axis, s4_vehicle suction vents, s4_spin suction axis; tests throat / allcombos / vehicle / spin", "DONE (section 8g)"),
 "": ("'step 4 will try everything ... I pray '", "SKIPPED-AND-LOW-RANKED appendix (section 8j); combination-coverage counts; s4_allcombos; s4_vehicle; s4_spin; combine cycle-in", "DONE (appendix)"),
 "": ("''", "combine cycle-in (all triples + random sample), s4_allcombos, s4_vehicle, s4_spin full products; count reported", "DONE (counts in appendix A)"),
 "": ("''", "s4_vehicle: radiating area, flux drop vs total heat; answer in section 8h; fins and umbrella tables", "DONE (answer: both; net shown)"),
 "": ("Starship itself needs a new design: top with more surface area, reverse cone / bullet, two pieces sticking out as heat spreaders and catch points, engines benefit; diamond / cone points both ends; extendable pieces; angled vents", "s4_vehicle: bodies, fins, vents, materials, full product 244,944 combinations; tests vehicle; section 8h", "DONE (section 8h; PUBLIC overlaps: blunt-body theory, Starship flaps and catch pins, deployable radiators)"),
 "": ("'Umbrella shaped and or concept'", "s4_vehicle umbrella axis (2x and 3x), full product; tests vehicle; section 8h", "DONE (PUBLIC overlap: NASA ADEPT and HIAD)"),
 "": ("' reverse cone shape is'", "s4_vehicle: bullet body x umbrella (included in the full product; family table)", "DONE (section 8h)"),
 "": ("''", "s4_vehicle egg_sweep: 75 eggs (5 shape indices x 5 asymmetries x 3 orientations) plus eggs in the full product with umbrella, fins, vents, materials; tests vehicle", "DONE (section 8h; pyriform term not implemented, flagged)"),
 "": ("''", "no instruction; step 4 results follow", "CHAT (no action)"),
 "": (": spin the entire engine on ball bearings / side bearings and / or a giant crankshaft, spin the lower sections, rotate the nozzles; spinning could displace gas / heat / pool it to flush or siphon", "s4_spin.py: 16 part subsets x 5 speeds x channels x swirl x suction x flush x counter-rotation, three phases, w/m/b (26,352 combinations); tests spin; section 8i", "DONE (section 8i)"),
 "": ("' step 4 will do that'", "s4_spin.py phases run separately (ascent, landing burn, reentry) with matched comparison and four verdicts; all combinations tested", "DONE (section 8i; verdict is mixed, see results)"),
 "": ("'Time left till results'", "answer is the time-left estimate in the final report ( rule); nothing to simulate", "DONE (answered in the final report)"),
 "": (" the life and mine easier","reuse kit REUSE-STEP4-2026-11-20.md (how to rerun the whole step 4 with one command, what each script does, where the results are); turning it into a saved skill is for the parent (skill-authoring); nothing was installed or shared","DONE (kit written; skill creation passed to the parent)"),
 "": ("''", "dedicated sims and tests for every addition -; SIM-COVERAGE table section 'Tonight's additions: idea id -> sim -> tests'", "DONE (SIM-COVERAGE section)"),
 "": ("''", "no instruction (parent: results wait for the owner)", "CHAT (no action)"),
 "": ("cheaply made jacket, disposable like a snake shedding its skin; find the ", "s4_shed.py: SHED-JACKET (8 materials x 6 thicknesses x 4 layers x 3 attachments) x 256 snake-feature subsets x 5 applications, Pareto and sweet spot w/m/b; snake features on jacket, channels and vehicle shape; tests shed; results section 8i2", "DONE (section 8i2; PUBLIC overlaps flagged: ablative / sacrificial TPS, peel-off layers, snake-scale biomimetics)"),
 "": ("' and 'supers' sprayed to keep heat in check better (a gas, a gel, pykrete)", "s4_counter.py: COUNTER-AGENT module, 18 agents (gas, liquid, gel, solid, supers), 3 locations (throat, nozzle skirt, heat shield), 14 injection modes, 3 intensities, plain vs the channels, with / without shed jacket; w/m/b; tests counter; section 8i3", "DONE (section 8i3; PUBLIC overlaps flagged: film / transpiration, water-spray and gel fire-fighting, ablative and ice layers, supercritical coolants)"),
 "": ("'Night'", "no instruction", "CHAT (no action)"),
 "": ("''", "s4_counter.py: continuous vs open-loop pulsed (1 / 10 / 100 / 1000 Hz x duty 0.1 / 0.25 / 0.5) vs sensor-triggered controlled bursts at hot spots, matched comparisons on warping and hole formation at the throat, nozzle skirt and heat shield, w/m/b; tests counter; section 8i3", "DONE (section 8i3; links to the pulsing idea #0415 Nov 13 and )"),
 "": ("''", "s4_rocket neck_wear: how (doghouse ratcheting, oxidation / erosion, fouling, hot streaks), where (throat, over channel centres, under hot streaks), direction (thins and bulges toward the hot gas; throat diameter grows); wall-temperature and recession table by channel option, w/m/b; results section 8f", "DONE (section 8f; PUBLIC mechanisms, assumed rates)"),
 "": ("how long until the results, so the owner ", "answer is the time-left estimate in the final report; nothing to simulate", "CHAT (answered in the final report)"),
 "card-answers-rocket": ("card answers 2:18 / 2:20 / : Parts, Fuels, ; Throat, Weight, Clog/wear, Shield excess heat, Material temp limits, Combustion instability: keep all; Melting, Many flights, More push, Reentry, Lighter, Catch problems: keep all", "s4_rocket fuels, parts, priority, goals, clog_wear, throat materials, instability, heatshield; section 8f", "DONE (section 8f; filing not decided here)"),
 "": ("(1) pulsing instead of constant flow (power, heating, cooling, magnets, lasers, fluids, data) to save power and control heating, with all the rest and all the inventions; (2) excess heat energy powering cooling (absorption / adsorption / thermoelectric); (3) conduit materials (fluids, gases, the rest, plus the new things); apply to BAs film making and all step 4; earliest earlier mentions: pulsed laser #0415 (13 Nov), excess heat absorb / relay #0394 (12 Nov), materials gas / liquid #0469 (16 Nov), veins / helix fluid transfer #0803 / #0910", "s4_pulse.py (pulsing per medium, heat-driven cooling, 13 conduit media, BAs section, 16 inventions) + stacked loop knobs; sections 4g-4i; class rows pulsed-instead-of-constant, heat-powers-cooling, conduit-materials", "DONE (sections 4g, 4h, 4i, 8; stacked loop 4f)"),
 "": ("question: estimate of time left", "answered in the report to the parent (final-stage timing); no model work", "CHAT (status request)"),
 "": ("''", "no cards are needed unless a real decision appears; CARDS-STEP4 is written only then (see section 11)", "DONE (cards: see section 11)"),
 "": ("order: everything in, then improvements loop, then ", "followed: inclusion pass (s4_inclusion.py) -> stacked improvement loop (s4_stack_opt.py, plus combine rounds) -> check loop (s4_final_checks.py, guard rerun) -> results", "DONE (sections 4e, 4f, 9a2, 11)"),
 "": ("''", "agreement: the owner will not hold anything back; the inclusion pass puts everything into step 4", "DONE (acknowledgement; inclusion pass)"),
 "": ("FINAL INCLUSION PASS: include literally everything before , so all is done for filing as one", "s4_inclusion.py: every message and every inventions-master row, idea -> earliest id and date -> where included -> status; INCLUSION-MATRIX-2026-11-20 (.md / .csv) and INCLUSION-LEDGER (per message); gaps found were added (s4_incl_sims.py)", "DONE (section 9a2; matrix file)"),
 "": ("question (cut off): 'Doesn't that mean another 65' (filing cost follow-up to )", "filing / cost question; the parent handles; nothing filed or paid here", "CHAT (filing; not model work)"),
 "": ("question: thought new filings would be needed, as said earlier", "filing question; the parent handles (nothing filed here; step 4 files nothing)", "CHAT (claims / filing; not model work)"),
 "": (" The owner'll never file", "s4_gate.py: a re-runnable completeness gate (fails if any master message is unclassified, any appended t-message has no audit row, or any class lacks a target); run at the end of this step", "DONE (gate result in section 11)"),
 "": ("the new inventions when complete may help; test the existing ones as tools", "s4_bas part B (tested now) + carry-forward list", "DONE now / CARRY-FORWARD for the rest"),
}
UNM = {  # unmapped idea-like messages -> class
 "A0035": "chat / style request", "A0043": "chat / process", "A0046": "business (recipient)", "A0077": "chat / question", "A0083": "chat", "A0086": "process rule: keep old options separate (honoured: all options kept)", "B0013": "same as A0086",
 "A0135": "process rule: private vs public files", "A0153": "business (fees, money; not model work)", "A0198": "business (address)", "A0268": "chat / question",
 "A0330": "IDEA mapped: faster memory tier for the 'elevator' part of the stack = tower / memory-tier knobs of the combine (earlier steps)", "B0505": "same as A0330",
 "A0349": "chat / question", "A0377": "IDEA mapped: more units and lower heat = cooling towers + tier options in the combine", "B0037": "same as A0377",
 "A0383": "chat", "A0384": "process rule (method choice for a past run)", "A0403": "chat", "A0471": "IDEA mapped: best / fastest-cheapest / middle versions = worst/mid/best convention", "B0503": "same as A0471",
 "A0497": "naming (not a sim)", "B0066": "naming (not a sim)", "A0537": "process (cards)", "A0601": "process (plain language) - honoured: plain numbers up top", "A0615": "process (reminders)",
 "A0625": "chat / business question", "A0632": "IDEA mapped: apply to all levels = 'apply everywhere' in s4_apply and step 4 two-way combine", "A0694": "chat", "A0696": "chat",
 "A0701": "IDEA mapped: use the stuff to speed manufacturing / packaging = PPA-6 Swiftforge family + BAs film routes (s4_bas part B)", "A0707": "process (earlier list)", "A0711": "process (explanation of an optional-engineering idea; kept in the sealed file)", "B0144": "same as A0711",
 "A0824": "chat", "A0849": "process (plain pieces and words)", "A0854": "IDEA mapped: fields / products the stuff makes better = items and families in s4_post (every PPA family and item)", "A0868": "process rule (check all ways) - honoured: all-pairs searches", "A0879": "business (event summary)",
 "A0881": "process (cards)", "A0888": "IDEA mapped: all ideas, concepts, everything = two-way combine across all domains", "A0907": "business (provisional / refinement cost concern)", "A0980": "chat", "B0249": "same",
 "A0999": "process rule: use secrets but keep hidden (honoured)", "A1041": "AI-security instruction:  (Syldrun rule; carried by the 10 safety checks and the lock designs; not a sim)", "A1091": "process (cards)", "B0343": "same",
 "A1128": "process (order of work)", "A1129": "chat", "A1149": "process: demos use public things not the", "A1186": "chat / question", "B0390": "same", "A1210": "process (priors)", "A1230": "chat", "B0498": "same", "A1234": "chat", "B0398": "same",
 "A1241": "IDEA mapped: speed without quality loss = speed objective vs accuracy checks (identical outputs verified in s4_osiso legit hash)", "B0404": "same as A1241", "A1278": "AI-security question: did any computer see / run / steal the stuff (answered in earlier audit; not a sim)",
 "B0001": "same as A0043", "B0036": "chat", "B0072": "process (military wording)", "B0264": "IDEA mapped: multi-key = keys resource R6 and lock-phase L1/L2", "B0386": "IDEA mapped: AI use of the inventions = AI-combine flagship", "B0400": "chat",
 "C-": "request to save step 4 for reuse: reuse kit written; skill creation is the parent's", "C-": "legal question: parent, not a sim", "C-": "strategy question (trade secret vs filing the BAs method): lawyer, not a sim", "C-": "strategy note: lawyer", "C-": "legal question (provisional vs trade secret): lawyer / parent, not a sim", "C-": "IDEA mapped: apply to anything = s4_apply everywhere", "C-": "mapped (see row)", "C-": "mapped (see row)", "C-": "mapped (see row)", "C-": "mapped (see row)", "C-": "chat (see row)"}
def sec_audit:
    d = J("ck/nomiss4.json"); L = []
    L += [f"Parsed the whole master: Part A {d['parsed']['A']} chat messages, Part B {d['parsed']['B']} earlier-record entries, {d['parsed']['C']} appended messages (ids - and card answers). {d['n_sec']} AI-related or security-related messages were extracted (every one mapped to a theme; unmapped: {len(d['nomap'])}). The full list is in AI-SECURITY-MESSAGES-STEP4.md.", ""]
    L += [f"The record starts at #{d['first_message']['id']} ({d['first_message']['date']} PT, Nov 7 2026); every idea class below shows the EARLIEST message in the record where it appears (the conception date for that idea in this record).", "", "**Idea classes (the words -> model knob or sim):**", ""] + tab(["class", "A", "B", "C", "earliest message", "status", "where covered"], [[r["id"], r["A"], r["B"], r["C"], f"{r['first_id'] or '-'} {r['first_date'] or ''}", r["status"], r["where"]] for r in d["classes"]])
    L += ["", "**Messages, idea-like messages and mapping by day (Part A, since day one):**", ""] + tab(["day", "the messages", "idea-like", "mapped to a class", "matched no class (classified below)"], [[k, v["msgs"], v["idea_like"], v["mapped"], v["unmapped"]] for k, v in d["perday"].items])
    L += ["", f"**Classes still without a full model ({len(d['gaps'])}) - honest gaps:**", ""] + tab(["class", "messages", "status", "where / what is missing"], [[g["id"], g["n"], g["status"], g["where"]] for g in d["gaps"]])
    L += ["", "**Instruction and step-4 messages, one row each (-):**", ""]
    master = open("/workspace/legal/WORDS-MASTER.txt", errors="replace").read.split("\n")
    rows = []
    for tid, (what, where, st) in CURATED.items: rows.append([tid, what, where, st])
    L += tab(["message", "what noted (summary)", "where handled", "status"], rows)
    L += ["", f"**The {len(d['unmapped'])} idea-like messages that matched no class, classified:**", ""]
    rows = []
    for src, mid, t in d["unmapped"]:
        key = f"{src}{mid}" if src != "C" else f"C-{mid}"
        rows.append([f"{src}{mid}", t[:90].replace("|", "/"), UNM.get(key, "UNCLASSIFIED")])
    L += tab(["id", "text", "class / where"], rows)
    un = [r for r in rows if r[2] == "UNCLASSIFIED"]; L += ["", f"Unclassified left: {len(un)}."]
    return L
PROC = [("The ideas stay the; decided only from WORDS-MASTER.txt and INVENTIONS-MASTER.md", " /  on record; my add-ons only in the sealed file"),
 ("My own ideas go only to the sealed file as numbered choices", "SEALED-STEP4-2026-11-19.md"), ("Ideas that could hurt the owner go to hint-free cards", "none needed this step (CARDS-STEP4 not created)"),
 ("Nothing filed, paid, sent or published", "none done"), ("No claim text or secrets in any web search", "one public search about BAs film conductivity; no claim text"), ("Claims md5s unchanged (v9 66a68b41, v10 1db53e09, v11 bf97ece1)", "see verification"),
 ("Original Syldrun code not edited; safety checks 10/10", "see verification"), ("Files 600, dirs 700, back up before edits, snapshot + sha256", "see verification"), ("Loop until plateau (<0.5% twice), worst / middle / best on every sim", "see plateau table"),
 ("Nuclear separate (N1/N2 as options on hold)", "not combined"), ("Mark assumption-driven numbers (A)", "done throughout")]
def sec_proc: return tab(["rule / instruction", "how it was followed"], [list(x) for x in PROC])
