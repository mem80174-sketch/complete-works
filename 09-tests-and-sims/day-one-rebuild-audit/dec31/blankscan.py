import csv, json, re
W={}
for line in open('../../WORDS-COMPLETE.jsonl'):
    o=json.loads(line)
    W[o['id']]=o
m=list(csv.DictReader(open('../../MESSAGE-MAP.csv')))
blank=[x for x in m if not x['invention'].strip() and x['category'] in ('instruction','card answer')]
idea=re.compile(r"\b(invent|idea|design|what if|could we|maybe we|how about|version|redesign|fix|combine|device|machine|system that|build|prototype|patent|concept)\b", re.I)
print('blank instruction/card', len(blank))
n=0
for x in blank:
    t=(W.get(x['id']) or {}).get('text','')
    if idea.search(t) and len(t)>40:
        n+=1
        print(x['id'], x['time_pt'][:16], x['category'], '|', t.replace('\n',' ')[:220])
print('idea-like', n)
