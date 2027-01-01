import csv,json
W=[json.loads(l) for l in open('/workspace/legal/day-one-rebuild-2026-12-29/WORDS-COMPLETE.jsonl')]
M=list(csv.DictReader(open('/workspace/legal/day-one-rebuild-2026-12-29/MESSAGE-MAP.csv')))
out=open('instr.txt','w')
n=0
for i,(w,m) in enumerate(zip(W,M)):
    if i==2633: continue
    if not m['invention'].strip() and m['category']!='chat only':
        n+=1
        out.write(f"{i} | {w['id']} | {m['category']} | {m['note'][:30]} | {w['text'].replace(chr(10),' ')[:200]}\n")
print(n)
