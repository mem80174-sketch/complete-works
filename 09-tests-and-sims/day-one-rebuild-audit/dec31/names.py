import json,re,glob,collections
B='/workspace/legal/day-one-rebuild-2026-12-29/'
W=[json.loads(l) for l in open(B+'WORDS-COMPLETE.jsonl')]
docs=''
for p in glob.glob(B+'dossiers/*')+glob.glob(B+'private/*')+[B+'REGISTER.csv',B+'NEW-CANDIDATES.md']:
    docs+=open(p,errors='ignore').read().lower()+'\n'
pat=re.compile(r"\b(?:call (?:it|this|them)|name (?:it|this)|named|let's call (?:it|this)|i call (?:it|this)|we call (?:it|this))\s+[\"“']?([A-Za-z][A-Za-z0-9\- ]{2,30})", re.I)
for i,w in enumerate(W):
    if i==2633: continue
    for m in pat.finditer(w['text']):
        phrase=m.group(1).strip()
        first=phrase.split()[0].lower()
        flag='' if first in docs else 'NOT-IN-DOSSIERS'
        print(w['id'], '|', m.group(0)[:60].replace('\n',' '), '|', flag, '|', w['text'].replace('\n',' ')[max(0,m.start()-80):m.end()+80])
