
import csv,collections
csv.field_size_limit(10**8)
p='/workspace/legal/trade-secrets-private/step4-item-level-/UNMATCHED-IDEA-MESSAGES-PRIVATE-FULL-DEC19.csv'
R=list(csv.DictReader(open(p,errors='replace')))
ks=list(R[0]); print(len(R),ks)
for k in ks:
    c=collections.Counter((r[k] or '')[:50] for r in R)
    if 1<len(c)<15: print(k,c.most_common(15))
