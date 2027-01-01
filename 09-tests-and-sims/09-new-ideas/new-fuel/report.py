import json,subprocess,os,markdown,re
R='/workspace/legal/09-new-ideas/new-fuel-/'
X=json.load(open(R+'sims/SIMS--RESULTS.json')); N=X['new']
D=json.load(open(R+'step4/sims/SUPERMAX--RESULTS.json'))
NU=json.load(open('/workspace/legal/nuclear-private/step4-nuclear-/NUCLEAR-STEP4--PRIVATE-RESULTS.json'))
FR=N['fuel_rank_85']; T=FR['table']; SE=N['section_energy_85']['by_option']; CR=N['craft_59_61_85']; DR=N['drone_85']; VE=N['vehicle_85']; SH=N['ship_carrier_85']; IB=N['island_base_85']['detail']; SF=N['solar_to_fuel_85']['detail']; GS=N['gate_store_85']['kept_pct']; SP=N['space_power_85']['detail']; RC=N['recapture_85']['detail']; MW={str(k):v for k,v in N['mwir_fraction_85']['by_T'].items}
L=[];A=L.append
A('# New fuel and best fuel/power combos for all the platforms (, row #319)\n')
A('PRIVATE.  (America/Los_Angeles). Sole inventor the project, 100% the. Nothing filed, sent or paid. No claims or drawings yet (claims last). Sims are first-order public chemistry and physics, not proof; unknowns are marked **physical test needed**. Military pieces are SEALED and named only. Nuclear (#43, #294) is named only and ran in its own private run. No energetic-material recipes or synthesis routes anywhere.\n')
A('Tiers are listed C, M, P and graded **C least, M middle, P best** (); the owner can make exceptions.\n')
A('## The words (verbatim, logged first with a backup)\n')
A('- **Card answer ():** "" — #62–#72 are now **PICKED = the** (#62–#64 and #69–#72 in the #305 note, #69 cross-referenced to #317; #65–#68 in row #318).')
A('- ** ():** "."')
A('- Also logged (chat, no new idea):  and  (the Elon/good-founder goal).\n')
A('## 1. Added first (the pieces pulled in)\n')
A('- **New row #319** (new fuel + best fuel/power for all). Picks #62–#72 marked PICKED = the in the sealed file, the #305 note and row #318. **Sealed line S-E** (military fuel and power, named only).')
A('- **The pieces pulled in:** / fuel study (HENOPT1; diesel section 66.9 MWh mid, diesel hybrid 64.5 corrected);  flameless engine, waste-heat reuse and stealth civilian side (#317, picks #59/#60);  hybrid #59+#61 (hybrid 1,197 km mid; H2-only corrected to 1,185 km); stores #86; batteries #269; recapture #106/#119; cross-feed #26; solar/prism items (#33, #7/#81/#82); spidey #305 + sea raft #64 + space #318 (#65–#68); tsunami gates #316 (#55/#56); superlink #264; Syldrun HSYLCTL1 and #302 ask-first; materials §2 and the 43-item register (pointers only); all 65 picks; nuclear/fusion #43/#294 named only (private run).')
A('- **8 new knobs:** HNFNEW1 (new fuel), HNFPWR1 (more power), HNFHEAT1 (less heat), HNFSHORT1 (short range land/carrier/island), HNFLONG1 (fuel for long range), HNFALL1 (combos for all), HNFOPT1 (options like spidey), SEAL-SE. **8 PUBLIC enablers** flagged for prior art: e-fuels, ammonia, LOHC, metal fuels, hydrides, SOFC/PEM, next batteries, dense cycloalkanes.\n')
A('## 2. Step-4 combine (both ways, ALL the stuff)\n')
A(f"- **Items:** {D['n_items']:,} (all {D['n_rows']} master rows incl. new #319, 13 §2 materials, 43 register pointers, {D['n_knobs']} knobs, {D['n_picks']} picks, HSYLCTL1, private pointers, {D['n_public']} PUBLIC items).")
A(f"- **Pairs:** {D['pairs_total']:,} both ways; skipped **{D['skipped']}**; {D['asym_pairs']:,} differ from their reverse. New  knob pairs: {D['_pairs_new']:,}.")
A(f"- **Old pairs** changed by half a link or more: {D['changed_old_pairs']:,}; revived {D['revived']:,}; still low {D['still_low']:,}; physics-flagged {D['neg_pairs_unordered']:,} (never lifted); cycled back to the queue {D['lowq_cycled_back']:,}.")
A(f"- **Verbatim inclusion audit:** {D['msgs']:,} entries, day one ({D['first_msg']}) through ; mean coverage {D['mean_cov']}; {D['flagged']} flagged (the earlier 42 chat/link lines plus , which is personal chat with no invention). Rows in combine: {D['rows_in_combine']}/{D['n_rows']}.")
A(f"- **Nuclear private run (conceptual, counts only):** {NU['ordered_pairs_both_ways']:,} pairs both ways, skipped {NU['skipped']}.\n")
A('## 3. Tests and sims\n')
A(f"- **New sims built and kept (STEP4-SIM-LIBRARY, `*_85`):** 14 — 13 PASS (most with limits), 1 SEALED (military, named only). Registered library sims now **{X['all_registered_rerun']}**, all re-run with {len(X['errors'])} errors; library test suite OK (new test T7). Everything new was simmed before finishing ().\n")
A('## 4. New fuel: candidates ranked\n')
A(f"Baseline: diesel {45.6} MJ/kg, {38.6} MJ/L; in a genset (40% mid) that is **{FR['diesel_work_MJ_kg']} MJ of work per kg** of fuel system and {FR['diesel_work_MJ_L']} MJ per litre. \"Work\" = system energy (tank counted) × converter efficiency. Heat = waste heat per kW delivered. IR index = waste heat per kW × the 3–5 µm share of emission at the reject temperature, vs a diesel genset (1.0). 3–5 µm share: 750 K {MW['750']}, 500 K {MW['500']}, 350 K {MW['350']}, 310 K {MW['310']}.\n" if '750' in MW else '')
if '750' not in MW: A(f"Baseline: diesel 45.6 MJ/kg, 38.6 MJ/L; in a genset (40% mid) that is **{FR['diesel_work_MJ_kg']} MJ of work per kg** of fuel system and {FR['diesel_work_MJ_L']} MJ per litre. Work = system energy (tank counted) × converter efficiency. Heat = waste heat per kW delivered. IR index = waste heat per kW × the 3–5 µm share of emission at the reject temperature, vs a diesel genset (1.0).\n")
A('| Rank | Candidate + converter | Material MJ/kg / MJ/L (× diesel) | Work MJ/kg (w/m/b) | Work vs diesel kg / L (mid) | Heat per kW vs diesel | IR index (mid) | Safety 1–5 | $/kWh work | TRL | Note |'); A('|---|---|---|---|---|---|---|---|---|---|---|')
for i,(k,s) in enumerate(FR['rank'],1):
    r=T[k]; A(f"| {i} | {k} — {r['converter']} | {r['material_MJ_kg']} / {r['material_MJ_L']} ({r['vs_diesel_kg']}× / {r['vs_diesel_L']}×) | {'/'.join(str(x) for x in r['work_MJ_kg'])} | {r['work_vs_diesel_kg_mid']}× / {r['work_vs_diesel_L_mid']}× | {r['heat_vs_diesel_mid']}× | {r['IR_index_vs_diesel(w/m/b)'][1]} | {r['safety']} | {r['usd_per_kWh_work_mid']} | {r['TRL']} | {r['note']} |")
A('\nRank weights are assumptions (work/kg 3, work/L 2, low heat 2, safety 2, cost 1, scale 1, novelty 1). $/kWh are rough 2025–26 orders.\n')
A('**Concept only (no recipes, no routes, not developed):**')
for a,b,c in FR['concept_only']: A(f"- {a}: {b}. **{c}**.")
A('')
A('**Recapture check (#106/#119, no over-unity):** SOFC waste heat pays the hydrogen release heat. ' + '; '.join(f"{k} needs {v[1]['need']:.0%} of LHV, {v[1]['available']:.0%} available mid, covered {v[1]['covered']:.0%} (net efficiency {v[1]['net_eta']})" for k,v in RC.items)+'. Covered never exceeds the waste heat that exists.\n')
A('### Honest verdict\n')
A('- **No chemical "new fuel" greatly beats hydrocarbons once tanks count.** Hydrogen (120 MJ/kg) and methane (50) beat diesel per kg only as bare fuel; with tanks only big liquid-hydrogen tanks win per kg (best case), and they lose 4–5× per litre. Only metals beat diesel per litre (aluminium 83.8 MJ/L, iron, boron), and they are heavy, need water or air, and must be recycled.')
A(f"- **\"More power AND less heat\" is won by a better converter on a dense liquid fuel, not by a new molecule.** Winners on both: {', '.join(FR['more_power_less_heat'])}. Per litre too: {', '.join(FR['more_power_less_heat_per_litre_too'])}. They give about 1.4–1.5× the work per kg of a diesel genset with about 0.38–0.5× the waste heat per kW, no flame, and an IR index of about 0.15–0.23.")
A('- **The best \"new fuel\" for the owner:** a dense synthetic e-cycloalkane (JP-10-class, made from CO2 + green hydrogen on the island/solar plants) burned flamelessly in an SOFC-gas-turbine hybrid: 42.1 MJ/kg, 39.6 MJ/L (1.03× diesel per litre), about 1.48× diesel-genset work per kg and 1.64× per litre. The molecule class is public; the angle is the combination (plant + converter + stores + Syldrun + platforms). e-route and SOFC-GT on this fuel: **physical test needed**.')
A('- **Batteries and PEM fuel cells win on heat** (IR index about 0.002–0.06) but lose on energy (3–25% of diesel work per kg). That is why "the best engines are short range uses", as noted.')
A('- **Energetic compounds lose:** they carry their own oxidizer, so they hold less energy than diesel (about 4–7 MJ/kg); they only release it faster. Excluded.')
A('- SOFCs are heavy (0.05–0.3 kW/kg) and slow to change load, so they always need a battery buffer and do not fit small aircraft.\n')
A('## 5. Best fuel and power combos for every platform (C least → P best)\n')
A('### Short range (land, carrier deck/port, island, base)\n')
sc=lambda k:SE[k]['on__scale_MWh']
A('| Platform | C (least) | M (middle) | P (best) |'); A('|---|---|---|---|')
A(f"| Spidey land section (#305) | diesel/HVO genset + LFP buffer, grid/MCS: **{sc('Diesel (baseline)')} MWh**/section mid ( scale) | multi-fuel SOFC + LFP/LTO buffer: **{sc('Diesel/HVO + SOFC (same fuel, flameless converter)')} MWh**, 0.5× heat/kW (military deltas S-E1 sealed) | e-diesel/HVO + SOFC-GT + LFP/Na-ion buffer + hydride counterweight (#76) + fold-out solar + recapture: **{sc('e-diesel + SOFC-GT hybrid')} MWh**, 0.38× heat/kW, no flame |")
A(f"| Spidey sea version / hex raft (#64) | HVO genset + LFP, shore charge | diesel/HVO + SOFC + Al-seawater backup (S-E6 sealed) | e-diesel + SOFC-GT + **Al + seawater pellets** (1.19× diesel work per litre) + solar deck |")
A(f"| Tsunami gates (#316, pick #55) | LFP + solar trickle ({GS['LFP'][1]}% left after a year with no trickle) | hydraulic N2 accumulator + LFP ({GS['hydraulic accumulator (N2)'][1]}%) | accumulator + hydride/PEM backup + solar/wave trickle (~{GS['metal hydride + PEM'][2]}%), monthly self-check (#56) |")
A(f"| Drones (25 kg) | NMC: **{DR['minutes']['NMC pack']} min** hover | solid-state: **{DR['minutes']['solid-state pack']} min** | Li-S **{DR['minutes']['Li-S pack']} min** or 700 bar H2 + PEM **{DR['minutes']['700 bar H2 + PEM (4 wt% small tank)']} min** (Li-air research {DR['minutes']['Li-air (research)']} min) |")
A(f"| Cars / city vehicles (500 kg pack) | LFP **{VE['car_km_500kg_pack']['LFP battery pack']} km** | NMC **{VE['car_km_500kg_pack']['NMC battery pack']} km** | solid-state **{VE['car_km_500kg_pack']['Solid-state Li-metal pack (early)']} km** (early) |")
A(f"| #59/#61 craft, short hops | NMC battery only **{CR['battery_only_km']['NMC only']} km** | solid-state **{CR['battery_only_km']['solid-state only']} km** | Li-S **{CR['battery_only_km']['Li-S only']} km** (Li-air research {CR['battery_only_km']['Li-air only (research)']} km) |")
ib=IB[1]
A(f"| Island (10 MW avg) | {ib['pv_MWp']} MWp solar (~{ib['pv_ha']} ha) + {ib['battery_MWh']} MWh LFP + diesel/HVO backup | + long store {ib['long_store_MWh']} MWh (iron powder ~{ib['iron_powder_t']:,} t or iron-air) + wind | + local e-fuel plant (~{SF[1]['m2_per_t_yr']} m² PV per t/yr) + e-methanol (~{ib['e_methanol_t']:,} t) or LOHC (~{ib['LOHC_t']:,} t) long store + Al recycling smelter + SOFC CHP |")
A(f"| Land base | grid + LFP + HVO genset | solar + LFP + multi-fuel SOFC, grid-independent (S-E2 sealed) | solar + LFP + LOHC store heat-coupled to SOFC CHP + e-fuel plant + Syldrun fuel router (#82) |")
A(f"| Carrier deck / ship in port | shore power + LFP | shore power + LFP + SOFC hotel load | shore power + LFP + SOFC-GT, zero idle exhaust |")
A('')
A('### Long range (open road, sea, air, space)\n')
v=VE['truck_km_4t']; s=SH['vs_diesel']
A('| Platform | C (least) | M (middle) | P (best) |'); A('|---|---|---|---|')
A(f"| Long-haul trucks (4 t energy store) | diesel/HVO **{v['Diesel (baseline)']:,} km** (batteries only {v['LFP battery pack']}–{v['NMC battery pack']} km) | LNG/e-methane + SOFC **{v['LNG / e-methane + SOFC']:,} km** | diesel/HVO/e-diesel + SOFC + battery buffer **{v['Diesel/HVO + SOFC (same fuel, flameless converter)']:,} km** |")
A(f"| Ships / carrier at sea (60 MW, 30 days, {SH['MWh_work']:,} MWh) | diesel genset: {SH['by_option']['Diesel (baseline)']['store_t']:,} t fuel (LNG + SOFC is the cheapest option: {s['LNG / e-methane + SOFC'][0]}× mass, {s['LNG / e-methane + SOFC'][1]}× volume) | diesel/HVO + SOFC: ~0.70× mass; military carrier propulsion nuclear **named only**, S-E4 sealed | e-diesel / dense e-fuel + SOFC-GT: **{s['e-diesel + SOFC-GT hybrid'][0]}× mass, {s['e-diesel + SOFC-GT hybrid'][1]}× volume** + Al + seawater reserve ({s['Aluminium + seawater (water free at sea)'][1]}× volume) |")
h=CR['hybrid_km']
A(f"| #59/#61 craft (2 t), long legs | 700 bar H2 + NMC buffer **{h['700 bar H2 + NMC buffer ( baseline)'][1]:,} km** mid | 700 bar H2 + Li-S buffer **{h['700 bar H2 + Li-S buffer'][1]:,} km** | LH2 15 wt% + Li-S buffer **{h['LH2 15 wt% + Li-S buffer'][1]:,} km** (physical test needed; burning fuel 4,484 km, with flame) |")
sp=SP[1]
A(f"| Space version (#318), 20 kW | solar + Li-ion (LEO eclipse ~{sp['LEO_eclipse_battery_kg']} kg battery) | solar + Li-ion + regenerative fuel cell (S-D3 sealed) | solar + regenerative H2/O2 fuel cell using the #65 shield water: **~{sp['regen_FC_t']} t vs ~{sp['Li-ion_t']} t Li-ion** for a 354 h lunar night (~{sp['share_of_shield_water']:.0%} of the shield water as working fluid); electric cruise + small chemical stage (#68); nuclear named only |")
A(f"| Sea raft transit | HVO genset + LFP | diesel/HVO + SOFC | e-diesel + SOFC-GT + Al-seawater range reserve |")
A('')
A('- **Short range → electric** (batteries, PEM fuel cells, swap packs, solar): least heat, simplest. **Long range → dense liquid fuel** (HVO / e-diesel / dense e-fuel), best in a flameless SOFC or SOFC-GT with a battery buffer. That matches what noted: "the best engines are short range uses ... Fuel is still long".')
A('- Every combo keeps two sources so Syldrun can reroute if one fails (), and waste heat goes to the #106 loops, #60 reuse and #72 climate packs (recapture rule, no over-unity).\n')
A('## 6. Military: sealed, file-ready (named only here)\n')
A('- **SEALED LINE S-E** (new): S-E1 single-fuel multi-fuel SOFC energy section; S-E2 forward-base / island fuel-and-power kit; S-E3 low-heat power module (name only); S-E4 ship / carrier hybrid power (carrier propulsion nuclear named only); S-E5 fuel-choice router and hardened power control; S-E6 aluminium + seawater power for sea/amphibious units. File-ready packet skeleton (spec, drawings list, tests, claim-concept outline; claims last) is in `sealed/` only. Kept out of filings unless decision open (, ,  release rule).')
A('- counsel, Dec 7: export and secrecy questions added for S-E and the civilian #319 pieces.\n')
A('## 7. Physical tests needed (no invented numbers)\n')
A('Dense e-cycloalkane synthesis yield and cost from CO2 + H2; SOFC and SOFC-GT running on that fuel and on HVO/e-diesel (reformer sulfur and coking, start-up time, load steps with a battery buffer, stack life); LOHC and MgH2 release driven by real SOFC exhaust heat; aluminium activation and Al(OH)3 recycling energy; Al-air plate swap cycle; small LH2 tank wt% for the #59 craft; Li-S and solid-state cycle life in drones and craft; hydride counterweight mass change; gate accumulator and hydride standby over 12 months; regenerative fuel cell using the shield water; island e-fuel plant output per m².\n')
A('## 8. New sealed choices #73–#84 (optional ideas, NOT picked; the to accept or decline)\n')
sealed=open('/workspace/legal/09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md').read.split('##  new fuel',1)[1]
for l in sealed.split('\n'):
    m=re.match(r'^(7[3-9]|8[0-4])\. (.*)$',l)
    if m: A(f"- **#{m.group(1)}** {m.group(2)}")
A('\n## 9. Checks\n')
A('- Backups and checksums at the start and end (PPA-17, PPA-18 and filing packet SHA256 all OK; protected tree 124/124; claims v9–v11 unchanged). Filed packets untouched. Files 600, folders 700, umask 077.')
A('- Inclusion matrix `INCLUSION-MATRIX-.md`, sim coverage `SIM-COVERAGE-.md`, skipped list `SKIPPED-AND-LOW-RANKED-.md`, no-misses audit `NO-MISSES-AUDIT-.md`, combine data in `step4/`, snapshot tarball in this folder.')
A('- Nothing filed, sent, paid or published. PPA-19 stays on hold until it is full.\n')
open(R+'RESULTS-.md','w').write('\n'.join(L))
css='<style>body{font-family:DejaVu Sans,Arial;font-size:9.5px;margin:18px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #999;padding:3px;vertical-align:top}th{background:#eee}h1{font-size:16px}h2{font-size:13px}h3{font-size:11.5px}</style>'
open(R+'t.html','w').write('<html><head><meta charset="utf-8">'+css+'</head><body>'+markdown.markdown('\n'.join(L),extensions=['tables'])+'</body></html>')
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={R}RESULTS-.pdf','file://'+R+'t.html'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL,timeout=120); os.remove(R+'t.html')
M=['# INCLUSION MATRIX \n','| Idea | The words (verbatim) | Earliest id/date | Where included | Sims/tests | Status | PUBLIC | Wording fixes |','|---|---|---|---|---|---|---|---|',
'| picks #62–#72 | "Yes to all, #62 to #72" | card  | sealed file + #305 note + row #318 | prior sims (_78) | PICKED = the | — | none |',
'| short range engines | "" |   | HNFSHORT1, §5 short-range table | drone_85, vehicle_85, island_base_85, gate_store_85, section_energy_85 | PASS | batteries/FC PUBLIC | none |',
'| fuel is long | "Fuel is still long it seems" |  | HNFLONG1, §5 long-range table | vehicle_85, ship_carrier_85, craft_59_61_85 | PASS (confirmed) | — | none |',
'| best combos for all | "So best combos for all things" |  | HNFALL1, row #319 | all _85 platform sims | DONE (14 platforms × C/M/P) | — | none |',
'| new fuel | "" |  (earlier  "Also allow for alternative fuels") | HNFNEW1, row #319, §4 | fuel_rank_85, solar_to_fuel_85, recapture_85 | DONE (24 ranked + 3 concept-only) | e-fuels/LOHC/metal fuels PUBLIC | none |',
'| more power, less heat | "" |  (earlier  flameless engine) | HNFPWR1, HNFHEAT1 | fuel_rank_85, mwir_fraction_85 | PASS via converter (SOFC/SOFC-GT on dense liquid) | SOFC PUBLIC | none |',
'| like spidey did | "" |  | HNFOPT1, options + sizes + tiers | all _85 | DONE | — | none |',
'| military sealed | (standing //) |  | SEAL-SE, S-E1–S-E6 | mil_sealed_85 | SEALED | — | none |',
'|  /  | "Ideally I stay a person like Elon..." / "This is the way..." | ~4:28– | words log | — | chat only (no invention) | — | none |']
open(R+'INCLUSION-MATRIX-.md','w').write('\n'.join(M)+'\n')
REG=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
C=['# SIM COVERAGE \n','| Idea id | Sim | Test |','|---|---|---|']
for s in [x for x in REG['sims'] if x.get('added')=='']: C.append(f"| {', '.join(s['serves'])} | {s['function']} | test_simlib T7 |")
C.append('\nGaps found and added: 14 (none of these sims existed before this run).')
open(R+'SIM-COVERAGE-.md','w').write('\n'.join(C)+'\n')
low=[f"- {k}: score {s}" for k,s in FR['rank'][-8:]]
open(R+'SKIPPED-AND-LOW-RANKED-.md','w').write(f"# SKIPPED AND LOW-RANKED \n\nSkipped pairs: {D['skipped']}. Low-ranked (bottom 2%, two-way score <= {D['low_threshold']}): {D['lowq_cycled_back']:,} pairs cycled back into the queue. Physics-flagged pairs never lifted: {D['neg_pairs_unordered']:,}. Still low after bridging: {D['still_low']:,}.\n\nLowest-ranked fuel candidates (kept, not dropped; still options for niches):\n"+'\n'.join(low)+"\n\nExcluded: self-oxidizing energetic compounds (less energy than diesel; no recipes). Concept only: boron powder, strained cage hydrocarbons.\n")
open(R+'NO-MISSES-AUDIT-.md','w').write(f"# NO-MISSES AUDIT \n\nMessages checked: {D['msgs']:,} (day one {D['first_msg']} through ). New since last run: ,  (chat only), card answer #62–#72, . Ideas found 6 (new fuel, more power, less heat, short range, long range, combos for all) + 1 instruction (options like spidey); all included (matrix). Already correct: all earlier. Fixed mismatches: 0 (H2-only 1,185 km and hybrid 1,197 km carried unchanged). Newly added: row #319, 8 knobs, 8 PUBLIC enablers, 14 sims, sealed S-E. Flagged (chat/link only): {D['flagged']} (42 earlier +  chat). Rows in combine {D['rows_in_combine']}/{D['n_rows']}.\n")
open(R+'SAFE-SUMMARY-.md','w').write('# Safe summary \n\nNew fuel candidates were ranked and the best fuel/power combos built for every platform, combined both ways with all the items and simmed. Honest result: a better flameless converter on a dense liquid fuel beats a new molecule. Military items sealed and named only. Nothing filed or sent.\n')
if '/workspace/legal/09-new-ideas/new-fuel-/run_.py' not in REG['existing_sim_scripts_registered']:
    REG['existing_sim_scripts_registered'].append('/workspace/legal/09-new-ideas/new-fuel-/run_.py'); json.dump(REG,open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json','w'),indent=1,ensure_ascii=False)
print('done')
