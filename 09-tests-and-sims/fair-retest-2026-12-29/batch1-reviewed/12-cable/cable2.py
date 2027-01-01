import json, os, math
os.chdir(os.path.dirname(os.path.abspath(__file__)))
L,W,H=12.03,2.35,2.69
R={'container_m3':L*W*H}
vol={}
for aisle in (0.0,0.6,0.9):
  for util in (0.6,0.8):
    env=L*(W-aisle)*H
    # standard 42U racks 0.6 x 1.2 x 2.0, 0.81 m3 equipment (filing middle)
    nr=int(L//0.6); std=nr*0.81
    # high density racks filling the same envelope with the same utilization
    vol[f'aisle{aisle}_util{util}']=dict(standard_racks=std,superunit_box=env*util,dense_rack_same_envelope=env*util,superunit_vs_standard=env*util/std)
R['volume']=vol
# cable loss: 424 W over 2 m at 48 V, copper 1.72e-8
P=424.; V=48.; I=P/V; rho=1.72e-8
c={}
for mm2 in (2.5,4,6,10):
    Rl=rho*2*2.0/(mm2*1e-6); c[str(mm2)]=dict(loss_W=I*I*Rl,share=I*I*Rl/P)
R['dc_cable_2m']=c
R['heat_moved_outside_W']={str(e):P*(1/e-1) for e in (0.90,0.93,0.96)}
json.dump(R,open('results.json','w'),indent=1); print(json.dumps(R,indent=1))
