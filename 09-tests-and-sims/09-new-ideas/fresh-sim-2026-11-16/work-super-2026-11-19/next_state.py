# merge round-R refinement proposals into state.json (backup kept as state_rR.json)
import json,sys,shutil
R=int(sys.argv[1]); shutil.copy("state.json",f"state_r{R}.json"); st=json.load(open("state.json"))
g=json.load(open(f"ck/g2_flag_r{R}.json"))["refine"]; ga=st.setdefault("g2_add",{}); n=0
for iid,kn in g.items():
    for k,vals in kn.items():
        cur=ga.setdefault(iid,{}).setdefault(k,[])
        for v in vals:
            if v not in cur: cur.append(v); n+=1
import os
f=json.load(open(f"ck/fam_r{R}.json"))["rows"] if os.path.exists(f"ck/fam_r{R}.json") else {}; fa=st.setdefault("fam_add",{}); nf=0
for name,r in f.items():
    for k,vals in r["refine"].items():
        cur=fa.setdefault(name,{}).setdefault(k,[])
        for v in vals:
            if v not in cur: cur.append(v); nf+=1
if R==1: st["cmb_m_add"]=[5,7]
json.dump(st,open("state.json","w"),indent=1); print("added g2 values",n,"family values",nf)
