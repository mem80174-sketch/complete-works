import json, math
o={}
import math
ve=350*9.81
def prop(m,dv): return m*(math.exp(dv/ve)-1)
# mothership 100 t dry + 100 t cargo lands and relaunches empty
land=prop(200,700); up=prop(100,4100)
print('mothership land t',round(land),'relaunch t',round(up))
print('4 pods x 12.1 t',round(4*12.1))
print('pod propellant share',round(12.1/45.4,2))
print(json.dumps(o,default=float))
