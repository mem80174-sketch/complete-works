import json,re,sys,collections,math
import numpy as np
SRC=open('/workspace/legal/09-new-ideas/full-run-/scratch/rerun2/run-altermag-c2c-/step4/base_head.py').read
# inject  knobs + post-master words before ALL is built
inj='''
import sys as _s3726; _s3726.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/scratch/rerun2/run-altermag-c2c-/step4')
from newk_ import NEWK_, PUB_
_ex={x[0] for x in items}
for k,t,o in NEWK_:
    if k not in _ex: items.append((k,t,o,True))
pubitems=pubitems+[(k,t,o,True) for k,t,o in PUB_]
_POST=[m for m in M if re.match(r't(\\d+)u$',m['id']) and int(m['id'][1:-1])>=3496]
for m in _POST:
    if len(m['txt'])>=25: items.append(('WORDS-'+m['id'],m['txt'][:600],'the words '+m['id'],True))
'''
SRC=SRC.replace("ALL=items+pubitems",inj+"\nALL=items+pubitems",1)
exec(SRC)
OUT='/workspace/legal/09-new-ideas/full-run-/scratch/rerun2/run-altermag-c2c-/step4/'
tc,maxshare=Q.top10_concentration(S)
idx={k:i for i,k in enumerate(ids)}
NEWIDS=[k for k,_,_ in NEWK_T3726U]+[k for k,_,_ in PUB_T3726U]
T=np.nan_to_num(S,nan=-1e9)
two=np.nan_to_num(S,nan=0)+np.nan_to_num(S.T,nan=0)
res={'n_items':n,'pairs_total':n*(n-1),'finite_pairs':int(np.isfinite(S).sum),'top10_concentration':round(tc,3),'max_item_share_top10':round(maxshare,3)}
# top hubs
TT=two.copy; np.fill_diagonal(TT,-1e18); top=np.argsort(-TT,axis=1)[:,:10]; c=collections.Counter(top.ravel)
res['top_hubs']=[(ids[i],round(v/n,3)) for i,v in c.most_common(10)]
part={}
for k in NEWIDS:
    i=idx[k]; o=np.argsort(-two[i]); o=[j for j in o if j!=i and not ids[j].startswith('WORDS-')][:15]
    part[k]=[(ids[j],round(float(two[i,j]),3),ALL[j][1][:90]) for j in o]
res['partners']=part
# every item scored against every new knob (ALL rule): A->B and B->A both finite?
newi=[idx[k] for k in NEWIDS]
res['all_items_scored_vs_new']=int(sum(1 for j in range(n) if all(np.isfinite(S[i,j]) and np.isfinite(S[j,i]) for i in newi if i!=j)))
low=[(ids[j],round(float(max(two[i,j] for i in newi if i!=j)),3)) for j in range(n) if j not in newi]
low.sort(key=lambda x:x[1]); res['lowest_vs_new']=low[:40]; res['n_zero_vs_new']=sum(1 for x in low if x[1]<=0)
res['n_inv_rows']=len([k for k in ids if re.match(r'INV\d{3}$',k)]); res['n_words_items']=len([k for k in ids if k.startswith('WORDS-')])
res['neg_flags_new']=[ids[i] for i in newi if neg[i]]
res['S_OLD_vs_new_top10conc']=round(Q.top10_concentration(S_OLD)[0],3)
json.dump(res,open(OUT+'COMBINE--RESULTS.json','w'),indent=1)
json.dump({'ids':ids,'texts':[x[1][:300] for x in ALL],'orig':[x[2] for x in ALL]},open(OUT+'COMBINE--ITEMS.json','w'))
np.save(OUT+'S-.npy',S.astype(np.float32))
print({k:res[k] for k in ['n_items','pairs_total','finite_pairs','top10_concentration','max_item_share_top10','all_items_scored_vs_new','n_zero_vs_new','n_inv_rows','n_words_items','S_OLD_vs_new_top10conc']})
print(res['top_hubs']); print(res['neg_flags_new'])
for k in ['HUNI1','HC2C1','HAMMEM1','HAMALL1']: print(k,[p[0] for p in part[k]])
