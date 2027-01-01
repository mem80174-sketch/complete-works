""": add ONLY the missing the entries to the LIVE STEP4-SIM-LIBRARY/REGISTRY.json (entries appended; nothing else touched; same indent=1 format the loader reads).
Run once after backup. Also runs the four new models IN ISOLATION (not a loop, not the separate rankings) and writes RESULTS--INOUT-ISOLATED.json."""
import json, sys, hashlib, os, time
S='/workspace/legal/09-new-ideas/full-run-/step4/'; sys.path.insert(0,S)
import sims_t4128u as M, newk_t4128u as NK
LIVE='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'
OUTR='/workspace/legal/09-new-ideas/full-run-/RESULTS--INOUT-ISOLATED.json'
ADD='2026-12-03 - (the instructions: always put new items/sims/results into the master; sims derive size/capacity from the made things + public physics + size references; outside/inside tests that were supposed to be in)'
RES={i:f for i,f in M.MODELS.items}
json.dump({'run':'- ISOLATED execution of the four new models only (no loop, no combine, no separate rankings)','at':time.strftime('%Y-%m-%d %H:%M:%S PT'),'results':RES},open(OUTR,'w'),indent=1,default=str); os.chmod(OUTR,0o600)
R=json.load(open(LIVE)); ids={e['id'] for e in R['sims']}
INOUT=['','','','','','','HSHAPE-PHOTO-INOUT1','HENG-INOUT-FRAME1','HENG-INOUT-ENGINE1','HENG-SKETCH1']
SERVES={
 'needs_inout_photo_shape_frame_engine_':INOUT+['HENG-INOUT-PHOTO-T4128U1','HENG-INOUT-FRAME-AND-ENGINE-T4128U1','HSTD-SIMS-DERIVE-T4129U1','HSTD-RANKINGS-REAL-T4128U1'],
 'needs_inout_sketch_three_frame_engine_':['','','HENG-SKETCH1','HENG-INOUT-FRAME1','HENG-INOUT-ENGINE1','HENG-INOUT-SKETCH3-T4128U1','HENG-INOUT-FRAME-AND-ENGINE-T4128U1','HSTD-SIMS-DERIVE-T4129U1','HSTD-RANKINGS-REAL-T4128U1'],
 'needs_inout_frame_engine_capacity_fuels_':['','','','HENG-INOUT-FRAME1','HENG-INOUT-ENGINE1','HENG-INOUT-FRAME-AND-ENGINE-T4128U1','HFUELBATT-INDEX-T4128U1','HSTD-SIMS-DERIVE-T4129U1'],
 'needs_fuelbatt_derived_flowboost_input_':['','','','','','','','HENG-FUEL-STRONGSHORT1','HENG-SHAFT-FLOWBOOST-T4123U1','HFUELBATT-DERIVED-FLOWBOOST-T4128U1','HFUELBATT-INDEX-T4128U1','HSTD-SIMS-DERIVE-T4129U1'],
}
new=[]
for i,f in M.MODELS.items:
    assert i not in ids,i; v=RES[i]
    new.append({'id':i,'function':'sims_.py:%s (the drawings enlarged to the three public comparison heights; first-order public geometry/physics; derived on-paper numbers; not locked; chained via ships_.MODELS)'%f.__name__,'serves':SERVES[i],'added':ADD,'needs_sim':True,'kind':'sim',
      'cases':{'_isolated':{'worst':v['worst'],'mid':v['mid'],'best':v['best']}},'executed':True,'executed_in':' isolated execution (sims_.py only; not a loop; results RESULTS--INOUT-ISOLATED.json)',
      'loop_status':'executed ( isolated; on-paper derived first-order; nothing locked)','loop_verdict':v['verdict'][:900],'unit':v['unit'],'closure':'item_specific_first_order'})
tests=[]
TS={'HENG-INOUT-PHOTO-T4128U1':[0,2],'HENG-INOUT-SKETCH3-T4128U1':[1,2],'HENG-INOUT-FRAME-AND-ENGINE-T4128U1':[0,1,2],'HFUELBATT-DERIVED-FLOWBOOST-T4128U1':[3],'HFUELBATT-INDEX-T4128U1':[2,3],
    'HSTD-SIMS-DERIVE-T4129U1':[0,1,2,3],'HSTD-RANKINGS-REAL-T4128U1':[0,1],'HSTD-MASTER-ALWAYS-T4128U1':[0,1,2,3]}
names=list(M.MODELS)
for k,t,o in NK.NEWK_T4128U:
    sims=', '.join(names[j] for j in TS[k])
    tid='test_item_%s_'%k; assert tid not in ids
    tests.append({'id':tid,'function':'test for this item: its sims %s give worst<=middle<=best; output <= input (no over-unity); tier placement attached; fail on any unlabelled or invented number'%sims,'serves':[k],'added':ADD,'kind':'test','needs_sim':True,'executed':False})
R['sims']+=new+tests
s=json.dumps(R,indent=1)
json.dump(json.loads(s),open('/dev/null','w'))   # confirm valid JSON
open(LIVE,'w').write(s)
chk=json.load(open(LIVE)); assert len(chk['sims'])==len(R['sims'])
print('live registry entries added',len(new),'sims +',len(tests),'tests; total',len(chk['sims']))
print('sha256',hashlib.sha256(open(LIVE,'rb').read).hexdigest)
