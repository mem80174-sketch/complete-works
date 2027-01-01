
import csv, collections, re, json, os
csv.field_size_limit(10**8)
p='/workspace/legal/unfiled-sealed-nonsecret-2026-12-20/01-PRIVATE-INVENTORY-REVERSE-ENGINEERING-AUDIT.csv'
R=list(csv.DictReader(open(p,encoding='utf-8',errors='replace')))
for r in R: print(r['ID'],'|',r['Item Name'][:110],'|',r['Disposition'][:50],'|',r['Source'][:80])
F=json.load(open('/workspace/legal/filings-rigor-review-2026-12-28/work/filings.json'))
for f in F[34:53]:
    print(f['i'], f['pdf'].replace('/workspace/legal/',''))
