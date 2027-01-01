import json
rows=[json.loads(l) for l in open('/workspace/legal/day-one-rebuild-2026-12-29/WORDS-COMPLETE.jsonl')]
for r in rows:
    t=r['text']
    if 'call ended' in t.lower() or 'channel is closed' in t.lower() or r.get('position') in (29888,) :
        print(json.dumps(r)[:400])
print('---sources of build')
