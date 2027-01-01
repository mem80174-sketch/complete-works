import csv, os, json, sys
D='/workspace/legal/fair-retest-2026-12-29/batch3-other/'
def pre(i,text):
    with open(D+'PREREG.md','a') as f: f.write(f'## {i}\n{text}\n\n')
def done(i,name,verdict,result,base,code,detail=None):
    p=D+'LEDGER.csv'
    rows=list(csv.reader(open(p))) if os.path.exists(p) else [['audit_id','name','verdict','result','baseline','code_path']]
    rows=[r for r in rows if r[0]!=str(i)]
    rows.append([str(i),name,verdict,result,base,code])
    with open(p,'w',newline='') as f: csv.writer(f).writerows(rows)
    os.makedirs(D+'checkpoints',exist_ok=True)
    json.dump(dict(id=i,name=name,verdict=verdict,result=result,baseline=base,code=code,detail=detail or []),open(D+f'checkpoints/{i}.json','w'),indent=1)
