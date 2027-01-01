#  FULL RUN copy (from the *_.py chain; that chain is NOT changed). Outputs only in full-run-/.
#  FULL RUN: NEW copy of pubplace_.py (that file is NOT changed); outputs in step4/combine-/ and *- files.
""" MID-LOOP ADD (: "").
Why: loop attempt 1 marked the 18 PUBLIC post tests PARTIAL 'no tier placement'. PUBLIC references are never placed in the tiers (TIERS has no PUB- items by design).
Their placement is a PUBLIC-OVERLAP list for the prior-art phase: the items sharing the most words with the post text (keyword pointers, not physics, not the).
The words for this: none needed (it is a labelling step for public items); nothing invented."""
import sys as _gs; _gs.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4400u  #  full write guard
import json, re, os
S='/workspace/legal/09-new-ideas/full-run-/step4/'; OLD='/workspace/legal/09-new-ideas/full-run-/step4/'; import sys as _sx; _sx.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); _sx.path.insert(1,OLD)
ID=json.load(open(S+'combine-/IDDESC-.json'))
import sys; sys.path.insert(0,S); from newk_t4026u import PUB_T4015U
STOP=set('the and for with from that this are was not the her its post public text start end media video pubic one two the of a an to in on at by or as is be it'.split)
def toks(t): return {w for w in re.findall(r'[a-z][a-z0-9-]{3,}',t.lower) if w not in STOP}
the={k:toks(v[0] if isinstance(v,list) else str(v)) for k,v in ID.items if not k.startswith(('PUB-','TS-','MS-','NUC','SEAL'))}
out={}
for k,t,o in PUB_T4015U:
    if not o.startswith('PUBLIC '): continue
    body=t.split('--- POST TEXT START ---')[-1].split('--- POST TEXT END ---')[0]
    tk=toks(body); sc=sorted(((len(tk&v)/max(1,len(tk|v)),h) for h,v in the.items if tk&v),reverse=True)[:8]
    out[k]={'placement':'PUBLIC reference (not placed in the tiers); prior-art overlap list below','public_overlap_his_items':[(h,round(s,3)) for s,h in sc],'note':'keyword pointers only'}
p=S+'combine-/PUBLIC-OVERLAP-PLACEMENT-.json'; json.dump(out,open(p,'w'),indent=1); os.chmod(p,0o600)
print(len(out)); [print(k,v['public_overlap_his_items'][:3]) for k,v in out.items]
