# Compute capacity sharing using Mooncake request traces split over 16 hosts in 1 second bins.
import numpy as np, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R={}
for nm in ('conversation_trace','toolagent_trace'):
    tr=[json.loads(l) for l in open(f'../data/{nm}.jsonl')]
    t=np.array([r['timestamp'] for r in tr])/1000
    w=np.array([r['input_length']+r['output_length'] for r in tr],float)
    for binw in (1,10):
        b=(t//binw).astype(int); rng=np.random.default_rng(0); h=rng.integers(0,16,len(tr))
        X=np.zeros((b.max()+1,16)); np.add.at(X,(b,h),w)
        sep=np.quantile(X,0.99,axis=0).sum(); sh=np.quantile(X.sum(1),0.99)
        R[f'{nm}_{binw}s']=dict(capacity_saving=float(1-sh/sep))
json.dump(R,open('capacity.json','w'),indent=1); print(R)
