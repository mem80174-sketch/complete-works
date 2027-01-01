import json
P='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'
R=json.load(open(P))
have={s['function'] for s in R['sims']}
S={
'relay_can_fillers_':['PICK--1','HRELAYFILL1'],
'clear_carrier_fill_coat_clean_':['PICK--2','HCLEARCARRIER1','HRELAYFILL1'],
'fill_coat_clean_survey_':['PICK--1','HRELAYFILL1'],
'faraday_places_':['PICK--4','HFARADAY1','PICK--6'],
'gyro_stabilizer_options_':['PICK--3','HGYRO1','HPICK3258CONFIRM1'],
'prism_focus_spread_':['PICK--3','HPRISMFOCUS1'],
'capsule_dots_energy_':['PICK--4','HCAPDOTS1'],
'damper_types_cleaner_reuse_':['PICK--5','HDAMPCLEAN1','HDAMPTYPES1'],
'light_strip_layouts_':['PICK--6','HLAYOUTROT1'],
'pinhole_vent_cool_speed_':['PICK--1','HPINHOLE1'],
'hop_shapes_configs_':['PICK--2','HHOPCONFIG1'],
'pilot_feedback_sensors_':['PICK--3','HPILOTFB1'],
'clear_body_encase_':['PICK--4','HCLEARGEL1'],
'latch_shapes_sizes_materials_':['PICK--5','HLATCHSIZE1'],
'apply_prism_black_dimple_':['PICK--7','HAPPLYOTHERS1'],
'his_fin_ways_':['PICK--8','HFINWAY1'],
'filing_updates_':['PICK--7','HFILINGUPD1'],
'sealed_choices_':['CHOICE--%d'%i for i in range(1,7)],
'adopt_everywhere_':['PICK--%d'%i for i in range(1,7)]+['PICK--%d'%i for i in range(1,9)],
}
n=0
for fn,sv in S.items():
    if fn in have: continue
    R['sims'].append({'id':'LIB-'+fn,'function':fn,'serves':sv,'added':'-20261128'}); n+=1
json.dump(R,open(P,'w'),indent=1)
print('added',n,'total',len(R['sims']))
