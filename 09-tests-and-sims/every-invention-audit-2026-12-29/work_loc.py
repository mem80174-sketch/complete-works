
import csv,json,re,collections
csv.field_size_limit(10**8)
D='/workspace/legal/filings-rigor-review-2026-12-28/work/txt/'
best=json.load(open('/workspace/legal/every-invention-audit-2026-12-29/work_master1.json'))
led={int(r['row']):r for r in csv.DictReader(open('/workspace/legal/09-new-ideas/chain-coverage-/CHAIN-LEDGER-.csv',errors='replace')) if r['kind']=='ROW' and r['row'].isdigit()}
texts={i:re.sub(r'\s+',' ',open(D+f'{i:02d}.txt',errors='replace').read()).lower() for i in range(1,62)}
marks=collections.defaultdict(set)
for i,t in texts.items():
    for m in re.finditer(r'\[#(\d{1,3})\]|\(?(?:row|item|entry) ?#(\d{1,3})\b|\b#(\d{1,3})\b',t):
        n=int(m.group(1) or m.group(2) or m.group(3))
        if 1<=n<=453: marks[n].add(i)
out={}
for n in range(1,454):
    title=re.sub(r'[^a-z0-9 ]',' ',best[str(n)][1][0].lower())
    words=title.split()[:9]
    key=' '.join(words)
    hits=set(marks.get(n,()))
    out[n]=sorted(hits)
json.dump({'marks':out,'led':{n:[r['filed_status'],r['filed_app']] for n,r in led.items()}},open('/workspace/legal/every-invention-audit-2026-12-29/work_loc.json','w'))
print(len(marks))
cnt=collections.Counter(r['filed_status'] for r in led.values()); print(cnt)
for n in range(285,400):
    l=led.get(n)
    print(n, (l['filed_status'][:12]+' '+l['filed_app']) if l else '-', out[n])
