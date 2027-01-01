import json,sys
sys.path.insert(0,'.')
from fsearch import search
checks=json.load(open(sys.argv[1]))
out=[]
for c in checks:
    line=[c['id'], c['label']]
    print('##', c['id'], c['label'])
    for term in c['terms']:
        res=search(term, None, width=80)
        hits=[f"{n:02d}({k})" for n,k,_ in res]
        print('   ', term, '->', ', '.join(hits) if hits else 'no hit in any of the 61')
        for n,k,ex in res[:3]:
            print('        ', f"{n:02d}:", ex[0][:200])
