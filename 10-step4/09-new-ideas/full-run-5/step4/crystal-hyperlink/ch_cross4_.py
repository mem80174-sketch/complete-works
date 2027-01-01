""": everything vs everything, CROSS4 (supersedes CROSS3, which did not finish: its global Pareto step over ~2.4M combos was too slow).
Uses the CROSS3 option sets, the coupler modes, the orb family and the laser / light emitter, with screening recorded:
 - pruned before the product (dominated in every combo in CROSS2, both worst and best case): giant monolith and giant-from-modules at 2 units, separate role crystals,
   bodies SiC / glass / aluminium / cBN, metamaterial none / thermal lattice (CROSS2 lists the dominating options);
 - monitor family screened out of the product: it touches only its own two metrics (passive cooling, boxes), so both forms stay (trade) in every combo.
Every remaining combo is scored (none sampled). Per family, an option is PRUNED only if, in every context where it is valid, another option of the same family
dominates it (exact family-wise dominance over the full grid). Writes CRYSTAL-HYPERLINK-CROSS4-.json (new). No packet."""
import json,os,sys,itertools,collections,numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'
src=open(H+'ch_cross3_.py').read; src=src[:src.index('def pareto(U):')]
G={'__file__':H+'ch_cross3_.py','__name__':'cross3defs'}; exec(compile(src,'cross3defs','exec'),G)
FAM0=G['FAM']; score=G['score']; METRICS=G['METRICS']; BASE0=G['BASE']; INF=G['INF']
PRE={'arrangement':['giant monolithic crystal (2 units of area)','giant built from pre-tested modules (2 units)','separate role crystals (metamaterial / superlink links)'],
     'body':['silicon carbide (the-named)','glass / fused silica','aluminium (the-named)','cubic boron nitride (PUBLIC)'],'metamaterial':['none','thermal lattice body']}
FAM=[(f,[o for o in opts if o not in PRE.get(f,[])]) for f,opts in FAM0 if f!='monitor']
mi=[f for f,_ in FAM0].index('monitor')
sg=np.array([s for _,s in METRICS],float)
def full(c):  # insert the baseline monitor form
    c=list(c); c.insert(mi,BASE0[mi]); return c
BASE=[b for i,b in enumerate(BASE0) if i!=mi]
if BASE[[f for f,_ in FAM].index('metamaterial')] not in dict(FAM)['metamaterial']: pass
def grid(case):
    dims=[len(o) for _,o in FAM]; M=len(METRICS)
    V=np.full(dims+[M],np.nan); valid=np.zeros(dims,bool); inv=collections.Counter
    for idx in itertools.product(*[range(d) for d in dims]):
        c=[FAM[i][1][j] for i,j in enumerate(idx)]
        v,why,_=score(*full(c),case=case)
        if why: inv[why]+=1; continue
        V[idx]=np.array(v,float)*sg; valid[idx]=True
    return V,valid,inv
def family_prune(V,valid):
    res={}
    for ax,(f,opts) in enumerate(FAM):
        Vm=np.moveaxis(V,ax,0); vm=np.moveaxis(valid,ax,0); n=len(opts); out={}
        for a in range(n):
            dominated_everywhere=True; by=collections.Counter; contexts=int(vm[a].sum)
            if contexts==0: out[opts[a]]='never valid'; continue
            dom_any=np.zeros(vm[a].shape,bool)
            for b in range(n):
                if b==a: continue
                d=vm[a]&vm[b]&np.all(Vm[b]>=Vm[a],axis=-1)&np.any(Vm[b]>Vm[a],axis=-1)
                if d.any: by[opts[b]]+=int(d.sum)
                dom_any|=d
            share=float(dom_any[vm[a]].mean)
            out[opts[a]]=dict(valid_contexts=contexts,dominated_share=round(share,4),pruned=bool(share==1.0),dominated_by=dict(by.most_common(4)))
        res[f]=out
    return res
def vs_base(V,valid):
    b=np.array(score(*full(BASE))[0],float)*sg
    X=V[valid]; better=(X>b+1e-12).any(1); worse=(X<b-1e-12).any(1)
    cls=np.where(better&~worse,'win',np.where(worse&~better,'lose',np.where(~better&~worse,'tie','trade')))
    return cls,X
out={'what':__doc__,'metrics':METRICS,'families':{f:o for f,o in FAM},'pre_pruned':PRE,'screened_out_family':'monitor (independent: both forms kept, trade)','baseline':full(BASE)}
for case in ('worst','best'):
    V,valid,inv=grid(case); cls,X=vs_base(V,valid); cnt=collections.Counter(cls.tolist)
    fp=family_prune(V,valid)
    idxs=np.argwhere(valid); wins=[[FAM[i][1][j] for i,j in enumerate(ix)] for ix,c in zip(idxs,cls) if c in ('win','tie')]
    out[case]=dict(combos_valid=int(valid.sum),invalid=dict(inv),vs_baseline=dict(cnt),family_prune=fp,wins_and_ties=wins[:200],n_wins_ties=len(wins))
    print(case,int(valid.sum),dict(cnt),flush=True)
    for f,o in fp.items: print(' ',f,{k:(v['dominated_share'] if isinstance(v,dict) else v) for k,v in o.items},flush=True)
# pairs (one-at-a-time and every cross-family pair from the baseline, fixed interaction test) carried from the CROSS3 definitions
def cls_of(v,b):
    X=np.array(v)*sg; B=np.array(b)*sg; bt=(X>B+1e-12); wr=(X<B-1e-12)
    return 'win' if bt.any and not wr.any else 'lose' if wr.any and not bt.any else 'tie' if not bt.any and not wr.any else 'trade'
for case in ('worst','best'):
    bv=score(*BASE0,case=case)[0]; one={}; pairs=[]
    opts=[(i,o) for i,(f,os_) in enumerate(FAM0) for o in os_ if o!=BASE0[i]]
    for i,o in opts:
        c=list(BASE0); c[i]=o; one[(i,o)]=score(*c,case=case)[:2]
    for (i,o),(j,q) in itertools.combinations(opts,2):
        if i==j: continue
        c=list(BASE0); c[i]=o; c[j]=q; v,inv,_=score(*c,case=case)
        if inv: pairs.append(dict(a=o,b=q,invalid=inv)); continue
        va,ia=one[(i,o)]; vb,ib=one[(j,q)]
        if ia or ib: pairs.append(dict(a=o,b=q,vs_baseline=cls_of(v,bv),enabling=True)); continue
        pred=[y+z-b_ for y,z,b_ in zip(va,vb,bv)]
        inter=[METRICS[k][0] for k in range(len(METRICS)) if abs(v[k]-pred[k])>1e-9*max(1,abs(v[k])) and abs(v[k])<INF/10 and abs(pred[k])<INF/10]
        pairs.append(dict(a=o,b=q,vs_baseline=cls_of(v,bv),interaction_on=inter,interaction_delta={METRICS[k][0]:round(v[k]-pred[k],5) for k in range(len(METRICS)) if METRICS[k][0] in inter}))
    out['pairs_'+case]=dict(one_at_a_time={'%s = %s'%(FAM0[i][0],o):(dict(invalid=inv) if inv else cls_of(v,bv)) for (i,o),(v,inv) in one.items},pairs=pairs,
        counts=dict(collections.Counter(p.get('vs_baseline','invalid') for p in pairs)),interacting=[(p['a'],p['b'],p.get('interaction_on') or 'enabling') for p in pairs if p.get('interaction_on') or p.get('enabling')])
    print(case,'pairs',out['pairs_'+case]['counts'],'interacting',len(out['pairs_'+case]['interacting']),flush=True)
V2,valid2,_=grid('worst'); c2,_=vs_base(V2,valid2)
out['pass2']={'result':'unchanged' if dict(collections.Counter(c2.tolist))==out['worst']['vs_baseline'] else 'moved','what':'full re-run of the worst-case grid; class counts compared'}
fd=os.open(H+'CRYSTAL-HYPERLINK-CROSS4-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
print('pass2',out['pass2']['result'])
