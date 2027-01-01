import json,statistics as st,collections
R='/workspace/legal/09-new-ideas/'
m3=json.load(open(R+'run-pick5-/manifold3/manifold3-modes.json'))
m2=json.load(open(R+'run-pick5-/manifold2/manifold2-modes.json'))
out={'n':len(m3)}
rows=[]
for k,v in m3.items():
    p=k.split('|'); fl,mat,tier,H,sh=p
    k2=k+'|0.1|0.1'
    v2=m2.get(k2)
    a2=v2['2']['all'] if v2 else None   # floor 2 mm
    cands={}
    for obj in ('mean','worst'):
        bs=[b for b in v[obj].values() if b]
        cands[obj]=max(bs,key=lambda b:b['q_foot_mean' if obj=='mean' else 'q_foot_worst']) if bs else None
    bm,bw=cands['mean'],cands['worst']
    if not bm: continue
    rows.append(dict(key=k,fl=fl,mat=mat,tier=tier,H=int(H),sh=sh,
      m_mean=bm['q_foot_mean'],m_worst=bm['q_foot_worst'],m_wm=bm['wm']*1e3,m_k=bm['k'],m_cfg=bm['cfg'],
      w_mean=bw['q_foot_mean'],w_worst=bw['q_foot_worst'],w_wm=bw['wm']*1e3,w_k=bw['k'],w_cfg=bw['cfg'],w_wt=bw['wt']*1e3,
      v2=a2['q_foot_mean'] if a2 else None, v2_worst=a2['q_foot_worst'] if a2 else None, v2_wm=a2['wm']*1e3 if a2 else None, v2_k=a2['k'] if a2 else None,
      flat_w=(v['worst']['flat']['q_foot_worst'] if v['worst']['flat'] else 0), tree_w=(v['worst']['tree']['q_foot_worst'] if v['worst']['tree'] else 0)))
out['n_rows']=len(rows)
r1=[r['m_mean']/r['v2'] for r in rows if r['v2']]
out['mean_obj_vs_v2_ratio']=[min(r1),st.median(r1),max(r1),st.mean(r1)]
out['mean_obj_improves_gt_0p1pct']=sum(1 for x in r1 if x>1.001)
r2=[r['w_worst']/r['m_worst'] for r in rows]
out['worstobj_vs meanobj_worst_ratio']=[min(r2),st.median(r2),max(r2),st.mean(r2)]
out['worst_obj_improves_gt_0p1pct']=sum(1 for x in r2 if x>1.001)
r3=[r['w_mean']/r['m_mean'] for r in rows]
out['worstobj_mean_cost_ratio']=[min(r3),st.median(r3),max(r3),st.mean(r3)]
r4=[r['w_worst']/r['v2_worst'] for r in rows if r['v2_worst']]
out['worstobj_vs_v2_worst']=[min(r4),st.median(r4),max(r4),st.mean(r4)]
out['best_wm_mean_obj']=dict(collections.Counter(round(r['m_wm'],1) for r in rows))
out['best_wm_worst_obj']=dict(collections.Counter(round(r['w_wm'],1) for r in rows))
out['best_k_mean_obj']=dict(collections.Counter(r['m_k'] for r in rows))
out['best_k_worst_obj']=dict(collections.Counter(r['w_k'] for r in rows))
out['tier_worst_k']={t:dict(collections.Counter(r['w_k'] for r in rows if r['tier']==t)) for t in 'CMP'}
out['tier_worst_wm_median']={t:st.median([r['w_wm'] for r in rows if r['tier']==t]) for t in 'CMP'}
out['tier_mean_wm_median']={t:st.median([r['m_wm'] for r in rows if r['tier']==t]) for t in 'CMP'}
out['tier_worst_vs_mean_median']={t:st.median([r['w_worst']/r['m_worst'] for r in rows if r['tier']==t]) for t in 'CMP'}
out['uniformity_mean_obj_median']=st.median([r['m_worst']/r['m_mean'] for r in rows])
out['uniformity_worst_obj_median']=st.median([r['w_worst']/r['w_mean'] for r in rows])
out['hyb_n']=sum(1 for r in rows if r['sh']=='HYB')
out['min_header_mm_in_best_worst']=min(r['w_wm'] for r in rows)
out['frac_header_gt2_lt5_worst']=sum(1 for r in rows if 2<r['w_wm']<5)/len(rows)
out['frac_header_gt2_lt5_mean']=sum(1 for r in rows if 2<r['m_wm']<5)/len(rows)
out['frac_header_le2_worst']=sum(1 for r in rows if r['w_wm']<=2)/len(rows)
out['frac_tree_worst']=sum(1 for r in rows if r['w_k']>1)/len(rows)
out['frac_tree_mean']=sum(1 for r in rows if r['m_k']>1)/len(rows)
out['best_overall']=max(rows,key=lambda r:r['w_worst']/ (r['v2_worst'] or 1) if r['v2_worst'] else 0)
json.dump(out,open(R+'run-pick5-/manifold3/manifold3-stats.json','w'),indent=1,default=str)
json.dump(rows,open(R+'run-pick5-/manifold3/manifold3-rows.json','w'))
for k,v in out.items(): print(k,v)
