# STEP 4b CROSS-APPLICATION: SHAPES ON EVERY PART, MASS-TRADE KNOB, QUANTUM, ALL-VS-ALL (public/full write-up), 2026-11-20 08:49 (America/Los_Angeles)

project,. HONEST LIMITS: the shape sweep and the all-vs-all pass are SCREENS on tabulated first-order attributes (A, public engineering rules of thumb), not physics loops. Rows in a screen only mean 'worth a bespoke sim'. No new physics loop was run for the all-vs-all pairs; the full loops are the ones already in the combine, rocket, BAs and counter-agent sims. Case rule: worst/mid/best = cross-domain transfer factor 0.6/0.8/1.0 and build penalty on curved shapes 0.75/0.9/1.0 (A).

Public vs the: modular/detachable spacecraft and stacked stages are PUBLIC basics; the specific stacked nature-shape ship design and its joining are the . Shapes (egg, cone, helix, honeycomb, truss) are public geometry; the is the combination and where the owner applies them.

## 1. Mass-trade knob for the stacked ship 
Structure mass saved by the best stacked design vs the single stainless cylinder: worst/mid/best = 5.5% / 6.6% / 7.2% of entry mass (from the stacked-shape sim). Best mix per mission, grid of 10% steps, value weights per mission are assumptions (A):

| Mission | Keep as weight savings | Spend on payload (fuel, food, equipment) | Spend on local reinforcement (only where needed) | Risk protection on critical zones |
|---|---|---|---|---|
| LEO cargo | worst/mid/best (savings% payload% reinforce%): 0% 80% 20%/0% 80% 20%/0% 80% 20% | | | prot 77% (mid) |
| crewed long mission (food, safety) | worst/mid/best (savings% payload% reinforce%): 0% 70% 30%/0% 70% 30%/0% 70% 30% | | | prot 89% (mid) |
| reusable, return-heavy | worst/mid/best (savings% payload% reinforce%): 0% 60% 40%/0% 60% 40%/0% 70% 30% | | | prot 95% (mid) |
| tanker / lunar / Mars (fuel) | worst/mid/best (savings% payload% reinforce%): 0% 80% 20%/0% 80% 20%/0% 80% 20% | | | prot 77% (mid) |

Reading: with these value weights, keeping the saving as pure weight savings never wins; the best mix is mostly payload with a slice put on local reinforcement of the critical ~15% of structure (more for return-heavy and crewed missions). Change the value weights and this flips, so it is a per-mission choice, not a universal answer.

## 2. Every logged shape on every part, rigid vs non-rigid, curved vs angled (quantum)
20 shapes x 2 rigidities x 23 parts x 3 cases. Each part only gets shapes that can physically form it (a nozzle bell is not a sphere); allowed-shape lists are in `s4b_cross.py`.

| Part | Cases | Best overall (mid) | Best curved | Best angled | Curved beats angled (w/m/b) | Curved wins under +-50% weight noise (mid) | Non-rigid wins (mid) |
|---|---|---|---|---|---|---|---|
| rocket nozzle bell | 8 shapes x rigid/non-rigid | bell contour (parabolic) (non-rigid) 0.77 | bell contour (parabolic) 0.77 | cone 15 deg 0.63 | yes/yes/yes | 99% | 52% |
| rocket nozzle skirt (extendable) | 7 shapes x rigid/non-rigid | honeycomb (hex cells) (non-rigid) 0.80 | umbrella canopy 0.80 | honeycomb (hex cells) 0.80 | NO/NO/yes | 49% | 86% |
| rocket throat | 8 shapes x rigid/non-rigid | bell contour (parabolic) (non-rigid) 0.80 | bell contour (parabolic) 0.80 | cone 15 deg 0.60 | yes/yes/yes | 100% | 50% |
| rocket combustion chamber | 11 shapes x rigid/non-rigid | sphere (rigid) 0.89 | sphere 0.89 | honeycomb (hex cells) 0.67 | yes/yes/yes | 100% | 23% |
| rocket hull (outside) | 11 shapes x rigid/non-rigid | egg (ovoid) (rigid) 0.75 | egg (ovoid) 0.75 | cone 15 deg 0.64 | yes/yes/yes | 100% | 12% |
| tank dome (inside) | 7 shapes x rigid/non-rigid | sphere (rigid) 0.86 | sphere 0.86 | cone 15 deg 0.70 | yes/yes/yes | 98% | 32% |
| interstage / joint | 20 shapes x rigid/non-rigid | sphere (rigid) 0.87 | sphere 0.87 | honeycomb (hex cells) 0.78 | yes/yes/yes | 100% | 0% |
| fins / flaps | 8 shapes x rigid/non-rigid | egg (ovoid) (rigid) 0.74 | egg (ovoid) 0.74 | honeycomb (hex cells) 0.72 | yes/yes/yes | 85% | 36% |
| heat shield / tiles | 9 shapes x rigid/non-rigid | sphere (non-rigid) 0.86 | sphere 0.86 | honeycomb (hex cells) 0.76 | yes/yes/yes | 100% | 100% |
| internal frame / bulkhead | 20 shapes x rigid/non-rigid | honeycomb (hex cells) (rigid) 0.85 | sphere 0.82 | honeycomb (hex cells) 0.85 | NO/NO/NO | 13% | 4% |
| engine plumbing / piping | 7 shapes x rigid/non-rigid | tree / vein (non-rigid) 0.89 | tree / vein 0.89 | box / cube 0.49 | yes/yes/yes | 100% | 100% |
| AI tower pillar | 20 shapes x rigid/non-rigid | egg (ovoid) (non-rigid) 0.88 | egg (ovoid) 0.88 | honeycomb (hex cells) 0.77 | yes/yes/yes | 100% | 94% |
| AI base plate | 20 shapes x rigid/non-rigid | sphere (rigid) 0.84 | sphere 0.84 | honeycomb (hex cells) 0.75 | yes/yes/yes | 99% | 2% |
| AI cold-plate channels | 7 shapes x rigid/non-rigid | tree / vein (non-rigid) 0.83 | tree / vein 0.83 | honeycomb (hex cells) 0.62 | yes/yes/yes | 90% | 100% |
| AI rack frame | 20 shapes x rigid/non-rigid | truss / isogrid (triangulated) (rigid) 0.85 | egg (ovoid) 0.77 | truss / isogrid (triangulated) 0.85 | NO/NO/NO | 0% | 2% |
| quantum cryostat shell | 20 shapes x rigid/non-rigid | sphere (rigid) 0.82 | sphere 0.82 | honeycomb (hex cells) 0.79 | yes/yes/yes | 73% | 7% |
| quantum cryo cooling path (thermal anchors) | 7 shapes x rigid/non-rigid | sphere (non-rigid) 0.88 | sphere 0.88 | box / cube 0.53 | yes/yes/yes | 98% | 100% |
| quantum shielding (magnetic / IR) | 20 shapes x rigid/non-rigid | honeycomb (hex cells) (rigid) 0.78 | egg (ovoid) 0.77 | honeycomb (hex cells) 0.78 | NO/NO/yes | 31% | 43% |
| quantum couplers / waveguides | 8 shapes x rigid/non-rigid | cylinder (non-rigid) 0.85 | sphere 0.83 | cone 15 deg 0.77 | yes/yes/yes | 35% | 95% |
| quantum control wiring (flex lines) | 5 shapes x rigid/non-rigid | snake / serpentine (non-rigid) 0.93 | snake / serpentine 0.93 | none allowed 0.00 | yes/yes/yes | 81% | 100% |
| quantum stacking / nested frame | 20 shapes x rigid/non-rigid | honeycomb (hex cells) (rigid) 0.83 | egg (ovoid) 0.76 | honeycomb (hex cells) 0.83 | NO/NO/NO | 0% | 16% |
| quantum support struts (low heat leak) | 20 shapes x rigid/non-rigid | sphere (rigid) 0.90 | sphere 0.90 | honeycomb (hex cells) 0.81 | yes/yes/yes | 100% | 1% |
| BAs growth vessel wall | 20 shapes x rigid/non-rigid | sphere (rigid) 0.88 | sphere 0.88 | honeycomb (hex cells) 0.62 | yes/yes/yes | 100% | 8% |

**The hypothesis, curved beats sharp-angled: curved wins in 56 of 69 part-case cells (81%).**
Angled/triangulated wins (honest exceptions): rocket nozzle skirt (extendable) (honeycomb (hex cells), mid); internal frame / bulkhead (honeycomb (hex cells), mid); AI rack frame (truss / isogrid (triangulated), mid); quantum shielding (magnetic / IR) (honeycomb (hex cells), mid); quantum stacking / nested frame (honeycomb (hex cells), mid). These are stiffness-per-mass or cell-packing parts (frames, shielding stacks, nested frames); curved wins everywhere the part is stress-, heat- or flow-limited.
Non-rigid version wins (mid) on: rocket nozzle bell, rocket nozzle skirt (extendable), rocket throat, heat shield / tiles, engine plumbing / piping, AI tower pillar, AI cold-plate channels, quantum cryo cooling path (thermal anchors), quantum couplers / waveguides, quantum control wiring (flex lines) (pressure-stabilised/compliant versions help packing, fatigue and mass; they lose on stiffness).

### Quantum, explicit (all quantum work)
Parts covered: cryostat shell, cryo cooling path (thermal anchors), magnetic/IR shielding, couplers/waveguides, control wiring (flex lines), stacking / nested frame, support struts (low heat leak), readout/timing. Quantum screens above plus the all-vs-all quantum targets T19-T26 below. Qubit-physics itself (coherence, gate fidelity) is not modelled; this is the structure, cooling, shielding, wiring and packing around it.

| ID | Item | applied to | Target | worst/mid/best | robust | Cross-domain? |
|---|---|---|---|---|---|---|
| I17>T21 | magnetic / superconducting shield | | quantum shielding | 0.54/0.54/0.54 | 92% | home domain (already in combine) |
| I10>T20 | coated tree / vein channels | | quantum cryo cooling path | 0.37/0.50/0.62 | 100% | YES (unexpected) |
| M11>T20 | superfluids / supersolids | | quantum cryo cooling path | 0.46/0.46/0.46 | 94% | home domain (already in combine) |
| I28>T24 | stacked egg / pinecone / nature shapes | | quantum stacking / nested frame | 0.32/0.42/0.53 | 95% | YES (unexpected) |
| I01>T22 | prism light-bit link (no wires) | | quantum couplers / waveguides | 0.30/0.40/0.50 | 84% | YES (unexpected) |
| I39>T25 | quantum linked holders / secure links | | quantum readout / timing | 0.40/0.40/0.40 | 91% | home domain (already in combine) |
| I22>T25 | Syldrun brains, filters, shadows, clouds | | quantum readout / timing | 0.29/0.38/0.48 | 81% | YES (unexpected) |
| M06>T24 | carbon-fibre composite | | quantum stacking / nested frame | 0.29/0.38/0.48 | 86% | YES (unexpected) |
| M10>T21 | boron (shield material, public) | | quantum shielding | 0.29/0.38/0.48 | 75% | YES (unexpected) |
| I01>T25 | prism light-bit link (no wires) | | quantum readout / timing | 0.25/0.34/0.42 | 74% | YES (unexpected) |
| I25>T25 | fibre sensing, report on change | | quantum readout / timing | 0.24/0.32/0.40 | 60% | YES (unexpected) |
| M06>T26 | carbon-fibre composite | | quantum cold-stage supports | 0.24/0.32/0.40 | 64% | YES (unexpected) |
| I31>T24 | rigid / non-rigid (inflatable, flexible) | | quantum stacking / nested frame | 0.23/0.31/0.39 | 60% | YES (unexpected) |
| I31>T23 | rigid / non-rigid (inflatable, flexible) | | quantum control wiring | 0.22/0.30/0.37 | 0% | YES (unexpected) |
| M05>T19 | aerographite / graphene aerogel | | quantum cryostat shell | 0.22/0.29/0.36 | 0% | YES (unexpected) |

## 3. All-vs-all , public part
Screened 65 items x 45 targets = 2925 pairings both ways (every item against every other item's home application). Of these: 1279 had a shared effect and were scored; 1646 skipped (no shared effect (score < 0.05): 1634; software / security item vs physical target: 12).
Public, non-secret scored pairings: 834, plausible (mid >= 0.30 and robust under noise): 58, of which cross-domain (unexpected): 10.

Top cross-domain (outside the item's home domain) public pairings:

| ID | Item | applied to | Target | worst/mid/best | robust | Cross-domain? |
|---|---|---|---|---|---|---|
| I10>T14 | coated tree / vein channels | | AI cold plate | 0.38/0.50/0.63 | 100% | YES (unexpected) |
| I10>T20 | coated tree / vein channels | | quantum cryo cooling path | 0.37/0.50/0.62 | 100% | YES (unexpected) |
| I28>T24 | stacked egg / pinecone / nature shapes | | quantum stacking / nested frame | 0.32/0.42/0.53 | 95% | YES (unexpected) |
| I01>T22 | prism light-bit link (no wires) | | quantum couplers / waveguides | 0.30/0.40/0.50 | 84% | YES (unexpected) |
| I22>T25 | Syldrun brains, filters, shadows, clouds | | quantum readout / timing | 0.29/0.38/0.48 | 81% | YES (unexpected) |
| M06>T24 | carbon-fibre composite | | quantum stacking / nested frame | 0.29/0.38/0.48 | 86% | YES (unexpected) |
| M10>T21 | boron (shield material, public) | | quantum shielding | 0.29/0.38/0.48 | 75% | YES (unexpected) |
| I10>T12 | coated tree / vein channels | | AI tower pillar | 0.28/0.38/0.47 | 78% | YES (unexpected) |
| M11>T14 | superfluids / supersolids | | AI cold plate | 0.27/0.36/0.45 | 80% | YES (unexpected) |
| I01>T25 | prism light-bit link (no wires) | | quantum readout / timing | 0.25/0.34/0.42 | 74% | YES (unexpected) |

Skipped pairings (reasons, not listed one by one): no shared effect between what the item does and what the target needs; software/security items against physical parts. Full pair list: `ck/cross_pairs_public.csv`.

## 4. Private pointers (no details here)
- Trade-secret pairings: a private-catalog pairing improved heat/cost targets; 8 plausible, 0 cross-domain. See the private file `04-trade-secrets/trade-secrets-private/CROSS-ALL-VS-ALL-TRADE-SECRETS-2026-11-20.md`.
