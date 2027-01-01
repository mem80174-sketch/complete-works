import json, math
o={}
for isp,ref in ((350.8,380),(358.2,380),(364.9,380),(370,380)): print(isp,'vs 380',round(100*(isp/ref-1),1))
for isp in (282.8,303.9,318.4): print(isp,'vs 327',round(100*(isp/327-1),1))
# base drag saving relative to thrust
print('drag saved share of 8.76 MN thrust %',round(100*(748-164)/8760,1))
print('drag saved share of 12.8 MN',round(100*(748-164)/12830,1))
print(json.dumps(o,default=float))
