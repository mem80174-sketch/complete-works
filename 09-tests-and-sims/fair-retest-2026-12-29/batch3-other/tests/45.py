import json, math
o={}
import math
n=1.46
print('max behind index at 45 deg',round(n*math.sin(math.radians(45)),3))
for nb in (1.0,1.38,1.5): print(nb,'critical angle',round(math.degrees(math.asin(min(1,nb/n))),1))
# evanescent depth
lam=1.55e-6; d=lam/(4*math.pi*math.sqrt((n*math.sin(math.radians(45)))**2-1))
print('evanescent depth um',round(d*1e6,2),'gap for 1e-6 leakage um',round(-math.log(1e-6)/2*d*1e6,1))
print(json.dumps(o,default=float))
