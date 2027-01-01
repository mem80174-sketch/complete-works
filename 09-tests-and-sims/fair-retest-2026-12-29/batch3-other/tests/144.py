import json, math
o={}
print('lock fix',1e-3*(1-0.999)*(1-0.9)*12*365*10)
# hidden fault unavailability ~ lambda*T/2
lam=0.5/8760
for h in (8760,730): print(h,'h check interval unavailability',round(lam*h/2,3))
print(json.dumps(o,default=float))
