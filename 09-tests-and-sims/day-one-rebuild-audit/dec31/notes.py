import csv,collections,re,json
B='/workspace/legal/day-one-rebuild-2026-12-29/'
M=list(csv.DictReader(open(B+'MESSAGE-MAP.csv')))
W=[json.loads(l) for l in open(B+'WORDS-COMPLETE.jsonl')]
c=collections.Counter(m['note'] for m in M if m['note'])
print('distinct notes',len(c))
for k,v in sorted(c.items(), key=lambda kv: kv[0].lower()):
    print(v,'|',k[:150])
