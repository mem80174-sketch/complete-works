import csv,collections,json
W=[json.loads(l) for l in open('/workspace/legal/day-one-rebuild-2026-12-29/WORDS-COMPLETE.jsonl')]
rows=list(csv.DictReader(open('/workspace/legal/day-one-rebuild-2026-12-29/MESSAGE-MAP.csv')))
blank=[r for r in rows if not r['invention'].strip()]
c=collections.Counter(r['note'] for r in blank)
for k,v in c.most_common(200): print(v, '|', k[:100])
