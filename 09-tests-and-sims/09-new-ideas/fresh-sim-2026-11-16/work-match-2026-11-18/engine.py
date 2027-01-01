# -*- coding: utf-8 -*-
"""Exhaustive search of the carriers x forward/reverse x routing x the modifiers. Worst / middle / best. All parameters (A) unless taken from the saved model.
Carriers (the words): C colour/frequency, S sound/vibration, F flashes (time slots), B bounce/echo bins, D 1s and 0s code, M magnetic tag, H helix turns.
Direction per carrier: forward = one symbol of N (one-hot); reverse = broadband/steady/wide input split into channels, pattern of lit channels is the key (multi-hot, 2^u keys). D: reverse = inverted word. M: reverse = repel instead of attract.
Routing: none; table (pre-planned straight routes); tree / roots (inverted tree, two sides meet) / veins (tree with local loops) x branching 2,4,8 x steered or broadcast.
Modifiers from the ideas: spare channels and routes (A6), HoldGate hold (no new lookup when the instruction repeats), TwinPath (common instructions on the short path).
Not modelled because no number exists for them: the DMZ (always present), the parallel run, decoys, the unlock."""
import itertools, json, sys, time
from math import erfc, sqrt, log2, log10, ceil, lgamma, exp, log
def Q(x): return 0.5*erfc(x/sqrt(2))
LINK=8.54
CASES=("worst","mid","best")
BASE0={"worst":-3.0-LINK+10.0,"mid":0.0-LINK+13.0,"best":3.0-LINK+16.0}     # single optical link margin, dB (the 8.54 dB link loss; launch and sensitivity (A))
FAIL={"worst":0.04,"mid":0.01,"best":0.001}
CAR={
 "C":dict(N={"worst":16,"mid":95,"best":698},s={"worst":1/12,"mid":1/12,"best":1/12},thru={"worst":0.05,"mid":0.02,"best":0.005},fixed={"worst":4.0,"mid":3.0,"best":2.0},a={"worst":0.047,"mid":1e-4,"best":0.0},opt=True,split=True,lat=lambda c,u:{"worst":20.0,"mid":2.0,"best":0.2}[c]),
 "S":dict(N={"worst":8,"mid":32,"best":128},s={"worst":0.15,"mid":0.08,"best":0.04},own={"worst":3.0,"mid":10.0,"best":20.0},opt=False,split=True,lat=lambda c,u:{"worst":1e5,"mid":1e4,"best":1e3}[c]),
 "F":dict(N={"worst":16,"mid":64,"best":256},s={"worst":0.2,"mid":0.16,"best":0.1},thru={"worst":0.0,"mid":0.0,"best":0.0},fixed={"worst":0,"mid":0,"best":0},a={"worst":0,"mid":0,"best":0},opt=True,split=False,lat=lambda c,u:u*{"worst":100.0,"mid":50.0,"best":20.0}[c]/1000.0),
 "B":dict(N={"worst":4,"mid":8,"best":16},s={"worst":0.2,"mid":0.16,"best":0.1},thru={"worst":0.5,"mid":0.2,"best":0.05},fixed={"worst":0,"mid":0,"best":0},a={"worst":0,"mid":0,"best":0},opt=True,split=True,lat=lambda c,u:u*{"worst":100.0,"mid":50.0,"best":20.0}[c]/1000.0),
 "D":dict(N={"worst":16,"mid":16,"best":16},s={"worst":0.0,"mid":0.0,"best":0.0},thru={"worst":0,"mid":0,"best":0},fixed={"worst":0,"mid":0,"best":0},a={"worst":0,"mid":0,"best":0},opt=True,split=False,lat=lambda c,u:u/{"worst":25.0,"mid":50.0,"best":100.0}[c]),
 "M":dict(N={"worst":8,"mid":16,"best":24},sig={"worst":1.0,"mid":0.3,"best":0.1},opt=False,split=False,lat=lambda c,u:{"worst":1e7,"mid":1e6,"best":1e4}[c]),
 "H":dict(N={"worst":8,"mid":32,"best":128},s={"worst":0.2,"mid":0.16,"best":0.1},thru={"worst":0.2,"mid":0.05,"best":0.01},fixed={"worst":0,"mid":0,"best":0},a={"worst":0,"mid":0,"best":0},opt=True,split=True,lat=lambda c,u:u*{"worst":100.0,"mid":50.0,"best":20.0}[c]/1000.0),
}
SW={"err":{"worst":1e-3,"mid":1e-6,"best":1e-9},"loss":{"worst":1.0,"mid":0.5,"best":0.2},"lat":{"worst":1.0,"mid":0.1,"best":0.01},"preloss":{"worst":0.3,"mid":0.3,"best":0.3},"prelat":{"worst":0.3,"mid":0.1,"best":0.05},"table_max":{"worst":64,"mid":1024,"best":16384}}
HOLD={"worst":0.3,"mid":0.5,"best":0.7}       # share of lookups skipped because the instruction repeats (A)
TWIN={"worst":0.6,"mid":0.8,"best":0.9}       # share of lookups that are the common instructions on the short path (A)

# ----  /  games and mazes as routing structures (item 17). (A) = assumption of mine.
GAME_KINDS=("grid","bishop","knight","king","stack","maze","domino","mahjong","prism")
PRISM_SIG={"worst":0.5,"mid":0.2,"best":0.05}   #  (A): pointing/dispersion spread of a reflected beam, degrees
PRISM_RANGE=60.0                                  # (A): usable angular fan of one prism stage, degrees
def prism_err(b,case):
    sep=PRISM_RANGE/b; r=sep/PRISM_SIG[case]; return min(1.0,2*Q(r/2.0)*(1 if b>1 else 0))
PASS_LOSS={"prism":0.3,"bishop":0.3,"knight":0.3,"king":0.3,"stack":0.01,"maze":0.05,"domino":0.3,"mahjong":0.3,"grid":0.3}   # dB per passive level (gravity stack, maze corridor, self-steered tile, fixed hierarchy level)
PASS_LAT={"prism":0.02,"bishop":0.05,"knight":0.05,"king":0.05,"stack":0.005,"maze":0.02,"domino":0.05,"mahjong":0.05,"grid":0.05}
def game_route(kind,b,rem):
    """returns steer_levels, passive_levels, leaves L, reliability mode, element count"""
    side=max(2,ceil(sqrt(rem)))
    if kind=="grid":    return 2,0,side*side,"chain",2*side            # rook / queen: pick the row, then the column (two hops reach any square)
    if kind=="bishop":  s=max(2,ceil(sqrt(2*rem))); return 2,0,s*s//2,"chain",2*s   # same-colour squares only: half the board
    if kind=="knight":  d=max(2,ceil(2*side/3)); return d,0,side*side,"chain",8*d   # eight moves per hop, about 2/3 of the board width in hops
    if kind=="king":    return side,0,side*side,"chain",8*side             # adjacent squares only
    if kind=="stack":   h=ceil(rem/7); return 1,h,7*h,"chain",7+h           # Connect 4: pick the column (7 columns), gravity does the rest
    if kind=="maze":    d=1
    if kind=="maze":
        while b**d<rem and d<14: d+=1
        return d,2*d,b**d,"chain",b*d+2*d                                  # b-way junctions, two passive corridor stretches per junction; wrong key ends in a dead end
    if kind=="domino":  d=1
    if kind=="domino":
        while 7**d<rem and d<14: d+=1
        return 0,d,7**d,"chain",7*d                                          # the tile end value picks the next tile: no switch, but the end must be read
    if kind=="prism":
        d=1
        while b**d<rem and d<14: d+=1
        return 0,d,b**d,"chain",b*d                                          # : each stage reflects the light by angle to one of b outputs, passive
    if kind=="mahjong": g=1
    if kind=="mahjong":
        while 144**g<rem and g<6: g+=1
        return 3*g,0,144**g,"chain",18*g                                     # suit (4) then rank (9) then copy (4), per 144 tiles
GAME_ROUTES=[("prism",2,"steer"),("prism",4,"steer"),("prism",8,"steer"),("prism",16,"steer"),("prism",32,"steer"),("grid",1,"steer"),("bishop",1,"steer"),("knight",1,"steer"),("king",1,"steer"),("stack",7,"steer"),("maze",2,"steer"),("maze",4,"steer"),("domino",7,"steer"),("mahjong",144,"steer")]
def pgood(n,spare,pf):
    k=int(n*spare); tot=0.0
    for i in range(k+1): tot+=exp(lgamma(n+1)-lgamma(i+1)-lgamma(n-i+1)+i*log(pf)+(n-i)*log(1-pf))
    return min(1.0,tot)
def pcar(margin,s,a):
    Qn=7.0*10**(margin/20); Qe=1/(1/Qn+2*a); ber=Q(Qe)
    drift=erfc((1/2)/(sqrt(2)*s)) if s>0 else 0.0
    return min(1.0,2*ber+drift)
def plan(carriers,need,case):
    """give each carrier a key count k_i so that product >= need, smallest capacity first. direction is part of carrier tuple (name,dir)."""
    cap={}
    for (n,d) in carriers:
        N=CAR[n]["N"][case]; cap[(n,d)]=N if d=="f" else 2**N
    order=sorted(carriers,key=lambda c:cap[c]); rem=need; ks={}
    for idx,c in enumerate(order):
        left=len(order)-idx; want=ceil(rem**(1.0/left)); k=max(1,min(cap[c],want)); ks[c]=k; rem=ceil(rem/k)
    return ks,rem
def evaluate(carriers,route,mods,need,case):
    spare,hold,twin=mods
    kind,b,mode=route    # kind none/table/tree/roots/veins ; b branching ; mode steer/broadcast
    ks,rem=plan(carriers,need,case) if carriers else ({},need)
    # routing leaves needed
    L=1; depth=0; lost=0.0; err_route=0.0; lat_route=0.0; R_route=1.0; elems=0
    if kind=="table":
        L=min(rem,SW["table_max"][case]); rem=ceil(rem/L); loss=SW["preloss"][case]; lat_route=SW["prelat"][case]; elems=L; R_route=1.0
        route_loss=loss; route_split=0.0
    elif kind in("tree","roots","veins"):
        d=0
        while b**d<rem and d<14: d+=1
        depth=d; L=b**d if d>0 else 1; rem=ceil(rem/L)
        e=SW["loss"][case]*(1.22 if kind=="veins" else 1.0)
        route_loss=e*d if mode=="steer" else 0.3*d
        route_split=10*log10(L) if mode=="broadcast" else 0.0
        err_route=0.0 if mode=="broadcast" else 1-(1-SW["err"][case])**d
        if kind=="roots": err_route=1-(1-err_route)**2 if mode=="steer" else 0.0
        lat_route=(SW["lat"][case]*d if mode=="steer" else 0.05*d)
        f=FAIL[case]
        if kind=="veins": R_route=(1-f*f)**(1.22*d)
        elif kind=="roots": R_route=(1-f)**(2*d)
        else: R_route=(1-f)**d
        elems=b*d
    elif kind in GAME_KINDS:
        sl,pl,Lg,rmode,elems=game_route(kind,b,rem); depth=sl+(pl if kind in ("domino","prism") else 0); L=Lg; rem=ceil(rem/L)
        e=SW["loss"][case]
        route_loss=e*sl+PASS_LOSS[kind]*pl; route_split=0.0
        err_route=1-(1-(prism_err(b,case) if kind=="prism" else SW["err"][case]))**(sl+(pl if kind in ("domino","prism") else 0))        # a domino end is a decision too, read by the tile itself
        lat_route=SW["lat"][case]*sl+PASS_LAT[kind]*pl
        f=FAIL[case]; R_route=(1-f)**(sl+pl)
        mode="steer"
    else: route_loss=0.0; route_split=0.0
    covers=(rem<=1)
    # optical budget
    M=BASE0[case]-route_loss-route_split; own_opt=0.0
    ucount={}
    for (n,d) in carriers:
        c=CAR[n]; k=ks[(n,d)]
        u=k if d=="f" else max(1,ceil(log2(k)))
        if n=="D": u=max(1,ceil(log2(k))); 
        ucount[(n,d)]=u
        if c["opt"]:
            M-=c["fixed"][case] if u>0 and c["fixed"][case] else 0.0
            M-=c["thru"][case]*u
            if d=="r" and c["split"] and n!="D": M-=10*log10(max(u,1))
    errs=[]; lat=0.0; elems_c=0
    for (n,d) in carriers:
        c=CAR[n]; u=ucount[(n,d)]; elems_c+=u
        if n=="M":
            m=u; sig=c["sig"][case]; e=min(1.0,m*Q(1.0/sig)); errs.append(e)
        elif n=="S":
            mg=c["own"][case]-(10*log10(max(u,1)) if d=="r" else 0.0); e=pcar(mg,c["s"][case],0.0)
            e=e if d=="f" else 1-(1-e)**u; errs.append(e)
        elif n=="D":
            ber=Q(7.0*10**(M/20)); errs.append(1-(1-ber)**u)
        else:
            e=pcar(M,c["s"][case],c["a"][case]); e=e if d=="f" else 1-(1-e)**u; errs.append(e)
        lat=max(lat,c["lat"](case,u))
    # route node errors when optical margin low also hit steering decisions: apply the same BER per level
    if kind in("tree","roots","veins")+GAME_KINDS:
        ber=Q(7.0*10**(M/20)); err_route=1-(1-err_route)*(1-min(1.0,ber))**((depth if mode=="steer" else 0)+1)
    elif kind=="table":
        err_route=min(1.0,Q(7.0*10**(M/20)))
    err=1.0
    for e in errs: err*= (1-e)
    err=1-err*(1-err_route)
    # reliability of reachable keys
    f=FAIL[case]; E=elems_c+elems
    R_car=1.0
    for (n,d) in carriers:
        R_car*=(1-f) if d=="f" else (1-f)**ucount[(n,d)]
    R=R_car*(R_route if kind not in("none","table") else 1.0)*((1-f)**elems if kind=="table" else 1.0)
    if spare:
        Rs=pgood(max(E,20),0.05,f)
        R=max(R,Rs)
    success=(1-err)*R
    latency=lat+lat_route
    hit=1-HOLD[case] if hold else 1.0
    if twin: latency=latency*(TWIN[case]*0.3+(1-TWIN[case]))
    latency_avg=latency*hit
    shortfall=max(0.0,-M)
    return dict(covers=bool(covers),err=err,R=R,success=success,margin=M,shortfall_dB=shortfall,latency_ns=latency_avg,lookups_per_instr=hit)
def space:
    names=list(CAR)
    carrier_sets=[]
    for r in (1,2,3):
        for sub in itertools.combinations(names,r):
            for dirs in itertools.product("fr",repeat=r):
                carrier_sets.append(tuple(zip(sub,dirs)))
    routes=[("none",1,"-"),("table",1,"-")]
    routes+=GAME_ROUTES
    for kind in ("tree","roots","veins"):
        for b in (2,4,8):
            for mode in ("steer","broadcast"): routes.append((kind,b,mode))
    mods=list(itertools.product((0,1),repeat=3))
    return carrier_sets,routes,mods
if __name__=="__main__":
    cs,rt,md=space; print(len(cs),len(rt),len(md),len(cs)*len(rt)*len(md),flush=True)
    t0=time.time
    for need in (300,2000,20000):
        res=[]
        for ci,car in enumerate(cs):
            for ro in rt:
                for mo in md:
                    row=dict(carriers=("+".join(n+d for n,d in car) or "routing only"),route=f"{ro[0]}{'' if ro[0] in('none','table') else ro[1]}{'' if ro[2]=='-' else '-'+ro[2]}",mods="".join(map(str,mo)))
                    for case in CASES:
                        r=evaluate(car,ro,mo,need,case); row[case]=r
                    res.append(row)
        json.dump(res,open(f"engine_{need}.json","w"))
        print(need,len(res),'%.0fs'%(time.time-t0),flush=True)
