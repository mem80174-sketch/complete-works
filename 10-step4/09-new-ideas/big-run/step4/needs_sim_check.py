import sys,json,collections
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
R=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
res=json.load(open('COMBINE--RESULTS.json'))['']
# 1. run every registered sim and every simlib function; collect results + errors
errors=[]; allsims={}
served=set
for s in R['sims']:
    fn=s['function']; served.update(s.get('serves',[]))
    if fn.startswith('_'): served.update(s.get('serves',[])); continue  # registered helper, used by another sim
    if not hasattr(S,fn): errors.append('missing function '+fn); continue
    try:
        r=getattr(S,fn)
        assert {'worst','mid','best','verdict'}<=set(r), 'bad shape '+fn
        allsims[s['id']]={'fn':fn,'worst':str(r['worst']),'mid':str(r['mid']),'best':str(r['best']),'serves':s['serves']}
    except Exception as e:
        errors.append('%s: %s'%(fn,type(e).__name__+' '+str(e)))
# also sanity-run every public simlib fn (no-arg)
extra=0
for n in dir(S):
    f=getattr(S,n)
    if callable(f) and not n.startswith('_') and getattr(f,'__module__','')=='simlib':
        try: f; extra+=1
        except TypeError: pass
        except Exception as e: errors.append('%s: %s'%(n,type(e).__name__))
# 2. every new the knob and every pick must be served by a registered sim OR appear in the combine with a partner (knob-level coverage)
new_keys=[k for k in res['new_or_adopted']]
unserved=[k for k in new_keys if k not in served and not k.startswith('EXP-')]
# knobs that have a dedicated sim added this run
this_run_keys=['HLEAN1','HTRYALL1','HHYBRID1','HSHIELDSPC1','HSHIELDREROUTE1','HSHIELDTOSS1','HMULTITRAIT1','HENDURE1','HFASTDEP1','HINSERT1']+['HHYB%02d'%i for i in range(1,17)]
served_now=[k for k in this_run_keys if k in served]
out={'registry_sims':len(R['sims']),'ran_ok':len(allsims),'extra_noarg_ran':extra,'errors':errors,
     'new_keys':len(new_keys),'unserved_new_keys':unserved,'this_run_keys_served':served_now,
     'picks_total':res['picks_total'],'open_choices':res['open_choices'],
     'combine_skipped':res['skipped'],
     'needs_sim':len(unserved)+len(errors)+res['skipped']+len(res['open_choices'])}
json.dump(allsims,open('ALL-SIMS-.json','w'),indent=0)
json.dump(out,open('NEEDS-SIM-CHECK-.json','w'),indent=1)
print(json.dumps({k:v for k,v in out.items if k!='this_run_keys_served'},indent=1))
print('this_run_keys_served',served_now)
