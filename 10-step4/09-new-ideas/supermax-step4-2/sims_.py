import sys,json
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S, inspect
O=json.load(open('/workspace/legal/09-new-ideas/fuel-energy-/FUEL-SWEEP--RESULTS.json'))
reg=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
RES={}
for r in reg['sims']:
    RES[r['id']]=dict(getattr(S,r['function']),serves=r['serves'])
# corrected hybrids: regen 2/6/12% -> site_recapture result
rc=S.site_recapture; new=[rc[c]/100 for c in ('worst','mid','best')]; old=(0.02,0.06,0.12)
COR={}
for k,v in O['HYBRIDS'].items:
    COR[k]={c:round(v[c]['usable_MWh']*(1+n)/(1+o),1) for c,n,o in zip(('worst','mid','best'),new,old)}
RES['FUEL-HYBRID-CORRECTED']={'note':' hybrids recomputed with measured-order site recapture (0.35/0.72/1.55%) instead of 2/6/12%','values':COR,'verdict':'CORRECTION (lower by ~1–10%)'}
RES['FUEL-the-STORES']=S.store_breakeven
json.dump(RES,open('sims/SIMS--RESULTS.json','w'),indent=1,default=str)
for k,v in RES.items:
    if 'worst' in v: print(k,v['worst'],v['mid'],v['best'],'|',v['verdict'][:60])
print({k:(v['worst'],v['mid'],v['best']) for k,v in COR.items})
