# FINAL phase: merge refinement proposals of g2 (flag + sealed) pass G and families pass F into state.json (backup state_rF<G>.json). usage: merge_state_final.py <g2 pass> <fam pass>
import json,sys,shutil,os
G,F=int(sys.argv[1]),int(sys.argv[2]); shutil.copy("state.json",f"state_final_pre_g{G}_f{F}.json"); st=json.load(open("state.json")); n=nf=0
ga=st.setdefault("g2_add",{})
for s in ("flag","sealed"):
    p=f"ck/g2_{s}_r{G}.json"
    if not os.path.exists(p): continue
    for iid,kn in json.load(open(p))["refine"].items():
        for k,vals in kn.items():
            cur=ga.setdefault(iid,{}).setdefault(k,[])
            for v in vals:
                if v not in cur: cur.append(v); n+=1
fa=st.setdefault("fam_add",{}); p=f"ck/fam_r{F}.json"
if os.path.exists(p):
    for name,r in json.load(open(p))["rows"].items():
        for k,vals in r["refine"].items():
            cur=fa.setdefault(name,{}).setdefault(k,[])
            for v in vals:
                if v not in cur: cur.append(v); nf+=1
json.dump(st,open("state.json","w"),indent=1); print("added g2",n,"fam",nf)
