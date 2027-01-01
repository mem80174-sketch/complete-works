import csv, json, re, sys
m={x['id']:x for x in csv.DictReader(open('../../MESSAGE-MAP.csv'))}
rows=[json.loads(l) for l in open('../../WORDS-COMPLETE.jsonl')]
terms=sys.argv[1:]
for term in terms:
    rx=re.compile(term, re.I)
    hits=[o for o in rows if rx.search(o.get('text') or '')]
    print('##', term, 'hits', len(hits))
    for o in hits[:8]:
        mm=m.get(o['id'],{})
        t=(o.get('text') or '').replace('\n',' ')
        i=rx.search(t).start()
        print('  ', o['id'], o['time_pt'][:16], '|', (mm.get('invention') or 'UNTAGGED/NEW')[:70], '|', t[max(0,i-80):i+140])
