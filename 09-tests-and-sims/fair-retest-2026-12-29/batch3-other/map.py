import csv, json, re
F=list(csv.DictReader(open('/workspace/legal/filings-rigor-review-2026-12-28/FILINGS.csv')))
app={f['Application']:int(f['#']) for f in F}
other={7,8,9,10,11,12,13,14,16,17,18,24,33,34,37,42,43,46,47,48,60}
E=list(csv.DictReader(open('/workspace/legal/every-invention-audit-2026-12-29/EVIDENCE.csv')))
Q={q['invention']:q for q in csv.DictReader(open('/workspace/legal/every-invention-audit-2026-12-29/TEST-QUEUE.csv'))}
rows=[]
for e in E:
    nums=[app.get(a.strip()) for a in e['application_numbers'].split(';') if a.strip()]
    q=Q.get(e['invention'],{})
    rows.append(dict(id=int(e['id']),name=e['invention'],family=e['family'],status=e['status'],rows=nums,codes=e['codes'],ev=e['evidence'],claim=q.get('claim_to_test',''),base=q.get('strongest_standard_alternative',''),old=q.get('old_test_code_path',''),test=q.get('testability',''),tf=e['test_finding']))
json.dump(rows,open('all.json','w'),indent=1)
for r in rows:
    if r['status']!='Filed': continue
    s=set(r['rows'])
    tag='OTHER' if s<=other else ('MINE' if not (s&other) else 'SPAN')
    print(tag,r['id'],r['rows'],r['family'][:14],'|',r['name'][:90],'|',r['test'][:30])
