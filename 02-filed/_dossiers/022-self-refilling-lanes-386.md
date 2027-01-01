# 022 Self-refilling lanes (#386)

## Versions retained

- Dec 2: self-refilling wide and thin lanes with a fixed shaper.
- Dec 2: extra shapers, field-formed lanes, diodes, prisms and dimples (to).
- Dec 10 to 11: the full draft with the eight-bar setup, gel lanes, six-arm shaper and hybrid materials.
- Dec 11: a multi-lane flow network with riblet lanes and hydraulic ram lanes.
- Dec 20: the filed two-zone lane shaper in a cooling channel.

## Latest complete design

Purpose: lanes that refill themselves and can be switched between wide and thin by one fixed part, for material, coolant and signal paths.

Core design (full draft 09-tests-and-sims/09-new-ideas/ppa-386-lanes-draft/src/PPA-386-spec-v8-dec11.md):
- A lane bed, such as a tray, drum, belt, plate or stream, moves past a fixed shaper.
- The shaper has a smooth zone that turns lanes thin and a notched zone that cuts them wide.
- Wide lanes draw loose carrier in from their sides and fill ahead of the shaper. Thin lanes change only at the shaper.
- A controller senses demand and picks which lanes meet which zone by shifting the bed sideways or lifting a zone.
- The medium can be liquid, gas, gel, powder, a magnetic or charged medium, light or waves. Sand is only an optional test medium.

Modes: material mode re-forms grooves in a surface; coolant mode switches channels between more flow and more heat contact; path mode switches data, light or charge lanes between surge capacity and precision.

Options added: more shapers in a plus, cross or more arms; half-length arms; uneven spacing; adjustable comb pins; folding segments to change angles; tilts; zigzag or wavy segments; lanes formed by ions, polarity or magnets with no moving parts; diodes and dimples along the shapers; an all-light version where lane width sets where bounces land; one to four or more prisms, normal or reverse as best for each unit.

Run-found additions accepted: eight bars, 16-level comb pins, photodiodes, ferrite magnets, a yield-stress gel, a six-arm shaper, and steel and UHMW-PE hybrid shapers.

Tiers: A request covered for C, M and P plus the cheaper, faster and supply-based tiers.

Works with: Multi-lane signal paths inside a computing package, Color-coded optical processor core, Super cable and Superunit, Heat-activated split cells, Chaos cooling paths, Gel computing, Control layer, and the salt-liquid dryer and hybrid store.

## What is in the filed text

- Filing of 12/21/2026 (64/225,565), T/50.txt:1971-2007: Two-zone lane shaper in a fluid and thermal channel.
- Filing of 12/21/2026 (64/225,565), T/50.txt:2201-2211: Tier options for the lane shaper.
- Filing of 12/11/2026 (64/218,343), T/35.txt:286-318: Multi-lane flow network with riblet lanes and hydraulic ram lanes.
- Filing of 12/12/2026 (64/218,617), T/36.txt:349-380: Parts, assembly and build chain for that network.
- Filing of 12/19/2026 (64/224,725), T/44.txt:815-821: Width-switched channels in the salt-liquid contactor.
- Filing of 12/19/2026 (64/224,725), T/44.txt:1104-1109: Width-switched coolant channels in the hybrid store.
- Filing of 12/19/2026 (64/224,723), T/43.txt:1664-1678: Chaos placement inside the wide and thin lanes.
- Filing of 12/19/2026 (64/224,727), T/45.txt:1418-1427: Sensing strip that refers to the shaper.


## Missing or altered

- The self-refilling idea is absent from T/50.txt:1971-2007. That part only moves two shaper blocks to widen or narrow cooling lanes. This is the idea and it was not held. A different refill idea, a top carrier dropping down to refill a gap, is at T/09.txt:182. T/44.txt:815-821 and 1104-1108 describe a wall moving past a fixed smooth and notched shaper so the channels reset each pass, and T/53.txt:536 names fixed-shaper self-reshaping conduits.
- T/50.txt:1975-1976 reverses the zones: the smooth block makes wide lanes and the notched block makes thin lanes. In the video and the full draft the smooth zone makes thin lanes and the notched zone makes wide lanes. This is an draft notes change.
- Most of the options are not filed: extra shapers, half arms, comb pins, field-formed lanes, diodes, dimples, prisms aiming light at lane points, tilts and wavy segments (to). They remain in 09-tests-and-sims/09-new-ideas/ppa-386-lanes-draft/src/PPA-386-spec-v8-dec11.md. These are optional variants. Dimples on light lanes appear separately at T/31.txt:466.
- The run-found additions accepted on Dec 10 are also only in that draft. These are optional-found options accepted and did not hold.
- T/50.txt:2001 says earlier designs v2 to v8 remain selectable but does not describe them. 
- T/35.txt:286-318 and T/36.txt:349-380 use the same family label for a pipe network with no shaper. 
- T/43.txt:230, T/44.txt:309 and T/45.txt:1419-1427 refer to the lanes of docket JX-PPA-040, which was never filed as its own application. 
- The chaos placement for this item (T/43.txt:1664-1678) is not in T/50. It is an optional-found placement approved.

## Assumed values (not measured)

- Given value: One to four or more prisms.
- Assumed value: Eight bars, 16 pin levels, the 60 degree six-arm layout, face thicknesses, the steel and UHMW-PE choices, gap ratios and all modeled figures.

## Parts, assembly and drawings

Filed parts and assembly: T/50.txt:1981-1996 and T/36.txt:349-372. Full draft drawings:.

## Scope note

Read all 57 rows tagged to this entry in the source map, searched all rows for 386, lanes, shaper and sand, and checked ALL-tagged design changes. Quoted 26 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Anatomy and vessel ideas in the shared rows belong to their own dossiers.

## Test inputs

- Intended purpose: Switch lanes between high flow and high contact with one fixed part while the lanes refill themselves.
- Metric that matters: Heat removed at equal pumping power over a varying load, switching range, refill completeness, wear and cost.
- Strongest real-world alternative: A fixed microchannel cold plate with a variable-speed pump, or a valve-controlled bypass cooling loop.
- Versions to test separately: Fixed shaper on a moving bed; field-formed lanes; gel lanes; filed two-block shaper.
- Combinations from the full day-one set: A request covered to test every material, shape and state on record, the reverse prisms, diodes and dimples, and to apply the lanes to all the things. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/09-new-ideas/ppa-386-lanes-draft/sims/sim_.py; 09-tests-and-sims/09-new-ideas/ppa-386-lanes-draft/sims/sim_.py; 09-tests-and-sims/09-new-ideas/ppa-386-lanes-draft/runs-dec10/runs_dec10.py; 09-tests-and-sims/09-new-ideas/ppa-386-lanes-draft/runs-dec10/material-physics/mp_run.py; 03-unfiled/unfiled-sealed-nonsecret-2026-12-20/step4/run_unfiled_nonsecret_step4.py
