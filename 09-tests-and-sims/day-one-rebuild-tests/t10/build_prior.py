import csv, json, os
H=os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
L='/workspace/legal/'; N=L+'09-new-ideas/'
J=lambda n: json.load(open('raw/'+n+'.json'))
S=J('system'); T=J('timing'); R=J('retest'); P=J('partners')
v1,v2,v3,v4,v5,v6=[J(n) for n in ('v1_tracer','v2_echo','v3_hyperid','v4_pullup','v5_cone','v6_tags')]
f=lambda x:'%.2g'%x
q=N+'full-run-/sims/q69_tests.py'
rows=[
('Dec 6 test 1 echo chamber',q,'more bounces lower shot noise until SQL','probe.py v2_echo; system.py','echo raises circulating power; at equal circulating power it matches a standard cavity interferometer'),
('Dec 6 test 2 enclosing geometry',q,'same floor as one big cavity at fixed mass','probe.py v2_echo enclosing','holds: combined floor unchanged at fixed mass and power'),
('Dec 6 test 3 offset tracer',q,'resolution set by momentum transfer','probe.py v1_tracer','holds: 1 am needs about 99 GeV electrons at backscatter'),
('Dec 6 test 4 charge flip and third hit',q,'third hit rare','probe.py v1_tracer third_hit','holds: rare and adds only its own energy'),
('Dec 6 test 5 pencil averaging',q,'averaging stops at a drift floor','probe.py v2_echo averaging','holds'),
('Dec 6 test 6 weak values and localization',q,'locates but does not resolve','probe.py v4_pullup; v6_tags','holds: weak value net gain 1; localization is not resolution'),
('Dec 6 test 7 eye and tongue',q,'small gains','probe.py v3_hyperid fusion','holds: about 1.3x with assumed channel strengths'),
('Dec 6 test 8 Planck reach',q,'Planck length unreachable','probe.py v2_echo crosscorr','cross correlation helps modestly; Planck scale not reachable'),
('Dec 6 test 9 fluid computer brain',q,'matches GPU triggers','probe.py v3_hyperid','about even with a standard package when wired'),
('Dec 6 test 10 fluid as target',q,'in-mat electrons see atomic scale','probe.py v3_hyperid','holds; fluid drift needs microkelvin stability for 1 pm'),
('Dec 6 test 11 hybrid sensors',q,'fusion bounded by sqrt channels','probe.py v3_hyperid fusion','holds'),
('Dec 6 test 12 cells and photosynthesis',q,'side channels only','probe.py v3_hyperid bio','holds: slow and micron sized'),
('Dec 6 test 13 tongue in mat',q,'tongue alone weak','probe.py v3_hyperid','holds'),
('Dec 6 test 14 micro microscope',q,'recording helps','partners.py 026','change-only recording saves data'),
('Dec 6 test 15 pull-up',q,'bounces pull 1 am to pm path','probe.py v4_pullup','path grows but noise grows too; SNR gain saturates'),
('Dec 6 test 16 retrace and plot',q,'sharpness set by probe','probe.py v4_pullup tomo','holds'),
('Dec 6 test 17 cone bridge',q,'solid tip ends at one atom','probe.py v5_cone','holds'),
('Dec 6 test 18 fan-out',q,'coverage not resolution','probe.py v5_cone fanout','holds'),
('Dec 6 V4 ceiling loops',N+'full-run-/step4/max_v4.py','tabletop 5.7e-26 m in a year','system.py prior','does not hold: shot noise was divided by finesse on top of circulating power; retest about '+f(S['prior']['Dec 6 rank 1 echo pull-up shift sensor']['one_year'])+' m'),
('Dec 6 V5 thermal and LightGate',N+'full-run-/step4/max_v5.py','cryo and crystalline coatings; LightGate 1.35 to 2x','system.py features; probe.py v5_cone','cooling helps little at 1 kHz bench; LightGate recovers some missed light'),
('Dec 11 gel golden timing',N+'packet-B2-runs/dec11-gel/calc_gel.py','golden 2 percent coincidences like root 2','timing.py two_trains','holds'),
('after-reset notes',L+'watch/after-reset-compare.txt','measure yes, image no','system.py','holds'),
('Dec 20 unfiled step 4',L+'unfiled-sealed-nonsecret-2026-12-20/step4/run_unfiled_nonsecret_step4.py','typed 4.5 to 85 pm and -18.5 to -36.8 dB','system.py structure; timing.py spur','not reproduced: golden dither gives about -1 to -6 dB'),
('Dec 29 fair retest',L+'fair-retest-2026-12-29/batch3-other/tests/43.py','golden spur equals random','timing.py spur','golden is worse than random for spur spreading'),
('Dec 29 wave counter retest',L+'fair-retest-2026-12-29/batch3-other/tests/89.py','golden not uniquely best','timing.py rows; retest.py barrier_search','holds'),
('HyperID review',L+'day-one-rebuild-2026-12-29/tests/t08a-review/partners_test.py','matches standard practice','timing.py; probe.py','holds'),
('console test',L+'day-one-rebuild-2026-12-29/tests/t08/partners.py','golden fan spacing','partners.py 039','even spacing spreads fan beats wider'),
('math system test',L+'day-one-rebuild-2026-12-29/tests/t12/partners.py','golden banking','partners.py 029','golden banking close to prime banking'),
('Dec 11 overhaul',N+'ALL-AGAINST-ALL-OVERHAUL-DEC11/sims/public_all_against_all_overhaul.py','golden layouts and tuning win several items','retest.py','mixed: golden channel spacing avoids simple ratios; tuned barrier and layout do not beat tuned baselines'),
('Dec 11 ceiling benchmarks',N+'PUBLIC-CEILING-AND-BENCHMARKS-DEC11/sims/ceiling_benchmarks_dec11.py','golden row spacing','timing.py rows','other ratios do as well or better'),
('Dec 11 vision combine',N+'VISION-062-FULL-PUBLIC-COMBINE-DEC11/sims/vision_062_full_combine.py','golden and chaos eye placement','partners.py 026; timing.py place3d','more eyes help as sqrt; 3D generalized golden is good'),
('LightGate sizing',N+'full-run-/sizing-/sizing_.py','golden loop steps avoid shared resonances','retest.py loops','holds; prime roots also avoid them'),
('LightGate fair retest',L+'fair-retest-2026-12-29/batch1-reviewed/06-lightgate/lightgate2.py','golden loop sizing','retest.py loops','holds alongside prime roots'),
('quantum options',N+'run-3-quantum-options-/sim_3_quantum_options.py','coiled golden buffer','retest.py loops; partners.py 018','loop spacing works; hold limited by loss'),
('all against all Dec 17',N+'run-step4-all-against-all-/step4/newk_.py','golden ratio loops knob','retest.py loops','same as loop test'),
('all three quantum',N+'run-step4-all3-quantum-/step4/run_step4_all3_quantum.py','golden loops in round 3','retest.py loops; timing.py branch_ident','single loops fine; paired sums collide'),
('bundle 10 chunk scheduling',L+'bundle-10-tensor-ceramic-overflow-2026-12-27/part4_sim/sim_part4_upgrade2.py','golden 13/21 fewer lookups than 16','retest.py chunks','loses at equal table size to fixed 21'),
('bundle 10 combine',L+'bundle-10-tensor-ceramic-overflow-2026-12-27/step4/run_bundle10_combine.py','prime and Mobius packing','partners.py 029; timing.py','prime packing works; Mobius timing spreads spurs but clashes'),
('Nov 18 ratios',N+'fresh-sim-2026-11-16/work-match-2026-11-18/ratios_check.py','golden and pi spacing','retest.py volley','even slots best when count known'),
('Nov 18 volley',N+'fresh-sim-2026-11-16/work-match-2026-11-18/volley_check2.py','golden timing spacing','retest.py volley','same'),
('Nov 18 keys',N+'fresh-sim-2026-11-16/work-match-2026-11-18/xy_check.py','golden shape key','timing.py predictable','golden is predictable unless keyed'),
('Nov 16 nature geometry',N+'fresh-sim-2026-11-16/parallel-env-angles/code/nature_geom.py','sunflower vs hex','retest.py layout2d','hex packs tighter'),
('Nov 20 shape checks',N+'fresh-sim-2026-11-16/work-step4b-2026-11-20/combine/vsms.py','hex fits more pins','retest.py layout2d','holds'),
('Nov 20 mold',N+'fresh-sim-2026-11-16/work-step4b-2026-11-20/s4_mold.py','golden angle ports','retest.py layout2d','hex packs tighter'),
('Nov 20 enclosure',N+'fresh-sim-2026-11-16/work-step4b-2026-11-20/enclosure/s4b_enclosure.py','golden box','partners.py 114','sphere uses less skin'),
('Nov 18 space',N+'fresh-sim-2026-11-16/work-space-2026-11-18/sims.py','golden proportion','partners.py 114','sphere uses less skin'),
('Dec shape run',N+'full-run-/step4/sims_.py','golden spheroid','partners.py 114','0.89 of a sphere'),
('Dec shape load',N+'full-run-/step4/sims_.py','golden egg load','partners.py 114','geometry only retested'),
('furnace',N+'tiered-graphite-free-steel-furnace-453/step4/sim_453_v2.py','golden ovoid','partners.py 114','sphere has less surface'),
('refinery shape',N+'step4-oil-vacuum-refinery-2026-12-26/step4/sim_oil_vacuum_refinery.py','golden ovoid shell','partners.py 114','sphere has less surface'),
('refinery combine knobs',N+'step4-refinery-byproducts-2026-12-26/step4/run_byproducts_combine.py','golden ovoid knob','partners.py 114','same'),
('mesh refinery combine',N+'step4-electric-mesh-cascade-refinery-2026-12-26/step4/run_mesh_combine.py','golden ovoid knob','partners.py 114','same'),
('crystal hyperlink timing',N+'full-run-/step4/crystal-hyperlink-/ch_song_pipeline_.py','golden time offset','timing.py routes','golden offsets avoid clashes'),
('spin timing numerology',N+'full-run-/step4/crystal-hyperlink-/PUBLIC-SONG/digital-twins/spin_timing.py','numerology check','not retested','astronomy numerology, outside this instrument'),
('Dec 10 super combine',N+'SUPER-COMBINE-DEC10-R2/R3/step4/setup.py','probe held, not run','probe.py v6 to v8','now tested'),
]
with open('PRIOR-TESTS.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['test','path','earlier_claim','retested_in','retest_finding']); w.writerows(rows)
B=[]
for k,v in S['prior'].items():
    B.append(('Dec 6 probe run',k,'see system.py','%.2g m/rtHz; %.2g m after a year'%(v['asd'],v['one_year'])))
B+=[
('Dec 6 rank 2','cone-bridge fired-probe imager','7.8 GeV','%.1f am scale'%(S['structure']['7.8e+09']*1e18)),
('Dec 6 rank 3','enclosing cross-correlated stack','26 instruments fixed power','time %.2f of two instruments'%(v2['crosscorr_time_s_fixed_power']['26']/v2['crosscorr_time_s_fixed_power']['2'])),
('Dec 6 rank 4','tongue-in-mat hybrid recorder','7 channels','SNR %.2fx'%v3['fusion']['0']['all']),
('LightGate sizing winner','golden quarter-step loops','7 loops','%d shared; primes %d'%(R['loops']['golden quarter'],R['loops']['primes'])),
('Dec 11 overhaul','golden root channel spacing','20 Hz to 20 kHz','%.3f coincidences; plastic %.3f'%(R['channels']['golden root'],R['channels']['plastic'])),
('Dec 11 overhaul','golden angle layout','200 points','min spacing %.3f vs hex %.3f'%(R['layout2d']['sunflower'],R['layout2d']['hex'])),
('Dec 11 overhaul','golden tuned barrier spacing','1296 tries','peak %.2f vs grid %.2f'%(R['barrier_search']['golden_tuned'],R['barrier_search']['grid_tuned'])),
('Dec 11 overhaul','golden section tuning','16 steps','%.4f vs grid %.4f'%(R['tuning']['golden section'],R['tuning']['grid'])),
('bundle 10','golden 13/21 chunks','512 bit','%.0f lookups vs %.0f fixed 21'%(R['chunks']['golden 13/21']['lookups'],R['chunks']['fixed 21']['lookups'])),
('quantum rounds','golden loops with control layer','','loop spacing works; control layer near a tuned controller'),
('this run','best displacement combination',json.dumps(S['combined']['kw']),'%.2g m/rtHz'%S['combined']['asd']),
('this run','cheapest within 2x',json.dumps(S['search_cheap']['kw']),'%.2g m/rtHz'%S['search_cheap']['asd']),
]
for k in ('golden','golden+chaos','all4','sobol','grid'):
    B.append(('this run timing',k,'64 pulses in 3D','%.2f touches per step'%T['spacetime'][k]['touches']))
with open('BEST-COMBOS.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['source','combo','settings','retest_result']); w.writerows(B)
print(len(rows),len(B))
