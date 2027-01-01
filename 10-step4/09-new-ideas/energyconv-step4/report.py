import json, re, collections, markdown, subprocess, datetime
S=json.load(open('SIMS-ENERGY.json')); R=S['results']; CH=S['checks']; CIT=S['citations']
C=json.load(open('COMBINE-ENERGY.json')); H=json.load(open('HEADLINES-PER-INVENTION.json')); KN=json.load(open('KNOBS-ENERGY.json'))
PER=json.load(open('INCLUSION-PER-MESSAGE-ENERGY.json')); EV=json.load(open('EVIDENCE-ENERGY.json'))['ev']
from combine import PLAIN, SIMOF, rows, APPS, ROUTES, RKEY
now=datetime.datetime.now.strftime('%a %b %d %Y, %-I:%M %p PT')
f=lambda x: f'{x:.3g}' if isinstance(x,float) else str(x)
def w(k): v=R[k]; return f"{f(v['worst'])} / {f(v['mid'])} / {f(v['best'])}"
HISID={'R01':'#0808 ""','R02':'#0738 "";  "turbines or generators as cheap and simple"','R03':'#0045 "robot arms"; #0741 "Try the pump"','R04':'#0893 "ammonia n propane burns";  "cadalic converters/tors"','R05':'first explicit  pics (plants: #0911,  "plants or anything" to absorb heat)','R06':'#0275 "the battery box"; #0926 "ionization, electrolysis"','R07':'#0306 "stacks that utilize light or laser"','R08':'#0080 "solar power rechargeable devices";  "photodiodes"','R09':'#0715 ""','R10':'#0470 "" (device type first via )','R11':' ""','R12':'#0470 ""','R13':'#0394 "more copper ... "','R14':'#0062 "holes ... filled with water for cooling"; #0808 "coolant thru nautilus ... pump"','R15':'#0469 "heat radiation or absorbing or dispersal"','R16':'/ wear;  "no movi[ng]" electronics','R17':' "compress like a spring"; row #262 snake-muscle constriction','R18':'first explicit  pics (organic mats #0715)','R19':'#0082 dry ice / pykrete;  "refreeze the mat"','R20':'#0734 "Or magnets?"; #0737 ""'}
L=[];A=L.append
A(f'# Step-4 super combine: energy-conversion routes x ALL mats x ALL the inventions ()\n\nRun {now}. Private, box only. Nothing filed, sent or paid. Sole inventor the project. Pics = public energy-conversion summary (PUBLIC); the combinations stay the. Secrets and nuclear: sealed pointers only.\n')
A('## Plain summary\n')
A(f"- **What ran:** all {C['n_rows']} inventions rows, {C['n_mats_rows']} materials-table rows, all {C['n_apps']} filed apps, core A and converter Z, Syldrun, the pendulum note, and the sealed pointers. Every one was combined with the 20 energy routes from the pics and 11 mat classes (solids, liquids, gases, plasmas, gels/foams, phase-change, supers, bio, all substances). That is {C['n_knobs']} knobs and {C['pairs']:,} two-way pairs, 0 skipped.")
A(f"- **Checks:** {sum(c['ok'] for c in CH)} of {len(CH)} passed. They cover constants vs CODATA, independent re-derivations, dimensional analysis, literature cross-checks, a conservation/2nd-law audit and a Monte Carlo. 8 new Lean proofs check (logic/maths of the energy ledgers, not physics); the earlier 18 still check too.")
A('- **Biggest new wins (all bounded by physics):** your prism splitting sunlight into two cells (30.5% → 42.2% ideal); melt-freeze and boil-condense cooling (8x to 54x more heat per kg than warming water 10 K; up to 400 W/cm²); night radiative skin (100–263 W/m²); laser power over your light cable into diodes (93–96% photon ceiling); regen braking on your vehicles; fuel cell over burning (83% vs 67–80% ceilings).')
A('- **Honest limits:** low-temperature waste heat gives back only 6–17% even in theory (1–3% with thermoelectrics). Cooling supers costs at least 2.9 W per W removed at 77 K (70 W at 4.2 K). Gravity storage holds about 145,000 times less per kg than hydrogen. Plants turn only 4.6–6% of sunlight into fuel. Nothing runs forever: every loop needs outside input (Lean `loop_no_gain`).\n')
A('## Counts (no-misses audit)\n')
newroutes=sum(len(h['new']) for h in H); al=sum(len(h['already']) for h in H)
A(f"- Messages checked: **{C['messages']}** (day one through ); with energy routes or mats: **{C['energy_msgs']}** (all quoted in the matrix appendix).")
A(f"- Ideas found: {C['n_knobs']} knobs ({C['n_rows']} inventions + {C['n_mats_rows']} mats rows + 2 combos + {C['n_apps']} filed apps + 20 routes + 11 mat classes + Syldrun + pendulum + 2 sealed).")
A(f"- Already correct (route already in the words for that invention): **{al}** invention-route links. Newly added by  \"apply to all\": **{newroutes}** links (top 4 per invention), across **{sum(1 for h in H if h['new'])}** inventions.")
A("- Fixed: 3 wording items. 'Leon' → Lean (kept from ). The 6 sealed mappings are now 'the OK ' (counsel flag). Pendulum is labelled 'qualified exchange, not perpetual motion' per .")
A(f"- Question/chat only: {C['messages']-C['energy_msgs']} messages, all in the ALL registry. Unmapped master items: 0. Pairs: {C['pairs']:,}; scored in the open files {C['pairs']-C['sealed_pairs']:,}; sealed {C['sealed_pairs']:,} (private track); negative {C['negative']}; skipped 0.\n")
A('## Headline changes, by invention group (each row counted once)\n\n| Group | Routes already in the words | New routes added ( apply-to-all) | Bound |\n|---|---|---|---|')
CATS=[('Vehicles, carriers, ships, space',r'vehicle|truck|trailer|starhitch|ship|hull|drone|rocket|starship|carrier|orbital'),('Ice, cold core, pykrete',r'pykrete|\bice\b|cold core|freez'),('Power campus, stores, grid, batteries',r'wellspring|campus|grid|batter|store|power'),('Compute: chips, cores, HBM, racks, superunit',r'chip|\bcpu\b|\bcore\b|hbm|gpu|rack|superunit|board|interposer'),('Paths, cables, light, prisms, converters',r'path|cable|light|laser|prism|diode|conver|fiber|fibre'),('Cooling, heat, fins, chambers',r'cool|heat|thermal|\bfins?\b|chamber'),('Software, Syldrun, security',r'syldrun|software|security|translat|cuda|observer|bubble|code')]
taken=set
for cn,rx in CATS:
    keys={r['key'] for r in rows if re.search(rx,r['text'],re.I) and r['key'] not in taken}; taken|=keys
    hh=[h for h in H if h['key'] in keys]
    al=collections.Counter(x for h in hh for x in h['already']); nw=collections.Counter(x for h in hh for x in h['new'] if x not in ('R05','R18'))
    if cn.startswith('Software'):
        A(f"| {cn} ({len(keys)} rows) | - | Syldrun runs all 20 energy loops (sensor table below) | Lean ledgers |"); continue
    A(f"| {cn} ({len(keys)} rows) | {', '.join(PLAIN[x] for x,_ in al.most_common(4)) or '-'} | {', '.join(PLAIN[x] for x,_ in nw.most_common(4)) or '-'} | {', '.join(sorted({SIMOF[x].split[0].rstrip(',') for x,_ in nw.most_common(4)}))} |")
rest=[r for r in rows if r['key'] not in taken]
hh=[h for h in H if h['key'] in {r['key'] for r in rest}]; nw=collections.Counter(x for h in hh for x in h['new'] if x not in ('R05','R18'))
A(f"| Other rows ({len(rest)}) | - | {', '.join(PLAIN[x] for x,_ in nw.most_common(4)) or 'control/context only'} | {', '.join(sorted({SIMOF[x].split[0].rstrip(',') for x,_ in nw.most_common(4)}))} |")
for k in ('CA','CZ'):
    h=next(x for x in H if x['key']==k); A(f"| {h['title'][:60]} | {', '.join(PLAIN[x] for x in h['already']) or '-'} | {', '.join(PLAIN[x] for x in h['new'])} | {', '.join(SIMOF[x].split[0].rstrip(',') for x in h['new'])} |")
A('\nThe per-invention table for all rows is in INCLUSION-MATRIX-ENERGY-.md.\n')
rowsWith=lambda rr: sum(1 for h in H if set(rr)&set(h['new']+h['already']))
A('## Top new combos (the pieces + PUBLIC routes)\n\n| # | Combo | The pieces | Inventions it reaches | Physics bound (worst / mid / best) |\n|---|---|---|---|---|')
TC=[('Waste-heat cascade: rack/core heat into melt-freeze store, Syldrun times harvest','#0470 reuse heat,  refreeze, #265 SUPERUNIT, #266 RACKLINK, core A',['R12','R19','R10'],f"Carnot {w('E1_carnot_waste_heat_to_work')} of waste heat; TE {w('E3_TE_eta_ZT_0.5_1_2_at_60C')}; MC p5/p50/p95 {', '.join(f(x) for x in R['MC_TE_harvest_fraction_p5_p50_p95']['values'])}"),
('Prism split-spectrum solar (prism splits light on entry, each band to its own diode cell)','#0316 prism split, #0973 reverse prism, #0080 solar, diodes',['R08'],f"one cell {w('E4_SQ_single_junction_1sun')} → two-cell split up to {f(R['E5_prism_split_two_gap_1sun']['best'])} (gaps {S['two_gap']['E1']:.2f}/{S['two_gap']['E2']:.2f} eV)"),
('Laser power over the light cable into diode converters','#261 light cable, #0306 light not wires, converter Z',['R07','R08'],f"photon ceiling {w('E6_laser_to_diode_photon_bound')}; laser wall-plug OPEN"),
('Boil-condense / immersion cooling with the gels, fluids and refreeze',' gel/water encasing, #0808 coolant pump,  air/liquid/gel/supers',['R14','R19'],f"{w('E12_heat_removed_W_per_cm2_at_dT40K')} W/cm² at 40 K; storage {w('E13_storage_kJ_per_kg_water')} kJ/kg"),
('Night radiative-cooling skin + refreeze store','#0469 heat radiation, mats row 9 radiative film, ',['R15','R19'],f"{w('E7_radiative_cooling_net_Wm2')} W/m² (night, scan skies)"),
('Supers only where they pay: inner door + cold sinks',', , #0062 deep water,  space',['R09'],f"Cu loss {w('E8_joule_W_per_m_1mm2_Cu')} W/m vs 0; cooling cost {w('E9_min_work_per_W_removed')} W per W"),
('Regen braking and generators on the vehicles and carriers','#1 Starhitch, #260 trucks/carriers, #0738 spin magnets,  generators',['R02','R16'],f"{w('E16_kinetic_kJ_per_tonne')} kJ per tonne per stop (losses OPEN)"),
('Fuel cell / electrolysis instead of burning; catalytic body Z where burning stays','#0926 electrolysis, #0275 battery box,  catalytic',['R06','R04'],f"heat-engine ceilings 0.669/0.801 vs Gibbs {f(R['E14_chemical']['fuelcell_max_dG_over_dH'])}; E0 {f(R['E14_chemical']['E0_V'])} V"),
('Magnetic-field store/convert','#0734, #0737',['R20'],f"{w('E20_magnetic_J_per_m3')} J/m³"),
('Gravity / water-column storage (small add-on only)','#0808 gravity flood gates, #0062',['R01'],f"{w('E15_gravity_kJ_per_tonne')} kJ/tonne; H2 holds {f(R['E15_energy_density_ratio_H2_HHV_over_100m_lift'])}x more per kg than a 100 m lift")]
for i,(n,p,rr,b) in enumerate(TC,1): A(f'| {i} | {n} | {p} | {rowsWith(rr)} | {b} |')
A('\n## Sims (first principles; worst / mid / best; the counters to the worst case)\n\nExact SI constants; cited data only; "(A)" = a scan bracket, not data.\n\n| Sim | What | Worst / mid / best | Unit | Cases | The counters |\n|---|---|---|---|---|---|')
for k,v in R.items:
    if isinstance(v,dict) and 'worst' in v: A(f"| {k.split('_')[0]} | {k[len(k.split('_')[0])+1:].replace('_',' ')} | {f(v['worst'])} / {f(v['mid'])} / {f(v['best'])} | {v['unit']} | {v['note']} | {v['his_counter']} |")
A(f"\nOther results: Landauer floor vs one 1550 nm photon = {f(R['E10_photon_1550_over_landauer_300K']['value'])}x (light bits are far above the erasure floor; HoldGate fire-on-change avoids needless erasures). Conduction at 1 mm (W/m² per K): "+', '.join(f'{m} {v:.3g}' for m,v in R['E11_conduction_W_per_m2_per_K_over_1mm'].items)+f". Water: melt = {R['E13_water_J_per_kg']['fusion_equiv_K']:.0f} K of warming, boil = {R['E13_water_J_per_kg']['vapor_equiv_K']:.0f} K. H2 HHV {f(R['E14_chemical']['HHV_H2_MJ_per_kg'])} MJ/kg, CH4 {f(R['E14_chemical']['HHV_CH4_MJ_per_kg'])} MJ/kg. Hydrogen ionization (derived) {R['E19_ionization_H_eV']:.4f} eV vs semiconductor gaps 0.75–1.42 eV (the ionizing semi core uses the low one). ATP {R['E18_ATP_dG0_kJ_per_mol']['value']} kJ/mol (biology only).")
mc=R['MC_TE_harvest_fraction_p5_p50_p95']; o=R['OAT']
A(f"\nSensitivity: Monte Carlo 200,000 samples ({mc['inputs']}) → p5/p50/p95 = {', '.join(f(x) for x in mc['values'])}; correlation Th {mc['corr']['Th']:.2f}, Tc {mc['corr']['Tc']:.2f}, ZT {mc['corr']['ZT']:.2f}. So better mats (ZT) and hotter collection matter most, then a colder sink. One-at-a-time: Carnot +{o['dCarnot_dTh_per_K']:.4f}/K hotter source, {o['dCarnot_dTc_per_K']:.4f}/K warmer sink; radiative {o['drad_dTsky_W_m2_per_K']:.2f} W/m² per K warmer sky.\n")
A('## Best non-physical checks\n\n| Kind | Passed | Examples |\n|---|---|---|')
byk=collections.defaultdict(list)
for c in CH: byk[c['kind']].append(c)
for k,v in byk.items: A(f"| {k} | {sum(x['ok'] for x in v)}/{len(v)} | {'; '.join(x['check'] for x in v[:3])} |")
A('\nLiterature matches: SQ ultimate efficiency %.1f%% at %.2f eV (Shockley-Queisser 1961: about 44%% at 1.1 eV); 1-sun blackbody single-junction %.1f%% at %.2f eV; ideal two-gap %.1f%% (De Vos 1980 range); incoming sunlight %.0f W/m² (solar constant about 1361); E0 1.229 V (Bard).\n' % (S['ultimate_best']['eff']*100,S['ultimate_best']['Eg'],R['E4_SQ_single_junction_1sun']['best']*100,S['sq_best_Eg_eV'],S['two_gap']['eff']*100,1361.16))
A('## Lean (Lean 4.36.0, core only; lean/EnergyConv.lean, no sorry)\n\nProved: each stage out ≤ in; a whole chain never outputs more than its first input; Carnot bound W·Th ≤ Qh·(Th−Tc) from energy + Clausius; no work without a temperature difference; minimum refrigerator work for the cold path / supers; recapture ≤ unused remainder; a closed loop of stages cannot gain (any loss must be zero, so real loops need outside input); every mat class has at least one route. Lean proves the bookkeeping and maths, not the physics; physics is in the sims and checks above.\n')
A('## Syldrun: energy loops it runs (HSYLCTL1 + Syldrun knobs)\n\n| Route | Sensor / input | Lean rule it obeys |\n|---|---|---|')
for r,s,l in C['syl']: A(f'| {r} | {s} | {l} |')
A('\nAll 20 routes have a sensor; missing 0. Learning passes: harvest-point and calibration learning follow the 1/√n curve from the  run. Syldrun raises use toward the limits above, never past them.\n')
A('## Route coverage: the words, inventions, filed apps\n\n| Route (PUBLIC) | The earliest words | Inventions relevant / already the | Filed apps mentioning |\n|---|---|---|---|')
for r,v in C['route_cov'].items: A(f"| {PLAIN[r]} | {HISID[r]} | {v['rows_relevant']} / {v['rows_already_his']} | {len(v['filed_apps'])} |")
A('\nNot in any filed text (keyword check): thermoelectric harvest, regen braking, radiative cooling, fuel cell, electrolysis. Prism split-spectrum solar needs a prior-art check (solar is in PPA-4/5/6/16). These are possible future-filing material after prior-art checks; no packet built.\n')
A('## Honest limits\n')
for s in ['- 2nd law: low-temperature heat can only partly become work (E1–E3). Recapture is still worth stacking (), but it is never more than the unused remainder.',
'- No over-unity: closed loops (motor↔generator, pendulum exchange) were scored negative unless fed from outside (14 route loops, 30 pendulum pairs).',
'- Device efficiencies are OPEN until measured: motors, generators, lasers (wall-plug), TE modules, prism losses, storage round trips.',
'- Plants and metabolism are low-power routes (893 negative pairs come from them). They stay in the run for heat absorption, structure and materials.',
'- Plasmas are mats for light emission and radiation; plasma heat-to-work is still limited by Carnot.',
'- The pic files were not on the box; this run used the parent\'s summary of them.',
'- Per-row route links are keyword-mapped from each row\'s text (forms like heat, light, motion). They point to where a route fits; they are not proof, and some rows (software) get only the Syldrun control change.']: A(s)
A('\n## Sources\n'); [A(f'- {k}: {v}') for k,v in CIT.items]
A('\nNothing filed.')
open('RESULTS-ENERGYCONV-.md','w').write('\n'.join(L))
# matrix
M=['# INCLUSION-MATRIX (energy routes x ALL, )\n','## Knobs\n','| Idea (key) | The words / source | Earliest id | Where included | Sims / tests | Status | PUBLIC flag | Wording fix |','|---|---|---|---|---|---|---|---|']
for k in KN:
    if k['kind']=='route':
        r=k['key']; M.append(f"| {PLAIN[r]} ({r}) | {HISID[r]} | {HISID[r].split[0]} | all {C['route_cov'][r]['rows_relevant']} relevant inventions | {SIMOF[r]}; Lean ledger | included, tested | PUBLIC route (pics) | - |")
    elif k['kind']=='mat class':
        e=EV[k['key']]['earliest']; q=(e[0][2][:160].replace('|','/') if e else ' ""')
        M.append(f"| {k['key']} | {q} | {e[0][0] if e else ''} | routes {', '.join(k['fout'])} | E11–E13, Lean every_mat_has_route | included | category PUBLIC; the combos the | - |")
    elif k['kind'] in ('invention','material','combo'):
        h=next((x for x in H if x['key']==k['key']),None)
        M.append(f"| {k['title'][:120].replace('|','/')} ({k['key']}) | see inventions master row / {k['src'][:80].replace('|','/')} | {k['src'][:40].replace('|','/')} | already: {', '.join(h['already']) or '-'}; new: {', '.join(r+'+'+h['mats'][r] for r in h['new']) or '-'} | {', '.join(sorted({SIMOF[r].split[0].rstrip(',') for r in h['already']+h['new']})) or 'pair combine'} | included | {'PUBLIC route parts' if h['new'] else ''} | {'pendulum: qualified' if 'pendul' in k['title'].lower else ''} |")
    elif k['kind']=='filed app':
        M.append(f"| {k['title']} (filed, read-only) | filed text | filed | content knob in all pairs | route keyword map | included | - | - |")
    else:
        M.append(f"| {k['title']} ({k['key']}) | {k['src']} | {k['src']} | {'all pairs' if k['kind']!='sealed' else 'sealed pointer (private)'} | {'Syldrun loop table' if k['key']=='HSYLCTL1' else ('Lean loop_no_gain' if k['key']=='PENDULUM' else 'private track')} | included | - | {'qualified exchange, not perpetual motion' if k['key']=='PENDULUM' else ''} |")
M.append(f"\nALL rule: {C['n_rows']} inventions rows + {C['n_mats_rows']} mats rows + {C['n_apps']} filed apps + core A + converter Z + Syldrun + sealed pointers are all in the run; unmapped 0.\n")
M.append(f"## Appendix: every message with energy routes or mats ({C['energy_msgs']} of {C['messages']})\n\n| Id | Date | Routes | Mats | Verbatim (first 240 chars) |\n|---|---|---|---|---|")
for p in PER:
    if p['routes'] or p['mats']: M.append(f"| {p['id']} | {p['date']} | {', '.join(p['routes'])} | {', '.join(x[2:] for x in p['mats'])} | {p['quote'].replace('|','/')} |")
M.append('\nMethod: every message was scanned with the route and mat lexicon (etopics.py), and the earliest hits for each route were read in context. False hits (for example "wellspring" for spring, "random number generators") were rejected by hand; the earliest true ids are in the knob rows.')
open('INCLUSION-MATRIX-ENERGY-.md','w').write('\n'.join(M))
SC=['# SIM-COVERAGE ()\n','| Knob / route | Sims and tests | Gap found → added |','|---|---|---|']
for r in PLAIN: SC.append(f'| {r} {PLAIN[r]} | {SIMOF[r]}; Lean stage/chain ledger; Syldrun loop | added this run |')
SC.append('| Mat classes (11) | E11 conduction, E12 convection, E13 phase change, E14 chemical, E19 plasma; Lean every_mat_has_route | added |')
SC.append('| Every invention row | routes mapped per row (HEADLINES-PER-INVENTION.json), sims by route | added |')
SC.append('| Core A / converter Z | E6, E8, E10, E12 +  sims | extended |')
SC.append('| Pendulum (/) | Lean loop_no_gain, chain_out_le_first_in | added |')
open('SIM-COVERAGE-ENERGY-.md','w').write('\n'.join(SC))
SK=['# SKIPPED-AND-LOW-RANKED ()\n',f"Skipped for volume: 0; cycled back in: 0 needed. Ordered pairs: {C['pairs']:,}.\n",'| Reason | Negative pairs |','|---|---|']
for r,n in C['neg_by_reason']: SK.append(f'| {r} | {n} |')
SK.append('\nExamples:\n\n| A | B | Score | Note |\n|---|---|---|---|'); SK+=[f'| {a} | {b} | {s} | {n} |' for a,b,s,n in C['neg_examples'][:40]]
SK.append(f"\nSealed pairs (secrets / nuclear pointers): {C['sealed_pairs']:,}, kept for the private track, not scored in open files.")
open('SKIPPED-AND-LOW-RANKED-ENERGY-.md','w').write('\n'.join(SK))
open('SEALED-OPTIONAL-CHOICES-.md','w').write('# SEALED: optional choices () — private\n\n1. optional IDEA: the 20-route / 11-mat-class breakdown of the pics and the route-to-mat table.\n2. optional IDEA: the scan brackets marked (A) (temperatures, ZT, sky temperature, emissivity, currents, speeds, heights, fields).\n3. optional IDEA: the pair-scoring weights (feed 1.0, shared forms 1.0, loop -3, low-power -0.5, the-words +0.5).\n4. optional IDEA: the 10 combo groupings in the results.\n\nThe prior 6 mappings () are the OK  (counsel flag).\n')
CSS="body{font-family:DejaVu Sans,Arial;font-size:10pt;margin:26px}table{border-collapse:collapse;width:100%;font-size:8pt}td,th{border:1px solid #999;padding:3px;vertical-align:top}h1{font-size:17pt}h2{font-size:12.5pt;margin-top:16px}"
for md in ['RESULTS-ENERGYCONV-.md','INCLUSION-MATRIX-ENERGY-.md']:
    htm=markdown.markdown(open(md).read,extensions=['tables'])
    open('/tmp/ec.html','w').write("<html><head><meta charset='utf-8'><style>"+CSS+"</style></head><body>"+htm+"</body></html>")
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+md[:-3]+'.pdf','/tmp/ec.html'],capture_output=True,timeout=600)
print('ok')
