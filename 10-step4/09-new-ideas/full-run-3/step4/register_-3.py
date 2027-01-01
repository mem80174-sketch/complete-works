""" gate: register the  adds into a NEW run copy of the registry (combine-/REGISTRY--RUN.json),
built from the frozen LOOPSTART backup. The LIVE STEP4-SIM-LIBRARY/REGISTRY.json is NOT written by this script.
( pattern: register_.py only set executed flags on entries that already existed in the live registry; new entries are a different
kind of write, so they stay in this clearly named copy until he/parent decides.)"""
import json, os, sys, hashlib
S='/workspace/legal/09-new-ideas/full-run-/step4/'; sys.path.insert(0,S)
import sims_t4121u as S121, newk_t4121u as NK, newk_t4026u as N
FREEZE=open(S+'../scratch//REG_START_PATH.txt').read.strip
assert 'pre--LOOPSTART' in FREEZE
R=json.load(open(FREEZE)); ids={e['id'] for e in R['sims']}
OUT=S+'combine-/REGISTRY--RUN.json'
ADD='2026-12-03  gate (the go ; // adds;  all sims and fixes first)'
SERVES={
 'needs_hexshaft_count_n2up_len_':['','','','','HENG-HEXSHAFT-N2UP-T4122U1','HENG-HEXSHAFT-LEN-PUBHEIGHT-T4122U1','HENG-SHAFT-COUNT-SIZE-T4087U1','HENG-HEXSHAFT1','HENG-STARSHIPHEIGHT-REF1'],
 'needs_shaft_compart_compress_':['','','','','','HENG-SHAFT-COMPART-T4123U1','HENG-SHAFTS-COOLANT-FUEL1'],
 'needs_shaft_flowboost_':['','','','','','HENG-SHAFT-FLOWBOOST-T4123U1','HENG-SHAFTS-COOLANT-FUEL1'],
 'needs_shaft_modes_all_':['','','','HENG-SPLIT-TRIPOD-T4124U1','HENG-SHAFT-COMPART-T4123U1','HENG-SHAFT-FLOWBOOST-T4123U1','HENG-HEXSHAFT-N2UP-T4122U1'],
 'needs_engines_howgood_':['','HENG-HOWGOOD-T4092U1'],
 'needs_engines_bestcombo_':['','HENG-BESTCOMBO-T4092U1'],
 'needs_scale_hisstuff_':['','HSCALE-HISSTUFF-T4092U1',''],
 'needs_realrocket_hiseng_':['','HREALROCKET-HISENG-T4092U1',''],
 'bench_recorded_hcudagap1_':['HCUDAGAP1','','Q57'],
 'bench_recorded_hwholesyl_on_':['HWHOLESYL-ON','','',''],
 'bench_recorded_hwholesyl_off_':['HWHOLESYL-OFF','','',''],
 'sim_backfill__organizers_':['HALSR1','#87','',''],
 'sim_backfill__cooling_straps_':['#85','#86','#210','',''],
 'sim_backfill__capsule_fade_':['#257','#224','','HCAPDEGJ1'],
 'needs_engine_split_tripod_':['','','','','','','HENG-SPLIT-TRIPOD-T4124U1','HENG-SHAFTS-COOLANT-FUEL1','HENG-HEXSHAFT-N2UP-T4122U1'],
 'sim_pub18_public_refs_':[k[0] for k in N.PUB_T4015U if k[2].startswith('PUBLIC ')]+['','',''],
}
new=0
for i,f in S121.MODELS.items:
    assert i not in ids, i
    R['sims'].append({'id':i,'function':'sims_.py:'+f.__name__+' (dedicated first-order / rule check / recorded-bench re-read; see module docstring)','serves':SERVES[i],'added':ADD,'kind':'sim','needs_sim':True,'executed':None}); new+=1
tests=0
for k,t,o in NK.NEWK_T4121U:
    sims=[i for i,s in SERVES.items if k in s]
    R['sims'].append({'id':'test_item_%s_'%k,'function':'test for this item: its sims %s give worst<=middle<=best; output <= input (no over-unity); tier placement attached; fail on any unlabelled or invented number'%', '.join(sims),'serves':[k],'added':ADD,'kind':'test','needs_sim':True,'executed':False}); tests+=1
for k in SERVES['sim_pub18_public_refs_']:
    if not k.startswith('P'): continue
    R['sims'].append({'id':'test_item_%s_'%k,'function':'test for this item: its sims sim_pub18_public_refs_ give worst<=middle<=best; output <= input (no over-unity); tier placement attached; fail on any unlabelled or invented number (PUBLIC reference, not the)','serves':[k],'added':ADD,'kind':'test','needs_sim':True,'executed':False}); tests+=1
FIX={'test_item_HCUDAGAP1_':'bench_recorded_hcudagap1_','test_item_HWHOLESYL-ON_':'bench_recorded_hwholesyl_on_',
     'test_item_HWHOLESYL-OFF_':'bench_recorded_hwholesyl_off_','test_item_HALSR1_':'sim_backfill__organizers_'}
fixes=[]
for e in R['sims']:
    if e['id'] in FIX:
        old=e['function']; e['function']=old.replace(' give ',', %s give '%FIX[e['id']],1); assert e['function']!=old
        e['fix_']={'old':old,'new':e['function'],'why':' NOT RUN: only bench_reused / needs_sim sims were named;  adds a sim that actually executes (recorded-bench re-read or public first-order pointer)'}
        fixes.append(e['id'])
assert len({e['id'] for e in R['sims']})==len(R['sims'])
R.setdefault('_run_copy',{}).update({'source_freeze':FREEZE,'new_sims':new,'new_tests':tests,'test_fixes':fixes,'live_registry_written':False})
json.dump(R,open(OUT,'w'),indent=1); os.chmod(OUT,0o600)
print('run copy',OUT,'sims+tests',len(R['sims']),'new sims',new,'new tests',tests,'fixes',fixes)
print('sha256',hashlib.sha256(open(OUT,'rb').read).hexdigest)
