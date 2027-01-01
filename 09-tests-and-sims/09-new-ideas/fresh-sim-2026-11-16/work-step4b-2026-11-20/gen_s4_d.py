"""step 4 report builders part D: throat modules (, ), all-combinations rocket run, vehicle-shape track (-), combine cycle-in, SKIPPED-AND-LOW-RANKED appendix (, )"""
import json, os, sys, csv, re
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
from gen_s4_a import J, f, pc, tab, CS
def short(x, n=60): return str(x)[:n]
def sec_throat:
    d = J("ck/rocket_results.json")
    if not d or "throat_modules" not in d: return ["(pending)"]
    T = d["throat_modules"]; L = ["**The throat ideas (, ):** tree / root / vein channels plus BAs, a rifled or helical swirl wall, thin self-sealing sheets with liquid fed through the channels, magnetic forces, the BAs making methods used to build the throat, and suction. Each is a module with worst / middle / best. PUBLIC overlaps are flagged in each note; the combinations stay the. Wear numbers are first-order (assumed rates), and the oxidation-only 'flights' are capped.", ""]
    names = list(T["mid"])
    for nm in names:
        mid = T["mid"][nm]; L += [f"**Module {nm}**", "", "PUBLIC overlap: " + mid["public"], ""]
        rows = list(mid["rows"])
        if nm.startswith("1 "):
            L += tab(["option", *[f"{c}: wall K, wear x, life x" for c in CS]], [[o, *[f"{T[c][nm]['rows'][o]['Twg_K']:.0f}, x{T[c][nm]['rows'][o]['wear_rate_x_plain']:.2f}, x{T[c][nm]['rows'][o]['relative_cycle_life']:.2f}" for c in CS]] for o in rows])
        elif nm.startswith("2 "):
            L += tab(["option", *[f"{c}: peak wall K, wear vs no swirl, thrust loss %" for c in CS]], [[o, *[(f"{T[c][nm]['rows'][o]['Twg_peak_K']:.0f}, x{T[c][nm]['rows'][o]['wear_vs_no_swirl_x']:.2f}, {T[c][nm]['rows'][o]['thrust_loss_pct']:.1f}" if 'swirl' in o else f"{T[c][nm]['rows'][o]['Twg_K']:.0f}, x{T[c][nm]['rows'][o]['wear_rate_x_plain']:.2f}, 0") for c in CS]] for o in rows]); L += ["", "Best swirl per case: " + "; ".join(f"{c}: {T[c][nm]['best_swirl']}" for c in CS) + "."]
        elif nm.startswith("3 "):
            L += tab(["sheet", *[f"{c}: seal ms / growth ms, wins" for c in CS]], [[o, *[f"{T[c][nm]['rows'][o]['seal_time_ms']:.2f} / {T[c][nm]['rows'][o]['hole_growth_time_to_leak_limit_ms']:.0f}, {'yes' if T[c][nm]['rows'][o]['seal_wins'] else 'no'}" for c in CS]] for o in rows if o.endswith("0.10 mm") or o.startswith("aluminium")])
            L += ["", "Sealing options that win in each case: " + "; ".join(f"{c}: {len(T[c][nm]['sealing_options'])} of {len(T[c][nm]['rows'])}" for c in CS) + f"; leak limit radius {T['mid'][nm]['leak_radius_limit_mm']:.2f} mm. Aluminium melts too close to the wall temperature and fails in worst and middle."]
        elif nm.startswith("4 "):
            L += tab(["setting", "interaction number", "Hall parameter", "heat flux cut %"], [[o, f"{v['interaction_number']:.4f}", f"{v['hall_parameter']:.2f}", f"{v['heat_flux_cut_pct']:.2f}"] for o, v in mid["rows"].items]); L += ["", f"Field needed for an interaction number of 1 with heavy seeding: {mid['field_needed_for_interaction_1_T']:.0f} T."]
        elif nm.startswith("5 "):
            L += tab(["item", *CS], [["BAs segments for one ring (50 mm)", *[str(T[c][nm]['rows']['seeded growth in a ported mold, 50 mm segments, ring of segments']['segments']) for c in CS]], ["furnace batches for one ring", *[str(T[c][nm]['rows']['seeded growth in a ported mold, 50 mm segments, ring of segments']['batches_for_one_ring']) for c in CS]], ["furnaces for a month of 40 rings", *[str(T[c][nm]['rows']['multi-chamber growth (parallel furnaces) for one engine set (33 engines + spares)']['furnaces_for_one_month']) for c in CS]], ["thermal-expansion strain with copper jacket (%)", *[f"{T[c][nm]['rows']['thermal-expansion mismatch of a BAs ring inside a copper-alloy jacket']['strain_pct_at_wall_temp']:.2f}" for c in CS]], ["throat wall K with the BAs ring + root channels", *[f"{T[c][nm]['rows']['resulting throat (root channels, BAs wall)']['Twg_K']:.0f}" for c in CS]]])
        elif nm.startswith("6 "):
            L += tab(["suction", *[f"{c}: wall K, flux cut %, Isp cost %" for c in CS]], [[o, *[f"{T[c][nm]['rows'][o]['Twg_K']:.0f}, {T[c][nm]['rows'][o]['heat_flux_cut_pct']:.1f}, {T[c][nm]['rows'][o]['isp_cost_pct']:.2f}" for c in CS]] for o in rows])
        L += ["", mid["note"] + ".", ""]
    return L
def sec_allcombos:
    d = J("ck/allcombos_results.json")
    if not d: return ["(pending)"]
    L = [f"**Every combination of the engine and throat options was tested (full product, nothing left out for volume): {d['total_configs_tested']:,} combinations across worst / middle / best** (channel shape x BAs x film x transpiration x self-sealing sheets x swirl x magnets x suction x thin wall x multi-chamber x chamber pressure x five system add-ons). Before this run only each idea alone and a few hand-picked stacks had been tested; the rest are cycled in under . Scores are first-order pointers (score = log-scaled wear gain x root of fatigue life x thrust kept x push x 1/sqrt(pump pressure drop) / mass); an infeasible wall scores 0.", ""]
    rows = []
    for c in CS:
        o = d["per_case"][c]; b = o["best"]; rows.append([c, f"{o['configs']:,}", f"{o['feasible']:,}", f"{o['infeasible']:,}", f"{o['beat_baseline']:,}", f"x{o['best_over_baseline']:.1f}", f"{b['channel']} | {b['bas']} | {b['film']} | {b['transp']} | {b['sheets']} | swirl {b['swirl']} | {b['magnets']} | {b['suction']} | wall {b['wall_mm']:.1f} mm | {b['chambers']} chambers | Pc x{b['pc_x']} | " + ", ".join(b['addons'])])
    L += tab(["case", "combinations", "feasible", "infeasible (wall too hot)", "beat the plain baseline", "best vs baseline", "best combination"], rows)
    L += ["", "**Top five in the middle case:**", ""] + tab(["score", "channel", "BAs", "film", "transpiration", "sheets", "swirl", "magnets", "suction", "wall mm", "chambers", "Pc x"], [[f"{t['score']:.1f}", short(t['channel'], 28), short(t['bas'], 22), short(t['film'], 12), short(t['transp'], 16), short(t['sheets'], 12), t['swirl'], short(t['magnets'], 12), short(t['suction'], 14), f"{t['wall_mm']:.1f}", t['chambers'], t['pc_x']] for t in d["per_case"]["mid"]["top10"][:5]])
    L += ["", "**Where each option stands (best score among the combinations that contain it, middle case; 'in top 100' counts the first hundred):**", ""]
    op = d["per_case"]["mid"]["options"]; tc = d["per_case"]["mid"]["top100_counts"]
    L += tab(["option", "combinations", "best score", "mean score", "in the best combination", "in top 100", *[f"best score {c}" for c in ("worst", "best")]], [[k, f"{v['configs']:,}", f"{v['best']:.1f}", f"{v['mean']:.1f}", "yes" if v["in_best"] else "no", tc.get(k, 0), *[f"{d['per_case'][c]['options'][k]['best']:.1f}" for c in ("worst", "best")]] for k, v in op.items])
    L += ["", "Every option appears in hundreds of thousands of tested combinations, so each of the ideas here was tested inside combinations, not only alone. Options that are not in the best combination are listed in the appendix with their scores.", ""]
    return L
def sec_vehicle:
    d = J("ck/vehicle_results.json")
    if not d: return ["(pending)"]
    E = d["exhaustive"]; L = ["**VEHICLE-SHAPE track ( new vehicle design;  umbrella;  umbrella on top of the bullet / reverse-cone shape;  egg shapes;  question 'does more surface area spread heat better or worse';  suction).** First-order re-entry heating with worst / middle / best. PUBLIC overlaps flagged below; the combinations stay the.", "", "**PUBLIC physics, stated honestly:**", ""] + [f"- {x}" for x in d["public"]]
    c = d["calib"]; L += ["", "Calibration: the baseline is a belly-first stainless cylinder (9 m x 50 m, 150 t, 300 m2 projected, Cd 1.3, nose radius 4.5 m). Peak flux " + ", ".join(f"{k} {c[k]['q_peak']/1e6:.1f} MW/m2" for k in CS) + "; the transient factor is set so the baseline surface peak equals the tile model's (middle 1767 K); the tile surface limit is 1920 K (+60 K with the 0.95 coating). The Sutton-Graves exponent is " + ", ".join(f"{k} {c[k]['exponent']}" for k in CS) + " (worst: the benefit of blunting is assumed weaker).", ""]
    L += ["**Answer to  (more surface area: better or worse?):** both. More radiating area lowers the equilibrium wall temperature (T falls as area^-1/4), and a bigger blunter face cuts the peak flux (about 1/sqrt(radius)); but a larger area also catches more total heat, and extra area that sits in the hot flow adds mass. Area that radiates in the shadow (fins, an umbrella's back side) is a clear win; area that faces the flow only helps through the flux drop. The tables below show the net.", ""]
    vd = d["vent_direction"]; L += ["**Vent direction (angle from the surface tangent pointing aft; forward-facing = 180):**", ""] + tab(["angle", *[f"{k}: flux cut" for k in CS]], [[a, *[f"{100*vd[k]['rows'][a]['heat_flux_reduction']:.0f}%" for k in CS]] for a in vd["mid"]["rows"]]) + ["", "Best angle: " + "; ".join(f"{k}: {vd[k]['best']}" for k in CS) + ". " + vd["mid"]["note"] + ".", ""]
    es = d["egg_sweep"]; L += [f"**Egg shapes, every egg (5 shape indices 0.60-1.00 x 5 asymmetries w/L 0.00-0.25 x 3 orientations = {es['mid']['n']} bodies, no umbrella, fins, vents or special materials):**", ""]
    L += tab(["orientation", *[f"{k}: best wall K (SI, w/L)" for k in CS]], [[o, *[f"{es[k]['best_by_orientation'][o]['Tmax_K']:.0f} ({es[k]['best_by_orientation'][o]['SI']}, {es[k]['best_by_orientation'][o]['wL']})" for k in CS]] for o in es["mid"]["best_by_orientation"]])
    L += ["", "Baseline cylinder wall: " + ", ".join(f"{k} {es[k]['baseline']['Tmax_K']:.0f} K" for k in CS) + ". Eggs that beat the baseline: " + ", ".join(f"{k} {es[k]['better_than_baseline']} of {es[k]['n']}" for k in CS) + "; feasible (wall under the limit): " + ", ".join(f"{k} {es[k]['feasible']}" for k in CS) + ". Blunt-end-forward and belly-first eggs beat pointed-end-forward in every case (a pointed pole has a small nose radius, so the flux concentrates); rounder eggs (SI near 1) win because they have the largest nose radius for the same volume.", ""]
    L += [f"**All combinations (nothing dropped for volume): {E['total_configs_tested']:,} combinations** = {E['bodies']} bodies x 3 fin options x 3 umbrella options x 7 vent options x 4 material stacks x heat to power x prisms, in worst / middle / best.", ""]
    L += ["**Honest limit on the umbrella ():** the baseline belly-first entry already presents about 450 m2 of area; a canopy twice the body diameter (about 254 m2) is SMALLER than that, so it raises the ballistic coefficient and does not help; only the 3x canopy (about 573 m2) beats the belly. The umbrella pays off mainly on bodies that enter nose-first (bullet, egg, cone), where it replaces a small nose area.", ""]
    rows = [[k, f"{E['per_case'][k]['configs']:,}", f"{E['per_case'][k]['feasible']:,}", f"{E['per_case'][k]['baseline']['Tmax_K']:.0f} K", f"{E['per_case'][k]['best']['Tmax_K']:.0f} K", short(E['per_case'][k]['best']['body'], 48), short(E['per_case'][k]['best']['umbrella'], 30), short(E['per_case'][k]['best']['vents'], 34), short(E['per_case'][k]['best']['materials'], 34), E['per_case'][k]['best']['heat_to_power'], E['per_case'][k]['best']['prisms']] for k in CS]
    L += tab(["case", "combinations", "feasible", "baseline wall", "best wall", "best body", "umbrella", "vents", "materials", "heat to power", "prisms"], rows)
    mid = E["per_case"]["mid"]; L += ["", "**Best result per body family (middle case):**", ""] + tab(["family", "combinations", "feasible", "best wall K", "best score", *[f"best score {k}" for k in ("worst", "best")]], [[fm, v["configs"], v["feasible"], f"{v['best']['Tmax_K']:.0f}", f"{v['best']['score']:.0f}", *[f"{E['per_case'][k]['families'][fm]['best']['score']:.0f}" for k in ("worst", "best")]] for fm, v in mid["families"].items])
    L += ["", "**Where each option stands (middle case; best score among combinations containing it, in-top-100 counts):**", ""] + tab(["option", "combinations", "best score", "mean score", "feasible", *[f"best {k}" for k in ("worst", "best")]], [[k, f"{v['configs']:,}", f"{v['best']:.0f}", f"{v['mean']:.0f}", f"{v['feasible']:,}", *[f"{E['per_case'][c]['options'][k]['best']:.0f}" for c in ("worst", "best")]] for k, v in mid["options"].items])
    L += ["", "Top-100 membership (middle case): " + ", ".join(f"{k} {v}" for k, v in sorted(mid["top100_counts"].items, key=lambda x: -x[1])) + f". Bodies appearing in the top 100: {mid['bodies_in_top100']}.", ""]
    fe = d["fin_engine"]; L += ["**Fins as heat spreaders and catch points, and the engine benefit:**", ""] + tab(["fin / material", *[f"{k}: relief of body heat %, fin edge K" for k in CS]], [[o, *[f"{fe[k]['rows'][o]['fin_relief_pct']:.1f}, {fe[k]['rows'][o]['T_fin_LE_K']:.0f}" for k in CS]] for o in fe["mid"]["rows"]]) + ["", f"Aft (engine section) heat soak assumed {', '.join(f'{k} {fe[k]['aft_heat_soak_MW']:.0f} MW' for k in CS)}. " + fe["mid"]["note"] + ".", ""]
    L += ["**Umbrella on top of the bullet / reverse-cone body ():** the combinations that pair the bullet body with each umbrella size are among the combinations above; the best bullet-plus-umbrella results are in the family table (family 'bullet'), and the umbrella removes the sharp-tip problem because the canopy sets the nose radius.", ""]
    return L
def sec_cycle:
    d = J("combine/ck/cycle_in.json")
    if not d: return ["(running: the combine cycle-in is not finished yet)"]
    rows = d["rows"]; cells = [x for r in rows.values for x in r.values]
    L = [f"**Combine space cycle-in (, ):** the full combine space has {d['space']:,} combinations; rounds 9-11 searched it with multi-start local search, an exhaustive product over seven knobs and all-pairs sweeps (never the whole space). Everything not tested for volume alone was cycled back in: **all triples of knob values from the final best (swept until stable), plus a uniform random sample of the whole space, in every one of {len(rows)} workload / tier / objective jobs x 3 cases = {len(cells)} cells; {d['total_evals']:,} evaluations in total.**", ""]
    gains = [x["triples_gain_pct"] for x in cells]; beat = sum(x["random_beating_r11"] for x in cells); nrand = sum(x["random_valid"] for x in cells); bm = max(x["best_random_vs_r11_pct"] for x in cells)
    L += tab(["measure", "value"], [["cells where all-triples beat the round-11 best", str(sum(1 for g in gains if g > 1e-9))], ["largest all-triples gain", f"{max(gains):.4f}%"], ["random samples scored (valid)", f"{nrand:,}"], ["random samples that beat the round-11 best", f"{beat:,}"], ["best random sample vs round-11 best (largest over cells)", f"{bm:.4f}%"]])
    L += ["", "Reading: if no triple or random sample beats the round-11 best, the plateau holds under the larger test; any sample that did beat it is listed in ck/cycle_in.json with its knob values and would be adopted. This is strong evidence, not a proof that the global best is found (all quadruples and the full space are not enumerated).", ""]
    return L
def coverage_map:
    """each matrix row -> the tested combination(s) it appears in"""
    try: R = list(csv.DictReader(open(W + "/INCLUSION-MATRIX-2026-11-20.csv")))
    except Exception: return None
    MAP = [("combine rounds", "combine r9-r11 + cycle-in (triples, random sample)"), ("s4_incl_sims", "stack subsets (2^16)"), ("s4_stack_opt", "stack subsets (2^16)"), ("s4_flow", "stack subsets (2^16)"), ("s4_heatlight", "stack subsets (2^16)"), ("s4_channels", "stack subsets (2^16)"), ("s4_pulse", "stack subsets (2^16)"), ("s4_enable", "combine flagship enablers"), ("s4_bas", "film-package option combinations (s4_bas)"), ("s4_film", "film-wrap parameter grid"), ("s4_post", "availability option sets R0-R6"), ("s4_reverse", "security vote / layer combinations"), ("s4_rocket", "rocket all-combinations"), ("s4_vehicle", "vehicle all-combinations"), ("s4_growth", "BAs-making chain"), ("s4_fill", "BAs-making chain"), ("s4_vessel", "BAs-making chain"), ("s4_mold", "BAs-making chain"), ("s4_extra_sims", "BAs-making chain"), ("V2 sims", "combine plug-ins (v2sims)"), ("Syldrun lane", "Syldrun lane stack tests"), ("derating", "combine tier cap"), ("final_audit", "combine tier cap"), ("s4_apply", "combine security option"), ("s4_options", "security option sets"), ("s4_sic", "security option sets"), ("lockphase", "security option sets")]
    tot = 0; inc = 0; byt = {}; none = []
    for r in R:
        if r["kind"] == "standing rule": continue
        tot += 1; tests = sorted({t for k, t in MAP if k in r["sims"]})
        if tests: inc += 1
        else: none.append(r)
        for t in tests: byt[t] = byt.get(t, 0) + 1
    return dict(rows=tot, in_combination=inc, by_test=byt, untested=[(r["kind"], r["idea"][:70], r["coverage_status"][:30]) for r in none])
def sec_appendix:
    L = ["**What this is.** project (): ''. project (): ''. So: (1) anything left out only for volume was cycled back in and tested (section 'Cycled back in' below); (2) anything dropped after testing because it scored badly is listed here with its scores, so the owner can bring any of it back. Nothing is silently dropped.", ""]
    cm = coverage_map; cy = J("combine/ck/cycle_in.json"); ac = J("ck/allcombos_results.json"); ve = J("ck/vehicle_results.json"); so = J("ck/stack_opt.json")
    L += ["### A. Cycled back in and tested (volume only)", ""]
    rows = [["combine space (3.6e10 combinations)", "local search + exhaustive 7-knob product + all-pairs; never the whole space", "all triples from the best (until stable) + uniform random sample, every job and case", (f"{cy['total_evals']:,} evaluations" if cy else "running")],
            ["engine and throat options (, )", "each idea alone and a few hand-picked stacks", "full product of 12 option axes", (f"{ac['total_configs_tested']:,} combinations" if ac else "pending")],
            ["vehicle shapes (-)", "new track", "full product of 81 bodies x fins x umbrella x vents x materials x heat to power x prisms", (f"{ve['exhaustive']['total_configs_tested']:,} combinations" if ve else "pending")],
            ["energy-stack knobs (16 inventions, )", "already exhaustive", "2^16 subsets checked against ascent", "65,536 subsets per case (no change)"]]
    L += tab(["family", "before", "cycled back in", "tested"], rows)
    n_cyc = (cy["total_evals"] if cy else 0) + (ac["total_configs_tested"] if ac else 0) + (ve["exhaustive"]["total_configs_tested"] if ve else 0)
    L += ["", f"**Cycled back in and tested: {n_cyc:,} combinations / evaluations (every one scored in worst, middle and best where the family has cases).**", ""]
    L += ["### B. Combination coverage of the ideas (: each idea appears in at least one tested combination)", ""]
    if cm:
        L += [f"Of {cm['rows']} inclusion-matrix rows (ideas, materials, inventions, decisions, sweep items, rocket and vehicle rows; the 30 standing rules are checks, not ideas), **{cm['in_combination']} appear in at least one tested combination**; {cm['rows']-cm['in_combination']} do not and are listed below with the reason.", ""] + tab(["combination test", "matrix rows that appear in it"], [[k, v] for k, v in sorted(cm["by_test"].items, key=lambda x: -x[1])])
        L += ["", "Rows with no combination test (honest list):", ""] + (tab(["kind", "row", "status"], [list(x) for x in cm["untested"]]) if cm["untested"] else ["(none)"])
    else: L += ["(matrix pending)"]
    L += ["", "### C. Dropped after testing (low-ranked), with scores", ""]
    if so:
        rows = []
        for dn in list(so)[:1]:
            for c in CS:
                rows.append([dn, c, ", ".join(so[dn][c].get("dropped", [])), f"{100*so[dn][c]['cut_best_subset']:.1f}% (best subset) vs {100*so[dn][c]['cut_all_on']:.1f}% (all on)"])
        L += ["Energy-stack knobs left out of the best subset (the best subset beats 'all on' because of costs and overlaps; the dropped knobs still help alone):", ""] + tab(["design", "case", "knobs dropped", "cut in outside energy"], rows) + [""]
    if ac:
        for c in CS:
            op = ac["per_case"][c]["options"]; low = sorted(op.items, key=lambda x: x[1]["best"])[:8]
            L += [f"Engine / throat options with the lowest best score ({c}): " + "; ".join(f"{k} ({v['best']:.1f}, {v['feasible']:,}/{v['configs']:,} feasible)" for k, v in low) + ".", ""]
            L += [f"Worst five feasible engine / throat combinations ({c}): " + "; ".join(f"{t['score']:.2f}: {short(t['channel'],14)}/{short(t['bas'],10)}/swirl {t['swirl']}/{short(t['magnets'],8)}/wall {t['wall_mm']:.1f}/{t['chambers']}ch/Pc x{t['pc_x']}" for t in ac["per_case"][c]["worst_feasible"]) + f". Infeasible (wall too hot): {ac['per_case'][c]['infeasible']:,} of {ac['per_case'][c]['configs']:,}.", ""]
    if ve:
        E = ve["exhaustive"]
        for c in CS:
            fm = E["per_case"][c]["families"]; low = sorted(fm.items, key=lambda x: x[1]["best"]["score"])[:4]
            L += [f"Vehicle body families by best score, lowest first ({c}): " + "; ".join(f"{k} ({v['best']['score']:.0f}, feasible {v['feasible']}/{v['configs']})" for k, v in low) + ".", ""]
            op = E["per_case"][c]["options"]; low = sorted(op.items, key=lambda x: x[1]["best"])[:6]
            L += [f"Vehicle options with the lowest best score ({c}): " + "; ".join(f"{k[:60]} ({v['best']:.0f})" for k, v in low) + ".", ""]
        es = ve["egg_sweep"]
        L += ["Eggs that lose to the plain baseline (no extras): " + ", ".join(f"{c} {es[c]['n']-es[c]['better_than_baseline']} of {es[c]['n']}" for c in CS) + " (mostly pointed-end-forward and elongated ones); all are in ck/vehicle_results.json with scores.", ""]
    L += ["Other families with ranked options (all tested, lower-ranked ones kept in their sections): fuels (section 8f), channel shapes (8f), throat materials (8f), vessel architectures (8d), mold materials and routes (8e), gap fillers (8c), seed sizes (8e), growth recipes (8b), swirl numbers and sheet metals (8f). Each table lists every option with its worst / middle / best numbers.", ""]
    return L
def sec_spin:
    d = J("ck/spin_results.json")
    if not d: return ["(pending)"]
    L = [f"**SPIN module (: spin the whole engine on side bearings and / or a central crankshaft, spin the lower sections, rotate the nozzles, to displace gas / heat and flush or siphon; : '').** Ascent, landing burn and reentry run separately; every combination of the four spinning parts (16 subsets), five speeds, three channel shapes, wall swirl, suction, flush / siphon and counter-rotation is tested: {d['total_configs']:,} combinations in worst / middle / best. Score 1.0 = the same engine without spin in that phase.", "", "PUBLIC overlap: " + d["public"][0], "", "The: " + d["public"][1], ""]
    rows = []
    for c in CS:
        o = d["per_case"][c]
        for ph in ("ascent", "landing", "reentry"):
            p = o["per_phase"][ph]; b = p["best_spun"]; rows.append([c, ph, f"{p['spun_beating_baseline']:,} of {p['spun']:,}", f"{p['mean_spun']:.2f}", f"{b['score']:.2f}", " + ".join(x.split(' ')[0] if False else x for x in b["parts"]), b["rpm"], short(b["channels"], 22), f"swirl {b['wall_swirl']}, suction {b['suction']}, flush {b['flush']}, counter {b['counter_rotate']}"])
    L += tab(["case", "phase", "spinning combinations that beat no-spin", "mean score", "best score", "best combination (parts)", "rpm", "channels", "extras"], rows)
    L += ["", "**Test of the hypothesis (spin works better going up than landing), matched configuration by configuration:**", ""]
    L += tab(["case", "ascent beats landing (same configuration)", "mean score ascent / landing / reentry", "best ascent / landing / reentry", "per-flight benefit (ascent carries 85% of the burn time, landing 15%): ascent wins", "verdicts: per configuration / mean / best case / per flight"],
             [[c, f"{d['per_case'][c]['ascent_beats_landing']:,} of {d['per_case'][c]['matched']:,}", f"{d['per_case'][c]['mean_ascent']:.2f} / {d['per_case'][c]['mean_landing']:.2f} / {d['per_case'][c]['mean_reentry']:.2f}", f"{d['per_case'][c]['best_ascent']:.2f} / {d['per_case'][c]['best_landing']:.2f} / {d['per_case'][c]['best_reentry']:.2f}", f"{d['per_case'][c]['weighted_ascent_beats_landing']:,} of {d['per_case'][c]['matched']:,}", " / ".join("yes" if d['per_case'][c][k] else "no" for k in ("hypothesis_holds_per_config", "hypothesis_holds_mean", "hypothesis_holds_best", "hypothesis_holds_per_flight"))] for c in CS])
    L += ["", "Reading (honest): spin helps most where the gas moves slowly (chamber, low throttle), so the per-run effect is similar or slightly larger on the landing burn; but ascent carries most of the burn time and wear, so per flight the ascent benefit is far larger (middle and best cases), and the landing burn needs the spin stopped for the catch, which cuts its score. In the worst case spin on average does not help (the extra bearings and gyroscopic penalty outweigh the small gas and heat effect). The hypothesis therefore holds per flight in the middle and best cases, not in the worst, and not for the single best configuration.", "",
          "Which part and speed: best score by speed (middle, ascent): " + ", ".join(f"{k} rpm {v:.2f}" for k, v in d["per_case"]["mid"]["per_phase"]["ascent"]["by_rpm"].items) + "; by part: " + ", ".join(f"{k} {v:.2f}" for k, v in d["per_case"]["mid"]["per_phase"]["ascent"]["by_part"].items) + ". Rotating only the nozzle wins because it has the smallest moment of inertia (small gyroscopic and spin-up cost); spinning the whole engine costs 8x more inertia for a similar gas effect.", ""]
    return L
def sec_counter:
    d = J("ck/counter_results.json")
    if not d: return ["(pending)"]
    L = [f"**COUNTER-AGENT module (: counter agents, gas / liquid / solid / 'supers', sprayed or injected to keep heat in check, like a gas, a gel, pykrete) with PULSED / CONTROLLED-BURST injection (: 'in controlled bursts ... ').** Links to the earlier words: pykrete (#0261 ) and '' (#0308 ), pulsing the laser instead of continuous (#0415 ), superfluids (#0924) and supersolids / supergases (#0925) on , and  (pulsing instead of constant flow). Locations: throat, nozzle skirt, heat shield. Every combination of {len(d['agents'])} agents x {len(d['modes'])} injection modes (continuous; open-loop pulses at 1 / 10 / 100 / 1000 Hz x duty 0.1 / 0.25 / 0.5; sensor-triggered controlled bursts at the hot spots) x 3 intensities x plain vs the tree / vein channels x with / without the shed jacket x 3 locations x worst / middle / best = {d['total_configs']:,} combinations, nothing sampled. Pulsed and continuous use the SAME mean amount of agent (the controlled-burst mode uses 30% of it, aimed at the hot spots) so the comparison is fair. (A) values: agent heat-sink and persistence numbers, hot-spot excess, utilisation, detection probability and latency, hole-formation activation energy 150 kJ/mol; PUBLIC pieces: film / transpiration cooling blowing law, latent-heat sinks, wall thermal time constant, Arrhenius-type damage, cycling damage.", "",
         "**Wall response times (why pulse speed matters):** " + ", ".join(f"{k}: {d['per_loc'][k]['mid']['by_freq']['1 Hz']['tau_wall_s']*1000:,.1f} ms" for k in d["per_loc"]) + ". A burst train much faster than the wall time constant is averaged out by the wall; slower bursts make the wall swing hot and cool (warping and fatigue).", ""]
    rows = []
    for loc in d["per_loc"]:
        for c in CS:
            o = d["per_loc"][loc][c]; b = o["best_practical"]; bc = o["best_continuous"]; bp = o["best_pulsed"]; bk = o["best_controlled"]
            f = lambda t: "none" if not t else f"{t['agent'].split(' (')[0]}, {t['mode'].replace('open-loop pulses ','pulses ').replace('sensor-triggered controlled bursts at the hot spots','controlled bursts')}, x{t['intensity']}, holes {t['hole_rate_x']:.3g}x, warp {t['warp_x']:.2f}x, {t['mass_kg']:,.0f} kg"
            rows.append([loc, c, f"{o['effective']:,}/{o['configs']:,}", f(b), f(bc), f(bp), f(bk)])
    L += ["**Best practical option per location and case (hazardous lithium excluded; score = hole rate x warp x (1 + agent mass / 1 t); hole and warp are relative to the same part with no agent):**", ""] + tab(["location", "case", "effective / tested", "best overall", "best continuous", "best open-loop pulsed", "best controlled bursts"], rows)
    L += ["", "**Does pulsing slow warping and holes? Matched comparison with continuous (same agent, intensity, channels, jacket). Share of pulsed combinations that beat continuous on holes / on warping, and the controlled bursts:**", ""]
    rows = []
    for loc in d["per_loc"]:
        for c in CS:
            o = d["per_loc"][loc][c]["compare"]; a = o["open-loop pulses"]; k = o["controlled bursts"]
            rows.append([loc, c, f"{a['better_hole']/a['n']*100:.0f}% / {a['better_warp']/a['n']*100:.0f}%", f"{k['better_hole']/k['n']*100:.0f}% / {k['better_warp']/k['n']*100:.0f}%"])
    L += tab(["location", "case", "open-loop pulses better (holes / warping)", "controlled bursts better (holes / warping)"], rows)
    L += ["", "**By pulse frequency (middle case; median ratio of pulsed to continuous, holes / warping; 1.0 = same, above 1 = pulsing is worse):**", ""]
    rows = []
    for loc in d["per_loc"]:
        bf = d["per_loc"][loc]["mid"]["by_freq"]; rows.append([loc] + [f"{bf[k]['mean_hole_vs_continuous']:.2f} / {bf[k]['mean_warp_vs_continuous']:.2f}" for k in ("1 Hz", "10 Hz", "100 Hz", "1000 Hz")])
    L += tab(["location", "1 Hz", "10 Hz", "100 Hz", "1000 Hz"], rows)
    L += ["", "**By agent type (middle case, open-loop pulses vs continuous; share of pulsed combinations that beat continuous on holes):**", ""]
    rows = []
    for loc in d["per_loc"]:
        bp_ = d["per_loc"][loc]["mid"]["by_phase"]; rows.append([loc] + [f"{bp_[p]['better_hole_share']*100:.0f}% (x{bp_[p]['mean_hole_vs_continuous']:.2f})" for p in ("gas", "liquid", "gel", "solid", "super")])
    L += tab(["location", "gas", "liquid", "gel", "solid (pykrete, powders)", "supers"], rows)
    L += ["", "**Honest reading:** (1) at the same average amount of agent, open-loop pulsing is usually NOT better than continuous injection: the blowing law is convex, so the same agent in bursts shields less on average, and at the throat (wall time constant a few milliseconds) bursts slower than about 100 Hz make the wall swing and raise warping and hole rates; only 1000 Hz is close to continuous. (2) It helps most with layer-forming agents (gels, pykrete, powders) whose layer survives between bursts, so pulsing saves agent and keeps the lines from clogging or freezing; at the heat shield, where the tile time constant is minutes, any pulse rate is averaged out. (3) Sensor-triggered bursts aimed at the hot spots (the 'controlled bursts') win more often, since the agent goes where holes start, but they depend on detection and valve speed fast enough for the wall time constant: strong at the heat shield, weak at the throat in the worst case. (4) Lithium-type metal vapour scores best but is hazardous and is excluded from the practical pick; superfluid helium works only near 2 K and supersolids have no engineering data (listed, not credited). (5) Limits: many winners sit at the model floor (hole rate 0.001x = other wear paths dominate), and the agent masses of the top picks are tons to hundreds of tons per flight (nozzle skirt and heat shield areas are large), which is impractical for a vehicle; the ranking therefore says which TYPE and MODE of injection helps, not that these amounts should be flown. A mass-limited design pass is the next test. PUBLIC: pulsed / burst film cooling, spray cooling and gel fire-fighting, ice-composite and ablative layers, supercritical coolants.", "",
          "**Appendix link:** every combination here was tested; those that scored badly are listed by the SKIPPED-AND-LOW-RANKED appendix pointer to ck/counter_results.json (worst5 and by_agent tables), none was sampled out.", ""]
    return L
def sec_shed:
    d = J("ck/shed_results.json")
    if not d: return ["(pending)"]
    L = [f"**SHED-JACKET and SNAKE-DESIGN modules (: a cheaply made jacket, disposable like a snake shedding its skin; find the sweet spot between cost, weight and effectiveness; add all snake designs).** Applications: heat shield, nozzle skirt, throat, fin leading edge, catch-arm / pad surface, plus the snake features on the vehicle shape. Every combination of 8 materials x 6 thicknesses x 4 layer counts x 3 attachments x 256 snake-feature subsets x 5 applications x 3 cases is scored: **{d['total_configs']:,} combinations.** Effectiveness = share of the heat load kept off the structure under the jacket, capped at 1.0 (insulation x survival of the jacket through the flight x snake-feature gains); cost = material plus handling per flight (the jacket is replaced each flight; layered shedding replaces only the damaged layers); weight = jacket mass.", "", "PUBLIC overlap: " + d["public"][0], "", "The: " + d["public"][1], ""]
    L += ["**Sweet spot (knee of the Pareto front: nearest to cheap, light and effective, among jackets that are at least half as effective as the best), worst / middle / best:**", ""]
    rows = []
    for app in d["per_app"]:
        for c in CS:
            o = d["per_app"][app][c]; s = o["sweet_spot"]; rows.append([app, c, f"{o['configs']:,}", o["pareto"], f"{s['material']} {s['thickness_mm']:.1f} mm x {s['layers']}, {s['attachment'][:14]}", f"${s['cost_per_flight']:,.0f}", f"{s['weight_kg']:,.0f} kg", f"{s['effectiveness']:.2f}", ", ".join(x.split(" (")[0] for x in s["snake"]) or "none", f"{o['max_eff']:.2f}"])
    L += tab(["application", "case", "combinations", "Pareto front size", "sweet-spot jacket", "cost per flight", "weight", "effectiveness", "snake features used", "best possible effectiveness"], rows)
    L += ["", "**Honest reading:** a throwaway jacket works well where the heat flux is moderate (heat shield, catch-arm / pad surface, nozzle skirt where the cooled wall under it carries the load); on the fin leading edge it works only with thick layered cork-type jackets; on the throat (100-200 MW/m2) thin jackets cannot survive a 185 s burn in the worst and middle cases (effectiveness under 0.3), and only the best case with a coated foil reaches about 0.5. So the jacket is a shield, pad and skirt idea, not a throat idea. Costs and weights are model numbers (assumed material prices and handling costs).", ""]
    L += ["**Cheapest effective and lightest effective jackets (middle case):**", ""] + tab(["application", "cheapest effective", "lightest effective", "best effectiveness"], [[app, f"{d['per_app'][app]['mid']['cheapest_effective']['material']} {d['per_app'][app]['mid']['cheapest_effective']['thickness_mm']:.1f} mm x {d['per_app'][app]['mid']['cheapest_effective']['layers']}: ${d['per_app'][app]['mid']['cheapest_effective']['cost_per_flight']:,.0f}", f"{d['per_app'][app]['mid']['lightest_effective']['material']} {d['per_app'][app]['mid']['lightest_effective']['thickness_mm']:.1f} mm x {d['per_app'][app]['mid']['lightest_effective']['layers']}: {d['per_app'][app]['mid']['lightest_effective']['weight_kg']:,.0f} kg", f"{d['per_app'][app]['mid']['best_effectiveness']['effectiveness']:.2f}"] for app in d["per_app"]])
    L += ["", "**Snake designs, one by one (heat shield, middle case; best / mean effectiveness among the combinations that use the feature, mean cost, share of the Pareto front that uses it):**", ""]
    fv = d["per_app"]["heat shield"]["mid"]["features"]; L += tab(["snake feature (public biology)", "best effectiveness", "mean effectiveness", "mean cost per flight", "mean weight kg", "share of Pareto front"], [[k, f"{v['best_eff']:.2f}", f"{v['mean_eff']:.2f}", f"${v['mean_cost']:,.0f}", f"{v['mean_weight']:,.0f}", f"{100*v['in_pareto_share']:.0f}%"] for k, v in fv.items])
    L += ["", "Same table for the nozzle skirt and the throat (mean effectiveness; middle case): " + "; ".join(f"{k}: skirt {d['per_app']['nozzle skirt']['mid']['features'][k]['mean_eff']:.2f}, throat {d['per_app']['throat']['mid']['features'][k]['mean_eff']:.2f}" for k in d["per_app"]["heat shield"]["mid"]["features"]) + ".", "", "How each snake feature is used: overlapping scales cut gap / edge heating (shingled tiles and jacket edges); belly scutes give grip for catch pins and handling (fins, catch-arm); microtexture cuts erosion and friction wear; layered shedding lets only the damaged outer layer be shed (the main cost saver); pit organs are cheap infrared hot-spot sensors (early breach warning, reliability gain); undulation is a flexing jacket and serpentine channels (strain relief, mixing); coiling is a spiral wrap and coiled channels (surface area, mixing); sidewinding is alternating contact patches or roll that spread the wear and average the hot side. All effect sizes are assumed.", ""]
    vs = d["vehicle_snake"]; L += ["**Snake features on the vehicle shape (scales + roll averaging) and snake-like bodies:**", ""] + tab(["body", *[f"{c}: wall K, with snake features, margin K" for c in CS]], [[b, *[f"{vs[c]['rows'][b]['Tmax_K']:.0f}, {vs[c]['rows'][b]['Tmax_with_scales_and_roll_K']:.0f}, {vs[c]['rows'][b]['margin_with_snake_K']:.0f}" for c in CS]] for b in vs["mid"]["rows"]]) + ["", vs["mid"]["note"] + ".", ""]
    return L
