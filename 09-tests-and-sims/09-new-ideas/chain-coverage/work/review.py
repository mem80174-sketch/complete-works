import json,sys,re
import coverage2 as C2
BAD=re.compile(r'known on its own|none is claimed|BACKGROUND|prior art|NEAR as above|CROWDED|US \d,\d{3},\d{3}|CN \d{6}',re.I)
C2.sents=[x for x in C2.sents if not BAD.search(x[1])]
L=json.load(open('ledger.json'))
R=[e for e in L if e['kind']=='ROW' and e['status']!='FILED']
a,b=int(sys.argv[1]),int(sys.argv[2])
for e in R[a:b]:
    r=C2.match(e['name'],k=2)
    print(f"{e['id'][3:]}|{e['name'][:130]}")
    for x in (r['top'] if r else []): print(f"   {x['app']} {x['score']}: {x['quote'][:170]}")
