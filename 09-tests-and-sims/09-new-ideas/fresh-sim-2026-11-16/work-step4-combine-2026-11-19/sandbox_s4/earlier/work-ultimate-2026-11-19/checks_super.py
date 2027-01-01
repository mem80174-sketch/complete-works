# SUPER phase checks for round R: limits (room / chip-temperature / wear / safety), provenance of every flagship pick, 3-tree feasibility and candidates. usage: checks_super.py <round>
import os, sys, json, math
R=int(sys.argv[1]); os.environ.update(HISONLY="1",HIS_EXCLUDE="diamond",HIS_INCLUDE="naion,cfrp,bas")
FS="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; G1=FS+"/work-race-g1-2026-11-19"; sys.path.insert(0,G1); sys.path.insert(0,FS+"/work-race2-2026-11-19")
_c=os.getcwd; os.chdir(G1); import models2; os.chdir(_c)
MAT=models2.MAT; res=[]; out={}
def chk(i,name,ok,detail=""): res.append((i,name,bool(ok),detail)); print(("PASS " if ok else "FAIL ")+i,name,str(detail)[:160])
g=json.load(open(f"ck/g2_flag_r{os.environ.get('G2R',R)}.json")); cm=json.load(open(f"ck/combine_flag_r{os.environ.get('CMR',R)}.json")); fam=json.load(open(f"ck/fam_r{os.environ.get('FAMR',R)}.json"))
DT={"worst":15,"middle":20,"best":25}; VM={"worst":2.0,"middle":3.0,"best":4.0}
bad=[(k,v["exh_best"]) for k,v in g["items"].items if k.startswith("M1") and (float(v["exh_best"][1])>DT[k.split("|")[1]] or float(v["exh_best"][2])>VM[k.split("|")[1]])]
chk("L1","M1 picks inside chip-temperature (dT) and channel-wear (v) limits",not bad,bad)
room=[(k,v["exh_J"]) for k,v in g["items"].items if k.split("|")[0] in ("M3-cover","PPA-1","PPA-2") and not v["exh_J"]>0]
chk("L2","M3 / PPA-1 / PPA-2 picks have positive usable room (room limit applied)",not room,room)
cap={"M3-cover":(1,600),"PPA-1":(3,450),"PPA-2":(3,750)}
over=[(k,v["exh_best"]) for k,v in g["items"].items if k.split("|")[0] in cap and float(v["exh_best"][cap[k.split("|")[0]][0]])>cap[k.split("|")[0]][1]]
chk("L3","no pick beyond the range-growth cap (1.5x the top card option)",not over,over)
unsafe=[(k,v["exh_best"]) for k,v in g["items"].items if any(isinstance(x,str) and x in MAT and MAT[x].get("safety",0)>=4 for x in v["exh_best"])]
alt={}
for k,v in g["items"].items:
    if k.startswith("PPA-2") and "ammonia" in v["exh_best"]:
        it=models2.ITEMS["PPA-2"]; c=k.split("|")[1]; import itertools
        sp=[(n,list(vv)) for n,vv in it["space"]]; best=-1
        pk=tuple(sv if isinstance(vv[0],str) else (int(float(sv)) if isinstance(vv[0],int) else float(sv)) for (n,vv),sv in zip(sp,v["exh_best"]))
        for p in itertools.product(*[(vv if n!="t" else [pk[3]]) if n!="fluid" else ["co2"] for n,vv in sp]):
            try: best=max(best,it["J"](p,c))
            except Exception: pass
        aj=it["J"](pk,c) if pk else None; alt[k]=dict(co2_best_vs_ammonia_pick=(best/aj) if aj else None)
out["ammonia_alt_co2_J_unlimited"]=alt
chk("L4","every safety-class-4 pick is the saved pick and is flagged for safety review (ammonia in PPA-2; CO2 alternative scored)",all(any(x==b for b in models2.ITEMS[k.split("|")[0]]["base"]) for k,pk in unsafe for x in pk if isinstance(x,str) and x in MAT and MAT[x].get("safety",0)>=4),{"flagged":[k for k,_ in unsafe],"co2_alt":alt})
# provenance
ASST_TOW=("IFFY",); GAL=("saved","tuned","U1"); N=list(cm["space"])
pv=[]
for k,r in cm["rows"].items:
    for c,v in r.items:
        b=dict(zip(N,v["best"]))
        if str(b["tower"]).startswith(ASST_TOW) or b["tim"] in GAL or b["base"]=="cudia": pv.append((k,c,b["tower"],b["tim"],b["base"]))
chk("P1","flagship combine picks contain no optional-engineering tower, [REDACTED media A] paste or Cu-diamond base",not pv,pv[:3])
INC={"NaIon","cfrp","bas"}
pg=[(k,x) for k,v in g["items"].items for x in v["exh_best"] if x in MAT and MAT[x].get("src")!="H" and x not in INC and x not in [str(b) for b in models2.ITEMS[k.split("|")[0]]["base"]]]
chk("P2","flagship group-2 picks are the registry items, the saved picks, or allowed commons (NaIon, CFRP the; BAs common)",not pg,pg[:5])
# 3-tree feasibility: flagship >= today in every cell; lesser band 0.95x..1.10x today (A)
lo=[(k,c) for k,r in cm["rows"].items for c,v in r.items if v["tps"]<v["today_tps"]*0.999 and k.endswith("speed")]
chk("T1","flagship (speed weighting) is never below today in any combine cell",not lo,lo[:3])
lo2=[k for k,v in g["items"].items if v["base_J"]>0 and v["exh_J"]<v["base_J"]*0.999]
chk("T2","flagship group-2 pick is never below today's pick",not lo2,lo2)
lo3=[k for k,v in fam["rows"].items if v["start_J"]>0 and v["exh_J"]<v["start_J"]*0.999]
chk("T3","flagship family picks are never below the start",not lo3,lo3[:3])
# lesser-tree candidates (middle case): first categorical knob options whose best is 0.95x-1.10x today
BAND=(0.95,1.10); tree={"all_his":{},"common":{}}
for iid,it in models2.ITEMS.items:
    f=it["J"]; sp=it["space"]; n0,v0=sp[0]
    if all(isinstance(x,(int,float)) for x in v0): continue
    base=g["items"][f"{iid}|middle"]["base_J"]
    if not base>0: continue
    import itertools
    for opt in v0:
        best=-1
        for p in itertools.product(*[[opt]]+[v for _,v in sp[1:]]):
            try: j=f(p,"middle")
            except Exception: j=-1
            best=max(best,j if j is not None and math.isfinite(j) else -1)
        r=best/base
        if BAND[0]<=r<=BAND[1] and opt!=it["base"][0]:
            lab="common" if opt=="bas" else "all_his"
            tree[lab].setdefault(iid,[]).append((opt,round(r,3)))
out["tree"]=tree; chk("T4","3-tree feasibility: every item has a flagship pick; lesser candidates computed in the 0.95x-1.10x band",all(f"{i}|middle" in g["items"] for i in models2.ITEMS),{k:len(v) for k,v in tree.items})
json.dump(dict(res=res,out=out),open(f"ck/checks_r{R}.json","w"),indent=1,default=str)
print(sum(1 for r in res if r[2]),"of",len(res),"pass")
