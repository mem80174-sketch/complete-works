
import csv,collections
csv.field_size_limit(10**8)
for p in ['/workspace/legal/09-new-ideas/chain-coverage-/CHAIN-LEDGER-.csv','/workspace/legal/09-new-ideas/DAY1-FULL-AUDIT-DEC11/UNFILED-21-AUDIT.csv']:
    R=list(csv.DictReader(open(p,errors='replace')))
    ks=list(R[0]); print(p,len(R),ks)
    for k in ks:
        c=collections.Counter((r[k] or '')[:60] for r in R)
        if len(c)<15: print(' ',k,c.most_common(15))
    print({k:(R[0][k] or '')[:120] for k in ks})
    if len(R)<30:
        for r in R: print(' | '.join((r[k] or '')[:70] for k in ks[:6]))
