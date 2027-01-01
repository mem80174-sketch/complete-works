import json, math
o={}
import math
for leg,cm,cl in ((3.5,29.7,22.8),(4.5,24.3,18.6),(6,19.5,15)):
    print(leg,'breakeven Mars',round((cm+3.3)/leg,1),'Moon',round((cl+2.4)/leg,1))
def q(h,ang): r=0.65+h*math.tan(math.radians(ang)); return 1/(r*r)
print('Mars blast reduction',round(q(2.5,18)/q(18.5,18),1),'Moon',round(q(2.5,38)/q(18.5,38),1))
# if each parked ship needs its own catcher
print('one catcher per parked ship: mass ratio',round(27.6/4.5,1))
print(json.dumps(o,default=float))
