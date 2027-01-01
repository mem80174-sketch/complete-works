import json, numpy as np, csv
m=json.load(open('reproduced-meta-ITEM-LEVEL-.json'))
z=np.load('reproduced-arrays-ITEM-LEVEL-.npz')
ids=m['ids']; ix={k:i for i,k in enumerate(ids)}
S=z['S']; TW=z['TW']; okj=z['okj']
orig=json.load(open('../step4/COMBINE-ALL3-QUANTUM-.json'))
rows={r['item_id']:r for r in csv.DictReader(open('INCLUSION-MATRIX-ITEM-LEVEL-.csv'))}
cols=["T1a","T1b","","T1d","T1e","T2a","T2b","","T2d","T3a","T3b","","X"]
bad=0; checked=0; ci=0
for g,gv in orig['group_results'].items():
    for knob,lst in gv['top_partners'].items():
        i=ix[knob]
        order=[j for j in np.argsort(-TW[i]) if j!=i and okj[j]][:10]
        mine=[{"id":ids[j],"two_way":round(float(TW[i,j]),4),"fwd":round(float(S[i,j]),4),"rev":round(float(S[j,i]),4)} for j in order]
        theirs=[{k:p[k] for k in ("id","two_way","fwd","rev")} for p in lst]
        if mine!=theirs: bad+=1; print('TOP10 DIFF', knob)
        col=cols[ci]; ci+=1
        for p in lst:
            r=rows[p['id']]; checked+=1
            if r[col+'_two_way']!=('%.4f'%p['two_way']) or r[col+'_fwd_knob_to_item']!=('%.4f'%p['fwd']) or r[col+'_rev_item_to_knob']!=('%.4f'%p['rev']):
                bad+=1; print('CSV DIFF', knob, p)
print('differences:', bad, 'partner entries checked in CSV:', checked)
for g,gv in orig['group_results'].items():
    for knob,c in gv['nonzero_open_partners'].items():
        i=ix[knob]; mine=int((TW[i][okj]>0).sum())
        if mine!=c: print('nonzero diff', knob, c, mine)
priv=[r for r in rows.values() if r['private_pointer']]
print('private rows', len(priv), 'all redacted', all(r['description_or_verbatim'].startswith('[private') for r in priv))
print('rows', len(rows))
