# LOOP2 phase (): same combine + all registered sims plugged in (S1, DH, DP, DHP) + F1 Cu-diamond base allowed in the flagship (mode f1). usage: ultra_loop2.py <round> <f1|sealed2>
# SUPER phase ultra combine: AI stack + materials/cooling towers + message path + quantum (qubit, qp, ql) + every card option (W1 W2 W3 L1 Q1; P1 via base).
# FIX (round 1): the package bandwidth headroom from a better tower may raise the delivered memory multiple only up to the tier cap (m=1 tier stays iso-bandwidth).
# flag = the + COMMON only (no [REDACTED media A] pastes saved/tuned/U1, no Cu-diamond base, no optional-engineering towers). sealed = everything (private).
# Lane A multi-start + exhaustive over tower x msg x ql x mem x m x base x tim, then Lane A polish from the exhaustive best and repeat until stable. usage: ultra_combine.py <round> <flag|sealed>
import os, sys, json, itertools, random, time
R=int(sys.argv[1]); MODE=sys.argv[2]
os.environ["FM_MODE"]="the"; os.environ["OMP_NUM_THREADS"]="1"
FS="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; FIN=FS+"/work-final-2026-11-19"; CMB=FS+"/work-combine-2026-11-19"; C2=FS+"/work-check2-2026-11-19"
sys.path.insert(0,FIN); sys.path.insert(0,CMB); sys.path.insert(0,FS+"/work-race-g1-2026-11-19")
import fm as M
from lane_util import lane_A
from multiprocessing import Pool
g=M.evaluate.__globals__; HIS0=g["the"]; PC=g["PUBCASE"]; ALPHA0={c:PC[c]["alpha"] for c in M.CASES}
PV=json.load(open(C2+"/ck/pkg_variants.json")); VAR=list(PV["prov"]); CK=("worst","mid","best")
HISV=["T0 saved (25 um, oxide bond, liquid metal top)","T1 the parts at 25 um (AlN+Cu film, TS-M01 top)"]
COMV=[v for v in VAR if v.startswith(("W1","W2","W3"))]; IFV=[v for v in VAR if v.startswith("IFFY")]
TOW=HISV+COMV+(IFV if MODE in ("sealed","sealed2") else []); MSG=["A","B","C","D"]
GAL=("saved","tuned","U1")
TIMS=[t for t in M.TIMS if MODE in ("sealed","sealed2") or t not in GAL]
ST=json.load(open("state.json")); MADD=ST.get("cmb_m_add",[])
ADDK=ST.get("cmb_add",{})
def ratios:
    Rt={}
    for v in VAR:
        for t in ("Gen-1|today","Gen-1|near","Gen-1|ceiling","Gen-2|near","Gen-2|ceiling"):
            for c in CK:
                a=PV["pkg"].get(f"{t}|{v}|{c}"); b=PV["pkg"].get(f"{t}|{HISV[0]}|{c}")
                for L in "CMP":
                    if a and b and a.get(L) and b.get(L): Rt[(v,t,L,c)]=(a[L]["TBs"]/b[L]["TBs"],(a[L]["TBs"]/a[L]["wall_kW"])/(b[L]["TBs"]/b[L]["wall_kW"]))
                    else: Rt[(v,t,L,c)]=(1.0,1.0) if v==HISV[0] else (0.0,0.0)
    return Rt
RAT=ratios; HISD={}
for v in VAR:
    om=dict(HIS0["om"])
    for (t,L,tune,c),val in HIS0["om"].items: r=RAT[(v,t,L,c)]; om[(t,L,tune,c)]=(val[0]*r[1],val[1]*r[0],val[2])
    HISD[v]=dict(HIS0,om=om)
H={"worst":0.3,"mid":0.4,"best":0.5}; CUT_B={"worst":0.3,"mid":0.5,"best":0.6}; CUT_C={"worst":0.2,"mid":0.35,"best":0.5}; MSG_KW={"A":0,"B":0.3,"C":0.5,"D":0.8}
def amult(m,c):
    x=1.0
    if m in ("B","D"): x-=H[c]*CUT_B[c]
    if m in ("C","D"): x-=(1-H[c])*CUT_C[c]
    return x
R0={"worst":0.10,"mid":0.05,"best":0.02}
def risk(cfg,c): return R0[c]*(0.5 if cfg["ql"]&1 else 1.0)*(0.9 if cfg["ql"]&2 else 1.0)
SP=[]
for n,v in M.SPACE:
    if n=="tim": v=TIMS
    if n=="base" and MODE not in ("sealed","sealed2","f1"): v=[x for x in v if x!="cudia"]
    if n=="m": v=sorted(set(list(v)+MADD))
    if n in ADDK: v=sorted(set(list(v)+ADDK[n]))   # FINAL phase: extra grid values (the freezer offset fz midpoints and 25-40 K, to test saturation)
    SP.append((n,list(v)))
SP+=[("tower",TOW),("msg",MSG)]; NAMES=[n for n,_ in SP]; IDX={n:i for i,n in enumerate(NAMES)}
def ev(p,wl,c,mmax):
    cfg=dict(zip(NAMES,p)); tw=cfg.pop("tower"); ms=cfg.pop("msg")
    if cfg["m"]>mmax: return None
    g["the"]=(_hdo(tw) if OPTON[0] else HISD[tw]); PC[c]["alpha"]=ALPHA0[c]*amult(ms,c)
    try:
        if cfg["mem"]!="HBM":
            t,L=cfg["mem"].split("/"); rb=RAT[(tw,t,L,c)][0]
            if rb<=0: return None
            if rb!=1.0: cfg=dict(cfg,m=min(cfg["m"]*rb,float(mmax)))     # FIX: tier cap on the delivered multiple
        r=M.evaluate(cfg,wl,c)
    finally: g["the"]=HIS0; PC[c]["alpha"]=ALPHA0[c]
    r["P"]+=MSG_KW[ms]; r["risk"]=risk(cfg,c); return r
def obj(r,o,base):
    if r is None: return -1.0
    if o=="speed": return r["J"]
    if o=="energy": return r["J"]/r["P"]
    rr=base["risk"]/r["risk"]
    if o=="equal": return (r["J"]/base["J"]*rr)**0.5
    return rr*1e3+r["J"]/base["J"]
TIERS={"iso-bandwidth (m=1)":1,"m up to 2":2,"m up to 8 (free)":8}; OBJS=("speed","energy","equal","security-first")
BASEP=tuple({**M.BASE,"tower":HISV[0],"msg":"A"}[n] for n in NAMES)
SAVED=json.load(open(FIN+"/ck/fm_his.json"))["rows"]
PREV={k:{c:v["best"] for c,v in r.items} for k,r in json.load(open(f"ck/combine_{MODE}_r{R-1}.json"))["rows"].items} if os.path.exists(f"ck/combine_{MODE}_r{R-1}.json") else {}
import vsms_plugin as _P1, v2_plugin as _P2        # LOOP2: every registered sim with a combine hook (SIM-REGISTRY.md): tower S1, paths DH, DP, DHP
CK=("worst","mid","best"); _me=sys.modules[__name__]
if os.environ.get("NO_PLUG")!="1":
    _P1.attach(_me,with_flat=False); _P2.attach2(_me,with_flat=False)

import s4_apply as S4                      # STEP 4: the security concept (separate isolated resources with backups) as an inner option per config (R0..R7); picks the best option per objective
_ev_inner=ev
def ev_s4(p,wl,c,mmax):
    r=_ev_inner(p,wl,c,mmax)
    if r is None: return r
    r=dict(r); cfg=dict(zip(NAMES,p)); r["feat"]=cfg; r["case"]=c
    if cfg["mem"]!="HBM":
        OPTON[0]=True
        try: r["alt"]=_ev_inner(p,wl,c,mmax)
        finally: OPTON[0]=False
    return r
ev=ev_s4

# ================= STEP 4b: add-ons as search knobs =================
sys.path.insert(0,os.path.abspath(".."))
import s4_stack_opt as SO, copy
OPTON=[False]
DN="AI-stack combine flagship"; KN=SO.KN; KI={n:i for i,n in enumerate(KN)}
GROUPS={"prism":["optical_data","pulsed_data","pulsed_laser_magnet"],"mats":["radiative_control","heat_store"],"h2p":["heat_conversion","heat_driven_cooling","hydrogen_store"],
        "chan":["coated_channels","thermosiphon","conduit_fluid","pulsed_flow"],"aux":["ultrasound","ion_wind","pulsed_power","staged_levels"]}
# optical_data is carried by the MODEL (memory energy per bit) when the memory is optical; calibrate the multiplier so the rack power falls by the flow-model optical saving on a reference optical config
def _calib:
    ref=None
    for k,v in json.load(open("ck/combine_f1_r11.json"))["rows"].items:
        b=v["mid"]["best"]
        if b[0]!="HBM": ref=dict(zip(NAMES,b)); break
    mult={}
    for c in M.CASES:
        sv=SO.SV[(DN,c)]; s_opt=sv["base"]["optical_data"]
        cfg=dict(ref); tw=cfg.pop("tower"); cfg.pop("msg")
        g["the"]=HISD[tw]; P0=M.evaluate(cfg,"decode-70B-b256-8k",c)["P"]
        lo,hi=1.0,40.0
        for _ in range(40):
            md=(lo+hi)/2; om=dict(HISD[tw]["om"])
            for (t_,L_,tu,cc),val in HISD[tw]["om"].items:
                if cc==c: om[(t_,L_,tu,cc)]=(val[0]*md,)+tuple(val[1:])
            g["the"]=dict(HISD[tw],om=om); P1=M.evaluate(cfg,"decode-70B-b256-8k",c)["P"]
            if P1/P0>1-s_opt: lo=md
            else: hi=md
        mult[c]=(lo+hi)/2
    g["the"]=HIS0; return mult
OPTM=_calib
HISDO={}
def _hdo(tw):
    v=HISDO.get(tw)
    if v is None:
        om=dict(HISD[tw]["om"])
        for (t_,L_,tu,cc),val in HISD[tw]["om"].items: om[(t_,L_,tu,cc)]=(val[0]*OPTM[cc],)+tuple(val[1:])
        v=HISDO[tw]=dict(HISD[tw],om=om)
    return v
_AF={}
def addon_best(c,fz,memopt,prism):
    """best subset of the 13 non-optical add-ons (prism group members pulsed_data / pulsed_laser_magnet only when prism on); multiplier on outside energy relative to flow only. optical_data is in the model (memopt+prism)."""
    key=(c,fz,memopt,prism); v=_AF.get(key)
    if v is not None: return v
    sv=copy.deepcopy(SO.SV[(DN,c)]); sv["base"]["optical_data"]=0.0
    sh=max(0.0,1.0-fz/30.0)                                                  # colder coolant (freezer offset) leaves less temperature lift to recover
    sv["base"]["heat_conversion"]*=sh; sv["base"]["heat_driven_cooling"]*=sh
    avail=[n for n in KN if n!="optical_data" and (prism or n not in GROUPS["prism"])]
    best=(2.0,None)
    import itertools as it
    for mask in range(1<<len(avail)):
        on=[False]*len(KN)
        for j,n in enumerate(avail):
            if mask>>j&1: on[KI[n]]=True
        f=SO.factor(sv,on)
        if f<best[0]-1e-12: best=(f,[n for j,n in enumerate(avail) if mask>>j&1])
    v=_AF[key]=best; return v
_CH=[None]
SENV=os.environ.get("S4_SEC","on")
_PC={}; _AC={}
_FK=("m","mem","fz","xchip","brains","core","qubit","qp","ql","pyk","msg")
def _pscale(f):
    k=tuple(f.get(x,0) for x in _FK); v=_PC.get(k)
    if v is None: v=_PC[k]=(S4.pscale_ai(f),k)
    return v
def _av(pk,n,c):
    key=(pk[1],n,c); v=_AC.get(key)
    if v is None: v=_AC[key]=S4.avail(pk[0],n,c)
    return v
def _sec_vals(r,o,base):
    f=r["feat"]; c=r["case"]; ps=_pscale(f); best=(-1.0,None,None,None)
    memopt=f["mem"]!="HBM"; fz=f.get("fz",0)
    for prism in ((0,1) if memopt else (0,1)):
        rx=r["alt"] if (prism and memopt and r.get("alt") is not None) else r
        if rx is None: continue
        af,sub=addon_best(c,fz,int(memopt),prism)
        for n in (S4.SECN if SENV=="on" else ["R0"]):
            a,ov=_av(ps,n,c); J=rx["J"]*a; Pw=rx["P"]*(1+ov)*af
            if o=="speed": v=J
            elif o=="energy": v=J/Pw
            else:
                rr=base["risk"]/r["risk"]
                v=(J/base["J"]*rr)**0.5 if o=="equal" else rr*1e3+J/base["J"]
            if v>best[0]: best=(v,n,(a,ov),dict(prism=prism,sub=sub,af=af,rx=rx))
    _CH[0]=best[3]
    return best[:3]
def obj(r,o,base):
    if r is None: return -1.0
    return _sec_vals(r,o,base)[0]
def task(a):
    wl,tier,o=a; mmax=TIERS[tier]; out={}
    sp=[(n,[x for x in v if n!="m" or x<=mmax]) for n,v in SP]; d=dict(sp)
    for c in M.CASES:
        base=ev(BASEP,wl,c,mmax); F=lambda p,c=c: obj(ev(p,wl,c,mmax),o,base)
        sk=f"{wl}|{tier}|{'energy' if o=='energy' else 'speed'}"; sv=tuple(SAVED[sk][c]["truth"]["best"])
        svp0=tuple(dict(zip(M.NAMES,sv)).get(n,{"tower":HISV[0],"msg":"A"}.get(n,0)) for n in NAMES)     # this morning's saved best (today), as saved
        svp=tuple(x if x in d[n] else d[n][0] for n,x in zip(NAMES,svp0))
        rg=random.Random(5+R); starts=[svp,BASEP]+[tuple(rg.choice(v) for _,v in sp) for _ in range(int(os.environ.get("NRAND","10")))]; bA,jA=None,-2
        for s in starts:
            b,j,_,_,_=lane_A(sp,F,s,(("mem","m"),("tower","mem"),("msg","route"),("ql","msg"),("base","tim"),("qubit","qp")),{})
            if j>jA: bA,jA=b,j
        if R>=4:   # FIX round 4: Lane A gets the same all-pairs sweep as the lock lane (pair moves over every knob pair) from its multi-start best
            mv=True
            while mv:
                mv=False
                for i1,i2 in itertools.combinations(range(len(sp)),2):
                    for a1 in sp[i1][1]:
                        for a2 in sp[i2][1]:
                            p=list(bA); p[i1]=a1; p[i2]=a2; jj=F(tuple(p))
                            if jj>jA*(1+1e-12): bA,jA,mv=tuple(p),jj,True
        PREVB=PREV.get(f"{wl}|{tier}|{o}",{}).get(c) if R>=3 else None
        seeds=[bA]+([tuple(x if x in d[n] else d[n][0] for n,x in zip(NAMES,PREVB))] if PREVB else [])+([svp] if R>=3 else [])
        bE,jE=None,-2; it=0
        for sd in seeds:
            b,j=sd,F(sd); k=0
            while True:
                k+=1; moved=False
                for tw,ms,ql,mem,m,bs,tm in itertools.product(d["tower"],d["msg"],d["ql"],d["mem"],d["m"],d["base"],d["tim"]):
                    if mem=="HBM" and m!=1: continue
                    p=list(b); p[IDX["tower"]]=tw; p[IDX["msg"]]=ms; p[IDX["ql"]]=ql; p[IDX["mem"]]=mem; p[IDX["m"]]=m; p[IDX["base"]]=bs; p[IDX["tim"]]=tm
                    jj=F(tuple(p))
                    if jj>j*(1+1e-12): b,j,moved=tuple(p),jj,True
                if R>=3:   # FIX round 3: all-pairs sweep (every pair of knobs exhaustively) in the polish
                    for i1,i2 in itertools.combinations(range(len(sp)),2):
                        for a1 in sp[i1][1]:
                            for a2 in sp[i2][1]:
                                p=list(b); p[i1]=a1; p[i2]=a2; jj=F(tuple(p))
                                if jj>j*(1+1e-12): b,j,moved=tuple(p),jj,True
                b2,j2,_,_,_=lane_A(sp,F,b,(("mem","m"),("qubit","qp"),("omtune","route"),("fz","core")),{})
                if j2>j*(1+1e-12): b,j,moved=b2,j2,True
                if not moved or k>=6: break
            it+=k
            if j>jE: bE,jE=b,j
        rb=ev(bE,wl,c,mmax); rs=ev(svp0,wl,c,mmax) if all(x in v for x,(n,v) in zip(svp0,SP)) else ev(svp,wl,c,mmax)
        bv,bn,(ba,bo)=_sec_vals(rb,o,base); _chv=_CH[0]; rb0=rb; rb=dict(_chv["rx"],P=_chv["rx"]["P"]*_chv["af"],feat=rb["feat"],case=c); r0a,_=_av(_pscale(rb["feat"]),"R0",c); tf=dict(zip(NAMES,svp0)) if False else None
        out[c]=dict(addon_prism=_chv["prism"],addon_subset=_chv["sub"],addon_factor=_chv["af"],sec=bn,sec_avail=ba,sec_ovh=bo,r0_avail=r0a,eff_tps=rb["tps"]*ba,eff_tps_r0=rb["tps"]*r0a,eff_P=rb["P"]*(1+bo),A_J=jA,truth_J=jE,A_ok=jA>=0.995*jE,iters=it,best=list(bE),tps=rb["tps"],P=rb["P"],risk=rb["risk"],today_tps=rs["tps"],today_P=rs["P"],
                    gain_vs_today=rb["tps"]/rs["tps"]-1,ept_gain_vs_today=(rs["P"]/rs["tps"])/(rb["P"]/rb["tps"])-1,base_tps=base["tps"],x_vs_baseline=rb["tps"]/base["tps"],today_x=rs["tps"]/base["tps"],base_eff_r0=base["tps"]*_av(_pscale(base["feat"]),"R0",c)[0],today_eff_r0=rs["tps"]*_av(_pscale(rs["feat"]),"R0",c)[0])
    return "|".join(a),out
if __name__=="__main__":
    t0=time.time; jobs=[(wl,t,o) for o in OBJS for wl in M.WL for t in TIERS]
    part=f"ck/part_{MODE}_r{R}.json"; Rr=json.load(open(part)) if os.path.exists(part) else {}
    todo=[j for j in jobs if "|".join(j) not in Rr]
    print("resume: done",len(Rr),"todo",len(todo),flush=True)
    with Pool(8) as pl:
        for k,v in pl.imap_unordered(task,todo,chunksize=1):
            Rr[k]=v; json.dump(Rr,open(part+".tmp","w"),default=str); os.replace(part+".tmp",part)
            open("../PROGRESS-STEP4B.txt","a").write(f"{time.strftime('%H:%M:%S')} combine r{R} {len(Rr)}/{len(jobs)} done\n")
    json.dump(dict(round=R,mode=MODE,towers=TOW,tims=TIMS,space={n:v for n,v in SP},rows=Rr,wall=time.time-t0),open(f"ck/combine_{MODE}_r{R}.json","w"),indent=1,default=str)
    n=sum(len(r) for r in Rr.values); ok=sum(1 for r in Rr.values for x in r.values if x["A_ok"])
    dm=Rr["decode-70B-b256-8k|m up to 8 (free)|speed"]
    print(MODE,R,"cells",n,"A_ok",ok,"decode70 free",{c:round(v["x_vs_baseline"],3) for c,v in dm.items},"today",{c:round(v["today_x"],3) for c,v in dm.items},"wall %.0f"%(time.time-t0),flush=True)
