"""Re-run each trigger sim (STEP4-SIM-LIBRARY/simlib.py) for the 42 ROOM rows; save full return dicts (baseline)."""
import json,sys,io,contextlib
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
REG={e['id']:e for e in json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))['sims']}
R=json.load(open('outputs/room42.json'))
out={}
for sid in sorted({v['trigger_sim'] for v in R.values() if v['trigger_sim']}):
    fn=REG[sid]['function']; buf=io.StringIO()
    with contextlib.redirect_stdout(buf): r=getattr(S,fn)()
    out[sid]={'function':fn,'registry':REG[sid],'result':r,'stdout':buf.getvalue()[-3000:]}
json.dump(out,open('outputs/baseline_trigger_sims.json','w'),indent=1,default=str)
for k,v in out.items(): print('=====',k,'\n',json.dumps(v['result'],default=str)[:1800])
