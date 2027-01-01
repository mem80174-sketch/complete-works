import csv, json, re
W={json.loads(l)['id']:json.loads(l) for l in open('../../WORDS-COMPLETE.jsonl')}
m=list(csv.DictReader(open('../../MESSAGE-MAP.csv')))
chat=[x for x in m if not x['invention'].strip() and x['category']=='chat only']
idea=re.compile(r"\b(invent\w*|idea|design|device|machine|engine|battery|cooling|qubit|rocket|what if|how about|could we|maybe)\b", re.I)
print('chat blank', len(chat))
n=0
for x in chat:
    t=(W.get(x['id'],{}).get('text') or '')
    if idea.search(t) and len(t)>30:
        n+=1
        print(x['id'], x['time_pt'][:16], '|', t.replace('\n',' ')[:240])
print('idea-like chat', n)
