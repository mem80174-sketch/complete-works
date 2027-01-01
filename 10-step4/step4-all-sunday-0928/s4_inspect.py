import json,numpy as np,collections,re,sys
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import step4_scorer as Q
H='/workspace/legal/09-new-ideas/run-step4-all3-quantum-/item-level-/'
m=json.load(open(H+'reproduced-meta-ITEM-LEVEL-.json'))
z=np.load(H+'reproduced-arrays-ITEM-LEVEL-.npz')
X=z['X'];neg=z['neg'];S=z['S']
print(X.shape, X.sum(1).min(), X.sum(1).max(), 'zero-tag', int((X.sum(1)==0).sum()))
print('ispriv',int(z['ispriv'].sum()),'ispub',int(z['ispub'].sum()),'neg',int(neg.sum()))
c,mx=Q.top10_concentration(S); print('base conc',c,mx)
ids=m['ids']
for k in ['HM','HHM','H2','SUN','HELIO']:
    print(k,[ (i,d[:80]) for i,d in zip(ids,m['desc']) if i.startswith(k)][:6])
print([ (i,d[:100]) for i,d in zip(ids,m['desc']) if re.search(r'heliomesh|prime',d,re.I)][:12])
