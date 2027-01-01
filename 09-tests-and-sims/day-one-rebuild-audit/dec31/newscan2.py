import json, re
rows=[json.loads(l) for l in open('../../WORDS-COMPLETE.jsonl')]
new=[o for o in rows if o['id']=='' or (o['id'].endswith('u') and o['id'][1:-1].isdigit() and int(o['id'][1:-1])>=9304)]
print('new rows', len(new))
for o in new:
    t=o['text'].replace('\n',' ')
    att=o.get('attachments') or ''
    print(o['id'], o['time_pt'][:16], o.get('kind'), '|', t[:300], (' || ATT: '+str(att)[:180]) if att else '')
