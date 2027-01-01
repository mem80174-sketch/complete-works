import json, math
o={}
import math
def rise(k,Rint,q=1e6,r=1e-3,t=0.5e-3):
    # spreading resistance approx 1/(2k r) for thick, scaled
    Rsp=1/(2*k*r)
    Q=q*math.pi*r*r
    return Q*Rsp+q*Rint
for R in (1e-8,1e-7,1e-6):
    d=rise(2200,1e-8); s=rise(1400,R)
    print(R,'diamond K',round(d,2),'seed K',round(s,2))
print('copper',round(rise(400,1e-8),2))
print(json.dumps(o,default=float))
