import csv,json
W=[json.loads(l) for l in open('/workspace/legal/day-one-rebuild-2026-12-29/WORDS-COMPLETE.jsonl')]
M=list(csv.DictReader(open('/workspace/legal/day-one-rebuild-2026-12-29/MESSAGE-MAP.csv')))
out=open('chatonly.txt','w')
n=0
for i,(w,m) in enumerate(zip(W,M)):
    if i==2633: continue
    if m['category']=='chat only' and not m['invention'].strip():
        n+=1
        out.write(f"{i} | {w['id']} | {m['note'][:30]} | {w['text'].replace(chr(10),' ')[:260]}\n")
print(n)
