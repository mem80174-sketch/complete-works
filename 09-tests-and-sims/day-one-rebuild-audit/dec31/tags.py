import csv,collections,re
M=list(csv.DictReader(open('/workspace/legal/day-one-rebuild-2026-12-29/MESSAGE-MAP.csv')))
c=collections.Counter()
for m in M:
    for x in m['invention'].split(';'):
        x=x.strip()
        if x and not re.match(r'^\d+ ', x): c[x]+=1
for k,v in c.most_common(): print(v,k)
