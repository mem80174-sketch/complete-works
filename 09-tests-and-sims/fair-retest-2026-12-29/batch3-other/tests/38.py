import json, math
o={}
# getter area multiplier from hex comb
for depth_ratio in (1,3,5): print('comb depth/width',depth_ratio,'area x',1+4*depth_ratio)
print(json.dumps(o,default=float))
