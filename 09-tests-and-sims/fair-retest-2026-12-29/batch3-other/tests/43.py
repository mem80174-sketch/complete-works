import json, math
o={}
import math, random
random.seed(1)
def peak(times,f0=1.0):
    best=0
    for k in range(1,400):
        f=k*0.01
        re=sum(math.cos(2*math.pi*f*t) for t in times); im=sum(math.sin(2*math.pi*f*t) for t in times)
        best=max(best,math.hypot(re,im)/len(times))
    return best
N=200
phi=(1+5**0.5)/2
reg=[i for i in range(N)]
gold=[i+0.3*((i*phi)%1-0.5) for i in range(N)]
rnd=[i+0.3*(random.random()-0.5) for i in range(N)]
print('regular',round(peak(reg),3),'golden',round(peak(gold),3),'random',round(peak(rnd),3))
print(json.dumps(o,default=float))
