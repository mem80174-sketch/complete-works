# Improvements check 1: final combine - (1) the freezer-style cooling knob beyond its tested 20 K (25, 30 K) ; (2) sensitivity of the free tier to the memory attach-power assumption (model gap).
# Lane A (Syldrun coordinate descent, from the saved exhaustive best and from the baseline) on the extended space + exhaustive local scan (fz x tim x base x pyk x m) around the saved best. Writes ck/combine_ext.json.
import os, sys, json, itertools, time
os.environ["FM_MODE"]="the"; os.environ["OMP_NUM_THREADS"]="1"
FIN="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-final-2026-11-19"; CMB="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-combine-2026-11-19"
sys.path.insert(0,FIN); sys.path.insert(0,CMB); sys.path.insert(0,"/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19")
import fm as M
from lane_util import lane_A
from multiprocessing import Pool
SAVED=json.load(open(FIN+"/ck/fm_his.json"))["rows"]
TIERS={"iso-bandwidth (m=1)":1,"m up to 2":2,"m up to 8 (free)":8}
FZX=[0,5,10,20,25,30]
PAIRS=(("mem","omtune"),("mem","m"),("tim","fz"),("route","mem"),("base","tim"),("qp","route"),("pyk","fz"))
def space(mmax):
    out=[]
    for n,v in M.SPACE:
        v=[x for x in v if n!="m" or x<=mmax]
        if n=="fz": v=FZX
        if n=="qp": v=[0,1]
        if n in ("ql","qubit"): v=[0]
        out.append((n,v))
    return out
def task(key):
    wl,tier,obj=key.split("|"); mmax=TIERS[tier]; sp=space(mmax); res={}
    for case in M.CASES:
        f=lambda p,c=case: M.Jp(p,wl,c,obj)
        sv=SAVED[key][case]; best0=tuple(sv["truth"]["best"]); J0=sv["truth"]["J"]
        # Lane A from the saved best and from the baseline
        bA,jA=None,-1
        for s0 in (best0,tuple(M.BASE[n] for n in M.NAMES)):
            b,j,_,_,_=lane_A(sp,f,s0,PAIRS,{})
            if j>jA: bA,jA=b,j
        # exhaustive local scan around the saved best
        names=M.NAMES; idx={n:i for i,n in enumerate(names)}; dsp=dict(sp); bE,jE=best0,J0
        for fz,tim,base,pyk,m in itertools.product(dsp["fz"],dsp["tim"],dsp["base"],dsp["pyk"],dsp["m"]):
            p=list(best0); p[idx["fz"]]=fz; p[idx["tim"]]=tim; p[idx["base"]]=base; p[idx["pyk"]]=pyk; p[idx["m"]]=m if best0[idx["mem"]]!="HBM" else 1
            j=f(tuple(p))
            if j>jE: bE,jE=tuple(p),j
        top=bE if jE>=jA else bA; jt=max(jE,jA)
        ev0=M.evaluate(M.cfg_of(best0),wl,case); ev1=M.evaluate(M.cfg_of(top),wl,case)
        res[case]=dict(J_saved=J0,J_ext=jt,gain=jt/J0-1,A_J=jA,local_exh_J=jE,best=list(top),saved_best=list(best0),fz_saved=best0[idx["fz"]],fz_new=top[idx["fz"]],
                       P_saved=ev0["P"],P_new=ev1["P"],Tj_saved=ev0["Tj"],Tj_new=ev1["Tj"],f_saved=ev0["f"],f_new=ev1["f"],tps_saved=ev0["tps"],tps_new=ev1["tps"])
    return key,res
def attach(key):
    wl,tier,obj=key.split("|"); g=M.evaluate.__globals__; a0=g["ATTACH"]; out={}
    for case in M.CASES:
        p=tuple(SAVED[key][case]["truth"]["best"]); r={}
        for mult in (0.0,0.5,1.0,2.0):
            g["ATTACH"]=a0*mult; e=M.evaluate(M.cfg_of(p),wl,case); r[str(mult)]=dict(tps=e["tps"],f=e["f"],P=e["P"])
        g["ATTACH"]=a0; out[case]=r
    return key,out
if __name__=="__main__":
    t0=time.time; keys=list(SAVED)
    with Pool(7) as pl: R=dict(pl.map(task,keys,chunksize=1))
    AT=dict(attach(k) for k in keys if "free" in k and "speed" in k)
    json.dump(dict(rows=R,attach=AT,wall=time.time-t0),open("ck/combine_ext.json","w"),indent=1,default=str)
    g=[c["gain"] for r in R.values for c in r.values]
    print("cells",len(g),"max gain %.4f"%max(g),"cells >0.5%%: %d"%sum(1 for x in g if x>0.005),"wall %.0f"%(time.time-t0))
    for k,r in R.items:
        for c,x in r.items:
            if x["gain"]>0.001: print(k,c,"gain %.2f%%"%(100*x["gain"]),"fz",x["fz_saved"],"->",x["fz_new"],"Tj %.1f->%.1f P %.1f->%.1f f %.3f->%.3f"%(x["Tj_saved"],x["Tj_new"],x["P_saved"],x["P_new"],x["f_saved"],x["f_new"]))
    for k,r in AT.items: print(k,{c:{m:round(v["tps"]/r[c]["1.0"]["tps"],3) for m,v in x.items} for c,x in r.items})
