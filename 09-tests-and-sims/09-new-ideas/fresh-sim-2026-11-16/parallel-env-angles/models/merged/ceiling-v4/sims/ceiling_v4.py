#!/usr/bin/env python3
"""Ceiling v4 (project pt474u: "Make sure it's ceiling now ... ").
Reuses the v3 lineup model (lineup_v3.py, executed up to its lineup loop) through sandbox.py -> no writes to original files.
Every knob value beyond v3 is an IMPLEMENTATION OPTION / ASSUMPTION (labelled in KNOBS). the inventions (prism 0/1 paths, bounce/flip,
top latch, colour per layer, shaft-to-edge, latch-coordinated laser gating) are unchanged and on record.
Horizons: today (buildable now), near (about 2028-30), ceiling (engineering/physics bound). Coordinate-ascent recheck loop: each knob is
stepped through its allowed values and kept only if package TB/s rises >= 2 %; loop repeats until no knob gives >= 2 %."""
import os, sys, json, math, copy
H=os.path.dirname(os.path.abspath(__file__)); V3=os.path.join(H,"..","..","lawyer-package","v3","sims","lineup_v3.py")
g={"__file__":V3}; exec(open(V3).read().split("rows=[]")[0],g)
R,S,T,G,M,MIN_PITCH,GPU,GPU_FLUX,R0=(g[k] for k in ("R","S","T","G","M","MIN_PITCH","GPU","GPU_FLUX","R0"))
DT0,DTG0=M.DT,M.DT_GPU                       # model baseline: 40 C coolant inlet, DRAM 85 C, GPU 105 C
# MERGE M1 (fresh-sim 16 Nov 2026 , from parallel-shapes-gen3/MERGE-NOTES.md): tower footprint shape knob.
# edge_um = lane edge used for lane pitch; side_mm = cooled side-wall perimeter (scales g_side). 121 mm2 of silicon per die. Hollow = coolant core (needs invention #6).
SHAPE={"square":dict(edge_um=44000,side_mm=44.0,mm2=121.0),"rect4":dict(edge_um=55000,side_mm=55.0,mm2=121.0),"rect8":dict(edge_um=70000,side_mm=70.0,mm2=121.0),
       "hollow_rect4_c20":dict(edge_um=61500,side_mm=89.0,mm2=151.2),"hollow_rect4_c30":dict(edge_um=65700,side_mm=101.7,mm2=172.9)}
def cool(name,shape="square"):
    d=_cool(name); d["g_side"]=d.get("g_side",0.0)*SHAPE[shape]["side_mm"]/44.0; return d
def _cool(name):
    c3=dict(M.LEV["C3 future: L4+L5+L3+L2"])
    return {"C1":dict(M.LEV["C1 today: S3+L1+L2"]),"C2":dict(M.LEV["C2 near: S3+L4+L2"]),"C3":c3,"C3+":dict(c3,cav_every=2),
     # ASSUMPTION near: in-lid microfluidic top sink 10 mm2K/W, cavity 40 mm2K/W (Microsoft: microfluidics up to 3x cold plate)
     "C4":dict(c3,cav_every=2,Rcav=M.mm(40),Rtop=M.mm(10)),
     # ASSUMPTION ceiling: cavity after every die, two-phase/microfluidic 30 mm2K/W, top 6.5 mm2K/W (2x of 13, below MS 3x)
     "C5":dict(c3,cav_every=1,Rcav=M.mm(30),Rtop=M.mm(6.5))}[name]
DRAM_E={"today":2.72,"near":2.0,"research":1.28,"roadmap":R.D_ROAD}   # near 2.0 = ASSUMPTION midway today->research
# Allowed values per horizon (first = v3 Best value). rate = Gen-2 P lane rate (C,M step -3,-2); latch fF sets max rate: 5->18, 3.6->25, 2.8->32 (RC scaling, ASSUMPTION)
KNOBS={
 "today":  dict(shape=["square","rect4"],rateP=[18],lam=[32],rows=[1,2],loss_cut=[0,1.5],wpe=[0.15,0.20],cool=["C1"],around=[8],topP=[0],intercept=[None],inlet=[40,35,30],ext_laser=[False,True],margin=[0.15]),
 "near":   dict(shape=["square","rect4","rect8","hollow_rect4_c20"],rateP=[18,25],lam=[32,64],rows=[2,3],loss_cut=[1.5,3.0],wpe=[0.20,0.25],cool=["C2","C3","C3+","C4"],around=[12],topP=[0,8,12],intercept=[None,6.0],inlet=[40,35,30],ext_laser=[False,True],margin=[0.15,0.10]),
 "ceiling":dict(shape=["square","rect4","rect8","hollow_rect4_c20","hollow_rect4_c30"],rateP=[18,25,32],lam=[32,64,128],rows=[2,3,4],loss_cut=[1.5,3.0,4.0],wpe=[0.20,0.25,0.30],cool=["C3+","C4","C5"],around=[12],topP=[0,8,12],intercept=[None,6.0,3.0],inlet=[40,35,30],ext_laser=[False,True],margin=[0.15,0.10])}
ROBUST_M=dict(margin_add=0.05,inlet_add=5)   # Military robust: +5 % thermal margin, +5 C hotter coolant (wider ambient), 20 % spare lanes + 0.5 dB (in redesign.link)
EXT_LOSS_DB=1.5                               # ASSUMPTION: rack comb shelf -> fiber -> package connector extra loss
gb,gm=G.save_frac(0.10,"bursty")[0],G.save_frac(0.50,"bursty")[0]
_C={}
def ev(t,w,gen,K,stacks=4):
    key=(t,w,gen,stacks,tuple(sorted((k,str(v)) for k,v in K.items())))
    if key in _C: return _C[key]
    _C[key]=r=_ev(t,w,gen,K,stacks); return r
def _ev(t,w,gen,K,stacks):
    rate={"C":K["rateP"]-3,"M":K["rateP"]-2,"P":K["rateP"]}[t] if K["rateP"]>18 else R0[t]
    if gen=="Gen-1": rate=R0[t] if K.get("g1fixed",True) else rate
    inlet=K["inlet"]+(ROBUST_M["inlet_add"] if t=="M" else 0); M.DT=DT0-(inlet-40); M.DT_GPU=DTG0-(inlet-40)
    loss=K["loss_cut"]-(EXT_LOSS_DB if K["ext_laser"] else 0)
    R.RATES[t]=rate; base=R.RX_AVG_dBm; R.RX_AVG_dBm=(base[0]+5*math.log10(rate/R0[t])-loss,base[1]); S.P["aging_temp_margin"]=2.0
    try: Lk=R.link(t,w,"BF",stacks=stacks)
    finally: S.P["aging_temp_margin"]=1.0; R.RX_AVG_dBm=base; R.RATES[t]=R0[t]
    tb=w*rate*1e9; opt_in=Lk["laser_opt_W"]*10**(-0.7); Pd=K["E"]*1e-12*tb
    Ptop=R.E_LATCH*1e-12*tb+R.CLK_W_PER_KBIT*w/1024*(rate/18)
    q=T.dist(Pd,Ptop,0,opt_in); cf=cool(K["cool"],K.get("shape","square")); c=M.ceiling(cf,q); P=float(q.sum())
    pitch=SHAPE[K.get("shape","square")]["edge_um"]*K["rows"]/math.ceil(Lk["lanes"]/K["lam"]); tx=R.E_TX_BASE*R.ACT*1e-12*tb
    laser=Lk["laser_W"]*0.15/K["wpe"]; top=K["topP"]*{"C":1/3,"M":2/3,"P":1}[t] if K["topP"] else 0; n=K["around"]+round(top)
    need=1-(K["margin"]+(ROBUST_M["margin_add"] if t=="M" else 0))
    ok=P<=need*c and Lk["link"]=="feasible" and pitch>=MIN_PITCH and Lk["worst_dBm"]<=17
    mt=None
    if ok and n>K["around"] and K["intercept"]:
        und=dict(Rlink=M.RIF,Rlink2=M.RIF,Rint=M.mm(K["intercept"]),gpuW=GPU_FLUX[gen]*M.A); lo,hi=0.0,10.0
        for _ in range(30):
            m=(lo+hi)/2; d,gg=M.tower(q*m,under=und,**cf)
            if d<=M.DT and gg<=M.DT_GPU: lo=m
            else: hi=m
        mt=round(100*(1-1/lo),1) if lo>0 else -100; ok=mt>=100*(1-need)
    elif n>K["around"] and not K["intercept"]: ok=False
    M.DT,M.DT_GPU=DT0,DTG0
    on_pkg_laser=0 if K["ext_laser"] else n*laser
    return dict(line=t,bits=w,rate=rate,TBs=w*rate/8000,instack=round(P,1),margin=round(100*(1-P/c),1),margin_ontop=mt,n=n,laser_W=round(n*laser),
                pkg_W=GPU[gen]+n*(P+tx)+on_pkg_laser,wall_W=GPU[gen]+n*(P+tx)+n*laser,pitch=round(pitch),worst=Lk["worst_dBm"],ok=bool(ok))
def best_w(t,gen,K,cap_W=None):
    ok=lambda w:(lambda x:x["ok"] and (cap_W is None or x["pkg_W"]<=cap_W))(ev(t,w,gen,K))
    if not ok(1024): return None
    lo,hi=1024,2048
    while ok(hi) and hi<400000: lo,hi=hi,hi*2
    while hi-lo>512:
        m=((lo+hi)//2)//512*512
        if m<=lo: break
        if ok(m): lo=m
        else: hi=m
    return lo
def family(gen,K,cap_W=None):
    """C<M<P family: P max, M = P-512, C = P-1024 (as v3); shrink until all three fit."""
    w=best_w("P",gen,K,cap_W)
    if w is None: return None
    def fits(t,ww): x=ev(t,ww,gen,K); return x["ok"] and (cap_W is None or x["pkg_W"]<=cap_W)
    while w>1536 and not (fits("M",w-512) and fits("C",w-1024)): w-=512
    if w<=1536: return None
    for _ in range(6):   # Monte-Carlo recheck at 30 stacks; step down 512 bits if the boundary point fails (fix 16 Nov v4)
        fam={t:ev(t,ww,gen,K,stacks=30) for t,ww in (("C",w-1024),("M",w-512),("P",w))}
        if all(x["ok"] for x in fam.values()): return fam
        w-=512
        if w<=1536: break
    return None
def score(f): return -1 if f is None else sum(x["n"]*x["TBs"] for x in f.values())  # sum of C+M+P package TB/s (keeps all three high)
def climb(gen,hz,cap_W=None,start=None):
    KN=KNOBS[hz]; K={k:v[0] for k,v in KN.items()}; K.update(start or {}); K["E"]=DRAM_E["today" if gen=="Gen-1" else ("roadmap" if hz!="ceiling" else "research")]
    if gen=="Gen-2" and hz=="ceiling": K["E"]=min(DRAM_E["roadmap"],DRAM_E["research"])
    K["g1fixed"]=(hz=="today"); best=score(family(gen,K,cap_W)); log=[]
    for it in range(6):
        gained=False
        for k,vals in KN.items():
            for v in vals:
                if v==K[k]: continue
                K2=dict(K); K2[k]=v; s=score(family(gen,K2,cap_W))
                if s>=best*1.02 if best>0 else s>0: log.append((it,k,K[k],v,round(best,1),round(s,1))); K,best,gained=K2,s,True
        for a,b in (("topP","intercept"),("lam","rows"),("inlet","margin"),("rateP","cool")):   # pair moves (coupled knobs)
            for va in KN[a]:
                for vb in KN[b]:
                    if (va,vb)==(K[a],K[b]): continue
                    K2=dict(K); K2[a]=va; K2[b]=vb; s=score(family(gen,K2,cap_W))
                    if s>=best*1.02: log.append((it,a+"+"+b,(K[a],K[b]),(va,vb),round(best,1),round(s,1))); K,best,gained=K2,s,True
        if not gained: break
    # efficiency polish: knobs that do not raise TB/s are set to the value with the lowest wall power at >=99.5 % of the TB/s
    f=family(gen,K,cap_W); wall=sum(x["wall_W"] for x in f.values())
    for k in ("wpe","loss_cut","ext_laser","lam","rows"):
        for v in KN[k]:
            K2=dict(K); K2[k]=v; f2=family(gen,K2,cap_W)
            if f2 and score(f2)>=0.995*best and sum(x["wall_W"] for x in f2.values())<wall*0.995:
                log.append(("polish",k,K[k],v)); K,f,best,wall=K2,f2,score(f2),sum(x["wall_W"] for x in f2.values())
    # MERGE M1 shape re-check (fresh-sim 16 Nov 2026): the greedy climb tries shape before inlet/wpe/loss settle, so re-test every
    # shape once on the polished knobs and keep it at the same >=2 % rule (path-dependence fix; parallel job forced shape per run)
    for v in KN.get("shape",[]):
        if v==K.get("shape"): continue
        K2=dict(K); K2["shape"]=v; s2=score(family(gen,K2,cap_W))
        if s2>=best*1.02: log.append(("shape-recheck",K.get("shape"),v,round(best,1),round(s2,1))); K,best=K2,s2
    return K,family(gen,K,cap_W),log
if __name__=="__main__":
    PREV=json.load(open(os.path.join(H,"..","results","ceiling_v4_run1.json")))["results"]   # warm start from run 1 (usage saver)
    out={"knobs":KNOBS,"robust_military":ROBUST_M,"dram_pJ_per_bit":DRAM_E,"ext_laser_loss_dB":EXT_LOSS_DB,"results":{}}
    for gen in ("Gen-1","Gen-2"):
        for hz in ("today","near","ceiling"):
            if gen=="Gen-2" and hz=="today": continue   # Gen-2 needs roadmap DRAM energy: not buildable today
            prev=PREV.get(f"{gen}|{hz}",{}).get("knobs",{}) if hz!="today" else {}
            K,f,log=climb(gen,hz,start={k:v for k,v in prev.items() if k in KNOBS[hz] and v in KNOBS[hz][k]})
            rows={t:dict(bits=x["bits"],rate=x["rate"],towers=x["n"],pkg_TBs=round(x["n"]*x["TBs"],1),x_8HBM4E=round(x["n"]*x["TBs"]/32,1),
                         pkg_kW=round(x["pkg_W"]/1000,2),wall_kW=round(x["wall_W"]/1000,2),wall_kW_gated50=round((x["wall_W"]-x["laser_W"]*gm)/1000,2),
                         margin=x["margin"],margin_ontop=x["margin_ontop"],pitch_um=x["pitch"],worst_dBm=x["worst"],TBs_per_wall_kW=round(x["n"]*x["TBs"]/(x["wall_W"]/1000),1))
                  for t,x in f.items()} if f else None
            out["results"][f"{gen}|{hz}"]=dict(knobs={k:v for k,v in K.items()},family=rows,log=log)
            print(gen,hz,{k:v for k,v in K.items() if k not in("g1fixed",)},"\n  ",{t:(r["bits"],r["pkg_TBs"],r["pkg_kW"],r["wall_kW"],r["margin"]) for t,r in rows.items()} if rows else None,"\n   steps",len(log),flush=True)
    json.dump(out,open(os.path.join(H,"..","results","ceiling_v4.json"),"w"),indent=1)
