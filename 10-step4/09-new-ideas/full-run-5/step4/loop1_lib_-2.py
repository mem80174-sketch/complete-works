""" LOOP stage 1: actually EXECUTE every registered LIB sim (simlib.py) and every registered script sim (path:function), worst/mid/best as each function defines. Executed=true only if the call returned."""
import json, sys, signal, importlib.util, os, time, traceback, math
#  WRITE GUARD: any write outside full-run-/ is redirected into full-run-/scratch/redirected--stage1/ (parent: write nowhere else)
import builtins as _b, os as _os2
_RUN='/workspace/legal/09-new-ideas/full-run-/'; _RED=_RUN+'scratch/redirected--stage1/'; _os2.makedirs(_RED,exist_ok=True)
_open0=_b.open
def _gopen(f,mode='r',*a,**k):
    if isinstance(f,str) and any(c in mode for c in 'wax+'):
        ap=_os2.path.abspath(f)
        if not ap.startswith(_RUN):
            nf=_RED+ap.strip('/').replace('/','__'); print('WRITE-GUARD redirected',ap,'->',nf); f=nf
    return _open0(f,mode,*a,**k)
_b.open=_gopen
_chmod0=_os2.chmod

sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import simlib
G='/workspace/legal/'; R=G+'09-new-ideas/full-run-/'
reg=json.load(open(G+'09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
class TO(Exception): pass
def h(s,f): raise TO()
signal.signal(signal.SIGALRM,h)
def clean(v):
    if isinstance(v,dict): return {str(k):clean(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)): return [clean(x) for x in v][:60]
    if hasattr(v,'tolist'): return clean(v.tolist())
    if isinstance(v,float) and (math.isnan(v) or math.isinf(v)): return str(v)
    if isinstance(v,(int,float,str,bool)) or v is None: return v
    return str(v)[:300]
mods={}
def load_mod(path):
    p=path if path.startswith('/') else G+path
    if p in mods: return mods[p]
    spec=importlib.util.spec_from_file_location('m%d'%len(mods),p); m=importlib.util.module_from_spec(spec)
    cwd=os.getcwd(); os.chdir(os.path.dirname(p))
    try:
        sys.argv=[p]; spec.loader.exec_module(m)
    finally: os.chdir(cwd)
    mods[p]=m; return m
out={}
t0=time.time()
for e in reg['sims']:
    if e.get('executed') is False: continue   # defined-not-executed defs handled by later stages
    fn=e.get('function',''); rid=e['id']
    rec={'serves':e.get('serves',[])}
    try:
        signal.alarm(60)
        if rid.startswith('LIB-') or (':' not in fn and hasattr(simlib,fn)):
            f=getattr(simlib,fn,None)
            if f is None: rec['status']='no_function_in_simlib'; raise StopIteration
            r=f()
        elif ':' in fn:
            path,name=fn.split(':',1); path=path.split(' ')[0]
            m=load_mod(path); f=getattr(m,name.strip().split(' ')[0],None)
            if f is None: rec['status']='no_function_in_script'; raise StopIteration
            cwd=os.getcwd(); os.chdir(os.path.dirname(path if path.startswith('/') else G+path))
            try: r=f()
            finally: os.chdir(cwd)
        else:
            rec['status']='not_callable_record'; rec['note']=fn[:200]; raise StopIteration
        signal.alarm(0)
        rec['status']='executed'; rec['executed']=True
        if isinstance(r,dict):
            for k in ('worst','mid','best','middle','unit','verdict','note'):
                if k in r: rec[k]=clean(r[k])
            if not any(k in r for k in ('worst','mid','best')): rec['result']=clean(r)
        else: rec['result']=clean(r)
    except StopIteration: signal.alarm(0)
    except TO: rec['status']='timeout_60s'
    except Exception as ex:
        signal.alarm(0); rec['status']='error'; rec['err']=(type(ex).__name__+': '+str(ex))[:240]
    out[rid]=rec
import collections
c=collections.Counter(v['status'] for v in out.values())
json.dump({'run':' loop stage 1 (re-run in this run, write-guarded)','seconds':round(time.time()-t0,1),'counts':dict(c),'results':out},open(R+'step4/LOOP1-LIB-RESULTS-.json','w'),indent=0)
print(dict(c), round(time.time()-t0,1),'s')
