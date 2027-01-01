import json,statistics as st,collections
R='/workspace/legal/09-new-ideas/run-pick5-/'
m2=json.load(open(R+'manifold2/manifold2-modes.json')); m1=json.load(open('/workspace/legal/09-new-ideas/run-pick5-/manifold/manifold-modes.json'))
out={'n':len(m2)}
def key1(k): return k
# v1 vs v2 ratio per mode (floor 5 'all' vs v1; floor 1 'all' vs v1)
rat={f:[] for f in '1 2 3 5'.split()}; tree5=0; wins={f:0 for f in rat}; tierR=collections.defaultdict(list); gain_by_tier={}
widths=collections.Counter(); ks=collections.Counter(); treeWins=collections.Counter(); sub5=0; hyb=[]
for k,v in m2.items():
    p=k.split('|'); tier=p[2]
    v1=m1.get(k)
    if not v1: continue
    q1=v1['q_man_mean']
    for f in rat:
        a=v[f]['all']
        if a: 
            r=a['q_foot_mean']/q1; rat[f].append(r)
            if r>1.0005: wins[f]+=1
            if f=='1': tierR[tier].append(r)
    a=v['1']['all']
    if a:
        widths[round(a['wm']*1e3)]+=1; ks[a['k']]+=1
        if a['k']>1: treeWins[tier]+=1
        if a['wm']<0.005-1e-9: sub5+=1
    a5=v['5']['all']
    if a5 and a5['k']>1: tree5+=1
for f in rat:
    r=rat[f]; out['ratio_f'+f]=[min(r),st.median(r),max(r),st.mean(r)]; out['wins_f'+f]=wins[f]
out['tier_ratio_f1']={t:[min(x),st.median(x),max(x)] for t,x in tierR.items()}
out['best_wm_floor1']=dict(widths); out['best_k_floor1']=dict(ks); out['tree_wins_floor1_by_tier']=dict(treeWins); out['sub5_best_floor1']=sub5; out['tree_best_floor5']=tree5
# hybrid vs plain split
hy=json.load(open(R+'manifold2/hybrid2-grid.json')); rows=[]
for k,v in hy.items():
    fl,H,dP=k.split('|'); 
    for f in ('1','5'):
        h=v[f]['hyb']; pl=v[f]['plain_q']
        rows.append({'fluid':fl,'H':H,'dP':int(dP),'floor':f,'hyb':h['q_foot_mean'] if h else 0,'plain':pl,'ratio':(h['q_foot_mean']/pl if h and pl else None),'plain_shape':v[f]['plain_shape'],'hyb_k':h['k'] if h else None,'hyb_wm':h['wm']*1e3 if h else None})
out['hyb_rows']=rows
gain=[r for r in rows if r['ratio'] and r['ratio']>1.0]
out['hyb_gain_n']={f:sum(1 for r in rows if r['floor']==f and r['ratio'] and r['ratio']>1.0) for f in ('1','5')}
out['hyb_max_dP_gain']={f:max([r['dP'] for r in rows if r['floor']==f and r['ratio'] and r['ratio']>1.0] or [0]) for f in ('1','5')}
out['hyb_ratio_2k']={f:{r['fluid'].split(' (')[0]+' '+r['H']:round(r['ratio'],3) for r in rows if r['floor']==f and r['dP']==2000 and r['ratio']} for f in ('1','5')}
out['hyb_best_ratio']={f:max([(r['ratio'],r['fluid'].split(' (')[0],r['H'],r['dP']) for r in rows if r['floor']==f and r['ratio']]) for f in ('1','5')}
# v1 hybrid cross for compare
h1=json.load(open('/workspace/legal/09-new-ideas/run-pick5-/manifold/hybrid-manifold.json'))
out['v1_hybrid_cross']=h1.get('cross') if isinstance(h1,dict) else None
json.dump(out,open(R+'manifold2/manifold2-stats.json','w'),indent=1,default=str)
for k,v in out.items():
    if k!='hyb_rows': print(k,v)
