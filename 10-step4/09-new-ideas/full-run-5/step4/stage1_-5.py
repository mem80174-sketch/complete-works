""" LOOP STAGE 1 (this pass): call every registered sim whose record names a callable (simlib function, or path.py:function). Every record says whether it was CALLED in this pass.
Entries that are not callables here are classified by what they are (test/check -> loop test phase; sim_item_ -> family kernels in loop stage 2; description text -> loop stage 2 decides), not counted as errors."""
import sys; sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4298u as GU
import json, signal, importlib.util, os, time, math, re
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib
G='/workspace/legal/'; R=G+'09-new-ideas/full-run-/'; PASS=' (2026-12-03 PT)'
reg=json.load(open(R+'step4/combine-/REGISTRY--RUN.json'))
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
def resolve(path):
    for base in ('',G,G+'09-new-ideas/full-run-/step4/',R+'step4/'):
        p=path if (path.startswith('/') and base=='') else (base+path if base else None)
        if p and os.path.isfile(p): return p
    return None
mods={}
def load_mod(p):
    if p in mods: return mods[p]
    spec=importlib.util.spec_from_file_location('m%d'%len(mods),p); m=importlib.util.module_from_spec(spec)
    cwd=os.getcwd(); os.chdir(os.path.dirname(p))
    try: sys.argv=[p]; spec.loader.exec_module(m)
    finally: os.chdir(cwd)
    mods[p]=m; return m
out={}; t0=time.time()
for e in reg['sims']:
    rid=e['id']; fn=e.get('function','') or ''; kind=e.get('kind') or ('test' if rid.startswith('test') else 'sim')
    rec={'serves':e.get('serves',[]),'called_this_pass':False}
    if kind in ('test','check') or rid.startswith(('test_','check_')):
        rec['status']='test_or_check (evaluated in the loop test phase, not a sim)'; out[rid]=rec; continue
    if rid.startswith('sim_item_'):
        rec['status']='family_kernel_item (called in loop stage 2 via kernels.run_item)'; out[rid]=rec; continue
    target=None
    if rid.startswith('LIB-') or (':' not in fn and re.fullmatch(r'\w+',fn or '-') and hasattr(simlib,fn)): target=('lib',fn)
    elif ':' in fn and fn.split(':',1)[0].split(' ')[0].endswith('.py'):
        target=('script',fn.split(':',1)[0].split(' ')[0],fn.split(':',1)[1].strip().split(' ')[0].split('(')[0])
    if target is None:
        rec['status']='no_callable_in_record (function field is a description; loop stage 2 runs its dedicated model or labels it)'; rec['note']=fn[:160]; out[rid]=rec; continue
    try:
        signal.alarm(60)
        if target[0]=='lib':
            f=getattr(simlib,target[1],None)
            if f is None: rec['status']='no_function_in_simlib'; raise StopIteration
            rec['called_this_pass']=True; rec['called_at']=time.strftime('%H:%M:%S PT'); r=f()
        else:
            p=resolve(target[1])
            if p is None: rec['status']='script_not_found_on_disk: '+target[1]; raise StopIteration
            m=load_mod(p); f=getattr(m,target[2],None)
            if f is None: rec['status']='no_function_in_script ('+target[2]+' not defined in '+os.path.basename(p)+'; the record names a section, see whole-script rerun)'; raise StopIteration
            cwd=os.getcwd(); os.chdir(os.path.dirname(p))
            try: rec['called_this_pass']=True; rec['called_at']=time.strftime('%H:%M:%S PT'); r=f()
            finally: os.chdir(cwd)
        signal.alarm(0)
        rec['status']='executed'; rec['executed']=True; rec['executed_in']=PASS
        if isinstance(r,dict):
            for k in ('worst','mid','best','middle','unit','verdict','note'):
                if k in r: rec[k]=clean(r[k])
            if not any(k in r for k in ('worst','mid','best')): rec['result']=clean(r)
        else: rec['result']=clean(r)
    except StopIteration: signal.alarm(0)
    except TO: rec['status']='timeout_60s'
    except TypeError as ex:
        signal.alarm(0); rec['status']='called_but_needs_args (function takes inputs from its caller script): '+str(ex)[:160]
    except Exception as ex:
        signal.alarm(0); rec['status']='error'; rec['err']=(type(ex).__name__+': '+str(ex))[:240]
    out[rid]=rec
import collections
c=collections.Counter(v['status'].split(' (')[0].split(':')[0] for v in out.values())
json.dump({'run':' run,  pass, loop stage 1 (called this pass; write-guarded)','pass':PASS,'seconds':round(time.time()-t0,1),'counts':dict(c),
           'called_this_pass':sum(v['called_this_pass'] for v in out.values()),'guard':GU.report(),'results':out},open(R+'step4/STAGE1-RESULTS-.json','w'),indent=0)
print(dict(c),'called',sum(v['called_this_pass'] for v in out.values()),round(time.time()-t0,1),'s',GU.report()['redirected_or_dropped'])
