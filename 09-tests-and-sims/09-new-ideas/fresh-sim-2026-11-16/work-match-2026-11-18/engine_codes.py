# -*- coding: utf-8 -*-
"""Second pass (): recombine ALL the exact codes with each other and with the prior best matcher.
Codes: P primes, O odds/evens, B 1s/0s, A alphabet, T tally lines, R Roman numerals, D dots, K Braille (codes.py).
Combos: every set of 1, 2 or 3 codes (92 sets), fields in series (one channel, slots add) or in parallel (one channel per field, split loss 10log10(k), time = longest), plus the empty set (the prior best alone).
Routing: the 20 routing options (none, table, tree/roots/veins x 2,4,8 x steer/broadcast) handle whatever key count the codes leave over, exactly as in engine.py.
Modifiers: spares, HoldGate, TwinPath (8). Worst / middle / best. Needs 300 / 2,000 / 20,000. Full enumeration, no pruning."""
import itertools, json, time
import numpy as np
from math import ceil, log10, erfc, sqrt
import engine as E
from codes import *
Q=E.Q
from functools import lru_cache
@lru_cache(maxsize=None)
def wfactor(b,rem):
    d=max(1,ceil(log(max(rem,2))/log(b))); N=int(min(rem,20000))
    cum=np.cumsum([float(b)**j for j in range(1,d+1)])
    depth=np.minimum(d,np.searchsorted(cum,np.arange(1,N+1),side='left')+1)
    w=1.0/np.arange(1,N+1)
    return float(min(1.0,(depth*w).sum/w.sum/d))
def plan_fields(sel,need,case):
    caps={c:kmax(c,case) for c in sel}
    order=sorted(sel,key=lambda c:caps[c]); rem=need; ks={}
    for idx,c in enumerate(order):
        left=len(order)-idx; want=ceil(rem**(1.0/left)); k=max(1,min(caps[c],want)); ks[c]=k; rem=ceil(rem/k)
    return ks,rem
def evaluate(sel,layout,route,mods,need,case):
    spare,hold,twin=mods
    ks,rem=plan_fields(sel,need,case) if sel else ({},need)
    r=E.evaluate(,route,mods,rem,case)            # route-only evaluation for the keys the codes leave over (includes route margin, error, reliability, hold/twin latency)
    nf=len(sel)
    split=10*log10(nf) if (layout=="par" and nf>1) else 0.0
    M=r["margin"]-split
    f=E.FAIL[case]
    slots=[lmax(c,ks[c]) for c in sel]; avgs=[lavg(c,ks[c]) for c in sel]
    if nf==0: Lm=0; La=0.0
    elif layout=="par": Lm=max(slots); La=max(avgs)
    else: Lm=sum(slots); La=sum(avgs)
    ber=Q(7.0*10**(M/20)); nbits=sum(slots) if nf else 0       # every slot of every field must be read correctly
    e_code=1-(1-min(1.0,ber))**nbits if nf else 0.0
    err=1-(1-r["err"])*(1-e_code)
    R_code=(1-f)**(nf if layout=="par" else (1 if nf else 0))
    R=r["R"]*R_code
    covers=r["covers"] and (Lm<=WCAP[case]*(nf if layout=="par" else 1) or nf==0)
    factor=(E.TWIN[case]*0.3+(1-E.TWIN[case]) if twin else 1.0)*((1-E.HOLD[case]) if hold else 1.0)
    rl=r["latency_ns"]
    if "W" in sel and route[0] in ("tree","roots","veins"):                       # : weights as priority and routing: heavier (more common) goes to the shallow branches
        rl=rl*wfactor(route[1],rem)
    lat=rl+La*SLOT_NS[case]*factor
    return dict(covers=bool(covers),err=err,R=R,success=(1-err)*R,margin=M,latency_ns=lat,slots_max=Lm,slots_avg=round(La,1))
def space:
    sets=[(,"none")]
    names=list(NAMES)
    for r in (1,2,3):
        for sub in itertools.combinations(names,r):
            sets.append((sub,"ser"))
            if r>1: sets.append((sub,"par"))
    routes=[("none",1,"-"),("table",1,"-")]+E.GAME_ROUTES
    for kind in ("tree","roots","veins"):
        for b in (2,4,8):
            for mode in ("steer","broadcast"): routes.append((kind,b,mode))
    return sets,routes,list(itertools.product((0,1),repeat=3))
if __name__=="__main__":
    sets,routes,mods=space; print(len(sets),len(routes),len(mods),len(sets)*len(routes)*len(mods),flush=True)
    t0=time.time
    for need in (300,2000,20000):
        res={}; nrows=0
        for sel,lay in sets:
            for ro in routes:
                for mo in mods:
                    row=dict(codes="+".join(sel) or "none",layout=lay,route=f"{ro[0]}{'' if ro[0] in('none','table') else ro[1]}{'' if ro[2]=='-' else '-'+ro[2]}",mods="".join(map(str,mo)))
                    for case in CASES: row[case]=evaluate(sel,lay,ro,mo,need,case)
                    kk=tuple((bool(row[c]['covers']),round(row[c]['success'],12),round(row[c]['latency_ns'],9)) for c in CASES); nrows+=1
                    if kk in res: res[kk]['_n']+=1
                    else: row['_n']=1; res[kk]=row
        res=list(res.values); json.dump(res,open(f"engine_codes_{need}.json","w"))
        print(need,nrows,'rows, unique',len(res),'%.0fs'%(time.time-t0),flush=True)
