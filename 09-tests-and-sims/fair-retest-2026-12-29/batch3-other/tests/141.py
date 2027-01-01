import json, math
o={}
print('ideal diode loss W',10*10*0.005,'silicon',7.0)
hr=4*5.67e-8*310**3
print('radiation W/m2K',round(hr,1),'black vs bare at 20K',round(0.85*hr*20))
print('two independent 5% latches',0.05**2,'with 10% shared',round(0.1*0.05+0.9*0.0025,4))
print('polarization stacking x2')
print(json.dumps(o,default=float))
