#!/usr/bin/env python3
"""Full-ALL Step 4 two-way combine with hybrid-closure loops (Sunday Dec 20 2026, ). Review only."""
import json, numpy as np, collections, re, time, sys
M=json.load(open('catalog-meta-PRIVATE.json'))
z=np.load('catalog-arrays.npz')
ids=M['ids']; desc=M['desc']; kind=M['new_kind']; nb=M['n_base']
X=z['X'].astype(np.float64); n=len(ids)
T=['make','thin','light','electron','heat','energy','compute','security','sense','bio','mobility','structure','mats','space','path']; ti={t:i for i,t in enumerate(T)}
E=np.zeros((15,15))
def e(a,b,w): E[ti[a],ti[b]]=w
for a,b,w in [('make','thin',2),('make','compute',2),('make','path',2),('make','mats',2),('make','light',1),('make','energy',1),('make','structure',1),('make','mobility',1),
 ('thin','light',2),('thin','compute',2),('thin','heat',1),('thin','energy',1),('thin','sense',1),('thin','path',1),
 ('electron','make',2),('electron','light',1),('electron','thin',1),('electron','sense',1),('electron','path',1),
 ('light','make',1),('light','compute',2),('light','sense',2),('light','path',1),
 ('heat','energy',1),('energy','heat',1),('heat','bio',1),('energy','bio',1),('energy','mobility',1),('energy','compute',1),('energy','make',1),
 ('security','compute',2),('security','energy',1),('security','mobility',1),('security','structure',1),('security','make',1),('security','bio',1),
 ('sense','security',2),('sense','make',1),('sense','bio',1),('sense','mobility',1),
 ('mobility','structure',1),('mobility','make',1),('mobility','bio',1),('structure','bio',1),('structure','make',1),
 ('mats','thin',1),('mats','heat',1),('mats','path',1),('mats','energy',1),('mats','structure',1),('mats','mobility',1),
 ('space','sense',1),('compute','security',1),('compute','make',1),('compute','mobility',1),('path','energy',1),('path','light',1),('bio','bio',1)]: e(a,b,w)
NEG=r'perpetual|free energy|over.?unity|time travel|gravity bend|no (known )?mechanism|time.?crystal power|moving location|seeing through time'
NEGOK=r'no over.?unity|not (a |true )?(perpetual|free energy|over.?unity)|never .{0,20}(perpetual|over.?unity)|no free energy|no perpetual'
neg=np.array([1.0 if (re.search(NEG,d.lower()) and not re.search(NEGOK,d.lower())) else 0.0 for d in desc])
neg[:nb]=np.maximum(neg[:nb], z['neg0'])
norm=np.sqrt(1+X.sum(1))
def score(Xs):
    S=(Xs@E@Xs.T)/np.outer(norm[:len(Xs)],norm[:len(Xs)])
    S=S-3*(neg[:len(Xs),None]+neg[None,:len(Xs)])
    np.fill_diagonal(S,np.nan); return S

def hubfair(S):
    # hub-fair: rank partners by score minus the partner's own mean score, so one broadly-tagged hub cannot take every top-10 slot
    mu=np.nanmean(S,axis=0)
    return S-0.5*mu[None,:]

def top10(S):
    H=hubfair(S).copy(); np.fill_diagonal(H,-np.inf)
    idx=np.argpartition(-H,10,axis=1)[:,:10]
    return idx

def concentration(idx):
    c=collections.Counter(idx.ravel().tolist())
    tot=idx.size
    top=c.most_common(1)[0]
    return top[1]/tot, len(c), top[0]

def run(Xs, label, maxloops=60):
    t0=time.time()
    S=score(Xs)
    base_top=top10(S)
    mean0=float(np.nanmean(S))
    cur=S.copy()
    deltas=[]; loops=[]
    prev_mean=mean0
    # hybrid closure loop: each loop, a pair also gets credit for the best mediating item (A->M, M->B two-way),
    # capped so the pair score never exceeds the direct score plus half the mediated gain (bounded recapture).
    best_med=None
    for L in range(1,maxloops+1):
        C=np.nan_to_num(cur,nan=-1e9)
        # max over mediator of min(C[a,m],C[m,b]) computed in blocks
        # exact max-min mediator via unique tag classes (score depends only on tag vector, norm, neg)
        key=[(tuple(Xs[i].astype(int)), round(float(norm[i]),9), float(neg[i])) for i in range(len(C))]
        uk={}; cls=np.array([uk.setdefault(k,len(uk)) for k in key])
        U=len(uk); rep=np.array([int(np.where(cls==c)[0][0]) for c in range(U)])
        CU=C[np.ix_(rep,rep)]
        medU=np.max(np.minimum(CU[:,rep][:,:,None][:, :U, :], CU[rep,:][None,:,:]),axis=1) if False else None
        medU=np.full((U,U),-1e9)
        for c in range(U):
            np.maximum(medU, np.minimum(CU[:,c][:,None], CU[c,:][None,:]), out=medU)
        med=medU[np.ix_(cls,cls)]
        # a mediator must be a third item: for pairs within one class this is fine; self handled by diagonal nan
        D=np.nan_to_num(S,nan=0.0)
        gain=np.maximum(0.0, med-np.nan_to_num(cur,nan=0.0))
        new=np.nan_to_num(cur,nan=0.0)+0.5*gain*0.5**0  # bounded: half the mediated gain, applied once per loop on remaining gap
        new=np.minimum(new, D+0.5*np.maximum(0.0, med-D))
        np.fill_diagonal(new,np.nan)
        mn=float(np.nanmean(new)); d=mn-prev_mean
        tl=top10(new)
        changed=float((tl!=top10(cur)).any(axis=1).mean())
        deltas.append(d); loops.append(dict(loop=L,mean=mn,delta=d,top10_rows_changed_frac=changed))
        cur=new; prev_mean=mn
        if abs(d)<1e-4 and changed<0.001: break
    fin_top=top10(cur)
    c0=concentration(base_top); c1=concentration(fin_top)
    # two-way asymmetry
    asym=float(np.nanmean(np.abs(S-S.T)))
    res=dict(label=label,n=int(len(Xs)),directed_pairs=int(len(Xs)*(len(Xs)-1)),mean_direct=mean0,mean_final=float(np.nanmean(cur)),
             loops=loops,stop_reason=('delta<1e-4 and top-10 change<0.1%' if len(loops)<maxloops else 'max loops'),
             top_item_share_direct=c0[0],distinct_top10_partners_direct=c0[1],top_item_share_final=c1[0],distinct_top10_partners_final=c1[1],
             two_way_asymmetry_mean=asym,neg_items=int(neg[:len(Xs)].sum()),seconds=time.time()-t0)
    res['top_item_direct']=ids[c0[2]]; res['top_item_final']=ids[c1[2]]
    return res,S,cur,fin_top

# track assignment
SEAL=set(M['SEALROWS']); TS=set(M['TSROWS'])
priv=np.array(M['new_priv'],bool)
def track(i):
    k=ids[i]; dd=desc[i]
    mm=re.fullmatch(r'INV(\d{3})',k)
    if k.startswith(('NUC','EN-NUCLEAR','SEAL-NUC','NUCLEAR')) or (mm and 'NUCLEAR' in dd.upper()[:80]): return 'nuclear'
    if k.startswith('TS-') or 'trade secret' in dd.lower()[:60] or (mm and int(mm.group(1)) in TS): return 'trade secret'
    if k.startswith(('SEAL','SEALED')) or (mm and int(mm.group(1)) in SEAL): return 'sealed'
    if priv[i]: return 'private message'
    return 'open'
tracks=[track(i) for i in range(n)]
print(collections.Counter(tracks))
results={}
res_all,S,Sf,top=run(X,'all tracks (private full run)')
results['all']=res_all
openidx=[i for i in range(n) if tracks[i]=='open']
res_open,_,_,_=run(X[openidx],'open non-private run')
results['open']=res_open
for tr in ['sealed','trade secret','nuclear']:
    sel=[i for i in range(n) if tracks[i] in ('open',tr)]
    r,_,_,_=run(X[sel],f'private {tr} run (open + {tr})')
    r['track_items']=sum(1 for i in sel if tracks[i]==tr)
    results[tr]=r
np.savez_compressed('step4-arrays.npz', S=S.astype(np.float32), Sf=Sf.astype(np.float32), top=top.astype(np.int32), neg=neg)
json.dump(dict(tracks=tracks,openidx=openidx),open('tracks-PRIVATE.json','w'))
json.dump(results,open('STEP4-ALL-RESULTS-PRIVATE.json','w'),indent=1)
for k,r in results.items():
    print(k, r['n'], r['directed_pairs'], 'loops', len(r['loops']), 'mean', round(r['mean_direct'],5), '->', round(r['mean_final'],5), r['stop_reason'])
    print('   deltas', [f"{l['delta']:.6f}" for l in r['loops']])
    print('   hub share', round(r['top_item_share_direct'],4), r['top_item_direct'], '->', round(r['top_item_share_final'],4), r['top_item_final'], 'distinct', r['distinct_top10_partners_direct'], r['distinct_top10_partners_final'], 'sec', round(r['seconds'],1))
