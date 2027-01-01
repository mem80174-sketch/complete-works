#  sims runner: every new *_309 sim + re-run every registered library sim + tests + needs_sim check (all picks #1-#158 the)
import sys,json,subprocess,collections
L='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'; sys.path.insert(0,L); import simlib as S
F=sorted(n for n in dir(S) if n.endswith(('_309','_311','_314','_315','_316','_318','_319')) and not n.startswith('_') and callable(getattr(S,n)))
out={f:getattr(S,f) for f in F}
reg=json.load(open(L+'/REGISTRY.json')); allrun={}; bad=[]
for s in reg['sims']:
    try: r=getattr(S,s['function']); allrun[s['function']]=(r.get('verdict','')[:24] if isinstance(r,dict) else 'list')
    except Exception as e: bad.append((s['function'],str(e)))
NEED=['INV%d'%i for i in range(316,323)]+['PICK%d'%i for i in range(73,159)]+['HSUNRING1','HSUNRINGMOVE1','HSUNRINGSECT1','HSUNRINGSHADE1','HSUNRINGBUILD1','HSUNRINGSTAGE1','SEAL-SM','IMP--WATER','IMP--WATER-HM','IMP--ISLAND','IMP--RESTORE','IMP--GPGP','IMP--EFUEL','IMP--HAVEN','IMP--HIVEBEAM','FIX--USSHARE']+['CHOICE%d'%i for i in range(159,168)]+['HGECKO1','HGECKOSIZE1','HCARRIER1','HCARRIERLOAD1','HCARRIERPROP1','HCARRIERSTRAD1','HCARRIER2PASS1','SEAL-SN','HCARRIERSHORT1','HFANSTICK1','HFANSTICKCMP1','HFANSTICKFTO1','HSUPLINKMAP1','HSENSREDUN1','HCARRIERDUAL1','HCARRIERPLAN1','INV323','INV324','PICK131-NO-OVERSIZE']+['PICK%d'%i for i in range(159,168)]+['PICK%02d'%i for i in list(range(1,28))+[29,30,31,32,33]+list(range(40,73))]+['IMP--RACKBAY','IMP--RAFTDROP','IMP--TRUNKWRAP','CHOICE168','CHOICE169','PICK168','PICK169','HWINDSTANDOFF1','CHOICE169-MOD']
served=set(x for s in reg['sims'] for x in s['serves'])
needs_sim=[k for k in NEED if k not in served]
r=subprocess.run([sys.executable,'-m','unittest','test_simlib','-v'],cwd=L,capture_output=True,text=True)
res={'new':out,'new_count':len(F),'all_registered_rerun':len(allrun),'registered_total':len(reg['sims']),'errors':bad,'needs_sim_left':needs_sim,'unittest_tail':r.stderr.strip.split('\n')[-3:]}
json.dump(res,open('sims/SIMS--RESULTS.json','w'),indent=1,default=str)
print(len(F),'new sims;',len(allrun),'registered re-run of',len(reg['sims']),'; errors',bad,'; needs_sim left',needs_sim); print(res['unittest_tail'])
