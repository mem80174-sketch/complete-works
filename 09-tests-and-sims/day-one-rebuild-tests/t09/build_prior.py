import csv, os
from common import load
H=os.path.dirname(os.path.abspath(__file__))
D=load('display'); O=load('holo'); P=load('partners')
V=O['versions']; C=D['chimney']; S=D['stack']
f0=lambda x:f'{x:,.0f}'; f1=lambda x:f'{x:.1f}'
R='/workspace/rev6-prov/'; M=R+'staged_monitor/'; LS=M+'layerstack/'; LP=M+'lightpower/'; ST=R+'staged_stand/'; SP=R+'staged_spread/scripts/'
N='/workspace/legal/09-new-ideas/'; FR='/workspace/legal/fair-retest-2026-12-29/batch3-devices/tests/'
IH='/workspace/unfiled-ideas/interactive-holo/'
T=[
('holo gap model',IH+'model.py','filed voxels 7,497 / 14,990 / 21,430 with change-only','holo.py versions',f"{f0(V['v5_filed_40']['voxels'])} / {f0(V['v5_filed_80']['voxels'])} / {f0(V['v5_filed_120']['voxels'])} voxels at 30 Hz with 125 capsules"),
('holo eye safety and max voxel',IH+'HOLO-EYE-SAFETY-AND-MAX-VOXEL-DEC18.py','laser filler needs a Class 1 chamber','holo.py laser',f"10% duty gives {f0(O['laser']['0.1']['per_frame'])} points per frame at {f0(O['laser']['0.1']['x_class1'])}x the Class 1 average"),
('combined holo notes',IH+'COMBINED-v1.md','static field screen additions','holo.py v4_static',f"one cell steers {V['v4_static4']['indep']} particles; 16 cells steer {V['v4_static_cells']['indep']}"),
('fair retest holo',FR+'128_holo/test.py','2,172 to 6,516 voxels at 25 capsules per zone','holo.py versions',f"{f0(V['v5_filed_40']['voxels'])} to {f0(V['v5_filed_120']['voxels'])} voxels with five zones"),
('fair retest display',FR+'040_display/test.py','needed air speed 0.17 m/s at 40 mm for 100 W','display.py chimney',f"natural chimney gives {C['55_40_0_0']['v']:.2f} m/s and carries {C['55_40_0_0']['chan_share']*100:.0f}% of the heat"),
('monitor thermal',M+'monitor_thermal.py','four compute placements','display.py place',f"32 in capacity chin {f0(D['place']['32_chin']['cap'])} W, ring {f0(D['place']['32_ring']['cap'])} W, spine {f0(D['place']['32_spine']['cap'])} W, core {f0(D['place']['32_core']['cap'])} W"),
('gap thermal check',M+'gapcheck/gap_thermal_run.py','placement gaps','display.py place_flow_sweep',f"chin capacity {f0(D['place_flow_sweep']['4'])} to {f0(D['place_flow_sweep']['12'])} W across airflow"),
('layer stack model',LS+'model.py','mirror stack with vein trees','display.py stack',f"32 in mirror Tj {f1(S['32_mirror_N1']['Tj'])} C, panel {f1(S['32_mirror_N1']['Tp'])} C"),
('layer stack study',LS+'run_study.py','honeycomb and straight channels slightly cooler than tree at higher pressure','display.py channels',f"tree pressure {f0(D['channels']['tree_0.3']['dp'])} Pa vs straight {f0(D['channels']['straight_0.3']['dp'])} Pa at 0.3 mm"),
('center cooled stack',LS+'center_cooled.py','cooling in the middle','display.py stack',f"center Tj {f1(S['32_center_N1']['Tj'])} C, capacity {f0(S['32_center_N1']['cap'])} W"),
('gas circulation',LS+'gas_circ.py','gas by conduction fails','display.py media, gas_lpm',f"gas Tj {f0(D['media']['gas']['Tj'])} C; with graphite {f1(D['media']['gas_graphite']['Tj'])} C"),
('module mix',LS+'module_mix.py','mixed crystal and HyperID modules','partners.py 014',f"mixed {P['040']['014']['mixed']:.2f}x baseline and warmer"),
('visual layers',LS+'visual.py','visual layers per side','display.py stack',f"two layers panel {f1(S['32_mirror_N2']['Tp'])} C in mirror stack"),
('visual layers 2',LS+'run_visual2.py','more visual layers','display.py stack',f"three layers panel {f1(S['32_center_N3']['Tp'])} C in center stack"),
('size sweep',LS+'size_sweep.py','stack across sizes','display.py stack',f"55 in center stack {f0(S['55_center_N1']['kg'])} kg"),
('two game size',LS+'twogame_size.py','two-sided play','display.py chimney',f"two-sided 55 in {f1(C['55_40_0_0']['T'])} C"),
('vein size',LS+'vein_size.py','0.3 mm vein today','display.py channels',f"0.05 mm needs {f0(D['channels']['straight_0.05']['dp']/1000)} kPa"),
('light power chain',LP+'lp_chain.py','wiring fixes most loss','partners.py 014',f"wired {P['040']['014']['wired']:.2f}x, light powered {P['040']['014']['light']:.2f}x"),
('light power mixed',LP+'lp_mixed.py','mix worse than crystal alone','partners.py 011, 014',f"crystal {P['040']['011']['rel']:.2f}x vs mixed {P['040']['014']['mixed']:.2f}x"),
('light power thermal',LP+'lp_thermal.py','light power heat','partners.py 014',f"mixed rise {P['040']['014']['mixed_rise']} K"),
('super cable light power',LP+'supercable/lp_super.py','super cable itself adds no power','partners.py 010',f"cable loss {f1(D['dc']['loss1'])} W single, {f1(D['dc']['loss2'])} W dual"),
('outside DC',R+'staged_dcpower/power_dc.py','outside supply removes heat','display.py dc',f"Tj {f1(D['dc']['Tj_inside'])} to {f1(D['dc']['Tj_out'])} C"),
('outside DC visuals',R+'staged_dcpower/visual_dc.py','outside DC adds no visual layers','display.py dc, stack','visual layer limit still set by panel heat'),
('stand model',ST+'stand_model.py','stand stability','display.py stand',f"55 in disc footprint {D['stand']['55_disc']['area']:.3f} m2"),
('stand run',ST+'run_stand.py','strip stand on flat best for light and sturdy','display.py stand',f"strip footprint {D['stand']['55_strip']['area']:.3f} m2"),
('stand v2',ST+'run_v2.py','revised stands','display.py stand','all stands sized to the same push resistance'),
('center stand',ST+'run_center.py','center disc smallest footprint','display.py stand',f"disc {D['stand']['55_disc']['area']:.3f} vs hex {D['stand']['55_hex']['area']:.3f} m2"),
('curve',ST+'run_curve.py','mirrored double concave best for viewing','display.py curve',f"solo off-axis {f1(D['curve']['55_1.5']['solo']['max_off'])} vs {f1(D['curve']['55_0']['solo']['max_off'])} degrees"),
('wedge',ST+'run_wedge.py','projection pays on big screens','display.py wedge',f"55 in {f0(D['wedge']['55']['nits'])} nits, 75 in {f0(D['wedge']['75']['nits'])} nits"),
('diffuser',ST+'run_diffuse.py','moving or wedge-only diffuser keeps solo picture','display.py diffuser','moving diffuser keeps full transmission'),
('perforated cover',ST+'run_perf.py','no passive perforated cover meets all thresholds','display.py diffuser',f"honeycomb passes {D['diffuser']['honeycomb']['T']*100:.0f}% but catches little projection"),
('perforated cover 2',ST+'run_perf2.py','hybrid cover','display.py diffuser',f"hybrid passes {D['diffuser']['hybrid']['T']*100:.0f}%"),
('combo',ST+'run_combo.py','projection combos','display.py wedge, diffuser','wedge projection with moving diffuser'),
('hex base',ST+'run_hex.py','lower hex base better','display.py stand',f"raised hex tip {f1(D['stand']['55_hex_rise']['tip'])} vs {f1(D['stand']['55_hex']['tip'])} degrees"),
('legs',ST+'run_legs.py','retractable legs','display.py stand',f"legs footprint {D['stand']['55_legs']['area']:.3f} m2"),
('ports',ST+'run_ports.py','ports in stand','display.py stand','stand volume unchanged in this model'),
('single sided',ST+'run_single.py','single-sided backplate','display.py chimney',f"single chimney {f1(C['55_single_chimney']['T'])} C vs {f1(C['55_single_base']['T'])} C"),
('spread chimney',SP+'run_spread.py','55 in chimney 71.6 lb vs 151.8, 38.2 vs 46.1 C','display.py chimney',f"{f1(C['55_40_0_0']['kg'])} kg and {f1(C['55_40_0_0']['T'])} C vs closed {f1(C['55_closed']['T'])} C"),
('holes',SP+'run_holes.py','holes alone do not help; strip helps thin 6 mm','display.py chimney',f"holes and strip at 40 mm {f1(C['55_40_0.6_1']['T'])} C"),
('75 in stand',SP+'stand75.py','lighter 75 in passes 5 Hz wobble','display.py chimney',f"75 in {f1(C['75_40_0_0']['hz'])} Hz"),
('screen match',R+'staged_specs/compute_screen_match.py','4K raster and ray tracing on the core','display.py gfx',f"424 W: {f0(D['gfx']['424']['raster'])} raster, {f0(D['gfx']['424']['rt'])} ray tracing fps"),
('4K ray tracing check',N+'console-4k-rt-check-2026-12-19/run_console_4k_rt_check.py','472 W GPU for 60 fps ray tracing','display.py gfx',f"550 W core: {f0(D['gfx']['550']['rt'])} ray tracing fps"),
('crystal hyperlink Step 4',N+'full-run-/step4/crystal-hyperlink-/CRYSTAL-HYPERLINK-.json','prism color split up to 3x less backlight; passive crystal inside not feasible','partners.py 142; display.py place_passive',f"passive chin holds {f0(D['place_passive']['chin']['cap'])} W"),
('Step 4 Dec 17 SIM-HYB-03',N+'STEP4-SUPER-COMBINE-2026-12-17/SIM-COVERAGE.md','console plus display 1.38 to 5.5x vs 15 W handheld','display.py combined',f"against a full PC the 32 in combined unit is {D['combined']['32_2.0']['gfx']['raster']/D['baseline_pc']['gfx']['raster']:.2f}x"),
('Step 4 Dec 17 SIM-HYB-19',N+'STEP4-SUPER-COMBINE-2026-12-17/SYLDRUN-CUDA-ADDON-2026-12-17','1.64 to 2.63x work per watt','partners.py 046, 047',f"control layer saves {P['040']['046']['save_vs_slow']*100:.0f}% vs slow; Cuda replacement needs {P['040']['047']['needed_for_60rt_at_424']:.2f}x for 60 fps ray tracing at 424 W"),
('Step 4 Dec 20 gearless holo',N+'step4-sunday-complete-2026-12-20/SIM-COVERAGE-SUNDAY-2026-12-20.md','gearless holo knob 0.16 to 0.40','holo.py versions; partners.py 026','holo works without glasses; hand tracking latency about 15 ms'),
('Step 4 crystal monitor item',N+'run-step4-all-against-all-/step4/OPEN-CATALOG-.json','crystal monitor item','partners.py 011',f"crystal core {P['040']['011']['rel']:.2f}x baseline"),
('Step 4 all Sunday catalog','/workspace/legal/step4-all-sunday-0928/build_catalog.py','catalog entries for holo and display','catalog-and-knob-review.csv','catalog items grouped and listed as owed'),
('Step 4 all against all Dec 18',N+'run-step4-all-against-all-','holographic software item','holo.py versions','physical holo modeled; software-only holographic item not modeled'),
('Step 4 Dec 10',N+'SUPER-COMBINE-DEC10-R2/INCLUSION-MATRIX.csv','holographic software may help','holo.py versions','physical holo modeled'),
('Step 4 Christmas all against all',N+'step4-christmas-all-against-all-2026-12-25/SIM-COVERAGE.md','no holo or display simulation found','partners.py later','later knobs screened'),
('Step 4 restored all Dec 20',N+'step4-restored-all-2026-12-20/STEP4-RESTORED-ALL-REPORT.json','no holo or display simulation found','partners.py later','later knobs screened'),
('Step 4 bundle 10 Dec 27','/workspace/legal/bundle-10-tensor-ceramic-overflow-2026-12-27/step4/COMBINE-RESULTS.json','3D cube and laser prism interconnect','partners.py later','interconnect gain carried from t08a-review'),
('Step 4 bundle 11 Dec 27','/workspace/legal/bundle-11-3d-conical-stack-2026-12-27/step4','3D conical stack knobs','private/later-knobs-screen.csv','screened; most owed'),
('Step 4 old-TV ideas',N+'supermax-step4-','old-TV mechanisms','partners.py 145','folding screen modeled'),
('console test t08','tests/t08/RESULT.md','console with separate screen cooling','partners.py 039',f"screen {f1(P['040']['039']['screen_T_separate'])} C when cooled separately"),
('HyperID review t08a-review','tests/t08a-review/RESULT.md','wired HyperID about even with a chip package','partners.py 014',f"wired {P['040']['014']['wired']:.2f}x"),
('GEM combos t04-combos','tests/t04-combos/RESULT.md','GEM about even with a board','partners.py 016',f"GEM {P['040']['016']['gem']} K vs board {P['040']['016']['board']} K"),
('tensor engine t12','tests/t12/RESULT.md','display and holo workloads owed','partners.py 027','display driving and holo rendering are small shares'),
]
B=[
('layer stack','center-cooled stack','32 in, 25 W/K radiator',f"{f0(S['32_center_N1']['cap'])} W capacity, {f1(D['combined_stack']['kg'])} kg with radiator"),
('layer stack','0.3 mm vein tree','0.3 mm',f"{D['channels']['tree_0.3']['pumpW']:.2f} W pump"),
('light power','wired HyperID','fully wired copper',f"{P['040']['014']['wired']:.2f}x baseline"),
('outside DC','outside supply with dual DC inlets','48 V',f"{f1(D['dc']['loss2'])} W cable loss"),
('stand','mirrored double concave','55 in 1500R','best solo viewing; group viewing about even with flat'),
('stand','center disc stand','55 in',f"{D['stand']['55_disc']['area']:.3f} m2 footprint"),
('stand','moving diffuser','55 in','keeps full solo picture'),
('spread','40 mm chimney screen','55 in two-sided',f"{f1(C['55_40_0_0']['kg'])} kg, {f1(C['55_40_0_0']['T'])} C"),
('spread','holes and strip','55 in 40 mm',f"{f1(C['55_40_0.6_1']['kg'])} kg, {f1(C['55_40_0.6_1']['T'])} C"),
('specs','4K 120 Hz 1000 nits','700 W core',f"{f0(D['gfx']['700']['raster'])} raster fps"),
('Step 4 Dec 17','console plus display plus tamper','separate cooling',f"tamper adds {P['040']['025']['K_range'][0]} to {P['040']['025']['K_range'][1]} K"),
('holo filing','120 kHz sealed zones','5 zones',f"{f0(V['v5_filed_120']['voxels'])} voxels"),
('holo filing','LED mode','80 kHz',f"{f0(V['v5_led']['voxels'])} voxels, no laser hazard"),
('holo filing','hybrid retroreflector background','1080p','2.07 million background pixels'),
('combined holo notes','static assist on acoustic traps','80 kHz',f"{f0(V['v6_combined']['voxels'])} voxels"),
('this run','best holo','7 zones, 120 kHz, static assist, no laser',f"{f0(O['search_top'][0]['voxels'])} voxels at {f0(O['search_top'][0]['W'])} W"),
('this run','lightest chimney screen','10 mm gap, 0.5 mm glass, holes',f"{f1(D['search'][0]['kg'])} kg, {f1(D['search'][0]['T'])} C"),
('this run','combined display','55 in chimney with chin compute',f"{f1(D['combined']['55_0.5']['kg'])} kg, {f0(D['combined']['55_0.5']['gfx']['raster'])} fps"),
]
for fn,hdr,rows in (('PRIOR-TESTS.csv',['test','path','earlier_claim','retested_in','retest_finding'],T),('BEST-COMBOS.csv',['source','combo','settings','retest_result'],B)):
    with open(H+'/'+fn,'w',newline='') as f:
        w=csv.writer(f); w.writerow(hdr); w.writerows(rows)
for t in T:
    p=t[1] if t[1].startswith('/') else os.path.join(os.path.dirname(os.path.dirname(H)),t[1])
    assert os.path.exists(p),p
print(len(T),len(B))
