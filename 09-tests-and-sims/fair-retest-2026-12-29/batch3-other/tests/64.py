import json, math
o={}
# gecko pad shear ~ 10-100 kPa
for s in (10e3,50e3): print(s/1e3,'kPa, 100 cm2 holds N',s*0.01)
# lunar night 354 h dormancy
for w in (0.5,2,10): print(w,'W dormancy kWh per lunar night',round(w*354/1000,2))
print(json.dumps(o,default=float))
