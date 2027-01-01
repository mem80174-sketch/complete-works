import json, re, csv, os, glob
rows=[json.loads(l) for l in open('../../WORDS-COMPLETE.jsonl')]
# corpus of register names + dossiers
reg=list(csv.DictReader(open('../../REGISTER.csv')))
corpus=' '.join(r['name']+' '+r['family'] for r in reg).lower()
for p in glob.glob('../../dossiers/*')+glob.glob('../../private/*'):
    if os.path.isfile(p):
        try: corpus += ' ' + open(p,errors='ignore').read().lower()
        except: pass
corpus += ' ' + open('../../NEW-CANDIDATES.md').read().lower()
pat=re.compile(r"\b(?:new invention|another invention|i invented|i just invented|what about (?:a|an|the)|how about (?:a|an)|idea for|new idea|could we make|what if we (?:make|build|use)|invent(?:ed|ing)? (?:a|an))\b", re.I)
hits=[]
for o in rows:
    t=o.get('text') or ''
    if pat.search(t):
        hits.append(o)
print('phrase hits', len(hits))
for o in hits:
    t=o['text'].replace('\n',' ')
    print(o['id'], o['time_pt'][:16], '|', t[:260])
