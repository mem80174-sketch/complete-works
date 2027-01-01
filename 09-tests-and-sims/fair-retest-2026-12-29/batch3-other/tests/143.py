import json, math
o={}
# apartment wall heat transfer
for U in (2.0,0.5,0.3): print('U',U,'W through 30 m2 at 5K',U*30*5)
# thermosiphon driving pressure
print('thermosiphon Pa per 3 m at 10K',round(1000*0.0002*10*9.81*3))
print(json.dumps(o,default=float))
