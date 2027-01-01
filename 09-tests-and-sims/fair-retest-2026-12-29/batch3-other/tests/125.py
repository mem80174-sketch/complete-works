import json, math
o={}
# Beyond Gravity flexible TPS: 13 mm felt 1.27-1.65 kg/m2, fabric 0.51, aramid 0.28, coating 0.03-0.12, rated 1500 C
felt=(1.27+1.65)/2/13
def comm(mm): return felt*mm+0.51+0.28+0.15
print('commercial 20 mm',round(comm(20),2),'30 mm',round(comm(30),2),'40 mm',round(comm(40),2))
print('filed 20 mm layup 4.96 vs rigid 12; vs commercial 20 mm',round(4.96/comm(20),2))
# shielding per areal mass from filed proxies
for n,m,s in (('Al+PE',3.93,24.0),('C',6.76,41.4),('M',9.65,49.7),('P',15.8,60.4)): print(n,'SPE % per g/cm2',round(s/m,2))
import math
for n,m,s in (('Al+PE',3.93,24.0),('C',6.76,41.4),('M',9.65,49.7),('P',15.8,60.4)): print(n,'attenuation per g/cm2',round(-math.log(1-s/100)/m,4))
print(json.dumps(o,default=float))
