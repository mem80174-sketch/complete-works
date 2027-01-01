import csv,json,re
B='/workspace/legal/day-one-rebuild-2026-12-29/'
M=list(csv.DictReader(open(B+'MESSAGE-MAP.csv')))
W=[json.loads(l) for l in open(B+'WORDS-COMPLETE.jsonl')]
admin=re.compile(r"filing|outreach|website|lawyer|usage|email|subscription|post|licensing|pinned|account|billing|sign|teaser|audit|step 4|full run|full combine|security|disclos|secrecy|prior art|naming|grant|pitch|records|nda|claims|catch-up|bundle|inventorship|privacy|legal|patent|uspto|orcid|trade secret|unfiled work|missing|parts", re.I)
n=0
for i,m in enumerate(M):
    if i==2633: continue
    if m['invention'].strip()=='ALL whole portfolio' and m['category'] in ('design change/fix','invention idea'):
        if admin.search(m['note']): continue
        n+=1
        print(i, m['id'], m['time_pt'][:10], m['category'][:6], '|', m['note'][:35], '|', W[i]['text'].replace('\n',' ')[:230])
print('count',n)
