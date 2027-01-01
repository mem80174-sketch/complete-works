import json,re,sys,numpy as np
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
from step4_scorer import hub_fair_scores, top10_concentration
d=json.load(open('/workspace/legal/09-new-ideas/run-altermag-c2c-/step4/COMBINE--ITEMS.json'))
ids,texts,orig=list(d['ids']),list(d['texts']),list(d['orig'])
r=json.load(open('SIM-RESULTS-.json'))
NEW=[(p['key']+'-',p['name']) for p in r['packages']]+[
 ('HGPUBLKC1','the GPU block design tier C: 2.5D package own compute tiles CPU core HBM towers base interposer rack gpu'),
 ('HGPUBLKM1','the GPU block design tier M: hybrid 3D compute stack on 2.5D base towers HBM TwinPath HoldGate optical cooling channels two-face gpu'),
 ('HGPUBLKP1','the GPU block design tier P: 4 folded logic layers cube capsule coolant core CrSb idle hold altermagnet towers optical gpu'),
 ('HGPUCHAIN1','build chain : GPU-v5 partial around a vendor gpu as lower tier, full own gpu upgraded tiers above'),
 ('HGPUPKGCMP1',' compare package vs 3d stack vs both combos hybrids gpu'),
]
for k,t in NEW: ids.append(k); texts.append(t); orig.append('the-')
V=['gpu','cpu','hbm','tower','stack','3d','package','interposer','base','rack','cool','channel','optic','light','path','latch','gate','holdgate','twinpath','chip','die','layer','memory','cube','capsule','hex','fold','unit','super','link','power','heat','syldrun','control','software','magnet','altermag','crsb','qubit','sensor','energy','store','wave','radio','fluid','gel','immersion','wafer','yield','cache','sram','route','core','compute','tier','vendor','license','shape','water','space','nuclear','military','secret','battery','vehicle','ship']
X=np.array([[1.0 if re.search(v,t,re.I) else 0.0 for v in V] for t in texts])
S=hub_fair_scores(X,np.eye(len(V)))
n=len(ids); pairs=n*(n-1)
conc,maxhub=top10_concentration(S)
T=np.nan_to_num(S,nan=-1e9)
top={}
for k,_ in NEW:
    i=ids.index(k); o=np.argsort(-T[i])[:8]; top[k]=[(ids[j],texts[j][:70],round(float(T[i,j]),3)) for j in o]
low=int((np.nan_to_num(S,nan=1)<=0).sum)
out=dict(items=n,new_knobs=len(NEW),ordered_pairs_scored=pairs,skipped=0,top10_concentration=round(conc,3),max_hub_share=round(maxhub,3),low_or_zero_pairs_cycled_back=low,top_partners=top)
json.dump(out,open('COMBINE-.json','w'),indent=1)
print({k:v for k,v in out.items if k!='top_partners'})
for k in ('HGPUBLKM1','HGPUCHAIN1'): print(k,[x[0] for x in top[k]])
