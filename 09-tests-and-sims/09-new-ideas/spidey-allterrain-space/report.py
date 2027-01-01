import json,subprocess,os,markdown,sys
R='/workspace/legal/09-new-ideas/spidey-allterrain-space-/'
X=json.load(open(R+'sims/SIMS--RESULTS.json')); N=X['new']
D=json.load(open(R+'step4/sims/SUPERMAX--RESULTS.json'))
NU=json.load(open('/workspace/legal/nuclear-private/step4-nuclear-/NUCLEAR-STEP4--PRIVATE-RESULTS.json'))
L=[];A=L.append
gp=N['ground_pressure_78']['kits']; fl=N['float_kit_78']; sl=N['slope_78']; ob=N['obstacle_78']['by_mode']; cl=N['climate_78']
sh=N['space_shapes_78']; sp=N['spin_ring_78']; ar=N['arm_reach_78']; dv=N['space_dv_78']; hy=N['hybrid_59_61_78']; hs=N['hybrid_skin_load_78']; sx=N['section_hybrid_78']; rd=N['sec_redundancy_78']
A('# Spidey all-terrain kits, space version, all shapes and the #59+#61 hybrid (–)\n')
A('PRIVATE.  (America/Los_Angeles). Sole inventor the project, 100% the. Nothing filed, sent or paid. No claims, no drawings yet (claims last). Sims are first-order public physics, not proof; unknowns are marked **physical test needed**. Military pieces are SEALED and named only. Nuclear is named only.\n')
A('Tiers are listed C, M, P and graded **C least, M middle, P best** (); the owner can make exceptions.\n')
A('## The words (verbatim, logged first with a backup)\n')
A('- **Card answer ():** "" — #53–#61 are now PICKED = the (#53–#56 tsunami row #316; #57–#61 row #317).')
A('- ** ():** "?"')
A('- ** ():** ""')
A('- ** ():** ""')
A('- ** ():** "."')
A('- ** ():** ""\n')
A('**Hybrid interpretation (the, confirmed ):** "61km" is the label for the **#59 flameless multi-motor craft with the H2 fuel-cell range extender, combined with #61** ("the two added up to 61"). It is not a distance.\n')
A('## 1. Added first (the pieces pulled in)\n')
A('- **#305 family note** (no duplicate row, ): all-terrain quick-attach kits K1–K8, climate packs, hybrid, military plan. **New row #318**: spidey space version + all-shapes sweep. **Sealed line S-D** (military spidey variants, named only) + S-C3 placeholder.')
A('- **The pieces pulled in:** #305 hex spider and F4 multi-section option (wheeled road sections, fold-out legs and outriggers, ~112 t over 6 sections; walker legs #28 stay declined); #1 SPLITBAY levelling/split; #148 split/rejoin; #153 container-as-rack; #262 inflate + snake; #258 stacked cups; #7/#82 prisms; #97 coatings; #264 cable family (superlink, H-connect, shield); #269 batteries; #302 ask-first; HSYLCTL1;  redundancy and reroute; / fuel study (HENOPT1); stealth #317; tsunami #316 shapes; materials §2 and the 43-item register (pointers only); picks #1–#27, #29–#33, #40–#61.')
A('- **16 new the knobs:** HSPYKIT1, HSPYOCEAN1, HSPYSWAMP1, HSPYSNOW1, HSPYSLOPE1, HSPYOBST1, HSPYCLIM1, HSPYSPACE1, HSPYOUTLAW1, HSPYSHAPES1, HSPYDETACH1, HHYB5961, HMILREADY1, HMILPOL2 (), HSC3ACK1, plus sealed pointer SEAL-SD.\n')
A('## 2. Step-4 combine (both ways, ALL the stuff)\n')
A(f"- **Items:** {D['n_items']:,} (all {D['n_rows']} master rows incl. new #318, 13 §2 materials, 43 register pointers, {D['n_knobs']} knobs, {D['n_picks']} picks, HSYLCTL1, private pointers, {D['n_public']} PUBLIC items).")
A(f"- **Pairs:** {D['pairs_total']:,} both ways; skipped **{D['skipped']}**; {D['asym_pairs']:,} differ from their reverse. New – knob pairs: {D['_pairs_new']:,}.")
A(f"- **Old pairs** changed by half a link or more: {D['changed_old_pairs']:,}; revived {D['revived']:,}; still low {D['still_low']:,}; physics-flagged {D['neg_pairs_unordered']:,} (never lifted); cycled back to the queue {D['lowq_cycled_back']:,}.")
A(f"- **Verbatim inclusion audit:** {D['msgs']:,} entries, day one ({D['first_msg']}) through ; mean coverage {D['mean_cov']}; {D['flagged']} flagged (same chat/link lines as earlier runs; no invention gaps). Rows in combine: {D['rows_in_combine']}/{D['n_rows']}.")
A(f"- **Nuclear private run (conceptual, counts only):** {NU['ordered_pairs_both_ways']:,} pairs both ways, skipped {NU['skipped']}.\n")
A('## 3. Tests and sims\n')
A(f"- **New sims built and kept (STEP4-SIM-LIBRARY, `*_78`):** 17 — 14 PASS (most with limits), 2 PARTIAL (spin ring, flameless section), 1 SEALED (military, named only). Registered library sims now **{X['all_registered_rerun']}**, all re-run with 0 errors; library test suite OK. Everything new was simmed before finishing ().\n")
A('## 4. All-terrain quick-attach kits (preferred over separate versions)\n')
A('One section on site ~28 t mid (26–30 t). Soil limits (mid): dry firm 300 kPa, stiff clay 150, soft/wet 60, mud 25, swamp/peat 10, packed snow 35, fresh deep snow 6.\n')
A('| Kit | Kit mass t (w/m/b) | Payload lost (mid) | Attach min (w/m/b) | Ground kPa (w/m/b) | Good on (mid) |'); A('|---|---|---|---|---|---|')
for k,v in gp.items: A(f"| {k} | {'/'.join(str(x) for x in v['kit_t'])} | {v['payload_loss_t_mid']} t ({v['payload_loss_pct_mid']}%) | {'/'.join(str(x) for x in v['attach_min'])} | {'/'.join(str(x) for x in v['kPa'])} | {', '.join(v['mid_OK_on'])} |")
A(f"| K7 winch/anchor kit | ~1.0 (est.) | ~5% | 20–40 | — | grades past traction limit (physical test needed) |")
A(f"| K8 float/pontoon kit | {fl['worst'][1]}/{fl['mid'][1]}/{fl['best'][1]} | ~{round(100*fl['mid'][1]/19.2)}% | 30–60 (inflatable faster) | floats | water; {fl['mid'][0]} m³ pontoons mid; ~{fl['mid'][2]} km/h in water |")
A('')
A(f"- **Ocean / sea:** single section ~sea state 2 (waves ≤0.5 m); 2–3 joined ~SS3; joined 6-section hex raft ~SS3–4 (≤1.25–2.5 m). **Open-ocean transit FAILS** — ship it on a barge. Tank test needed.")
A(f"- **Swamp / peat:** mats K5 give {gp['K5 self-laid mats (arms lay/leapfrog)']['kPa'][1]} kPa mid, just above the 10 kPa peat limit — passes only at best or with mats + part-float (K5+K8). **Fresh deep snow FAILS** every kit except mats at best (pack a trail first).")
A(f"- **Inclines:** drivable/walkable grade {sl['worst']}/{sl['mid']}/{sl['best']}° (limited by traction, not tipping). Tip-over: {sl['tip_no_outriggers_deg']}° without outriggers, {sl['tip_over_deg'][1]}° with 7 m outriggers. Working/lifting on a slope only to the leg-levelling limit (~{sl['work_level_deg'][2]}–{sl['work_level_deg'][0]}°). Steeper: K7 winch/anchor, physical test needed.")
A(f"- **Obstacles (step / gap, mid):** wheels {ob['wheels (r 0.5 m)']['step_m'][1]} m / {ob['wheels (r 0.5 m)']['gap_m'][1]} m; track pods {ob['track pods (K3)']['step_m'][1]} / {ob['track pods (K3)']['gap_m'][1]} m; fold-out legs walking {ob['fold-out legs walking (#305 + pick #11)']['step_m'][1]} / {ob['fold-out legs walking (#305 + pick #11)']['gap_m'][1]} m; two joined sections bridging 4–8 m gaps (structure needs sim + test); trunk arm (pick #13) clears debris. Legs beat wheels for steps.")
A(f"- **Climates (per section):** heating at −50 °C {cl['best']}–{cl['worst']} kW (mid {cl['mid']}); cooling at +55 °C in sun {cl['cooling_kW_thermal'][2]}–{cl['cooling_kW_thermal'][0]} kW thermal ({cl['cooling_kW_electric'][2]}–{cl['cooling_kW_electric'][0]} kW electric). About 0.3–1.6% of a 64.5 MWh section per day. Arctic: heated batteries below −20 °C, arctic hydraulic oil. Desert/dust: IP6X, cyclone pre-filters, reflective #97 skin. Tropical: dehumidify, conformal coat. Salt: C5/CX coatings, duplex/stainless, anodes. Altitude: air is 67% at 4,000 m, so diesel derates ~30% unless turbo-compensated; electric drive does not derate; fans need ~1.5× flow.")
A(f"- **Redundancy ():** detach-and-reconnect with Syldrun reroute: job loss {rd['worst']} (6 need 5, 5% faults) / {rd['mid']} (6 need 4, 2%) / {rd['best']} (12 need 8, 1%). A spare section matters most.\n")
A('**Kit tiers (C least → P best), at every size (1 section, 2–3 joined, 6-section hex ring, 12 = two rings):**\n')
A('- **C:** tyres + K1 outrigger pads + K2 swamp/mud pads + K4 snow skis; basic climate pack (−30 to +45 °C); float only for rivers/lakes. Firm ground, mud, packed snow, ≤~24° grades.')
A('- **M:** C plus K3 track pods, K6 rock/mountain feet, K7 winch/anchor, full −50 to +55 °C pack with dust/salt/altitude. Military deltas are sealed (S-D1/S-D2, named only).')
A('- **P:** every kit K1–K8, universal quick-coupler feet, leapfrog mats, hex raft mode, spare sections, all climates with electric (no-derate) drive, any size. Best ground pressure (~7 kPa with mats at best) and best redundancy.\n')
A('## 5. Space version: all shapes ranked (: "try all designs from everything I have")\n')
A(f"Per 100 m³ pressurized module, 4.5 m fairing: exposed area sphere {sh['area_m2']['sphere']} m² (but {round(2*(3*100/(4*3.14159))**(1/3),1)} m wide, too big for 4.5 m), cylinder {sh['area_m2']['cylinder']} m², single hex prism {sh['area_m2']['hex prism single']} m², **hex prism in a 7-cluster {sh['area_m2']['hex prism in 7-cluster (exposed)']} m²** (shared walls). Shield mass at 5/10/20 g/cm²: hex cluster {'/'.join(str(x) for x in sh['shield_t']['hex prism in 7-cluster (exposed)'])} t vs single cylinder {'/'.join(str(x) for x in sh['shield_t']['cylinder'])} t (~39% less).\n")
A('| Rank | Shape | Score |'); A('|---|---|---|')
for i,(s,k) in enumerate(N['space_rank_78']['ranked'],1): A(f'| {i} | {k} | {s} |')
A('\nScore weights are assumptions (shielding 3, detach/reconnect 2, arms 2, fairing fit 1, ports 1, spin 1, maturity 1). The cupola, bumper nose and stacked-cup hull rank low **as whole hulls** but are good **add-ons** to the top shape. The Outlaw Star-style grappler-arm ship (the example, design reference only, nothing copied) works best as an arm kit on the hex cluster.\n')
A(f"- **Arms:** work sphere per arm {ar['worst']}/{ar['mid']}/{ar['best']} thousand m³ (reach 10/17.6/30 m; arm 1.2/1.8/3.0 t). Canadarm2-class arms move ~116 t in microgravity (public).")
A(f"- **Detach/reconnect:** ports per module 2 (cylinder) / 6 (hex sides) / 8 (hex sides + ends), public IDSS-class androgynous ports (~0.35 t each), ~30 min dock mid. Every undock is an irreversible move, so Syldrun asks first (#302).")
A(f"- **Spin gravity:** Mars-g (0.38 g) hex ring radius {sp['worst']} m at 4 rpm / {sp['mid']} m at 3 rpm; 1 g needs {sp['best']} m at 2 rpm (fails near term). Floor gravity drops ~13% at mid-side on a hexagon. PARTIAL.")
dvk=dv['delta_v_km_s']
A('- **Propulsion (delta-v km/s, worst 30 t dry+10 t prop / mid 25+20 / best 20+40):** '+'; '.join(f"{k} {'/'.join(str(x) for x in v)}" for k,v in dvk.items)+f". Electric at 50/100/200 kW takes about {'/'.join(str(int(x)) for x in dv['electric_days_per_km_s'])} days per km/s; solar array {'/'.join(str(x) for x in dv['solar_array_t_for_power'])} t. Best combo: electric cruise + small chemical stage for docking and fast moves. Nuclear options: named only (sealed track).\n")
A('**Space tiers (C least → P best):**\n')
A('- **C:** single hex-prism or inflatable module, 1 arm, 2–6 ports, chemical only (~0.9–1.9 km/s).')
A('- **M:** 3–4 hex-prism cluster, 2 grappler arms, electric + chemical, doubled Syldrun. Military servicer variant sealed (S-D3, named only).')
A('- **P:** 7-hex cluster with water corner-tank shield, 2 forward grappler arms + trunk arm + legs-as-arms + gecko pads (space spider mode), 8 ports per module, swap propulsion section, optional Mars-g hex spin ring.\n')
A('**Land/sea shapes ranked:** '+'; '.join(f'{i}. {k}' for i,(s,k) in enumerate(N['landsea_rank_78']['ranked'],1))+'. Top: the box section with fold-out legs plus a curved #316-shape bow kit for water; joined hex raft best for water work.\n')
A('## 6. Hybrid engines ("61km" = #59 + #61, the confirmed meaning)\n')
A(f"2 t light flameless craft, 35% of mass for energy, L/D 15; cruise {hy['P_cruise_kW']} kW, climb {hy['P_climb_kW']} kW. Fuel-cell system 0.5 / 1 / 2 kW/kg (worst/mid/best).\n")
A('| Setup | Range km (w/m/b) |'); A('|---|---|')
A(f"| Battery only (earlier figure) | {hy['battery_only_km']} |")
A(f"| H2 fuel cell, ignoring stack mass (earlier 1,588 figure) | {hy['h2_ideal_no_stack_km']} |")
A(f"| H2 only, stack sized for climb | {'/'.join(str(x) for x in hy['h2_only_with_stack_km'])} |")
A(f"| **Hybrid: fuel cell for cruise + battery for climb** | **{hy['worst']}/{hy['mid']}/{hy['best']}** |")
A('| Burning fuel (for comparison, has flame) | 4,484 mid (unchanged) |')
A(f"\n- Correction: the earlier 1,588 km left out the fuel-cell stack mass. With it, the hybrid gives {hy['worst']}/{hy['mid']}/{hy['best']} km. It beats H2-only when fuel cells are heavy (worst/mid) and loses slightly when they are light (best: {hy['h2_only_with_stack_km'][2]} km). About 3–4× battery-only. Two sources let Syldrun reroute if one fails.")
A(f"- The #61 camera-display skins on the craft cost {hs['best']}/{hs['mid']}/{hs['worst']}% of range for 1/4/10 m² lit.")
A(f"- **Spider section hybrid:** flameless (battery + H2) {sx['worst']}/{sx['mid']}/{sx['best']} MWh usable per section vs diesel hybrid 64.5 and HVO 68.5 (~4–5× less). PARTIAL: use flameless where quiet or no exhaust matters, burning hybrids for remote heavy work; swap sections (pick #31) close the gap.")
A('- **Tiers:** C = battery + heavy fuel cell (~1,010 km); M = mid fuel cell (~1,200 km); P = light fuel cell, the choice of hybrid or H2-only (~1,290–1,390 km), plus waste-heat reuse (#60).\n')
A('## 7. Military: sealed, file-ready (named only here)\n')
A('- **SEALED LINE S-D** (new): S-D1 hardened all-terrain sections, S-D2 amphibious/ship-to-shore, S-D3 military space servicer with grappler arms, S-D4 signature-managed spidey, S-D5 control-layer hardening. File-ready packet (spec, drawings list, tests, claim-concept outline; claims last) is in the sealed folder only. Kept out of filings unless decision open.')
A('- **Time-pressure plan:** everything stays ready to go into one filing fast if the owner can\'t fund secret production: prior-art check → drawings → claims last → counsel export/CJ check → file on the go.')
A('- **S-C3 heat-seeker decoy:** concept and name only, a placeholder for licensed defense partners. No design, recipe, parameters or sim (accepted ).')
A('- **The release policy ()** is logged and added to the military rules (HMILPOL2) and counsel\'s list.')
A('- **counsel, Dec 7:** export and secrecy questions added for space, amphibious and all-terrain military variants (ITAR Cat. VII/XV vs EAR 600-series/9A515, CJ requests, 35 USC 181, 28 USC 1498, holding file-ready packets privately, the Outlaw Star name).\n')
A('## 8. Physical tests needed (no invented numbers)\n')
A('Soil-bin sinkage and traction per kit; tilt table and slope course; step/gap course and bridging-joint loads; tank test of a pontoon section and the hex raft (sea-state limits); climate chamber −50/+55 °C with dust and salt fog; coupler cycle life; real fuel-cell system kW/kg; common-cause faults on the shared bus; arm air-bearing table, docking rig, thermal-vacuum for the space modules.\n')
A('## 9. New sealed choices #62–#72 (optional ideas, NOT picked; the to accept or decline)\n')
for l in open('/workspace/legal/09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md',encoding='utf-8'):
    if l[:3] in ('62.','63.','64.','65.','66.','67.','68.','69.','70.','71.','72.'): A('- **#'+l[:2]+'** '+l[4:].strip)
A('\n## 10. Checks\n')
A('- Backups and checksums at the start and end (PPA-17, PPA-18 and filing packet SHA256 all OK; protected tree 124/124; claims v9–v11 unchanged). Filed packets untouched. Files 600, folders 700, umask 077.')
A('- Inclusion matrix `INCLUSION-MATRIX-.md`, sim coverage `SIM-COVERAGE-.md`, skipped list `SKIPPED-AND-LOW-RANKED-.md`, combine data in `step4/`, snapshot tarball in this folder.')
A('- Nothing filed, sent, paid or published. PPA-19 stays on hold until it is full.\n')
open(R+'RESULTS-.md','w').write('\n'.join(L))
css='<style>body{font-family:DejaVu Sans,Arial;font-size:10px;margin:18px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #999;padding:3px;vertical-align:top}th{background:#eee}h1{font-size:16px}h2{font-size:13px}</style>'
open(R+'t.html','w').write('<html><head><meta charset="utf-8">'+css+'</head><body>'+markdown.markdown('\n'.join(L),extensions=['tables'])+'</body></html>')
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={R}RESULTS-.pdf','file://'+R+'t.html'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL,timeout=120); os.remove(R+'t.html')
M=['# INCLUSION MATRIX –\n','| Idea | The words (verbatim) | Earliest id/date | Where included | Sims/tests | Status | PUBLIC | Wording fixes |','|---|---|---|---|---|---|---|---|',
'| picks #53–#61 | "Yes to all, #53 to #61" | card  | sealed file + master #316/#317 | prior sims (_72/_74) | PICKED = the | — | none |',
'| quick attachments all terrain | "" |   | #305 note, HSPYKIT1, K1–K8 | ground_pressure_78; T6 | PASS w/ limits | crane mats/tracks PUBLIC | none |',
'| ocean | "including ocean" |  | HSPYOCEAN1, K8 | float_kit_78 | PASS sheltered; FAIL open ocean | pontoons PUBLIC | none |',
'| swamp, mud, snow | "swamp, mud, snow" |  | HSPYSWAMP1, HSPYSNOW1 | ground_pressure_78 | PASS mud/packed snow; swamp/deep snow limited | — | none |',
'| inclines, bad rocks, mountains | "inclines, bad rocks and mountains" |  | HSPYSLOPE1, K6/K7 | slope_78 | PASS to ~24–40°; steeper physical test | — | none |',
'| obstructions | "" |  | HSPYOBST1 | obstacle_78 | PASS | — | none |',
'| all climates | "And all climates please 🙏" |  | HSPYCLIM1 | climate_78 | PASS | — | none |',
'| space version, best shapes | "" |  | #318, HSPYSPACE1 | space_shapes_78, space_rank_78, spin_ring_78, space_dv_78 | PASS (spin PARTIAL) | modules PUBLIC | none |',
'| Outlaw Star grappler arms | "include the outlaw star concept ... spaceship thst has grappler arms" / "The outlaw was one example" | ,  | HSPYOUTLAW1 | arm_reach_78, space_rank_78 | PASS as arm kit | arms PUBLIC; anime = reference only | none |',
'| all designs from everything | "" |   | HSPYSHAPES1 | space_rank_78, landsea_rank_78 | DONE (15 + 10 shapes) | public/expired shapes flagged | none |',
'| detach and reconnect | "" |  | HSPYDETACH1, #148 | dock_78, sec_redundancy_78 | PASS | IDSS PUBLIC | none |',
'| hybrid "61km" | "" / "" | ,  | HHYB5961 | hybrid_59_61_78, hybrid_skin_load_78, section_hybrid_78 | PASS (craft) / PARTIAL (section) | — | "61 km" read as the label for #59+#61, not a distance |',
'| military ready + secrets | "Include all military things, heat seeker ... " |  | HMILREADY1, S-D | mil_sealed_78 | SEALED | — | none |',
'| heat seeker ok | "And heat seeker is ok 👍" |  | HSC3ACK1, S-C3 | not modelled by policy | SEALED name only | — | none |',
'| release policy | "" |   | HMILPOL2, counsel list | rule | IN FORCE | — | none |']
open(R+'INCLUSION-MATRIX-.md','w').write('\n'.join(M)+'\n')
REG=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
C=['# SIM COVERAGE \n','| Idea id | Sim | Test |','|---|---|---|']
for s in [x for x in REG['sims'] if x.get('added')=='']: C.append(f"| {', '.join(s['serves'])} | {s['function']} | test_simlib T6 |")
C.append('\nGaps found and added: 17 (none of these sims existed before this run).')
open(R+'SIM-COVERAGE-.md','w').write('\n'.join(C)+'\n')
open(R+'SKIPPED-AND-LOW-RANKED-.md','w').write(f"# SKIPPED AND LOW-RANKED \n\nSkipped pairs: {D['skipped']}. Low-ranked (bottom 2%, two-way score <= {D['low_threshold']}): {D['lowq_cycled_back']:,} pairs cycled back into the queue. Physics-flagged pairs never lifted: {D['neg_pairs_unordered']:,}. Still low after bridging: {D['still_low']:,}. Low-ranked shapes are listed with scores in RESULTS §5.\n")
open(R+'NO-MISSES-AUDIT-.md','w').write(f"# NO-MISSES AUDIT \n\nMessages checked: {D['msgs']:,} (day one {D['first_msg']} through ). New since last run: card answer #53–#61, , , , ,  — ideas found 13, instructions 5, all included (matrix). Already correct: all earlier. Fixed mismatches: 1 (earlier 1,588 km H2 figure left out stack mass; corrected in §6). Newly added: row #318, #305 note, 16 knobs, 17 sims. Flagged (chat/link only, same as earlier runs): {D['flagged']}. Rows in combine {D['rows_in_combine']}/{D['n_rows']}.\n")
open(R+'SAFE-SUMMARY-.md','w').write('# Safe summary \n\nAll-terrain kits, space version (all shapes ranked; hex cluster best), and the #59+#61 hybrid were added, combined both ways with all the items, and simmed. Military items sealed and named only. Nothing filed or sent.\n')
print('done')
