import sys,json
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
sys.path.insert(0,'.'); from newk_t3282u import NEWK_T3282U as NEWK_T3205U
R=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
res=json.load(open('COMBINE--RUNALL.json'))
errors=[]; allsims={}; served=set()
for s in R['sims']:
    fn=s['function']; served.update(s.get('serves',[]))
    if fn.startswith('_'): continue
    if not hasattr(S,fn): errors.append('missing function '+fn); continue
    try:
        r=getattr(S,fn)(); assert {'worst','mid','best','verdict'}<=set(r),'bad shape '+fn
        allsims[s['id']]={'fn':fn,'worst':str(r['worst']),'mid':str(r['mid']),'best':str(r['best']),'unit':str(r.get('unit','')),'serves':s['serves']}
    except Exception as e: errors.append('%s: %s'%(fn,type(e).__name__+' '+str(e)))
extra=0
for n in dir(S):
    f=getattr(S,n)
    if callable(f) and not n.startswith('_') and getattr(f,'__module__','')=='simlib':
        try: f(); extra+=1
        except TypeError: pass
        except Exception as e: errors.append('%s: %s'%(n,type(e).__name__))
keys=[k for k,_,_ in NEWK_T3205U]
unserved=[k for k in keys if k not in served and not k.startswith('SEAL-')]
sealed_served=[k for k in keys if k.startswith('SEAL-') and k in served]
picks=['PICK-C1','PICK-C2C3','PICK-C6','PICK-B1']+['PICK-SC%d'%i for i in range(1,10)]+['PICK--SC%d'%i for i in range(1,6)]+['PICK--%d'%i for i in range(1,6)]+['PICK--%d'%i for i in range(1,6)]+['PICK--%d'%i for i in range(1,9)]+['PICK--%d'%i for i in range(1,9)]+['PICK--%d'%i for i in range(1,7)]+['PICK--%d'%i for i in range(1,9)]+['PICK--%d'%i for i in range(1,7)]+['PICK--%d'%i for i in range(1,5)]+['PICK--%d'%i for i in range(1,5)]+['PICK--%d'%i for i in range(1,6)]+['PICK--%d'%i for i in range(1,6)]+['PICK--%d'%i for i in range(1,6)]; picks_unserved=[p for p in picks if p not in served]
out={'registry_sims':len(R['sims']),'ran_ok':len(allsims),'extra_noarg_ran':extra,'errors':errors,'new_keys':len(keys),'unserved_new_keys':unserved,
     'sealed_named_only_served':sealed_served,'picks':picks,'picks_unserved':picks_unserved,'combine_skipped':res['skipped'],'missing_in_combine':res['missing'],
     'needs_sim':len(unserved)+len(errors)+res['skipped']+len(picks_unserved)+len(res['missing'])}
json.dump({k:v for k,v in allsims.items() if '' in k or '' in k or '' in k or '' in k or '' in k or '' in k or '' in k or '' in k or '' in k or '' in k},open('ALL-SIMS-.json','w'),indent=1)
json.dump(out,open('NEEDS-SIM-CHECK-.json','w'),indent=1)
print(json.dumps(out,indent=1))
assert out['needs_sim']==0
