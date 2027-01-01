#  FULL RUN copy (from the *_.py chain; that chain is NOT changed). Outputs only in full-run-/.
""" SEPARATE PHYSICS RANKINGS ( / : "the real ones that matter physics and such"; run right after the  loops maxed).
Reads ONLY the loop's physics results (LOOP-RESULTS-.json) and the isolated shape/wall model outputs. Keyword combine scores are NOT used.
Nothing locked; original and every variation kept; derived numbers labelled derived. NEW files only."""
import sys as _gs; _gs.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4442u  #  full write guard
import json, re, collections, time, math
S='/workspace/legal/09-new-ideas/full-run-/'; OLDP='/workspace/legal/09-new-ideas/full-run-/'
L=json.load(open(S+'step4/LOOP-RESULTS-.json')); SIMS=L['sims']; TESTS=L['tests']
def cls(v):
    t=str(v.get('verdict') or v.get('loop_verdict') or '').strip
    for c in ('PASS','PARTIAL','FAIL','MIXED','IMPROVED','SEALED','PRIVATE'):
        if t.startswith(c): return c
    st=str(v.get('status',''))
    if not st.startswith('executed'): return 'NOT_RUN'
    return 'LABEL'   # executed; verdict is a descriptive label, not a pass/fail
def serves(v):
    s=v.get('serves')
    if isinstance(s,str):
        try: s=eval(s,{})
        except Exception: s=[s]
    return [str(x).split(' ')[0] for x in (s or [])]
W={'PASS':1.0,'IMPROVED':1.0,'MIXED':0.5,'PARTIAL':0.5,'LABEL':0.5,'FAIL':0.0}
# 1. per-item physics standing
items=collections.defaultdict(list)
for k,v in SIMS.items:
    for it in serves(v): items[it].append((k,cls(v)))
rank=[]
for it,lst in items.items:
    sc=[W[c] for _,c in lst if c in W]
    if not sc: continue
    c=collections.Counter(c for _,c in lst)
    rank.append({'item':it,'physics_standing (share of its sims that hold on paper; derived)':round(sum(sc)/len(sc),3),'sims':len(lst),'counts':dict(c),'fail_sims':[k for k,cc in lst if cc=='FAIL']})
rank.sort(key=lambda r:(-r['physics_standing (share of its sims that hold on paper; derived)'],-r['sims'],r['item']))
# 2. fix / change: FAIL verdicts (as worded / at worst); 3. ordering problems; 4. not run
fails=[{'sim':k,'serves':serves(v)[:6],'verdict':str(v.get('verdict'))[:400],'has_pass_path':bool(re.search(r'PASS|keep|KEPT|PARTIAL',str(v.get('verdict'))))} for k,v in SIMS.items if cls(v)=='FAIL']
order=collections.Counter(p.split(':')[0] for v in TESTS.values if str(v.get('status','')).startswith('PARTIAL') for p in v.get('problems',[]))
notrun=[{'sim':k,'status':v.get('status')} for k,v in SIMS.items if not str(v.get('status','')).startswith('executed')]
# 5. shape / frame / engine physics rankings from the wall sweep (the heights x the diameters x wall steps)
WR=SIMS   # : wall sweep from THIS run's executed loop records (the wall steps only), not the isolated  file
tabs={'photo shape':WR['needs_inout_wall_sweep_photo_']['table']}
for k,v in WR['needs_inout_wall_sweep_sketch3_']['table'].items: tabs[k.split(' (')[0]]=v['table']
CF=[m for m in next(iter(next(iter(tabs['photo shape'].values))['diameters'].values))['caps_derived'] if m.startswith('CFRP')][0]
shape=[]
for oname,T in tabs.items:
    for hk,h in T.items:
        if not hk.startswith('option'): continue
        for dk,d in h['diameters'].items:
            cap=d['caps_derived'][CF]; mn=cap['min_wall_standing_full_in (buckling margin = 1, water-equivalent full, derived)']; fly=cap['flying_vehicle_cap_in (structure 10% of loaded mass, PUBLIC practice; derived)']
            ok=[r for r in d['steps'].values if r['wall_in']>=mn and r['materials'][CF]['within_flying_10pct_practice']]
            low=ok[0] if ok else None; o=d['outside_proportionate (the ratios, derived)']
            shape.append({'outline':oname,'height_m':h['height_m'],'diameter':dk,'max_diameter_m':o['max_diameter_m (the outline at this height and diameter option, derived)'],
              'outer_volume_m3':o['outer_volume_m3 (= zero-wall upper bound, derived)'],'min_standing_wall_in':mn,'flying_cap_in':fly,
              'window_steps_in (holds standing AND within flying 10%; derived)':[r['wall_in'] for r in ok],
              'at_thinnest_window_step':None if not low else {'wall_in':low['wall_in'],'inside_capacity_m3':low['inside_capacity_m3 (wall subtracted, derived)'],'shell_mass_t':low['materials'][CF]['shell_mass_t (derived)'],
                 'hoop_bar':low['materials'][CF]['hoop_pressure_capacity_bar_at_design_strength_widest_section (p = sigma t / R, no safety factor)'],'buckling_margin':low['materials'][CF]['buckling_margin_standing_full (sigma_cr/sigma_weight; >1 = holds on paper)']},
              'at_thickest_window_step':None if not ok else {'wall_in':ok[-1]['wall_in'],'inside_capacity_m3':ok[-1]['inside_capacity_m3 (wall subtracted, derived)'],'hoop_bar':ok[-1]['materials'][CF]['hoop_pressure_capacity_bar_at_design_strength_widest_section (p = sigma t / R, no safety factor)']}})
has=[s for s in shape if s['at_thinnest_window_step']]
R_frame=sorted(has,key=lambda s:-s['at_thinnest_window_step']['inside_capacity_m3'])
R_light=sorted(has,key=lambda s:s['at_thinnest_window_step']['shell_mass_t']/max(s['at_thinnest_window_step']['inside_capacity_m3'],1))
R_engine=sorted(has,key=lambda s:-s['at_thickest_window_step']['hoop_bar'])
R_window=sorted(has,key=lambda s:-len(s['window_steps_in (holds standing AND within flying 10%; derived)']))
empty=[(s['outline'],s['height_m'],s['diameter']) for s in shape if not s['at_thinnest_window_step']]
def brief(lst,f,n=12): return [dict(outline=s['outline'],height_m=s['height_m'],diameter=s['diameter'].split(' (')[0],value=f(s)) for s in lst[:n]]
I128=SIMS   # : this run's executed records
out={'run':' run,  pass (every executed sim called this pass) SEPARATE PHYSICS RANKINGS (after LOOP-RESULTS-: pass 2 unchanged vs pass 1; not , not )','generated':time.strftime('%Y-%m-%d %H:%M PT'),
 'rule':'Physics results only (loop verdicts and on-paper first-order models), NOT keyword combine scores. Nothing locked; choice open. Derived numbers are derived, not the written numbers.',
 'loop':{'passes':L['passes'],'sims_executed':sum(1 for v in SIMS.values if str(v.get('status','')).startswith('executed')),'sims_total':len(SIMS),'tests':dict(collections.Counter(v.get('status') for v in TESTS.values))},
 'verdict_classes':dict(collections.Counter(cls(v) for v in SIMS.values)),
 'A_item_physics_standing_ranked':rank,
 'B_fix_or_change_FAIL_verdicts':fails,
 'C_fix_ordering_notes (sims whose worst/mid/best order breaks; tests PARTIAL)':dict(order),
 'D_add_or_run_not_executed':notrun,
 'E_shape_frame_engine':{'material':CF,'note':'the outlines x the heights 120-128 m x the diameters 6-21 m + proportional; window = wall steps that hold standing full (public knocked-down buckling) AND keep structure <= 10% of loaded mass (public practice). Derived on paper.',
   'frame_capacity_ranked (inside m3 at the thinnest window wall)':brief(R_frame,lambda s:s['at_thinnest_window_step']['inside_capacity_m3']),
   'lightest_shell_per_capacity_ranked (t per m3)':brief(R_light,lambda s:round(s['at_thinnest_window_step']['shell_mass_t']/s['at_thinnest_window_step']['inside_capacity_m3'],5)),
   'engine_pressure_ranked (bar at the thickest window wall)':brief(R_engine,lambda s:s['at_thickest_window_step']['hoop_bar']),
   'widest_wall_window_ranked (number of window steps)':brief(R_window,lambda s:s['window_steps_in (holds standing AND within flying 10%; derived)']),
   'no_window (min standing wall > flying cap; would need change)':empty,'all_cases':shape},
 'F__variation_rankings (outline thin/bulge/move, from the isolated  models)':{k:I128[k]['rankings_on_paper_not_locked'] for k in ('needs_inout_photo_shape_frame_engine_','needs_inout_sketch_three_frame_engine_')}}
# : G real-physics replacements (from the loop's own executed records)
M=SIMS.get('needs_liftoff_massratio_derived_',{}); BY=(M.get('cases') or {}).get('by_outline_height_diameter (min/max MR over standing walls, fuels, O/F; derived)',{})
mr=[{'outline':o,'case':hd,'MR_min':v[0],'MR_max':v[1]} for o,d in BY.items for hd,v in d.items if v]
none_=[(o,hd) for o,d in BY.items for hd,v in d.items if not v]
out['G_real_physics_this_run_ (models first written at , called again in this  pass; derived; replaces EXAMPLE inputs; old EXAMPLE results kept recorded)']={
 'liftoff_mass_ratio_upper_ranked (shell-only dry mass; upper bounds)':sorted(mr,key=lambda x:-x['MR_max'])[:15],
 'liftoff_mass_ratio_lowest (least margin)':sorted(mr,key=lambda x:x['MR_max'])[:10],
 'liftoff_no_standing_case (would need change)':none_,
 'liftoff_summary':{k:M.get(k) for k in ('worst','mid','best','unit','verdict')},
 'flowboost_battery_slope':{k:SIMS.get('needs_shaft_flowboost_derived_',{}).get(k) for k in ('worst','mid','best','unit','verdict')},
 'INV021_shell_buckling':{k:SIMS.get('needs_inv021_shell_buckling_',{}).get(k) for k in ('worst','mid','best','unit','verdict')},
 'INV037_square_cube':{k:SIMS.get('needs_inv037_scale_selfweight_',{}).get(k) for k in ('worst','mid','best','unit','verdict')},
 'HDF1_grating':{k:SIMS.get('needs_hdf1_grating_',{}).get(k) for k in ('worst','mid','best','unit','verdict')},
 'generic_load_kernel_FAILs_with_item_real_sim':{k:v.get('item_specific_real_sim_') for k,v in SIMS.items if v.get('item_specific_real_sim_')},
 'labelled_triples_not_ordered (bookkeeping)':sorted(k for k,v in SIMS.items if v.get('slots_are_labels_')),
 're_slotted (bookkeeping)':sorted(k for k,v in SIMS.items if v.get('original_slots_'))}
# : H vehicle requirements for the ENGINE on the FRAME (replaces shell-only as the vehicle result; the engine not invented)
V=SIMS.get('needs_vehicle_requirements_',{})
out['H_vehicle_requirements_ (the engine must meet; PUBLIC filler labelled; closure needs_sim until the engine mass and Isp exist)']={k:V.get(k) for k in ('worst','mid','best','unit','verdict','cases','needs_sim_his_engine','public_filler')}
out['I_physics_verdicts_in_tests (: not hidden)']=dict(collections.Counter(v.get('status') for v in TESTS.values))
# : test FAIL count reconciled with the ranking file (same numbers in both)
_ft={k:v for k,v in TESTS.items if str(v.get('status','')).startswith('FAIL')}
_B={b['sim'] for b in out['B_fix_or_change_FAIL_verdicts']}
_phys={k:sorted(s_ for s_,x in (v.get('physics_verdicts') or {}).items if str(x).startswith('FAIL')) for k,v in _ft.items}
out['J_test_FAIL_reconciliation_']={'tests_FAIL_in_loop':len(_ft),'tests_FAIL_from_physics_sims':sum(1 for k in _ft if _phys[k]),
  'tests_FAIL_not_physics':{k:_ft[k].get('info') for k in _ft if not _phys[k]},'distinct_FAIL_sims_in_section_B':len(_B),
  'every_physics_test_FAIL_traces_to_section_B':all(set(v)<=_B for v in _phys.values),'per_test':_phys,
  'note':'tests FAIL (item tests) and section B (distinct sims with a FAIL verdict) count different things; every physics test FAIL traces to a section-B sim; nothing reads all-pass.'}
json.dump(out,open(S+'SEPARATE-PHYSICS-RANKINGS-.json','w'),indent=1)
print(json.dumps({k:(v if k in ('loop','verdict_classes') else None) for k,v in out.items if k in ('loop','verdict_classes')}))
print('items ranked',len(rank),'top',[(r['item'],r['physics_standing (share of its sims that hold on paper; derived)'],r['sims']) for r in rank[:8]])
low=[r for r in rank if r['physics_standing (share of its sims that hold on paper; derived)']<0.5]; print('items < 0.5:',len(low),[(r['item'],r['physics_standing (share of its sims that hold on paper; derived)'],r['sims']) for r in low[:40]])
print('fails',len(fails),'without a PASS/keep path',[f['sim'] for f in fails if not f['has_pass_path']])
print('ordering',dict(order)); print('notrun',len(notrun))
E_=out['E_shape_frame_engine']
for k in ('frame_capacity_ranked (inside m3 at the thinnest window wall)','lightest_shell_per_capacity_ranked (t per m3)','engine_pressure_ranked (bar at the thickest window wall)','widest_wall_window_ranked (number of window steps)'):
    print('\n',k); [print('  ',x) for x in E_[k][:6]]
print('no window',len(empty),empty[:20]); print('cases',len(shape))
