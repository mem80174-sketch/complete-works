import re,json
DB='/workspace/legal/09-new-ideas/full-run-/step4/crystal-hyperlink-/PUBLIC-SONG/catalogs/atnf/psrcat_tar/psrcat.db'
recs=open(DB).read().split('@-----------------------------------------------------------------')
want={'Crab (B0531+21)':'B0531+21','PSR J1748-2446ad':'J1748-2446ad','PSR B1937+21':'B1937+21','Vela (B0833-45)':'B0833-45'}
out={}
for r in recs:
    d={}
    for line in r.splitlines():
        if line.startswith('#') or not line.strip(): continue
        p=line.split(); d.setdefault(p[0],[]).append(p[1:])
    ids=[d.get('PSRJ',[[None]])[0][0], d.get('PSRB',[[None]])[0][0]]
    for k,v in want.items():
        if v in ids:
            out[k]={x:d[x] for x in ('PSRJ','PSRB','RAJ','DECJ','F0','PX','DIST','DIST_A','DIST_DM','DIST_DM1','ASSOC','GL','GB') if x in d}
for k,v in out.items(): print(k,json.dumps(v))
json.dump(out,open('psr_raw.json','w'),indent=1)
