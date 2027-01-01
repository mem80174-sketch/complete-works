import json, math
o={}
k,cp,rho,mu=0.0262,1006.0,1.177,1.846e-5
def regen(gap,L,u):
    h=7.54*k/(2*gap); ntu=2*h*L/(rho*u*gap*cp); return ntu/(1+ntu), 12*mu*u*L/gap**2
for g,L,u in ((2e-3,0.15,1.0),(1e-3,0.15,1.0),(2e-3,0.30,0.5),(3e-3,0.05,2.0)):
    e,dp=regen(g,L,u); print(g,L,u,round(e,3),round(dp,1))
import math
print('two crossing ridge sets worst/best',round(math.cos(math.pi/4),3))
print(json.dumps(o,default=float))
