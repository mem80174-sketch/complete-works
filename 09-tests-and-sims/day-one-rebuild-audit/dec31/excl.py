import csv,json
B='/workspace/legal/day-one-rebuild-2026-12-29/'
M=list(csv.DictReader(open(B+'MESSAGE-MAP.csv')))
W=[json.loads(l) for l in open(B+'WORDS-COMPLETE.jsonl')]
for i,m in enumerate(M):
    if i==2633: continue
    if 'E1' in m['invention'] or 'N3' in m['invention']:
        print(i, m['id'], m['time_pt'][:16], '|', m['invention'][:70], '|', m['note'][:40], '|', W[i]['text'].replace('\n',' ')[:230])
