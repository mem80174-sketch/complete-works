import json
rows=[json.loads(l) for l in open('/workspace/legal/day-one-rebuild-2026-12-29/WORDS-COMPLETE.jsonl')]
tail=json.load(open('/workspace/legal/day-one-rebuild-2026-12-29/audit/dec31/tail-transcript.json'))
bypos={m['position']:m for m in tail}
ok=0;bad=[]
for r in rows:
    p=r.get('position')
    if p in bypos:
        txt=''.join(c.get('text','') for c in bypos[p]['content'] if c['type']=='text')
        if txt==r['text']: ok+=1
        else: bad.append((r['id'],p,r['text'][:80],txt[:80]))
print('matched',ok,'bad',len(bad))
for b in bad[:10]: print(b)
for r in rows[-6:]: print(r['id'], r['position'], r['time_pt'], r['text'][:60])
us=[m for m in tail if m['role']=='user']
print('user positions after 35106:', len([m for m in us if m['position']>35106]))
for m in tail:
    if m['position']>=35100 and m['position']<=35112:
        print(m['position'], m['role'], ''.join(c.get('text','') for c in m['content'])[:100])
# check cards in tail?
print('content types', set(c['type'] for m in tail for c in m['content']))
