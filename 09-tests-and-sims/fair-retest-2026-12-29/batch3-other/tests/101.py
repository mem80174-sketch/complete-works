import json, math
o={}
import math
AU=1.496e11
for au in (1,0.5,0.3): print(au,'km2 per TW at 30%',round(1e12/(1361/au**2*0.3)/1e6))
# beam diffraction from 0.5 AU away with 1 km aperture, 1 um laser
for D in (100,1000,10000):
    spot=1.22e-6/D*0.5*AU
    print(D,'m aperture spot km',round(spot/1e3))
# GEO microwave 2.45 GHz 1 km
print('GEO microwave spot km',round(1.22*0.122/1000*3.6e7/1e3,1))
print(json.dumps(o,default=float))
