import csv, json, re, os
B="/workspace/legal/day-one-rebuild-2026-12-29"
rows=list(csv.DictReader(open(B+"/MESSAGE-MAP.csv")))
W=[json.loads(l) for l in open(B+"/WORDS-COMPLETE.jsonl")]
sib=re.compile(r'(^|; )(102|103|104|106|107) ')
kw=re.compile(r'rocket|solar arm|recharge batter|compound eye|convex|concave|hybrid|feed|pump|diode|lens|electric more|one fails|backup|redundan|thruster|diamond|solar panel|battery', re.I)
out=[]
for i,r in enumerate(rows):
    t=W[i].get('text') or ''
    if r['id']!=W[i]['id']: raise SystemExit('misalign')
    s=bool(sib.search(r['invention']))
    k=bool(re.search(r'rocket|solar arm|compound eye|convex|thruster|recharge', t, re.I))
    near = 6440<=i<=6480 or 8085<=i<=8100 or 9440<=i<=9465
    if s or k or near:
        out.append(dict(row=i,id=r['id'],time=r['time_pt'],inv=r['invention'],kind=r['kind'],why='sibling' if s else ('keyword' if k else 'session'),text=t))
json.dump(out,open(os.path.dirname(__file__)+'/private/words.json','w'))
print(len(out), sum(len(o['text']) for o in out))
