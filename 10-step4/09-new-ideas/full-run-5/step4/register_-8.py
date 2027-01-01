#  FULL RUN copy (from the *_.py chain; that chain is NOT changed). Outputs only in full-run-/.
""" FULL RUN: run copy of the registry = frozen LOOPSTART backup of the LIVE registry (already holds the / adds)
+ the  run-copy entries that were never written live (16 gate sims, 27 tests) + the 4  test fixes. Live REGISTRY.json is NOT written."""
import sys as _gs; _gs.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4448u  #  full write guard
import json, hashlib, os
S='/workspace/legal/09-new-ideas/full-run-/step4/'; OLD='/workspace/legal/09-new-ideas/full-run-/step4/'; import sys as _sx; _sx.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); _sx.path.insert(1,OLD)
FREEZE=open(S+'../scratch/REG_START_PATH.txt').read().strip(); assert 'pre--LOOPSTART' in FREEZE
R=json.load(open(FREEZE)); ids={e['id']:i for i,e in enumerate(R['sims'])}
R121=json.load(open(OLD+'combine-/REGISTRY--RUN.json'))
added=[];fixed=[]
for e in R121['sims']:
    if e['id'] not in ids: R['sims'].append(e); added.append(e['id'])
    elif 'fix_' in e: R['sims'][ids[e['id']]]=e; fixed.append(e['id'])
assert len({e['id'] for e in R['sims']})==len(R['sims'])
R['_run_copy']={'source_freeze':FREEZE,'carried_from__run_copy':len(added),'_fixes_carried':fixed,'live_registry_written':False}
OUT=S+'combine-/REGISTRY--RUN.json'; json.dump(R,open(OUT,'w'),indent=1); os.chmod(OUT,0o600)
print('run copy',len(R['sims']),'carried',len(added),'fixes',fixed); print('sha256',hashlib.sha256(open(OUT,'rb').read()).hexdigest())
