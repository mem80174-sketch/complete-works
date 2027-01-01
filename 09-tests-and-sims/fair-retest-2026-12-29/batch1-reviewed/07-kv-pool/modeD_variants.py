# Supplementary: give Mode D a fairer shot with several weightings of count, age and sharers.
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open('kv3.py').read(); exec(src[:src.index('R={}')])
class V(Heat):
    def __init__(s,c,w): super().__init__(c,'v'); s.w=w
    def score(s,k,t):
        n,last,sh=s.d[k]; a,b,c=s.w
        return ((1+n)**a)*((1+bin(sh).count('1'))**b)/((1+t-last)**c)
R={}
for name in ('conversation_trace','toolagent_trace'):
    tr=[json.loads(l) for l in open(f'../data/{name}.jsonl')]
    R[name]={str(w):run(tr,V(20000,w)) for w in ((0.5,0.5,1),(1,0.25,1),(2,1,1),(0.25,0.25,1))}
    print(name,R[name],flush=True)
json.dump(R,open('variants.json','w'),indent=1)
