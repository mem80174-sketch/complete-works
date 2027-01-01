
import csv, collections, re, json, os
csv.field_size_limit(10**8)
for p in ['/workspace/legal/step4-all-sunday-0928/private/INCLUSION-MATRIX-ALL-ITEMS-PRIVATE.csv','/workspace/legal/trade-secrets-private/step4-item-level-/INCLUSION-MATRIX-ITEM-LEVEL-PRIVATE-FULL-DEC19.csv']:
    R=list(csv.DictReader(open(p,encoding='utf-8',errors='replace')))
    print(p, len(R), list(R[0].keys()))
    pre=collections.Counter(re.sub(r'[0-9#-].*','',r[list(r)[0]] or '') for r in R)
    print(pre.most_common(30))
    k=list(R[0].keys())
    for col in k[1:3]:
        c=collections.Counter(r[col][:70] for r in R)
        print(col, c.most_common(25))
