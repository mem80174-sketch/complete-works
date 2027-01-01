# per-round deltas: best score per cell vs the previous round, per block (max and median gain), plus Lane A accuracy. usage: round_delta.py <round>
import json,sys,os,statistics as st
R=int(sys.argv[1]); out={}
def load(p): return json.load(open(p)) if os.path.exists(p) else None
def blk(name,cur,prev,key):
    if cur is None: return
    rows=cur; g=[]
    if prev is not None:
        for k,v in rows.items():
            if k in prev and prev[k][key] and prev[k][key]>0 and v[key] is not None: g.append(v[key]/prev[k][key]-1)
    aok=sum(1 for v in rows.values() if v.get("A_ok")); out[name]=dict(cells=len(rows),A_ok=aok,max_gain=max(g) if g else None,median_gain=st.median(g) if g else None,n_up_05=sum(1 for x in g if x>0.005),n_down=sum(1 for x in g if x< -1e-9))
for s in ("flag","sealed"):
    c=load(f"ck/g2_{s}_r{R}.json"); p=load(f"ck/g2_{s}_r{R-1}.json"); blk(f"g2_{s}",c and c["items"],p and p["items"],"exh_J")
c=load(f"ck/fam_r{R}.json"); p=load(f"ck/fam_r{R-1}.json"); blk("families",c and c["rows"],p and p["rows"],"exh_J")
for s in ("flag","sealed"):
    c=load(f"ck/combine_{s}_r{R}.json"); p=load(f"ck/combine_{s}_r{R-1}.json")
    if c:
        fl=lambda d:{f"{k}|{cc}":v for k,r in d["rows"].items() for cc,v in r.items()}
        blk(f"combine_{s}",fl(c),fl(p) if p else None,"truth_J")
c=load(f"ck/lock_truth_r{R}_share0.4.json"); p=load(f"ck/lock_truth_r{R-1}_share0.4.json")
if c:
    for v in c.values(): v["A_ok"]=None
    blk("lock_truth",c,p,"truth_J")
json.dump(out,open(f"ck/delta_r{R}.json","w"),indent=1)
for k,v in out.items(): print(k,v)
