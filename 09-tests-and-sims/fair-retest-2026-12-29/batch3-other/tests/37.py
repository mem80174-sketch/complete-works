import json, math
o={}
for M in (1,4,6,8): print(M,'fusion success at 50% each',round(1-0.5**M,3))
for loss in (0.05,0.1,0.5):
    print(loss,'dB/element, 20 elements transmission',round(10**(-loss*20/10),3))
print(json.dumps(o,default=float))
