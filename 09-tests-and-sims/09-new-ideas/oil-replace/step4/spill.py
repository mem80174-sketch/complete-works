import sys,io,contextlib,json,re,numpy as np
ns={'__name__':'combine'}
with contextlib.redirect_stdout(io.StringIO()): exec(open('run_combine.py').read(),ns)
S=ns['S'];ids=ns['ids'];ix={k:i for i,k in enumerate(ids)};ALL=ns['ALL']
src=['HOILREP1','HBATDOM1','HOILMAKE1','HPLENTY1','HMINEALT1','HSPYGARB1']+['CHOICE%d'%i for i in range(180,191)]
title={x[0]:x[1][:90] for x in ALL}
excl=('TS-','MS-','NUC','INV303','INV304','INV043','SEAL','PUB-','CHOICE','INV319','INV305')
tgt=[k for k in ids if (k.startswith('INV') or k in('HSYLCTL1',)) and not k.startswith(excl)]
res=[]
for a in src:
    i=ix[a]
    for b in tgt:
        j=ix[b]; v=float(np.nan_to_num(S[i,j])+np.nan_to_num(S[j,i])); res.append((v,a,b))
res.sort(reverse=True)
# per-target best source, and percentile of score among all pairs of that target
tw=np.nan_to_num(S)+np.nan_to_num(S.T)
best={}
for v,a,b in res:
    if b not in best: best[b]=(v,a,round(float((tw[ix[b]]<v).mean()),3))
top=sorted(best.items(),key=lambda x:-x[1][0])[:40]
out=[{'row':b,'title':title[b],'score':round(v,3),'via':a,'pctile_in_row':p} for b,(v,a,p) in top]
json.dump(out,open('SPILLOVER-.json','w'),indent=1)
for o in out: print(o['row'],o['score'],o['via'],o['pctile_in_row'],'|',o['title'][:70])
print('---')
for b in ['INV001','INV002','INV003','INV004','INV006','INV295','INV301','INV316','INV317','INV318','INV320','INV321','INV322','INV324','HSYLCTL1','INV072','INV116','INV153']:
    if b in best: v,a,p=best[b]; print(b,round(v,3),a,p,'|',title[b][:60])
