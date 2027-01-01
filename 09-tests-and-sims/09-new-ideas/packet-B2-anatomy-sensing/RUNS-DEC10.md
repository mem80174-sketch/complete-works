# F7 RUNS, Dec 10, 2026 (JX-PPA-054)

Run (America/Los_Angeles). Script runs/runs_f7.py, numbers runs/RUNS-F7.json. Labels: PUBLIC, DERIVED, MODELED (ASSUMED inputs). Nothing built or measured. Claims in the spec are placeholders (parent's steering: final claims only after the max-ceiling runs and the all-against-all run).

## Source words (paraphrased; ids for the parent only)
- INV389 all anatomy of all things (master L2642;  words). INV387 ears and hearing of all species, applied across sensing, path, cooling and routing items including the lane shaper (L2640). INV388 mouths and feeding parts down to microorganisms, and whale mouth plates written as a braille-like word (L2641). Parent rule: human anatomy inside and out plus animals and insects (filed PN-8A 8.16).
- Already filed, so not rebuilt: eyes (PPA-17 eye-like sensing), nose-like inlets with hair arrays, cilia and sticky traps (PPA-17), breathable sweating skins (PPA-17), tongue (PN-8E1 5968), gecko feet, claws and creature forms (PN-8E2), hearts, bladder, intestines (PN-8A 8.16 generic).
- Built here (not in PN-8A 8.16 or PN-8E1): ears (A), mouths and baleen feeding (B), nose as heat and water exchanger (C, the turbinate side; PPA-17 has the filter side only), fingers, hands and skin layers (D).

## Walks from where the owner started
- A: started at the hearing of every species; walked from the human span (Greenwood endpoints 19.848 Hz and 20677.0743 Hz, DERIVED) through strip materials (PVDF, 304 steel, Ti-6Al-4V), thickness 25, 40, 100 um and slot widths 1 to 16 mm, dry and in water. 25 um PVDF on 1 to 16 mm spans 7600.2992 to 7.6488 Hz in water (mid G 0.67). Pair spacing location step 0.0925625 m, 0.0154271 m, 0.0038568 m at 8, 48, 192 kHz sampling.
- B: fibre 0.1/0.2/0.3 mm at pitch 0.3/0.5/1.0 mm: open area 0.4444, 0.36, 0.49; cutoff 0.2, 0.3, 0.7 mm. Wiper interval gain 2, 5, 20 at crossflow share 0.5, 0.8, 0.95.
- C: 27 channel cases; effectiveness from 0.847591 (3 mm, 30 cm, 1 m/s) to 0.9901 (1 mm, 30 cm, 0.5 m/s), pressure drops 7.384 to 33.228 Pa in the cases printed.
- D: f = v / pitch; 250 Hz needs 0.05, 0.125, 0.25, 0.5 m/s at pitch 0.2, 0.5, 1, 2 mm. Ridge sets: worst over best 0, 0.7071, 0.866, 0.9239 for 1 to 4 sets.

## Levels (Commercial, Military, Private order; C, M, P)
| Level | A ears | B mouths | C nose | D fingers, hands, skin |
|---|---|---|---|---|
| C (Commercial, today) | bought graded cantilevers or PVDF film insert in a pipe tee | wedge-wire plates, brush wiper, turbidity and conductivity probe | bought alternating ventilator with rolled scroll | bought gripper with molded ridged silicone pads, piezo film |
| M (mid level; spec level only, no military hosts or uses in this packet) | continuous tapered strip, the coatings, control layer of PPA-17, optical pickups | fringe mats, ribs, routed trough | salt-liquid wick, waste-heat regeneration | crossing graded ridges, adhesive bands, layered sensors |
| P (Private, best) | in the chambered paths and lane shaper, made by the work units | tongue of PN-8E1 on the wiper, feed to PPA-19 digester | behind the nose-like inlet, feeding JX-PPA-042 | hands of the work units with gecko-type pads |

## Six tiers (index weights ASSUMED, same method as the batch-1 tiers)
| Element | 1 cheapest-best | 2 cheapest-fastest | 3 cheapest-fastest-best | 4 to 6 U.S. supply | Ceiling |
|---|---|---|---|---|---|
| A | PVDF continuous strip (1.0) | PVDF graded cantilevers (0.5) | same as 2 | same picks (PVDF, no USGS figure, counted 0) | PVDF continuous strip |
| B | steel wedge-wire, share 0.95 (20) | steel wedge-wire, 0.8 (5) | same as 2 | polymer plates (0 import reliance) | steel wedge-wire, 0.95 |
| C | 2 mm, 30 cm, 0.5 m/s, aluminium scroll (0.9616) | same | same | polymer scroll | 1 mm, 30 cm, 0.5 m/s (0.9901) |
| D | 2 ridge sets, silicone (0.7071) | 1 set (0) | 2 sets | same | 3 sets (0.866) |
U.S. weak point: aluminium 60 % import reliance (scroll); titanium 100 %; polymers avoid both.

## Cross-combinations
| Combo | Result | In packet |
|---|---|---|
| A x #386 lanes and shaper (JX-PPA-040) | strip in the converging section; controller sets the shaper | 6.1, 6.9 |
| A x PN-8A 8.35 spectrum analyzer on a path | same place-map readout on signal paths | 6.2 |
| A x D | both place-code frequency (strip width, ridge pitch) | 6.8, 6.9 |
| D x #382 interlocking sets (JX-PPA-043) | ridge set isotropy 0.7071 / 0.866 equals the lamella set numbers | 6.8 |
| B x #382 flood compartments, B x #384 salt loop, B x PPA-19 waste loop | intake screens for those inlets | 6.9 |
| C x #384 (JX-PPA-042) | salt wick dries inlet air feeding the contactor; regeneration by waste heat | 6.5, 6.6 |
| C x PN-9C split cells, #383 store | no link in the words | not added |
| x 34 filed provisionals | hosts named in section 1; no conflict found | section 1 |

## Leftovers to watch (exact gaps)
- A: added-mass coefficient G swept 0.5 to 0.8 (ASSUMED); no published value for a strip in a slot read. Strip damping and tension not modeled; the place peak width is unknown. PVDF modulus 2.5 GPa ASSUMED.
- A: whether the lane flow noise masks the strip in a real pipe was not run.
- B: crossflow share phi is assumed; Sanderson's 7.0 % mesh removal to 10.2 % retention drop (vs 21.0 %) was not turned into a phi value. Baleen fringe diameters not read.
- B: the reading of the braille-like word as baleen is an interpretation (see card 1).
- C: moisture exchange of the salt wick not modeled; salt carry-over into the air not modeled.
- D: sensor peak 250 Hz assumed; KR 10-2016-0117714 (graded periods) close and not read.
- Mouths of microorganisms (cilia-driven feeding currents) and all inside parts: rule only; no element built beyond filed cilia (PPA-17). Kept as a design method for the big run.

## Checks
- Dash scan: see SHA256SUMS step output in the parent report (0 required).
- 7-word overlap scan against sealed, private and trade-secret roots: see runs/overlap.txt.
- . the analysis is not a co-inventor.

## Card questions
1. Whale mouth word: did you mean baleen, the fringed plates whales feed through? (The packet is built on baleen; if you meant something else, tell me what.)
