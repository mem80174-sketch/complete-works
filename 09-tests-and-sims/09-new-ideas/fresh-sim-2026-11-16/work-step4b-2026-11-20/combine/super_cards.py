# card options inside the final combine: at each cell's best swap only the card option and re-score. usage: super_cards.py <round> <mode>
import sys, json, statistics as st
R=sys.argv[1]; MODE=sys.argv[2]; sys.argv=["ultra_combine.py",R,MODE]; import ultra_combine as C
D=json.load(open(f"ck/combine_{MODE}_r{R}.json")); I=C.IDX; out={}
KN={"tower":C.TOW,"msg":C.MSG,"ql":[0,1,2,3],"base":dict(C.SP)["base"],"tim":C.TIMS}
for knob,opts in KN.items():
    for o in ("speed","energy"):
        for c in ("worst","mid","best"):
            rows=[]
            for k,r in D["rows"].items():
                wl,tier,ob=k.split("|")
                if ob!=o: continue
                v=r[c]; p=list(v["best"]); ref=None; vals={}
                base=C.ev(C.BASEP,wl,c,C.TIERS[tier])
                for op in opts:
                    q=list(p); q[I[knob]]=op; rr=C.ev(tuple(q),wl,c,C.TIERS[tier]); vals[str(op)]=None if rr is None else C.obj(rr,o,base)
                rows.append((k,vals))
            ref=str(opts[0])
            for op in opts:
                gs=[vals[str(op)]/vals[ref]-1 for k,vals in rows if vals.get(str(op)) and vals.get(ref)]
                dec=[vals[str(op)]/vals[ref]-1 for k,vals in rows if k.startswith("decode-70B-b256-8k|m up to 8") and vals.get(str(op)) and vals.get(ref)]
                out[f"{knob}|{o}|{op}|{c}"]=dict(median=st.median(gs) if gs else None,max=max(gs) if gs else None,decode70_free=dec[0] if dec else None)
json.dump(out,open(f"ck/cards_{MODE}_r{R}.json","w"),indent=1,default=str); print("ok",len(out))
