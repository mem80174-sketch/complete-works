import csv,json,sys
B='/workspace/legal/day-one-rebuild-2026-12-29/'
M=list(csv.DictReader(open(B+'MESSAGE-MAP.csv')))
W=[json.loads(l) for l in open(B+'WORDS-COMPLETE.jsonl')]
idx={w['id']:i for i,w in enumerate(W)}
notes=sys.argv[1].split('||')
span=int(sys.argv[2]) if len(sys.argv)>2 else 0
shown=set()
for nt in notes:
    rows=[i for i,m in enumerate(M) if m['note']==nt]
    if not rows:
        rows=[idx[x] for x in nt.split(',') if x in idx]
    print('=====',nt, 'rows', rows[:12])
    for r0 in rows[:4]:
        for i in range(max(0,r0-span), min(len(W), r0+span+1)):
            if i in shown or i==2633: continue
            shown.add(i)
            m=M[i] if i < len(M) else {}
            print(f"  {i} {W[i]['id']} {W[i]['time_pt'][:16]} [{m.get('invention','')[:50]}] ({m.get('note','')[:40]}): {W[i]['text'].replace(chr(10),' ')[:420]}")
