import json,subprocess,os,markdown
R='/workspace/legal/09-new-ideas/oil-replace-/'
X=json.load(open(R+'sims/SIMS--RESULTS.json')); D=json.load(open(R+'step4/COMBINE--RESULTS.json')); AS=json.load(open(R+'scratch/ALL-SIMS-.json'))
T=D['']; SC=D['_scorer']
def wmb(n,fmt='{}'): r=X[n]; return ' / '.join(fmt.format(r[k]) for k in ('worst','mid','best'))
def pct(v): return f"{100*v:.1f}%"
L=[];A=L.append
A('# Replacing oil on two tracks with plentiful domestic inputs (–)\n')
A('PRIVATE.  (America/Los_Angeles). Sole inventor the project, 100% the. Nothing filed, sent, paid or published. Sims are honest first-order pointers using PUBLIC baselines (EIA 2025/2026, EPA 2018 MSW, WoodMac Nov 2026, Form Energy, DOE); they are not proof. No over-unity. Military/energetic aspects are sealed line **S-O** (named only). Tiers are listed C, M, P and graded **C least, P best**.\n')
A('## 1. The words (verbatim, logged first with a backup before each append)\n')
A('- **** (between 7:28 and ; logged late this run): "."')
A('- **** (): "?"')
A('- **** (): "."')
A('- **** (): "."')
A('- The options in the analysis reply  (sodium-ion, iron-air, e-fuels from air/water/electricity, the biodiesel food-vs-fuel problem, CO2/plant-waste/biogas to chemicals) are **PUBLIC**, not the.\n')
A('## 2. Added first\n')
A('- **The existing pieces pulled in before the sweep:** #319 new fuel and best fuel/power () with picks #73–#84 (SOFC sections, e-cycloalkane, LOHC, hydrides, Al-seawater #77, Al-air #78, island solar e-fuel plant #79, Syldrun fuel router #82, Li-S buffers #83); the / fuel study; garbage run  (GPGP rafts, pyrolysis, Middle East tyres, picks #119–#128); spidey #305 and the self-building factory #301; spider printing and speed-first (#170–#177, mid 6.5 months building-ready); carrier #324; waste heat and recapture #106, #119, #210; heat store #8; cross-feed loop #26; stores #86; batteries #269; ice and cold pieces #2 (Pykrete-X), #7 (cold stage), #34 (freezer tech); food-heat farm #295; HelioMesh #322, Sun ring #323 and the HelioMesh e-fuel sink (imp_array_efuel_309); Syldrun control layer HSYLCTL1; the materials, with the reserved ones (#312–#314) named only.')
A('- **New the knobs (7):** HOILREP1 (replace oil), HBATDOM1 (better battery, less foreign dependence), HOILMAKE1 (making things without oil), HPLENTY1 (plentiful inputs rule), HBIODQ1 (biodiesel question), HMINEALT1 (improve or reinvent so more is the), **HSPYGARB1 (spider garbage loop, the idea)**. Sealed line SEAL-SO.')
A('- **PUBLIC enablers (17), flagged for prior art:** sodium-ion, iron-air, power-to-liquids, direct air capture, anaerobic digestion, biodiesel/HVO, biomass-to-liquids, mechanical recycling, pyrolysis, NIR/AI sorting, methanol-to-olefins/bio-PE, reclaimed asphalt, re-refining, ice storage, flexible electrolysis, EIA 2025 data and EPA 2018 MSW data.')
A('- **Master record:** a note folding this into #319 (track A) and #305 (track B), with no duplicate row (). **Sealed choices #180–#190** were added as optional suggestions. None are the until selection open them.\n')
A('## 3. Step-4 combine (both ways, ALL the stuff)\n')
A(f"- Items {D['n_items']:,} (all {D['n_rows']} master rows, 13 §2 materials, 43 register pointers, {D['n_knobs']} registry knobs, {D['n_picks']} picks including #178/#179, HSYLCTL1, private pointers named only, {D['n_public']} PUBLIC items, and 11 open choices). Pairs {D['pairs_total']:,} both ways, skipped **{D['skipped']}**. New  item pairs: {T['new_item_pairs_both_ways']:,}.")
A(f"- Old pairs that changed: {D['changed_old_pairs']:,}. Revived {D['revived']:,}, still low {D['still_low']:,}, cycled back {D['lowq_cycled_back']:,}.")
A(f"- With the hub-fair scorer, top-10 concentration went {SC['top10_concentration_before']} → **{SC['top10_concentration_after']}**. The flag stays on #317, which is in {pct(T['top_hubs'][0][1])} of top-10 lists, above the ~40% line. That's because it is a genuinely broad row.")
A(f"- Verbatim inclusion audit: {D['msgs']:,} entries from day one through , mean coverage {D['mean_cov']}, {D['flagged']} flagged (old chat/link lines). – score 1.0 except  at 0.909 ('darn', 'diesels'; the biodiesel question is knob HBIODQ1). Rows in combine: {D['rows_in_combine']}/324.")
A('- The combine scorer is a tag-overlap pointer, not physics. It ranked the #82 fuel router, #295 food-heat farm, #119 recapture, #319 new fuel, HSYLCTL1, pick #170, #2 Pykrete and #151 gravity loops as the existing pieces that fit both tracks best. The numbers below come from the sims, not from the scorer.\n')
A('## 4. The bar to beat (PUBLIC)\n')
o=X['oil_baseline_341']; dp=o['dependence']
A(f"- A diesel genset delivers useful work for about **${o['mid']}/kWh** in fuel alone at mid (${o['worst']} with cheap oil, ${o['best']} with expensive oil). Crude oil is ${o['thermal_usd_per_kWh_wmb'][1]}/kWh as heat.")
A(f"- **Dependence, honestly stated:** in 2025 the US was a net petroleum *exporter* ({dp['all_petroleum_net_EXPORT_Mbd']} Mb/d) but still a net *crude* importer ({dp['crude_net_import_Mbd']} Mb/d, about {pct(dp['crude_net_import_share'])} of the {dp['products_supplied_Mbd']} Mb/d it uses, mostly from Canada). Oil is priced on a world market, so price shocks still hit. Battery dependence is a separate problem, because lithium and graphite refining are mostly overseas. Plastics feedstock in the US is mostly domestic shale-gas ethane.")
A('- About 15% of US petroleum is not burned at all. It goes into plastics feedstocks (mostly hydrocarbon gas liquids), asphalt (0.9 quad), naphtha and other feedstocks (0.6 quad), and lubricants and waxes (EIA 2025).\n')
A('## 5. Track A — fuel and storage\n')
A('| Sim | Worst / mid / best | Unit | Verdict | Tag |\n|---|---|---|---|---|')
rowsA=[('storage_compare_341','PUBLIC'),('two_store_pack_341','the-combo-on-PUBLIC'),('efuel_his_plant_341','the-combo-on-PUBLIC'),('flex_electrolysis_341','the-combo-on-PUBLIC'),('garbage_feedstock_ceiling_341','PUBLIC data + the loop'),('al_scrap_fuel_vs_metal_341','the (#77/#78) — FAIL as general fuel'),('ice_cold_store_341','the-combo-on-PUBLIC (small)')]
for n,tg in rowsA:
    r=X[n]; A(f"| {n} | {wmb(n)} | {r['unit']} | {r['verdict']} | {tg} |")
g=X['garbage_feedstock_ceiling_341']; ef=X['efuel_his_plant_341']; ts=X['two_store_pack_341']['by_case']['mid']
A(f"\nOther numbers: burning garbage plastic as fuel would replace only {pct(g['plastic_to_fuel_share_of_US_oil_wmb'][0])} / {pct(g['plastic_to_fuel_share_of_US_oil_wmb'][1])} / {pct(g['plastic_to_fuel_share_of_US_oil_wmb'][2])} of US oil use. Biofuels from crop and forest residues (no food crops) could cover {pct(g['residue_biofuel_share_of_US_petroleum_energy_wmb'][0])} / {pct(g['residue_biofuel_share_of_US_petroleum_energy_wmb'][1])} / {pct(g['residue_biofuel_share_of_US_petroleum_energy_wmb'][2])} of petroleum energy. The public direct-air-capture e-diesel route costs ${ef['public_DAC_route_usd_L_wmb'][1]}/L at mid, against ${ef['mid']}/L with the combo. In the mid case for firm power, LFP alone costs ${ts['a_LFP_only']:.0f}, LFP plus a diesel genset ${ts['b_LFP_plus_diesel']:.0f}, and the two-store pack ${ts['c_two_store_his']:.0f} per kW-year. The HelioMesh surplus to e-fuel (imp_array_efuel_309, P tier, counsel-gated) covers about {pct(X['oil_replace_tracks_341']['mid_numbers']['P_heliomesh_surplus_efuel_share_US_diesel_mid_from_imp_array_efuel_309'])} of US diesel at mid.\n")
A('**Biodiesel, the question:** the oils-and-fats route (biodiesel/HVO) is PUBLIC and works, but it competes with food crops for land and cooking oil, so it plateaued at a few percent of diesel. The way around that is residues and waste (corn stover, forest waste, used cooking oil and grease, and garbage organics), and the spider loop can collect those on backhaul.\n')
A('## 6. Track B — making things without oil\n')
A('| Sim | Worst / mid / best | Unit | Verdict | Tag |\n|---|---|---|---|---|')
rowsB=[('spider_garbage_loop_341','**the ()**'),('spider_onsite_process_341','the loop + PUBLIC unit steps'),('garbage_feedstock_ceiling_341','PUBLIC data + the loop'),('garbage_biogas_co2_341','the loop + PUBLIC digesters'),('co2_to_olefins_341','the-combo-on-PUBLIC'),('asphalt_lube_alts_341','the-combo-on-PUBLIC'),('print_material_sub_341','the (#305 print) + PUBLIC materials')]
for n,tg in rowsB:
    r=X[n]; A(f"| {n} | {wmb(n)} | {r['unit']} | {r['verdict']} | {tg} |")
sp=X['spider_garbage_loop_341']; on=X['spider_onsite_process_341']; co=X['co2_to_olefins_341']
A(f"\nOther numbers: the spiders' extra handling costs about ${sp['marginal_usd_t_wmb'][0]:.0f} / ${sp['marginal_usd_t_wmb'][1]:.0f} / ${sp['marginal_usd_t_wmb'][2]:.0f} per tonne, against $100–200 per tonne for a dedicated collection route. A 1,000-spider fleet using its spare hours could move {sp['Mt_per_yr_per_1000_spiders_wmb']} Mt a year, which needs a field test. On-site pellets sell for {on['pellet_over_virgin_wmb']} of the virgin resin price. Plastic made from CO2 costs {co['ratio_vs_baseline_wmb']} times today's olefin, and the direct-air-capture route costs ${co['olefin_DAC_route_usd_kg_wmb'][1]}/kg at mid.\n")
A('## 7. Best combos per track (C least → P best), with mid numbers against oil\n')
tr=X['oil_replace_tracks_341']; mn=tr['mid_numbers']
A('**Track A — fuel and storage**\n')
A(f"- **C:** {tr['track_A_fuel_storage']['C']}. Mid: storage delivers power for about ${X['storage_compare_341']['mid']}/kWh (sodium-ion), against ${o['mid']}/kWh for diesel-genset fuel. The two-store pack uses zero oil at {mn['two_store_vs_LFP_plus_diesel_mid']}x the cost of LFP plus diesel backup.")
A(f"- **M:** {tr['track_A_fuel_storage']['M']}. Mid: e-diesel costs ${mn['efuel_his_usd_L_mid']}/L, {mn['efuel_vs_fossil_mid']}x fossil diesel (down from ${ef['public_DAC_route_usd_L_wmb'][1]}/L on the public route), and Syldrun flex cuts hydrogen cost by {pct(mn['flex_h2_cut_mid'])}.")
A(f"- **P:** {tr['track_A_fuel_storage']['P']}. Mid: the HelioMesh surplus covers about {pct(mn["P_heliomesh_surplus_efuel_share_US_diesel_mid_from_imp_array_efuel_309"])} of US diesel as e-fuel (existing sim).\n")
A('**Track B — making things**\n')
A(f"- **C:** {tr['track_B_making_things']['C']}. Mid: net +${mn['garbage_loop_net_usd_t_mid']:.0f} per tonne, and garbage plastic kept as plastic meets about {pct(mn['resin_share_mid'])} of US resin demand. Asphalt and lubricants together cover about {pct(mn['asphalt_lube_nonfuel_share_mid'])} of non-fuel fossil use.")
A(f"- **M:** {tr['track_B_making_things']['M']}. Mid: about {X['spider_onsite_process_341']['mid']}x fewer volume-trips, and {X['garbage_biogas_co2_341']['mid']} Mt/yr of biogenic CO2 delivered.")
A(f"- **P:** {tr['track_B_making_things']['P']}. Mid: plastic building blocks cost ${mn['olefin_his_usd_kg_mid']}/kg, about {co['ratio_vs_baseline_wmb'][1]}x today's oil/gas-based price, or about $0.05 more for a 25 g bottle.\n")
A('## 8. What is the vs PUBLIC (where the pieces improve, combine with, or reinvent the public methods)\n')
A('| Public method (PUBLIC) | What the pieces add | Tag |\n|---|---|---|')
for a,b,c in [
('Sodium-ion / iron-air cells','Syldrun hour-by-hour routing between the two stores, the stores and cross-feed loop (#26/#86), and iron-air loss heat sent to the heat store (#8/#106/#119). The reserved materials (#312–#314) could be tested as electrode or conductor candidates; they are named only and need measurement.','the-combo-on-PUBLIC'),
('E-fuels (power-to-liquids)','Biogenic CO2 from the garbage loop instead of direct air capture, the spider-printed plant shell (#305/#301, #174), the island/site plant (#79), Syldrun flex (#82, HSYLCTL1), and waste-heat recapture.','the-combo-on-PUBLIC'),
('Biodiesel / HVO / residue biofuels','Spiders collect residues, used cooking oil and grease on backhaul, so the feed is waste, not food crops.','the-combo-on-PUBLIC'),
('Mechanical and chemical plastic recycling','**The spider garbage loop:** collect while already working, sort at pickup, process on site, deliver by carrier #324, and feed pellets back to the spider printers.','**the** (on PUBLIC unit steps)'),
('Anaerobic digestion / CO2-to-chemicals','The loop supplies the digesters and hands their concentrated CO2 to the e-methanol/e-fuel plant.','the-combo-on-PUBLIC'),
('Recycled asphalt / re-refined oil','Spider in-place road recycling, and used-oil collection on backhaul.','the-combo-on-PUBLIC'),
('Aluminium-water / Al-air','The #77/#78 packs, kept only for rafts, islands and off-spec scrap.','the (niche; FAIL as general fuel)'),
('Ice thermal storage','The Pykrete/cold-core build (#2/#7/#34) and Syldrun timing, for processing-section cooling.','the-combo-on-PUBLIC (small)'),
('Space solar power','HelioMesh Prime (#322) and the Sun ring (#323). The owner posted HelioMesh publicly on Sep 26, so counsel should check it first.','the (counsel-gated)')]:
    A(f'| {a} | {b} | {c} |')
A('\nPlainly: the chemistry and the cells stay PUBLIC. What can be the are the **systems around them**: the garbage loop, the CO2 hand-off, the spider-built plants, the Syldrun routing and the recapture loops. Nothing here reinvents a cell chemistry or a catalyst, and no number is claimed for the reserved materials.\n')
A('## 9. New sealed choices #180–#190 (optional ideas, NOT picked)\n')
for l in open('/workspace/legal/09-new-ideas/supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md'):
    if l[:4] in tuple(f'{i}. ' for i in range(180,191)): A('- '+l.strip)
A('\nThese are open choices, so no headline above depends on them as the. Where a C/M/P line uses one, it is marked by its sim name.\n')
A('## 10. Filing candidates vs trade secret (PPA-19 draft at ppa-19-packet-2026-11-27/ was NOT modified)\n')
A('PPA-19 is now 40 pages (18-page description, 7 pages of claims, 15 drawings), leaving about 55–60 pages before the 100-sheet limit at $65. Nothing in it covers a garbage-feedstock loop; it only mentions waste heat.\n')
A('| Candidate | Est. pages | Worth filing? | Prior-art flags |\n|---|---|---|---|')
for r in [
('Spider-fleet waste-feedstock loop: collect on backhaul, sort at pickup, process on site, deliver by carrier, close the loop to the spider printers, hand off CO2 (base idea ; detail from #180–#184 and #189 if picked)','5–8 pages + 3 drawings (~8–11 sheets)','**Yes, the best candidate.** It is the combination, and its value comes from the spider fleet already working. It could join PPA-19 if selection open the choices and asks for a revised draft, or go into a later provisional.','AI/NIR robotic sorting (AMP Robotics, TOMRA); containerized or mobile pyrolysis and recycling units; autonomous refuse-collection robots (e.g. Volvo ROAR 2015); reverse-logistics backhaul recycling; distributed recycling to 3D-print filament (Pearce et al.). The claims must be narrowed to the spider-fleet combination.'),
('Garbage-loop biogenic CO2 → e-fuel / e-methanol with a spider-printed plant (#183)','2–4 pages, best as a dependent section under the loop','Maybe, as a dependent detail only','Biogas-plant CO2 to methanol or methane (power-to-gas at digesters) is public.'),
('Two-store site pack with Syldrun routing and loss-heat recapture (#186)','2–3 pages','Weak; a rider at most','Hybrid storage energy-management systems and Li-ion plus iron-air pairing are already public.'),
('Spider in-place road recycling and used-oil backhaul (#188/#189)','1–2 pages, as a rider under the loop','Optional','In-place recycling trains (e.g. Wirtgen) and used-oil collection networks are public.'),
('Syldrun flex-run rule for electrolyzers (#185)','—','No; keep as know-how','Dynamic electrolyzer operation is widely published.'),
('Al scrap as fuel; plastic-to-fuel at national scale; ice for cryo-grinding','—','No (they tested badly)','—')]:
    A('| '+' | '.join(r)+' |')
A('\n**Trade secret (named only):** sort-model thresholds and training data; settings for the on-site sections; any trial of the reserved materials (#312–#314) in sodium-ion or iron-air parts; the making and thinning recipes. **Grace periods:**  and  are private chat, not public. The HelioMesh post (Sep 26) still applies to the P tier. **counsel:** nothing was added to counsel/COUNSEL-DEC7-QUESTIONS.md in this run. If required the loop filed, the parent should add a prior-art question for it.\n')
A('## 11. Process fixes made in this run\n')
A('- **Shared words loader:** entries whose date text had parentheses were silently dropped. That covered  and –, plus the newly logged , and one card answer was attached to the wrong message. A regex fallback was added (with a backup), and all are now loaded: 2,476 entries.')
A('- **** was missing from the words log. It is now logged verbatim with an approximate time window, marked "logged late".')
A('- **test_simlib.py:** `unittest.main` sat above class T27, so T27 never ran when the file was run as a script. The guard was moved to the end; 32 tests now run and pass.')
A('- **Earlier run:** an improvement note was appended to RESULTS-.md (backup made first) saying that sortable plastic should be kept as plastic, with fuel only from the residue.\n')
A('## 12. Checks\n')
A(f"- Backups and checksums were taken at start and end. Filed packets (PPA-17, PPA-18, the filing packet and the filed tree of 275 files) are unchanged. The PPA-19 draft was read-only and its checksums still match. Files are mode 600, folders 700, umask 077.")
A(f"- Library: {AS['registered']} registered sims re-run, {AS['ok']} OK, errors {len(AS['errors'])}, missing {len(AS['missing'])}. There are 16 new `_341` sims, all registered, and a new test, T28. **needs_sim = 0** for this run's items.")
A('- The audit files are INCLUSION-MATRIX-.md, SIM-COVERAGE-.md, NO-MISSES-AUDIT-.md, SKIPPED-AND-LOW-RANKED-.md and SAFE-SUMMARY-.md. Combine data is in step4/, and the snapshot tarball is in this folder.')
A('- Nothing was filed, sent, paid or published. .')
md='\n'.join(L)+'\n'
#  fix: addenda live in ADDENDA-.md and are appended on every rebuild, so report.py no longer drops them
if os.path.exists(R+'ADDENDA-.md'): md+='\n---\n\n'+open(R+'ADDENDA-.md').read
open(R+'RESULTS-.md','w').write(md)
css='<style>body{font-family:Arial,sans-serif;font-size:10.5px;margin:28px}table{border-collapse:collapse;width:100%;margin:6px 0}td,th{border:1px solid #999;padding:3px;vertical-align:top}th{background:#eee}h1{font-size:18px}h2{font-size:14px;margin-top:16px}</style>'
open(R+'t.html','w').write('<html><head><meta charset="utf-8">'+css+'</head><body>'+markdown.markdown(md,extensions=['tables'])+'</body></html>')
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={R}RESULTS-.pdf','file://'+R+'t.html'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL,timeout=180); os.remove(R+'t.html')
print('ok',len(md))
