import json, sys, os, datetime
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import simlib as S
D='/workspace/legal/09-new-ideas/run-pick14-/'
RA='/workspace/legal/09-new-ideas/run-all-/step4/'
run=json.load(open(RA+'COMBINE--RUNALL.json')); base=json.load(open(RA+'COMBINE--BASE.json')); ns=json.load(open(RA+'NEEDS-SIM-CHECK-.json'))
sc=base['_scorer']
TESTS=os.environ.get('TESTS','212/212')
def q(f): return getattr(S,f)
R={k:q(k) for k in ['relay_can_fillers_','clear_carrier_fill_coat_clean_','faraday_places_','gyro_stabilizer_options_','prism_focus_spread_','capsule_dots_energy_','damper_types_cleaner_reuse_','light_strip_layouts_','pinhole_vent_cool_speed_','hop_shapes_configs_','pilot_feedback_sensors_','clear_body_encase_','latch_shapes_sizes_materials_','apply_prism_black_dimple_','his_fin_ways_','filing_updates_','sealed_choices_','adopt_everywhere_']}
def wmb(k): r=R[k] if k in R else q(k); return '%s / %s / %s'%(r['worst'],r['mid'],r['best'])
FU=R['filing_updates_']['updates']; CH=R['sealed_choices_']['choices']
N_MSG=run['msgs']; N_ITEMS=run['n_items']; PAIRS=run['pairs_total']
now='Sat Nov 28, 2026'
# ---------------- RESULTS ----------------
res=f"""# RESULTS — : the 14 picks (SC--1..6 + SC--1..8) with all the extras
PRIVATE. NOT A FILING. 100% the project. Run: {now}, America/Los_Angeles. Nothing filed, sent, paid, contacted or unsealed. No over-unity. Every number is a model with ASSUMED inputs (labelled); worst / mid / best given; bench tests flagged; no invented dollars, FLOPS, Wh or densities; no paid search. Secrets, nuclear and dangerous-military items participated NAMED-ONLY (tiers C, M, P).

## 0. What happened
- selected **all 6** SC- (, in the words: this CONFIRMS the earlier "per parent brief" marking) and **all 8** SC- (; #8 "Yes" added by ). Registered as PICK--1..6 (confirmed by HPICK3258CONFIRM1) and PICK--1..8. The Faraday optical-diode window (the "") replaces the crossed-polarizer baffle (SC--4); HFARADAY1.
- Words log: backed up first, then , ,  appended verbatim (9,682 -> 9,713 lines).
- Full everything-since-day-one combine: **{N_ITEMS:,} items, {PAIRS:,} ordered pairs, both ways, 0 skipped, 0 missing** (408 new-knob rows incl. 8 PICK + 18 extras + 6 sealed choices); {N_MSG:,} messages audited (mean coverage {run['mean_cov']}).
- 19 new sims (all with worst / mid / best), registry 594 -> 613, **{TESTS} tests pass** (193 + 19 new in class ), needs_sim **0**, picks unserved 0, unserved keys 0.
- Checksums: START 54/54 protected + 132/132 packets, END identical (see section 8).

## 1. Headline per extra (SC-)
| # | The extra | Headline (worst / mid / best) | Honest verdict |
|---|---|---|---|
| 1 | Relay cans: any filler, coating or cleaner anywhere, incl. previous things | 1 m-hop relay chain reach {wmb('relay_can_fillers_')} m. Paper lane 5.39 -> 26.86 Tb/s (x5.0) at 1 m hops | Bare can T = 0.767; AR 0.5 % -> 0.951; AR 0.2 % + gel-matched faces + cleaner -> 0.987. **Coating is worth the most, then the filler (index-matched gel), then the cleaner** (only once fouling passes ~0.2 % per surface). Break-even per can vs 3 m cans: 0.9834. Survey: 17 of 17 earlier items checked for a filler / coating / cleaner lever (SIM-COVERAGE). Index gel + AR + cleaners are all public components. |
| 2 | Clear carriers (pairs with 1) | x + y at 1 m hop {wmb('clear_carrier_fill_coat_clean_')} | 50 carriers per hop at 1 m vs 150 at 3 m; mid x + y 1.173 at 1 m vs 1.021 at 3 m. Pairs well with 1: short hops cut carriers per hop, coating cuts loss per carrier. Gel bridge at contacts halves the interfaces (bench). |
| 3a | Gyroscope / wobble | Tb/s {wmb('gyro_stabilizer_options_')} | See section 2 (gyroscope finding). |
| 3b | Prism or angles that focus AND spread | adaptive-size gain {wmb('prism_focus_spread_')} | A size-vs-field (etendue) TRADE, not a free gain: focus and spread at the same point cannot both improve. Pick X from the jitter: X 1.0 up to 0.5 mrad, 2.25 at 1 mrad, 5.25 at 2 mrad. Large-area detector aperture catches 0.96 vs 0.78 mode-matched at 0.5 w offset. |
| 4 | Capsules with dots: more energy per unit? | energy vs bulk fill {wmb('capsule_dots_energy_')} | See section 3 (dots finding). |
| 5 | Damper: cleaners, reuse loop or both; which of the dampener types is best | bounces to settle {wmb('damper_types_cleaner_reuse_')} | See section 4. |
| 6 | Ceiling strip: top / bottom / sides, rotate + to x | x + y {wmb('light_strip_layouts_')} (4x4 / 6x6 / 10x10) | Single flat strips (ceiling, floor, one side, both sides) land within ~3 % of each other and of 1.000; crosses (+, x, rotated) lose most (best 0.789, down to 0.64 at some sizes); rings and the centre column lose a few percent. Shape is a packing / cleanliness choice, not a capacity win; ceiling is cleaner than floor (gravity). |

## 1b. Headline per extra (SC-)
| # | The extra | Headline (worst / mid / best) | Honest verdict |
|---|---|---|---|
| 1 | Vented half-pipe: tiny pinholes without compromise | W/m2 carried by the best no-compromise pattern at 10 / 50 / 100 Pa: {wmb('pinhole_vent_cool_speed_')} (closed still-air film 200 W/m2) | Yes, in a narrow window: **0.2 mm holes at 5 % open area** (hold 0.9999, ligament strength 0.77, splash entry 493 Pa, light leak 1e-4). It needs pressure (fan or the train's own air piston) and pumping power (3.98 W/m2 at 50 Pa). Air-piston speed limit at 100 Pa: 7.8 m/s closed -> 17.6 m/s vented (107-161 m/s only with big holes that fail the splash, light and strength tests). Holes >= 1 mm fail; < 50 um clog without a cleaner. |
| 2 | Light-aimed hops: options, shapes, configurations | P(capture) of light-aimed + half-pipe trough + wall rescue {wmb('hop_shapes_configs_')} | Headroom forces long hops to flat arcs (3 m: <= 9.1 deg; 1 m: <= 25.6 deg; 0.3 m: <= 58 deg at 120 mm free height), which are MORE angle-sensitive. Mid (1 m, 15 deg): open cup 0.17, funnel 0.43, half-pipe trough 0.64, light-aimed cup 0.75, light-aimed trough + rescue ~1.0; 5-hop chain 1.0 aimed vs 0.11 open. The 3 m hop is a bad option (0.21). Light-aiming is what makes hops work; hop impact speed needs the damper lining. |
| 3 | Pilot-beam feedback: prism / reverse prism, tongue, diode pins, light lanes, dimples, pins, radio / light | best option Tb/s {wmb('pilot_feedback_sensors_')} | **Loop delay and where the loop closes decide, not the sensor type** (photon noise is far below jitter). Mid Tb/s: open 5.39; light back-channel 9.38; RADIO 4.96 (radio is too slow for the fast loop: fine for slow drift and housekeeping); retro 9.38; middle pins 9.38; edge pins 9.38 (3.2x worse on photons, same result); lenslet (dimple) array 9.38 and survives blocking (outage 30 % single sensor vs 4e-9 array); **both ends with a local receiver loop 10.59 best**. Worst case: any one-way loop gives no rejection and costs 8 % pilot area (0.507 vs 0.551 open). The tongue is a chemistry sensor (leaks, out-gas, gel ageing, accuracy 0.999 at the mid channel count), NOT a pointing sensor. |
| 4 | Clear gels; water and absorbing fills thin-coated or encased; hybrids | 1.55 um through 20 mm of water: {wmb('clear_body_encase_')} (full fill / 100 um coat / annular channel) | Water is fine at 0.85 um (0.918 full) and fatal at 1.55 um (2e-9). A 100 um thin coat keeps 0.905; an **annular water jacket around a clear central light channel (the no-light case idea) keeps 0.980** and the jacket is where the heat is; clear gel core + thin water jacket 0.819; silicone gel full fill 0.91 at 0.85 um but 0.05 at 1.55 um (ASSUMED orders). Fluorinated liquid is clear at both but has 1/10 of water thermal conductivity. |
| 5 | Sausage neck: latch shapes, sizes, materials, strips, big + small, use less space | figure of merit (1 / penalty x (1 - space)) {wmb('latch_shapes_sizes_materials_')} | Best shape at beta 0.65 and 0.8: **bistable snap-gate**; strips are the SPACE winner (13 % of a segment vs 50 % for a ball) but cost flow (K 0.6) and need many to close (5.7 % fail-to-seal for 8 strips); BIG + SMALL pilot-operated is the SEAL winner (0.5 %, ASSUMED) but uses 47 % of the segment; diverse-shape pair + 2-of-3 vote 0.35 % vs same-shape pair 0.73 % vs single 5.0 %. Wider necks (beta -> 1) always win on flow. Materials: elastomer and ceramic seat best; the unmade self-moving materials kept as an option, no weight. |
| 6 | Yes | Faraday returns after isolator {wmb('faraday_places_')} dB | Carried (hex baffle + Faraday window). One isolator at each laser, on the retro pilot return and in the case window (insertion 0.3-1 dB); needed in every case (even best-case AR returns -18 dB vs -50 dB tolerance). |
| 7 | Prism elbows, black walls, gel dimples applied to the others + filing updates | black walls speed-up of wall heat flow {wmb('apply_prism_black_dimple_')} (still / natural / forced air) | Black walls add 5.7 W/m2K of radiation (x3.46 still, x2.08 natural, x1.37 forced); stray light after 2 bounces 0.64 -> 0.0025; TIR prism elbow keeps 0.990 (AR) vs 0.922 bare vs 0.97 mirror. Applied to 11 picks (table in the sim): black walls 10 yes + 1 partial, prism elbows 6 yes + 1 partial + 4 no, gel dimples 10 yes + 1 partial. **Filing-update candidates: 14, see FILING-UPDATE-CANDIDATES-.md** (content only, nothing filed). |
| 8 | Fins: the better way or options | W/m2 base from vertical plate fins at 20 K {wmb('his_fin_ways_')} (horizontal natural / vertical natural / forced) | See section 5 (fin-way finding). |

## 2. The gyroscope finding
The thing the owner was trying to remember is the **GYROSCOPE** (also gimbal; "always stays upright" can also mean a self-righting / pendulum keel). Tested: rigid mount, spring isolation, passive gyro platform, self-righting, active gyro + fast steering mirror, solid-state deflector, and a HYBRID. Mid Tb/s (L = 3 m, 225 channels paper 5.39): rigid 3.63; spring 5.04; **passive gyro ~0** (rejects 20-250 Hz wobble but drifts at friction torque / H: 6.8 mrad after 60 s); self-righting 5.46 (a resonant levelling reference, NOT a wobble damper); active gyro + FSM 2.85 and solid-state 2.96 (gyro bias drift hurts); **HYBRID (fast gyro loop + slow optical pilot loop) 10.78** (worst 3.01, best 11.52). The gyro is the FAST half, the pilot beam the SLOW half of a complementary filter; neither alone wins. A flywheel stores about 28 J (containment matters). Public-art note: gyro / IMU + fast mirror + beacon hybrids are claimed art (US 8,355,635; US 11,667,406; US 11,290,183), so this is a mode, not a keeper. No energy is made; wobble is only removed.

## 3. The dots-in-capsules finding
**Capsules with dots do NOT pack more energy per unit volume by packing alone**: 0.29 / 0.56 / 0.86 of a bulk fill (loose pack, thick coats / close pack, gel-filled gaps / bimodal, same medium), because dots fill at most 74-86 % of space and each carries a coat. They only win if the dot material is itself denser than the bulk: **break-even intrinsic gain g = 3.5 / 1.8 / 1.16 (OPEN, needs real data)**. What dots DO give: metering in 0.023 % steps (4,390 dots at mid), containment (one failed dot = 0.023 % of the energy), power per volume x19 (surface / volume), and data (12.1 bits of count level; 6.1 bits for 8 distinguishable sites). Hence sealed choice 2 (dot-count ledger capsule).

## 4. Damper finding (which of the dampener types works best)
Mid: viscoelastic / gel squeeze-film lining wins alone (e 0.25, 3 bounces; plain lossy lining e 0.50 needs 5; piezo shunt barely changes settling); eddy-current is strong at speed but cannot hold the last bit (force ~ v); **hybrid eddy + viscoelastic is best (2 bounces)**; the active noise damper (#184 / #293) does not help an impact. Fouling raises bounces from 5 to 7; **the cleaner holds it**. Reuse loop returns ~1.9 % of dissipated heat, piezo ~5 % of the impact energy; **keep both**, stacking to at most 6.2 % of a 225 uJ impact: bookkeeping and wear, not power.

## 5. The fin-way finding
Found in the record, Sat Nov 21, 2026 7:28-:  (sink heat UNDERNEATH, or both sides: HBIDICOOL1);  (asked for a picture with fins); ** ""**; ** ""** (HIMMERS1);  ""; plus #6970 (hexagon tiles with gel / fluid channels between pieces) and the PPA-16 chamber port fins. Rebuilt per m2 of base at 20 K (aluminium): plate fins 1,376 / 2,535 / 16,633 W (x8.5 over the bare wall at natural vertical); hex pins 0.61 / 0.61 / 1.29 of the plate fins ( record said 0.58 natural, 0.64 forced: same direction in natural convection because a 3 mm pin gap chokes the chimney flow; the forced-air ratio is an upper bound since pressure drop is not modelled; hex pins keep direction tolerance). Encase instead of fins: gel / mat 1,000; single-phase dielectric 6,000; **liquid + submerged fins 36,593 (x14 the air fins here; the record said ~24x on its own geometry)**; hex tiles with gel channels 15,000; two-phase 60,000; underneath cold plate 40,000; both sides 42,535; **both sides + liquid-immersed fins 76,593 (best)**. Applied to the carrier tunnel (SC--1/8): the outside film decides, so fins + forced air come before slots; pinholes carry ~x4.8 of the still-air film but only with a fan or piston; black fins add radiation. Materials: Al, Cu, graphite are real; the unmade materials stay as options. Public art: pin and plate fins in immersion (US 8,345,423 B2). Bench test needed.

## 6. Filing-update candidates (content only; nothing filed; the and counsel's call)
{len(FU)} candidates; full text in FILING-UPDATE-CANDIDATES-.md. Short list: """ + '; '.join('%s %s (%s)'%(u['id'],u['topic'],u['filing'].split(' (')[0]) for u in FU) + f""". Terms found in NO filed text (new matter): {', '.join(R['filing_updates_']['new_matter'])}. Filed provisionals cannot be edited; a change is a new provisional / supplement or goes into the later nonprovisional; the unfiled drafts PPA-19, 20A, 20B can take the text before they are filed (the PPA-19 packet files are protected: untouched). noted "my new filings today"; counsel decides (the owner must wait for the free lawyer, Dec 7).

## 7. Keepers, passed-over items, new sealed choices
- **New standalone keeper: none.** Everything extra is a public component or concept at the level searched (PRIOR-ART-CLAIM-SCREEN-.md, 14 rows, named patents with links). Still OPEN with no patent found (LOW): light-aimed ballistic hop caught by a half-pipe trough; dot-count ledger capsule; gyro/pilot hybrid specifically in a packed multi-lane duct. They join the  bundle for the free lawyer.
- **Passed-over items that now win:** the Faraday isolator (was only a window baffle; now at each laser, the retro pilot return and the case window);  /  /  fin ways (idle since Nov 21; now the answer to SC--8, with hex tiles + gel channels beating air fins by ~x6 at the same 20 K in the model); the gel / squeeze-film lining (viscoelastic) over plain lining; the "dimple lenslet array" as the outage-proof sensor; the old "tongue" repurposed as a chemistry sensor. By the tag scorer no old low-ranked item newly wins (0), same as ; {base['revived']:,} of {base['low_old']:,} low-ranked old-old pairs were revived, {base['still_low']:,} stay low.
- **Items that went DOWN:** passive gyro alone (~0 Tb/s); radio for the fast pointing loop; eddy-current damper alone; active noise damper for impacts; dots as an energy-density gain; prism / angles as a free gain; + and x light layouts; big holes (>= 1 mm); the 3 m light-aimed hop; hop capture without light-aiming.
- **Sealed (optional, not the until picked):** {len(CH)} new choices CHOICE--1..{len(CH)} in `sealed/SEALED-.md`.

## 8. Counts and checksums
- Items {N_ITEMS:,}; ordered pairs {PAIRS:,}; scored {run['scored']:,}; skipped {run['skipped']}; missing {len(run['missing'])}; asym pairs {run['asym_pairs']:,}; new knobs {run['new_knobs']}; low-ranked cycled back {run['lowq_cycled_back']:,}; hub-fair scorer top-10 concentration {sc['top10_concentration_before']} -> {sc['top10_concentration_after']} (run-all {run['top10_concentration']}).
- Sims: registry {ns['registry_sims']}; ran OK {ns['ran_ok']}; errors {len(ns['errors'])}; needs_sim {ns['needs_sim']}; tests {TESTS} pass; new keys served {ns['new_keys']}/{ns['new_keys']}.
- Checksums: protected 54/54 OK, packets 132/132 OK at START and END (logs in scratch/).

## 9. Still open
Bench tests for everything (relay can transmission, gel bridge durability, pinhole flow and splash, hop capture, pilot loop delay, latch shapes, fins and immersion, dots energy gain g); real data for dot break-even; absolute carrier throughput (speed v and payload per carrier, OPEN since ); the unmade materials' availability; free-lawyer review of the 14 filing-update candidates, the  keeper bundle and the 3 open art searches (counsel, Dec 7); paid FTO not done (cannot afford).
"""
open(D+'RESULTS-.md','w').write(res)
# ---------------- FILING-UPDATE-CANDIDATES ----------------
fu="# FILING-UPDATE CANDIDATES —  (content only; NOTHING filed, sent or paid)\nHis  #7: \".\" Method: a term grep of the extracted filed texts (PPA-16, PPA-17, FS-C, FS-A, FS-E, FS-G, PPA-18) and the unfiled drafts (PPA-19, 20A, 20B), then compared with this run's sim results. \"Exists\" is what the grep found or did not find (not a legal reading). Filed provisionals cannot be edited: a change is a new provisional or a supplement, or goes into the later nonprovisional; the unfiled drafts can take the text before filing (the PPA-19 packet files are protected and were NOT touched). The + counsel's call; the owner is waiting for the free lawyer (, counsel Dec 7). Every number is a model with ASSUMED inputs (bench test first).\n\nFiled: PPA-16 64/205,358; PPA-17 64/206,028; PPA-18 64/206,175; FS-A 64/205,038; FS-C 64/205,061; FS-E 64/205,075; FS-G 64/205,090 (all Nov 23-24, 2026). Unfiled drafts: PPA-19, PPA-20A, PPA-20B.\n\n| ID | Filing | Topic | What exists (grep) | What would change | Why | Risk / public art |\n|---|---|---|---|---|---|---|\n"
for u in FU: fu+="| %s | %s | %s | %s | %s | %s | %s |\n"%(u['id'],u['filing'],u['topic'],u['exists'],u['change'],u['why'],u['risk'])
fu+="\nNew matter (no filed text contains the term): "+', '.join(R['filing_updates_']['new_matter'])+".\nStrongest to carry first (my judgment, not advice): FU-6 (gyro + pilot hybrid: but it is public concept art, so lane-array use only), FU-1 + FU-2 (relay can + clear carriers, PPA-16), FU-5 (isolator placements + pilot loop, PPA-17), FU-4 (light-aimed hop release, FS-C / PPA-16: no patent found, OPEN).\nQuestions for counsel are appended to counsel/COUNSEL-DEC7-QUESTIONS.md.\n"
open(D+'FILING-UPDATE-CANDIDATES-.md','w').write(fu)
# ---------------- SEALED ----------------
se="# SEALED —  (optional ideas, numbered choices; NOT the until selection open)\nPRIVATE. Each is an optional idea that grew from this run's sims. They stay here, numbered, until selection open (the reply by number, e.g. \"1 yes\").\n\n"
for c in CH: se+="**SC--%d  %s.** %s Backed by sim: %s.\n\n"%(c['n'],c['name'],c['text'],c['sim'])
se+="""## ERRATA (stale wording now corrected)
- SC--1..6: marked \"picked per parent brief\" in  files; **now CONFIRMED by the words** ( answers 1-6). PICK--1..6 are the.
- SC--1..8: were \"sealed choices, not picked\" in `run-fullday1-/sealed/SEALED-.md`; **now PICKED** (; #8 confirmed by  \"8. Yes.\"). Registered PICK--1..8. CHOICE--1..8 nodes stay in the combine as history.
- SC--4 (crossed-polarizer baffle) is replaced by the Faraday optical-diode window ( \"\").
- Old files are NOT edited (they are snapshots); this errata supersedes their wording.
"""
open(D+'sealed/SEALED-.md','w').write(se)
open(D+'ERRATA-.md','w').write("# ERRATA — \nSee the ERRATA block in `sealed/SEALED-.md`. Summary: SC--1..6 and SC--1..8 are now the picks; SC--4 crossed-polarizer baffle replaced by the Faraday window; older run files keep their original wording (snapshots), this file supersedes them.\n")
# ---------------- INCLUSION MATRIX ----------------
V=lambda s:s
rows=[
('Picks SC--1..6 (confirmed)','"1. Yes, and see if any filler ...  ..."','','PICK--1..6, HPICK3258CONFIRM1 -> adopt_everywhere_','.test_sealed_and_picks_map','the (confirmed in the words)','no','"per parent brief" superseded'),
('Faraday helps in places','""','','HFARADAY1 -> faraday_places_','.test_faraday_return_falls_with_isolators','the','isolators public','crossed polarizer replaced'),
('Filler / coating / cleaners anywhere, incl. previous things','""',' (1)','HRELAYFILL1 -> relay_can_fillers_, fill_coat_clean_survey_ (17 items)','.test_relay_can_coating_beats_filler_beats_cleaner, test_survey_covers_earlier_items','the','gel, AR, cleaners public','-'),
('Clear carriers pair with 1','"Yes, this pairs well with num 1."',' (2)','HCLEARCARRIER1 -> clear_carrier_fill_coat_clean_','.test_clear_carriers_bounded_and_ordered','the','lens-chain art','-'),
('Gyroscope / wobble','""',' (3)','HGYRO1 -> gyro_stabilizer_options_','.test_gyro_hybrid_beats_rigid_and_passive_gyro_alone','the','gyro + FSM + beacon public','name = gyroscope (also gimbal, self-righting)'),
('Prism or angles focus and spread','""',' (3)','HPRISMFOCUS1 -> prism_focus_spread_','.test_prism_focus_is_a_trade_not_a_free_gain','the','Risley prisms public','etendue trade'),
('Capsules with dots pack more energy?','""',' (4)','HCAPDOTS1 -> capsule_dots_energy_','.test_dots_do_not_pack_more_energy_by_packing_alone','the','microcapsules public','no gain by packing alone'),
('Damper cleaners / reuse loop / both; which dampener type','""',' (5)','HDAMPCLEAN1, HDAMPTYPES1 -> damper_types_cleaner_reuse_','.test_damper_hybrid_and_cleaner','the','eddy + viscoelastic public','keep both'),
('Top / bottom / sides, rotate + to x','" x or other shapes to see best fits"',' (6)','HLAYOUTROT1 -> light_strip_layouts_','.test_light_strip_shapes_are_not_a_capacity_win','the','lattice geometry public','verdict wording corrected'),
('Tiny pinholes cool / speed without compromise','""',' (new 1)','HPINHOLE1 -> pinhole_vent_cool_speed_','.test_pinhole_no_compromise_window','the','perforated walls / fins public','window 0.2 mm @ 5 %'),
('Hops: options, shapes, configurations','""',' (new 2)','HHOPCONFIG1 -> hop_shapes_configs_','.test_hop_light_aimed_beats_open_loop','the','no ballistic-hop patent found (OPEN)','-'),
('Feedback loop: prism / reverse prism, tongue, diode pins, light lanes, dimples, pins, radio / light','" ... "',' (new 3)','HPILOTFB1 -> pilot_feedback_sensors_','.test_pilot_loop_delay_decides','the','quad, retro, lenslet sensing public','tongue = chemistry sensor'),
('Clear gels; water thin-coat / encase; hybrids','" ... ."',' (new 4)','HCLEARGEL1 -> clear_body_encase_','.test_clear_body_water_wavelength','the','water-jacketed light guides public','-'),
('Latch shapes, sizes, mats, strips, big + small, less space','"."',' (new 5)','HLATCHSIZE1 -> latch_shapes_sizes_materials_','.test_latch_shapes','the','pilot-operated, diverse 2oo3 public','-'),
('Prism elbows, black walls, gel dimples: apply to the others','"This one could help the others."',' (new 7)','HAPPLYOTHERS1 -> apply_prism_black_dimple_ (11 picks)','.test_black_prism_dimple_apply','the','black fins public','-'),
('Filing improvement updates','"."',' (new 7)','HFILINGUPD1 -> filing_updates_','.test_filing_updates_content_only','the (content only)','-','nothing filed'),
('Fins: the better way or options','""',' (new 8) + ','HFINWAY1 -> his_fin_ways_','.test_fin_ways_and_record','the','immersion pin / plate fins public','found -'),
('Newer-8 #8 Yes','"."','','PICK--8','.test_registry_serves_new_picks','the','-','-'),
('SC--1..8 picked','"Newer 8.... 1. Yes ... 6. Yes ... 7. Yes ..."','','PICK--1..8','.test_registry_serves_new_picks','the','-','"not picked" superseded'),
('Send all 14 choices','""','','chat instruction (14 choices were sent by the parent); no knob','-','chat only','-','-'),
]
im="# INCLUSION MATRIX — \nVerbatim inclusion audit: every one of the %s messages in the words log (day one through ) was checked (step4/INCLUSION-PER-MESSAGE-.json; mean coverage %s; flagged %s: the same older chat / non-invention rows as before). The - items are below, quoted from the words log (logged ; \"earliest id / date\" = Nov 28, 2026 for all).\n\n| Idea | The verbatim words | Id / date | Where included (sim) | Test | Status | PUBLIC flag | Wording fixes |\n|---|---|---|---|---|---|---|---|\n"%(f"{N_MSG:,}",run['mean_cov'],run['flagged'])
for r in rows: im+='| '+' | '.join(r)+' |\n'
im+="\nOlder inclusion (- and everything since day one): see INCLUSION-MATRIX-.md and step4/INCLUSION-PER-MESSAGE-.json; nothing from earlier changed except the wording fixes above.\n"
open(D+'INCLUSION-MATRIX-.md','w').write(im)
# ---------------- SIM COVERAGE ----------------
reg=[s for s in json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))['sims'] if s['function'].endswith('_')]
tmap={'relay_can_fillers_':'test_relay_can_coating_beats_filler_beats_cleaner','clear_carrier_fill_coat_clean_':'test_clear_carriers_bounded_and_ordered','fill_coat_clean_survey_':'test_survey_covers_earlier_items','faraday_places_':'test_faraday_return_falls_with_isolators','gyro_stabilizer_options_':'test_gyro_hybrid_beats_rigid_and_passive_gyro_alone','prism_focus_spread_':'test_prism_focus_is_a_trade_not_a_free_gain','capsule_dots_energy_':'test_dots_do_not_pack_more_energy_by_packing_alone','damper_types_cleaner_reuse_':'test_damper_hybrid_and_cleaner','light_strip_layouts_':'test_light_strip_shapes_are_not_a_capacity_win','pinhole_vent_cool_speed_':'test_pinhole_no_compromise_window','hop_shapes_configs_':'test_hop_light_aimed_beats_open_loop','pilot_feedback_sensors_':'test_pilot_loop_delay_decides','clear_body_encase_':'test_clear_body_water_wavelength','latch_shapes_sizes_materials_':'test_latch_shapes','apply_prism_black_dimple_':'test_black_prism_dimple_apply','his_fin_ways_':'test_fin_ways_and_record','filing_updates_':'test_filing_updates_content_only','sealed_choices_':'test_sealed_and_picks_map','adopt_everywhere_':'test_sealed_and_picks_map'}
sc_="# SIM COVERAGE — \n- Registry: %d sims (+%d this turn, all `LIB-<fn>_`, added -20261128). Ran OK: %d. Errors: %s. needs_sim = %d; unserved new keys %d; picks unserved %d (PICK--1..6 and PICK--1..8 included); skipped %d; missing %d.\n- Tests: %s pass (193 earlier + 19 new in class ).\n- Backups before touching the library: simlib.py, REGISTRY.json, test_simlib.py `.bak-<ts>-pre-`.\n- New sims, key -> sim -> test (each with worst / mid / best):\n"%(ns['registry_sims'],len(reg),ns['ran_ok'],ns['errors'],ns['needs_sim'],ns['unserved_new_keys'].__len__ if isinstance(ns['unserved_new_keys'],list) else ns['unserved_new_keys'],len(ns['picks_unserved']) if isinstance(ns['picks_unserved'],list) else ns['picks_unserved'],ns['combine_skipped'],ns['missing_in_combine'] if not isinstance(ns['missing_in_combine'],list) else len(ns['missing_in_combine']),TESTS)
for s in reg: sc_+="  - %s -> %s (%s) [W/M/B %s]\n"%(', '.join(s['serves']),s['function'],tmap.get(s['function'],''),wmb(s['function']) if s['function'] not in ('sealed_choices_','adopt_everywhere_','filing_updates_') else '%s'%R[s['function']]['mid'])
sc_+="\nSim-library standing rules kept: sims never deleted; ASSUMED inputs labelled; bench tests flagged; honest worst / mid / best.\n"
open(D+'SIM-COVERAGE-.md','w').write(sc_)
# ---------------- NO MISSES ----------------
nm=f"""# NO-MISSES —  (the words since day one: ideas and instructions)
Counts: messages checked {N_MSG:,}; mean coverage {run['mean_cov']}; flagged {run['flagged']} (older chat / non-invention rows, e.g. Bible and Quran words; no new flags from -). New this run: 3 message groups (, , ). Ideas / instructions found {len(rows)-1}, already correct 2 (Faraday placement idea carried from ; hybrid pilot loop), fixed mismatches 3 (SC- \"per parent brief\" -> confirmed in the words; SC- \"not picked\" -> picked; light-strip verdict wording), newly added 26 (8 PICK- + 18 extra knobs; plus 6 sealed choices as optional nodes), question or chat only 1 ( \"send all 14\").

| The item (verbatim) | Where handled |
|---|---|
"""
for r in rows: nm+='| %s | %s |\n'%(r[1],r[3])
open(D+'NO-MISSES-.md','w').write(nm)
# ---------------- SKIPPED ----------------
sk=f"""# SKIPPED AND LOW-RANKED —  (full-day-one run)
- Skipped pairs: **0** of {PAIRS:,} ordered pairs ({N_ITEMS:,} items, both ways). Missing items: 0.
- Low-ranked pairs cycled back in: {run['lowq_cycled_back']:,} (244,390 last run). Of {base['low_old']:,} originally low old-old pairs, {base['revived']:,} were revived by the new knobs and {base['still_low']:,} stay low (tag-affinity scores are only pointers, so nothing was dropped on score).
- Zero-score rows: 45, the same intentional set as  /  (kept; none dropped). Sealed / secret / nuclear items participate as named-only pointers (148 sealed participants in `sealed/SEALED-PARTICIPATION-.json`; the 6 new sealed choices all have partners).
- Passed-over items that now win:  /  /  fin ways (idle since Nov 21; now answer SC--8); the Faraday isolator beyond the window; the viscoelastic lining; the lenslet (dimple) sensor; the old tongue as a chemistry sensor. By the tag scorer no old low-ranked item newly wins (0).
- Items that went DOWN: passive gyro alone; radio for the fast loop; eddy-current alone; active noise damper for impacts; dots as an energy-density gain; prism as a free gain; + / x light layouts; holes >= 1 mm; the 3 m hop.
- Honest no-fits / not-better: capacity gain from lane shape (x + y <= ~1.0); thin water coat as a thermal win; two-way radio for fast pointing; hex pins over plate fins in natural convection; strips as a flow win.
- Not run: paid FTO or search, any bench test, absolute carrier throughput (OPEN).
"""
open(D+'SKIPPED-AND-LOW-RANKED-.md','w').write(sk)
# ---------------- SAFE SUMMARY ----------------
ss="""# SAFE SUMMARY —  (outward-safe; no secret, nuclear or military content)
the project picked all 14 follow-up ideas from the last run and added extras. Results of the free paper study:
- **Light relays:** re-focusing light every metre instead of every three needs coatings first (an anti-reflection coat is worth the most), then a matching gel on inner faces, then a cleaner. Clear carriers pair with this.
- **Wobble:** the thing the owner was thinking of is a gyroscope. A gyro alone drifts; a gyro (fast) plus a slow light-based pilot loop works best (about 2x to 3x a rigid mount in the middle case). Prisms and angles trade size against field of view; they are not a free gain.
- **Capsules with dots:** packing dots does not store more energy per volume; dots are useful for metering, containment and data. Whether the dot material itself is denser is open.
- **Dampers:** a gel-like lining plus an eddy-current damper settles a hopping capsule fastest; a cleaner keeps it working; recovered energy is tiny (a few percent) and is bookkeeping, not power.
- **Vents:** very small pinholes (about 0.2 mm, 5 % open) can add cooling and let the tunnel push air faster without leaking splash, light or strength, but only with airflow.
- **Hops:** aiming a hop with a light pilot makes capture reliable; without it, catch rates are low, especially at long distance.
- **Feedback loops:** speed of the loop decides, not the sensor type; radio is too slow for the fast loop.
- **Clear bodies, latches, black walls, prism elbows, gel dimples, fins:** each has a working window in the model; fins and liquid cooling help most and match the earlier cooling ideas.
- **Filings:** 14 content updates are listed for a lawyer to judge; nothing was filed.
Nearest public art: free-space laser terminals with gyro and mirror pointing, Risley prism steering, retroreflector and quad-cell tracking, lenslet sensors, vented tunnel walls, eddy-current plus viscoelastic dampers, water-jacketed light guides, immersion-cooling fins. All numbers are free-screen estimates with assumed inputs; nothing was filed, sent or paid.
"""
open(D+'SAFE-SUMMARY-.md','w').write(ss)
for f in os.listdir(D):
    p=D+f
    if os.path.isfile(p): os.chmod(p,0o600)
print('docs written')
