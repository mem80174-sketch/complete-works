import math, json, os
H=os.path.dirname(os.path.abspath(__file__))
I={k:v['v'] for k,v in json.load(open(H+'/inputs.json')).items()}
def save(name,o): json.dump(o,open(H+'/raw/'+name+'.json','w'),indent=1,default=float)
def load(name): return json.load(open(H+'/raw/'+name+'.json'))
def bisect(f,lo,hi,n=60):
    flo=f(lo)
    for _ in range(n):
        m=(lo+hi)/2; fm=f(m)
        if (fm>0)==(flo>0): lo,flo=m,fm
        else: hi=m
    return (lo+hi)/2
