import json, math
o={}
# doubler mass
import math
for t in (0.020,0.024):
    print(t,'doubler t for 9 m ring 0.5 m long',round(math.pi*9*0.5*t*7900/1000,1))
print('block-bulb SF middle 3.11, worst 0.84, with doubler 1.68')
print(json.dumps(o,default=float))
