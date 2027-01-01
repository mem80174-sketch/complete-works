import numpy as np, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
D=np.load('../02-holdgate/qwen_data.npz')
def bits(x):
    q=np.round(x/np.abs(x).max()*127).astype(np.int16).astype(np.int8).view(np.uint8)
    return np.unpackbits(q.reshape(-1))
def metrics(b,w=64):
    b=b.astype(np.int8)
    ook=b.mean()
    chg=np.r_[1,(b[1:]!=b[:-1])].mean()
    W=b[:len(b)//8*8].reshape(-1,8).sum(1)
    inv=(np.minimum(W,8-W)+ (W>4)).sum()/(len(W)*8)
    # TwinPath: window majority on short path
    V=b[:len(b)//w*w].reshape(-1,w)
    ones=V.mean(1); maj=np.maximum(ones,1-ones).mean()
    return dict(ook=float(ook),change_only=float(chg),bus_invert=float(inv),window_majority=float(maj))
alt=np.tile([0,1],512)
R={'validation':metrics(alt)}
rows={}
for k in D:
    x=D[k].astype(float)
    rows[k+'_serial']=metrics(bits(x))
    if k.endswith('_x'):
        rows[k+'_along_tokens']=metrics(bits(x.T.copy()))
R['cases']=rows
avg={m:float(np.mean([r[m] for r in rows.values()])) for m in ('ook','change_only','bus_invert','window_majority')}
R['mean']=avg
R['pulse_ratio_vs_best_standard']=avg['change_only']/min(avg['ook'],avg['bus_invert'])
R['mean_path_length_vs_all_short']={str(L):(avg['window_majority']+(1-avg['window_majority'])*L) for L in (1.5,2,4)}
json.dump(R,open('results.json','w'),indent=1)
print(R['validation'],avg,R['pulse_ratio_vs_best_standard'],R['mean_path_length_vs_all_short'])
print(min(r['change_only'] for r in rows.values()),max(r['change_only'] for r in rows.values()))
