# per-card option gains inside the combine: at each cell's best, swap only the card's option and re-score (speed J). Also tower and msg picks. Check only.
import sys, json, collections
sys.argv=["x","iffy"]; import combine_all as C
D={m:json.load(open(f"ck/combine_{m}.json")) for m in ("the","hisonly","iffy","no[REDACTED media A]")}
idx={n:i for i,n in enumerate(C.NAMES)}; out={"picks":{},"card":{},"modes":{}}
for m,d in D.items:
    cnt=collections.Counter; msgc=collections.Counter; qlc=collections.Counter; tims=collections.Counter; g=[];x=[]
    for k,r in d["rows"].items:
        for c,v in r.items:
            cnt[v["best"][idx["tower"]]]+=1; msgc[v["best"][idx["msg"]]]+=1; qlc[v["best"][idx["ql"]]]+=1; tims[v["best"][idx["tim"]]]+=1
    out["picks"][m]=dict(tower=cnt.most_common,msg=msgc.most_common,ql=qlc.most_common,tim=tims.most_common)
# card swaps on the the-mode bests, speed objective, decode/train all workloads
def swap(knob,opts,mode="the"):
    res={}
    for k,r in D[mode]["rows"].items:
        wl,tier,o=k.split("|")
        if o!="speed": continue
        for c,v in r.items:
            p=list(v["best"]); 
            p=[type(x)(y) if False else y for x,y in zip(p,p)]
            base=None; row={}
            for op in opts:
                q=list(p); q[idx[knob]]=op; rr=C.ev(tuple(q),wl,c,C.TIERS[tier]); row[op]=None if rr is None else rr["tps"]
            res[f"{k}|{c}"]=row
    return res
TW=D["iffy"]["towers"]; out["card"]["tower"]=swap("tower",TW,"the"); out["card"]["msg"]=swap("msg",["A","B","C","D"]); out["card"]["ql"]=swap("ql",[0,1,2,3])
# summarise as worst/mid/best median gain vs T0 / A
import statistics as st
summ={}
for knob,ref in (("tower",TW[0]),("msg","A"),("ql",0)):
    for op in out["card"][knob][next(iter(out["card"][knob]))]:
        for c in ("worst","mid","best"):
            gs=[row[op]/row[ref]-1 for kk,row in out["card"][knob].items if kk.endswith("|"+c) and row.get(op) and row.get(ref)]
            dec=[row[op]/row[ref]-1 for kk,row in out["card"][knob].items if kk.endswith("|"+c) and kk.startswith("decode-70B|m up to 8") and row.get(op) and row.get(ref)]
            summ[f"{knob}|{op}|{c}"]=dict(median=st.median(gs) if gs else None,max=max(gs) if gs else None,min=min(gs) if gs else None,decode70_free=dec[0] if dec else None)
out["summary"]=summ
json.dump(out,open("ck/combine_cards.json","w"),indent=1,default=str)
for k,v in summ.items: print(k, {a:(None if b is None else round(100*b,1)) for a,b in v.items})
for m in out["picks"]: print(m,out["picks"][m])
