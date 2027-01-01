import json, math
o={}
for p in (0.01,0.05):
    print(p,'two independent roots',p*p,'with 20% shared',round(0.2*p+0.8*p*p,4))
print(json.dumps(o,default=float))
