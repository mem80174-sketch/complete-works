import json, math
o={}
# vibration harvest from 1 kg at 10 Hz, 1 mm
import math
E=0.5*1*(2*math.pi*10*0.001)**2
print('J per cycle',round(E,5),'W at 10% capture',round(E*10*0.1,4))
print(json.dumps(o,default=float))
