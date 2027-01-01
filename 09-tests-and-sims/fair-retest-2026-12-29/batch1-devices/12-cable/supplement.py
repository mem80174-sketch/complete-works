# Supplementary: square rack with a central vertical bus, and a shallower rack.
import numpy as np, json, os, math
os.chdir(os.path.dirname(os.path.abspath(__file__)))
rng=np.random.default_rng(2); A=0.6; s=math.sqrt(A)
x=rng.uniform(-s/2,s/2,10**6); y=rng.uniform(-s/2,s/2,10**6)
R={'square_center_bus_mean':float(np.hypot(x,y).mean())}
R['circle_center_bus_mean']=2/3*math.sqrt(A/math.pi)
x=rng.uniform(-0.5,0.5,10**6); y=rng.uniform(0,0.6,10**6)
R['shallow_rack_1.0x0.6_back_center']=float(np.hypot(x,y).mean())
json.dump(R,open('supplement.json','w'),indent=1); print(R)
