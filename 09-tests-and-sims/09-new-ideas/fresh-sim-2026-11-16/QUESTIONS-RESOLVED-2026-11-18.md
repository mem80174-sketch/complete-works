# QUESTIONS RESOLVED BY the WORDS (18 Nov 2026), PRIVATE

[Chat quote omitted]

## How this was done

1. **Pooled the words.** Read every dated verbatim entry in the idea log (12 Nov to 18 Nov 10:46 AM), the decision-round file, the software brief and the journal memory. Quotes are word for word, with the spelling. The 7:17 AM filing words come from the journal memory; the 7:18 AM "wait" is a summary of the words and is flagged as such.
2. **Matched each question to the words** on the same subject. A question counts as resolved only if the words answer the same question. The 6:43 AM replies were numbered by the second digit the owner could see, so "15" to "19" mean Q35 to Q39 and "0" to "6" mean Q40 to Q46; I used that mapping, as logged at the time.
3. **Ran the usual sims (worst, normal, best)** on variants made only from values named or saved: hollow-core sizes and shapes, coolant inlet (30, 40, 45 C), and laser on or off the package. 111 package runs, four of the saved sets (Gen-1 today, near, ceiling, and Gen-2 near). The all-combos searches requested for earlier are in FULL-REPORT-REDO2 (five sets, five objectives each, worst/normal/best). Table in Section 1b.
4. **Sorted what was left** into (a) optional may answer and (b) project only. Every (a) was checked against the guardrail: no claims, patents, inventive content, inventorship, legal or export decisions, spending or filing. One answer failed the check and was moved to (b) (Q76).

## 1. Resolved by the words

73 questions. Column 'The words' gives the quote number [W#] with date; full quotes are in Appendix A. 'Evidence' names the sim or report where the 'try all and combos' was run.

| # | Question (short) | Resolution | The words | Evidence |
|---|---|---|---|---|
| Q5 | P5 Fan space. Is there any use for that space that is not on either list below? | Resolved: every item on both lists is in, and noted required the fan space used. Battery or storage, heat store and loop, magnetic shielding and the coil-and-pump items are all in by the 1:06 AM pick; pump, heat-to-energy, extra tower or lane, shutter or flood gate, insulation and power or charge are already in the drafts. Any further use is the to add, whenever the owner thinks of one. | [W1] 17 Nov 2026,; [W2] 18 Nov 2026,; [W3] 17 Nov 2026,; [W4] 17 Nov 2026,: “.” | KEYS-LOCKS-CLOCKS, REDO2 Section 5 |
| Q10 | Shutters and cycler. How many cycling elements per tower or tile, how many lens strengths, how big, and where do they sit? | Resolved as: all counts, speeds, lengths, sizes, shapes and positions as variants, with the best chosen by sim (the eye-doctor lens-cycler concept and 'all combos'). In the sims the shutter and cycler count per tile is a variant knob, not a fixed number; the number that wins is whatever the best-in-slot search finds for each build. | [W5] 17 Nov 2026,; [W6] 17 Nov 2026,; [W7] 16 Nov 2026,: “ …” | SPACE-AND-RECOMBINE-PASS; KEYS-LOCKS-CLOCKS (shutter and cycler variants, worst/normal/best) |
| Q11 | Flood gates. How many gravity gates per cooling loop, how big, and what do they hold back (gas, liquid, solid, powder)? | Resolved as: gravity-gate (flood-gate) steering with gases, liquids, solids and powders are all in, sizes and counts by sim (all combos, best-in-slot). | [W8] 17 Nov 2026,; [W9] 17 Nov 2026,; [W7] 16 Nov 2026,: “ …” | SPACE-AND-RECOMBINE-PASS; KEYS-LOCKS-CLOCKS |
| Q12 | Magnets and shielding. Which of your four magnet uses do you want first, how big, and where (lasers, pumps, power lines)? | Resolved: all four magnet uses, in any and all combinations. First/size/place are picked by the best-combo search, not by a rule. | [W10] 17 Nov 2026,; [W9] 17 Nov 2026,; [W11] 17 Nov 2026,: “” | POOL pass (magnet items) |
| Q13 | Freed fan space. What should the freed volume hold, and how big is it for each package size? | Resolved: the freed fan volume holds whatever the combos find best for each package size (selected all 28 joins, wants the fan space used for other stuff). Sizes are in the space-fill pass. | [W1] 17 Nov 2026,; [W2] 18 Nov 2026,; [W12] 18 Nov 2026,: “.” | SPACE-AND-RECOMBINE-PASS (space fill, no wasted area) |
| Q14 | Latch cell size. How small can one HoldGate latch be, and does it have to fit inside one lane's cell at 40, 30 and 20 um pitch? | Resolved: size is a computed optimum, not a preference. requested for every component at its optimal size, one or more latches, with no wasted area. The component-optima pass did this at 40/30/20 um pitch. | [W12] 18 Nov 2026,: “, …” | SPACE-AND-RECOMBINE-PASS (latch optima) |
| Q18 | Hollow core in the slot. Do you want the hollow core sized so the column fills the HBM4-class slot exactly (14.1%), or the bigger saved cores (20% and 30%) that need more footprint? | Resolved by the 'no wasted space' words plus this pass's sims: hollow-core size changes TB/s per kW by 2% or less, so size the core to fill the slot exactly and keep the bigger saved cores as variants. Worst/normal/best per kW, saved vs 30% core at Gen-2 near: 0.98x / 1.01x / 1.00x. At Gen-1 near: 1.00x / 1.00x / 1.00x. | [W12] 18 Nov 2026,; [W13] 17 Nov 2026,; [W14] 16 Nov 2026,: “, …” | vs_summary.json (new this pass) |
| Q20 | Hot places. For hot desert and tropics, do you want the cooler-but-costlier setting (chiller or water) as the default pack, or the efficiency setting (about half the speed)? | Resolved: each place gets its own best setting, so both the cooler-but-costlier pack and the efficiency pack exist as place packs; none is a single default. (Cold water at 30 C vs 45 C inlet, build-today Gen-1: worst 1.16x, normal 1.09x, best 0.98x of the saved result; at later generations it changes less than 2%.) | [W15] 16 Nov 2026,; [W16] 16 Nov 2026,; [W14] 16 Nov 2026,: “ …” | vs_summary.json; REDO2 Section 8 |
| Q21 | Spare lanes. Do you want the area for spare lanes charged in every build (5% C and P, 20% M), which makes 13 saved builds need more endpoint area? | Resolved by the 'make sure all fits' and 'make sure they all work' words (a reading of them; it reopens if the owner reads it differently): the spare-lane area is charged in every build so every saved number is honest. (Only the accounting changes; no design changes. selected spare lanes as a tier route, A6.) | [W13] 17 Nov 2026,; [W17] 16 Nov 2026,; [W18] 17 Nov 2026,: “make sure all fits etc.” | REDO2 Section 5 (5% spares) |
| Q22 | Organic line. Do you want a named family of plant- and animal-derived pastes, waxes, esters and fibres (beeswax and soy-ester pastes, soy wax, fibre-ice) as one of your cooling-media lines? | Resolved: yes, organic and natural fills are in as a media family (down feathers, fats, skins, lard, plentiful animals, anything common and safe on earth). | [W19] 17 Nov 2026,; [W20] 18 Nov 2026,; [W21] 18 Nov 2026,; [W22] 18 Nov 2026,: “ …” | HEATING-COOLING-MEDIA-2026-11-18 |
| Q23 | Boiling fluid for the ceiling. The ceiling classes (C5 to C7) need a boiling fluid in the cavities. Do you want ammonia (toxic, most heat), propane (flammable), R1233zd (a PFAS-class fluid, below C5)… | Resolved: required a safer option than ammonia or propane and wants it scored for speed, power, heat, cooling, bits and light. A safer fluid exists in the model and costs about 25% of the ceiling classes (see Q48). | [W23] 18 Nov 2026,: “ …” | FULL-REPORT-POOL (safer fluid) |
| Q32 | Recipes: trade secret or patent. Should paste, gel and powder recipes stay trade secrets under NDA, or do you want counsel to look at any of them for protection? | Resolved: recipes (pastes, gels, powders), settings, cutoffs and suppliers stay trade secrets under NDA, and counsel makes the final cut. | [W24] 17 Nov 2026,; [W25] 17 Nov 2026, 1:21 to: “.” | TRADE-SECRET-vs-PATENT.md |
| Q33 | Tiers T1 to T3. Do you want the saved T1, T2 and T3 builds re-opened one by one with the new media, for cost and size (they are not heat-limited, so speed will not change)? | Resolved: yes, every saved tier is re-opened with the new media from the smallest to the largest (the 1:06 AM redo order); done in the redo and re-done in redo 2. | [W2] 18 Nov 2026,; [W22] 18 Nov 2026,: “ …” | REDO-ALL-INVENTIONS; FULL-REPORT-REDO2 |
| Q34 | Limit of 'all the climates n space'. Do you also want screens for lightning and electrical storms, fire and wildfire smoke, flood and tsunami, and hail or ice loading? | Resolved: run the rest of the places (lightning, storms, fire and smoke, flood, hail and ice, biofouling, single-event upsets). Done in the places passes. | [W23] 18 Nov 2026,; [W15] 16 Nov 2026,: “ …” | HEATING-COOLING-MEDIA; REDO2 Section 8 |
| Q35 | What should rotating parts pass? Heat only beats a plain copper bar at big sizes, while light, coolant and timing are where rotation is useful. Of heat, coolant, light, power and timing, which one do… | Resolved: 'try all and combos' (heat, coolant, light, power and timing all tried across the overlapping rotors). | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,; [W28] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| Q36 | Which rotating set first? Do you want us to open first the aperture stack (slow burst gate and cycler), the coolant gear pump, the heat wheel in the freed fan volume, the slow regulator clock, or the… | Resolved: , so the order is moot; all five sets are run. | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| Q37 | Three in a triangle, spinning. For the three rotors in a triangle (and the triangle spinning), do you want them meshed (needs an even ring or a sun gear) or at different heights overlapping without t… | Resolved:, and everything that can ride along. Meshed and no-teeth overlapping versions are both in. | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,; [W28] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| Q38 | Layers or gears. Do you prefer overlapping layers (no teeth, no wear from meshing) or true meshing gears (pumping flow multiple but wear)? | Resolved: both, or combos (overlapping layers and true meshing gears). | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| Q39 | Size band. Which size band do you want to focus on: micro (3 mm and under, light, apertures, regulators only), mid (10 to 30 mm pumps and gates), or macro (0.1 to 0.3 m wheels and conveyors)? | Resolved: all size bands (micro, mid and macro) and combos. | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| Q40 | Bearings and life. Do you accept contactless bearings (gas, magnetic, flexure) for anything that turns for years, or rubbing parts at low speed (about 13 to 127 rpm-years)? | Resolved: both contactless and touching, and the touching parts are tested as carriers of heat, power, data and light. | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| Q41 | Core clock (updates 4). A mechanical beat cannot be the core clock (ceiling about 1.9e8 events per second). Is a slow mechanical or MEMS reference with electronics multiplying it acceptable for P4, o… | Resolved: both, separate and combos (a slow reference with electronics multiplying it, and a core that needs no beat). The core clock itself stays open in Q4. | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| Q42 | Heat wheel and gas. In the freed fan volume do you want a gas heat wheel (not for vacuum) or a sealed liquid or solid-pocket carrier for sealed and space builds? | Resolved: in space try both (gas wheel and sealed liquid or solid carrier), separate and combos, and see if any other of the things works better. | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| Q43 | Moon, Mars and orbit. For vacuum places do you want dry-film (MoS2) rubbing parts, contactless bearings, or no rotating parts at all? And for timing, the balance wheel instead of a pendulum? | Resolved: try all and '. All variants are in; the no-rotor case is the baseline. | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| Q44 | Pump efficiency. Do you want the near-term numbers rebuilt with a pump efficiency you choose, or keep the 10 W hydraulic cap and the disclosed sensitivity (water class down 15 to 18 percent at 0.25)? | Resolved: do both (rebuild with a pump efficiency, and keep the 10 W cap with the disclosed sensitivity); both numbers are already shown in the media pass (water class down 15 to 18% at 0.25 efficiency). | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,: “ …” | HEATING-COOLING-MEDIA; KEYS-LOCKS-CLOCKS |
| Q45 | Key hierarchy. Do you want master-key style access and tamper levels on special variants (K32 idea)? | Resolved: yes, layered and staggered access levels, no multi-layer stacks, all of the options tried. | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| Q47 | Provisional or keep inventing. The core and qubits are open. How would you decide: file the package now and invent the core later, or invent a core first? | Resolved: wait. The owner will file once the inventions are correct (7:17 AM) and the owner does not want anything filed until the core and qubits are where required them (7:18 AM, as relayed by the parent; the 7:17 AM words are verbatim, the 7:18 AM words are in the journal only as a summary). The filing itself still needs the final OK. | [W29] 18 Nov 2026,: “.” | Journal memory 7:17 AM and 7:18 AM |
| Q54 | Open centre. What should go through the open centre of a necklace or ring: light, coolant, a shaft, or nothing? | Resolved: all of them as variants (light, coolant, shaft, energy or nothing through the centre). The words: try the open centre, and let bits, energy, heat, light or cooling run alongside at the overlaps. | [W26] 18 Nov 2026,; [W28] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| Q56 | Rotation scope. Welded paths beat rotors for heat, power, data and light. Which job do you want to keep rotation for: pumping, timing, indexing and key codes, or sealed torque? | Resolved: keep rotation for every job as a variant (pumping, timing, indexing and key codes, sealed torque, heat, power, data, light) and let tests decide. '.' | [W26] 18 Nov 2026,; [W28] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| Q57 | Clock. The mechanical set can't set the rate. Do you want it as a phase-locked fan-out with a quartz or MEMS master, or dropped? | Resolved: both, separate and combos. A slow mechanical or MEMS reference with electronics multiplying it, and no beat at all, are both kept; the timing question for the core itself stays in Q4. | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| Q58 | Space carrier. In orbit, do you want the solid conveyor with a liquid-metal film, or a sealed gas wheel, or neither? | Resolved: in space try both and combos (solid conveyor with a liquid-metal film, sealed gas wheel), and see if any other of the things works better. | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| Q59 | Pump efficiency. Which efficiency do you want for the near-term numbers: 0.25, 0.5 or 1.0, and is the 10 W cap hydraulic or electric? | Resolved: do both. Show 0.25, 0.5 and 1.0 pump efficiency and keep the 10 W cap with the disclosed sensitivity (water class down 15 to 18% at 0.25). | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,: “ …” | HEATING-COOLING-MEDIA |
| Q60 | Fire zones. Natural fills burn and rot. Do you want a rule that natural fills are never used on the fire side or inside the tower? | Resolved by the safety words (a reading of them; it reopens if the owner reads it differently): use natural fills only where they are safe and skip them where they would burn or rot (fire side, inside the tower). 'If possible, if not skip'; . | [W19] 17 Nov 2026,; [W21] 18 Nov 2026,; [W23] 18 Nov 2026,: “ …” | HEATING-COOLING-MEDIA |
| Q67 | Which nature sources do you want pooled first? Roots, branches, veins, helices in animals, or helices in plants? (They are all in; this sets the order for the next pass.) | Resolved: all of them, so no order is needed (trees, plants, roots, and all helices from all animals, insects and all life including people). | [W30] 18 Nov 2026,: “ …” | BIOMIMETIC-LIBRARIES-2026-11-18 |
| Q70 | Aperiodic arrays. Would your aperture stack or emitter array be better as a golden-angle layout, to kill repeated spacing? | Resolved: yes, golden-ratio and nature-shaped layouts are in as variants 'if that helps'. They are tested in the nature screen, so the answer is the test result, not a preference. | [W31] 17 Nov 2026,: “ …” | BIOMIMETIC-LIBRARIES-2026-11-18 |
| Q73 | Which animal or plant helices did we miss? Add any species or structure you know in one line; each becomes a library entry and is mapped and tested. | Resolved: the owner already said and all life including people, so there is no missed list to add. Any named later is logged as the. | [W30] 18 Nov 2026,: “ …” | BIOMIMETIC-LIBRARIES-2026-11-18 |
| Q74 | Which case is the headline. You now have worst, normal and best beside every paper number. Which one do you want a buyer to see first, and which one do you want to plan on? | Resolved in part: show all three cases (worst, normal, best) beside the paper number every time, and show honest numbers. Which one leads in front of a buyer is a presentation-and-claims call and is kept in the still-the list as Q74b. | [W32] 18 Nov 2026,; [W33] 18 Nov 2026,: “” | REDO2 Section 3 |
| Q78 | Yield rule. A tower that fails after bonding could be repaired with spares, sold as a lower line, or discarded. Which rule do you want? | Resolved: repair with spares and sell as a lower line, both as tier routes (the owner adopted spare lanes as a tier route and wants cheapest-to-best tiers). Discarding is only what is left over, so it needs no choice. | [W18] 17 Nov 2026,; [W34] 17 Nov 2026,; [W7] 16 Nov 2026,: “A6: adopt as a tier route” | REDO2 Section 5 |
| Q82 | Three-case rule. Do you want the three-case table (worst, normal, best) to appear in every future report by default, including reports with no sim? | Resolved: yes, the three-case table appears in every future report by default. 'Save that to always do please.' | [W32] 18 Nov 2026,: “” | Standing rule saved |
| Q85 | Cost labels. Do you want the cost tier to be price per unit, price per TB/s, or both, and should US-only, US-and-allies and global each get their own label? | Resolved: show both price per unit and price per TB/s (requested for 'Per KW and the total as well'), and give US-only, US-and-allies and global each their own label (the words on US-only, allies and world versions). | [W35] 17 Nov 2026,; [W36] 16 Nov 2026,; [W37] 18 Nov 2026,: “” | DERATING Section 1c labels |
| F1 (same as Q47) | Core and qubits. File the provisional now without the core and qubits, or keep inventing them first? (Nothing was filed; this has been open since the pool pass.) | Resolved: wait. The owner will file once the inventions are correct (7:17 AM) and the owner does not want anything filed until the core and qubits are where required them (7:18 AM, as relayed by the parent; the 7:17 AM words are verbatim, the 7:18 AM words are in the journal only as a summary). The filing itself still needs the final OK. | [W29] 18 Nov 2026,: “.” | Journal memory 7:17 AM and 7:18 AM |
| F3 (same as Q74) | Q74, headline case. Which of worst, normal or best do you want a buyer to see first, and which do you plan on? | Resolved in part: show all three cases (worst, normal, best) beside the paper number every time, and show honest numbers. Which one leads in front of a buyer is a presentation-and-claims call and is kept in the still-the list as Q74b. | [W32] 18 Nov 2026,; [W33] 18 Nov 2026,: “” | REDO2 Section 3 |
| F5 | Export classification before any outreach. Do you want counsel to classify Gen-1 and Gen-2 (memory feed, links, packages) under the EAR before anyone outside is contacted? | Resolved by the words: yes, counsel looks at export before anyone outside is contacted (noted yes to holding export-flagged pieces for the lawyer, and the software plan needs the government's OK plus the lawyer before an ally gets the higher tiers). Nothing goes to the lawyer or anyone outside without the OK. | [W38] 17 Nov 2026,; [W39] 17 Nov 2026,; [W40] 18 Nov 2026,: “1. Yes 2. Yes go” | 07-export-control; SOFTWARE-DESIGN-BRIEF Section 9 |
| P-001 | The jump in speed between the workstation tier and the datacentre tier is far bigger than any other step on your ladder. What would you do about the empty space between them? | Resolved: fill the gap with in-between sizes, 'as many as makes sense', and make the workstation tier with bigger power, smaller chips and both. selected six sizes per generation, with every-tier-distinct as optional. | [W41] 17 Nov 2026,; [W42] 17 Nov 2026,; [W43] 17 Nov 2026,; [W34] 17 Nov 2026,: “ …” | TIERS-GENS; REDO2 |
| P-002 | Your smallest named product is still much bigger than a single light lane on one tower. What should exist below it, and what would it be allowed to use for cooling? | Resolved: yes, levels exist below the smallest product, all the way down to single components, with the cheapest and fastest at the bottom. (What cooling it may use is covered by the place and media words.) | [W34] 17 Nov 2026,; [W44] 17 Nov 2026,: “ …” | SCALE-RANGES |
| P-003 | The best way to cool and run the stack is different in a cold place, a hot place, space, under the sea and underground. How would you let each place have its own best setting instead of one setting f… | Resolved: each place gets its own best setting (outer space, earth, underground, under water, all climates). | [W15] 16 Nov 2026,; [W16] 16 Nov 2026,: “ …” | REDO2 Section 8 |
| P-004 | Above your best build there is a gap where only the strongest cooling reaches the widest builds. What, if anything, belongs on the step above 'best', and what would it need that does not exist yet? | Resolved: yes, there are more steps above 'best' (more gens, 2.5 and 5, max possible, up to full equipment); the model ceiling shows how far. | [W34] 17 Nov 2026,; [W45] 17 Nov 2026,; [W46] 17 Nov 2026,: “ …” | REDO2 Section 4 (ceiling) |
| P-006 | Today the three lines (commercial, military, private) share one endpoint area, sized for the best line. The slower lines may carry area they do not need. How would you size the endpoint area for each… | Resolved: size the endpoint area per line (commercial, military, private) so no area is wasted. 'Any and all space used perfectly.' | [W12] 18 Nov 2026,; [W47] 17 Nov 2026,: “, …” | SPACE-AND-RECOMBINE-PASS |
| P-007 | Tiles come in one size. Small builds waste a large share of their tile area on round-up. How would you size tiles so small builds waste less, and what does that do to how tiles are tested? | Resolved: size tiles to the optimum for each build, smallest to largest, so small builds waste less. | [W12] 18 Nov 2026,; [W44] 17 Nov 2026,: “, …” | SPACE-AND-RECOMBINE-PASS |
| P-008 | The hollow core in the tower can be sized in many ways, and the slot it must fit is fixed. How would you choose the core size so nothing in the slot is left empty? | Resolved: size the hollow core so the slot has no empty space. The sim shows core size moves TB/s per kW by 2% or less, so fit is free (see Q18). | [W12] 18 Nov 2026,; [W13] 17 Nov 2026,: “, …” | vs_summary.json |
| P-009 | There are several places a latch can sit, and each costs a different amount of speed, heat and ruggedness. How would you lay out the latch levels so a buyer can pick one? | Resolved: all three latch placements are offered as versions, and both latch versions are in the cheapest tier. | [W48] 16 Nov 2026, and; [W49] 16 Nov 2026,; [W50] 16 Nov 2026,: “Latch do all 3” | BEST-COMBOS-V6 |
| P-010 | A laser gate per lane is the simplest, but it is the most parts. How many lanes should share one gate, and what would you measure to find out? | Resolved: the number of lanes per gate is a computed optimum ('one or more latches or holdgates', optimal amounts, no wasted space). What to measure first stays on the lab list. | [W12] 18 Nov 2026,: “, …” | SPACE-AND-RECOMBINE-PASS |
| P-011 | The area for spare lanes is not charged anywhere in the saved builds, and some builds would need more area if it were. How should spare lanes be counted, and how many of them should each line carry? | Resolved: spare lanes are counted in every build (5% for C and P, 20% for M) so the area is honest; the owner adopted spare lanes as a tier route. | [W18] 17 Nov 2026,; [W13] 17 Nov 2026,; [W17] 16 Nov 2026,: “A6: adopt as a tier route” | REDO2 Section 5 |
| P-012 | Towers along a die edge are all turned the same way, and the leftover edge length goes unused. How would you turn the towers along an edge to use more of it? | Resolved: turn the towers at any angle and in any placement along the edge to use the edge (the 'change angel degrees in various places' and 'every position and placement' words). | [W51] 16 Nov 2026,; [W12] 18 Nov 2026,: “ …” | SPACE-AND-RECOMBINE-PASS |
| P-013 | The cooling classes in the saved builds are assumed numbers, not numbers built from named materials. How would you want each class to be defined, and by what? | Resolved: the cooling classes are to be built from named materials of every kind, keeping the. | [W22] 18 Nov 2026,; [W21] 18 Nov 2026,: “ …” | HEATING-COOLING-MEDIA |
| P-014 | You mentioned plant and animal materials. Which of them, if any, should be a named family of pastes, waxes, fats and fibres, and what would one family have to do for your tower? | Resolved: yes, a named family of plant and animal pastes, waxes, fats and fibres is in. | [W19] 17 Nov 2026,; [W20] 18 Nov 2026,; [W21] 18 Nov 2026,: “ …” | HEATING-COOLING-MEDIA |
| P-015 | The coolant in the cavity has to be safe for your parts and for people. Is there a plant-derived liquid that could do the job, and how would you know? | Resolved: required a safe, non-toxic, non-burning coolant and has said organic or not, anything common and safe. The plant-derived liquids are in the media list and scored. | [W23] 18 Nov 2026,; [W21] 18 Nov 2026,: “ …” | HEATING-COOLING-MEDIA |
| P-017 | When the stack gates off and on, heat comes in bursts. What could soak up a burst and give it back later, and how big would it have to be? | Resolved: yes, a store soaks up bursts (a battery or storage device like on the HBM chips, and heat storage in reverse mode). Size is set by the sims for each build. | [W3] 17 Nov 2026,; [W52] 17 Nov 2026,; [W4] 17 Nov 2026,: “” | HEATING-COOLING-MEDIA; REDO2 Section 5 |
| P-022 | Starting cold needs heat before the stack can run. Where would that heat come from, and how little could be stored to do it? | Resolved: cold-start heat comes from the reverse mode (run hot, feed storage) and the storage unit. | [W52] 17 Nov 2026,; [W3] 17 Nov 2026,: “.” | REDO2 Section 5 |
| P-023 | Each place has its own medium and role for cooling. How would you want each place described so the same part works in all of them? | Resolved: each place is described by its own medium and role, so the same part works everywhere. | [W15] 16 Nov 2026,; [W14] 16 Nov 2026,: “ …” | REDO2 Section 8 |
| P-025 | Two spinning parts can overlap in plan without touching, if they sit at different heights. What could such an overlap carry that a fixed part cannot? | Resolved: overlapping rotating parts can carry bits, energy, heat, laser light and cooling alongside and exchange them at the overlaps (the words). | [W28] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| P-026 | The space freed when the fan is removed has nothing in it. What could turn in that space to move heat from the hot side to a cooler side? | Resolved: the pump that uses heat plus regular power, and the rotating keys passing heat, are the answers on the side; all variants are in the keys pass. | [W53] 17 Nov 2026,; [W28] 18 Nov 2026,; [W1] 17 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| P-027 | A pump for the coolant could use several turning parts at once. What would drive it, and how would you keep the flow steady when the drive is not? | Resolved: drive it with excess power or heat, with a pump, flow gauge or pocket traps, and several turning parts and combos tried. | [W54] 17 Nov 2026,; [W53] 17 Nov 2026,; [W28] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| P-029 | Slow parts like pumps and shutters need a time reference slower than the core. What could be that reference, and how steady must it be? | Resolved: both a slow mechanical or MEMS reference with electronics multiplying it and no beat at all are kept (the 'try both, separate n combos'). | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| P-033 | Anything that turns for years wears out where it touches. What would carry the turning part with nothing touching? | Resolved: both contactless and touching carriers are tried. | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| P-034 | The set of turning parts could itself be carried and turned. Does that help any job, and which? | Resolved: yes, the triangle of rotors itself spinning, rotating or stationary is tried; the job it helps is decided by the sims. | [W28] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| P-036 | Some variants need to be locked, tamper-evident or accessible only to some people. How many levels of access should exist, and who holds each? | Resolved: yes, layered and staggered access levels, no multi-layer stacks; all the options tried. Who holds each level is business detail to settle later. | [W26] 18 Nov 2026,; [W27] 18 Nov 2026,: “ …” | KEYS-LOCKS-CLOCKS |
| P-037 | Your magnets and your organic materials could meet inside a paste or gel on the tower top. What would you want that mixture to do, and how would you tell it did? | Resolved: yes, combine the magnets with the organic materials in all combinations that are best and worth including. What the mixture does is the sim result. | [W10] 17 Nov 2026,; [W19] 17 Nov 2026,; [W9] 17 Nov 2026,: “” | POOL pass |
| P-043 | Covers and fills could be made of natural fill in an aerogel or foam. What would you want from the combination that neither has alone? | Resolved: yes, natural fills combined with foam or aerogel and other covers are in, in all combinations. | [W19] 17 Nov 2026,; [W55] 17 Nov 2026,; [W21] 18 Nov 2026,; [W9] 17 Nov 2026,: “ …” | HEATING-COOLING-MEDIA |
| P-050 | The coolant in the cavity may boil for a big gain, but today the fluids that work best are toxic or flammable. What would you want from a boiling coolant that is safe? | Resolved: what required from a boiling coolant is that it is not toxic and does not burn, and still scores well on speed, power, heat, cooling, bits and light. | [W23] 18 Nov 2026,: “ …” | FULL-REPORT-POOL (safer fluid) |
| P-053 | Cold start and reverse mode need heat on demand. What would make that heat, and how would you keep it from leaking while it waits? | Resolved: heat on demand comes from the reverse mode and storage. | [W52] 17 Nov 2026,; [W3] 17 Nov 2026,: “.” | REDO2 Section 5 |
| P-056 | If one column or one channel fails, the rest should keep running. How would you lay out channels so a break does not starve the others, without using much more length? | Resolved: the leaf-vein and tree layouts are the answer from the side (requested what happened to them). | [W56] 17 Nov 2026,; [W30] 18 Nov 2026,: “.” | BIOMIMETIC-LIBRARIES-2026-11-18 |
| P-057 | Openings or emitters laid out on a regular grid make unwanted copies of the beam. How would you place them to avoid that? | Resolved: yes, golden-ratio and nature layouts are tried to avoid regular-grid copies. | [W31] 17 Nov 2026,: “ …” | BIOMIMETIC-LIBRARIES-2026-11-18 |
| P-058 | The slow path in TwinPath needs a lot of path length in a little area. How would you fit that length in, and what would it do to the loss? | Resolved: 'let it bounce around more' and the spiral and shell shapes from nature are the ways to fit path length into little area. | [W57] 12 Nov 2026,; [W31] 17 Nov 2026,: “ …” | BIOMIMETIC-LIBRARIES-2026-11-18 |
| P-066 | Covers and shells could be grown or shaped from living or natural material. What would you want from one that other covers do not give? | Resolved: yes, covers and shells may be grown or shaped from organic and natural material, in all combinations that are safe. | [W55] 17 Nov 2026,; [W21] 18 Nov 2026,; [W31] 17 Nov 2026,: “ …” | HEATING-COOLING-MEDIA |
| P-069 | The light source sits on the package and adds heat there. What would you do to keep it from heating the stack, and what would you lose? | Resolved: off-package lasers (tray lasers plus rack backup) are kept as versions. Cost measured this pass, off-package versus on-package TB/s per kW: Gen-1 build-today 0.94x / 0.95x / 0.95x (worst/normal/best), Gen-1 near 0.96x / 0.95x / 0.96x, Gen-2 near 0.86x / 0.87x / 0.89x. | [W58] 16 Nov 2026,; [W7] 16 Nov 2026,: “[logB-4064]” | vs_summary.json (new this pass) |

### 1b. New variant sims this pass (the values only; TB/s per kW, package level, P line)

Ratio = variant divided by the saved design in the same case. Worst / normal / best.

| Set | Variant | Worst | Normal | Best | Worst x | Normal x | Best x |
|---|---|---|---|---|---|---|---|
| Gen-1 today | saved design | 12.7 | 19.8 | 30.1 | 1.00 | 1.00 | 1.00 |
| Gen-1 today | shape square | 12.7 | 19.8 | 29.5 | 1.00 | 1.00 | 0.98 |
| Gen-1 today | inlet C 30 | 14.7 | 21.6 | 29.5 | 1.16 | 1.09 | 0.98 |
| Gen-1 today | inlet C 40 | 13.9 | 19.8 | 28.4 | 1.09 | 1.00 | 0.94 |
| Gen-1 today | inlet C 45 | 12.7 | 19.8 | 26.7 | 1.00 | 1.00 | 0.89 |
| Gen-1 today | laser on-package | 12.7 | 19.8 | 30.1 | 1.00 | 1.00 | 1.00 |
| Gen-1 today | laser off-package | 12.0 | 18.9 | 28.5 | 0.94 | 0.95 | 0.95 |
| Gen-1 near | saved design | 23.8 | 32.4 | 42.1 | 1.00 | 1.00 | 1.00 |
| Gen-1 near | shape square | 23.8 | 32.3 | 42.1 | 1.00 | 1.00 | 1.00 |
| Gen-1 near | shape rect4 | 23.8 | 32.3 | 42.1 | 1.00 | 1.00 | 1.00 |
| Gen-1 near | shape rect8 | 23.8 | 32.3 | 42.2 | 1.00 | 1.00 | 1.00 |
| Gen-1 near | shape hollow_rect4_c30 | 23.8 | 32.4 | 42.3 | 1.00 | 1.00 | 1.00 |
| Gen-1 near | inlet C 30 | 24.3 | 32.7 | 42.2 | 1.02 | 1.01 | 1.00 |
| Gen-1 near | inlet C 40 | 24.0 | 32.4 | 41.9 | 1.01 | 1.00 | 0.99 |
| Gen-1 near | inlet C 45 | 23.8 | 32.2 | 41.9 | 1.00 | 0.99 | 0.99 |
| Gen-1 near | laser on-package | 23.8 | 32.4 | 42.1 | 1.00 | 1.00 | 1.00 |
| Gen-1 near | laser off-package | 22.7 | 30.9 | 40.2 | 0.96 | 0.95 | 0.96 |
| Gen-1 ceiling | saved design | 25.6 | 33.9 | 43.9 | 1.00 | 1.00 | 1.00 |
| Gen-1 ceiling | shape square | 25.6 | 33.9 | 43.6 | 1.00 | 1.00 | 0.99 |
| Gen-1 ceiling | shape rect4 | 25.6 | 33.9 | 43.7 | 1.00 | 1.00 | 1.00 |
| Gen-1 ceiling | shape rect8 | 25.6 | 33.9 | 43.7 | 1.00 | 1.00 | 1.00 |
| Gen-1 ceiling | shape hollow_rect4_c20 | 25.6 | 33.9 | 43.8 | 1.00 | 1.00 | 1.00 |
| Gen-1 ceiling | inlet C 30 | 25.7 | 34.0 | 43.6 | 1.00 | 1.00 | 0.99 |
| Gen-1 ceiling | inlet C 40 | 25.6 | 33.9 | 43.7 | 1.00 | 1.00 | 1.00 |
| Gen-1 ceiling | inlet C 45 | 25.6 | 33.8 | 43.5 | 1.00 | 1.00 | 0.99 |
| Gen-1 ceiling | laser on-package | 25.6 | 33.9 | 43.9 | 1.00 | 1.00 | 1.00 |
| Gen-1 ceiling | laser off-package | 24.4 | 32.8 | 42.5 | 0.95 | 0.97 | 0.97 |
| Gen-2 near | saved design | 72.8 | 101.0 | 137.2 | 1.00 | 1.00 | 1.00 |
| Gen-2 near | shape square | 72.1 | 101.1 | 137.6 | 0.99 | 1.00 | 1.00 |
| Gen-2 near | shape rect4 | 72.1 | 100.8 | 139.2 | 0.99 | 1.00 | 1.01 |
| Gen-2 near | shape rect8 | 72.4 | 103.1 | 136.4 | 0.99 | 1.02 | 0.99 |
| Gen-2 near | shape hollow_rect4_c30 | 71.2 | 101.9 | 137.8 | 0.98 | 1.01 | 1.00 |
| Gen-2 near | inlet C 30 | 72.7 | 102.9 | 135.5 | 1.00 | 1.02 | 0.99 |
| Gen-2 near | inlet C 40 | 72.0 | 101.0 | 134.2 | 0.99 | 1.00 | 0.98 |
| Gen-2 near | inlet C 45 | 72.8 | 101.1 | 135.4 | 1.00 | 1.00 | 0.99 |
| Gen-2 near | laser on-package | 72.8 | 101.0 | 137.2 | 1.00 | 1.00 | 1.00 |
| Gen-2 near | laser off-package | 62.8 | 88.2 | 122.1 | 0.86 | 0.87 | 0.89 |

Reading it: hollow-core size and shape change TB/s per kW by 2% or less (so core size can be set by fit); inlet matters at build-today Gen-1 (30 C is 1.09x normal) and almost nowhere later; moving the laser off the package costs about 5% to 14% (the 'tray lasers plus rack backup' versions). These are facts for the choices, not picks.

## 2. Optional-answered (non-inventive)

Each is labeled **optional answer: non-inventive, project can override.** The reason it is allowed is in the last column. None touches claims, patents, inventive content, inventorship, legal or export calls, spending or filing.

| # | Question (short) | optional answer: non-inventive, project can override | Why it is allowed |
|---|---|---|---|
| Q27 | Moon and Mars. Which surface do you want first: Moon equator (long 354-hour night), Moon pole (cold shadow, warm ridge), or Mars (thin gas, weak convection)? Do you want regolith burial for Moon modu… | Work the Moon equator first (the standard test site and the longest night, 354 hours), then the Moon pole, then Mars. The owner already said Moon and the other places must be covered. The regolith-burial idea is held back as a design question (see Q27b in the still-the list). | ordering only; no design content, claims, money or filing. |
| Q62 | First lab tests. Which of these do you want first: side-wrap contact, boiling in a 50 by 150 um cavity, alignment of aligned flakes, latch cell in a radiation beam, or liquid-core light loss? | Order of first lab tests: (1) latch cell in a radiation beam (the HoldGate, closest to the claims); (2) side-wrap contact (the graphite wrap); (3) liquid-core light loss; (4) boiling in a 50 by 150 um cavity; (5) aligned flakes. Free university tests first where one exists. Ordered by closeness to the parts, then cost. No spending is decided here. | ordering only; no content, claims, spending or filing. |
| Q79 | Comparator. The strict test leaves the commercial rack at its datasheet; the fair test also derates it. Which comparison do you want in your files? | Show all three comparators in the files: the datasheet (headline, 6.17 TB/s per kW), the strongest public reading (6.96) and the weakest (5.24), with the derated rack as a side column. This follows design rule to show all three cases and honest numbers. | presentation of existing public figures; no new content or claims. |
| Q80 | First lab test. Which measurement do you want to replace first: DRAM energy at temperature, lane timing margin, post-bond failure rate, optical loss per lane, or laser aging? | Order of first lab measurements: (1) DRAM energy at temperature, (2) post-bond failure rate, (3) lane timing margin, (4) optical loss per lane, (5) laser aging. The order follows how much each loss costs in the worst case (derating study). No spending is decided here. | ordering by the study's own numbers; no content, spending, claims or filing. |
| Q83 | Tier labels. The rubric for easiest, middle and hardest is the optional. Which features do you consider hard to make: the glass core, the hollow core, the in-tower cavities, the tree or leaf-vein… | Keep the existing internal rubric (bridge base 1 point, glass core 3, tray lasers and hub 2, optics 1 to 2, cooling 1 to 3, hollow core 2) and rate the tree or leaf-vein coolant layout as 'hardest' because noted . Labels stay internal; the catalog waits. | sorting an internal label by manufacturing difficulty; no inventive content, claims or filing. |
| Q84 | Time labels. Do you want 'time to build' to count from your decision, from filing, or from the first funded build? | Count 'time to build' from the first funded build (what a buyer waits), and show the cases worst +18 months, normal +6, best +0 as in the labels. Labels only. | definition of an internal label; no content, claims, money or filing. |
| Q86 | Vastly. What multiple counts as 'vastly superior' to you (3x, 5x, 10x), and against which comparator: the datasheet, the strongest public reading, or the weakest? | For internal reports keep 'vastly' = 3x or more against the datasheet, and also show 2x. It is an internal reporting threshold, not a claim to buyers. | internal wording of a threshold; no content, claims or filing. |
| Q88 | Gap to ceiling. Goal: raise normal toward the ceiling in Section 4. Limits: DRAM energy per bit, lane timing margin, link loss, laser efficiency, the heat rule. To beat: normal with your counters. Wh… | Work the tiers in order of size of gap to the ceiling: Gen-2 cheapest Value T4 and Best T4 first (normal with counters is 77% of the ceiling, a 1.43x gap), then Gen-2 cheapest T3 (80%), then the rest (84% to 85%). | ordering by existing numbers; no design content, claims or filing. |
| Q100 | Places to lead with. Which two or three of the 18 places do you want promoted first? | Lead with the places buyers already run: Earth surface (US data centres and edge), then underground or under-water cooled sites, then space. The rest wait their turn. required all places covered; this is only the promotion order. | ordering promotion; no content, claims, spending or filing. |
| P-005 | Your projections for the later generations come in low, middle and high versions with no names. Should those steps be named, and what should a buyer be told each one means? | Name the later steps 'Gen-3 L / M / H' and 'Gen-4 L / H' and tell a buyer each is a projection built on assumptions: low, middle and high case. requested for version and gen labels. | naming and labeling only; no content, claims or filing. |
| P-024 | Ten hard places (Moon, Mars, corrosion, dust, deep sea, radiation, shock, cold start and more) each have a unique problem. What should be written down first for each? | For each of the ten hard places write down first: the temperature and pressure range, the medium (vacuum, air, water, dust, salt), the main failure risk, and which of the packs covers it. A checklist only. | fact-sheet fields and order; no inventive content, claims or filing. |

**Double-check against the guardrail.** Every (a) is ordering, sorting, naming, a label definition, a reporting threshold or a checklist, built from numbers already in the reports. Q76 (which inlet the first product is built for) was first placed here and moved to Section 3, because a design condition sets the numbers a buyer sees. When unsure, the item is in Section 3.

## 3. Still the

Open problems, no hints. Category: **I** adds or picks inventive content, **L** legal, export or filing call, **S** spending or business call, **M** a measurement only the lab can give.

| # | Open problem (short) | Cat |
|---|---|---|
| Q1 | P1 Core. How would you have your core fetch an instruction, know what it means, and run it? | I |
| Q2 | P2 Math unit. How would your chip add, subtract and compare numbers while using little power? | I |
| Q3 | P3 Cache levels. How many levels of fast memory do you want near the core, what lives in each, and what decides what stays? | I |
| Q3b | P3 Registers. What should hold the numbers the core is working on right now? | I |
| Q4 | P4 Core clock. What keeps every part of the core in step? Does your core need a beat at all? | I |
| Q6 | P6 Qubit. What would you make that holds a 0 and a 1 at once without being disturbed? | I |
| Q7 | P7 Quantum errors. How would you catch and fix errors in a qubit? | I |
| Q8 | P8 Cold fridge. How would you make cooling near absolute zero smaller or cheaper? | I |
| Q9a | P9a Quantum control and readout. Which part of the link between the warm rack and the cold system should be yours? | I |
| Q9b | P9b Quantum timing. Where should your common timing reference come from? | I |
| Q9c | P9c Quantum memory. Do you want to store a quantum state, and what would hold it? | I |
| Q9d | P9d Photon sources and detectors. Do you want your own sources or detectors for single photons or photon pairs, and what kind? | I |
| Q9e | P9e Quantum sensing. What would you sense, and how would your pieces read it? | I |
| Q9f | P9f Secure links. Do you want a link that can tell when someone listens, and how would it know? | I |
| Q15 | Lanes that move together. Do neighbouring lanes change together in real traffic, so one gate could serve a group of them? | M |
| Q17 | New slots. Which of the twelve choices N1 to N12 do you want as real slots (T2.5 rack node, T0 micro, place packs, Ultra level, Gen-3a/b/c and Gen-4a/b labels, per-line area rule, tile ladder, slot-f… | S |
| Q24 | Side wrap size. Do you want the graphite side wrap sized 50 to 100 um (4 to 6 W/K) instead of the 25 um in your drafts (2 W/K)? | I |
| Q25 | Water or dielectric in the cavities. For the near-term package, do you want passivated water (best, conducts electricity if it leaks) or a dielectric single-phase fluid (about half the heat)? | I |
| Q26 | Heat store and heater. Which should be the default pack: sodium acetate in foam (best store), copper block (fast and cheap), zeolite (best heater, needs a dry charge), or sodium acetate click-pack (h… | I |
| Q28 | Shock and seismic. Do you want powder-damping cells and gel mounts as the standard shock and seismic pack? | I |
| Q29 | Salt air, humidity and dust. Do you want a sealed dry case with desiccant and a hermetic seal as the rule for corrosion places, with an outside radiator instead of air filters for dust? | I |
| Q30 | Deep sea. For deep modules do you want an oil-filled pressure-compensated case (thin 3 mm wall, oil thickens 9 times at 11 km) or a sealed steel cylinder (18, 85 or 482 mm wall at 1, 4 or 11 km)? | I |
| Q31 | Cold start. For winter and polar places do you want potassium formate in the loop (the only coolant that stays liquid to -45 C; none survive -55 C) plus a heat-on-demand pack, or a drain-back loop? | I |
| Q46 | Existing art. Gear pumps, heat wheels, rotary joints, MEMS motors, escapements and magnetic gears are all known. Do you want counsel to look at which parts, if any, are claimable? | L |
| Q48 | Safe boiling fluid. Your ceiling classes lose 25 percent with a safe fluid. How much heat per tower do you actually need from the ceiling, so we know if the safe fluid is enough? | I |
| Q49 | Side wrap. Contact quality of the graphite wrap moves the near-term number most. What is your own way to make the tower sides carry heat better than a graphite sheet? | I |
| Q50 | Shared coolant and light core. If the same hollow core carried both coolant and data light, what liquid would you put in it and how long would it be? | I |
| Q51 | Prism face. A silica prism face leaks light into any paste behind it; silicon doesn't. Which would you choose for each layer, or what would you put behind the face? | I |
| Q52 | Switch paste. Should a paste insulate when the tower is cool and conduct when it is hot? What would trigger it in your design: the tower's own heat, the activity signal, or something else? | I |
| Q53 | Which new-media ideas. Of the six (TS-M03, TS-M08, TS-M02, TS-M04, TS-M01, TS-M06), which do you want in your drafts, which stay trade secret, and which do you drop? | L |
| Q55 | Star pump. A 20 mm sun with 8 planets meets the water loop's flow. Do you want that as the default pump, and where does it go: hollow core, freed fan volume, or base? | I |
| Q61 | Sea sites. For biofouling, do you want copper-nickel sheet, hot flush from your reverse mode, ultrasound, or a mix? | I |
| Q63 | The core. What is the smallest set of instructions your chip would need, and how would your two-path lane say which one it is? (Problem C-decode.) | I |
| Q64 | The math unit. How would your difference test and unequal paths add two numbers and carry? (Problem C-ALU.) | I |
| Q65 | A qubit. What would hold a 0 and a 1 at once without being disturbed, using something of yours or something new? (Problems C-qubit and C-errors.) | I |
| Q66 | The cold stage. How would you make cooling near absolute zero smaller or cheaper with one thing from your pool? (Problem C-fridge.) | I |
| Q68 | Tree manifold. Where should a tree-shaped coolant manifold go in your stack: tower, tray, or both, and should it join your flood gate and reroute? | I |
| Q69 | Vein loops. How much extra channel length (22 percent gives 99 percent served) are you willing to spend for redundancy against clogs or failed columns? | S |
| Q71 | Spiral delay. For TwinPath, do you want the long path as a spiral, and what extra delay (in bit times) should it add? | I |
| Q72 | Passive reverse mode. Could a bimetal or humidity-bending helix trigger your reverse mode with no power? What temperature should it switch at? | I |
| Q75 | The big losses are not heat. DRAM energy per bit, the timing guard-band, post-bond failures and laser loss take the most. Which of these would you attack first with your own parts? | I |
| Q76 | Coolant inlet. Your paper numbers use 30 C coolant; the public commercial rack runs 45 C. It matters most for build-today. Which inlet do you want your first product built for? | I |
| Q77 | Timing guard-band. A 12 percent guard-band costs 12 percent of speed. How would you shrink the margin you need on a lane without losing the bit? | I |
| Q81 | Radiator. In the worst case the radiator needs about 1.6x the paper area. What would you do about the area, the surface, or the temperature? | I |
| F4 | Build-today changes. Goal: keep your build-today Gen-1 package at or above the datasheet in the worst case. Limit: it keeps 47% of paper now (the other losses are in Section 3). To beat: the worst ca… | S |
| Q87 | Edge worst case. Goal: Gen-1 cheapest Edge at or above the datasheet in the worst case. Limit: the worst case today is 0.9x. To beat: that number. Do you want that cell sold as is, improved by your o… | S |
| Q89 | Counters to fund. Your own counters together win back about half of the worst-case loss. Which are worth their parts and test time for the first build, and in what order? | S |
| Q90 | Cold stage. Goal: a cold stage or qubit-fridge piece that is yours. Limits: superfluid helium works only below 2.17 K and carries about 1 W/cm2; helium-3 costs about $2,500 per liter and is export-co… | I |
| Q91 | Superfluid film and fountain. Goal: a joined use of film creep or the fountain effect with one of your parts. Limits: creep escapes any open container; the fountain needs a heater and a porous plug.… | I |
| Q92 | Supercritical fluids. Goal: a fluid for your cavities or reverse mode in the 31 to 80 C window. Limits: 7 to 12 MPa inside a 150 um cavity, narrow heat-capacity peak, hazards. To beat: water in your… | I |
| Q93 | Condensates and supersolids. Goal: a joined use with your light-path parts. Limits: nanokelvin to cryogenic, or optically pumped with picosecond life at room temperature. To beat: your laser or LED e… | I |
| Q94 | Ionization and plasma. Goal: any use for cooling, bonding or speed. Limits: ozone about 10 ppm, high voltage, local gain only. To beat: your cold plate and your pitch rule. Which job, if any? | I |
| Q95 | Electrolysis and hydrogen. Goal: storage or power for a burst, a cold start or a place with no grid. Limits: round trip 27 to 45% against a battery's 75 to 90%; hydrogen is flammable. To beat: your b… | I |
| Q96 | Thermochemical stores and pumps. Goal: more heat per liter in the 45 to 120 C band. Limits: 0.2 to 2 GJ/m3 across candidates, slow kinetics, gas loops. To beat: 0.3 GJ/m3 for your sodium acetate stor… | I |
| Q97 | Caloric and thermoelectric. Goal: remove 512 W from a 1.21 cm2 column or return power from 45 to 120 C. Limits: W/cm3, COP, ZT, Carnot (Section 7). To beat: your cavity classes and your heat store. A… | I |
| Q98 | Gen-1 first market path. Which first: sale, licence or rental, and to whom among P1 to P4? China and other restricted destinations stay held for counsel. | L |
| Q99 | Rental model. Do you want a US-only rental (remote access) as a first path, given the 19 Nov 2026 rule? | L |
| Q101 | Sealed file. Do you want the optional sealed conclusions opened to counsel only, to you after you have answered, or never? | L |
| P-016 | A moving liquid metal could carry heat out of the cavity if something moved it with no moving parts. What would move it, and what would stop it from harming the stack? | I |
| P-018 | A module on the Moon has no air to carry heat away. What, in or around it, could help hold or move heat there? | I |
| P-019 | A shock or an earthquake hits the stack in all directions. What could soften it without adding heat or touching the light path? | I |
| P-020 | In places that corrode things, one leak or a bit of moisture ends a part. What rule would you set for sealing and drying a case? | I |
| P-021 | At the bottom of the sea the case is crushed from outside. How would you balance pressure without letting water near the optics? | I |
| P-028 | Shutters and cyclers need a gate that opens at set times. What would set the opening and what would hold it between steps? | I |
| P-030 | Pump and shutter timing could follow a fixed schedule. How would you write the schedule down, and how would it change with load? | I |
| P-031 | Turning parts push back on their mount. In space or under shock that push can matter. What would you do about it? | I |
| P-032 | Two turning parts could pass motion without touching. What would let them do that, and how much could they pass? | I |
| P-035 | Space has no air and a radiator that has to turn. What would join a turning radiator to the loop, and what would move heat between loops there? | I |
| P-038 | A layer can be a good conductor of heat and clear to light at once only with great care. What would you put in the same layer to do both? | I |
| P-039 | The same liquid could carry coolant and light through the hollow core. What would that liquid be, and how would you keep the light path clean? | I |
| P-040 | A gate and a rotor joint could both be closed by a magnet acting on the material between them. What material, and what would it close against? | I |
| P-041 | A heat store could sit inside a scaffold of another material. What goes in the store, what holds it, and what has to be true after a thousand cycles? | I |
| P-042 | Fibres in ice or in a wax store could change how it behaves. Which fibre, which fill, and what would you want it to do under load? | I |
| P-044 | A paste could act like a switch if its state changed with something you control. What would change it, and what would it switch? | I |
| P-045 | Mixed gases could fill a sealed space. What would you want a gas mix to do there? | I |
| P-046 | A powder could damp a vibration. Which powder, in what cell, and how would you test that it did? | I |
| P-047 | The side of the tower holds heat in. How would you get more of it out, and how much room does the side give you? | I |
| P-048 | The film between the tower top and the lid limits how much heat leaves. What would you want in that film to lower its resistance without raising its cost? | I |
| P-049 | A paste could be made to conduct better along one direction. What would you use to line it up, and how would you know it stayed lined up? | I |
| P-051 | A single-phase liquid in the cavity is safe but weaker. What would you do with a plain liquid to make up the difference? | I |
| P-052 | A store that soaks up heat should be small, cheap and reusable. What would it be made of, and how would it be held? | I |
| P-054 | The wrap around the tower carries heat to the plate, but the metals that conduct best are costly or heavy. What could carry heat cheaply and lightly? | I |
| P-055 | The coolant has to reach many places from one pipe. How would you split the flow so the pump works less and no place starves? | I |
| P-059 | A pressure wall made of wound fibre can be thin if wound the right way. How would you wind a pipe or hose wall under pressure? | I |
| P-060 | Reverse mode and the flood gate need something that triggers with no power. What would trigger them by temperature alone? | I |
| P-061 | Power to the tower loses heat in the lines. How would you shape the lines so the same copper loses less? | I |
| P-062 | Coolant hoses in the freed fan space must not collapse when bent or squeezed. How would you build one that does not? | I |
| P-063 | A tether between moving parts has to flex without breaking and without taking much force. How would you build one? | I |
| P-064 | A solid heat carrier has to be moved in a tight space. What would move it, and at what angle or pitch? | I |
| P-065 | A layer could pick out one colour of light and pass the rest. What kind of layer could do that in your stack? | I |
| P-067 | The first cooling measures work in the paper numbers but lose most of their gain in the worst case. What would you change in the heat path to keep it? | I |
| P-068 | The cavity coolant may not flow as well as the paper numbers assume. What would you do to protect heat removal when the pump or channel is worse than planned? | I |
| P-070 | Some losses show up only in the worst corner. Which of them would you design out, which would you test for, and which would you accept? | I |
| Q27b | Moon-module regolith burial as an insulator (optional idea held back from Q27): keep or drop? | I |
| Q74b | Which of worst, normal or best leads in front of a buyer, and which do you plan on? | S |

The five must-answer items now: **F1 (resolved, wait; the filing itself still needs the OK), F2 = Q53, F3 = Q74 (resolved except the lead-with call, Q74b), F4, F5 (resolved).**

## Top 10 resolutions in plain words

1. **Wait on filing.** the owner files once the inventions are right and not before the core and qubits are where required them (F1, Q47).
2. **Safer coolant.** required a coolant that is not toxic and does not burn, scored for speed, power, heat, cooling, bits and light; natural fills only where safe (Q23, Q60, P-015, P-050).
3. **Rotating keys, locks and clocks: everything is in.** All sizes, meshed and not, touching and contactless, in space and on Earth, tried alone and in combos; 'no rotors could be best' stays the baseline (Q35 to Q45, Q54, Q56 to Q59, P-025 to P-036).
4. **Each place gets its own setting.** Hot, cold, space, sea, underground: no single default (Q20, P-003, P-023).
5. **Recipes are trade secrets.** Pastes, settings, cutoffs, suppliers stay under NDA; counsel makes the final cut (Q32).
6. **Three cases always.** Worst, normal and best beside paper in every report; honest numbers (Q82, part of Q74/F3).
7. **Counsel looks at export before outside contact.** Nothing goes to the lawyer or anyone outside without the OK (F5).
8. **Hollow-core size is free to fit.** New sims: it moves TB/s per kW by 2% or less, so size it to leave no empty space (Q18, P-008).
9. **Latch and laser versions stay.** All three latch placements are offered; off-package lasers (tray plus rack backup) are kept as versions at a cost of about 5% to 14% TB/s per kW (P-009, P-069).
10. **More steps up and down the ladder.** In-between sizes, levels below the smallest product and more gens above 'best' are in, with organic and natural fills and magnet-plus-organic combos (P-001, P-002, P-004, Q22, P-037, P-043).

## Appendix A. The words used (word for word, dated)

- **[W1]** 17 Nov 2026,: “.”
- **[W2]** 18 Nov 2026,: “.”
- **[W3]** 17 Nov 2026,: “”
- **[W4]** 17 Nov 2026,: “?”
- **[W5]** 17 Nov 2026,: “.”
- **[W6]** 17 Nov 2026,: “.”
- **[W7]** 16 Nov 2026,: “”
- **[W8]** 17 Nov 2026,: “.”
- **[W9]** 17 Nov 2026,: “”
- **[W10]** 17 Nov 2026,: “”
- **[W11]** 17 Nov 2026,: “”
- **[W12]** 18 Nov 2026,: “.”
- **[W13]** 17 Nov 2026,: “make sure all fits etc.”
- **[W14]** 16 Nov 2026,: “.”
- **[W15]** 16 Nov 2026,: “.”
- **[W16]** 16 Nov 2026,: “”
- **[W17]** 16 Nov 2026,: “”
- **[W18]** 17 Nov 2026,: “A6: adopt as a tier route”
- **[W19]** 17 Nov 2026,: “?”
- **[W20]** 18 Nov 2026,: “Down feather etc”
- **[W21]** 18 Nov 2026,: “”
- **[W22]** 18 Nov 2026,: “.”
- **[W23]** 18 Nov 2026,: “.”
- **[W24]** 17 Nov 2026,: “.”
- **[W25]** 17 Nov 2026, 1:21 to (delegated pick, recorded with the 1:36 PM words ): “Recipes, settings, cutoffs, suppliers, cost models, and the US-only line stay NDA trade secrets. Counsel makes the final cut.”
- **[W26]** 18 Nov 2026,: “?”
- **[W27]** 18 Nov 2026, (numbering): “.”
- **[W28]** 18 Nov 2026,: “.”
- **[W29]** 18 Nov 2026, (verbatim as kept in the journal memory): “.”
- **[W30]** 18 Nov 2026,: “”
- **[W31]** 17 Nov 2026,: “”
- **[W32]** 18 Nov 2026,: “”
- **[W33]** 18 Nov 2026, (the pick of all 6 catalog features; the optional record, not the exact words): “a "best for" line; buy, rent or custom options; honest worst/middle/best numbers; a pick-by-need guide; comparison to today's chips using public figures; and version/gen labels.”
- **[W34]** 17 Nov 2026,: “.”
- **[W35]** 17 Nov 2026,: “”
- **[W36]** 16 Nov 2026,: “.”
- **[W37]** 18 Nov 2026,: “.”
- **[W38]** 17 Nov 2026,: “1. Yes 2. Yes go”
- **[W39]** 17 Nov 2026, (the card the owner answered): “A11, "Keep the export-flagged cooling and hull pieces for the lawyer to review, or drop them?"”
- **[W40]** 18 Nov 2026,: “.”
- **[W41]** 17 Nov 2026,: “.”
- **[W42]** 17 Nov 2026,: “”
- **[W43]** 17 Nov 2026,: “”
- **[W44]** 17 Nov 2026,: “.”
- **[W45]** 17 Nov 2026,: “.”
- **[W46]** 17 Nov 2026,: “”
- **[W47]** 17 Nov 2026,: “”
- **[W48]** 16 Nov 2026, and: “Latch do all 3”
- **[W49]** 16 Nov 2026,: “Latch: all three placements as versions”
- **[W50]** 16 Nov 2026,: “[card@1764]”
- **[W51]** 16 Nov 2026,: “”
- **[W52]** 17 Nov 2026,: “.”
- **[W53]** 17 Nov 2026,: “?”
- **[W54]** 17 Nov 2026,: “.”
- **[W55]** 17 Nov 2026,: “.”
- **[W56]** 17 Nov 2026,: “.”
- **[W57]** 12 Nov 2026,: “.”
- **[W58]** 16 Nov 2026,: “[logB-4064]”

## Appendix B. Checks and files

- Quotes: each quote was checked as an exact text match against the idea log, the decision-round file, the software brief and the journal; the 7:17 AM filing words come from the journal memory.
- New sims: `work-qr-2026-11-18/vs_run.py`, `vs_summary.json` (111 runs). Questions pulled from the source lists into `questions.json` (180 entries).
- Sealed file: this pass appended a section; the earlier sections are untouched.
- Private; not a filing; not legal advice. Nothing was filed, sent, paid, published or shared.