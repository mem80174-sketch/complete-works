import json, math
o={}
import math
def dv(add,isp=360): md=1800+add; return isp*9.81*math.log((md+2500+6000)/(md+2500))
b=dv(0)
for a in (200,260,490): print(a,'kg added, delta-v loss %',round(100*(1-dv(a)/b),1))
for p in (0.01,0.02): print(p,'two feeds',p*p)
# recharge
P=24*1361*0.3; print('kW',round(P/1e3,1),'hours for 30 kWh',round(30.3/(P/1e3),1))
print(json.dumps(o,default=float))
