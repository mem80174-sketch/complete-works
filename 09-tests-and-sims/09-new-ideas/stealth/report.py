import json,subprocess,os,markdown
R='/workspace/legal/09-new-ideas/stealth-/'
D=json.load(open(R+'step4/sims/SUPERMAX--RESULTS.json')); S=json.load(open(R+'sims/SIMS--RESULTS.json'))
N=json.load(open('/workspace/legal/nuclear-private/step4-nuclear-/NUCLEAR-STEP4--PRIVATE-RESULTS.json'))
REG=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
L=[];A=L.append
A('# See-through / low-heat craft () — add, step-4 combine, sims and worth-it\n')
A('PRIVATE.  (America/Los_Angeles). Sole inventor the project, 100% the. Nothing filed, sent or paid. No claims, no drawings. Sims are first-order public physics, not proof; unknowns are needs_sim or OPEN. Military pieces are SEALED and named only (line S-C). No countermeasure designs are written anywhere.\n')
A('## The words (verbatim, logged with a backup first)\n')
A('- ** ():** "?"')
A('- ** ():** "."')
A('- ** ():** "."')
A('- **Earlier, same idea:** sealed line S-B,  (, notebook page C). Named only here.\n')
A('Tiers below are listed C, M, P. Grade: **C = least spec, M = middle, P = best** (); the owner can make exceptions.\n')
A('## 1. Added first (the pieces pulled in)\n')
A('- **New master row #317** (open, civilian side): see-through + low-heat craft and adaptive skins. Military pieces go to sealed line **S-C** (named only) and the trade-secrets pointer file; marked keep-out-of-filings.')
A('- **The existing pieces pulled in:** prism optical stack #7; angle tuning #19; diffraction #78; per-surface prism coatings #81; multiple prisms #82; reflective coatings everywhere #97; cameras #111; pixels anywhere #112 and changing/spreading pixels #113; recapture rule #119; waste-heat harvest #106; stores that fund the loop #86; batteries of every type #269; new structures/materials #274; eye-like sensing #285; through-pass health check #292; radiative-cooling film; §2 materials and the 43-item register (secret recipes as pointers only); the / fuel and energy study (HENOPT1);  redundancy and Syldrun reroute; Syldrun control layer HSYLCTL1; picks #1–#27, #29–#33, #40–#52.')
A('- **9 new the knobs:** HSTL317, HSTLCLR1 (see-thru), HSTLPRISM1 (prism tech), HSTLCAM1 (cams that project), HSTLENG1 (engine without burning fuel), HSTLHEAT1 (heat gone or mostly), SEAL-SC (sealed pointer), HTIERSEC1 (), HTIERGRADE1 ().\n')
A('## 2. Step-4 combine (both ways, ALL the stuff)\n')
A(f"- **Items:** {D['n_items']:,} (all {D['n_rows']} master rows incl. #316 and new #317, {D['n_sec2']} §2 materials, {D['n_ms']} register pointers, {D['n_knobs']} knobs, {D['n_picks']} picks, HSYLCTL1, private pointers, {D['n_public']} PUBLIC items).")
A(f"- **Pairs:** {D['pairs_total']:,} both ways; skipped **{D['skipped']}**; {D['asym_pairs']:,} pairs differ from their reverse (both directions really scored). New – knob pairs: {D['_pairs_new']:,}.")
A(f"- **Old pairs** changed by half a link or more: {D['changed_old_pairs']:,}; revived {D['revived']:,}; still low {D['still_low']:,}; physics-flagged {D['neg_pairs_unordered']:,} (never lifted); cycled back to the queue {D['lowq_cycled_back']:,}.")
A(f"- **Verbatim inclusion audit:** {D['msgs']:,} entries, day one ({D['first_msg']}) through {D['last_msgs'][-1]}; mean coverage {D['mean_cov']}; {D['flagged']} flagged (same chat/link lines as earlier runs; no invention gaps). , ,  and  each 1.0. Rows in combine: {D['rows_in_combine']}/317.")
A(f"- **Nuclear private run (conceptual, counts only):** {N['ordered_pairs_both_ways']:,} pairs both ways, skipped {N['skipped']}.")
A('- **Strongest links for the new pieces** (two-way score): eye-like sensing #285 (6.4), prism coatings #81 (5.2), recapture #119 (5.2), HSYLCTL1 (5.1), prism stack #7 (4.9), batteries #269 (4.8), pixels #113 (4.5). The C<M<P grading knob is a rule and links to nothing by design.\n')
A('## 3. Sims and tests (9 new, built and kept in STEP4-SIM-LIBRARY)\n')
A(f"Library now holds {len(REG['sims'])} registered sims; the full test suite (9 test groups, incl. the new T5) passes.\n")
A('| Sim | Worst | Mid | Best | Unit | Verdict |\n|---|---|---|---|---|---|')
for k,v in S.items: A(f"| {k} | {v['worst']} | {v['mid']} | {v['best']} | {v['unit']} | {v['verdict']} |")
t=S['transparent_airframe_74']['table']
A('\n**Clear materials vs airframe metals** (public handbook orders; plate mass is for equal stiffness):\n')
A('| Material | Specific strength vs Al | Plate mass vs Al | Toughness K_IC (MPa·√m) | Light through | Note |\n|---|---|---|---|---|---|')
for k,v in t.items: A(f"| {k} | {v['spec_strength_vs_Al']} | {v['plate_mass_vs_Al(stiffness)']} | {v['K_IC']} | {v['transmit']} | {v['note']} |")
r=S['electric_range_74']['range_km']
A('\n**Range by energy carrier, light aircraft, first order** (energy numbers from the  fuel study; before reserves; needs_sim for real airframes):\n')
A('| Carrier | Worst km | Mid km | Best km | Flame? |\n|---|---|---|---|---|')
for k,v in r.items: A(f"| {k} | {v[0]:,} | {v[1]:,} | {v[2]:,} | {'yes' if 'burns' in k else 'no'} |")
w=S['flameless_ir_74']['W_m2']
A('\n**Surface heat (excess radiance per m², public temperature orders):** '+'; '.join(f"{k} {v[1]:,} W/m² mid" for k,v in w.items)+'. A flameless drive cuts the per-m² glow to about 1–3% of a hot exhaust, but the heat does not disappear: fuel cells reject roughly as much heat as they make power (about 200 kW of heat on a 200 kW drive), through larger, cooler radiators. That is the honest version of "heat is gone or mostly".\n')
A('## 4. Physics honesty\n')
A('- **See-through airframes:** clear monolithic materials (polycarbonate, acrylic, glass, sapphire, ALON, spinel) have roughly 0.03–0.12× aluminium\'s toughness; ceramics are heavy and size-limited; polycarbonate is tough but soft and 1.3× the mass of aluminium for equal stiffness. A transparent glass-fibre composite gets ~1.0× aluminium specific strength but ~0.6× toughness, ~75% light and haze. CFRP stays lighter (0.56×). **Verdict:** whole clear primary airframe FAILS today; clear panels, canopies, floors and small drone shells PASS.')
A('- **Camera/display skins:** they only look right from limited angles (one view direction serves about 0.2–7% of all directions unless a multi-view/light-field display is used), they lose to bright daylight sky (5–10k nits vs 1.5–5k nit panels), they cost ~240 W/m² at match, and lag shows as image error (0.2° mid). Heavy prior art. **Verdict:** PARTIAL; good for fixed-viewer civilian uses.')
A('- **Prism routing:** the coated prisms/mirrors pass 58–95% of the light around a blind spot, but over a narrow field only (public ray-optics cloaks work over a few degrees). **Verdict:** PASS for A-pillars, corners and blinds.')
A('- **Flameless engine:** see the heat table above. Batteries give ~14× less range than burning fuel at mid; H2 fuel cell sits between (~1,600 km mid). **Verdict:** PASS for drones, trainers, short hops, quiet urban craft; long range needs H2 or a hybrid.')
A('- **Engine-area decoy device:** MILITARY-ONLY. Concept named only (S-C3). Not modelled, no design and no recipe, by policy.\n')
A('## 5. Prior art to check (public examples from general knowledge; verify in the prior-art phase)\n')
A('- Adaptive / optical camouflage: retro-reflective projection camouflage (Tachi lab, ~2003); BAE Adaptiv IR tiles (2011); Mercedes F-Cell "invisible car" LED stunt (2012); lenticular "Quantum Stealth" sheets (2019).')
A('- See-through vehicle parts: Land Rover "transparent bonnet" (2014); camera/OLED see-through A-pillar concepts and patents (many automakers).')
A('- Ray-optics cloaks: "Rochester cloak" four-lens design (2014).')
A('- Transparent aircraft: Airbus transparent-cabin concept (2011); windowless display-cabin bizjet concepts; ALON/spinel transparent armour (commercial).')
A('- Electric/flameless flight: certified electric trainer (Pipistrel Velis Electro, 2020); eVTOL makers; hydrogen fuel-cell flight demos (2020s).')
A('- **What may be the:** the specific combination of the coated multi-prism routing (#81/#82/#97) with camera-display skins, through-pass health checks (#292) on clear panels, and Syldrun power/heat rerouting with waste-heat reuse on a flameless distributed drive. Novelty is OPEN until the prior-art search.\n')
A('## 6. Worth-it verdicts per piece (tiers C → M → P; C least, P best)\n')
A('| Piece | Civilian use | Commercial (C, least spec) | Military (M, mid) | Private (P, best spec) | Commercial value | Filing value | Risk | Worth it? |\n|---|---|---|---|---|---|---|---|---|')
rows=[
('1. Clear panels / canopies / floors (#317, HSTLCLR1)','tour aircraft, eVTOL floors, RV/vehicle roofs, drone shells','polycarbonate or acrylic panels, 0.3–1 m²','civilian twin only; military airframes = S-C4 SEALED','ALON/spinel or index-matched composite panels, 1–4 m², with #292 crack check','MEDIUM','MEDIUM (combo with #292 health check)','LOW–MED (certification)','**YES, civilian panels**'),
('2. Whole see-through airframe','none practical today','small clear-shell drone, 0.25–2 kg','S-C4 SEALED, keep out of filings','clear composite drone up to ~25 kg','LOW','LOW','HIGH (strength, toughness)','**NO as an airframe; YES as small drones only**'),
('3. Prism / periscope light routing (HSTLPRISM1)','A-pillar and corner see-through, wildlife and film blinds','2–4 surface periscope kit','military concealment use = S-C1 SEALED','8–12 surface coated multi-prism route with the #81 coatings','MEDIUM','MEDIUM (the coatings + routing)','LOW','**YES, civilian**'),
('4. Camera + display skin (HSTLCAM1)','vehicle blind spots, building facades hiding boxes/towers, wildlife blinds, film sets','single-view panel, 1–10 m², 1.5k nits','military cloaking = S-C1 SEALED, keep out of filings','multi-view/light-field panel, 10–100 m², 5k nits, Syldrun-timed','MEDIUM','LOW–MED (heavy prior art)','MED (export screening)','**YES, civilian only**'),
('5. Flameless engine (HSTLENG1)','quiet drones, trainers, urban air taxis, short hops','battery drone 0.25–25 kg, 20–35 min','civilian twin only; signature uses = S-C2 SEALED','H2 fuel cell + battery hybrid, 6–8 motors, ~1,600 km mid','HIGH market, crowded','MEDIUM (the Syldrun reroute + heat reuse)','LOW (civilian)','**YES, civilian**'),
('6. Heat gone or mostly (HSTLHEAT1)','cabin heat, de-icing, battery warming from waste heat','motor-heat reuse ~30%','military heat masking = S-C2 SEALED, keep out of filings','fuel-cell + motor heat reuse up to ~60%, PCM buffer 90–360 kg/h of motor heat','MEDIUM','MEDIUM','LOW civilian / HIGH military','**YES as heat reuse; masking SEALED**'),
('7. Engine-area decoy device','none','—','**MILITARY-ONLY, S-C3 SEALED, named only, no design**','—','n/a (keep secret)','**NONE: keep out of filings**','HIGH (ITAR, secrecy order)','**SKIP for now; sealed for the factory later**'),
('8. Distributed motors + Syldrun reroute ()','drones, eVTOL, RV sections','4 motors','civilian twin only','8 motors + H2 extender','MEDIUM','MEDIUM','LOW','**YES**'),
]
for x in rows: A('| '+' | '.join(x)+' |')
A('\n**Options and sizes (plenty, per  rule):** drones 0.25 / 2 / 25 kg; light aircraft 2-seat trainer / 4–6 seat air taxi / 9–19 seat commuter (battery, H2 fuel cell, or battery+H2 hybrid; HVO hybrid kept as a burning-fuel fallback); clear panels 0.3 / 1 / 4 m² in polycarbonate, acrylic, glass laminate, index-matched composite, ALON or spinel; display skins 1 / 10 / 100 m² single-view or multi-view; prism routes 2 / 4 / 8 / 12 surfaces, coated or uncoated; heat reuse 0 / 30 / 60%, with or without a PCM buffer.\n')
A('## 7. Civilian-safe vs secret / skip\n')
A('- **Civilian-safe (filing candidates after prior art):** clear panels with #292 health check; small clear-shell drones; prism/periscope blind-spot routing; camera-display skins for vehicles, buildings and blinds; flameless electric / fuel-cell distributed drive with Syldrun reroute; waste-heat reuse loop.')
A('- **Keep secret, keep out of every filing (sealed S-C, named only):** S-C1 military cloaking/adaptive camouflage; S-C2 military heat-signature masking; S-C4 see-through military airframes. Release path: the factory later ().')
A('- **Skip (no work now):** S-C3 engine-area decoy device — military-only, concept named only, no design, no sim.')
A('- **Export / secrecy flag:** signature reduction and IR countermeasures are typically ITAR (USML Cat. VIII/XIII-type) or EAR 600-series territory; even a civilian filing could draw a secrecy-order review (35 USC 181). Questions added to counsel\'s Dec 7 list. Civilian-only license terms per  preference.\n')
A('## 8. New sealed choices (optional ideas, NOT picked; the to accept or decline)\n')
A('- **#57** See-through A-pillar / blind-spot kit for trucks, RVs and the #305 road sections (camera-display or coated-prism periscope).')
A('- **#58** Clear floor/canopy panels for small eVTOLs, tour aircraft and drones with the #292 crack/health check run by Syldrun.')
A('- **#59** Flameless distributed-electric drone/light aircraft: 6–8 motors, Syldrun reroute, H2 fuel-cell range extender.')
A('- **#60** Waste-heat reuse loop on electric/fuel-cell aircraft (cabin, de-icing, battery warming; ~63 kW mid on a 200 kW drive).')
A('- **#61** Camera-fed "show what\'s behind" display skins for buildings, utility boxes, blind corners, wildlife and film blinds.\n')
A('## 9. Checks\n')
A('- Backups and checksums at the start and end (PPA-17, PPA-18 and filing packet SHA256 all OK; protected tree 124/124; claims v9–v11 unchanged). Filed packets untouched. Files 600, folders 700.')
A('- Inclusion matrix: `INCLUSION-MATRIX-.md`. Sim coverage: `SIM-COVERAGE-.md`. Combine data: `step4/`. Snapshot tarball in this folder.')
A('- Nothing filed, sent, paid or published. PPA-19 stays on hold until it is full.\n')
open(R+'RESULTS-.md','w').write('\n'.join(L))
css='<style>body{font-family:DejaVu Sans,Arial;font-size:10px;margin:18px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #999;padding:3px;vertical-align:top}th{background:#eee}h1{font-size:17px}h2{font-size:13px;margin-top:14px}</style>'
open(R+'t.html','w').write('<html><head><meta charset="utf-8">'+css+'</head><body>'+markdown.markdown('\n'.join(L),extensions=['tables'])+'</body></html>')
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={R}RESULTS-.pdf','file://'+R+'t.html'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL,timeout=120); os.remove(R+'t.html')
# inclusion matrix + sim coverage
M=['# INCLUSION MATRIX –\n','| Idea | The words (verbatim) | Earliest id/date | Where included | Sims/tests | Status | PUBLIC | Wording fixes |','|---|---|---|---|---|---|---|---|',
'| see-thru craft | "They could possibly be see thru" | S-B   (sealed);   | #317, HSTL317, HSTLCLR1 | transparent_airframe_74, drone_endurance_74; T5 | PARTIAL (panels pass, airframe fails) | materials PUBLIC | none |',
'| new way of making jets/planes/drones | "" |  | #317, HSTL317 | electric_range_74, redundancy_74 | PARTIAL / needs_sim real airframes | electric aircraft PUBLIC | none |',
'| prism tech | "Then with prism tech" |  (prism #7 from 8 Nov) | HSTLPRISM1, #7/#81/#82/#97 | prism_route_74 | PARTIAL/PASS civilian | ray-optics cloak PUBLIC | none |',
'| cams project and vanish | "" |  | HSTLCAM1, #111–#113; military use S-C1 sealed | adaptive_skin_74 | PARTIAL | adaptive camouflage PUBLIC | none |',
'| mask heat signatures | "even mask heat signatures way better" | S-B ;  | S-C2 SEALED (named only); civilian HSTLHEAT1 | flameless_ir_74, waste_heat_74 (civilian only) | SEALED / civilian PASS | — | none |',
'| device to fool heat seekers | named only (S-C3) |  | S-C3 SEALED | ir_decoy_74 = not modelled by policy | SKIP / SEALED | — | none |',
'| engine without burning fuel | "" |  | HSTLENG1, HENOPT1, #269 | electric_range_74, flameless_ir_74 | PARTIAL (range) | PUBLIC base | none |',
'| heat gone or mostly | "so the heat is gone or mostly" |  | HSTLHEAT1, #106, #119 | flameless_ir_74, waste_heat_74 | PASS as reduced/reused heat; "gone" not possible (2nd law) | — | none |',
'| keep C M P, dangerous M in secrets, own factory | "..." |   | HTIERSEC1, sealed S-C, TS pointer | rule (no sim) | IN FORCE | — | none |',
'| C<M<P grading | "." |   | HTIERGRADE1, results §6 | rule (no sim) | IN FORCE | — | none |']
open(R+'INCLUSION-MATRIX-.md','w').write('\n'.join(M)+'\n')
C=['# SIM COVERAGE \n','| Idea id | Sim | Test |','|---|---|---|']
for s in [x for x in REG['sims'] if x.get('added')=='']: C.append(f"| {', '.join(s['serves'])} | {s['function']} | test_simlib T5 |")
C.append('\nGaps found and added: 9 (all of the above were missing before this run). SKIPPED-AND-LOW-RANKED: '+f"{D['lowq_cycled_back']:,} low pairs cycled back into the queue; {D['neg_pairs_unordered']:,} physics-flagged pairs kept out with scores in step4/.")
open(R+'SIM-COVERAGE-.md','w').write('\n'.join(C)+'\n')
print('done')
