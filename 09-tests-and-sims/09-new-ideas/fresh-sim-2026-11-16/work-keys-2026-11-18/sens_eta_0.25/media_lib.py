# -*- coding: utf-8 -*-
"""Media model functions (PHASE B). All inputs come from c_media.py (frozen content). Every model constant that is an assumption is tagged (A)."""
import math, random
import c_media as C
MAT=C.MATS; SIG=5.670374419e-8
def hs(k1,k2,phi2):
    """Hashin-Shtrikman: matrix k1, spherical inclusions k2 (upper bound if k1 is the larger, lower bound if the smaller)"""
    return k1+phi2/(1/(k2-k1)+(1-phi2)/(3*k1)) if abs(k2-k1)>1e-12 else k1
def mix_k(km,kf,phi,shape,d_um,Rk=C.RK):
    """Lewis-Nielsen conductivity of filler (shape A, phi_max) in matrix, with Hasselman-Johnson style Kapitza loss on the filler (A: d is the characteristic size for every shape).
    FIX F7: Lewis-Nielsen diverges near phi_max, so the value is clamped to physical bounds: Hashin-Shtrikman for spheres, Wiener (series, parallel) for flakes and fibres."""
    s=C.SHAPES[shape]; A,pm=s["A"],s["phim"]
    if phi>=0.97*pm: return None
    kfe=kf/(1+2*Rk*kf/(d_um*1e-6)); B=(kfe/km-1)/(kfe/km+A); psi=1+phi*(1-pm)/pm**2
    den=1-B*psi*phi
    if den<=0.02: return None
    k=km*(1+A*B*phi)/den
    if shape in("sphere","bimodal sphere"):
        lo_,hi_=(hs(km,kfe,phi),hs(kfe,km,1-phi)) if kfe>=km else (hs(kfe,km,1-phi),hs(km,kfe,phi))
    else:
        lo_,hi_=wiener(km,kfe,phi)
    return min(max(k,lo_),hi_)
def wiener(km,kf,phi): return (1/((1-phi)/km+phi/kf), (1-phi)*km+phi*kf)     # series (lower), parallel (upper)
def hs_upper(km,kf,phi):
    return hs(kf,km,1-phi) if kf>=km else hs(km,kf,phi)
ETA={"sphere":2.5,"bimodal sphere":2.5,"flake":5.0,"fibre":8.0}      # intrinsic viscosity (A)
def eta_rel(phi,shape):
    pm=C.SHAPES[shape]["phim"]
    return (1-phi/pm)**(-ETA[shape]*pm) if phi<pm else float("inf")
def blt_um(d,phi,shape,pure=None):
    pm=C.SHAPES[shape]["phim"]; return max(C.BLT_FACTOR*d,C.BLT_MIN_um)*(1+2*(phi/pm)**6)
CAL=None   # in-service calibration offset, set so the model liquid-metal TIM equals the saved assumption (4 mm2K/W)
def r_tim(k,blt,rc=None): return blt*1e-6/k*1e6+2*(C.RC_PER_INTERFACE_mm2KW if rc is None else rc)
def supply_score(s): return {"US":1.0,"global":0.9,"allies":0.7,"lab":0.2}.get(s,0.5)
def comp_attr(ids):
    ms=[MAT[i] for i in ids]
    return dict(cost=None,supply=min(ms,key=lambda m:supply_score(m["supply"]))["supply"],safety=max(m["safety"] for m in ms),vac=min(m["vac"] for m in ms),
        Tlo=max(m["Tlo"] for m in ms),Thi=min(m["Thi"] for m in ms),diel="Y" if all(m["diel"]=="Y" for m in ms) else ("N" if any(m["diel"]=="N" for m in ms) else "P"))
FSHAPES={"al2o3":["sphere","bimodal sphere"],"zno":["sphere","bimodal sphere"],"mgo":["sphere","bimodal sphere"],"aln":["sphere","bimodal sphere"],"bn":["flake","sphere"],"sic":["sphere","bimodal sphere"],
 "diampow":["sphere","bimodal sphere"],"graphite":["flake"],"gnp":["flake"],"cnt":["fibre"],"cu":["sphere","bimodal sphere","flake"],"ag":["sphere","bimodal sphere","flake"],"al":["sphere","bimodal sphere","flake"],
 "silica":["sphere"],"caco3":["sphere"],"kaolin":["flake"],"basaltdust":["sphere"],"carbonblack":["sphere"],"biochar":["sphere"],"cnf":["fibre"],"ironpow":["sphere"],"pcmcapsule":["sphere"],"pumice":["sphere"],"hydroxy":["sphere"]}
def maturity(matrix,filler):
    if filler in C.CEILING_ONLY: return "ceiling"
    if filler in C.NEAR_ONLY: return "near"
    if filler in C.TODAY_OK and matrix in C.TODAY_MATRIX: return "today"
    return "near"
def formulations():
    """full sweep: matrix x filler x shape x diameter x fraction -> list of dicts (only physically allowed: matrix solid/liquid at use)"""
    out=[]
    for mx in C.MATRICES:
        m=MAT[mx]
        for fl in C.FILLERS:
            f=MAT[fl]
            for sh in FSHAPES[fl]:
                for d in C.DIAMETERS_um:
                    for phi in C.FRACTIONS:
                        k=mix_k(m["k"],f["k"],phi,sh,d)
                        if k is None: continue
                        er=eta_rel(phi,sh)
                        rho=(1-phi)*m["rho"]+phi*f["rho"]; cp=((1-phi)*m["rho"]*m["cp"]+phi*f["rho"]*f["cp"])/rho
                        cost=((1-phi)*m["rho"]*m["cost"]+phi*f["rho"]*f["cost"])/rho
                        out.append(dict(matrix=mx,filler=fl,shape=sh,d_um=d,phi=phi,k=k,eta_rel=er,rho=rho,cp=cp,cost=cost,mat=maturity(mx,fl)))
    return out
def tim_rows(F):
    rows=[]
    for x in F:
        if x["matrix"] not in ("silicone","epoxy","mineraloil","pao","siloil","soyester","beeswax","soywax","tallow","paraffin","peg","[REDACTED media A]"): continue
        if x["eta_rel"]>C.PASTE_ETA_REL_MAX: continue
        if x["matrix"]=="[REDACTED media A]" and x["filler"] in ("cu","ag","al","zno"): continue     # Ga alloys attack or alloy with Cu, Ag, Al (and reduce ZnO)
        b=blt_um(x["d_um"],x["phi"],x["shape"]); R=r_tim(x["k"],b)
        a=comp_attr([x["matrix"],x["filler"]])
        rows.append(dict(x,blt=b,R=R,Thi=a["Thi"],Tlo=a["Tlo"],safety=a["safety"],supply=a["supply"],vac=a["vac"],diel=a["diel"]))
    return rows
# ---------- microchannel water-anchored model
def chan(fluid,geo,dp_kPa,kind):
    g=C.GEO[geo]; w,H,t,L,Nu=g["w"],g["H"],g["t"],g["L"],g["Nu"]; p=w+t; Dh=2*w*H/(w+H); ksi=C.GEO["k_si"]
    k,cp,rho,mu=fluid["k"],fluid["cp"]*1e3,fluid["rho"]*1e3,fluid["mu"]*1e-3
    fRe=82 if geo=="top" else 70
    v=2*Dh**2*dp_kPa*1e3/(fRe*mu*L); Re=rho*v*Dh/mu
    if Re>2000: v=2000*mu/(rho*Dh); Re=2000
    h=Nu*k/Dh; eta=1.0
    for _ in range(5):
        m=math.sqrt(2*h/(ksi*t)); mh=m*H; eta=math.tanh(mh)/mh if mh>1e-9 else 1.0
    area=(w+2*eta*H)/p; Rconv=1/(h*area)*1e6
    ueq=v*w*H/(p*L); Rf=1/(2*rho*cp*ueq)*1e6
    Q=(C.CAVITIES_PER_TOWER if geo=="cavity" else 1)*v*w*H*(11e-3/p)      # m3/s per tower
    Pump=dp_kPa*1e3*Q
    return dict(raw=Rconv+Rf,Rconv=Rconv,Rf=Rf,v=v,Re=Re,pump_W=Pump,eta=eta)
def fluid_prop(i): m=MAT[i]; return dict(k=m["k"],cp=m["cp"],rho=m["rho"],mu=m.get("mu",1.0))
def nanofluid(base,filler,phi,d_um=0.03):
    b=MAT[base]; f=MAT[filler]
    k=mix_k(b["k"],f["k"],phi,"sphere",d_um); mu=b["mu"]*eta_rel(phi,"sphere")
    rho=(1-phi)*b["rho"]+phi*f["rho"]; cp=((1-phi)*b["rho"]*b["cp"]+phi*f["rho"]*f["cp"])/rho
    return dict(k=k,cp=cp,rho=rho,mu=mu)
def slurry(base,phi,dT=10.0):
    b=MAT[base]; p=MAT["pcmcapsule"]
    mu=b["mu"]*eta_rel(phi,"sphere"); rho=(1-phi)*b["rho"]+phi*p["rho"]
    vol=((1-phi)*b["rho"]*b["cp"]+phi*p["rho"]*p["cp"]+phi*p["rho"]*p["Lh"]/dT)         # J/cm3K (effective during melt window)
    k=mix_k(b["k"],p["k"],phi,"sphere",5.0)
    return dict(k=k,cp=vol/rho,rho=rho,mu=mu)
def fluid_Rs(F,name,two=False):
    """returns best (over pump-capped dp) Rtop_mm2KW and Rcav_mm2KW for a fluid dict F; water anchor ratio"""
    out={}
    for geo in ("top","cavity"):
        best=None
        for dp in C.DP_SWEEP_kPa:
            c=chan(F,geo,dp,geo)
            if geo=="cavity" and c["pump_W"]>C.PUMP_CAP_W_PER_TOWER: continue
            if geo=="top" and c["pump_W"]>C.PUMP_CAP_W_PER_TOWER: continue
            if best is None or c["raw"]<best[0]["raw"]: best=(c,dp)
        out[geo]=best
    return out
_WATER=None
def water_anchor():
    global _WATER
    if _WATER is None:
        _cap=C.PUMP_CAP_W_PER_TOWER; C.PUMP_CAP_W_PER_TOWER=10.0     # keep the water anchor fixed at the base cap (sensitivity run)
        w=fluid_Rs(fluid_prop("water"),"water"); _WATER={g:w[g][0]["raw"] for g in w}; C.PUMP_CAP_W_PER_TOWER=_cap
    return _WATER
def anchored(F):
    r=fluid_Rs(F,"x"); a=water_anchor(); o={}
    for g in ("top","cavity"):
        if r[g] is None: o[g]=None; continue
        o[g]=dict(R=C.GEO[g]["anchor_mm2KW"]*r[g][0]["raw"]/a[g],dp=r[g][1],pump=r[g][0]["pump_W"],Re=r[g][0]["Re"],Rf=r[g][0]["Rf"],Rconv=r[g][0]["Rconv"])
    return o
def twophase(i,band):
    h=C.TWOPH_H[i][band]
    return dict(top=dict(R=max(3.5,C.GEO["top"]["anchor_mm2KW"]*77e3/h),dp=None,pump=0.3),cavity=dict(R=1e6/h,dp=None,pump=0.3))
# ---------- scoring
def norm_log(x,lo,hi):
    x=max(min(x,hi),lo); return (math.log10(x)-math.log10(lo))/(math.log10(hi)-math.log10(lo))
def mc_rank(items,wts,n=1000,seed=77):
    """items: list of dict with dims perf,range,cost,supply,safety,space,climate in 0..1. returns base ranking + top1 frequency + mean rank under Dirichlet weight noise"""
    dims=list(wts); rng=random.Random(seed)
    def score(w,it): return sum(w[d]*it[d] for d in dims)
    base=sorted(range(len(items)),key=lambda i:-score(wts,items[i]))
    top=[0]*len(items); rk=[0.0]*len(items)
    for _ in range(n):
        g=[rng.gammavariate(max(wts[d],0.002)*40,1) for d in dims]; s=sum(g); w={d:g[j]/s for j,d in enumerate(dims)}
        order=sorted(range(len(items)),key=lambda i:-score(w,items[i]))
        top[order[0]]+=1
        for r,i in enumerate(order): rk[i]+=r+1
    return base,[t/n for t in top],[r/n for r in rk]
def dims_for(a,perf,Treq=(-40,110)):
    lo,hi=Treq; cov=max(0,min(a["Thi"],hi)-max(a["Tlo"],lo))/(hi-lo)
    cl=max(0,min(a["Thi"],60)-max(a["Tlo"],-40))/100
    return dict(perf=perf,range=cov,cost=1-norm_log(max(a["cost"],0.01),0.01,20000),supply=supply_score(a["supply"]),safety=(5-a["safety"])/4,space=a["vac"]/2,climate=cl)
