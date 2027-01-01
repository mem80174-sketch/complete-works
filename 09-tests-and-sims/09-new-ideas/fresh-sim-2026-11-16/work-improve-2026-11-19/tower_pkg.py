# Improvements check 1: tower and package combos of the/derived heat parts not yet tried together (wrap thickness x bond film x top paste).
# Reads saved models read-only; writes ck/tower_pkg.json only.
import sys, json, math, time
sys.path.insert(0,"/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-redo-2026-11-18")
import mlib
G=mlib.load; M=G["M"]; SHAPE=G["SHAPE"]; orig_cool=G["cool"]
GR=json.load(open("ck/graphite.json")); NM=json.load(open("../work-final-2026-11-19/ck/newmedia_his.json"))
def gw(kind,t,n,case):
    for r in GR["rows"]:
        if r["case"]==case and r["t"]==t and r["n"]==n and (kind=="any" or r["kind"]==kind): return r["g"]
WRAPS={"25 (saved)":("single",25,1),"50":("single",50,1),"70 (catalog)":("catalog",70,1),"3x25 stacked":("laminate",25,3)}
CS={"worst":"worst","mid":"middle","best":"best"}
def bondmult(Gk): return (0.3+1.0/Gk)/(0.3+1.0/1.4)          # (A) 1 um bond gap + 0.3 mm2K/W fixed, vs oxide-only (k 1.4)
BONDS={"oxide (saved)":{c:1.0 for c in CS},"AlN film + 20% Cu pillars":{"worst":bondmult(81.9),"mid":bondmult(86.4),"best":bondmult(88.6)},"BAs film + 20% Cu pillars (common, allowed 19 Nov)":{c:bondmult(200.0) for c in CS}}
TOPS={"liquid metal 4 (saved C1)":{c:4.0 for c in CS},"TS-M01 aligned-flake paste (the new media)":{c:NM["N1_best_all"][c]["R_case"] for c in CS}}
def cf_for(cool,shape,g,bm,rtop_paste):
    cf=orig_cool(cool,shape); cf["g_side"]=g*SHAPE[shape]["side_mm"]/44.0; cf["Rif"]=M.RIF*min(bm,cf.get("Rif",M.RIF)/M.RIF)   # the film replaces the saved bond fill; never stacks on it
    if cool=="C1" and rtop_paste is not None: cf["Rtop"]=M.RTOP*0.8-M.mm(15-rtop_paste)
    return cf
out=dict(tower=[],pkg=[])
for case in CS:
    for cool in ("C1","C2","C3"):
        for wn,(k,t,n) in WRAPS.items:
            for bn,bv in BONDS.items:
                for tn,tv in TOPS.items:
                    if cool!="C1" and tn!="liquid metal 4 (saved C1)": continue
                    g=gw(k,t,n,CS[case]); W=M.ceiling(cf_for(cool,"square",g,bv[case],tv[case] if cool=="C1" else None))
                    out["tower"].append(dict(case=case,cool=cool,wrap=wn,bond=bn,top=tn,g=g,W=round(W,1)))
print("tower done",flush=True)
R=json.load(open("../work-merged/prism-concept/ceiling-v4/results/ceiling_v4.json"))["results"]
VAR=[("saved",("25 (saved)","oxide (saved)","liquid metal 4 (saved C1)")),("wrap 50",("50","oxide (saved)","liquid metal 4 (saved C1)")),
     ("wrap 70",("70 (catalog)","oxide (saved)","liquid metal 4 (saved C1)")),("AlN+Cu film",("25 (saved)","AlN film + 20% Cu pillars","liquid metal 4 (saved C1)")),
     ("wrap 50 + AlN+Cu film",("50","AlN film + 20% Cu pillars","liquid metal 4 (saved C1)")),
     ("wrap 50 + AlN+Cu film + TS-M01 top",("50","AlN film + 20% Cu pillars","TS-M01 aligned-flake paste (the new media)")),
     ("BAs film instead of AlN (with wrap 50 + TS-M01)",("50","BAs film + 20% Cu pillars (common, allowed 19 Nov)","TS-M01 aligned-flake paste (the new media)"))]
for key in ("Gen-1|today","Gen-1|near","Gen-2|near"):
    K=dict(R[key]["knobs"]); gen=key.split("|")[0]
    for vn,(wn,bn,tn) in VAR:
        k,t,n=WRAPS[wn]; g=gw(k,t,n,"middle"); bm=BONDS[bn]["mid"]; rp=TOPS[tn]["mid"]
        G["cool"]=lambda name,shape="square",g=g,bm=bm,rp=rp: cf_for(name,shape,g,bm,rp)
        G["_C"].clear; t0=time.time; f=G["family"](gen,K)
        G["cool"]=orig_cool
        row=dict(tier=key,variant=vn,score=None)
        if f:
            row.update(score=round(sum(x["n"]*x["TBs"] for x in f.values),1),fam={t:dict(bits=x["bits"],pkg_TBs=round(x["n"]*x["TBs"],1),wall_kW=round(x["wall_W"]/1000,2),margin=x["margin"]) for t,x in f.items})
        out["pkg"].append(row); print(key,vn,row["score"],round(time.time-t0,1),flush=True)
G["_C"].clear
json.dump(out,open("ck/tower_pkg.json","w"),indent=1)
