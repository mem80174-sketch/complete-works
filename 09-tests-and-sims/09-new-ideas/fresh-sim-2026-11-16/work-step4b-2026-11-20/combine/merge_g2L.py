# merge g2 refinement proposals of the f1 size options (A-D) pass R into state.json (backup first); prints number added. usage: merge_g2L.py R
import json,sys,shutil,os
R=int(sys.argv[1]); shutil.copy("state.json",f"state_loop2_pre_g{R}.json"); st=json.load(open("state.json")); n=0; ga=st.setdefault("g2_add",{})
for cap in "ABCD":
    p=f"ck/g2_f1{cap}_r{R}.json"
    if not os.path.exists(p): continue
    for iid,kn in json.load(open(p))["refine"].items():
        for k,vals in kn.items():
            cur=ga.setdefault(iid,{}).setdefault(k,[])
            for v in vals:
                if v not in cur: cur.append(v); n+=1
json.dump(st,open("state.json","w"),indent=1); os.chmod("state.json",0o600); print("added",n)
