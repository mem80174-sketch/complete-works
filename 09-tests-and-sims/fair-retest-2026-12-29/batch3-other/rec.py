import sys, json, subprocess
sys.path.insert(0,'/workspace/legal/fair-retest-2026-12-29/batch3-other')
from ledger import pre, done, D
def T(i,prereg,code):
    pre(i,prereg)
    p=D+f'tests/{i}.py'; open(p,'w').write(code.strip()+"\n")
    r=subprocess.run(['python3',p],capture_output=True,text=True,timeout=300)
    if r.returncode: print(r.stderr); raise SystemExit(1)
    o=json.loads(r.stdout); print(i,json.dumps(o)); return o
def R(i,name,v,res,base,detail,code=True):
    done(i,name,v,res,base,f'tests/{i}.py' if code else '',detail)
