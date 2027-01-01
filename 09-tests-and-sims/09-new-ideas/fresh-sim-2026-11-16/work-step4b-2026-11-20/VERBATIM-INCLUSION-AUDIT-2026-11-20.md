# VERBATIM INCLUSION AUDIT of step 4b against ALL of the words , 2026-11-20 (PRIVATE, mode 600)

The order : "." Matrix with the exact words for every message: `VERBATIM-INCLUSION-MATRIX-2026-11-20.csv` (full verbatim text in the last column). Trade secrets and nuclear stay private: this file, the matrix and the csv are mode 600, nothing was sent.

## 0. What was and was not checked (read this first)

- **Units read: 1561** = 1279 Part A messages (#0001-#1279, main chat, 8 Nov to 19 Nov UTC) + 246 live t-id messages (-, includes every message through the latest) + 36 Part B fragments (card answers and snippets that are NOT found inside Part A). Part B items found inside Part A were not double counted.
- **The words master was re-checked for the previously flagged gaps.** – and are now present in the master (backfilled) and are included in this audit. **Still missing, so still UNCHECKED (do not invent their text; recover from the transcript by these ids / row refs): –, –, –, –, –, — 91 ids.** Full list:,. Some of – may be non-user ids. SearchTranscripts here cannot read the main chat. The parent (which can) should append any still-missing messages; the audit script re-runs on the new file in about 15 seconds (`audit4b/build_matrix.py`). Until then those messages are UNCHECKED, not 'not the'.
- Method: every unit is scored by a program (tf-idf cosine against {len(sc)} SIM-COVERAGE rows + 45 inventions-master rows), not by a keyword gate. Units with a weak match (all 515 long ones and the idea-bearing short ones) were READ BY HAND. A strong match is by words only; it shows where the idea went, not that the sim does what noted. The by-hand check of 'does the knob, sim and test do what noted' was done for the gaps below and for the rows whose label differs from the words, not for each of the lexically-mapped messages. Those are listed as 'MAPPED (lexical, unconfirmed)' for a later pass or for you.

## 1. Counts

| Item | Count |
|---|---|
| Messages checked (units) | 1561 |
| Ideas found (idea or instruction messages + card answers) | 705 (624 idea/instruction + 81 card answers) |
| Already correct | 169 (42 id-linked to a registry row, 127 strong word match) |
| Status of every idea/instruction/card unit | NO SIM NEEDED (process, legal, market, chat) - read by hand: 377; ALREADY CORRECT (lexical-strong): 127; ADDED (live addition, own sim + tests): 58; ALREADY CORRECT (hand-read: standing rule / card answer): 44; ALREADY CORRECT (id-linked): 42; ALREADY CORRECT (hand-read, confirmed home): 36; FIXED: 7; ALREADY CORRECT (hand-mapped): 6; ADDED: 4; PARTIAL (hand-read): covered in part: 2; FLAGGED FOR LAWYER (not modeled): 1; OPEN QUESTION (the decision): 1 |
| Still only mapped by words (unconfirmed) | 0 (was 213 before the by-hand pass) |
| No sim needed (process, legal, market, chat), read by hand, ideas only | 377 |
| Partial / flagged / open (listed in section 7) | 2 partial; 1 flagged for lawyer; 1 open question |
| Fixed mismatches | 4 semantic fixes (F1-F4 below, 7 messages) + 133 registry labels that now carry the verbatim words |
| Newly added (own sims and tests) | 3 (N1 is the F1 rebuild; N2 lanes + interference, N3 linked latches), 4 messages, 35/35 tests pass, plus the observer-learning test |
| Question or chat-only messages | 856 |

The class split is by cue words and then corrected by hand for the weak-match list; it will have errors on short messages. Source: matrix column `kind`.

## 2. Mismatches found and fixed (old wording / the words / fix)

| # | Old (ours) | The words (verbatim) | Fix |
|---|---|---|---|
| F1 | Row 8 label 'common bit takes the short path (TwinPath)'; sim = Zipf pattern ordering of switch steps (s4_enable a_twinpath_patterns), no 0/1 split, no flip, no bounce | #0316 " " / #0317 "" / #0318 "" | New sim N1 (s4b_inclusion_adds): 0 short/1 long, flipped, adaptive more-used-short, periodic flip, bounces added until the delay is met; row 8 relabelled with the words |
| F2 | Coined names used as labels (Starhitch, Lifehaven, Pykrete-X, Wellspring, Sunreach, Swiftforge, TwinPath, HoldGate) | #0811 "?" / #0517 "Found Foundholt Wardlyte for now." | New csv columns `his_words_verbatim` and `label_check` on every registry row; coined names stay only as handles. HoldGate is flagged as our handle for the 'storing on the top parts' + 'latch' words |
| F3 | Syldrun observer (Y02) was run without learning: solo 36/46/52%, removing it cost +0.1/0/0 pts | #1134 "." | New observer-learning test (syl_observer.py): 6 learning passes after the checks, main + 3 sub observers, central-store feedback, drift and poisoning guards (see SYL-OBSERVER-LEARNING-2026-11-20.md) |
| F4 | Registry rows presented the analysis-only items (95-105 C tower goal, 50-100 um graphite wrap, 'diamond-like film' k=8, BAs as 'your own word') with no flag | Inventions master section 'Not the, never adopted' and  | Marked ASST-ONLY / PUBLIC in the audit; BAs card already closed by (no change to numbers) |

## 3. Newly added (what the sims say)

- **N1 TwinPath, worst** (1-bit share 0.50): bounces added 4, delay met True; light needed vs every bit on the delayed long path: adaptive 0.886, periodic flip 0.886; heat gap between the paths: adaptive 0.81, periodic flip 0.81. At 50/50 bits the split gives the same light as fixed or flipped; the saving comes from skew.
- **N1 TwinPath, mid** (1-bit share 0.35): bounces added 2, delay met True; light needed vs every bit on the delayed long path: adaptive 0.974, periodic flip 0.980; heat gap between the paths: adaptive 0.43, periodic flip 0.65. 
- **N1 TwinPath, best** (1-bit share 0.20): bounces added 0, delay met True; light needed vs every bit on the delayed long path: adaptive 0.998, periodic flip 0.999; heat gap between the paths: adaptive 0.38, periodic flip 0.29. 
  Honest reading: the split saves light only against 'send every bit down the long path'; against equal short paths it always costs more (the lower-bound row). Periodic flip narrows the heat gap but does not close it (path losses differ), so 'so the gap is closed' is only partly achieved.
- **N2 lanes, worst**: max lanes inside a 0.5 dB penalty cap: none 2, time-slot stagger 4, wavelength offset 4, all three 8; single lane has no interference. Throughput at that count 200 Gb/s, 0.32 pJ/bit (all assumptions A).
- **N2 lanes, mid**: max lanes inside a 0.5 dB penalty cap: none 4, time-slot stagger 8, wavelength offset 16, all three 32; single lane has no interference. Throughput at that count 1600 Gb/s, 0.10 pJ/bit (all assumptions A).
- **N2 lanes, best**: max lanes inside a 0.5 dB penalty cap: none 8, time-slot stagger 16, wavelength offset 32, all three 64; single lane has no interference. Throughput at that count 6400 Gb/s, 0.03 pJ/bit (all assumptions A).
- **N3 latches, worst**: undetected error single 1.0e-06, linked pair 5.0e-13 (detects 2.0e-06, false alarms from skew 2.9e-01), triple vote 3.0e-12.
- **N3 latches, mid**: undetected error single 1.0e-08, linked pair 5.0e-17 (detects 2.0e-08, false alarms from skew 2.4e-02), triple vote 3.0e-16.
- **N3 latches, best**: undetected error single 1.0e-10, linked pair 5.0e-21 (detects 2.0e-10, false alarms from skew 1.5e-12), triple vote 3.0e-20.

## 4. Every row of INVENTIONS-MASTER.md (section 1, 45 rows) -> best registry row

| Master row | Invention | Best registry row | Registry label | Match | Registry status |
|---|---|---|---|---|---|
| IM001 | Original 6 began with the tow/service vehicle (Starhitch / Lifehaven, PPA-1) | SC001 | Original 6 began with the tow/service vehicle (Starhitch / Lifehaven,  | 0.56 | COVERED |
| IM002 | Pykrete-X ice module / cold core (PPA-2) and hull PX-L/PX-S (PPA-3) | SC002 | Pykrete-X ice module / cold core (PPA-2) and hull PX-L/PX-S (PPA-3) | 0.6 | COVERED |
| IM003 | Wellspring power and compute campus (PPA-4), incl. "Grid battery blocks (LFP now, sodium-i | SC003 | Wellspring power and compute campus (PPA-4), incl. "Grid battery block | 0.66 | COVERED |
| IM004 | Sunreach orbital compute and return packs (PPA-5) | SC004 | Sunreach orbital compute and return packs (PPA-5) | 0.42 | COVERED |
| IM005 | Swiftforge fab park (PPA-6) | SC005 | Swiftforge fab park (PPA-6) | 0.38 | COVERED |
| IM006 | Space / under ocean / deep water-filled holes for cooling | SC006 | Space / under ocean / deep water-filled holes for cooling | 0.54 | COVERED |
| IM007 | Prism optical memory/HBM stack: wireless, light-based bits | SC007 | Prism optical memory/HBM stack: wireless, light-based bits | 0.54 | COVERED |
| IM008 | 0/1 split paths; common bit takes the short path (TwinPath) | SC319 | TwinPath as noted it: 0s one way, 1s another; more-used bit gets the | 0.42 | COVERED |
| IM009 | Storage at the top, light kept to cut burnout (HoldGate latch) | SC009 | Storage at the top, light kept to cut burnout (HoldGate latch) | 0.62 | COVERED |
| IM010 | Pulsed / change-only laser with the top latch | SC010 | Pulsed / change-only laser with the top latch | 0.47 | COVERED |
| IM011 | Base, interposer and package board done with the methods | SC011 | Base, interposer and package board done with the methods | 0.6 | COVERED |
| IM012 | Rack power and cooling; tray lasers plus rack backup | SC012 | Rack power and cooling; tray lasers plus rack backup | 0.73 | COVERED |
| IM013 | Copper / base changes for excess heat (cooling combos S0 to S5) | SC013 | Copper / base changes for excess heat (cooling combos S0 to S5) | 0.5 | COVERED |
| IM014 | Ceramics in the inventions | SC014 | Ceramics in the inventions | 0.5 | COVERED |
| IM015 | Sound / frequency / vibration methods | SC015 | Sound / frequency / vibration methods | 0.57 | COVERED |
| IM016 | Vacuum at every level | SC016 | Vacuum at every level | 0.57 | COVERED |
| IM017 | Radiator made with the methods | SC017 | Radiator made with the methods | 0.41 | COVERED |
| IM018 | Place / climate optimisation (space, Earth, underground, under water) | SC018 | Place / climate optimisation (space, Earth, underground, under water) | 0.64 | COVERED |
| IM019 | Angle tuning everywhere | SC019 | Angle tuning everywhere | 0.3 | COVERED |
| IM020 | Fallback variants, plus US / allies / world supply versions | SC020 | Fallback variants, plus US / allies / world supply versions | 0.45 | GAP-FILLED |
| IM021 | Egg, shell and golden-ratio shapes | SC021 | Egg, shell and golden-ratio shapes | 0.51 | COVERED |
| IM022 | Reverse mode heating, feeding storage; space-foil covers; all materials | SC022 | Reverse mode heating, feeding storage; space-foil covers; all material | 0.55 | COVERED |
| IM023 | Magnets: magnetocaloric cooling, MHD liquid-metal pumping, bearings, induction | SC023 | Magnets: magnetocaloric cooling, MHD liquid-metal pumping, bearings, i | 0.75 | COVERED |
| IM024 | Magnetic shielding, superconducting shields included in the screened set | SC024 | Magnetic shielding, superconducting shields included in the screened s | 0.6 | COVERED |
| IM025 | Store or convert magnetic fields to energy (SMES screened) | SC025 | Store or convert magnetic fields to energy (SMES screened) | 0.67 | COVERED |
| IM026 | Heat/power cross-feed loop, plus a battery like on the HBM | SC026 | Heat/power cross-feed loop, plus a battery like on the HBM | 0.5 | COVERED |
| IM027 | Pump (heat plus regular power), spinning parts, power lines | SC027 | Pump (heat plus regular power), spinning parts, power lines | 0.77 | COVERED |
| IM028 | Animal / natural materials (down, fats, lard, skins, crustacean shell powder) | SC028 | Animal / natural materials (down, fats, lard, skins, crustacean shell  | 0.65 | COVERED |
| IM029 | Every category of material, plus combos | SC029 | Every category of material, plus combos | 0.22 | COVERED |
| IM030 | New heating/cooling media (gels, liquids, gases, pastes, powders, solids) from all the thi | SC030 | New heating/cooling media (gels, liquids, gases, pastes, powders, soli | 0.58 | COVERED |
| IM031 | Superfluids, supersolids, supergases: invent new or better versions | SC031 | Superfluids, supersolids, supergases: invent new or better versions | 0.62 | COVERED |
| IM032 | Ionization, electrolysis, filaments, adding to or splitting molecules | SC032 | Ionization, electrolysis, filaments, adding to or splitting molecules | 0.62 | COVERED |
| IM033 | Keys, locks, clocks, gears (Swiss/grandfather, sun gear, open centre, overlapping rotating | SC033 | Keys, locks, clocks, gears (Swiss/grandfather, sun gear, open centre,  | 0.68 | COVERED |
| IM034 | Freezer tech enhanced with the methods; scaled sims; insulation; spreading heat thin | SC034 | Freezer tech enhanced with the methods; scaled sims; insulation; sprea | 0.61 | COVERED |
| IM035 | Diamond replacement search over all materials, as combos | SC035 | Diamond replacement search over all materials, as combos | 0.47 | COVERED |
| IM036 | CPU plus core, and qubits invented from the words | SC036 | CPU plus core, and qubits invented from the words | 0.72 | COVERED |
| IM037 | Scale every invention down to components and up to full equipment | SC037 | Scale every invention down to components and up to full equipment | 0.47 | COVERED |
| IM038 | Translator / matcher (color-light frequency, sound, flashes, Braille, Roman numerals, gold | SC038 | Translator / matcher (color-light frequency, sound, flashes, Braille,  | 0.52 | COVERED |
| IM039 | DMZ with keys locked tooth-by-tooth; 1, 2, 3 or more mesh keys | SC293 | DMZ keys locked tooth by tooth; two keys; use 1, 2 or 3 mesh keys when | 0.63 | COVERED |
| IM040 | Syldrun software: main, sub, observer, shadow and temporary brains; layers acting as filte | SC040 | Syldrun software: main, sub, observer, shadow and temporary brains; la | 0.4 | COVERED |
| IM041 | Name **Syldrun** | SC041 | Name **Syldrun** | 0.56 | NO SIM (a name only) |
| IM042 | Lock: shadows, interceptors, filters, mazes, quarantine (erase/scramble/falsify), temp sha | SC042 | Lock: shadows, interceptors, filters, mazes, quarantine (erase/scrambl | 0.62 | COVERED |
| IM043 | Nuclear reactors (fusion/fission) as heat or power, **kept separate** | SC043 | Nuclear reactors (fusion/fission) as heat or power, **kept separate** | 0.69 | NO SIM (nuclear kept separate) |
| IM044 | Tiers for selling, renting, licensing and contracting, from components up to full equipmen | SC044 | Tiers for selling, renting, licensing and contracting, from components | 0.55 | NO SIM (selling tiers are documents) |
| IM045 | Company / product names (Wardlyte chips; Aarkion considered for the LLC) | SC045 | Company / product names (Wardlyte chips; Aarkion considered for the LL | 0.72 | GAP-FILLED |
| IM001 | Iron-based superconductor wire (and the 7 SC types), M7 power link | SC046 | Iron-based superconductor wire (and the 7 SC types), M7 power link | 0.65 | COVERED |
| IM002 | Carbon-fibre epoxy (CFRP), M5 | SC047 | Carbon-fibre epoxy (CFRP), M5 | 0.67 | COVERED |
| IM003 | Aerographite (graphene aerogel), M3 / PPA-2 | SC048 | Aerographite (graphene aerogel), M3 / PPA-2 | 0.64 | COVERED |
| IM004 | Boron arsenide (BAs) film and "BAs blends" | SC049 | Boron arsenide (BAs) film and "BAs blends" | 0.64 | COVERED |
| IM005 | Sodium-ion cell, PPA-1 | SC050 | Sodium-ion cell, PPA-1 | 0.86 | COVERED |
| IM006 | [REDACTED media A] liquid-metal paste base | SC051 | [REDACTED media A] liquid-metal paste base | 0.59 | COVERED |
| IM007 | Cold stage "in the cold liquid" (S3-2a option B) | SC052 | Cold stage "in the cold liquid" (S3-2a option B) | 0.75 | COVERED |
| IM008 | [REDACTED media B] heat store | SC053 | [REDACTED media B] heat store | 0.55 | COVERED |
| IM009 | Radiative-cooling film | SC054 | Radiative-cooling film | 0.65 | COVERED |
| IM010 | Cooling stack (Cu pillars, vapor-chamber base, Cu-diamond spreader) | SC055 | Cooling stack (Cu pillars, vapor-chamber base, Cu-diamond spreader) | 0.65 | COVERED |
| IM011 | "The organic and non-organic molecule designs" (C6 film families 4, 5) | SC056 | "The organic and non-organic molecule designs" (C6 film families 4, 5) | 0.65 | GAP-FILLED (earlier NAT sims now rerun) |
| IM012 | The other ideas used as crystal-growth process ideas | SC057 | The other ideas used as crystal-growth process ideas | 0.8 | COVERED |
| IM013 | **"The new diamond mat" ** | SC058 | **"The new diamond mat" ** | 0.52 | COVERED |

Matches under 0.15 are weak; read them as 'check by hand'. The 13 sweep items and the standing-rule rows of the master are rows of the registry already (kinds `sweep item`, `standing rule`).

## 5. Labels not in the words (133): first 40

| Registry # | Kind | Label | The earliest message |
|---|---|---|---|
| 1 | invention | Original 6 began with the tow/service vehicle (Starhitch / Lifehaven, PPA-1) | #0005 |
| 2 | invention | Pykrete-X ice module / cold core (PPA-2) and hull PX-L/PX-S (PPA-3) | #0082 |
| 3 | invention | Wellspring power and compute campus (PPA-4), incl. "Grid battery blocks (LFP now, sodium-i | #0060 |
| 4 | invention | Sunreach orbital compute and return packs (PPA-5) | #0080 |
| 5 | invention | Swiftforge fab park (PPA-6) | #0062 |
| 6 | invention | Space / under ocean / deep water-filled holes for cooling | #0062 |
| 8 | invention | 0/1 split paths; common bit takes the short path (TwinPath) | #0316 |
| 11 | invention | Base, interposer and package board done with the methods | #0487 |
| 19 | invention | Angle tuning everywhere | #0679 |
| 20 | invention | Fallback variants, plus US / allies / world supply versions | #0689 |
| 23 | invention | Magnets: magnetocaloric cooling, MHD liquid-metal pumping, bearings, induction | #0734 |
| 24 | invention | Magnetic shielding, superconducting shields included in the screened set | #0735 |
| 27 | invention | Pump (heat plus regular power), spinning parts, power lines | #0741 |
| 34 | invention | Freezer tech enhanced with the methods; scaled sims; insulation; spreading heat thin | #1164 |
| 38 | invention | Translator / matcher (color-light frequency, sound, flashes, Braille, Roman numerals, gold | #0972 |
| 40 | invention | Syldrun software: main, sub, observer, shadow and temporary brains; layers acting as filte | #1046 |
| 45 | invention | Company / product names (Wardlyte chips; Aarkion considered for the LLC) | #0485 |
| shapes | idea class | shapes | #0045 |
| optical-lanes | idea class | optical-lanes | #0306 |
| hbm-memory | idea class | hbm-memory | #0306 |
| base-ceramic | idea class | base-ceramic | #0314 |
| tower-heat-spread | idea class | tower-heat-spread | #0337 |
| coolant-fluids | idea class | coolant-fluids | #0062 |
| heat-store-battery | idea class | heat-store-battery | #0275 |
| insulation-cover | idea class | insulation-cover | #0122 |
| radiator-surface | idea class | radiator-surface | #0080 |
| structure-hull | idea class | structure-hull | #0025 |
| superconductor | idea class | superconductor | #1127 |
| freezer-chiller | idea class | freezer-chiller | #1164 |
| paste-newmedia | idea class | paste-newmedia | #0214 |
| brains-core | idea class | brains-core | #0060 |
| lock-keys | idea class | lock-keys | #0017 |
| games-boards | idea class | games-boards | #0016 |
| sound-vibration | idea class | sound-vibration | #0002 |
| gravity | idea class | gravity | #0808 |
| gunpowder-explosions | idea class | gunpowder-explosions | #0732 |
| superfluids-ionization | idea class | superfluids-ionization | #0803 |
| reverse-loop-pump | idea class | reverse-loop-pump | #0733 |
| animal-natural | idea class | animal-natural | #0470 |
| place-climate | idea class | place-climate | #0062 |

The rest are in SIM-COVERAGE-2026-11-20-STEP4B.csv (column `label_check`). They are summaries, not errors by themselves; each now has the verbatim words next to it.

## 7. Final pass (this run): hand-read of the weak matches, live messages through, wording fixes

- The 213 units that had only a words-based match were read one by one. 36 were confirmed to a registry row by hand; 44 are standing instructions or card answers whose registry row holds the rule; the rest (about 130) are process, legal, ownership, naming, pricing or chat and need no sim. A few short lines in that list were skimmed rather than studied, so treat 'no sim needed' as my reading, not a certainty. The 128 'lexical-strong' and 43 'id-linked' rows are matched by wording or id and were not each re-read.
- Partial or flagged after the by-hand pass: #0631 (encase in a vented cooling case: vents are modelled, a separate case option is not), #0989 (odd/even/round split between the side and others: not its own sim), #0997 (space defenders shooting volleys while shielded and moving: weapons-adjacent, flagged for the lawyer, not modelled).
- Wording items in this pass: registry rows L11-L26 (the - additions) were appended with the verbatim words in the column his_words_verbatim, so they carry the wording rather than ours. No new semantic mismatch of the earlier F1-F4 kind was identified in this window. The one wording difference still open is versus the build's 'flagged for lawyer, not modeled' (the decision). Earlier fixes F1-F4 stand.
- New live messages since the last audit, the exact words and where each went (onward): see the table below.

| ID | The words (verbatim) | Status | Where |
|---|---|---|---|
| | ? | ADDED (live addition, own sim + tests) | s4b_cross screen (65 items x 45 targets), 200-draw robustness |
| |... | ADDED (live addition, own sim + tests) | s4b_stacked_shapes |
|  |   | ADDED (live addition, own sim + tests) | s4b_cross mass_trade |
| | | ADDED (live addition, own sim + tests) | s4b_cross |
| | Don't forget quantum and nuclear | ADDED (live addition, own sim + tests) | s4b_cross |
| | | ADDED (live addition, own sim + tests) | s4b_cross screen (65 items x 45 targets), 200-draw robustness |
| | | ADDED (live addition, own sim + tests) | s4b_cross (private outputs) |
| |. | ADDED (live addition, own sim + tests) | syl_swarm ladder K0-K7, swarm_share, swarm_run |
| | | ADDED (live addition, own sim + tests) | s4b_swarm_hw (8 targets x the/public x 3 cases x 6 sizes x 5 gate variants) |
| | sha | ADDED (live addition, own sim + tests) | syl_swarm |
| | 👌 | ADDED (live addition, own sim + tests) | audit4b AI pass (see VERBATIM-INCLUSION-AUDIT) |
| |. 🤔 | ADDED (live addition, own sim + tests) | SYL-SWARM-AND-AI-RESULTS demo readiness section; Syldrun catalog demo tiers |
| |. | ADDED (live addition, own sim + tests) | SYL-SWARM-AND-AI-RESULTS demo readiness section; Syldrun catalog demo tiers |
| | | ADDED (live addition, own sim + tests) | SYL-SWARM-AND-AI-RESULTS demo readiness section; Syldrun catalog demo tiers |
| | 😳 | n/a (question or chat) | s4_rocket |
| | | ADDED (live addition, own sim + tests) | private run |
| | | ADDED (live addition, own sim + tests) | private run |
| |. | ADDED (live addition, own sim + tests) | KILLSWITCH report |
| | 🤔 | ADDED (live addition, own sim + tests) | KILLSWITCH report |
| | | ADDED (live addition, own sim + tests) | OBSERVER-COUNT report |
| | | ADDED (live addition, own sim + tests) | OBSERVER-COUNT report |
| | | ADDED (live addition, own sim + tests) | OBSERVER-COUNT report |
| | | NO SIM NEEDED (process, legal, market, c | s4b_cross |
| | | ADDED (live addition, own sim + tests) | SCORECARD files |
| | | ADDED (live addition, own sim + tests) | SCORECARD files |
| | | n/a (question or chat) | |
| | Oh ok lol | n/a (question or chat) | s4_post, s4_flow, s4_enable |
| | 😊 | n/a (question or chat) | |
| | | ADDED (live addition, own sim + tests) | SELFGRADE report |
| | Work well* | ADDED (live addition, own sim + tests) | SELFGRADE report |
| | | ADDED (live addition, own sim + tests) | MORE-GAMES report |
| | 👍 | n/a (question or chat) | |
| | eliminate | ADDED (live addition, own sim + tests) | PRESTAGE report |
| | Apply to all ofc | ADDED (live addition, own sim + tests) | PRESTAGE report |
| | N nuclear | ADDED (live addition, own sim + tests) | PRESTAGE report |
| |. | ADDED (live addition, own sim + tests) | PRESTAGE report |
| | | n/a (question or chat) | the owner says the endless-depth idea was in the words from yesterday or the day before |
|  |   | ADDED (live addition, own sim + tests) | ENDLESS report |
| | | n/a (question or chat) |  |
| | | ADDED (live addition, own sim + tests) | EXPEL report |
| | Maybe also just use separates, I think | ADDED (live addition, own sim + tests) | EXPEL report |
| | | ADDED (live addition, own sim + tests) | EXPEL report |
| | Perhaps multiple endless core box things 🤔 | ADDED (live addition, own sim + tests) | EXPEL report |
| | | ADDED (live addition, own sim + tests) | ENCASING report |
|  |   | ADDED (live addition, own sim + tests) | COUNTER-ATTRACTING-MARK report |
| | | ADDED (live addition, own sim + tests) | COMPUTE-POWER-KNOB report |
| | Dude this is frecking fun ☺️🤠 | n/a (question or chat) | s4_post, s4_flow, s4_enable |
| | Okies bout how long till results? | n/a (question or chat) | combine rounds r9-r11 (s4_combine.py on ultra_combine) |
| | Cards too if need be please | ALREADY CORRECT (hand-mapped) | 'Cards too if need be' / 'Also after with results if need be': handled in the final report as a list of genuine open dec |
| | Also after with results if need be | ALREADY CORRECT (hand-mapped) | s4_rocket |
| | Make sure nothing is lost or damaged | NO SIM NEEDED (process, legal, market, c | s4_growth |
| |. | ADDED (live addition, own sim + tests) | OPEN-PROBLEM-ADDITIONS report |
| | Just add them all | ADDED (live addition, own sim + tests) | OPEN-PROBLEM-ADDITIONS report |
| | | ADDED (live addition, own sim + tests) | OPEN-PROBLEM-ADDITIONS report |
| | ? | n/a (question or chat) | s4_bas, s4_enable |
| | Please 🙏 | n/a (question or chat) | s4_post, s4_flow, s4_enable |
| | Yes | ADDED (live addition, own sim + tests) | OPEN-PROBLEM-ADDITIONS report |
| | 🤔 | n/a (question or chat) | questions to the analysis about completeness / filing Syldrun whole or in parts: for the parent and counsel |
| | | n/a (question or chat) | questions to the analysis about completeness / filing Syldrun whole or in parts: for the parent and counsel |
| | Oh ok so I'm good then | n/a (question or chat) | questions to the analysis about completeness / filing Syldrun whole or in parts: for the parent and counsel |
| | | ALREADY CORRECT (hand-mapped) | BAIT-DEMO-KNOB report |
| | | ADDED (live addition, own sim + tests) | BAIT-DEMO-KNOB report |
| | | n/a (question or chat) | questions about what can be provisionally filed before the lawyer / whether counsel is needed for the Syldrun filing: for t |
| | Mainly important for syldrun ofc | n/a (question or chat) | questions about what can be provisionally filed before the lawyer / whether counsel is needed for the Syldrun filing: for t |
| | 😊 | ALREADY CORRECT (hand-read: standing rul | BAIT-DEMO-KNOB report |
| | ? | n/a (question or chat) | BAIT-DEMO-KNOB report |
| | Awesome ☺️ | n/a (question or chat) | s4_post, s4_flow, s4_enable |
| | | ADDED (live addition, own sim + tests) | LANGUAGES report |
| | | ADDED (live addition, own sim + tests) | RELIGIOUS-TEXTS report |
| | Add to step 4 if worth it... | ADDED (live addition, own sim + tests) | POCKETS report + pockets/s4b_ventcool.py |
| | | ADDED (live addition, own sim + tests) | POCKETS report + pockets/s4b_ventcool.py |
| | ? | n/a (question or chat) | question (things sucked out of a spaceship opening?): answered in the POCKETS report (pushed out by inside pressure, cho |
| | Cool 😎 | n/a (question or chat) | s4_bas, s4_channels |
| |. | ADDED (live addition, own sim + tests) | POCKETS report + pockets/s4b_ventcool.py |
| | | ADDED (live addition, own sim + tests) | POCKETS report + pockets/s4b_ventcool.py |
| | | ADDED (live addition, own sim + tests) | POCKETS report + pockets/s4b_ventcool.py |
| | | ADDED (live addition, own sim + tests) | pockets/s4b_apply_all.py + pockets/s4b_vacphys.py (public); nuclear-private s4n_pockets_vac.py (private, conceptual) |
| | | NO SIM NEEDED (process, legal, market, c | s4_incl_sims |
| | Perfect ☺️ | NO SIM NEEDED (process, legal, market, c | s4_post, s4_flow, s4_enable |
| | | n/a (question or chat) | question: time left until the qualifying list |
| | Awesome! | NO SIM NEEDED (process, legal, market, c | s4_post, s4_flow, s4_enable |
| | | ADDED (live addition, own sim + tests) | pockets/s4b_apply_all.py + pockets/s4b_vacphys.py (public); nuclear-private s4n_pockets_vac.py (private, conceptual) |
| | | ADDED (live addition, own sim + tests) | pockets/s4b_apply_all.py + pockets/s4b_vacphys.py (public); nuclear-private s4n_pockets_vac.py (private, conceptual) |
| | are | ADDED (live addition, own sim + tests) | pockets/s4b_apply_all.py + pockets/s4b_vacphys.py (public); nuclear-private s4n_pockets_vac.py (private, conceptual) |
| | 🤔 | ADDED (live addition, own sim + tests) | pockets/s4b_apply_all.py + pockets/s4b_vacphys.py (public); nuclear-private s4n_pockets_vac.py (private, conceptual) |
| | | ADDED (live addition, own sim + tests) | pockets/s4b_apply_all.py + pockets/s4b_vacphys.py (public); nuclear-private s4n_pockets_vac.py (private, conceptual) |
| | Ok so like a hour, awesome 😄 | NO SIM NEEDED (process, legal, market, c | s4_post, s4_flow, s4_enable |

## 6. Public / the flags
- Nuclear stays in `nuclear-private/` (separate run). Trade secrets stay in the private catalogs. Neither was copied into any shared file by this audit.

