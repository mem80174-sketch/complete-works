import json, math
o={}
import math
# hover power scales with mass^1.5 at fixed disk area; scale disk area with mass -> linear
for payload in (20,112.8):
    mtow=payload*56/20
    print(payload,'t payload, takeoff t',round(mtow),'power MW',round(14.7*mtow/56))
# energy per tonne-km: helicopter ~ 14.7 MW for 20 t at 250 km/h
print('heli kWh/t-km',round(14700/(20*250),2),'truck kWh/t-km',0.3)
# airship helium volume for 112.8 t payload, payload 30% of lift
print('airship m3',round(112800/0.3/1.05))
print(json.dumps(o,default=float))
