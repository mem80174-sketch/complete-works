import json, math
o={}
import numpy as np
# 20 t boat, GM 1 m, roll period 4 s
M=20000; GM=1.0; Tn=4.0
K=M*9.81*GM; w=2*math.pi/Tn; I=K/w**2
o['stiffness_kNm_rad']=K/1000
o['gyro_torque_share_of_5deg']=13089/(K*math.radians(5))
def sim(amp,damp,gyro,gate=0.0):
    dt=0.005; th=0; om=0; E=0; H=0; mx=0; on=0
    c0=2*0.05*math.sqrt(K*I); cd=2*damp*math.sqrt(K*I)
    for i in range(int(200/dt)):
        t=i*dt
        F=K*math.radians(amp)*math.sin(w*t)
        tau=F-K*th-c0*om-cd*om
        if gyro and abs(om)>gate:
            g=max(-13089,min(13089,-2*0.15*math.sqrt(K*I)*om)); tau+=g; on+=dt
        H+=0.5*cd*om*om*dt
        om+=tau/I*dt; th+=om*dt
        if t>100: mx=max(mx,abs(th))
    return math.degrees(mx),H/200,on/200
for a in (1,2,4,8):
    n=sim(a,0,0); d=sim(a,0.05,0); g=sim(a,0,1); s=sim(a,0.05,1,0.05)
    o[f'a{a}']=dict(none=round(n[0],2),damper=round(d[0],2),gyro=round(g[0],2),stack=round(s[0],2),harvest_W=round(s[1]),gyro_on=round(s[2],2))
# moving mass needed for damper
o['moving_mass_t_for_5deg']=K*math.radians(5)/(9.81*1.5)/1000
print(json.dumps(o,default=float))
