import json,csv,re,os,collections
O='/workspace/legal/every-invention-audit-2026-12-29/'
L='/workspace/legal/'
D=L+'filings-rigor-review-2026-12-28/work/txt/'
F={int(r['#']):r for r in csv.DictReader(open(L+'filings-rigor-review-2026-12-28/FILINGS.csv'))}
E=[json.loads(l) for l in open(O+'work_entries.jsonl') if l.strip()]
def ex(p):
    for k,v in (('T/',D),('N/',L+'09-new-ideas/'),('S/',L+'trade-secrets-private/'),('L/',L)):
        if p.startswith(k): return v+p[2:]
    return p
bad=[]
for e in E:
    ev=[]
    for x in e['ev'].split(';'):
        x=x.strip()
        if not x: continue
        p=ex(x)
        f=re.sub(r':[0-9,\- ]+$','',p)
        if not os.path.exists(f): bad.append((e['name'],p))
        else:
            m=re.search(r':(\d+)',p[len(f):])
            if m and os.path.isfile(f):
                n=sum(1 for _ in open(f,errors='replace'))
                if int(m.group(1))>n: bad.append((e['name'],p+' beyond '+str(n)))
        ev.append(p)
    e['evx']='; '.join(ev)
    e['oldx']=ex(e['old']) if e['old'] else 'none found'
    if e['old'] and not os.path.exists(re.sub(r':[0-9,\- ]+$','',e['oldx'])): bad.append((e['name'],'OLD '+e['oldx']))
print('entries',len(E),'bad',bad)
names=[e['name'] for e in E]
print('dups',[n for n,c in collections.Counter(names).items() if c>1])
with open(O+'TEST-QUEUE.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['invention','family','status','claim_to_test','strongest_standard_alternative','old_test_code_path','testability'])
    for e in E: w.writerow([e['name'],e['fam'],e['st'],e['claim'],e['alt'],e['oldx'],e['how']])
with open(O+'EVIDENCE.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['id','invention','family','status','my_work_damage','outside_risk','depth','codes','application_numbers','filing_dates','test_finding','what_can_be_done','evidence'])
    for i,e in enumerate(E,1):
        fs=[F[k] for k in e['f']]
        w.writerow([i,e['name'],e['fam'],e['st'],e['sev'],e['risk'],e['dep'],'; '.join([r['Docket'] for r in fs]+([e['code']] if e['code'] else [])),'; '.join(r['Application'] for r in fs),'; '.join(r['Filing date'] for r in fs),e['test'],e['fix'],e['evx']])
used=set(k for e in E for k in e['f'])
print('unmapped filings',sorted(set(F)-used))
print(collections.Counter(e['st'] for e in E)); print(collections.Counter(e['sev'] for e in E)); print(collections.Counter(e['dep'] for e in E))
