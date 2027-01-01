import csv, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W=json.load(open('raw/water.json')); S=json.load(open('raw/wellspring.json')); T=json.load(open('raw/retest.json')); Y=json.load(open('raw/system.json'))
L='/workspace/legal/'; N=L+'09-new-ideas/'; LIB=N+'STEP4-SIM-LIBRARY/simlib.py'
ph=S['phoenix']; f=lambda x:f'{x:.1f}'
rows=[
('Water reserve queued hold-time sim',N+'run-full-phase1-/SIM-COVERAGE.md','sealed vs vented hold time queued, never run','water.py sterile_fill, regrowth','sterile fill stays clean when sealed; vented tank reaches the action level in %.0f days'%W['sterile_fill']['vented']['exceed_day']),
('Water reserve prior-art screen',N+'run-prior-art-phase2-/PRIOR-ART-RESULTS-.md','vacuum seal with leak sensing narrower; hold time needs bench','water.py leak_detect_10Pa_h','jacket shows a 0.1 Pa m3/s leak in %.1f h'%W['leak_detect_10Pa_h']['0.1']),
('Dec 29 retest note on hazmat and water reserve',L+'fair-retest-2026-12-29/batch3-devices/tests/087_twins_notes.md','only the archived optional packet was read','water.py cases','the vacuum reserve modeled; optional tank kept only as a comparison'),
('Vortex bath mixing time',N+'run-full-phase1-/step4/sims_.py','1000, 50, 5 s circulation','water.py decon','impeller mixing %.0f s at %.0f W'%(T['decon_mix']['mix_s'],T['decon_mix']['power_W'])),
('Ion decon mode flag',N+'run-full-phase1-/step4/sims_.py','flag only','water.py decon ions','electrolyzed water about 4 log in 5 min for %.2f kWh per bath'%W['decon']['ions_electrolyzed']['kWh']),
('Water tunnel v2',N+'water-tunnel-v2-/run_.py','v2 lower cost than v1','partners.py 085','desal fill of 1000 m3 takes 3.5 MWh'),
('Water v2.1',LIB+' imp_water_v21_309','flexible desalination load','partners.py 071 085','flexible load helps only when solar is oversized'),
('Space watering',LIB+' space_watering_92','orbital water too costly','partners.py 109','about $100 per liter at $100/kg launch'),
('Original Wellspring page',L+'src/wellspring.txt','$6.1B power island per GW','retest.py orig_page','$%s per MWh of IT at the page costs'%f(T['orig_page']['usd_per_MWh_IT'])),
('Wellspring finance model','/workspace/final-review/ws.py','GPU-hour break-even','retest.py finance','$%.2f per GPU hour; energy %.0f%% of cost'%(T['finance']['breakeven_usd_gpu_h'],100*T['finance']['energy_share'])),
('Nov 16 number check',L+'03-nonprovisionals/NP-4/check_numbers_2026-11-16.py','tie current too high at medium voltage; ride-through 3.5 h','wellspring.py validation, ride','%.1f kA at 34.5 kV; %.1f h usable ride-through'%(S['validation']['tie_kA_34_5'],S['ride']['base']['alone_h'])),
('Dec 29 fair retest',L+'fair-retest-2026-12-29/batch3-other/tests/71.py','mix cost near grid; typed 5% DC saving','wellspring.py base','$%s vs grid $%s and on-site gas $%s per MWh of IT'%(f(ph['base']['usd_per_MWh_IT']),f(ph['grid']['usd_per_MWh_IT']),f(ph['btm']['usd_per_MWh_IT']))),
('Two-store pack',LIB+' two_store_pack_341','1.19x LFP plus diesel','retest.py two_store_kw','$%.0f vs $%.0f per kW-year'%(T['two_store_kw']['two_store'],T['two_store_kw']['lfp_diesel'])),
('Spillover campus plus two-store and farm',N+'oil-replace-/ADDENDA-.md','two-store firms campus; heat to farm','retest.py combos','adds $%s per MWh of IT in Phoenix'%f(T['combos']['Two-store pack with heat to farm']['delta'])),
('Food heat farm',LIB+' food_heat_farm_337','51% of farm winter heat','partners.py 136','200 MW of heat serves about 47 ha of greenhouse'),
('Campus commissioning order',LIB+' campus_commission_197','pressure test cuts leaks at live racks','retest.py commission','5 expected leaks fall to 0.15'),
('Vault flood cooling hook',LIB+' vault_flood_cool_','flood water as heat sink','partners.py 075','50 C heat reuse about even in Phoenix'),
('Campus heat rejection fins',LIB+' I8','finned wall beats bare wall','retest.py combos thin-fin','1 K lower approach saves $0.10 per MWh'),
('Standard thin-fin cooling block',LIB+' SC--3','best-per-fluid fin block','partners.py 013','small campus-level saving'),
('Battery-to-grid knob',N+'run-fullrun-/step4/newk_.py','battery tied to DC unit','partners.py 145','saves $0.02 per MWh'),
('Cooling loop mats check',N+'run-full-phase1-/SIM-COVERAGE.md','modes only, no physics','partners.py 125','wall needs about 25 W/mK for a 1 K drop'),
('New mats sweep on the power island',L+'step4-bundle09-new-mats-sweep-2026-12-27/step4_b09mats_sweep.py','corrosion-proof ceramic rated high','partners.py 122','1.25 K wall drop at 20 W/mK'),
('Dataplex portfolio sim',L+'outreach/group1-dataplex/step4_group1_full_portfolio_sim.py','savings against 1.54 PUE','system.py ws_combined','against a modern liquid-cooled baseline PUE is about 1.10 on both sides'),
]
with open('PRIOR-TESTS.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['test','path','earlier_claim','retested_in','retest_finding']); w.writerows(rows)
B=[]
for k,v in T['combos'].items: B.append(('earlier Step 4 runs',k,'retest.py','$%.1f per MWh of IT (%+.2f)'%(v['usd'],v['delta'])))
for k,v in Y['ws_best'].items: B.append(('this run search','Wellspring '+k,'firm %d MW, solar %d MW, battery %d MWh'%(v['firm'],v['solar'],v['b']),'$%.1f per MWh of IT, %.2f Mt CO2'%(v['usd'],v['co2'])))
for k,v in Y['water_best'].items: B.append(('this run search','Water reserve '+k,'%s kPa, %d units, lining kill %.1f/day'%(v['p'],v['n'],v['kill']),'$%.0f per year, holds 365 days'%(v['annual'])))
for k,v in Y['water_best_nokill'].items: B.append(('this run search','Water reserve '+k+' without lining kill','%s kPa, %d units'%(v['p'],v['n']),'%.0f days before action level'%v['days']))
with open('BEST-COMBOS.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['source','combo','settings','retest_result']); w.writerows(B)
print(len(rows),len(B))
