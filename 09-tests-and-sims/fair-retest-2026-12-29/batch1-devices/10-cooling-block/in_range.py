# Corrected run: the first run used offset-strip and louver correlations far outside their fitted ranges.
# Here offset strip is limited to the Manglik-Bergles fitted range and compared with plain fins of the same geometry set.
import numpy as np, json, math, os, itertools
from scipy.optimize import brentq
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import importlib.util
src=open('block.py').read().split('geo=list')[0]
g={}; exec(src.replace("os.chdir(os.path.dirname(os.path.abspath(__file__)))",""),g)
perf,FL,at_pw=g['perf'],g['FL'],g['at_pw']
f=FL['water']
geos=[]
for S,t,H in itertools.product((0.5e-3,0.8e-3,1.0e-3,1.5e-3,2e-3),(0.06e-3,0.1e-3,0.15e-3,0.2e-3),(2e-3,3e-3,4e-3,6e-3,8e-3)):
    a=S/H; d=t/3e-3; gm=t/S
    if 0.134<=a<=0.997 and 0.012<=d<=0.048 and 0.041<=gm<=0.121: geos.append((S,t,H))
out={'n_geometries':len(geos)}
for P in (0.5,1,2,5,10):
    row={}
    for sh in ('plain','offset'):
        best=None
        for S,t,H in geos:
            r=at_pw(sh,f,S,t,H,P)
            if not r: continue
            n=0.063/(S+t); v=r[2]/(n*S*H); Dh=4*S*H*3e-3/(2*(S*3e-3+H*3e-3+t*H)+t*S); Re=f['rho']*v*Dh/f['mu']
            if sh=='offset' and not (120<=Re<=1e4): continue
            if best is None or r[0]<best[0]: best=(r[0],S,t,H,Re)
        row[sh]=best
    if row['offset']: row['ratio']=row['offset'][0]/row['plain'][0]
    out[str(P)]=row
json.dump(out,open('in_range.json','w'),indent=1); print(json.dumps(out,indent=1))
