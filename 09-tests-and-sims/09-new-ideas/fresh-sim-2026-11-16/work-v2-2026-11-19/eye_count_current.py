# counts the evaluations the current (r6) combine search uses for a few cells, to compare with eye_search.py. read-only use of the combine code. -> ck/eye_current_count.json
import sys, os, json, time
sys.argv=["ultra_combine.py","6","flag"]; sys.path.insert(0,os.getcwd())
import ultra_combine as C
orig=C.ev; cnt=[0]
def ev2(*a,**k): cnt[0]+=1; return orig(*a,**k)
C.ev=ev2
out={}
for a in [("decode-70B-b256-8k","m up to 8 (free)","speed"),("train-70B","m up to 2","energy")]:
    cnt[0]=0; t=time.time(); _,r=C.task(a); out["|".join(a)]=dict(evals_all_3_cases=cnt[0],evals_per_case=cnt[0]/3,wall_s=time.time()-t,J={c:r[c]["truth_J"] for c in r}); print(a,out["|".join(a)],flush=True)
json.dump(out,open("ck/eye_current_count.json","w"),indent=1)
