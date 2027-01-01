#  sims runner: every new *_98 sim + re-run every registered library sim + tests + needs_sim check
import sys,json,subprocess,collections
L='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'; sys.path.insert(0,L); import simlib as S
F=sorted(n for n in dir(S) if n.endswith('_98') and not n.startswith('_') and callable(getattr(S,n)))
out={f:getattr(S,f) for f in F}
out['space_watering_92 (by reference)']=S.space_watering_92; out['beam_86 (by reference, HelioMesh Prime)']=S.beam_86
out['drag_array_86 (the, reused)']=S.drag_array_86; out['surge_gate_86 (the, reused)']=S.surge_gate_86; out['motherload_hive_88 (the, reused)']=S.motherload_hive_88; out['coastline_90 (the, reused)']=S.coastline_90
reg=json.load(open(L+'/REGISTRY.json')); allrun={}; bad=[]
for s in reg['sims']:
    try: r=getattr(S,s['function']); allrun[s['function']]=(r.get('verdict','')[:24] if isinstance(r,dict) else 'list')
    except Exception as e: bad.append((s['function'],str(e)))
NEED=['HWATERPLAN1','HWTV1','HWTOCEAN1','HWTCOST1','HWT12FT1','HWTV1CAP1','HWTASR1','HWTMULTI1','HWTBRINE1','HWTBRACK1','HWTSECOND1','HWTV2','HWTPOWER1','HWTINTAKE1','HWTSTORM1','HWTSPIDEY1','HWTROUTE1','HWTINLAND1','HWTNATION1','HWTPHASE1','HWTBETTER1','HWTHELIO1','SEAL-SK','INV321','CHOICE130','CHOICE131','CHOICE132']
ALIAS={'HWTOCEAN1':'wt_intake_98','HWTCOST1':'wt_v2_system_98','HWTSECOND1':'wt_v2_system_98','CHOICE129':'wt_brine_minerals_98','CHOICE133':'wt_corridors_98','CHOICE134':'wt_brine_minerals_98','CHOICE135':'wt_storm_98','CHOICE136':'wt_storage_98'}
served=set(x for s in reg['sims'] for x in s['serves'])
needs_sim=[k for k in NEED+list(ALIAS) if k not in served and k not in ALIAS]
r=subprocess.run([sys.executable,'-m','unittest','test_simlib','-v'],cwd=L,capture_output=True,text=True)
res={'new':out,'new_count':len(F),'all_registered_rerun':len(allrun),'errors':bad,'needs_sim_left':needs_sim,'alias_served':ALIAS,'unittest_tail':r.stderr.strip.split('\n')[-3:]}
json.dump(res,open('sims/SIMS--RESULTS.json','w'),indent=1,default=str)
print(len(F),'new sims;',len(allrun),'registered re-run; errors',bad,'; needs_sim left',needs_sim); print(res['unittest_tail'])
