#!/usr/bin/env python3
"""GPU v5 (project pt475u: "").
One integrated final-product simulation: GPU die using the methods internally + the memory towers, Value/Middle/Best x 4 tiers x C<M<P x Gen-1/Gen-2.
Reuses ceiling-v4 (-> v3 lineup -> sandbox.py; no writes to original files). the methods: TwinPath value-dependent short/long optical
paths, HoldGate hold-until-change latch + latch-coordinated laser gating, colour per layer, shaft-to-edge, activity-signal-driven power/cooling.
GPU-side numbers are ASSUMPTIONS anchored to sources (see GPU_SRC); every one is labelled."""
import os, sys, json, math
H=os.path.dirname(os.path.abspath(__file__)); C4=os.path.join(H,"..","..","ceiling-v4","sims","ceiling_v4.py")
__file__=C4; exec(open(C4).read.split("if __name__")[0]); H=os.path.dirname(os.path.abspath(sys.argv[0])) if sys.argv and sys.argv[0].endswith("gpu_v5.py") else os.path.join(os.path.dirname(C4),"..","..","gpu-v5","sims"); __file__=os.path.join(H,"gpu_v5.py")
V4=json.load(open(os.path.join(os.path.dirname(C4),"..","results","ceiling_v4.json")))["results"]
GPU_SRC=dict(blackwell="nvidia.com Blackwell: 2 reticle dies, 208 B transistors, 10 TB/s NV-HBI; GB200 NVL72 page: 20 PF FP4 sparse / 8 TB/s HBM3E per GPU; TDP ~1,000-1,200 W (The Register)",
  rubin="nvidia.com HGX page: Rubin 50 PF NVFP4 sparse / 35 PF dense, 288 GB HBM4, 22 TB/s (shipping 19.2 TB/s per ServeTheHome); ~1.8 kW guidance (Tom's Hardware); 45 C inlet",
  wires="Dally et al. VLSI 2018 (NVIDIA): on-chip wires 20-40 fJ/bit-mm, average Manhattan distance 20 mm on a large chip",
  movement_share="SC'25 (ACM 10.1145/3712285.3759815): data movement 40-60 % of A100 power on 3 of 5 apps, control plane is a big part; ASAP 2024: data movement 60-84 % of dynamic energy, DRAM largest")
# ---- GPU power split (ASSUMPTION anchored to the 40-60 % data-movement measurements) ----
SPLIT=dict(static=0.25,arith=0.30,move_hbm=0.18,move_global=0.135,move_local=0.135)   # move total 45 %
WIRE_FJ=30.0; DMAX=40.0       # fJ/bit-mm (mid of 20-40); global route lengths uniform 0-40 mm (mean 20 mm, Dally)
E_OPT_LINK=dict(tx=R.E_TX_BASE*R.ACT, latch=R.E_LATCH, laser=0.15)   # pJ/b on-die optical hop; laser 0.15 pJ/b wall = ASSUMPTION (short path, 1-2 bounces)
gm50=G.save_frac(0.50,"bursty")[0]
def gpu_saving(d0, laser_pJ=E_OPT_LINK["laser"], keep_hbm_ctrl=0.30, guardband=0.06, gate=True):
    """Fraction of GPU power saved at the SAME work. d0 = route length (mm) above which global traffic goes optical (TwinPath+HoldGate)."""
    e_opt=E_OPT_LINK["tx"]+E_OPT_LINK["latch"]+laser_pJ*((1-gm50) if gate else 1)
    # electrical energy for length d is WIRE_FJ*d; uniform d in [0,DMAX]; save (WIRE*d - e_opt) for d>d0
    tot=WIRE_FJ*DMAX**2/2/1000; saved=sum(max(0,WIRE_FJ*d/1000-e_opt)*0.01 for d in [x*0.01 for x in range(int(d0*100),int(DMAX*100))])
    s_glob=saved/tot
    s=SPLIT["move_hbm"]*(1-keep_hbm_ctrl)+SPLIT["move_global"]*s_glob
    dyn_left=1-SPLIT["static"]-s
    s+=dyn_left*guardband          # activity-signal-driven predictive VR: ~3 % voltage guardband cut -> ~6 % dynamic power (ASSUMPTION)
    return dict(total=round(s,4),global_frac_saved=round(s_glob,3),e_opt_pJ=round(e_opt,3),breakeven_mm=round(e_opt*1000/WIRE_FJ,1),
                same_power_perf_x=round((1-SPLIT["static"])/(1-SPLIT["static"]-s),3))
# ---- tiers (4 per line). GPU class W from sources: Jetson Thor 40-130 W, RTX PRO 6000 ~600 W (ASSUMPTION, not opened), Blackwell 1,200 W, Rubin ~1,800 W
TIERS={"T1 Edge":dict(gpu=130,around=2,cap=0.6,ext=False),"T2 Workstation":dict(gpu=600,around=4,cap=2.0,ext=False),
       "T3 Datacentre":dict(gpu=1200,around=8,cap=8.0,ext=True),"T4 Hyperscale":dict(gpu=1800,around=12,cap=None,ext=True)}
T4CAP={"Value":12.0,"Middle":25.0,"Best":None}
LEVEL_K={("Gen-1","Value"):"Gen-1|today",("Gen-1","Middle"):"Gen-1|near",("Gen-1","Best"):"Gen-1|ceiling",
         ("Gen-2","Value"):"Gen-2|near",("Gen-2","Middle"):"Gen-2|near",("Gen-2","Best"):"Gen-2|ceiling"}
def knobs(gen,lv,tier,d):
    K=dict(V4[LEVEL_K[(gen,lv)]]["knobs"]); T=TIERS[tier]
    if gen=="Gen-2" and lv=="Value": K.update(cool="C2",lam=32,rateP=18,topP=0,intercept=None)   # cheapest Gen-2 build
    K["around"]=min(T["around"],K["around"]) if tier!="T4 Hyperscale" else K["around"]
    if tier in("T1 Edge","T2 Workstation"): K.update(topP=0,intercept=None)
    K["ext_laser"]=T["ext"] and K.get("ext_laser",False) or T["ext"]
    if K["ext_laser"]: K["wpe"]=max(K["wpe"],0.30)
    K.update(d); return K
def run_cell(gen,lv,tier,sv,extra={}):
    T=TIERS[tier]; gW=T["gpu"]*(1-sv["total"]); GPU[gen]=gW; GPU_FLUX[gen]=gW/1600; _C.clear   # FIX (fresh sim pass 16 Nov 2026): cache key omits GPU watts
    cap=T4CAP[lv] if tier=="T4 Hyperscale" else T["cap"]
    K=knobs(gen,lv,tier,extra); f=family(gen,K,None if cap is None else cap*1000)
    return K,f,gW,cap
def rows_of(f,gW):
    return {t:dict(bits=x["bits"],rate=x["rate"],towers=x["n"],pkg_TBs=round(x["n"]*x["TBs"],1),x_RubinHBM4=round(x["n"]*x["TBs"]/19.2,1),
                   pkg_kW=round(x["pkg_W"]/1000,2),wall_kW=round(x["wall_W"]/1000,2),margin=x["margin"],margin_ontop=x["margin_ontop"]) for t,x in f.items} if f else None
if __name__=="__main__":
    # 1) GPU improvement loop: optical break-even threshold d0, gating on/off -> keep while >= 2 % gain
    hist=[]; best=None
    for d0 in (40,20,15,10,7.5,6,5,4):
        for gate in (False,True):
            s=gpu_saving(d0,gate=gate); hist.append(dict(d0=d0,gate=gate,**s))
            if best is None or s["total"]>=best["total"]*1.02: best=dict(d0=d0,gate=gate,**s)
    sv=best; print("GPU saving",sv,flush=True)
    # 2) integrated package sim, then 3) light recheck loop on package knobs (keep >= 2 %)
    out=dict(sources=GPU_SRC,split=SPLIT,gpu_loop=hist,gpu_best=sv,tiers=TIERS,t4cap=T4CAP,cells={})
    MOVES=[dict(inlet=30),dict(inlet=45),dict(margin=0.10),dict(around=12),dict(topP=12,intercept=6.0)]+[dict(shape="square"),dict(shape="rect4")]   # fresh-sim logic fix: per-cell shape (merged V4 shape can be wrong for capped / C2 cells)
    for gen in ("Gen-1","Gen-2"):
        for lv in ("Value","Middle","Best"):
            for tier in TIERS:
                K,f,gW,cap=run_cell(gen,lv,tier,sv); sc=score(f); log=[]
                for it in range(3):
                    g_=False
                    for mv in MOVES:
                        if all(K.get(k)==v for k,v in mv.items): continue
                        if tier in("T1 Edge","T2 Workstation") and ("topP" in mv or "around" in mv): continue
                        if lv=="Value" and gen=="Gen-1" and ("topP" in mv or mv.get("inlet")==30 and False): pass
                        K2,f2,_,_=run_cell(gen,lv,tier,sv,{**{k:v for k,v in K.items if k in("inlet","margin","around","topP","intercept","shape")},**mv})
                        if score(f2)>=sc*1.02 if sc>0 else score(f2)>0: log.append((mv,round(sc),round(score(f2)))); K,f,sc,g_=K2,f2,score(f2),True
                    if not g_: break
                r=rows_of(f,gW)
                ok=bool(r) and r["C"]["bits"]<r["M"]["bits"]<r["P"]["bits"] and r["C"]["pkg_TBs"]<r["M"]["pkg_TBs"]<r["P"]["pkg_TBs"]
                out["cells"][f"{gen}|{lv}|{tier}"]=dict(gpu_W=round(gW),cap_kW=cap,knobs={k:K.get(k) for k in ("cool","rateP","lam","rows","around","topP","inlet","margin","ext_laser","shape","intercept")},family=r,order_ok=ok,loop=log)
                print(gen,lv,tier,round(gW),cap,{t:(x["bits"],x["pkg_TBs"],x["pkg_kW"]) for t,x in r.items} if r else None,ok,len(log),flush=True)
    json.dump(out,open(os.path.join(H,"..","results","gpu_v5.json"),"w"),indent=1)
