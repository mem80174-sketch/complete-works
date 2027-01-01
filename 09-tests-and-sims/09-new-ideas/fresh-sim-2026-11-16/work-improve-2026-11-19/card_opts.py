# Per-option effects for the range-edge cards (single-knob changes from the saved best, all other knobs at the saved best). Writes ck/card_opts.json
import os, sys, json
os.environ.update(HISONLY="1", HIS_EXCLUDE="diamond", HIS_INCLUDE="naion,cfrp,radfilm,aerographite,[REDACTED media B],sc7,fesc,sall,cudia,bas")
G1="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19"; sys.path.insert(0,G1); sys.path.insert(0,os.path.abspath(G1+"/../work-race2-2026-11-19"))
_c=os.getcwd(); os.chdir(G1); import models2; os.chdir(_c)
S=json.load(open("../work-final-2026-11-19/ck/g2_hisonly_main.json"))["rows"]
OPT={"M1-coolant":[("dT",[20,25,30]),("v",[3.0,4.0])],"M2-heatstore":[("dT",[40,50,60]),("hrs",[8,12])],"M3-cover":[("t",[200,300,400])],
     "PPA-1":[("kwh",[700,800,900]),("t",[200,250,300])],"PPA-2":[("t",[300,400,500])],"PPA-3":[("tf",[2,1.5]),("comp",[0.4,0.6])],"PPA-5":[("wkg",[120,140,160])],"PPA-6":[("mold_reuse",[300,400,500])]}
out={}
for iid,ks in OPT.items():
    it=models2.ITEMS[iid]; names=[n for n,_ in it["space"]]
    for case in ("worst","middle","best"):
        b=[next(x for x in v if str(x)==s) for (n,v),s in zip(it["space"],S[f"g2|{iid}|{case}"]["A_best"])]; J0=it["J"](tuple(b),case)
        for n,vals in ks:
            for v in vals:
                p=list(b); p[names.index(n)]=v; out[f"{iid}|{n}|{v}|{case}"]=round(100*(it["J"](tuple(p),case)/J0-1),2)
json.dump(out,open("ck/card_opts.json","w"),indent=1)
for k,v in out.items():
    if "|middle" in k: print(k,v)
