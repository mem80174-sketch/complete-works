import json, math
o={}
room=40 # m3
# raise room O2 from 21% to 23% needs about 2% of volume
need=room*0.02*1000
print('liters O2 for +2 points',need,'hours at 5 L/min',round(need/5/60,1))
# gel pad 10 kg, 200 kJ/kg latent
print('gel kWh',round(10*200/3600,2))
print(json.dumps(o,default=float))
