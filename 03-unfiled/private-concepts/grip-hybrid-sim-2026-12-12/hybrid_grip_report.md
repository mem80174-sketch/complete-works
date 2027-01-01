# Morph Controller Ergonomic Hybrid Grip Study
Saturday Dec 12, 2026. Private concept study, modeled screening only, not a filing and not a prototype test.
Scope: commercial game controller ergonomics only (grip shape, angles, reach). No weapon mechanics.
Tags: [PUBLISHED] published data or limits, [MODELED] model output, [DERIVED] computed from other values, [ASSUMED] modeling assumption.

## Locked inputs reflected
- 32 dedicated button inputs: 2 brushed platinum triggers + 2 brushed platinum bumpers + 16 mirrored ring buttons + 8 satin-nickel grip buttons (4 per grip) + 4 under-stick utility buttons = 32 (project, Dec 12, 2026).
- 2 non-clickable rigid-Z precision thumbsticks (no L3/R3). This removes accidental stick clicks, protects the stick gimbals from axial shock, and removes Z-play for tighter precision. L3/R3 functions map to grip or ring buttons.
- Pointer alternation (project): on each grip the index finger handles the trigger, the bumper, and can alternate onto the upper grip button as each game and player mapping dictates, while middle, ring, and pinky stay on the lower three grip buttons.
- Ring: r 17.75-29.75 mm, centerline 23.75 mm, 1.0 mm seams, raised concave outer lip +1.1 mm, flat-top 12-6 Cybercab Gold hex on button 1. Morph halves 138 g each.
- the hand-drawn sketch  was a private attachment this run could not open; the sketch geometry was taken from the written description in chat (forward-angled contoured handle grips with scallops, tighter spacing, upper sections curving inward into an arched bridge, triggers on the forward shoulder, thumb pods facing the player).

## Hand baselines (ANSUR II public-use files, pooled male + female)
Source: ANSUR II public use files (2012), male n=4082, female n=1986, pooled [PUBLISHED].

| Percentile | Hand length mm | Hand breadth mm | Palm length mm | Design-hand breadth mm | Design-hand palm length mm |
|---|---|---|---|---|---|
| 5 | 171.0 | 74.0 | 103.0 | 76.0 | 104.0 |
| 50 | 189.5 | 86.0 | 114.0 | 87.0 | 114.0 |
| 95 | 208.0 | 94.0 | 126.0 | 91.0 | 124.0 |

Design hands use the pooled hand-length percentile and the median breadth and palm length of subjects within 1.0 mm of it [DERIVED]. Finger and thumb lengths use assumed ratios of those measures [ASSUMED].

## Method
- Six metrics, weighted: wrist neutrality (ulnar deviation, extension, pronation) 0.20; thumb reach uniformity across the 8 ring wedges 0.20; 4-finger grip-button wrap + index trigger vector + pointer alternation 0.22; 3-hour torque/fatigue 0.15; Morph handheld docking 0.13; grip-panel modularity 0.10.
- Every body was scored with the 8-button ring fitted, so thumb reach compares grip forms on the same ring task.
- Layout C sweep: 760320 cases across bridge (fixed, accordion), grip rake 14-24 deg, inter-grip spacing 88-132 mm, inward V 0-35 deg, roll 0-25 deg, face tilt toward player 0-28 deg, panel thickness 1-4 mm, each scored on 5th, 50th, and 95th percentile hands.
- First-pass thumb model measured distance from the thumb base and collapsed to near 0 for all designs; it was replaced by a tip-sweep effort model from the stick rest before these results. The earlier script is kept as hybrid_grip_sim_v1_buggy_thumb.py for trace only.

## Ranking (composite, 0-100)
| Design | Composite | Wrist | Thumb | Grip/trigger/pointer | Fatigue | Docking | Panels |
|---|---|---|---|---|---|---|---|
| Layout C sweep best (overall) | 86.94 | 95.4 | 66.7 | 91.7 | 93.2 | 80.0 | 100.0 |
| Layout C best fixed bridge | 86.94 | 95.4 | 66.7 | 91.7 | 93.2 | 80.0 | 100.0 |
| Layout A best in sweep | 86.92 | 95.4 | 66.5 | 91.7 | 93.2 | 80.1 | 100.0 |
| project Sketch Fixed-Cant | 86.84 | 94.4 | 68.2 | 91.7 | 92.8 | 78.7 | 100.0 |
| Layout A Inward-V (fixed cant on sketch grips) | 86.06 | 95.4 | 64.3 | 91.7 | 93.2 | 76.8 | 100.0 |
| Layout C best accordion bridge | 85.38 | 95.4 | 66.7 | 91.7 | 93.2 | 68.0 | 100.0 |
| project Sketch Accordion-Tilt | 85.28 | 94.4 | 68.2 | 91.7 | 92.8 | 66.7 | 100.0 |
| Layout B best in sweep | 84.53 | 98.4 | 43.3 | 91.7 | 94.1 | 91.7 | 100.0 |
| Layout B Mid-Plane (flat faces on sketch grips) | 84.51 | 98.3 | 43.3 | 91.7 | 94.0 | 91.7 | 100.0 |
| project Rev 3 flat Morph (current) | 67.15 | 56.5 | 43.3 | 73.8 | 78.3 | 100.0 | 62.2 |
| Handle archetype: CZ/SIG palm swell (19 deg) | 65.44 | 96.9 | 43.3 | 49.2 | 87.4 | 26.7 | 100.0 |
| Handle archetype: 1911-style (18 deg) | 64.49 | 93.9 | 43.3 | 48.3 | 86.2 | 27.0 | 100.0 |
| Handle archetype: high-tang polymer (22 deg) | 63.23 | 93.1 | 43.3 | 50.6 | 86.8 | 25.8 | 84.4 |
| Handle archetype: vertical ergonomic (16 deg) | 61.83 | 87.3 | 43.3 | 50.5 | 83.9 | 27.6 | 84.4 |
| Handle archetype: plow-handle sweep | 60.91 | 93.1 | 43.3 | 50.1 | 86.3 | 26.4 | 62.2 |
| Xbox Series baseline | 42.65 | 60.1 | 43.3 | 37.2 | 72.9 | 18.0 | 5.0 |
| DualSense baseline | 40.77 | 51.9 | 43.3 | 38.4 | 69.7 | 18.0 | 5.0 |
| Switch Pro baseline | 40.64 | 49.7 | 43.3 | 40.3 | 68.9 | 18.0 | 5.0 |
| VR Touch cant baseline | 40.42 | 36.2 | 62.4 | 47.7 | 64.7 | 0.0 | 5.0 |
| Steam Deck baseline | 35.85 | 33.7 | 43.3 | 40.8 | 63.4 | 11.4 | 5.0 |

## Winning hybrid (modeled)
Winner: the arched handle-grip sketch with the Layout C optimized thumb pods on a fixed compound-cant bridge. Composite 86.94 [MODELED].

| Parameter | Recommended | Note |
|---|---|---|
| Grip rake | 19.0 deg | best at 19 deg across the sweep; matches the CZ/SIG-style palm-swell archetype |
| Inter-grip spacing | 100.0 mm center to center | tie plateau 88-124 mm (within 0.01 composite); sweep's first pick was the 88 mm edge, so 100 mm is chosen inside the plateau |
| Inward V cant | 25.0 deg | Layout A range 10-35 deg |
| Pod roll | 0.0 deg | roll adds little once the V cant is set |
| Face tilt toward player | 12.0 deg | |
| Inward bridge turn | 12.5 deg per side | [DERIVED] from grip spacing 100 mm to stick spacing 80.0 mm over an assumed 45 mm rise |
| Removable grip panels | 3.0-4.0 mm | covers the 5th to 95th optimal grip diameter span of 5.4 mm |
| Grip equivalent width | 39.5 mm | [DERIVED] from 124 mm grip circumference |
| Bridge | fixed compound-cant | accordion scored lower, see docking |

Winner metric scores: wrist 95.4, thumb 66.7, fingers 91.7, fatigue 93.2, dock 80.0, panel 100.0 [MODELED].

### Thumb layout comparison
- Layout A best in sweep: composite 86.92, thumb 66.5, wrist 95.4, docking 80.1 (V 20.0 deg, roll 8.0 deg, tilt 12.0 deg) [MODELED].
- Layout B best in sweep: composite 84.53, thumb 43.3, wrist 98.4, docking 91.7 (V 0.0 deg, roll 0.0 deg, tilt 0.0 deg) [MODELED].
- project Sketch Fixed-Cant: composite 86.84, thumb 68.2, wrist 94.4, docking 78.7 (V 20.0 deg, roll 10.0 deg, tilt 16.0 deg) [MODELED].
- project Sketch Accordion-Tilt: composite 85.28, thumb 68.2, wrist 94.4, docking 66.7 (V 20.0 deg, roll 10.0 deg, tilt 16.0 deg) [MODELED].
- Reading: the inward V with a back tilt toward the player raises thumb reach uniformity from about 43 (flat mid-plane) to about 67. The flat mid-plane wins wrist (98.4 vs 95.4) and docking (91.7 vs 80.0), but loses more on the thumb than it gains there.
- the sketch as drawn (V 20 deg + roll 10 deg + tilt 16 deg) scores 86.84, within 0.10 of the sweep winner 86.94, and has the best thumb score of the named layouts (68.2). The difference is inside model uncertainty.

### Pointer alternation and 4-button grip layout
- Layout C sweep best (overall):
  - p5 hand: index travel trigger to upper grip button 15.5 mm, alternation score 100.0, lower-three pinky fit 100.0, trigger vector 100.0, grip fit 51.3 [MODELED].
  - p50 hand: index travel trigger to upper grip button 16.7 mm, alternation score 100.0, lower-three pinky fit 100.0, trigger vector 100.0, grip fit 75.1 [MODELED].
  - p95 hand: index travel trigger to upper grip button 17.9 mm, alternation score 100.0, lower-three pinky fit 100.0, trigger vector 100.0, grip fit 83.7 [MODELED].
- project Rev 3 flat Morph (current):
  - p5 hand: index travel trigger to upper grip button 19.7 mm, alternation score 80.0, lower-three pinky fit 100.0, trigger vector 48.1, grip fit 59.0 [MODELED].
  - p50 hand: index travel trigger to upper grip button 20.9 mm, alternation score 75.3, lower-three pinky fit 100.0, trigger vector 48.1, grip fit 82.7 [MODELED].
  - p95 hand: index travel trigger to upper grip button 22.1 mm, alternation score 70.6, lower-three pinky fit 100.0, trigger vector 48.1, grip fit 91.4 [MODELED].
- The forward shoulder trigger position on the handle grip shortens the index shift to the upper grip button (15.5-17.9 mm vs 19.7-22.1 mm on the Rev 3 flat Morph), so the index can move between trigger, bumper, and upper grip button while the other three fingers stay put.
- With non-clickable sticks, L3/R3 can be mapped to grip buttons or ring wedges, which adds value to the 8 grip buttons and the pointer alternation.

### Morph handheld docking tradeoff
- project Rev 3 flat Morph (current): docking 100.0 [MODELED].
- Layout B best in sweep: docking 91.7 [MODELED].
- Layout C sweep best (overall): docking 80.0 [MODELED].
- Layout C best accordion bridge: docking 68.0 [MODELED].
- project Sketch Accordion-Tilt: docking 66.7 [MODELED].
- The canted and tilted pods are not coplanar with the screen when docked on the side rails, which costs about 12 points versus a flat face. The fixed bridge keeps a rigid keyed rail interface. The accordion bridge can flatten for docking (+6) but needs a lock that adds play and cost (-8), so it nets lower.
- Leftover to watch: a keyed dock wedge or a dock-flatten detent on the fixed bridge could recover part of the docking gap; not modeled here.

## Limits
- Scores are modeled from anthropometry and assumed posture mappings, not measured in hands. Prototype fit checks with 5th, 50th, and 95th percentile hands are needed.
- Commercial baseline dimensions and several posture coefficients are [ASSUMED].
- Spacing is weakly constrained by the model; treat 88-124 mm as the range to prototype.

## Files
- 03-unfiled/private-concepts/grip-hybrid-sim-2026-12-12/hybrid_grip_sim.py
- 03-unfiled/private-concepts/grip-hybrid-sim-2026-12-12/hybrid_grip_results.json
- 03-unfiled/private-concepts/grip-hybrid-sim-2026-12-12/hybrid_grip_report.md
- 03-unfiled/private-concepts/grip-hybrid-sim-2026-12-12/make_figures.py
- 03-unfiled/private-concepts/grip-hybrid-sim-2026-12-12/make_winner_figure.py
