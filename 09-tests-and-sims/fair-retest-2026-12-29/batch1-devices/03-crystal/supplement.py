# Supplementary checks added after the first run, to give the design its most favorable fair reading.
import numpy as np, json, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
kw=0.6; mu=8.9e-4; cp=4180.0; rho=997.0
R={}
# Manifold: split each layer into 4 parallel segments, each 1/4 length and 1/4 flow
L=math.sqrt(858)*1e-3; P=1800; flow=P/(rho*cp*10)
man={}
for nl in (2,4,8):
  for g in (20e-6,50e-6,100e-6):
    Q=flow/nl/4; v=Q/(g*L); dp=12*mu*(L/4)*v/g**2
    man[f'n{nl}_gap{int(g*1e6)}']=dict(dp_kPa=dp/1e3,pump_W=dp*flow)
R['manifold_4_parallel']=man
# memory: only memory's own heat crosses the memory-side wall
qm=248/6/121; qd=qm/12
Rc=1e6/(8.235*kw/(2*50e-6))
R['memory_own_wall']={str(b):qm*Rc+sum(qd*b*i for i in range(1,13))+10 for b in (1.2,4.2)}
R['memory_own_wall_no_coolant_rise']={str(b):qm*Rc+sum(qd*b*i for i in range(1,13)) for b in (1.2,4.2)}
# gel spread thin over the package area
def slab(V_cm3,A_mm2,k,rhoc,Pb=180.0):
    A=A_mm2*1e-6; s=V_cm3*1e-6/A; n=100; dx=s/n; dt=0.2*dx*dx*rhoc/k
    T=np.zeros(n); t=0
    while t<60:
        fl=np.zeros(n+1); fl[0]=Pb/A; fl[1:-1]=k*(T[:-1]-T[1:])/dx
        T+=(fl[:-1]-fl[1:])*dt/(rhoc*dx); t+=dt
        if T[0]>20: break
    return dict(thickness_mm=s*1e3,seconds=t)
R['spread_buffer']={f'{V}cm3_on_{A}mm2':dict(gel=slab(V,A,0.484,4.18e6),copper=slab(V,A,400,3.45e6)) for V in (10,100) for A in (858,5773)}
json.dump(R,open('supplement.json','w'),indent=1); print(json.dumps(R,indent=1))
