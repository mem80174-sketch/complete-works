import json, csv, os
H=os.path.dirname(os.path.abspath(__file__))
J=lambda n: json.load(open(H+'/raw/'+n+'.json'))
V,E,F,P,S,R,X=J('versions'),J('ecosystem'),J('float'),J('partners'),J('search'),J('retest'),J('extra')
pc='/workspace/legal/private-concepts/'; rv='/workspace/rev6-prov/'
f0=lambda x:f'{x:.0f}'
C=E['cartridges']; D=C['bays']['drop_in']
rows=[
('chassis sizing',pc+'chassis_sizing_study.py','chassis shapes sized for controller bays and cartridge slots','versions.py shells',f"flat hexagon 120 mm holds {V['shells']['flat_hex_prism']['L']:.1f} L on the flagship base"),
('airflow and louver study',pc+'console_airflow_louver_study.py','anti-dust louver sizing for the flat hexagon','versions.py dust',f"filter loss 4 to 32 Pa cuts {f0(V['dust']['4'])} to {f0(V['dust']['32'])} W"),
('heat-first vent mesh study',pc+'console_heatfirst_vent_mesh_study.py','more exhaust walls and taller bands add cooling','retest.py vents',f"holds with diminishing returns: 1 wall {f0(R['vents_1'])} W, 5 walls {f0(R['vents_5'])} W"),
('max-ceiling loop',pc+'console_max_ceiling_loop.py','seven loops on thermal, controller, keyboard, cartridges, tandem, legacy and combinations','retest.py; ecosystem.py',f"cartridge needs a spreader path; OCuLink carries 4K120; keyboard needs pad friction {R['keyboard_mu']:.2f}; Qi pad sheds {R['qi_heat_W']['15']:.1f} W at 15 W"),
('amphitheater vortex study',pc+'console_amphitheater_vortex_study.py','center hot core hybrid beats the center-fan layout','retest.py center',f"with heat pipes both tie at {f0(R['center_core_hp'])} W; with plain aluminum the shorter fins of the center-fan layout win; swirl not modeled"),
('polyhedra vertex sweep',pc+'console_polyhedra_vertex_sweep.py','hex cupola best real shape; wavy rim got an assumed 1 dB credit','versions.py shells; retest.py ripple','shell shape barely changes airflow; ripple gain depends on its coefficient drop'),
('cupola hybrid verify',pc+'console_cupola_hybrid_verify.py','150 mm cooler than 145 mm','versions.py bodies',f"holds slightly: {f0(V['bodies']['cupola_150']['W'])} vs {f0(V['bodies']['cupola_145']['W'])} W"),
('full system verify 150 mm',pc+'console_full_system_verify_150mm.py','150 mm layout fits; 8.62 L volume','versions.py shells',f"volume reproduced at {V['shells']['cupola_150']['L']:.2f} L; internal fit not re-CADed"),
('flipped hex airflow',pc+'flipped-hex-airflow-sim-2026-12-12/flipped_hex_sim.py','diamond ties cupola on heat and adds volume; 76 mm waist warmer from assumed swirl','versions.py shells',f"holds: {V['shells']['diamond_flagship']['L']:.1f} L vs {V['shells']['cupola_150']['L']:.1f} L; shape loss negligible; swirl not modeled"),
('hybrid grip sim',pc+'grip-hybrid-sim-2026-12-12/hybrid_grip_sim.py','arched grip on a compound-cant bridge wins','ecosystem.py controllers','cant reduces forearm rotation; comfort needs a hand test'),
('rev4 precision CAD',pc+'rev4-precision-cad-2026-12-12/rev4_verify.py','geometry checks of the 150 mm shell','console_model.py validation','volume reproduced at 10.68 L'),
('rev4 fan probe',pc+'rev4-precision-cad-2026-12-12/fan_probe.py','three-branch fan speed balance','versions.py fan_timing, top_flow','top flow turns negative when the top fan runs below about 0.6 of rear speed'),
('rev5 hex diamond sweep',pc+'rev5-hex-diamond-sim-2026-12-12/run_rev5_hex_diamond_sweep.py','Layout G best, F close; 165 mm shell cools more','versions.py layouts; retest.py heights',f"G {f0(V['layouts']['G']['W'])} W vs A {f0(V['layouts']['A']['W'])} W; F ties G; taller fins add little"),
('rev6 drawer-free sweep',pc+'rev6-hex-diamond-drawerfree-2026-12-12/run_rev6_drawerfree_sweep.py','taller fins raise 394 to 424 W','retest.py heights; extra.py',f"smaller: {f0(R['heights']['56.74'])} to {f0(R['heights']['69.74'])} W; with the earlier 5 mm pitch fins {f0(X['rev6_fins_5mm_pitch'])} W"),
('lead-in compare',rv+'leadin_compare.py','tangent arc lead-in lowest force','ecosystem.py leadin',f"holds at equal length: arc {C['leadin']['arc_68_0.2']:.1f} N vs straight {C['leadin']['straight_68_0.2']:.1f} N"),
('short-edge lead-in',rv+'leadin_compare_shortedge.py','short-edge insertion lead-in','ecosystem.py leadin','same arc result applies'),
('short-edge lead-in soft spring',rv+'leadin_compare_shortedge_k075.py','0.75 N/mm spring','ecosystem.py leadin_soft',f"{C['leadin_soft']['0.75']:.1f} N at 0.75 N/mm"),
('spring sweep',rv+'spring_sweep_shortedge.py','softer springs cut force','ecosystem.py leadin_soft',f"holds: {C['leadin_soft']['2.0']:.1f} N to {C['leadin_soft']['0.5']:.1f} N"),
('XL thermal model',rv+'thermal_xl/xl_thermal_model.py','XL cartridge temperature near the core','ecosystem.py bays',f"bare cartridge {D['T_8W_bare']:.0f} C; needs a spreader path"),
('vertical fit',rv+'thermal_xl/fit_vertical.py','vertical and tilted pocket placement','ecosystem.py bays','1 mm tilt changes almost nothing; fit geometry not rerun'),
('pocket fit',rv+'thermal_xl/fit_pocket2.py','feasible pocket positions','none','not rerun: geometric fit only'),
('lock options',rv+'thermal_xl/lock_options.py','edge grip and pad lock forces','ecosystem.py clamp','clamp 3.3 to 4.5 N'),
('shutter pad',rv+'thermal_xl/shutter_pad.py','moving front pad with a flexible strap','ecosystem.py bays','pad also serves as heat clamp'),
('freed space',rv+'thermal_xl/freed_space.py','freed plane for storage','versions.py power','storage fill costs GPU watts'),
('drop-in model',rv+'staged_flagship/analysis/dropin_model.py','gravity seat and self-locking hook','ecosystem.py bays','landing 1.17 m/s; hook self-locks only above friction 0.18'),
('eight-layer strap',rv+'staged_flagship/analysis/strap8.py','2.4 W/K strap holds cartridge near 33 C','ecosystem.py strap',f"strap is {C['strap_W_per_K']['8']:.1f} W/K; the spreader to room decides: {D['T_8W_natural_spreader']:.0f} C natural, {D['T_8W_fan_spreader']:.0f} C in fan air"),
('thermal v2',rv+'staged_flagship/analysis/thermal_v2.py','pocket temperatures by orientation','ecosystem.py bays','bays within a few degrees of each other'),
('flat bay compare',rv+'staged_flatbay/flatbay_compare.py','large-face pads preferred','ecosystem.py bays','face pads give the heat path'),
('cartridge shape',rv+'staged_cartshape/cartshape_compare.py','rectangle has most area','ecosystem.py shapes','holds'),
('ripple compare',rv+'staged_ripple/ripple_compare.py','ripples give a small outer heat gain','retest.py ripple','gains only if coefficient drop is below the area gain'),
('wall shed compare',rv+'staged_wallshed/wallshed_compare.py','heat-linked metal facets shed up to 78 W','versions.py wall_shed',f"smaller: aluminum {f0(V['wall_shed']['aluminum']['W_at_45C'])} W, polymer {f0(V['wall_shed']['polymer']['W_at_45C'])} W at 45 C"),
('potting model',rv+'staged_potting/analysis/potting_model.py','potting in the heat path adds temperature','partners.py 025','holds: 0.3 to 2 C'),
('potting coupled',rv+'staged_potting/analysis/potting_coupled.py','potted cartridge and drives sharing a spreader','partners.py 025','same penalty'),
('super cable console',rv+'staged_supercable_console/sc_model.py','outside supply moves heat out; inside trunk gains little','versions.py power; partners.py 010','holds'),
('super cable flagship',rv+'staged_supercable_console/flagship/sc_flag_model.py','outside supply buys about 27 W of headroom','versions.py power',f"GPU budget {f0(V['power']['inside_psu']['gpu']['W'])} to {f0(V['power']['outside_dc']['gpu']['W'])} W"),
('rear bay thermal',rv+'staged_supercable_console/flagship/rearbay_thermal/rb_thermal.py','storage temperature in the freed block','versions.py power','nine drives cost about 40 W of GPU budget'),
('DC power',rv+'staged_dcpower/power_dc.py','outside AC-DC for displays','partners.py 040','separate cooling keeps 36 W more for the GPU'),
('satellite link',rv+'staged_satlink/satlink_model.py','satellite wins at long range','ecosystem.py satlink',f"holds beyond about {f0(E['satlink']['breakeven_km'])} km"),
('ground mesh',rv+'staged_satlink/satlink_mesh_model.py','mesh needs high density','ecosystem.py mesh','holds: about 530 per km2 at 60 m range'),
('relay drone',rv+'staged_satlink/satlink_drone_model.py','drone extends coverage','ecosystem.py drone',f"about {f0(E['drone']['0.25']['minutes'])} minutes per charge"),
('spread and weight study',rv+'staged_spread/scripts/run_spread.py','ribbed shells and a split base spreader cut weight','retest.py ribbed, spreader',f"ribbed shell {R['ribbed']['saving']*100:.0f}% lighter at equal stiffness; split spreader conducts less"),
('vent holes and edge strip',rv+'staged_spread/scripts/run_holes.py','display vent holes and perimeter strip','none','display test, not rerun'),
('stand study',rv+'staged_stand/stand_model.py','display stand options','none','display test, not rerun'),
('monitor thermal',rv+'staged_monitor/monitor_thermal.py','display heat','partners.py 040','display partner only'),
('GEM study',rv+'staged_gem/gem_sim2.py','GEM carrier','partners.py top_tier_compute','about even with a board'),
('compute screen match',rv+'staged_specs/compute_screen_match.py','RTX 5080 class gives about 73 fps','extra.py floor_0p8',f"matches the conservative case: {f0(X['floor_0p8']['0.09']['fps'])} fps"),
('4K ray tracing check','/workspace/legal/09-new-ideas/console-4k-rt-check-2026-12-19/run_console_4k_rt_check.py','only tandem clears 60 fps RT','retest.py rt_stack; extra.py',f"holds for 5080 class; a 5090 clears it alone if die resistance is under {X['Rdie_for_60fps_RT']:.3f} K/W"),
('fair retest console','/workspace/legal/fair-retest-2026-12-29/batch1-devices/13-console/console.py','shape does not change cooling','versions.py shell_physics','holds'),
('fair retest reviewed','/workspace/legal/fair-retest-2026-12-29/batch1-reviewed/13-console/console2.py','taller fins help a little','retest.py heights','holds'),
('fair retest fins','/workspace/legal/fair-retest-2026-12-29/batch1-reviewed/13-console/fins2.py','fin material and height','versions.py optimized','heat pipes matter most'),
('levitating console sim','/workspace/legal/bundle-10-tensor-ceramic-overflow-2026-12-27/part8_sim/levit_console_b09mats_sim.py','5 to 32 W hover, 88% wireless, 360 degree cooling','float_model.py; search.py tiers','filed magnets float at 51 to 65 mm; wireless loss similar; passive shell cannot shed 150 W'),
('fair retest float','/workspace/legal/fair-retest-2026-12-29/batch3-devices/tests/041_float/test.py','about 32 W wireless loss','float_model.py wpt','holds'),
('HyperID review','tests/t08a-review/RESULT.md','crystal and HyperID on the console core','partners.py top_tier_compute','crystal about 5% ahead; HyperID modules behind'),
('GEM and interconnect combos','tests/t04-combos/RESULT.md','GEM about even with a board','partners.py top_tier_compute','carried into the top tier'),
('math and lane system','tests/t12/RESULT.md','about even on ordinary data','COMBOS-OWED','not rerun inside the console'),
]
with open(H+'/PRIOR-TESTS.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['test','path','earlier_claim','retested_in','retest_finding']); w.writerows(rows)
with open(H+'/private/PRIOR-TESTS-PRIVATE.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['test','path','earlier_claim','retested_in','retest_finding'])
    w.writerow(['fluid levitation core','/workspace/legal/trade-secrets-private/LOAD-BEARING-FLUID-LEVITATION-DEC11/sims/sim_fluid_levitation_core.py','trapped-field superconducting bearing carries the load','private/private_model.py; float_model.py fluid','cooler cost 10 to 139 W per watt of cryostat load'])
    w.writerow(['sealed hybrids','/workspace/legal/trade-secrets-private/STEP4-SEALED-HYBRIDS-2026-12-17/run_sealed_hybrids.py','sealed hybrid combinations','private/COMBOS-OWED-PRIVATE.csv','not rerun'])
b=S['top'][0]
bc=[
('amphitheater study','center hot core with fans around','same fans and fin volume',f"ties center fan with heat pipes at {f0(R['center_core_hp'])} W"),
('amphitheater study','detachable charger','15 W Qi',f"{R['qi_heat_W']['15']:.1f} W of heat moved off the top deck"),
('polyhedra sweep','hex cupola','150 mm',f"{f0(V['bodies']['cupola_150']['W'])} W"),
('polyhedra sweep','wavy rim','ripple amplitude 0.1',f"needs coefficient drop under {R['ripple']['0.1']['h_drop_breakeven']*100:.0f}%"),
('flipped hex','diamond waist 50 mm flare 8','150 mm',f"{V['shells']['diamond_flagship']['L']:.1f} L"),
('flipped hex','diamond waist 76 mm','150 mm',f"{V['shells']['diamond_76mm_waist']['L']:.1f} L, same cooling without swirl"),
('rev5','Layout G','69.74 mm fins',f"{f0(V['layouts']['G']['W'])} W"),
('rev5','Layout F','69.74 mm fins',f"{f0(V['layouts']['F']['W'])} W"),
('rev5','Layout D','69.74 mm fins',f"{f0(V['layouts']['D']['W'])} W"),
('rev5','165 mm tall shell','80 mm fins',f"{f0(R['heights']['80'])} W"),
('rev6','drawer-free flagship','69.74 mm fins',f"{f0(V['bodies']['flagship']['W'])} W"),
('rev6','drawer-free flagship with earlier fins','5 mm pitch, 1.5 mm fins',f"{f0(X['rev6_fins_5mm_pitch'])} W"),
('hybrid grip','compound-cant grip','25 deg cant','forearm rotation 25 deg less than flat'),
('max-ceiling loop 7','cartridge clamped to front plate','8 W, natural spreader',f"{D['T_8W_natural_spreader']:.0f} C"),
('flagship bay','drop-in with eight-layer strap','8 W, spreader in fan air',f"{D['T_8W_fan_spreader']:.0f} C"),
('lead-in','tangent arc','18 mm lead',f"{C['leadin']['arc_68_0.2']:.1f} N"),
('super cable flagship','outside DC with cooling fill','130 cm3',f"{V['power']['cool_fill_130.25']['gpu']['raster']:.1f} fps"),
('wall shed','metal wall shed','aluminum',f"{f0(V['wall_shed']['aluminum']['W_at_45C'])} W"),
('spread study','ribbed polymer shell','2 mm wall, 4 mm ribs',f"{R['ribbed']['saving']*100:.0f}% lighter"),
('spread study','split base spreader','0.6 mm graphite-aluminum',f"spreading conductance {R['spreader']['sandwich_kgt']/R['spreader']['solid_kgt']*100:.0f}% of solid"),
]
for k,v in R['ribbed_items'].items():
    bc.append(('spread study','ribbed '+k.replace('_',' '),'earlier winning rib sizes',f"{v*100:.0f}% lighter wall at equal stiffness"))
bc+=[
('4K RT check','memory feed gain','1.5x on half the frame',f"{R['rt_stack']['5080_mem1.5_f0.5']:.0f} fps RT"),
('4K RT check','liquid block','cold plate 0.05 K/W',f"{f0(P['013']['0.05']['W'])} W"),
('4K RT check','tandem full stack','second 5080 at 0.5 scaling',f"{R['rt_stack']['5080_plus_tandem_0.5']:.0f} fps RT"),
]
for k,t in S['tiers'].items():
    bc.append(('floating console tiers',k,t['substance'],f"sealed path sheds {t['sealed_W_at_20K']:.0f} W; extra power {t['extra_W']:.0f} W; link {t['link_gbps']} Gb/s"))
bc.append(('this run','best retail combination',f"layout {b['layout']}, 69.74 mm heat-pipe fins, cooling fill, aluminum wall, dual DC",f"{f0(b['W'])} W, {b['fps']:.0f} fps raster, {b['rt']:.0f} fps RT"))
with open(H+'/BEST-COMBOS.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['source','combo','settings','retest_result']); w.writerows(bc)
print(len(rows),len(bc))
