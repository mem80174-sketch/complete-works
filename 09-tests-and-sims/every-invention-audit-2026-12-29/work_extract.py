
import re, json, collections
L = open('/workspace/legal/INVENTIONS-MASTER.md', encoding='utf-8', errors='replace').read().split('\n')
print(len(L))
rows=[]
last={}
for i,l in enumerate(L,1):
    mm=re.match(r'^\|\s*#?(\d{1,3})\s*\|(.*)', l)
    if mm:
        cols=[c.strip() for c in mm.group(2).split('|')]
        n=int(mm.group(1))
        rows.append((n,i,cols))
nums=collections.Counter(r[0] for r in rows)
print(len(rows), len(nums), min(nums), max(nums))
print('missing', [k for k in range(1,max(nums)+1) if k not in nums][:80])
# show sample positions
for r in rows[::40]:
    print(r[0], r[1], ' | '.join(c[:100] for c in r[2]))
json.dump(rows, open('/workspace/legal/every-invention-audit-2026-12-29/work_master.json','w'))
# headings later
for i,l in enumerate(L,1):
    if i>1200 and re.match(r'^#{1,3} ', l):
        pass
hs=[(i,l[:110]) for i,l in enumerate(L,1) if i>1200 and re.match(r'^#{1,2} ', l)]
print(len(hs))
for h in hs[:40]: print(h)
for h in hs[-40:]: print(h)
