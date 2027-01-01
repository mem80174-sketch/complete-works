# Improvement sizing for the 42 "room to improve" items 
Private to the project (sole inventor). Built Tue Dec 1, 2026 (PT). Not a filing. Nothing filed, sent or changed in any packet.

All numbers are first-order sims or published figures. Every one still needs a real-world test. Do not put these numbers in claims. Inputs marked ASSUMED are guesses that need data.

## What this answers
You asked (Dec 1 2026): "Please run" - sim a fix for each of the 42 items and show how much each gains, so we know which are worth a new filing. Every fix below comes from your own items and words (source shown). Ideas that are mine are kept out of this report; they sit in the sealed options file for you to accept or reject.

## Counts
- **NEW PROVISIONAL SOON**: 5
- **STACK AT CONVERSION**: 19
- **NOT WORTH IT**: 16
- **sealed (held for counsel review)**: 2

Re-tag notes: 4 items were flagged by a sim about a different use (#64, #148, #172, #226). Their own ideas have no sim shortfall. Suggest moving #64, #148 and #172 to WAITING ON REAL TESTING, and #226 to AT LIMIT.

## New provisional soon (big gain, new matter)
1. **#378 Plug-in memory stick** - from 17.0x too much power for a DIMM slot to 0.21x (fits), by sizing the towers to the stick's own link speed (your  words: ""). #378 is in no filed packet. Open item: the interface chip's power is not modelled yet and must be added before filing.
2. **Exhaust-heat lane on #260, #330, #331, #348** (with #379 heat split cell) - from 12.4% of exhaust heat back as electricity to 19.9% work-equivalent, and 73% of the heat put to some use, by running the cell's cold side warm and using the leftover heat as heat (your #106 "",  and #26 "one feeds heat one power"). New matter because #379 is unfiled. #379 is already on counsel's Dec 7 list to check against #106 and #210 first.

## Top gains
| # | Item | Before | After | Gain | Call |
|---|---|---|---|---|---|
| #378 | Plug-in memory stick (lowest C-tier buyer option) | 17.0x power cut still needed (DIMM slot) | 0.21x (fits; E3.S 0.03x, card 0.02x) before the interface chip | -16.8x (-99%) | NEW PROVISIONAL SOON |
| #1 | Self-propelled service / care vehicle (Starhitch / Lifehaven) | 0.027 of diesel range per kg (sodium-ion, mid) | 1.0 of diesel (SOFC-GT up to 1.6) | +0.973 (+3,604%) | STACK AT CONVERSION |
| #7, #81, #82, #97 | Prism / periscope light routing (optical stack #7, coatings #81/#97, multiple prisms #82) | 7.6 deg field, 78% light (mid) | 84 deg field, 77% light | +76.6 deg (+1,008% field; -1.6 pts light) | STACK AT CONVERSION |
| #111, #112, #113 | Camera + pixel skins that match the background (cameras #111, pixels+prisms #112, spread/combined pixels #113) | 0.15 brightness match vs bright sky (worst); 1.7% of view directions (mid) | 0.44 match in shade (1.0 sunlit); 15.3% of view directions | +0.29 match; +13.6 pts views (+193% match; +800% views) | STACK AT CONVERSION |
| #302 | Learning security observer, ask-first + all-undoable (flag came from the tsunami barrier timing) | 13.8% of near-field tsunamis met in time (worst) | 99.5% | +85.7 pts (+621%) | STACK AT CONVERSION |
| #224, #253, #254, #259 | Capsule marks / dots / fade layers (pill capsule #224, bits-per-step #253, inbound marking #254, no-fade fuel capsules #259) | 11.11% of the link on marks (worst); 3.03% mid | 0.39% worst; 0.16% mid | -10.7 pts worst (-96%) | STACK AT CONVERSION |
| #316 | Tsunami stop / bounce-back + energy device | 72.9% of the wave energy passes one row (crest 80% of depth) | 4.3% passes | -68.6 pts (-94%) | STACK AT CONVERSION |
| #225 | C-shape lined with diodes | 30% of a 1 V signal lost per diode (mid; 10-70%) | 2.0% at 10 GHz (0% at 1 GHz; 14.7% at 30 GHz) | -28 pts (-93%) | STACK AT CONVERSION |
| #126 | Card 2 store redesign: store works like the prism memory, using light, pixels and colours | 83 layers needed to match DRAM | 11 layers | -72 layers (-87%) | STACK AT CONVERSION |
| #269 | Batteries, every type (flag came from battery-plane range) | 322 km battery plane (mid) | 1,588 km | +1,266 km (+393%) | STACK AT CONVERSION |
| #260, #330, #331, #348 | Exhaust-heat recovery lane on large engine/exhaust items (store-feed #260, List-B bonds #330, cleanup to biodiesel #331, grid backup #348) | 12.4% of exhaust heat back as electricity (mid) | 19.9% work-equivalent (73% of the heat put to some use) | +7.5 pts (+61%) | NEW PROVISIONAL SOON |
| #212 | Replacing / removing the analog front end of an ADC or DAC | fails as worded; ~7.0 effective bits at 10 GHz | ~10.3 effective bits | +3.3 bits (+47%) | STACK AT CONVERSION |

## Per-item results
| # | Plain name | Now | Best fix (the source) | New figure | Gain | Physics-bound? | New matter? | Call |
|---|---|---|---|---|---|---|---|---|
| 1 | Self-propelled service and care vehicle with interlocked deployable work bay (… | 0.027 of diesel range per kg (sodium-ion, mid) | E-fuel from the plant in the same drive (P); hybrid 0.51 (M); Li-S 0.084 (C) | 1.0 of diesel (SOFC-GT up to 1.6) | +0.973 (+3,604%) | Batteries alone: YES (energy per kg is chemistry-bound, ~1/12-1/40 of diesel). With the e-fuel mode: range per kg matches diesel; SOFC-GT up to ~1.6x but bulky stack. | Likely NO for the e-fuel/hybrid modes as such (e-fuel in PN-8BC/PN-8E1/E2; Li-S, sodium-ion in PPA-17); YES for tying them to the PPA-1 vehicle (PPA-1 filed Nov 23, before  words) | STACK AT CONVERSION - by Nov 23, 2027 |
| 7 | Optical memory / light-path stack with wireless and light-based bits, plus lat… | 7.6 deg field, 78% light (mid) | The lens stack + 3 prisms side by side as a compound array (P); lens stack alone 28 deg (M) | 84 deg field, 77% light | +76.6 deg (+1,008% field; -1.6 pts light) | Partly: brightness (etendue) rule means field x aperture cannot grow for free; each relay costs ~2-4% light; wide field needs more channels (seams). | Mostly NO: lens stacks (#57), magnifying glass, multiple prisms, reflective coatings and compound arrays are each in filed text (PN-8A, PN-8D, PPA-17). The combination on the blind-spot route and the sized field figures are new detail. | STACK AT CONVERSION - by Nov 23, 2027 |
| 8 | Value-dependent short / long split paths: common value takes the short path | 1.193x the cost of LFP + diesel (mid) | Syldrun flex 30% + more heat recapture (P); flex only 1.122 (M); heat only 1.140 (C) | 1.083x | -0.110 (-9.2%) | No, it is a cost gap. Heat credit is small by physics (low-grade heat); the real lever is how much of the multi-day lull load can wait. | NO for the levers (Syldrun routing, stores, heat store are filed); the break-even flex share is a new number only. | NOT WORTH IT |
| 10 | Pulsed or change-only light source used with the latch, with later pulse-contr… | 42.2% laser energy saved (worst); 76.9% mid | Longer latch-held bursts, 1,024 bits (P); 256 bits (M) | 49.5% worst; 79.8% mid | +7.3 pts worst; +2.9 mid (+17% worst; +3.8% mid) | YES, nearly: saving can never exceed the share of bits that do not change (50/80/95%). 1,024-bit bursts reach 49.0/79.8/95.0 of that. | NO (burst grouping by the latch is in the filed text); new detail is only the burst-size sweep and its delay cost. | NOT WORTH IT |
| 26 | Heat/power cross-feed loop, plus a battery like on the HBM | 1.193x the cost of LFP + diesel (mid) | Syldrun flex 30% + more heat recapture (P); flex only 1.122 (M); heat only 1.140 (C) | 1.083x | -0.110 (-9.2%) | No, it is a cost gap. Heat credit is small by physics (low-grade heat); the real lever is how much of the multi-day lull load can wait. | NO for the levers (Syldrun routing, stores, heat store are filed); the break-even flex share is a new number only. | NOT WORTH IT |
| 64 | C2 pocket-trigger mode: storing mode | 8.8 years to clear (mid) | 3x the rafts from the self-building factory (M) | 2.9 years | -5.9 yr (-67% (but 3x cost)) | No, but it is a scale/cost lever, not a better design: 3x rafts = 3x cost. The real unknown is catch per raft in dilute water. | NO (cleanup fleet and self-building factory are filed in PN-8E1 / PN-8A family). | NOT WORTH IT |
| 79 | Ocean-wave concepts and all related wave ideas: wave motion, swells, crests/tr… | space watering costs ~2,657x more energy per tonne than desalting | Drop space watering; the Earth-side wave/island plant (already wins) | n/a | n/a (n/a) | YES for space watering (orbital energy). Nothing to improve there; the Earth-side route already wins. | NO (desalination with the plants is in PN-8A / PN-8BC / PN-8E filed text). | NOT WORTH IT |
| 81 | Prism reflective coatings: reflective/mirror coatings on any or all of a prism… | 7.6 deg field, 78% light (mid) | The lens stack + 3 prisms side by side as a compound array (P); lens stack alone 28 deg (M) | 84 deg field, 77% light | +76.6 deg (+1,008% field; -1.6 pts light) | Partly: brightness (etendue) rule means field x aperture cannot grow for free; each relay costs ~2-4% light; wide field needs more channels (seams). | Mostly NO: lens stacks (#57), magnifying glass, multiple prisms, reflective coatings and compound arrays are each in filed text (PN-8A, PN-8D, PPA-17). The combination on the blind-spot route and the sized field figures are new detail. | STACK AT CONVERSION - by Nov 24, 2027 |
| 82 | Multiple-prisms check: check using multiple prisms in anything - sweep counts,… | 7.6 deg field, 78% light (mid) | The lens stack + 3 prisms side by side as a compound array (P); lens stack alone 28 deg (M) | 84 deg field, 77% light | +76.6 deg (+1,008% field; -1.6 pts light) | Partly: brightness (etendue) rule means field x aperture cannot grow for free; each relay costs ~2-4% light; wide field needs more channels (seams). | Mostly NO: lens stacks (#57), magnifying glass, multiple prisms, reflective coatings and compound arrays are each in filed text (PN-8A, PN-8D, PPA-17). The combination on the blind-spot route and the sized field figures are new detail. | STACK AT CONVERSION - by Dec 1, 2027 |
| 86 | The STORES (energy/data storage buffers) as a source that funds the loop: stor… | 1.193x the cost of LFP + diesel (mid) | Syldrun flex 30% + more heat recapture (P); flex only 1.122 (M); heat only 1.140 (C) | 1.083x | -0.110 (-9.2%) | No, it is a cost gap. Heat credit is small by physics (low-grade heat); the real lever is how much of the multi-day lull load can wait. | NO for the levers (Syldrun routing, stores, heat store are filed); the break-even flex share is a new number only. | NOT WORTH IT |
| 97 | Reflective : try the reflective/… | 7.6 deg field, 78% light (mid) | The lens stack + 3 prisms side by side as a compound array (P); lens stack alone 28 deg (M) | 84 deg field, 77% light | +76.6 deg (+1,008% field; -1.6 pts light) | Partly: brightness (etendue) rule means field x aperture cannot grow for free; each relay costs ~2-4% light; wide field needs more channels (seams). | Mostly NO: lens stacks (#57), magnifying glass, multiple prisms, reflective coatings and compound arrays are each in filed text (PN-8A, PN-8D, PPA-17). The combination on the blind-spot route and the sized field figures are new detail. | STACK AT CONVERSION - by Dec 1, 2027 |
| 106 | Waste-heat harvest + storage + reuse loop: convert excess heat to electricity … | 1.193x the cost of LFP + diesel (mid) | Syldrun flex 30% + more heat recapture (P); flex only 1.122 (M); heat only 1.140 (C) | 1.083x | -0.110 (-9.2%) | No, it is a cost gap. Heat credit is small by physics (low-grade heat); the real lever is how much of the multi-day lull load can wait. | NO for the levers (Syldrun routing, stores, heat store are filed); the break-even flex share is a new number only. | NOT WORTH IT |
| 111 | Include cameras and how they work, applied inside the inventions (could help a… | 0.15 brightness match vs bright sky (worst); 1.7% of view directions (mid) | Reflective under-layer (the #97) + prisms sending 9 views (the #112/#113) | 0.44 match in shade (1.0 sunlit); 15.3% of view directions | +0.29 match; +13.6 pts views (+193% match; +800% views) | Partly: a reflector cannot copy the sky colour/pattern by itself (panel still needed); multi-view trades resolution 1:1 for view count. | NO for the parts (reflective coatings, pixels + prisms filed in PN-8A/PN-8D); the sized match and view figures are new detail. | STACK AT CONVERSION - by Dec 1, 2027 |
| 112 | Use , and combine that … | 0.15 brightness match vs bright sky (worst); 1.7% of view directions (mid) | Reflective under-layer (the #97) + prisms sending 9 views (the #112/#113) | 0.44 match in shade (1.0 sunlit); 15.3% of view directions | +0.29 match; +13.6 pts views (+193% match; +800% views) | Partly: a reflector cannot copy the sky colour/pattern by itself (panel still needed); multi-view trades resolution 1:1 for view count. | NO for the parts (reflective coatings, pixels + prisms filed in PN-8A/PN-8D); the sized match and view figures are new detail. | STACK AT CONVERSION - by Dec 1, 2027 |
| 113 | Extend pixels-anywhere / color / prism work to *changing* pixels, *spreading* … | 0.15 brightness match vs bright sky (worst); 1.7% of view directions (mid) | Reflective under-layer (the #97) + prisms sending 9 views (the #112/#113) | 0.44 match in shade (1.0 sunlit); 15.3% of view directions | +0.29 match; +13.6 pts views (+193% match; +800% views) | Partly: a reflector cannot copy the sky colour/pattern by itself (panel still needed); multi-view trades resolution 1:1 for view count. | NO for the parts (reflective coatings, pixels + prisms filed in PN-8A/PN-8D); the sized match and view figures are new detail. | STACK AT CONVERSION - by Dec 1, 2027 |
| 126 | Card 2 store redesign: instead of tiny cells, reinvent that store piece to fun… | 83 layers needed to match DRAM | 4 colours x 2 brightness levels per spot (P); 4 colours 21 (M); 2 colours 42 (C) | 11 layers | -72 layers (-87%) | Partly: spot size is diffraction-bound (~lambda); gains come only from layers x colours x levels, each with crosstalk cost. | NO for colours/pixels (in #126/#112 filed text, PN-8A); the layer-count sizing is new detail. | STACK AT CONVERSION - by Dec 1, 2027 |
| 148 | Card 2 path / flow throttle-check: when the tough road is at a standstill or s… | PASS (no shortfall; frame strength needs a test) | none - re-tag WAITING ON REAL TESTING | n/a | n/a (n/a) | n/a (the sim already passes) | n/a | NOT WORTH IT |
| 172 | Magnetic charge-pull and road-tilt actuation to slide path carriers side to si… | flag is the storm-air FAIL, not this item | none - re-tag WAITING ON REAL TESTING | n/a | n/a (n/a) | YES for storm air (physics). Not applicable to #172. | n/a | NOT WORTH IT |
| 200 |  les… | wide core carries ~20 MHz km; narrowing loses light | none beats the brightness rule; at most "never narrows" | n/a | n/a (n/a) | YES (brightness / etendue rule): wide-in and narrow-fast cannot both be had in one passive cable. the honesty note already says the narrowest section sets throughput. | NO. | NOT WORTH IT |
| 201 | Fiber optics uses the already-logged prism, diffraction, and angle-bounce idea… | 0.14 dB/km best glass | Air-core guiding by angle-bounce (the #201 words) = public hollow-core fibre | 0.091 dB/km (published record) | -0.049 dB/km (-35% loss (+54% span)) | YES for solid glass (Rayleigh floor). The gain exists only in the hollow-core route, which is PUBLIC prior art. | NO in a useful sense: hollow-core fiber is public (Southampton / Microsoft). Hollow-core is also already named in PPA-17, PPA-20A/B and PN-8BC. | NOT WORTH IT |
| 212 | Replacing or removing the analog front end of an ADC or DAC, because the analo… | fails as worded; ~7.0 effective bits at 10 GHz | Reword to 'minimal analog' (the #222) + the optics converter as sampler (#216) | ~10.3 effective bits | +3.3 bits (+47%) | YES: some analog boundary always stays (the world is analog); only how little analog is left can change. | NO: 'minimal analog' (#222) and the optics converter (#216) are the filed rows; it is a wording change at conversion. | STACK AT CONVERSION - by Nov 24, 2027 |
| 224 | A pill-capsule combo: an outer sacrificial fade layer, like a capsule that can… | 11.11% of the link on marks (worst); 3.03% mid | One capsule round a bigger group of bits + marks sized by distance (the #224) (P) | 0.39% worst; 0.16% mid | -10.7 pts worst (-96%) | No, it is arithmetic; the trade-off is delay and resend size. | NO (capsule wrapping and distance-timed fades are in filed text); only the sizing is new. | STACK AT CONVERSION - by Nov 23, 2027 |
| 225 | A C-shape lined with diodes, and diode lining in other places too maybe (… | 30% of a 1 V signal lost per diode (mid; 10-70%) | Diodes as a lining along the sides (the 'lined with diodes'), not across the path | 2.0% at 10 GHz (0% at 1 GHz; 14.7% at 30 GHz) | -28 pts (-93%) | No for guards; a diode IN the path always drops ~0.1-0.7 V (physics). | NO: the 'lined with diodes' words are filed (PPA-FS-A, PN-8D); the electrical hookup choice is an implementation option (sealed file). | STACK AT CONVERSION - by Dec 1, 2027 |
| 226 | Tiny switches, like the wall switches in a house that turn a light on and off,… | 1,000-100,000x slower than logic | none - the on/off use already passes; re-tag AT LIMIT | n/a | n/a (n/a) | YES for logic speed. The on/off (power gating) use already passes. | n/a | NOT WORTH IT |
| 253 | Capsule dots applied to the conversion core's bits-per-step lever (re… | 11.11% of the link on marks (worst); 3.03% mid | One capsule round a bigger group of bits + marks sized by distance (the #224) (P) | 0.39% worst; 0.16% mid | -10.7 pts worst (-96%) | No, it is arithmetic; the trade-off is delay and resend size. | NO (capsule wrapping and distance-timed fades are in filed text); only the sizing is new. | STACK AT CONVERSION - by Dec 1, 2027 |
| 254 | Inbound gets the same bubble and marking treatment as outbound; the d… | 11.11% of the link on marks (worst); 3.03% mid | One capsule round a bigger group of bits + marks sized by distance (the #224) (P) | 0.39% worst; 0.16% mid | -10.7 pts worst (-96%) | No, it is arithmetic; the trade-off is delay and resend size. | NO (capsule wrapping and distance-timed fades are in filed text); only the sizing is new. | STACK AT CONVERSION - by Nov 23, 2027 |
| 259 | No-fade capsules and dots carried especially on top-layer path carrie… | 11.11% of the link on marks (worst); 3.03% mid | One capsule round a bigger group of bits + marks sized by distance (the #224) (P) | 0.39% worst; 0.16% mid | -10.7 pts worst (-96%) | No, it is arithmetic; the trade-off is delay and resend size. | NO (capsule wrapping and distance-timed fades are in filed text); only the sizing is new. | STACK AT CONVERSION - by Dec 1, 2027 |
| 260 | Store-feed and everywhere application of the already-logged stacked-c… | 12.4% of exhaust heat back as electricity (mid) | Cascade: cell cold side at 80 C, leftover heat used as heat (the #106/#26) (M); better material ZT 1.5: 15.9% (C) | 19.9% work-equivalent (73% of the heat put to some use) | +7.5 pts (+61%) | YES for electricity: Carnot ceiling 55.7% at mid and real cells reach only ~12-17%. The big jump is only in total heat USE (heat used as heat), not in electricity. | YES for applying #379 (unfiled) to these rows; the heat-reuse cascade itself uses the filed #106/#26 words. Goes with #379, which is already on counsel's list. | NEW PROVISIONAL SOON |
| 269 | BATTERIES, every type (in PPA-17) | 322 km battery plane (mid) | Hydrogen + fuel cell from the fuel sweep (P); Li-S 610 km (M); solid-state 441 km (C) | 1,588 km | +1,266 km (+393%) | YES for batteries (chemistry-bound energy per kg). Best battery (Li-S) ~1.5-1.9x Li-ion; the big gain needs a fuel. | NO (battery types, Li-S, hydrogen in PPA-17 / PPA-19 / PN-8E filed text). | STACK AT CONVERSION - by Nov 24, 2027 |
| 274 | NEW STRUCTURES + PARTICLE-ACCELERATOR PRINCIPLES (in PPA-17) | whole clear airframe fails on toughness (0.12x aluminium) | none from the words closes it; see-through panels already pass | n/a | n/a (n/a) | YES for a whole see-through primary airframe today (fracture toughness of clear solids). | n/a; a frame-plus-clear-panel layout is in the sealed options file only. | NOT WORTH IT |
| 285 | EYE-LIKE SENSING (in PPA-17) | 0 of 5 object classes at worst | none clearly from the words (option sealed) | n/a | n/a (n/a) | YES for objects on crossing paths at km/s with short warning (cannot be caught). | n/a (no the-sourced fix; electric propulsion is public). | NOT WORTH IT |
| 301 | SELF-BUILDING AUTONOMOUS FACTORY: whole factories built super fast by a self-b… | $1.54/L e-diesel vs ~$0.75/L fossil (mid) | none: even free power leaves $0.95/L (1.27x fossil) | n/a | n/a (n/a) | Cost-bound: even with free power the mid case is ~1.27x fossil, because plant cost and carbon source dominate. Only cheaper bought equipment (not a sim lever) closes it. | n/a | NOT WORTH IT |
| 302 | LEARNING SECURITY OBSERVER, ASK-FIRST + ALL-UNDOABLE: a learning security obse… | 13.8% of near-field tsunamis met in time (worst) | Fast inflate-style rise (the #262 'apply it to the rest') + automatic rise because it is undoable (the #302) | 99.5% | +85.7 pts (+621%) | Partly: the earliest near-field waves (a few minutes) are always missed. Note the "farther from shore" placement makes this worse for near-field waves (the wave reaches it sooner). | NO (undoable/auto in PN-8E1; inflatable sections in PPA-16; tsunami device in PN-8D); sizing only. | STACK AT CONVERSION - by Nov 23, 2027 |
| 316 | TSUNAMI STOP / BOUNCE-BACK + ENERGY DEVICE: an underwater (or partly above-wat… | 72.9% of the wave energy passes one row (crest 80% of depth) | Several rows ('Multplie pillar or rows'): 3 rows 38.8% (M); 5 rows at 90% crest 4.3% (P) | 4.3% passes | -68.6 pts (-94%) | Partly: energy is reflected (the bounce-back), not destroyed; reflected energy goes back out to sea. Harvesting it is limited by device size. | NO: the 'multiple pillar or rows' words are in filed PN-8E1/PN-8E2; the row-count sizing is new detail. | STACK AT CONVERSION - by Dec 1, 2027 |
| 318 | SPIDEY SPACE VERSION + ALL-SHAPES SWEEP (/; #305 family): "build a… | sealed | sealed | sealed | sealed (sealed) | sealed | sealed | sealed (held for counsel review) |
| 319 | NEW FUEL + BEST FUEL/POWER COMBOS FOR ALL the PLATFORMS : "Ok so the b… | $1.54 per litre of work (mid), ~2.1x fossil | Use it in the SOFC-GT form (#319) | $0.96 per diesel-equivalent litre (~1.28x fossil) | -$0.59 (-38%) | No; cost gap shrinks from ~2.1x to ~1.3x fossil at mid, beats fossil only in the best case. | NO (SOFC / e-fuel in PN-8E1/PN-8E2 filed text). | STACK AT CONVERSION - by Nov 30, 2027 |
| 322 | HELIOMESH + HELIOMESH PRIME (the space solar power relay chain) + STATION POWE… | sealed | sealed | sealed | sealed (sealed) | sealed | sealed | sealed (held for counsel review) |
| 324 | GIANT SPIDER CARRIER — ship-lift / straddle-carrier form that loads as many sp… | 78.4 t payload (mid) | none new: the short-hop mode (112.8 t) already logged and filed | n/a | n/a (n/a) | YES (rotor lift ceiling). | NO. | NOT WORTH IT |
| 330 | Break or add to bonds in List-B materials so they can fuel or become better ma… | 12.4% of exhaust heat back as electricity (mid) | Cascade: cell cold side at 80 C, leftover heat used as heat (the #106/#26) (M); better material ZT 1.5: 15.9% (C) | 19.9% work-equivalent (73% of the heat put to some use) | +7.5 pts (+61%) | YES for electricity: Carnot ceiling 55.7% at mid and real cells reach only ~12-17%. The big jump is only in total heat USE (heat used as heat), not in electricity. | YES for applying #379 (unfiled) to these rows; the heat-reuse cascade itself uses the filed #106/#26 words. Goes with #379, which is already on counsel's list. | NEW PROVISIONAL SOON |
| 331 | Spider-family cleanup reused as biodiesel, fertilizer, or broken-down compound… | 12.4% of exhaust heat back as electricity (mid) | Cascade: cell cold side at 80 C, leftover heat used as heat (the #106/#26) (M); better material ZT 1.5: 15.9% (C) | 19.9% work-equivalent (73% of the heat put to some use) | +7.5 pts (+61%) | YES for electricity: Carnot ceiling 55.7% at mid and real cells reach only ~12-17%. The big jump is only in total heat USE (heat used as heat), not in electricity. | YES for applying #379 (unfiled) to these rows; the heat-reuse cascade itself uses the filed #106/#26 words. Goes with #379, which is already on counsel's list. | NEW PROVISIONAL SOON |
| 348 | Backup tapped into the grid itself, double-connected, to handle a surge of ene… | 12.4% of exhaust heat back as electricity (mid) | Cascade: cell cold side at 80 C, leftover heat used as heat (the #106/#26) (M); better material ZT 1.5: 15.9% (C) | 19.9% work-equivalent (73% of the heat put to some use) | +7.5 pts (+61%) | YES for electricity: Carnot ceiling 55.7% at mid and real cells reach only ~12-17%. The big jump is only in total heat USE (heat used as heat), not in electricity. | YES for applying #379 (unfiled) to these rows; the heat-reuse cascade itself uses the filed #106/#26 words. Goes with #379, which is already on counsel's list. | NEW PROVISIONAL SOON |
| 378 | Plug-in memory stick family: lowest C-tier buyer options in the memory family,… | 17.0x power cut still needed (DIMM slot) | Size the towers to the stick's own link speed (the 'smaller stacks and or less') | 0.21x (fits; E3.S 0.03x, card 0.02x) before the interface chip | -16.8x (-99%) | No: the stick is link-limited anyway, so only a small slice of tower power is ever useful. | YES: #378 is not in any filed packet. Interface choices are in sealed options only. | NEW PROVISIONAL SOON |

## Details by group (modes kept as tiers, C < M < P)
### G1: #1 - Self-propelled service / care vehicle (Starhitch / Lifehaven)
- Measure: usable energy per kg carried, as a share of diesel (1.0 = same range per kg as diesel)
- Now: {"worst": 0.025, "mid": 0.027, "best": 0.029} (from `noil_powertrain_compare_344, sodium-ion row`)
- C: Li-S pack (the #269 'batteries, every type') -> {"worst": 0.076, "mid": 0.084, "best": 0.092}
- M: Hybrid: half battery, half e-fuel by mass (: ''); 50/50 split ASSUMED -> {"worst": 0.512, "mid": 0.513, "best": 0.514}
- P: E-fuel from the plant in the same drive (the #319 new-fuel sweep  + plant PICK183); SOFC-GT form (#319) shown as upper mode -> {"worst": 1.0, "mid": 1.0, "best": 1.0, "upper_mode": {"worst": 1.681, "mid": 1.612, "best": 1.54}}
- Method: derived from public energy densities already in the library (EIA/DOE LHVs; maker/review figures); no new inputs except the 50/50 hybrid split (ASSUMED)
- Physics-bound: Batteries alone: YES (energy per kg is chemistry-bound, ~1/12-1/40 of diesel). With the e-fuel mode: range per kg matches diesel; SOFC-GT up to ~1.6x but bulky stack.
- New matter: Likely NO for the e-fuel/hybrid modes as such (e-fuel in PN-8BC/PN-8E1/E2; Li-S, sodium-ion in PPA-17); YES for tying them to the PPA-1 vehicle (PPA-1 filed Nov 23, before  words)
- Confidence: medium (public energy figures; sim). Sim only; needs a real-world test.

### G2: #7, #81, #82, #97 - Prism / periscope light routing (optical stack #7, coatings #81/#97, multiple prisms #82)
- Measure: full field of view passed around the blind spot (degrees), with light passed (share)
- Now: {"field_deg": 7.6, "light": {"worst": 0.582, "mid": 0.782, "best": 0.953}} (from `prism_route_74 + geometric acceptance of a mirror tube (L 0.30 m, D 0.04 m ASSUMED)`)
- C: Mirror tube with the per-surface coatings only (#81) -> {"field_deg": 7.6, "light": [0.582, 0.782, 0.953]}
- M: Add the lens stack / magnifying glass as relay lenses, f/2 ('', #57  ; 'Include magnify glass n concepts') -> {"field_deg": 28.1, "relay_stages": 1, "light": [0.559, 0.766, 0.945]}
- P: f/2 lens stack + the multiple prisms side by side as a compound array (#82 'checking multiple prisms in anything', ; #285 compound arrays 'wide view, no moving parts'), 3 channels -> {"field_deg": 84.2, "relay_stages": 1, "light": [0.559, 0.766, 0.945]}
- Method: first-order geometric optics: field from lens f-number (atan 1/2F); relay count = L/(4f); coated-surface loss as in the library; seams between the 3 channels not modelled (needs ray-trace + bench)
- Physics-bound: Partly: brightness (etendue) rule means field x aperture cannot grow for free; each relay costs ~2-4% light; wide field needs more channels (seams).
- New matter: Mostly NO: lens stacks (#57), magnifying glass, multiple prisms, reflective coatings and compound arrays are each in filed text (PN-8A, PN-8D, PPA-17). The combination on the blind-spot route and the sized field figures are new detail.
- Confidence: low (first-order optics; tube size ASSUMED; seams not modelled). Sim only; needs a real-world test.

### G3: #8, #26, #86, #106 - Two-store power pack funded by the stores / heat loop (#8 split paths row, #26 cross-feed, #86 stores, #106 heat harvest)
- Measure: two-store pack cost / (LFP + diesel backup) cost per kW-year of firm power (1.0 = equal; below 1 = cheaper)
- Now: {"worst": 1.255, "mid": 1.193, "best": 1.181} (from `two_store_pack_341`)
- C: More of the heat recapture into the heat store (#106 '',  ; #26 'one feeds heat one power'): capture 40/60/80% ASSUMED (<= loss heat) -> {"worst": 1.2, "mid": 1.14, "best": 1.147}
- M: Syldrun flex: the control layer shifts 30% of the lull load in time (Syldrun routing per hour, HSYLCTL1; 'Syldrun flex across all the plants'); applied to BOTH packs for a fair test; 30% ASSUMED -> {"worst": 1.187, "mid": 1.122, "best": 1.066}
- P: Both together (flex 30% + heat 40/60/80%) -> {"worst": 1.145, "mid": 1.083, "best": 1.042}
- flex sweep: {"0.1": [1.234, 1.17, 1.143], "0.2": [1.211, 1.146, 1.105], "0.3": [1.187, 1.122, 1.066], "0.4": [1.162, 1.096, 1.026], "0.5": [1.135, 1.069, 0.985]}
- breakeven flex share: {"worst": 0.92, "mid": 0.74, "best": 0.47}
- Method: same cost model as two_store_pack_341 (public capex bands); only the lull energy (flex share) and heat-capture share changed; flex share and capture are ASSUMED (no measured load data)
- Physics-bound: No, it is a cost gap. Heat credit is small by physics (low-grade heat); the real lever is how much of the multi-day lull load can wait.
- New matter: NO for the levers (Syldrun routing, stores, heat store are filed); the break-even flex share is a new number only.
- Confidence: low (flex share and heat capture ASSUMED). Sim only; needs a real-world test.

### G4: #10 - Pulsed / change-only light source with the latch
- Measure: % laser energy saved vs always-on (best burst size)
- Now: {"worst": 42.2, "mid": 76.9, "best": 94.2} (from `latch_pulse_tower_ (bursts up to 64 bits)`)
- C: Bursts of 64 (current) -> {"worst": 42.2, "mid": 76.9, "best": 94.2}
- M: Longer latch-held bursts, 256 bits (the 'pulsed the laser ... ') -> {"worst": 48.0, "mid": 79.2, "best": 94.8}
- P: Bursts of 1,024 bits (holding delay ~102 ns at 10 Gb/s) -> {"worst": 49.5, "mid": 79.8, "best": 95.0}
- ceiling: {"worst": 50.0, "mid": 80.0, "best": 95.0}
- Method: library formula, burst size extended; turn-on 1 ns (public), 10 Gb/s slot ASSUMED
- Physics-bound: YES, nearly: saving can never exceed the share of bits that do not change (50/80/95%). 1,024-bit bursts reach 49.0/79.8/95.0 of that.
- New matter: NO (burst grouping by the latch is in the filed text); new detail is only the burst-size sweep and its delay cost.
- Confidence: medium (formula; rates ASSUMED). Sim only; needs a real-world test.

### G5: #64 - C2 pocket-trigger storing mode (flag came from the ocean-cleanup fleet sim)
- Measure: years to clear the Pacific garbage patch macro mass
- Now: {"worst": 172.0, "mid": 8.8, "best": 0.8} (from `gpgp_fleet_92`)
- C: Current fleet (30/100/300 rafts) -> {"worst": 172.0, "mid": 8.8, "best": 0.8}
- M: 3x the rafts built by the self-building factory (#301, ; the goal  : 'Can clean the great pacific garbage dump') -> {"worst": 57.3, "mid": 2.9, "best": 0.3}
- Method: library model; years scale 1/fleet size; catch rate per raft unchanged (the big unknown, needs a sea trial)
- Physics-bound: No, but it is a scale/cost lever, not a better design: 3x rafts = 3x cost. The real unknown is catch per raft in dilute water.
- New matter: NO (cleanup fleet and self-building factory are filed in PN-8E1 / PN-8A family).
- Tag note: YES: the flagged sim is the cleanup fleet ("#305/#64" in the sim tag); row #64 itself is the pocket-trigger storing mode, which this sim does not test. Re-tag #64 as WAITING ON REAL TESTING.
- Confidence: low (catch rate unknown). Sim only; needs a real-world test.

### G6: #79 - Ocean-wave concepts (flag came from the space-watering check)
- Measure: energy per tonne of water delivered: lift to orbit vs desalinate on Earth (ratio)
- Now: {"value": 2657, "note": "space watering needs ~2,657x more energy per tonne than desalting"} (from `space_watering_92`)
- P: Drop the space-water mode; use the wave/island plant on Earth (#79 'Add ocean waves concepts',  ; island desal / e-fuel) -> {"value": "~2,657x less energy per tonne than any space-water route"}
- Method: library energy figures: LEO ideal 9.3 kWh/kg vs desal 3-4 kWh/m3
- Physics-bound: YES for space watering (orbital energy). Nothing to improve there; the Earth-side route already wins.
- New matter: NO (desalination with the plants is in PN-8A / PN-8BC / PN-8E filed text).
- Confidence: high (orbital energy). Sim only; needs a real-world test.

### G7: #111, #112, #113 - Camera + pixel skins that match the background (cameras #111, pixels+prisms #112, spread/combined pixels #113)
- Measure: brightness match to a bright sky (1 = matches) and share of viewing directions served
- Now: {"match": {"worst": 0.15, "mid": 1.0, "best": 1.0}, "view_share": {"worst": 0.0019, "mid": 0.017, "best": 0.067}} (from `adaptive_skin_74`)
- C: Reflective under-layer that adds reflected daylight to the panel (the #97 'reflective '; #81 coatings), side in shade (10,000 lux) -> {"match": [0.44, 1.0, 1.0]}
- M: Same, sunlit side (100,000 lux) -> {"match": [1.0, 1.0, 1.0]}
- P: The prisms over the pixels sending 9 different views (#112 'pixels anywhere ... using the prism tech',  ; #113 spreading / combining pixels) - each view gets 1/9 of the pixels -> {"view_share": [0.017, 0.153, 0.603]}
- Method: Lambertian reflection L = rho*E/pi (rho 0.90 ASSUMED; daylight illuminance from public tables); multi-view share = 9 x single view, resolution /9
- Physics-bound: Partly: a reflector cannot copy the sky colour/pattern by itself (panel still needed); multi-view trades resolution 1:1 for view count.
- New matter: NO for the parts (reflective coatings, pixels + prisms filed in PN-8A/PN-8D); the sized match and view figures are new detail.
- Confidence: medium (public daylight values; reflectance ASSUMED). Sim only; needs a real-world test.

### G8: #126 - Card 2 store redesign: store works like the prism memory, using light, pixels and colours
- Measure: layers needed to match DRAM density (~500 bits/um2) at 405 nm
- Now: {"value": 83, "note": "1 bit per lambda^2 per layer, single colour"} (from `optical_store_density`)
- C: 2 colours per spot (the #126 'using light and pixels only, and colors') -> {"value": 42}
- M: 4 colours per spot -> {"value": 21}
- P: 4 colours x 2 brightness levels per colour (the #112 pixels modified via colours; levels ASSUMED readable) -> {"value": 11}
- Method: same density rule as the library; colours and levels multiply bits per spot (ASSUMED separable; crosstalk not modelled). Public anchor: a 100-layer optical disk has been shown (Zhao et al., Nature 626, 772, 2024)
- Physics-bound: Partly: spot size is diffraction-bound (~lambda); gains come only from layers x colours x levels, each with crosstalk cost.
- New matter: NO for colours/pixels (in #126/#112 filed text, PN-8A); the layer-count sizing is new detail.
- Confidence: low (crosstalk not modelled). Sim only; needs a real-world test.

### G9: #148 - Path throttle-check: split into smaller faster forms, then rejoin
- Measure: flagged sim: step height / gap a split-and-rejoin spider can cross
- Now: {"value": "PASS: legs 1.5 m step mid; joined sections bridge 4-8 m"} (from `obstacle_78`)
- Method: no sim fix possible: the only open point is the frame strength of joined sections, which needs a structural model with real dimensions and a physical test
- Physics-bound: n/a (the sim already passes)
- New matter: n/a
- Tag note: Flag came from the "needs_sim / physical test" note, not a shortfall. Re-tag #148 as WAITING ON REAL TESTING.
- Confidence: n/a. Sim only; needs a real-world test.

### G10: #172 - Magnetic charge-pull / road-tilt sliding of path carriers
- Measure: flagged sim: magnetic push on storm air
- Now: {"value": 3.9e-12, "note": "magnetic force / pressure force on neutral storm air at 1 T (FAIL)"} (from `magnetic_90`)
- Method: no fix: the FAIL is about storm air, which barely conducts. Row #172 moves path carriers, which this sim does not test.
- Physics-bound: YES for storm air (physics). Not applicable to #172.
- New matter: n/a
- Tag note: YES: the sim tag lists #172 among magnet rows; its FAIL is the storm use. Re-tag #172 as WAITING ON REAL TESTING.
- Confidence: n/a. Sim only; needs a real-world test.

### G11: #200 - Larger endpoints let more in: wider cable that narrows less
- Measure: share of light from a wide end that can pass into a narrower core (incoherent light, brightness rule)
- Now: {"value": "step-index wide core ~20 MHz km; single-mode >100 GHz km"} (from `wide_core_bw`)
- C: 200 um wide end -> 50 um core (the "narrows less") -> {"value": 0.052}
- M: 200 um wide end -> single-mode 9 um core -> {"value": 0.000254}
- P: No narrowing at all (the "narrows less" taken to the limit): passes 100%, but bandwidth-distance stays at the wide-core level -> {"value": 1.0}
- Method: mode counts M ~ V^2/2 (V = 2 pi a NA / lambda): wide 13223 modes, 50 um 683, single-mode 1; max pass = M_narrow / M_wide
- Physics-bound: YES (brightness / etendue rule): wide-in and narrow-fast cannot both be had in one passive cable. the honesty note already says the narrowest section sets throughput.
- New matter: NO.
- Confidence: high (physics). Sim only; needs a real-world test.

### G12: #201 - Fiber using the prism / angle-bounce ideas along the cable
- Measure: fiber loss, dB per km (lower is better); km per 20 dB loss budget
- Now: {"value": 0.14, "span_km": 143} (from `fiber_floor (glass near its Rayleigh floor)`)
- P: Guide light in air by angle-bounce off thin glass walls (the #201 'prism, diffraction, and angle-bounce ideas ... along the cable'). Public record: 0.091 dB/km hollow-core (Petrovich et al., Nature Photonics 2025, doi 10.1038/s41566-025-01747-5) -> {"value": 0.091, "span_km": 220}
- Method: published measured value (not a sim); also ~45% lower delay (same paper)
- Physics-bound: YES for solid glass (Rayleigh floor). The gain exists only in the hollow-core route, which is PUBLIC prior art.
- New matter: NO in a useful sense: hollow-core fiber is public (Southampton / Microsoft). Hollow-core is also already named in PPA-17, PPA-20A/B and PN-8BC.
- Confidence: high for the number (published), but public prior art. Sim only; needs a real-world test.

### G13: #212 - Replacing / removing the analog front end of an ADC or DAC
- Measure: effective bits at 10 GHz, limited by sampling timing jitter
- Now: {"value": 7.0, "note": "electronic sampling ~100 fs jitter; and the wording fails as written (input is analog until sampled)"} (from `MANUAL row note + jitter formula`)
- C: Reword to 'minimal analog' (the #222, : 'using less analog might be possible and should make things better') -> {"value": "wording fix (no number)"}
- P: Plus the prism / optics converter as the sampler (#216) at ~10 fs optical-sampling jitter -> {"value": 10.3}
- Method: standard jitter limit ENOB = (-20 log10(2 pi f sigma) - 1.76)/6.02; 10 fs / 100 fs are the library figures
- Physics-bound: YES: some analog boundary always stays (the world is analog); only how little analog is left can change.
- New matter: NO: 'minimal analog' (#222) and the optics converter (#216) are the filed rows; it is a wording change at conversion.
- Confidence: medium (standard formula). Sim only; needs a real-world test.

### G14: #224, #253, #254, #259 - Capsule marks / dots / fade layers (pill capsule #224, bits-per-step #253, inbound marking #254, no-fade fuel capsules #259)
- Measure: % of the link spent on capsule marks
- Now: {"worst": 11.11, "mid": 3.03, "best": 0.78} (from `overhead_marks (512-bit payload)`)
- C: Marks sized by distance: short hops get thin marks (the #224 ' is going'); 80/20 short/long mix ASSUMED -> {"worst": 3.03, "mid": 1.23, "best": 0.78}
- M: One capsule around a bigger group of bits, 4,096 bits (the #224 'a capsule ... protecting tiny bits inside') -> {"worst": 1.54, "mid": 0.39, "best": 0.1}
- P: Both together -> {"worst": 0.39, "mid": 0.16, "best": 0.1}
- Method: framing arithmetic (mark / (mark + payload)); payload 4,096 bits and the 80/20 mix are ASSUMED; bigger capsules add holding delay and more to resend on an error
- Physics-bound: No, it is arithmetic; the trade-off is delay and resend size.
- New matter: NO (capsule wrapping and distance-timed fades are in filed text); only the sizing is new.
- Confidence: medium (arithmetic; group size ASSUMED). Sim only; needs a real-world test.

### G15: #225 - C-shape lined with diodes
- Measure: % of a 1 V signal lost per diode
- Now: {"worst": 70.0, "mid": 30.0, "best": 10.0} (from `diode_line (diode in the main path)`)
- P: Diodes as a lining along the sides of the C-shape, not across the path (the #225 '.'); one 0.13 pF guard diode (TI TPD1E0B04 datasheet: 0.13 pF typ, 10 nA max leakage) -> {"pct_lost_at_GHz": {"1": 0.0, "10": 2.0, "30": 14.7}, "dB": {"1": -0.002, "10": -0.177, "30": -1.384}}
- Method: shunt-capacitor insertion loss on a 50-ohm line, |S21| = 2/sqrt(4+(wCZ0)^2); DC loss ~0 (10 nA leakage)
- Physics-bound: No for guards; a diode IN the path always drops ~0.1-0.7 V (physics).
- New matter: NO: the 'lined with diodes' words are filed (PPA-FS-A, PN-8D); the electrical hookup choice is an implementation option (sealed file).
- Confidence: medium (datasheet part). Sim only; needs a real-world test.

### G16: #226 - Tiny switches like house wall switches
- Measure: switch time vs CMOS logic (~10 ps)
- Now: {"value": "1 us / 100 ns / 10 ns (1,000-100,000x slower)"} (from `nems_switch`)
- Method: no fix: switch speed of a moving part is mechanics-bound. the words (turn a light on and off) are power on/off use, which the sim already passes (zero leakage when off).
- Physics-bound: YES for logic speed. The on/off (power gating) use already passes.
- New matter: n/a
- Tag note: The shortfall is about using it as logic, which is not required. Re-tag #226 as AT LIMIT.
- Confidence: high (mechanics). Sim only; needs a real-world test.

### G17: #260, #330, #331, #348 - Exhaust-heat recovery lane on large engine/exhaust items (store-feed #260, List-B bonds #330, cleanup to biodiesel #331, grid backup #348)
- Measure: share of exhaust heat put back to use (electric only, then electric + heat)
- Now: {"worst": 5.261, "mid": 12.375, "best": 19.893} (from `#379 heat split cell model (sims_.py, net of fixed overhead on a 40 kW heat load)`)
- C: Better thermoelectric material, ZT 1.0/1.5/2.0 (public lab range; e.g. SnSe ZT ~2.6 at 923 K, Zhao et al., Nature 508, 373, 2014) -> {"worst": 8.85, "mid": 15.94, "best": 23.24, "unit": "% electric"}
- M: Cascade: keep the cell's cold side at 80 C and use the leftover heat as heat (the #106 '',  ; #26 'one feeds heat one power'); heat-use share 50/70/85% ASSUMED -> {"worst": 51.8, "mid": 73.0, "best": 87.6, "unit": "% of heat put to use (electric + heat)"}
- P: Same cascade counted fairly as work-equivalent (80 C heat is worth only ~16% of work) -> {"worst": 11.21, "mid": 19.9, "best": 28.35, "unit": "% work-equivalent"}
- fair after: {"worst": 11.21, "mid": 19.9, "best": 28.35}
- Method: TE efficiency formula and Carnot (same as the full-run #379 model); fixed overhead 50/20/5 W on a 40 kW heat load (ASSUMED, as in the full run); heat-use share ASSUMED
- Physics-bound: YES for electricity: Carnot ceiling 55.7% at mid and real cells reach only ~12-17%. The big jump is only in total heat USE (heat used as heat), not in electricity.
- New matter: YES for applying #379 (unfiled) to these rows; the heat-reuse cascade itself uses the filed #106/#26 words. Goes with #379, which is already on counsel's list.
- Confidence: low-medium (heat-use share ASSUMED). Sim only; needs a real-world test.

### G18: #269 - Batteries, every type (flag came from battery-plane range)
- Measure: km range, light electric aircraft (first order, before reserves)
- Now: {"worst": 180, "mid": 322, "best": 547} (from `electric_range_74 (Li-ion)`)
- C: Solid-state pack (the #269 'every type') -> {"worst": 225, "mid": 441, "best": 713}
- M: Li-S pack (the #269; Li-S buffer #83/#69) -> {"worst": 303, "mid": 610, "best": 1094}
- P: Hydrogen + fuel cell, no flame (the #319 new-fuel sweep includes solid-state hydrogen) -> {"worst": 802, "mid": 1588, "best": 2831}
- Method: same Breguet-type first-order model as the library; Li-S pack energy from the library powertrain table
- Physics-bound: YES for batteries (chemistry-bound energy per kg). Best battery (Li-S) ~1.5-1.9x Li-ion; the big gain needs a fuel.
- New matter: NO (battery types, Li-S, hydrogen in PPA-17 / PPA-19 / PN-8E filed text).
- Confidence: medium (library model). Sim only; needs a real-world test.

### G19: #274 - New structures from the pieces (flag came from the see-through airframe check)
- Measure: stiffness-matched panel mass vs aluminium (lower is lighter); toughness vs aluminium
- Now: {"value": 1.33, "toughness_vs_Al": 0.12} (from `transparent_airframe_74 (whole clear airframe FAILS on toughness)`)
- Method: no the-sourced fix closes the toughness gap: every clear material in the table is 0.03-0.12x aluminium toughness; see-through PANELS already pass
- Physics-bound: YES for a whole see-through primary airframe today (fracture toughness of clear solids).
- New matter: n/a; a frame-plus-clear-panel layout is in the sealed options file only.
- Confidence: high (materials physics). Sim only; needs a real-world test.

### G20: #285 - Eye-like sensing (flag came from the space capture-and-return check)
- Measure: of 5 object classes retrievable at the worst case (1 km/s plane change)
- Now: {"worst": 0, "mid": 5, "best": 5} (from `space_retrieve_ (worst uses chemical Isp 300 s)`)
- Method: library Tsiolkovsky model; only Isp (worst) and swarm cap changed. Docking / grab success still not modelled. Electric thrust is slow (months for 1 km/s), so this fits planned clean-up, not short-warning cases.
- Physics-bound: YES for objects on crossing paths at km/s with short warning (cannot be caught).
- New matter: n/a (no the-sourced fix; electric propulsion is public).
- Tag note: Partly: #285 (eye-like sensing) is tagged in this sim for the grab-and-sense step; the shortfall is the propulsion, not the sensing.
- Confidence: n/a. Sim only; needs a real-world test.

### G21: #301 - Self-building autonomous factory (flag came from the e-fuel plant cost)
- Measure: $ per litre e-diesel from the combo plant vs fossil diesel (~$0.75/L)
- Now: {"worst": 2.603, "mid": 1.543, "best": 0.924} (from `efuel_his_plant_341`)
- C: Free power (the most any cheaper power source of the could do) -> {"worst": 1.344, "mid": 0.954, "best": 0.609}
- breakeven power usd kWh: {"worst": -0.0276, "mid": -0.0104, "best": 0.0153}
- Method: library cost model with power price set to zero; break-even power price solved for fossil parity
- Physics-bound: Cost-bound: even with free power the mid case is ~1.27x fossil, because plant cost and carbon source dominate. Only cheaper bought equipment (not a sim lever) closes it.
- New matter: n/a
- Confidence: medium. Sim only; needs a real-world test.

### G22: #302 - Learning security observer, ask-first + all-undoable (flag came from the tsunami barrier timing)
- Measure: share of near-field tsunamis where the barrier is up in time
- Now: {"worst": 0.138, "mid": 0.847, "best": 0.995} (from `rise_vs_warning (worst = 30 min rise)`)
- C: Fast inflate-style rise, 5 min, in every case (the #262 pocket hose 'inflate and deflate ... apply it to the rest') -> {"worst": 0.918, "mid": 0.982, "best": 0.995}
- M: Plus automatic rise because the rise is undoable (the #302 'always asks before and or makes all undoable') -> {"worst": 0.995, "mid": 0.995, "best": 0.995}
- Method: library Monte Carlo (20,000 near-field arrival times, lognormal around 20 min; same seed); only rise and decide times changed (5 min rise ASSUMED reachable)
- Physics-bound: Partly: the earliest near-field waves (a few minutes) are always missed. Note the "farther from shore" placement makes this worse for near-field waves (the wave reaches it sooner).
- New matter: NO (undoable/auto in PN-8E1; inflatable sections in PPA-16; tsunami device in PN-8D); sizing only.
- Confidence: low-medium (5-min rise ASSUMED reachable). Sim only; needs a real-world test.

### G23: #316 - Tsunami stop / bounce-back + energy device
- Measure: share of tsunami energy that still gets past (lower is better)
- Now: {"value": 0.729, "note": "one submerged row (crest at 80% of depth) passes this share; library bore_dissipation adds that a wall/spray only loses 15-37% of a mid wave (does not stop it)", "bore_loss": {"worst": 1.0, "mid": 0.365, "best": 0.1474}} (from `bore_dissipation + long-wave step rule`)
- C: One submerged row, crest at 80% of depth (current single device) -> {"value": 0.729}
- M: 3 rows ('') -> {"value": 0.388}
- P: 5 rows, crest at 90% of depth -> {"value": 0.043}
- rows table: {"crest_50pct": {"1": 0.942, "2": 0.887, "3": 0.836, "5": 0.742}, "crest_80pct": {"1": 0.729, "2": 0.532, "3": 0.388, "5": 0.207}, "crest_90pct": {"1": 0.533, "2": 0.284, "3": 0.151, "5": 0.043}}
- Method: linear long-wave reflection at depth steps (Lamb); rows treated as independent (no resonance between rows, ASSUMED); no breaking; needs flume / CFD
- Physics-bound: Partly: energy is reflected (the bounce-back), not destroyed; reflected energy goes back out to sea. Harvesting it is limited by device size.
- New matter: NO: the 'multiple pillar or rows' words are in filed PN-8E1/PN-8E2; the row-count sizing is new detail.
- Confidence: low (linear wave model; no resonance). Sim only; needs a real-world test.

### G24: #319 - New fuel + best fuel/power combos
- Measure: $ per diesel-equivalent litre of useful work (the e-fuel cost / how much further it goes)
- Now: {"worst": 2.603, "mid": 1.543, "best": 0.924, "note": "in an ordinary engine; fossil ~$0.65/0.75/0.85"} (from `efuel_his_plant_341 + imp_array_efuel_309 verdict`)
- P: Burn it in the SOFC-GT form (#319 'best fuel/power combos') - goes ~1.5-1.7x further per kg -> {"worst": 1.548, "mid": 0.957, "best": 0.6}
- Method: library cost and SOFC-GT range factor; stack cost and bulk not included (it would raise the cost)
- Physics-bound: No; cost gap shrinks from ~2.1x to ~1.3x fossil at mid, beats fossil only in the best case.
- New matter: NO (SOFC / e-fuel in PN-8E1/PN-8E2 filed text).
- Note: The surplus-power part of this sim uses a held item (counsel first); not used here.
- Confidence: low (stack cost not included). Sim only; needs a real-world test.

### G25: #324 - Giant spider carrier
- Measure: t payload
- Now: {"worst": 73.9, "mid": 78.4, "best": 96.0} (from `carrier_311 (before)`)
- P: the short-hop mode  already in the row: rotor + lift-jet combo on 100 km hops -> {"value": "112.8 t mid (row record; not re-run here)"}
- Method: no new lever: payload is set by rotor disk loading and engine power (momentum theory); the airship and short-hop modes are already logged and filed
- Physics-bound: YES (rotor lift ceiling).
- New matter: NO.
- Confidence: high (rotor physics). Sim only; needs a real-world test.

### G26: #378 - Plug-in memory stick (lowest C-tier buyer option)
- Measure: x power cut still needed to fit the slot (1.0 = fits; below 1 = room left)
- Now: {"A": 17.0, "B_E3S": 4.0, "B_card": 1.3} (from `sims_.py Q55 (whole package parts 143 W mid, with Syldrun duty 0.7)`)
- P: Right-size the towers to the stick's own link speed - 'smaller stacks and or less' (the : '?') -> {"by_slot": {"A_DDR5_DIMM": {"tower_W": 1.24, "slot_W": 5.9, "cut_needed": 0.21}, "B_E3S": {"tower_W": 0.87, "slot_W": 25.0, "cut_needed": 0.03}, "B_AIC_x16": {"tower_W": 1.75, "slot_W": 75.0, "cut_needed": 0.02}}}
- Method: derived: tower energy per bit 3.47 pJ/bit (128 W / 4.61 TB/s, sim) x the slot link ceiling (DDR5-5600 44.8 GB/s; PCIe 5 x8 31.5, x16 63 GB/s, public). Assumes tower power scales with bandwidth (ASSUMED); the stick interface chip power is NOT included (not modelled) and must be added
- Physics-bound: No: the stick is link-limited anyway, so only a small slice of tower power is ever useful.
- New matter: YES: #378 is not in any filed packet. Interface choices are in sealed options only.
- Confidence: low (interface chip power not modelled). Sim only; needs a real-world test.

### #318, #322
Sealed (held for counsel review). Results are in the private file only.

## Published values used
- Hollow-core fibre 0.091 dB/km at 1550 nm: Petrovich et al., Nature Photonics (Sept 2025), doi 10.1038/s41566-025-01747-5 (best solid glass 0.14 dB/km, same paper).
- Guard diode 0.13 pF typical, 10 nA max leakage: TI TPD1E0B04 datasheet (Rev. C).
- SnSe ZT ~2.6 at 923 K (lab single crystal): Zhao et al., Nature 508, 373 (2014).
- 100-layer optical disk shown: Zhao et al., Nature 626, 772 (2024).
- Daylight: direct sun ~32,000-100,000 lux; daylight not in direct sun ~10,000-25,000 lux (common reference tables, e.g. Wikipedia "Lux").
- Long-wave energy passing a depth step 4r/(1+r)^2: Lamb, Hydrodynamics (1932), s.176.
- All other inputs are the library figures already on file (STEP4-SIM-LIBRARY/simlib.py) with their own sources.

## Files
- Report: IMPROVE-SIZING-.md /.pdf; rows: IMPROVE-SIZING-ROWS-.csv
- Sims: scripts/s1_baseline.py (re-runs the flagged library sims), scripts/s2_fixes.py (fix sims), outputs/fixes.json, outputs/baseline_trigger_sims.json
- Sealed: OPTIONAL-IMPLEMENTATIONS--SEALED.md (my options, not yours unless you accept); PRIVATE-HELD-ROWS-.md (#318, #322)
