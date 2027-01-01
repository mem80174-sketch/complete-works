#!/usr/bin/env python3
"""Vented cooling enclosure (the idea, 16 Nov 2026 8:49 PM): vents / flaps / coolant valves at package, board, tray and rack
level that open PREDICTIVELY from the latch activity signal (ahead of the heat). Every number marked A: is an assumption.
Model: transient lumped thermal network, hierarchy zone<package<board<tray<rack<row, per-zone flow set by valves at the
chosen levels (valved level = flow split by need; un-valved level = equal split, so the parent must feed n x the neediest child).
For every combination of levels (15 subsets + 'whole system enclosed together') we find the smallest thermal guard that keeps
every zone at or under its limit (bisection = the iterate-until-<1 % loop: stops when the guard step is < 0.05 K),
then report temperature, cooling power, total power, margin -> performance headroom, cost, reliability. Second method at the end."""
import numpy as np, itertools, json, os, math
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(H,"..","results"); os.makedirs(OUT,exist_ok=True)
LEVELS=["package","board","tray","rack"]
A=dict(
 dt=0.1, T=600.0, seed=int(os.environ.get("VENT_SEED","20261116")),  # parallel-env-angles: seed override
 DT_budget=45.0,          # A: K from coolant inlet to tower limit (model: DRAM 85 C - 40 C inlet), same as ceiling-v4
 split=dict(cond=0.5,conv=0.3,fluid=0.2),   # A: share of the full-load rise that is conduction / convection (~f^-0.8) / coolant heating (~1/f)
 conv_exp=0.8,            # Dittus-Boelter-type convective scaling (public textbook relation)
 idle=0.35,               # A: power at zero activity as a fraction of full (static + clocks)
 f_min=0.25,              # A: minimum flow per branch (valve never fully shut; fail-open spring)
 tau_pkg={"liquid":1.0,"air":8.0},        # A: s, die/tower to coolant lumped time constant
 tau_sense=1.0,           # A: s, temperature sensor + filter lag (reactive control)
 tau_valve=dict(package=0.2,board=0.5,tray=1.0,rack=3.0),   # A: s, microvalve / manifold valve / tray damper / rack valve or door flap
 tau_pump={"liquid":2.0,"air":3.0},       # A: s, pump or fan speed change
 valve_dp=0.05,           # A: +5 % pressure drop per valved level (valve authority)
 sched_lead=1.0,          # A: s, job-scheduler look-ahead available, only when all levels share one controller ('whole system enclosed')
 lead_try=(0.1,0.2,0.5,1.0),  # look-ahead values tried (<= sched_lead); best kept
 margin_current=0.10,     # model: current design tower margin with predictive coolant (ceiling-v4 S2 / base-v6 PRED_MARGIN)
 margin_floor=0.05,       # A: floor for sensor accuracy (~2 K) + ageing; no design goes below this
 actuator_W=2.0,          # A: W per valve / flap actuator, average
 Ea=0.7, kB=8.617e-5,     # A: Arrhenius activation energy eV for wear-out (common industry planning value)
 cm_exp=2.0,              # A: Coffin-Manson exponent for solder / bump fatigue vs temperature swing
 mtbf_valve_h=(200_000,1_000_000),   # A: valve / damper actuator MTBF range
 usd_kWh=0.08,            # A: industrial electricity $/kWh
 years=4,                 # A: depreciation life
)
# Systems (hierarchy counts: zones/pkg, pkgs/board, boards/tray, trays/rack, racks/row) and cooling share of IT power at the
# current design. Liquid: base-v6 L1 assumption 2.5 % pump/CDU/fan overhead. Air: A: 4 % (NSF/ASME: 2-4 % modern servers; SIGARCH 5-15 %).
SYS={"Gen-2 Best T4 (liquid, 7 pkgs/rack)":dict(h=[4,1,1,7,4],cool="liquid",share=0.025,pkg_kW=83.15,pkgs_rack=7,rack_kW=1000),
     "Gen-2 Value T4 (liquid, 46 pkgs/rack)":dict(h=[4,2,1,23,4],cool="liquid",share=0.025,pkg_kW=11.97,pkgs_rack=46,rack_kW=1000),
     "Gen-2 Value T2 workstation (air, 1 pkg)":dict(h=[4,1,1,1,1],cool="air",share=0.04,pkg_kW=2.0,pkgs_rack=1,rack_kW=2.0)}
WORK={"training (synchronised)":(0.80,0.05,0.05,0.10),"mixed inference":(0.40,0.20,0.20,0.20)}   # A: weights global/tray/pkg/zone
COST={"package":(20,80),"board":(30,100),"tray":(50,200),"rack":(500,3000)}   # A: $ per valve point (pkg zone-valve set, board, tray, rack)
ENCL=(2000,10000)   # A: $ per rack, sealed shared enclosure + one controller ('whole system enclosed')
def telegraph(rng,n,steps,dwell):   # random two-level activity, mean dwell (s)
    x=np.zeros((n,steps)); s=rng.random(n)
    for k in range(steps):
        flip=rng.random(n)<A["dt"]/dwell; s=np.where(flip,rng.random(n),s); x[:,k]=s
    return x
def trace(sysd,w,rng):
    z,pb,bt,tr,rr=sysd["h"]; steps=int(A["T"]/A["dt"]); t=np.arange(steps)*A["dt"]
    g=((t%2.5)<1.75).astype(float)*0.95+0.05; g[(t%120)<10]=0.05            # A: 2.5 s training step, 70 % duty, 10 s pause every 120 s
    nz=z*pb*bt*tr*rr; idx=np.arange(nz)
    T_=telegraph(rng,tr*rr,steps,20.0)[idx//(z*pb*bt)]; P_=telegraph(rng,pb*bt*tr*rr,steps,10.0)[idx//z]; Z_=telegraph(rng,nz,steps,5.0)
    a=w[0]*g+w[1]*T_+w[2]*P_+w[3]*Z_
    return np.clip(a,0,1)
def need_flow(p,guard,sp):  # flow (1 = design) that holds a zone at limit-guard in steady state, power p (1 = full)
    # rise = DT*(cond*p + conv*p*f^-e + fluid*p/f) <= DT-guard ; solve by fixed-point bisection on f (vectorised)
    lo=np.full_like(p,A["f_min"]); hi=np.full_like(p,4.0)
    for _ in range(30):
        m=(lo+hi)/2; r=A["DT_budget"]*p*(sp["cond"]+sp["conv"]*m**-A["conv_exp"]+sp["fluid"]/m)
        ok=r<=A["DT_budget"]-guard; hi=np.where(ok,m,hi); lo=np.where(ok,lo,m)
    return hi
def allocate(need,sysd,valved):
    """need per zone -> commanded flow per zone, through the hierarchy. Un-valved level: every child gets the max child need."""
    f=need.copy(); size=1
    for lev,n in zip(LEVELS,sysd["h"][:4]):
        grp=f.reshape(-1,n*size)
        if lev not in valved:
            # children (blocks of `size` zones) all get the flow pattern of the neediest child, scaled up
            blocks=grp.reshape(grp.shape[0],n,size); mx=blocks.max(axis=1,keepdims=True)
            grp=np.broadcast_to(mx,blocks.shape).reshape(grp.shape)
        f=grp.reshape(-1); size*=n
    # rack level also allocates across racks in the row (one CDU per row, A: 4 racks); without rack valves each rack gets the max
    if "rack" not in valved:
        grp=f.reshape(sysd["h"][4],-1); f=np.broadcast_to(grp.max(axis=0),grp.shape).reshape(-1)
    return f
def run(sysd,act,valved,mode,guard,lead=0.0):
    """mode: 'reactive' (temperature-sensed, delayed) or 'predictive' (latch activity signal). Returns metrics."""
    sp=A["split"]; dt=A["dt"]; cool=sysd["cool"]; p=A["idle"]+(1-A["idle"])*act      # zone power, 1 = full
    nz,steps=p.shape; tp=A["tau_pkg"][cool]
    # signal the controller sees
    if mode=="reactive":
        sig=np.empty_like(p); s=p[:,0].copy(); k_=1-math.exp(-dt/(tp+A["tau_sense"]))
        for k in range(steps): s+=k_*(p[:,k]-s); sig[:,k]=s
    else:
        # look-ahead (scheduler, 'whole system' only): command for the MAX power over the next `lead` s (open early, close late)
        sh=int(round(lead/dt)); sig=p.copy()
        for j in range(1,sh+1): sig=np.maximum(sig,np.concatenate([p[:,j:],np.repeat(p[:,-1:],j,axis=1)],axis=1))
    tau_eff=min([A["tau_pump"][cool]]+[A["tau_valve"][l] for l in valved])   # fix run 2: fastest actuator on the path (pump always present)
    kf=1-math.exp(-dt/tau_eff); kt=1-math.exp(-dt/tp)
    f=np.ones(nz); T=np.full(nz,A["DT_budget"]*0.5); Tmax=-1e9; Tsum=0; pump=0; swings=[]; Tlast=None; Tz=[]
    vdp=1+A["valve_dp"]*len(valved)
    for k in range(steps):
        cmd=allocate(need_flow(sig[:,k],guard,sp),sysd,valved)
        f+=kf*(cmd-f); f=np.maximum(f,A["f_min"])
        Tss=A["DT_budget"]*p[:,k]*(sp["cond"]+sp["conv"]*f**-A["conv_exp"]+sp["fluid"]/f)
        T+=kt*(Tss-T)
        if k*dt>20: Tmax=max(Tmax,T.max()); Tsum+=T.mean(); pump+=f.mean()*(f.max()**2)*vdp
        if k%10==0: Tz.append(T.copy())
    n=steps-int(20/dt); Tz=np.array(Tz)[int(20/dt/10):]
    return dict(overshoot=Tmax-A["DT_budget"],T_mean=Tsum/n,pump_rel=pump/n,p_mean=p.mean(),swing=float(np.mean(Tz.max(0)-Tz.min(0))))
def solve(args):
    sname,wname,valved,mode,lead=args; sysd=SYS[sname]; rng=np.random.default_rng(A["seed"]); act=trace(sysd,WORK[wname],rng)
    lo,hi=-5.0,25.0; it=0   # guard K: smallest guard with overshoot <= 0 (iterate until the step < 0.05 K)
    while hi-lo>0.05:
        m=(lo+hi)/2; r=run(sysd,act,valved,mode,m,lead); it+=1
        if r["overshoot"]<=0: hi=m
        else: lo=m
    r=run(sysd,act,valved,mode,hi,lead); r.update(guard=hi,iters=it); return (sname,wname,tuple(valved),mode,lead),r
if __name__=="__main__":
    combos=[()]+[c for n in range(1,5) for c in itertools.combinations(LEVELS,n)]
    jobs=[]
    for s in SYS:
        for w in WORK:
            jobs.append((s,w,(),"reactive",0.0))                       # industry: temperature-sensed pump/fans, no vents
            jobs.append((s,w,LEVELS,"reactive",0.0))                   # vents at all levels, but sensor-driven (prior-art style)
            for c in combos: jobs.append((s,w,c,"predictive",0.0))     # () = CURRENT DESIGN (latch-signal predictive pump only)
            for L in A["lead_try"]: jobs.append((s,w,LEVELS,"predictive",L))   # whole system enclosed together, one controller + look-ahead
    with Pool(8) as P: R=dict(P.map(solve,jobs))
    res={}
    for s,sd in SYS.items():
        for w in WORK:
            cur=R[(s,w,(),"predictive",0.0)]; g0=cur["guard"]; static=0.0   # fix run 2, A: today's 10 % margin is all transient guard of the current design -> margin scales with guard
            def row(key,label,cost_pts,encl=False):
                r=R[key]; margin=max(A["margin_floor"],A["margin_current"]*r["guard"]/g0)
                pump_pct=sd["share"]*r["pump_rel"]/cur["pump_rel"]   # % of IT, scaled so the current design = assumed share
                z,pb,bt,tr,rr=sd["h"]; npts=dict(package=sd["pkgs_rack"],board=max(1,sd["pkgs_rack"]//pb),tray=max(1,sd["pkgs_rack"]//(pb*bt)),rack=1)
                pts=sum(npts[l] for l in key[2]); cost=[sum(npts[l]*COST[l][i] for l in key[2])+(ENCL[i] if encl else 0) for i in (0,1)]
                act_pct=pts*A["actuator_W"]/(sd["rack_kW"]*1000)
                Tm=r["T_mean"]+(A["DT_budget"]*0+40)  # absolute mean tower temp, 40 C inlet
                return dict(label=label,levels=list(key[2]),mode=key[3],guard_K=round(r["guard"],2),margin=round(margin,3),
                            T_peak_C=round(40+A["DT_budget"]+r["overshoot"],1),T_mean_C=round(40+r["T_mean"],1),swing_K=round(r["swing"],2),
                            cooling_pct_IT=round(100*pump_pct,3),actuators_pct_IT=round(100*act_pct,4),valve_points=pts,cost_usd=cost,iters=r["iters"],_r=r)
            rows=[row((s,w,(),"reactive",0.0),"industry reactive (no vents, sensor-driven)",0),
                  row((s,w,(),"predictive",0.0),"CURRENT DESIGN (latch-signal predictive pump, no vents)",0),
                  row((s,w,tuple(LEVELS),"reactive",0.0),"vents all levels, sensor-driven (prior-art style)",0)]
            for c in combos[1:]: rows.append(row((s,w,c,"predictive",0.0),"vents: "+"+".join(c),0))
            bestL=min(A["lead_try"],key=lambda L:(R[(s,w,tuple(LEVELS),"predictive",L)]["guard"],R[(s,w,tuple(LEVELS),"predictive",L)]["pump_rel"]))
            rows.append(row((s,w,tuple(LEVELS),"predictive",bestL),f"WHOLE SYSTEM ENCLOSED (all levels, one controller, {bestL} s look-ahead)",0,encl=True))
            base=rows[1]
            for r in rows:
                r["d_cooling_pct_IT"]=round(r["cooling_pct_IT"]+r["actuators_pct_IT"]-base["cooling_pct_IT"],3)
                r["d_total_power_pct"]=round(r["d_cooling_pct_IT"]/(1+base["cooling_pct_IT"]/100),3)
                r["d_margin_pts"]=round(100*(r["margin"]-base["margin"]),2)
                r["perf_headroom_pct_if_thermal_bound"]=round(100*((1-r["margin"])/(1-base["margin"])-1),2)   # TB/s ~ allowed tower power (second method checks this)
                r["d_T_mean_K"]=round(r["T_mean_C"]-base["T_mean_C"],2); r["d_T_peak_K"]=round(r["T_peak_C"]-base["T_peak_C"],2)
                Tb=base["T_mean_C"]+273.15; Tn=r["T_mean_C"]+273.15
                r["wearout_life_x"]=round(math.exp(A["Ea"]/A["kB"]*(1/Tn-1/Tb)),3)
                r["cycling_life_x"]=round((base["swing_K"]/max(r["swing_K"],1e-6))**A["cm_exp"],3)
                r["valve_failures_per_rack_yr"]=[round(r["valve_points"]*8760/m,3) for m in A["mtbf_valve_h"][::-1]]
                kWh=-r["d_total_power_pct"]/100*sd["rack_kW"]*8760; r["energy_usd_per_rack_yr"]=round(kWh*A["usd_kWh"])
                r["payback_yr"]=[round(c/max(1e-9,r["energy_usd_per_rack_yr"]),1) if r["energy_usd_per_rack_yr"]>0 else None for c in r["cost_usd"]]
                del r["_r"]
            res[f"{s}|{w}"]=dict(current_guard_K=round(g0,2),static_margin=round(static,3),rows=rows)
    # ---- SECOND METHOD (no time dynamics): zoning saving from activity statistics only, and first-order overshoot formula
    sm={}
    for s,sd in SYS.items():
        for w in WORK:
            act=trace(sd,WORK[w],np.random.default_rng(A["seed"])); p=A["idle"]+(1-A["idle"])*act
            nd=need_flow(p.reshape(-1),0.0,A["split"]).reshape(p.shape)
            def pumpstat(valved):
                F=np.array([allocate(nd[:,k],sd,valved) for k in range(0,p.shape[1],10)])
                return float(np.mean(F.mean(1)*F.max(1)**2))*(1+A["valve_dp"]*len(valved))
            b=pumpstat(()); sm[f"{s}|{w}"]={"+".join(c) or "none":round(100*sd["share"]*(pumpstat(c)/b-1),3) for c in [("package",),("rack",),tuple(LEVELS)]}
    # first-order overshoot for a full-load step: the convective+fluid part rises before the flow catches up
    conv=A["DT_budget"]*(A["split"]["conv"]+A["split"]["fluid"])*(1-A["idle"])
    sm["step_overshoot_K_first_order"]={k:round(conv*tl/(tl+A["tau_pkg"]["liquid"])*0.5,2) for k,tl in (("pump only (2 s)",2.0),("package valve (0.2 s)",0.2),("reactive (sensor 1 s + pkg 1 s + pump 2 s)",4.0))}
    json.dump(dict(assumptions=A,systems=SYS,workloads=WORK,cost_usd_per_point=COST,enclosure_usd=ENCL,results=res,second_method=sm),open(os.path.join(OUT,"vent_sim.json"),"w"),indent=1,default=str)
    for k,v in res.items():
        print("\n==",k,"guard_cur",v["current_guard_K"],"static",v["static_margin"])
        for r in v["rows"]: print(f'  {r["label"][:60]:60s} guard {r["guard_K"]:6.2f} margin {r["margin"]:.3f} cool% {r["cooling_pct_IT"]:.3f} dTot% {r["d_total_power_pct"]:+.3f} perf% {r["perf_headroom_pct_if_thermal_bound"]:+.2f} Tm {r["T_mean_C"]} swing {r["swing_K"]} $ {r["cost_usd"]}')
    print(json.dumps(sm,indent=0))
