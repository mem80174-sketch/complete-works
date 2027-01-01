import numpy as np, pandas as pd, glob, json, os, math
os.chdir(os.path.dirname(os.path.abspath(__file__)))
fs=[f for f in sorted(glob.glob('../data/gpower/cell*_pdu*.csv.gz'))]
df=pd.concat([pd.read_csv(f) for f in fs])
df=df[~df.bad_measurement_data]
P=df.pivot_table(index='time',columns=['cell','pdu'],values='measured_power_util').dropna()
R={'n_domains':P.shape[1],'n_times':len(P)}
def save(X,q=0.999):
    sep=X.quantile(q).sum(); sh=X.sum(1).quantile(q)
    mean=X.mean().sum()
    return dict(separate=float(sep),shared=float(sh),capacity_saving=float(1-sh/sep),reserve_saving=float(1-(sh-mean)/(sep-mean)))
R['all']=save(P)
R['per_cell']={c:save(P[c]) for c in sorted({c for c,_ in P.columns})}
x=P.iloc[:,0]
R['validation_identical']=save(pd.DataFrame({i:x for i in range(8)}))
# cooling proxy: same load
# topology
def htree(n):
    segs=[]
    def b(w,h,c,ax,lvl):
        if c==1: return
        d=(w if ax==0 else h)/4
        segs.extend([(d,c/2,lvl)]*2)
        nw,nh=(w/2,h) if ax==0 else (w,h/2)
        b(nw,nh,c//2,1-ax,lvl+1); b(nw,nh,c//2,1-ax,lvl+1)
    b(1,1,n,0,0); return segs
def comb(n):
    m=int(round(math.sqrt(n))); p=1/m; segs=[]; paths=[]
    for side in (0,1):
        rem=n//2; trunk=[]
        for r in range(m//2):
            d=p/2 if r==0 else p
            segs.append((d,rem,0)); trunk.append((d,rem))
            for s2 in (0,1):
                rr=m//2; br=list(trunk)
                for c in range(m//2):
                    dd=p/2 if c==0 else p
                    segs.append((dd,rr,1)); br.append((dd,rr)); paths.append(list(br)); rr-=1
            rem-=m
    return segs,paths
top={}
for n in (16,64):
    h=htree(n); c,paths=comb(n)
    Sh=sum(d*i for d,i,_ in h); Sc=sum(d*i for d,i,_ in c)
    # voltage drop along path with A_i = I_i/S: drop_i = I*d/A = d*S
    k=int(math.log2(n)); pl=sum(0.25/2**(i//2) for i in range(k))
    drops=[sum(d for d,_ in p)*Sc for p in paths]
    top[n]=dict(loss_ratio=Sh**2/Sc**2, htree_drop=pl*Sh, bus_drop_min=min(drops), bus_drop_max=max(drops), bus_drop_mean=float(np.mean(drops)),
                htree_worst_drop_over_bus_worst=pl*Sh/max(drops))
    # reliability: fraction of units lost for a random single link failure
    hl=np.mean([i for _,i,_ in h])/n; cl=np.mean([i for _,i,_ in c])/n
    top[n].update(htree_mean_units_lost=float(hl), bus_mean_units_lost=float(cl))
R['topology']=top
# cost of delivering shared reserve: loss scales with (sum L I)^2
R['note']='An alternate branch per level doubles conductor; a standard A/B dual feed also doubles it. Both give zero loss for one failure.'
json.dump(R,open('results.json','w'),indent=1); print(json.dumps(R,indent=1))
