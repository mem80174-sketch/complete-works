#!/usr/bin/env python3
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, "hybrid_grip_results.json")))
D = R["designs"]; rec = R["recommended_winner"]; H = R["anthropometry"]["design_hands"]
M = R["anthropometry"]["pooled_marginal_percentiles"]
def row(n):
    m = D[n]["metric_scores"]
    return "| %s | %.2f | %.1f | %.1f | %.1f | %.1f | %.1f | %.1f |" % (n, D[n]["composite"], m["wrist"], m["thumb"], m["fingers"], m["fatigue"], m["dock"], m["panel"])
L = []
A = L.append
A("# Morph Controller Ergonomic Hybrid Grip Study")
A("Saturday Dec 12, 2026. Private concept study, modeled screening only, not a filing and not a prototype test.")
A("Scope: commercial game controller ergonomics only (grip shape, angles, reach). No weapon mechanics.")
A("Tags: [PUBLISHED] published data or limits, [MODELED] model output, [DERIVED] computed from other values, [ASSUMED] modeling assumption.")
A("")
A("## Locked inputs reflected")
A("- 32 dedicated button inputs: 2 brushed platinum triggers + 2 brushed platinum bumpers + 16 mirrored ring buttons + 8 satin-nickel grip buttons (4 per grip) + 4 under-stick utility buttons = 32 (project, Dec 12, 2026).")
A("- 2 non-clickable rigid-Z precision thumbsticks (no L3/R3). This removes accidental stick clicks, protects the stick gimbals from axial shock, and removes Z-play for tighter precision. L3/R3 functions map to grip or ring buttons.")
A("- Pointer alternation (project): on each grip the index finger handles the trigger, the bumper, and can alternate onto the upper grip button as each game and player mapping dictates, while middle, ring, and pinky stay on the lower three grip buttons.")
A("- Ring: r 17.75-29.75 mm, centerline 23.75 mm, 1.0 mm seams, raised concave outer lip +1.1 mm, flat-top 12-6 Cybercab Gold hex on button 1. Morph halves 138 g each.")
A("- the hand-drawn sketch () was a private attachment this run could not open; the sketch geometry was taken from the written description in chat (forward-angled contoured handle grips with scallops, tighter spacing, upper sections curving inward into an arched bridge, triggers on the forward shoulder, thumb pods facing the player).")
A("")
A("## Hand baselines (ANSUR II public-use files, pooled male + female)")
A("Source: %s [PUBLISHED]." % R["anthropometry"]["source"])
A("")
A("| Percentile | Hand length mm | Hand breadth mm | Palm length mm | Design-hand breadth mm | Design-hand palm length mm |")
A("|---|---|---|---|---|---|")
for p in ("5", "50", "95"):
    h = H["p" + p]
    A("| %s | %.1f | %.1f | %.1f | %.1f | %.1f |" % (p, M[p]["handlength"], M[p]["handbreadth"], M[p]["palmlength"], h["hand_breadth"], h["palm_length"]))
A("")
A("Design hands use the pooled hand-length percentile and the median breadth and palm length of subjects within 1.0 mm of it [DERIVED]. Finger and thumb lengths use assumed ratios of those measures [ASSUMED].")
A("")
A("## Method")
A("- Six metrics, weighted: wrist neutrality (ulnar deviation, extension, pronation) %.2f; thumb reach uniformity across the 8 ring wedges %.2f; 4-finger grip-button wrap + index trigger vector + pointer alternation %.2f; 3-hour torque/fatigue %.2f; Morph handheld docking %.2f; grip-panel modularity %.2f." % tuple(R["weights"][k] for k in ("wrist", "thumb", "fingers", "fatigue", "dock", "panel")))
A("- Every body was scored with the 8-button ring fitted, so thumb reach compares grip forms on the same ring task.")
A("- Layout C sweep: %d cases across bridge (fixed, accordion), grip rake 14-24 deg, inter-grip spacing 88-132 mm, inward V 0-35 deg, roll 0-25 deg, face tilt toward player 0-28 deg, panel thickness 1-4 mm, each scored on 5th, 50th, and 95th percentile hands." % R["sweep"]["n_cases"])
A("- First-pass thumb model measured distance from the thumb base and collapsed to near 0 for all designs; it was replaced by a tip-sweep effort model from the stick rest before these results. The earlier script is kept as hybrid_grip_sim_v1_buggy_thumb.py for trace only.")
A("")
A("## Ranking (composite, 0-100)")
A("| Design | Composite | Wrist | Thumb | Grip/trigger/pointer | Fatigue | Docking | Panels |")
A("|---|---|---|---|---|---|---|---|")
for r in R["ranking"]:
    A(row(r["name"]))
A("")
A("## Winning hybrid (modeled)")
W = D["Layout C sweep best (overall)"]
A("Winner: the arched handle-grip sketch with the Layout C optimized thumb pods on a fixed compound-cant bridge. Composite %.2f [MODELED]." % W["composite"])
A("")
A("| Parameter | Recommended | Note |")
A("|---|---|---|")
A("| Grip rake | %.1f deg | best at 19 deg across the sweep; matches the CZ/SIG-style palm-swell archetype |" % rec["grip_rake_deg"])
A("| Inter-grip spacing | %.1f mm center to center | tie plateau %.0f-%.0f mm (within 0.01 composite); sweep's first pick was the %.0f mm edge, so 100 mm is chosen inside the plateau |" % (rec["recommended_inter_grip_spacing_mm"], rec["spacing_tie_plateau_mm"][0], rec["spacing_tie_plateau_mm"][1], rec["sweep_reported_spacing_mm"]))
A("| Inward V cant | %.1f deg | Layout A range 10-35 deg |" % rec["inward_v_cant_deg"])
A("| Pod roll | %.1f deg | roll adds little once the V cant is set |" % rec["roll_deg"])
A("| Face tilt toward player | %.1f deg | |" % rec["face_tilt_toward_player_deg"])
A("| Inward bridge turn | %.1f deg per side | [DERIVED] from grip spacing %.0f mm to stick spacing 80.0 mm over an assumed %.0f mm rise |" % (rec["inward_bridge_turn_deg_per_side"], rec["recommended_inter_grip_spacing_mm"], rec["bridge_rise_assumed_mm"]))
A("| Removable grip panels | 3.0-4.0 mm | covers the 5th to 95th optimal grip diameter span of 5.4 mm |")
A("| Grip equivalent width | %.1f mm | [DERIVED] from 124 mm grip circumference |" % rec["grip_equivalent_width_mm"])
A("| Bridge | fixed compound-cant | accordion scored lower, see docking |")
A("")
A("Winner metric scores: " + ", ".join("%s %.1f" % (k, v) for k, v in W["metric_scores"].items()) + " [MODELED].")
A("")
A("### Thumb layout comparison")
for n in ("Layout A best in sweep", "Layout B best in sweep", "project Sketch Fixed-Cant", "project Sketch Accordion-Tilt"):
    m = D[n]["metric_scores"]; p = D[n]["params"]
    A("- %s: composite %.2f, thumb %.1f, wrist %.1f, docking %.1f (V %.1f deg, roll %.1f deg, tilt %.1f deg) [MODELED]." % (n, D[n]["composite"], m["thumb"], m["wrist"], m["dock"], p["v_cant"], p["roll"], p["pitch"]))
A("- Reading: the inward V with a back tilt toward the player raises thumb reach uniformity from about 43 (flat mid-plane) to about 67. The flat mid-plane wins wrist (98.4 vs 95.4) and docking (91.7 vs 80.0), but loses more on the thumb than it gains there.")
A("- the sketch as drawn (V 20 deg + roll 10 deg + tilt 16 deg) scores 86.84, within 0.10 of the sweep winner 86.94, and has the best thumb score of the named layouts (68.2). The difference is inside model uncertainty.")
A("")
A("### Pointer alternation and 4-button grip layout")
for n in ("Layout C sweep best (overall)", "project Rev 3 flat Morph (current)"):
    A("- %s:" % n)
    for h in ("p5", "p50", "p95"):
        f = D[n]["per_hand"][h]["fingers"]; pa = f["pointer_alternation"]
        A("  - %s hand: index travel trigger to upper grip button %.1f mm, alternation score %.1f, lower-three pinky fit %.1f, trigger vector %.1f, grip fit %.1f [MODELED]." % (h, pa["index_travel_mm"], pa["alternation_score"], pa["lower_three_pinky_fit"], f["trigger_vector_score"], f["grip_fit"]))
A("- The forward shoulder trigger position on the handle grip shortens the index shift to the upper grip button (15.5-17.9 mm vs 19.7-22.1 mm on the Rev 3 flat Morph), so the index can move between trigger, bumper, and upper grip button while the other three fingers stay put.")
A("- With non-clickable sticks, L3/R3 can be mapped to grip buttons or ring wedges, which adds value to the 8 grip buttons and the pointer alternation.")
A("")
A("### Morph handheld docking tradeoff")
for n in ("project Rev 3 flat Morph (current)", "Layout B best in sweep", "Layout C sweep best (overall)", "Layout C best accordion bridge", "project Sketch Accordion-Tilt"):
    A("- %s: docking %.1f [MODELED]." % (n, D[n]["metric_scores"]["dock"]))
A("- The canted and tilted pods are not coplanar with the screen when docked on the side rails, which costs about 12 points versus a flat face. The fixed bridge keeps a rigid keyed rail interface. The accordion bridge can flatten for docking (+6) but needs a lock that adds play and cost (-8), so it nets lower.")
A("- Leftover to watch: a keyed dock wedge or a dock-flatten detent on the fixed bridge could recover part of the docking gap; not modeled here.")
A("")
A("## Limits")
A("- Scores are modeled from anthropometry and assumed posture mappings, not measured in hands. Prototype fit checks with 5th, 50th, and 95th percentile hands are needed.")
A("- Commercial baseline dimensions and several posture coefficients are [ASSUMED].")
A("- Spacing is weakly constrained by the model; treat 88-124 mm as the range to prototype.")
A("")
A("## Files")
for f in ("hybrid_grip_sim.py", "hybrid_grip_results.json", "hybrid_grip_report.md", "grip_hybrid_comparison_chart.png", "grip_hybrid_winner_ergonomics.png", "make_figures.py", "make_winner_figure.py"):
    A("- " + os.path.join(HERE, f))
txt = "\n".join(L) + "\n"
open(os.path.join(HERE, "hybrid_grip_report.md"), "w").write(txt)
print(txt)
