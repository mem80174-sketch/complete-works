import json, math
o={}
import random, math
random.seed(2)
# A physical spoof shifts the true input. Channels with different time constants all see the same input.
# Only a reference or a challenge on the sensor electronics can catch it.
def catch(shift,noise,thr):
    c=0
    for _ in range(20000):
        if abs(shift+random.gauss(0,noise))>thr: c+=1
    return c/20000
for s in (0.1,0.3,0.5): print(s,'reference catch',round(catch(s,0.1,0.26),3))
print('false reject',round(catch(0,0.1,0.26),3))
print(json.dumps(o,default=float))
