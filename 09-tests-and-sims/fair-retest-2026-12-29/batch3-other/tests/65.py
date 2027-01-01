import json, math
o={}
import math
for r,rpm in ((21,4),(38,3),(21,3),(38,4)):
    w=rpm*2*math.pi/60; print(r,rpm,round(w*w*r/9.81,3),'g')
# spin-up energy for 6 modules of 20 t
m=120000; r=30; w=3.5*2*math.pi/60
print('spin energy MJ',round(0.5*m*(w*r)**2/1e6,1),'spoke tension kN per module',round(20000*w*w*r/1e3))
print(json.dumps(o,default=float))
