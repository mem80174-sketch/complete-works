import json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE,'common'))
from system import *
r=cell(0.02,0,H,0.6,1850,5.0,nx=40,ny=50)
exact=(H/2)**2/(2*0.6)
g=cell(0.00112,100e-6,H,0.6,700,5.0,nx=40,ny=50)
g2=cell(0.00112,100e-6,H,0.6,700,5.0,nx=80,ny=100)
P=power(1)
v=dict(bare_error=abs(r['Tmax']-exact)/exact, balance_error=abs(g['balance']-1), grid_change=abs(g['Tmax']-g2['Tmax'])/g2['Tmax'],
  light_W=P['light']*Q, wired_fix_W=P['wired_fix']*Q, full_W=P['wired']*Q)
assert v['bare_error']<1e-3 and v['balance_error']<1e-8 and v['grid_change']<0.02
assert abs(v['light_W']-70.39)<0.05 and abs(v['wired_fix_W']-196.91)<0.05 and abs(v['full_W']-357.56)<0.05
json.dump(v, open(os.path.join(HERE,'raw','validation.json'),'w'), indent=1)
print(v)
