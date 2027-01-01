import json, math
o={}
print('waste launch $/kg',1670,'vs landfill disposal ~$1/kg')
# water for 1 mm rain over 1 km2 = 1000 m3
print('t of water for 1 mm on 1 km2',1000)
print('launch cost $B',round(1e6*1670/1e9,2))
# hydrostatic
print('MPa per 1 km',round(1000*9.81*1000/1e6,1))
# balloon lift for 20 km hose 0.1 m dia
v=math_v=3.1416*0.05**2*20000
print('water in 20 km 10 cm hose t',round(v),'helium m3',round(v*1000/0.08/1e6,1),'million at 20 km')
print(json.dumps(o,default=float))
