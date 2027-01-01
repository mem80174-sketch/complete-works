# Better-materials physics check, assume-better-boron pass, and what-else-can-be-better (with testability)
20 Nov 2026, America/Los_Angeles (PT). Step 4b add-on for,. Mode 600. All literature values PUBLIC (refs R1-R13). No making or growth method appears in this file. Nuclear is not modeled here.

## 0. Plain answer

- **Can a better-than-BAs boron material exist?** Yes, and it already does, but it is not new: isotope-enriched cubic boron nitride measured 1600-1660 W/m-K (PUBLIC, Science 2020) and isotope-enriched 11B-BAs measured ~1500 (PUBLIC, 2025), vs best natural BAs ~1300.
- **The ~1500 mid target:** physically reachable. already reached by PUBLIC isotope-enriched c-BN (1600-1660 measured) and essentially by enriched 11BAs (~1500 measured). Not a new material and not the.
- **The ~2500 best target:** not reachable by any boron compound per current physics. No boron compound has been measured or credibly predicted (with 4-phonon scattering) at 2500 W/m-K at room temperature. Highest boron-containing prediction is ~2100 for an ordered B-C-N crystal that has never been made, and its heat is carried by carbon-carbon bonds. Physics ceiling for 3D bulk crystals is diamond (~2200 natural, ~3300 isotope-pure). Beating diamond needs lighter atoms and stiffer bonds than C-C; B-N, B-P, B-As bonds are all weaker. Only only isotope-enriched diamond (not boron), or diamond-dominated composites gets there.
- **Correction to an earlier number:** the '>2000 W/m-K for isotope-enriched BAs' figure came from older theory that ignored four-phonon scattering. With it, theory and 2025 measurements agree on ~1500. The prior run's 2100 best band for enriched BAs is withdrawn and replaced with 1300 / 1450 / 1550.
- **Physics vs making:** Passing a physics check means the crystal can conduct that well IF it is made near-perfect. It does not mean any given method makes it. Defects, grain boundaries, impurities and size usually drop real k far below the ideal.
- **At chip temperature:** all of these lose 20-35% of k between 25 C and 85 C (lattice k falls as T^-1.3 to T^-2); BAs falls the fastest (measured ~T^-1.4 to T^-2).

## 1. Task 1: physics feasibility screen (PUBLIC values)

| Candidate | Measured k (RT) | Theory k incl. 4-phonon | Model band worst/mid/best | x natural BAs (mid) | k at 85 C mid | Forms / stable? | Make path | Verdict |
|---|---|---|---|---|---|---|---|---|
| BAs, natural boron (baseline) | 1000-1320 (best crystals); poor crystals 200-500 | 1260-1400 | 250 / 900 / 1320 | 1.0 | 678 | yes (decomposes to B12As2 above ~900-1000 C; arsenic toxicity) | known lab route (PUBLIC: chemical vapour transport, mm-scale crystals); the method is private | baseline |
| BAs, isotope-enriched (10B or 11B) | 1420 (10B), 1500 (11B) measured 2025 | ~1450-1600 (+12-16% vs natural) | 1300 / 1450 / 1550 | 1.61 | 1055 | same as BAs | known (PUBLIC: same lab route with enriched boron feedstock) | (a) physics OK + known make path |
| cubic BN, natural boron | 850-880 | ~850-900 | 300 / 800 / 880 | 0.89 | 625 | yes, very stable (oxidation-resistant to ~1200 C); metastable vs h-BN at ambient but kinetically locked | known (PUBLIC: high-pressure high-temperature growth; sub-mm to mm crystals) | (c) physics says it will not beat BAs |
| cubic BN, isotope-enriched (~99% 10B or 11B) | 1600-1660 measured (Science 2020) | ~1700-2000 for ideal crystal | 1200 / 1600 / 1900 | 1.78 | 1249 | yes (best high-temperature stability of the boron set) | known but facility-only (PUBLIC: HPHT growth with enriched boron; crystals ~0.2 mm faces, not wafers) | (a) physics OK + known make path |
| boron phosphide (natural / enriched) | 460-490 natural; 540-600 enriched | ~500-600 | 300 / 500 / 600 | 0.56 | 390 | yes (refractory, ~3000 C melt) | known (PUBLIC: flux growth) | (c) physics says it will not beat BAs |
| boron antimonide | none reliable | well below BAs (heavier Sb, weaker bonds) | 50 / 200 / 450 | 0.22 | 156 | marginal / hard to form | not established | (c) physics says it will not beat BAs |
| hexagonal BN (bulk, in-plane; enriched) | ~400-585 in-plane; ~5-30 through-plane | in-plane ~550-600 enriched | 200 / 400 / 585 | 0.44 | 324 | yes | known, commodity powder/sheets | (c) physics says it will not beat BAs |
| boron carbide / B12-icosahedral boron (B4C, B6O, B12As2) | ~30-90 | low (complex cells, many optical branches) | 20 / 40 / 90 | 0.04 | 35 | yes | known, commodity | (c) physics says it will not beat BAs |
| alloyed / heavily doped BAs (B-P, B-Sb, dopants) | drops with alloying | drops (mass + strain disorder scatters phonons) | 80 / 400 / 900 | 0.44 | 335 | yes | known class | (c) physics says it will not beat BAs |
| nanostructured boron compounds (wires, superlattices, nanograins) | lower than bulk | lower than bulk (BAs mean free paths ~0.5-2 um are cut) | 20 / 150 / 600 | 0.17 | 135 | yes | known class | (c) physics says it will not beat BAs |
| BAs + diamond composite / laminate | not demonstrated as a bulk spreader | bounded between components; interfaces cut it | 500 / 1100 / 1700 | 1.22 | 859 | yes (below ~900 C) | diamond composites known (PUBLIC: diamond-Cu, diamond-Al, CVD diamond); BAs-diamond bonding not established | (b) physics OK on paper, no known make path |
| theoretical ordered B-C-N / B-C-X ternaries (BC2N-type) | none (ordered high-k form not made; disordered/nanocrystalline BC2N is low-k) | up to ~2100 predicted (PRB 103, L041203, 2021) | 100 / 900 / 2100 | 1.0 | 703 | metastable; needs HPHT; ordering not achieved | none known for the ordered high-k phase | (b) physics OK on paper, no known make path |
| diamond (reference; NOT boron) | ~2000-2200 natural single crystal; ~3300 12C-enriched; CVD poly 1000-2000 | ~2200-3300 | 1000 / 1800 / 2200 | 2.0 | 1430 | yes (oxidises in air above ~600-700 C) | known, commercial CVD wafers/plates | reference (not boron) |
| modeled 'better-boron' target (prior run) | none | see verdict | 800 / 1500 / 2500 | 1.67 | 1151 | unknown | none | split: mid (a) via known materials / best (c) for boron |

**Why (phonon physics, PUBLIC):** high lattice k needs light atoms, stiff bonds, low anharmonicity, few defects. BAs is special because heavy As vs light B opens a big acoustic-optical gap and bunches the acoustic branches, which blocks most three-phonon scattering; four-phonon scattering then sets its ceiling near 1300-1500. c-BN wins once its large boron-isotope disorder is removed (light N, very stiff B-N bond). Alloying, doping and nanostructuring always add scattering and lower k. Diamond (C-C, the stiffest light bond) is the practical ceiling for bulk 3D crystals.

- **BAs, isotope-enriched (10B or 11B):** The often-quoted '>2000' was a 3-phonon-only prediction. Four-phonon physics caps it near ~1500; that is now measured. Gain over best natural BAs is only ~8-13%.
- **cubic BN, isotope-enriched (~99% 10B or 11B):** This is the real-world best boron compound today: it already sits at the mid target (~1500). Not new, not the. Size/cost (HPHT, small crystals) is the barrier, not physics.
- **hexagonal BN (bulk, in-plane; enriched):** Good in-plane, poor through-plane; useful as a filler (the TS-M01), not as an isotropic spreader that beats BAs.
- **alloyed / heavily doped BAs (B-P, B-Sb, dopants):** Disorder always lowers lattice k; never a route to beat pure BAs on heat.
- **nanostructured boron compounds (wires, superlattices, nanograins):** Boundaries cut the long-path phonons that carry BAs's heat. Good for thermoelectrics, bad for spreaders.
- **BAs + diamond composite / laminate:** Can only beat BAs if diamond is a large fraction, so diamond does the work. Interface resistance per BAs/diamond boundary eats the gain in thin parts.
- **theoretical ordered B-C-N / B-C-X ternaries (BC2N-type):** The only boron-containing structures predicted (with 4-phonon) above enriched c-BN. The heat is carried by C-C bonds, i.e. it is diamond-like, and nobody has made the ordered crystal.

## 2. Task 2: assume-better-boron step-4 pass

**ASSUMES AN UNPROVEN MATERIAL: size of the prize IF it is ever real, not proof.** Mid assumes a crystal with k = 1500 at 25 C; best 2500 (physics says not reachable for boron); worst 800. Every crystal spreader also pays an extra bond resistance (worst/mid/best 2e-6 / 1e-6 / 2e-7 m2K/W). k is derated to operating temperature. Real enriched c-BN (PUBLIC, small crystals) and diamond are shown beside it.

| Invention | Case | Tj copper | Tj BAs | Tj TARGET (unproven) | Tj real enriched c-BN | Tj diamond | TARGET gain vs BAs (C) | real c-BN gain vs BAs (C) |
|---|---|---|---|---|---|---|---|---|
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | worst | 62.8 | 78.2 | 63.5 | 61.4 | 62.1 | 14.7 | 16.8 |
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | mid | 62.8 | 60.5 | 58.5 | 58.3 | 58.0 | 2.0 | 2.2 |
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | best | 62.8 | 57.2 | 55.6 | 56.1 | 55.8 | 1.6 | 1.0 |
| CPU / core die | worst | 78.5 | 116.7 | 73.6 | 68.6 | 70.1 | 43.1 | 48.1 |
| CPU / core die | mid | 78.5 | 70.3 | 65.5 | 64.9 | 64.2 | 4.9 | 5.4 |
| CPU / core die | best | 78.5 | 65.3 | 61.6 | 62.9 | 62.1 | 3.7 | 2.4 |
| GPU die | worst | 91.4 | 160.0 | 84.8 | 77.4 | 79.5 | 75.2 | 82.6 |
| GPU die | mid | 91.4 | 80.6 | 73.5 | 72.8 | 71.7 | 7.0 | 7.8 |
| GPU die | best | 91.4 | 73.8 | 68.6 | 70.4 | 69.3 | 5.2 | 3.4 |
| base / package board tray | worst | 90.6 | 145.9 | 83.5 | 76.9 | 78.8 | 62.4 | 68.9 |
| base / package board tray | mid | 90.6 | 80.3 | 74.0 | 73.3 | 72.3 | 6.3 | 7.0 |
| base / package board tray | best | 90.6 | 74.6 | 70.0 | 71.6 | 70.6 | 4.7 | 3.1 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | worst | 74.8 | 110.0 | 81.3 | 77.7 | 78.7 | 28.7 | 32.4 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | mid | 74.8 | 74.0 | 70.5 | 70.1 | 69.6 | 3.5 | 3.8 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | best | 74.8 | 66.5 | 63.9 | 64.8 | 64.2 | 2.6 | 1.7 |

Worst-case rows are large because the worst BAs band (poor crystal, 250) is worse than copper; that is a crystal-quality risk, not a gain from the target. Read mid and best for the prize.

- **racks (40 kW):** air/liquid loop limited; spreader k is a few % of the rack thermal budget. Upside worst/mid/best ~0 / ~1 / ~3 C at the board, ~0 at the rack inlet/outlet.
- **qubits / quantum parts (cryogenic):** at 4 K and below, heat flow is limited by boundaries and Kapitza resistance, not by room-temperature k. Upside worst/mid/best ~0 / ~0 / small. A better room-temperature k does not transfer to millikelvin.
- **rocket / vehicle / heat shield:** above ~900-1000 C BAs decomposes and the target is unknown; c-BN survives longer. Lateral hot-spot smoothing scales as 1/(k*t), but radiation/ablation dominate the shield. Upside worst/mid/best ~0 / small (hot-spot smoothing only below ~800 C) / moderate for avionics boxes (see power-electronics row).
- **cooling family (pockets, direct holes, aimable nozzles, compressed air, vacuum/flash):** these move heat out of the case; a better spreader only evens the hot spot they aim at. Upside is the same as the die rows above, not additive to the nozzle gains.
- **Syldrun (software):** no material lever; n/a.
- **nuclear (private):** conceptual pointer only, kept in nuclear-private; not modeled here.

**Size of the prize (mid):** a few degrees C per die (about 2 C on an HBM/prism hot spot, about 5-7 C on CPU/GPU/board), and almost all of it is already available from PUBLIC enriched c-BN. The extra prize from a hypothetical 2500 crystal beyond that is ~0-2 C. Interfaces and the rest of the cooling path, not the spreader k, dominate once k is above ~1000.

## 3. Task 3: what else can be made better, and is it testable with your stuff 

Testable = a realistic way exists to make or check a sample with the methods and household-scale or free shared access. It is not a promise it works. Nothing is bought, filed or sent without the OK; free options first.

Classes: **T0** free software sim on the box; **T1** home / household-scale; **T2** free-or-cheap shared access (library 3D printer, makerspace, community college); **T3** facility needed -> paper-only for now; **T4** hazardous / regulated -> never at home, paper-only

| Item | Current public best | Modeled target worst/mid/best | Status | Make path | Test class | How to validate (no recipe) | Owner | Safety |
|---|---|---|---|---|---|---|---|---|
| TS-M01 aligned BN/graphite paste (the TIM) | best commercial pastes ~8-17; liquid metal 20-80; indium foil ~86 W/m-K (PUBLIC) | 5 / 20 / 60 | modeled | yes (mixing + alignment; recipe private) | T1/T2 | comparative two-block steady-state test (heater, two metal blocks, thermometers) vs a store paste; alignment check under a phone microscope | the combo (public parts) |  |
| TS-M08 fusible-alloy switch paste | low-melt alloy TIMs exist (PUBLIC) | 3 / 6 / 9.3 | modeled (x hot/cold switching ratio) | yes (recipe private) | T1 | hot-plate cycle with a kitchen thermometer: cold vs hot heat flow ratio; check for leaking/shorting after 50 cycles | the | use only lead-free, cadmium-free bismuth-tin alloys; never gallium alloys on aluminium |
| TS-M06 fibre-reinforced ice / PCM (pykrete principle) | pykrete and graphite-PCM composites published | 5 / 20 / 57 | modeled (x along-fibre conduction) | yes | T1 | home freezer: plain ice vs fibre-ice bars, melt time and crack test; sodium-acetate hand-warmer PCM with fibres | the combo |  |
| TS-M05 PCM in scaffolds | copper/graphite-foam PCM published | 2 / 4 / 8 | modeled (x charge-rate) | yes | T1 | wax in steel wool / copper mesh vs plain wax, melt-time race on a warm plate | trade-secret recipes (public class) |  |
| TS-M04 magnet-closed flood-gate plug (MR / ferro fluid) | MR/ferrofluid valves published | 500 / 2000 / 3000 | modeled (kPa held) | yes | T1/T2 | oil + fine iron powder, small magnets, a 1 mm slot in a printed part, water-column or syringe pressure test | the combo |  |
| TS-M02 TIR-safe spacer behind a prism face | low-index coatings known optics | 0 / 1 / 1 | physics finding (pass/fail) | spacer coating needs a coater (T3); TIR break test is T1 | T1 (demo) / T3 (coating) | cheap glass prism + low-power laser pointer: show paste/liquid on the back face kills the bounce, air keeps it | the use | Class 2 (<1 mW) pointer only, never at eyes |
| TS-M03 liquid-core coolant + light guide (hollow core) | liquid-core waveguides known (Teflon AF) | 1.0 / 0.56 / 0.3 | modeled (dB/mm loss) | yes (PUBLIC tubing) | T1 qualitative / T3 quantitative | water in clear FEP/PTFE tube + laser pointer shows guiding; loss numbers need an optical power meter | the combo |  |
| TS-M07 natural-fill + aerogel covers | aerogel blankets k ~0.015 (PUBLIC) | 0.03 / 0.02 / 0.015 | modeled | yes | T1 (natural fills) / T2 (aerogel sample) | two ice cubes or warm water jars, wrapped vs unwrapped, time to melt/cool | trade-secret recipes |  |
| TS-M09 gas mixes for gaps / sealed cases | He/Ar fills known | 1.0 / 1.5 / 3 | modeled (x gap conductance) | needs gas cylinders | T3 | paper-only for now | trade-secret |  |
| TS-M10 powder / gel damping mounts | damping gels known | 1.2 / 2 / 4 | modeled (x damping) | yes | T1 | phone accelerometer app on a mount filled vs empty, tap test | trade-secret |  |
| direct holes, aimable 360+ nozzles, compressed air, lighter carrier substances | jet impingement / spray cooling PUBLIC | 1.2 / 1.8 / 3 | modeled (x local h vs vents) | yes (printed nozzles) | T1/T2 | library/makerspace 3D-printed nozzle set, hair-dryer-heated metal plate, canned air or small fan, kitchen/IR thermometer; holes vs vents race | the |  |
| enclosure shapes (egg/ovoid, tight shell) | box cases | 1.05 / 1.3 / 1.6 | modeled (x vs box) | yes | T1/T2 | printed or cardboard shells of equal volume around a warm bulb/resistor, thermometer at the same point | the use of public shapes |  |
| heat spreader (BAs -> enriched c-BN / enriched BAs) | diamond CVD 1000-2000; BAs 1000-1320; enriched c-BN 1600-1660 (PUBLIC) | 1300 / 1500 / 1660 | PROVEN in labs (public), not the | facility-only (HPHT / sealed-tube growth) | T3/T4 | paper-only; arsenic chemistry is never a home test | PUBLIC | arsenic is toxic; BAs growth is lab-only |
| prism / TwinPath split-path optics | beam splitters, photonic switches PUBLIC | 1 / 1 / 1 | demo pass/fail | demo yes; integrated photonic version no | T1 (tabletop demo) / T3 (chip) | glass prism or beam splitter + laser pointer: show one beam into a 0 path and a 1 path; the on-chip version needs a photonics foundry | the |  |
| HoldGate optical latch / memory timing | HBM4 >2.8 TB/s per stack; UCIe <2 ns | 4 / 3 / 1.5 | modeled (ns latch) | no (needs photonics fab) | T0 (logic/timing sim) / T3 (silicon) | free software timing simulation on the box (no upload anywhere) | the |  |
| chip-to-chip interconnect (TwinPath links vs UCIe/HBM4) | UCIe, HBM4 published | 0.9 / 1.0 / 1.3 | modeled (x vs public) | no | T0 / T3 | free link-budget and queue sims on the box; measured numbers need a board | the |  |
| CPU/GPU/rack architecture | published GPUs/CPUs | 0.95 / 1.05 / 1.3 | modeled | no | T0 | free open-source architecture simulators run privately on the box | the |  |
| qubits / quantum parts | published devices | 1 / 1 / 1 | paper | no | T3 | paper-only; public cloud quantum computers would expose the idea, so not without the OK | the |  |
| rocket heat-shield coupons | PICA, C-C, tiles (PUBLIC) | 1.0 / 1.1 / 1.3 | modeled | coupons yes | T2 crude / T3 real | crude torch-on-coupon back-face temperature screen only with adult fire safety; real validation is arc-jet (facility) | the use | outdoor, fire extinguisher, no sealed containers |
| Syldrun owner kill switch + test/confirm mode | public techniques | 1 / 1 / 1 | software | yes | T0 | throwaway copy on the box reports 'kill fired' instead of wiping | the direction |  |
| better-boron target 2500 | none | 0 / 0 / 0 | physics says unlikely for any boron compound | none | T3/T4 | paper-only | pointer |  |
| nuclear items | - | 0 / 0 / 0 | conceptual only | - | T4 | never tested; private folder only | private |  |

### Better X that is actually testable with your stuff

- TS-M01 aligned BN/graphite paste (the TIM)
- TS-M08 fusible-alloy switch paste
- TS-M06 fibre-reinforced ice / PCM (pykrete principle)
- TS-M05 PCM in scaffolds
- TS-M04 magnet-closed flood-gate plug (MR / ferro fluid)
- TS-M02 TIR-safe spacer behind a prism face
- N3 liquid-core coolant + light guide (hollow core)
- N7 natural-fill + aerogel covers
- N10 powder / gel damping mounts
- direct holes, aimable 360+ nozzles, compressed air, lighter carrier substances
- enclosure shapes (egg/ovoid, tight shell)
- prism / TwinPath split-path optics
- HoldGate optical latch / memory timing
- chip-to-chip interconnect (TwinPath links vs UCIe/HBM4)
- CPU/GPU/rack architecture
- rocket heat-shield coupons
- Syldrun owner kill switch + test/confirm mode

### Modeled-only / needs facilities for now

- N9 gas mixes for gaps / sealed cases
- heat spreader (BAs -> enriched c-BN / enriched BAs)
- qubits / quantum parts
- better-boron target 2500
- nuclear items

## 4. Rules and audits

- Claims md5s checked before and after (v9 / v10 / v11 unchanged). rb_sealed.py not run. No passphrase printed. No claim text or secrets in web searches (searches were generic physics terms only).
- Trade-secret items stay private; the private pointer note is in trade-secrets-private (no recipe). Nuclear note is conceptual and in nuclear-private only.
- Self-tests: 11/11 pass.

## References (PUBLIC)

- R1 Kang et al., Science 361, 575 (2018), BAs ~1300 W/m-K
- R2 Li et al., Science 361, 579 (2018), BAs ~1000, 4-phonon calc 1260
- R3 Tian et al., Science 361, 582 (2018)
- R4 Feng, Lindsay, Ruan, PRB 96, 161201 (2017), four-phonon BAs ~1400
- R5 Kim et al., Advanced Science (2025), 10B-BAs 1420, 11B-BAs 1500, natural 1320
- R6 Chen et al., Science 367, 555 (2020), enriched c-BN 1600-1660, natural ~850-880
- R7 Lindsay, Broido, Reinecke, PRL 111, 025901 (2013), 3-phonon-only predictions (overestimates)
- R8 Kang et al., Nano Lett. 17, 7507 (2017), BP 460
- R9 Zheng et al., Adv. Funct. Mater. (2018), BP 490 / 11BP 540; J. Appl. Phys. 137, 215102 (2025) 550-580
- R10 Yuan et al., Commun. Phys. (2019), isotope-enriched h-BN in-plane ~585
- R11 general phonon boundary-scattering literature (BAs mean free paths 0.5-2 um, R5)
- R12 diamond: natural ~2000-2200, 12C-enriched ~3300 (Wei et al., PRL 1993; Anthony et al., PRB 1990)
- R13 Phys. Rev. B 103, L041203 (2021), B-C-X ternaries predicted up to ~2100

## 5. No-misses verbatim inclusion audit (this add-on)

Checked against WORDS-MASTER.txt (ids - all present in the master, no gaps).

| Id | The words (verbatim, from master) | Where included |
|---|---|---|
| | " 🤔" | sections 0-1 (verdict), 2 (prize) |
| | "?" | section 2 (assume-better-boron pass, labelled unproven) |
| | "?" | section 0 (exist vs make), section 3 (other things) |
| | "...?" | section 1 (physics check), section 0 "physics vs making" |
| | "." | section 3 row "Syldrun owner kill switch + test/confirm mode" (T0); build is the next queued step, not done here |
| |  | section 3 testability classes and the two lists |

Counts: 6 asks checked, 6 included, 0 wording mismatches, 0 missed. One correction made: enriched-BAs ">2000" replaced by measured ~1500. Kill-switch test/confirm mode is queued, not yet built (outside this task).

## 6. Add-on: how to crush the 2.8 

See companion CRUSH-2.8TBS-ANALYSIS-2026-11-20.md (lanes x rate x WDM needed to beat PUBLIC HBM4 2.8 TB/s per stack; worst/mid/best; blockers; testability). Audit row added there: "How to crush the 2.8?" included; the password-manager / one-of-3-numbers part of is on the kill-switch track and routed to the parent.
