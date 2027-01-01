import json, math
o={}
gas=10.92/293.07/0.8
for d in (95,250,430): print(d,'$/m2/yr',round(d*gas,1),'1 ha $k',round(d*gas*1e4/1e3))
# calories: 2000 kcal/day, 5 kWh/m2/day, 1% edible
print('m2 per person',round(2000*4184/(5*3.6e6*0.01)))
print(json.dumps(o,default=float))
