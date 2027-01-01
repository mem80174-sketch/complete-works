import json, math
o={}
# return pack mass fraction: heat shield + parachute typically 20-30% of capsule
for f in (0.2,0.3): print(f,'launch cost of return pack per 1000 kg spider $k',round(1000*f*3140/1e3))
print(json.dumps(o,default=float))
