import json, math
o={}
# Nurse-Saul maturity: rate ~ (T+10)
for T in (20,40,60): print(T,'C relative cure rate',round((T+10)/30,2))
# heat needed for 0.1 m slab
print('kWh/m2 to warm 0.1 m by 30 K',round(0.1*2400*0.9*30/3600,2))
# laser heating 1 kW
print('hours per m2 at 1 kW laser',round(0.1*2400*0.9*30/3600,2))
print(json.dumps(o,default=float))
