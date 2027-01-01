import json, math, runpy, io, contextlib
import numpy as np
src=open(__file__.replace('04b_vessel_sway.py','04_vessel.py')).read().split('# validation: resonant sine')[0].replace('+ g*math.sin(ti) + ax','+ g*math.sin(ti) - ax')
ns={}; exec(src,ns)
g=ns['g']; K=ns['K']; two=ns['two']; single=ns['single']; sea=ns['sea']; deg=ns['deg']; rms=ns['rms']; dt=ns['dt']
o={}
for Tp in (4.0,6.0,8.0):
    F=sea(Tp,0.035*K)
    k=int(60/dt)
    slope=F[k:]/K
    o[f'T{Tp}_wave_slope_rms_deg']=deg(slope)
    b,ba=single(F); gg,ga=single(F,20)
    # felt lateral acceleration relative to apparent gravity when hull sways with the wave
    ax=slope*g
    o[f'T{Tp}_gyro_rms']=deg(gg)
    o[f'T{Tp}_gyro_felt_acc_with_sway']=rms(ga-ax)
    o[f'T{Tp}_bare_felt_acc_with_sway']=rms(ba-ax)
    for r in (0.2,0.4,0.6):
      for cd in (0.02,0.1,0.3):
        x,s,ac,pw,GMo=two(F,0.5,r,cd,20,0.01,True,sway=1.0)
        o[f'T{Tp}_r{r}_cd{cd}']=dict(inner=round(deg(x),2),rel_to_apparent=round(deg(x-slope),2),felt=round(rms(ac),3))
    x,s,ac,pw,GMo=two(F,0.5,0.4,0.1,0,0,True,sway=1.0)
    o[f'T{Tp}_nogyro_sway']=round(deg(x),2)
    # gyro on shell instead
print(json.dumps(o,indent=1))
