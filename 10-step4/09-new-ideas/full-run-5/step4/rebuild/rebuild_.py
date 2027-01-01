""": rebuild of the 305 serving sims that rested on run-chosen inputs (route b): each sim's own model code is re-run with every number written in it
(and every numeric module value it reads, and the numbers in the same-module helpers it calls) walked from its recorded value: doubling and halving, and for values in (0,1)
also toward 1, until the computed result has not changed for 10 steps (sims with option tables) or to 2^40 either way / the model's own domain end (single-quantity sims).
The computed result = for every option table in the sim's output, the option(s) at the best value (P), plus the sim's output numbers. Written verdict text is NOT used as a result."""
import contextlib,io,sys,os,ast,inspect,textwrap,copy,json,math,re,signal,types,time,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import env_t4460u as E
import kernels_t4030u as K, ships_t4030u as SH
import sims_386_t4255u as S386, sims_t4128u as _S128, sims_386_t4266u as S386F, models_notexec_t4278u as MNX, sims_t4091u as S91, sims_t4121u as S121
import simlib as SL
SH.MODELS.update(S386.MODELS); SH.MODELS.update(S386F.MODELS); SH.MODELS.update(MNX.MODELS); SH.MODELS.update(S91.MODELS); SH.MODELS.update(S121.MODELS)
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; B='/workspace/legal/09-new-ideas/'
LOOP=json.load(open(E.S+'LOOP-RESULTS-.json'))['sims']
class _TO(Exception): pass
def _al(*a): raise _TO()
signal.signal(signal.SIGALRM,_al)
PHYS={'G0','G','g0','g','INCH','FT','PI','pi','KB','kB','SIGMA','sigma','R_GAS','C_LIGHT','c','NA','H_PLANCK','E_CHARGE','M_PER_FT','IN','MM','KM','DEG','e'}
SKIPH={'W','_r','r','fmt','_fmt','rnd','_round','round3','_W'}
def isnum(x): return isinstance(x,(int,float)) and not isinstance(x,bool)
# ---------------------------------------------------------------- computed result
def _maybe_json(v):
    if isinstance(v,str) and len(v)>1 and v[0] in '{[':
        try: return json.loads(v)
        except Exception:
            try: return ast.literal_eval(v)
            except Exception: return v
    return v
def tables(out):
    T={}
    def add(path,d):
        if any('input' in str(x).lower() for x in path): return
        if len(T)<300 and len(d)>=2: T['/'.join(map(str,path))]=d
    def walk(o,path,depth):
        o=_maybe_json(o)
        if depth>6: return
        if isinstance(o,dict):
            ks=list(o)
            if ks and not set(map(str,ks))<= {'worst','mid','best'}:
                nv={str(k):o[k] for k in ks if isnum(o[k])}
                if len(nv)==len(ks): add(path,nv)
                sub=[_maybe_json(o[k]) for k in ks]
                if len(ks)>=2 and all(isinstance(s,dict) for s in sub):
                    com=set.intersection(*[{f for f,v in s.items() if isnum(v)} for s in sub])
                    for f in sorted(com): add(path+[f],{str(k):s[f] for k,s in zip(ks,sub)})
            for k,v in o.items(): walk(v,path+[k],depth+1)
        elif isinstance(o,(list,tuple)):
            if len(o)>=2 and all(isinstance(x,dict) for x in o):
                lab=None
                for f,v in o[0].items():
                    if isinstance(v,str) and len({str(x.get(f)) for x in o})==len(o): lab=f; break
                if lab:
                    com=set.intersection(*[{f for f,v in x.items() if isnum(v)} for x in o])
                    for f in sorted(com): add(path+[f],{str(x[lab]):x[f] for x in o})
            for i,v in enumerate(o[:200]): walk(v,path+[i],depth+1)
    walk(out,[],0); return T
def best_keys(d,mode):
    vals=[v for v in d.values() if isinstance(v,(int,float)) and math.isfinite(v)]
    if not vals: return []
    b=max(vals) if mode=='max' else min(vals); tol=1e-9*max(1.0,abs(b))
    return sorted(k for k,v in d.items() if isinstance(v,(int,float)) and math.isfinite(v) and abs(v-b)<=tol)
def better_of(out,sid):
    b=str((out.get('better') if isinstance(out,dict) else None) or LOOP.get(sid,{}).get('better') or '').lower()
    return 'max' if b.startswith('higher') else 'min' if b.startswith('lower') else None
def signature(out,sid):
    T=tables(out); m=better_of(out,sid); sig={}
    sl=slots(out)
    if len(sl)>=2: T['worst/mid/best cases of the sim']=sl
    for p,d in T.items():
        if m: sig[p]=('P (%s is better)'%('higher' if m=='max' else 'lower'),tuple(best_keys(d,m)))
        else: sig[p]=('P_max / P_min (no better-direction in the record; both kept)',tuple(best_keys(d,'max')),tuple(best_keys(d,'min')))
    return sig
def slots(out):
    if not isinstance(out,dict): return {}
    r={}
    for k in ('worst','mid','best'):
        v=_maybe_json(out.get(k))
        try: v=float(v)
        except Exception: v=None
        if v is not None and math.isfinite(v): r[k]=v
    return r
# ---------------------------------------------------------------- sites
def consts(tree):
    skip=set()
    for n in ast.walk(tree):
        if isinstance(n,ast.BinOp) and isinstance(n.op,ast.Pow): skip.add(id(n.right))
        if isinstance(n,ast.Subscript):
            for c in ast.walk(n.slice): skip.add(id(c))
        if isinstance(n,ast.Call) and getattr(n.func,'id',None)=='round' and len(n.args)>1: skip.add(id(n.args[1]))
        if isinstance(n,ast.Call) and getattr(n.func,'attr',None) in ('get','pop','setdefault','index','split','zfill','ljust','rjust','format'):
            for a in n.args:
                for c in ast.walk(a): skip.add(id(c))
        if isinstance(n,ast.JoinedStr):
            for c in ast.walk(n): skip.add(id(c))
        if isinstance(n,ast.Dict):
            for kk in n.keys:
                if kk is not None:
                    for c in ast.walk(kk): skip.add(id(c))
        if isinstance(n,ast.BinOp) and isinstance(n.op,ast.Mult) and (isinstance(n.left,(ast.List,ast.Tuple,ast.ListComp)) or isinstance(n.right,(ast.List,ast.Tuple,ast.ListComp))):
            for side in (n.left,n.right):
                if isinstance(side,ast.Constant): skip.add(id(side))   # list repetition count = structure, not an input
        if isinstance(n,ast.keyword) and n.arg in ('indent','seed','maxsplit','ndigits','default','sort_keys','ensure_ascii','width'):
            for c in ast.walk(n.value): skip.add(id(c))
        if isinstance(n,ast.BinOp) and isinstance(n.op,(ast.Mult,ast.Div)):
            for side,other in ((n.left,n.right),(n.right,n.left)):
                if isinstance(side,ast.Constant) and type(side.value) in (int,float) and (_unitconst(side.value) or (side.value==2 and 'pi' in ast.dump(other))): UNIT.add(id(side)); skip.add(id(side))
    return [n for n in ast.walk(tree) if isinstance(n,ast.Constant) and type(n.value) in (int,float) and n.value not in (0,1,-1) and id(n) not in skip]
UNIT=set()
def _unitconst(v):
    if v in (100,60,3600,24,365,365.25,8760,86400,1000,1e3,1e6,1e9,1e12,1e-3,1e-6,1e-9,1e-12,1e-2,0.01,0.001,1e-15,1e15,1024,25.4,0.0254,0.3048,3.6,1e-4,1e4,1e5,1e-5): return True
    return False
RESNAMES=('steps','n','N','iters','iterations','samples','trials','W','grid','npts','n_points','reps','runs','nsteps','n_steps','draws','sims','size','bins','seed')
def _rescount(c,tree):
    """resolution counts (Monte Carlo steps, samples, grid sizes, seeds): walked 3 doublings each way like a grid bound, not to 2^40."""
    if not isinstance(c.value,int): return False
    for n in ast.walk(tree):
        if isinstance(n,ast.arguments):
            a=n.args[-len(n.defaults):] if n.defaults else []
            for arg,d in zip(a,n.defaults):
                if d is c and arg.arg in RESNAMES: return True
            for arg,d in zip(n.kwonlyargs,n.kw_defaults):
                if d is c and arg.arg in RESNAMES: return True
        if isinstance(n,ast.keyword) and n.value is c and n.arg in RESNAMES: return True
        if isinstance(n,ast.Assign) and n.value is c and any(getattr(t,'id',None) in RESNAMES for t in n.targets): return True
    return False
def grid(tree):
    g=set()
    for n in ast.walk(tree):
        if isinstance(n,ast.Call) and getattr(n.func,'id',None) in ('range','linspace','arange','logspace') or (isinstance(n,ast.Call) and getattr(n.func,'attr',None) in ('linspace','arange','logspace')):
            for a in n.args:
                for c in ast.walk(a): g.add(id(c))
    return g
def _codes(c):
    yield c
    for k in c.co_consts:
        if isinstance(k,types.CodeType): yield from _codes(k)
def names_of(f): return {n for c in _codes(f.__code__) for n in c.co_names}
# ---------------------------------------------------------------- fn targets
class FnTarget:
    def __init__(s,sid,f):
        s.sid=sid; s.f=f; g=f.__globals__; s.g=g; s.mod=g.get('__name__')
        if f.__name__=='<lambda>':
            tg=[g[n] for n in names_of(f) if isinstance(g.get(n),types.FunctionType) and g[n].__module__==s.mod and n not in SKIPH]
        else: tg=[f]
        hl=[]
        for t in tg:
            for n in names_of(t):
                h=g.get(n)
                if isinstance(h,types.FunctionType) and h.__module__==s.mod and h not in tg and h not in hl and n not in SKIPH: hl.append(h)
        s.funcs=tg+hl; s.src={}; s.trees={}
        for t in s.funcs:
            try: src=textwrap.dedent(inspect.getsource(t)); tr=ast.parse(src)
            except Exception: continue
            if tr.body and isinstance(tr.body[0],ast.FunctionDef): tr.body[0].decorator_list=[]; s.trees[t.__name__]=tr
        s.gnames=[]
        for t in s.funcs:
            for n in sorted(names_of(t)):
                v=g.get(n)
                if (isnum(v) or (isinstance(v,(tuple,list)) and 0<len(v)<=12 and all(isnum(x) for x in v))) and n not in [x[0] for x in s.gnames] and n not in PHYS and not (isnum(v) and _unitconst(v)):
                    s.gnames.append((n,v))
        s.sites=[]
        for fn,tr in s.trees.items():
            G=grid(tr)
            for i,c in enumerate(consts(tr)): s.sites.append(('code',fn,i,c.value,c.lineno,id(c) in G or _rescount(c,tr)))
        _rng=set()
        for tr in s.trees.values():
            for x in ast.walk(tr):
                if isinstance(x,ast.Call) and getattr(x.func,'id',None)=='range':
                    for y in ast.walk(x):
                        if isinstance(y,ast.Name): _rng.add(y.id)
        for n,v in s.gnames:
            if isnum(v): s.sites.append(('global',n,None,v,None,n in _rng))
            else:
                for j,x in enumerate(v): s.sites.append(('global',n,j,x,None,False))
    def where(s,site):
        k,fn,i,v,ln,isg=site
        if k=='code': return '%s.%s line+%s'%(s.mod,fn,ln)
        return '%s.%s%s (module value)'%(s.mod,fn,'' if i is None else '[%d]'%i)
    def run(s,site=None,val=None):
        ns=dict(s.g)
        for fn,tr in s.trees.items():
            t=tr
            if site and site[0]=='code' and site[1]==fn:
                t=copy.deepcopy(tr); c=consts(t)[site[2]]; c.value=val
            exec(compile(t,'<:%s>'%fn,'exec'),ns)
        if site and site[0]=='global':
            if site[2] is None: ns[site[1]]=val
            else:
                v=list(s.g[site[1]]); v[site[2]]=val; ns[site[1]]=type(s.g[site[1]])(v)
        f=s.f
        call=types.FunctionType(f.__code__,ns,f.__name__,f.__defaults__,f.__closure__) if f.__name__=='<lambda>' else ns[f.__name__] if f.__name__ in s.trees else types.FunctionType(f.__code__,ns,f.__name__,f.__defaults__,f.__closure__)
        signal.alarm(int(os.environ.get('CALL_S','20')))
        try:
            with contextlib.redirect_stdout(io.StringIO()): return call()
        finally: signal.alarm(0)
# ---------------------------------------------------------------- script targets
SCRIPTS={
 '':([B+'full-run-/step4/sims_.py'],'R'),
 '':([B+'run-fullrun-/step4/sims_.py'],'results'),
 '':([B+'run-full-phase1-/step4/sims_.py'],'results'),
 '':([B+'run-fullrun-/step4/sims_.py'],'R'),
 '-heat':([B+'run-fullrun-/step4/sims_.py',B+'run-fullrun-/step4/heat_all_rows_.py'],None),
 '-mats':([B+'run-fullrun-/step4/mats_ion_screen_.py'],None),
 '':([B+'run-gpu-block-/step4/sims_watercube_.py'],None),
 '':([B+'run-gpu-block-/step4/sims_improve_.py'],None),
}
def script_of(sid):
    if sid.endswith('_'): return ''
    if sid.endswith('_'): return ''
    if sid.endswith('_'): return ''
    if sid.startswith('sim_q379_'): return ''
    if sid=='-heat-all-rows': return '-heat'
    if sid=='-mats-ion-screen': return '-mats'
    if sid=='watercube_ducts_': return ''
    if sid=='gpu_p_hard_': return ''
_MEMO={}
import pickle,hashlib
def _memo(f):
    def _codekey(c):
        return (c.co_code,tuple(_codekey(k) if isinstance(k,types.CodeType) else repr(k) for k in c.co_consts))
    ck=hashlib.sha1(repr(_codekey(f.__code__)).encode()).hexdigest()
    def w(*a,**k):
        g=f.__globals__; gv=tuple((n,repr(g.get(n))) for n in sorted(names_of(f)) if isnum(g.get(n)) or (isinstance(g.get(n),(tuple,list)) and len(g.get(n))<=12 and all(isnum(x) for x in g.get(n))))
        try: key=(ck,gv,pickle.dumps((a,sorted(k.items()))))
        except Exception: return f(*a,**k)
        if key in _MEMO: return copy.deepcopy(_MEMO[key])
        r=f(*a,**k); _MEMO[key]=copy.deepcopy(r)
        if len(_MEMO)>4000: _MEMO.clear()
        return r
    w.__wrapped__=f; return w
def _add_memo(tree):
    """memo only for pure functions: no global/nonlocal, no reference to a module-level list/dict/set or object made by a call (so record writers such as rec() are never memoised)."""
    cont=set()
    for n in tree.body:
        if isinstance(n,ast.Assign) and (isinstance(n.value,(ast.List,ast.Dict,ast.Set,ast.ListComp,ast.DictComp,ast.SetComp,ast.Call)) or any(isinstance(x,ast.Call) for x in ast.walk(n.value))):   # containers and any object made by a call (e.g. a shared random generator)
            for t in n.targets:
                for x in ast.walk(t):
                    if isinstance(x,ast.Name): cont.add(x.id)
    for n in tree.body:
        if isinstance(n,ast.FunctionDef) and not n.decorator_list:
            if any(isinstance(x,(ast.Global,ast.Nonlocal)) for x in ast.walk(n)): continue
            if any(isinstance(x,ast.Name) and x.id in cont for x in ast.walk(n)): continue
            n.decorator_list=[ast.Name(id='__memo__',ctx=ast.Load())]
    ast.fix_missing_locations(tree); return tree
NOSNAP={'',''}   # scripts that seed or draw from numpy's global random state: always re-run whole (snapshots would skip the seed)
class ScriptTarget:
    def __init__(s,key,sids):
        s.key=key; s.paths,s.listname=SCRIPTS[key]; s.sids=sids; s.trees=[ast.parse(open(p).read()) for p in s.paths]
        s.sites=[]
        for pi,tr in enumerate(s.trees):
            G=grid(tr)
            for i,c in enumerate(consts(tr)): s.sites.append(('code',pi,i,c.value,c.lineno,id(c) in G or _rescount(c,tr)))
    def where(s,site): return '%s line %s'%(os.path.basename(s.paths[site[1]]),site[4])
    @staticmethod
    def _clone(ns):
        memo={}; new={}; fns={}
        for k,v in ns.items():
            if k=='__builtins__' or isinstance(v,(types.ModuleType,type,types.BuiltinFunctionType)): new[k]=v
            elif isinstance(v,types.FunctionType): fns[k]=v
            else:
                try: new[k]=copy.deepcopy(v,memo)
                except Exception: new[k]=v
        for k,v in fns.items():
            f0=getattr(v,'__wrapped__',None)
            if f0 is not None and isinstance(f0,types.FunctionType) and f0.__globals__ is ns: new[k]=_memo(types.FunctionType(f0.__code__,new,f0.__name__,f0.__defaults__,f0.__closure__))
            elif v.__globals__ is ns: new[k]=types.FunctionType(v.__code__,new,v.__name__,v.__defaults__,v.__closure__)
            else: new[k]=v
        return new
    def prep(s):
        if s.key in NOSNAP: s.snaps=None; return
        p=s.paths[0]; body=_add_memo(copy.deepcopy(s.trees[0])).body if os.environ.get('MEMO','1')=='1' else s.trees[0].body; s.snaps=[]; ns={'__name__':'__main__','__file__':p,'__memo__':_memo}; cwd=os.getcwd(); os.chdir(os.path.dirname(p))
        try:
            for st in body:
                s.snaps.append(s._clone(ns))
                with contextlib.redirect_stdout(io.StringIO()): exec(compile(ast.Module(body=[st],type_ignores=[]),p,'exec'),ns)
        finally: os.chdir(cwd)
        s.stmt_of={}
        for si,site in enumerate(s.sites):
            if site[1]==0:
                for j,st in enumerate(body):
                    if st.lineno<=site[4]<=(st.end_lineno or st.lineno): s.stmt_of[si]=j; break
    def run(s,site=None,val=None):
        outs={}; cwd=os.getcwd(); nsl=[]
        try:
            for pi,(p,tr) in enumerate(zip(s.paths,s.trees)):
                t=tr
                if site and site[1]==pi:
                    t=copy.deepcopy(tr); c=consts(t)[site[2]]; c.value=val
                os.chdir(os.path.dirname(p)); ns={'__name__':'__main__','__file__':p,'__memo__':_memo}
                if os.environ.get('MEMO','1')=='1' and s.key not in NOSNAP:
                    t=_add_memo(copy.deepcopy(t)) if t is tr else _add_memo(t)
                if pi==0 and site and site[1]==0 and getattr(s,'snaps',None) is not None and s.sites.index(site) in s.stmt_of:
                    j=s.stmt_of[s.sites.index(site)]; ns=s._clone(s.snaps[j]); t=ast.Module(body=t.body[j:],type_ignores=[])
                elif pi==0 and getattr(s,'snaps',None) is not None and not (site and site[1]==0):
                    ns=s._clone(s.snaps[-1]); t=ast.Module(body=t.body[-1:],type_ignores=[])
                signal.alarm(60)
                try:
                    with contextlib.redirect_stdout(io.StringIO()): exec(compile(t,p,'exec'),ns)
                finally: signal.alarm(0)
                nsl.append(ns)
        finally: os.chdir(cwd)
        ns=nsl[-1]
        for sid in s.sids:
            if s.listname:
                r=[x for x in ns[s.listname] if isinstance(x,dict) and sid in (x.get('sim'),x.get('name'),x.get('id'))]
                outs[sid]=r[0] if r else {'_missing':True}
            elif sid=='-heat-all-rows': outs[sid]={'lane_counts':ns['cnt'],'rows':ns['rows']}
            elif sid=='-mats-ion-screen': outs[sid]={'counts':ns.get('counts'),'rows':ns.get('rows')}
            elif sid=='watercube_ducts_': outs[sid]={k:ns['R'][k] for k in ns['R'] if k!='tests'}
            elif sid=='gpu_p_hard_': outs[sid]={'L5_P_hard':ns['R']['L5_P_hard'],'rows':ns['R'].get('rows')}
        return outs
# ---------------------------------------------------------------- walk
def steps_for(v,isg):
    dirs=[]
    if isg: return [('x2',lambda k:max(1,int(round(v*2**k))) if isinstance(v,int) else v*2**k,3),('/2',lambda k:max(1,int(round(v/2**k))) if isinstance(v,int) else v/2**k,3)]
    def up(k): return int(round(v*2**k)) if isinstance(v,int) else v*2**k
    def dn(k): return (int(round(v/2**k)) or (1 if v>0 else -1)) if isinstance(v,int) else v/2**k
    dirs=[('x2',up,40),('/2',dn,40)]
    if isinstance(v,float) and 0<v<1: dirs.append(('toward 1',lambda k:1-(1-v)/2**k,40))
    return dirs
def _json(x):
    try: return json.loads(json.dumps(x,default=str))
    except Exception: return str(x)[:300]
def walk_target(tgt, sids, budget=1500):
    t0=time.time()
    try: base=tgt.run() if isinstance(tgt,ScriptTarget) else {sids[0]:tgt.run()}
    except Exception as e: return {sid:{'base_error':'%s: %s'%(type(e).__name__,str(e)[:160])} for sid in sids}
    R={}
    for sid in sids:
        o=base[sid]; R[sid]={'sig0':signature(o,sid),'slots0':slots(o),'tables0':{p:d for p,d in list(tables(o).items())[:60]},'rows':[],'P_union':collections.defaultdict(set),'slot_range':{k:[v,v] for k,v in slots(o).items()},'out_type':type(o).__name__}
        for p,sg in R[sid]['sig0'].items():
            for x in sg[1:]: R[sid]['P_union'][p]|=set(x)
    single={sid:not R[sid]['sig0'] for sid in sids}
    empty={sid:(not R[sid]['sig0'] and not R[sid]['slots0']) for sid in sids}   # pointer records with no number: nothing to walk; they do not hold the group's walk open
    for si,site in enumerate(tgt.sites):
        if time.time()-t0>budget:
            for sid in sids: R[sid]['rows'].append({'site':tgt.where(site),'recorded_value':site[3],'not_walked':'time budget of this batch reached'})
            continue
        v=site[3]; per={sid:{'site':tgt.where(site),'recorded_value':v,'kind':'grid bound / resolution count (3 doublings)' if site[5] else 'value','directions':{}} for sid in sids}
        for dname,fv,maxk in steps_for(v,site[5]):
            last={sid:R[sid]['sig0'] for sid in sids}; same={sid:0 for sid in sids}; k=0; endr='walk end %s'%('3 doublings (grid bound)' if site[5] else '2^40 from the recorded value'); cross={sid:[] for sid in sids}; lastval=v; lastout={}
            while k<maxk:
                k+=1; nv=fv(k)
                if nv==lastval and k>1: endr='value cannot move further (integer floor)'; break
                try: outs=tgt.run(site,nv) if isinstance(tgt,ScriptTarget) else {sids[0]:tgt.run(site,nv)}
                except _TO: signal.alarm(0); endr='model run time limit at value %r'%nv; break
                except Exception as e: signal.alarm(0); endr='model domain end at value %r (%s)'%(nv,type(e).__name__); break
                finally: signal.alarm(0)
                bad=False
                for sid in sids:
                    sl=slots(outs.get(sid)); s0=R[sid]['slots0']
                    for kk,x in sl.items():
                        b0=s0.get(kk)
                        if b0 is None: continue
                        if (b0>0 and x<0) or (b0<0 and x>0) or not math.isfinite(x): bad='physical end: output %s of %s leaves its sign domain at value %r'%(kk,sid,nv)
                        u=str((outs.get(sid) or {}).get('unit','')).lower() if isinstance(outs.get(sid),dict) else ''
                        if all(0<=v<=1 for v in s0.values()) and any(w in u for w in ('share','fraction','probab','chance','availability','efficien')) and x>1+1e-9: bad='physical end: output %s of %s (a share) passes 1 at value %r'%(kk,sid,nv)
                if bad: endr=bad; break
                for sid in sids:
                    o=outs.get(sid)
                    sg=signature(o,sid); sl=slots(o)
                    for kk,x in sl.items():
                        rg=R[sid]['slot_range'].setdefault(kk,[x,x]); rg[0]=min(rg[0],x); rg[1]=max(rg[1],x)
                    if sg!=last[sid]:
                        cross[sid].append({'between':[lastval,nv],'from':_json({p:last[sid].get(p) for p in set(sg)|set(last[sid]) if sg.get(p)!=last[sid].get(p)}),'to':_json({p:sg.get(p) for p in set(sg)|set(last[sid]) if sg.get(p)!=last[sid].get(p)})})
                        same[sid]=0
                        for p,s2 in sg.items():
                            for x in s2[1:]: R[sid]['P_union'][p]|=set(x)
                    else: same[sid]+=1
                    last[sid]=sg; lastout[sid]=sl
                lastval=nv
                if all(empty[sid] or (not single[sid] and same[sid]>=10) for sid in sids) and not all(empty.values()): endr='computed result unchanged for 10 steps'; break
            for sid in sids:
                per[sid]['directions'][dname]={'steps':k,'last_value':lastval,'end':endr,'changes':cross[sid][:12],'n_changes':len(cross[sid]),'slots_at_end':lastout.get(sid)}
        for sid in sids: R[sid]['rows'].append(per[sid])
    for sid in sids:
        R[sid]['P_union']={p:sorted(x) for p,x in R[sid]['P_union'].items()}
        R[sid]['secs']=round(time.time()-t0,1)
    return R
def build_targets(ids):
    T=[]; scr=collections.defaultdict(list)
    for sid in ids:
        if sid.startswith('LIB-'): T.append((FnTarget(sid,getattr(SL,sid[4:])),[sid])); continue
        if sid in SH.MODELS: T.append((FnTarget(sid,SH.MODELS[sid]),[sid])); continue
        if sid.startswith('am_'):
            import importlib.util as iu
            sp=iu.spec_from_file_location('sims_',B+'run-altermag-c2c-/step4/sims_.py'); m=iu.module_from_spec(sp)
            cwd=os.getcwd(); os.chdir(os.path.dirname(sp.origin)); sp.loader.exec_module(m); os.chdir(cwd)
            T.append((FnTarget(sid,getattr(m,sid)),[sid])); continue
        k=script_of(sid)
        if k: scr[k].append(sid)
        else: T.append((None,[sid]))
    for k,v in scr.items(): T.append((ScriptTarget(k,v),v))
    return T
def one_chunk(job):
    sids,idx=job
    (tgt,ss),=[x for x in build_targets(sids)]
    if tgt is None: return {sid:{'base_error':'no model code found for this id'} for sid in sids},None
    if isinstance(tgt,ScriptTarget):
        try: tgt.prep()
        except Exception as e: tgt.snaps=None
    full=tgt.sites; tgt.sites=[full[i] for i in idx] if idx is not None else full
    r=walk_target(tgt,ss)
    for sid in ss:
        x=r[sid]; x['sites_total']=len(full); x['code']=(tgt.mod if isinstance(tgt,FnTarget) else [os.path.relpath(p,B) for p in tgt.paths])
        if isinstance(tgt,FnTarget): x['functions']=[f.__name__ for f in tgt.funcs]; x['module_values_walked']=[n for n,_ in tgt.gnames]
        if 'sig0' in x: x['sig0']={p:_json(v) for p,v in x['sig0'].items()}
    return r,len(full)
def _wrap(j):
    t0=time.time()
    try: r=one_chunk(j)
    except BaseException as e:   # a per-job failure is recorded for that job (not as done) and does not kill the pool
        signal.alarm(0); return json.dumps(j),({'__job_error__':'%s: %s'%(type(e).__name__,str(e)[:200])},None,round(time.time()-t0,1))
    return json.dumps(j),(r[0],r[1],round(time.time()-t0,1))
def one(job):
    i,ids=job
    out={}
    for tgt,sids in build_targets(ids):
        if tgt is None:
            for sid in sids: out[sid]={'base_error':'no model code found for this id'}
            continue
        r=walk_target(tgt,sids)
        for sid in sids:
            x=r[sid]; x['sites_walked']=len(tgt.sites); x['code']=(tgt.mod if isinstance(tgt,FnTarget) else [os.path.relpath(p,B) for p in tgt.paths]); out[sid]=x
            if isinstance(tgt,FnTarget): x['functions']=[f.__name__ for f in tgt.funcs]; x['module_values_walked']=[n for n,_ in tgt.gnames]
    return out
if __name__=='__main__':
    tag=sys.argv[1]; ids=json.load(open(HERE+'SERVING-305-LIST-.json'))
    only=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2] else None
    ids=[i for i in ids if (not only or i in only)]
    BASE_S={}
    for l in open(HERE+'size.log'):
        if l.startswith('('):
            try: t=ast.literal_eval(l.strip()); BASE_S[t[0]]=t[3]
            except Exception: pass
    groups=collections.defaultdict(list)
    for sid in ids: groups[script_of(sid) or sid].append(sid)
    jobs=[]
    for gk,sids in groups.items():
        (tgt,ss),=build_targets(sids)
        n=len(tgt.sites) if tgt else 0; bs=BASE_S.get(gk if len(sids)>1 or gk not in BASE_S else sids[0],BASE_S.get(sids[0],0.01))
        per=max(1,int(60/max(bs*30,1e-3))) if n else 1
        if n==0: jobs.append((sids,None))
        else:
            for i in range(0,n,per): jobs.append((sids,list(range(i,min(n,i+per)))))
    jobs.sort(key=lambda j:-BASE_S.get(script_of(j[0][0]) or j[0][0],0.01))
    print('jobs',len(jobs),flush=True)
    import multiprocessing as mp
    res={}; done=0
    CK=HERE+'CKPT-%s.jsonl'%tag; prev=[]
    if os.path.exists(CK):
        for l in open(CK):
            try: prev.append(json.loads(l))
            except Exception: pass   # a line cut by an interruption is ignored; its job re-runs
    _cur={json.dumps(j) for j in jobs}; _stale=[x['job'] for x in prev if x['job'] not in _cur]
    prev=[x for x in prev if x['job'] in _cur]   # entries made under an earlier site list of the same sim are not merged (their jobs re-run)
    print('checkpoint entries not in the current job list (not merged):',len(_stale),flush=True)
    have={x['job'] for x in prev}
    todo=[j for j in jobs if json.dumps(j) not in have]
    print('checkpoint: %d jobs already done, %d to run'%(len(jobs)-len(todo),len(todo)),flush=True)
    fdck=os.open(CK,os.O_WRONLY|os.O_CREAT|os.O_APPEND,0o600)
    def _stream():
        for x in prev: yield x['r'],x['n']
        with mp.get_context('fork').Pool(int(os.environ.get('NP','7')),maxtasksperchild=8) as pool:
            for jk,(r,nfull,secs) in pool.imap_unordered(_wrap,todo):
                if '__job_error__' in r:
                    fe=os.open(HERE+'JOB-ERRORS-%s.jsonl'%tag,os.O_WRONLY|os.O_CREAT|os.O_APPEND,0o600); os.write(fe,(json.dumps({'job':jk,'error':r['__job_error__'],'secs':secs,'at':time.strftime('%H:%M:%S')})+'\n').encode()); os.close(fe)
                    print('JOB ERROR (not marked done; re-runs next time):',r['__job_error__'][:120],flush=True); continue
                os.write(fdck,(json.dumps({'job':jk,'r':r,'n':nfull,'secs':secs,'done_at':time.strftime('%H:%M:%S')},default=str)+'\n').encode()); os.fsync(fdck)
                yield json.loads(json.dumps(r,default=str)),nfull
    if True:
        for r,nfull in _stream():
            done+=1
            for sid,x in r.items():
                if sid not in res: res[sid]=x; continue
                y=res[sid]
                if 'rows' in x and 'rows' in y:
                    y['rows']+=x['rows']; y['secs']=y.get('secs',0)+x.get('secs',0)
                    for p,v in x['P_union'].items(): y['P_union'][p]=sorted(set(y['P_union'].get(p,[]))|set(v))
                    for k,(lo,hi) in x['slot_range'].items():
                        a0=y['slot_range'].setdefault(k,[lo,hi]); a0[0]=min(a0[0],lo); a0[1]=max(a0[1],hi)
            if done%20==0: print(done,'/',len(jobs),flush=True)
    for sid,x in res.items():
        if 'rows' in x: x['rows'].sort(key=lambda r:str(r.get('site')))
    s=json.dumps(res,default=str,indent=0)
    fd=os.open(HERE+'REBUILD-RAW-%s.json'%tag,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,s.encode()); os.close(fd)
    print('written',tag,len(res),flush=True)
