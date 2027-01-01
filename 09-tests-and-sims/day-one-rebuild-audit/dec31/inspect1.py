import json,collections,re
rows=[json.loads(l) for l in open('/workspace/legal/day-one-rebuild-2026-12-29/WORDS-COMPLETE.jsonl')]
print(len(rows))
ids=[r['id'] for r in rows]
print(collections.Counter(r['kind'] for r in rows))
print(collections.Counter(r.get('id_basis') for r in rows))
print(collections.Counter(type(r.get('attachments')).__name__ for r in rows))
print(collections.Counter(tuple(sorted(r)) for r in rows))
att=[r for r in rows if r.get('attachments')]
print('with attachments',len(att))
for r in att[:4]: print(json.dumps(r)[:700])
for k in ['card','log_card','attachment_note','log_only']:
    ex=[r for r in rows if r['kind']==k][:2]
    for r in ex: print(json.dumps(r)[:500])
nums=[]
for i in ids:
    m=re.fullmatch(r't(\d+)u',i)
    nums.append(int(m.group(1)) if m else None)
print('nonstandard',[i for i,n in zip(ids,nums) if n is None][:30])
s=set(n for n in nums if n is not None)
print('missing',[n for n in range(0,max(s)+1) if n not in s])
print('dups',[k for k,v in collections.Counter(ids).items() if v>1][:20])
print(rows[-1]['id'], max(s))
for idx,r in enumerate(rows):
    if r['id'] in ('','','',''):
        print(idx, json.dumps(r)[:500])
