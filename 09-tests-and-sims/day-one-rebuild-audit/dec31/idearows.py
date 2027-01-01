import csv, json
m=list(csv.DictReader(open('../../MESSAGE-MAP.csv')))
W={json.loads(l)['id']:json.loads(l) for l in open('../../WORDS-COMPLETE.jsonl')}
ideas=[x for x in m if x['category']=='invention idea']
print('invention idea rows', len(ideas))
for x in ideas:
    t=(W.get(x['id'],{}).get('text') or '').replace('\n',' ')
    print(x['id'], x['time_pt'][:10], '|', (x['invention'] or 'BLANK')[:55], '|', t[:150])
