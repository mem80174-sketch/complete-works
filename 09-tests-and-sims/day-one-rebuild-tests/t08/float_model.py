import json, math
import numpy as np
from core import *
mu0=4e-7*math.pi
F=I['float_filed']
O={}
def save(): json.dump(O,open(HERE+'/raw/float.json','w'),indent=1)

def lift(gap_mm,B0=0.45,lam=200,A=0.036):
    k=2*math.pi/(lam/1000); B=B0*math.exp(-k*gap_mm/1000)
    return 0.5*B*B/(2*mu0)*A
def eq_gap(m,**kw):
    return bisect(lambda g:lift(g,**kw)-m*9.81,0.1,500)
def kz(g,**kw): return (lift(g-0.1,**kw)-lift(g+0.1,**kw))/0.0002

# filed geometry
fl={}
for m in (2.5,4.0,6.0):
    g=eq_gap(m); fl[str(m)]=dict(eq_gap_mm=g,lift15=lift(15),lift35=lift(35),kz=kz(g),pull_down_to_25mm=lift(25)-m*9.81)
O['filed_magnets']=fl
# sized magnets: choose B0 so equilibrium is at the target gap
def sized(m,g,lam=200,A=0.036):
    B0=0.45*math.sqrt(m*9.81/lift(g,0.45,lam,A))
    return B0
# magnet mass estimate: Halbach thickness ~ lam/4 gives near-full field; scale thickness with B0
def magnet_mass(B0,lam=200,A=0.036,Br=1.3):
    k=2*math.pi/(lam/1000)
    x=B0/(Br*math.sqrt(2)*0.9)
    t=-math.log(max(1-x,1e-3))/k
    return A*t*7500, t
S={}
for m in (2.5,4.0,6.0):
  for g in (15,25,35):
    B0=sized(m,g); mm,t=magnet_mass(B0)
    k=kz(g,B0=B0)
    # Earnshaw: lateral instability stiffness ~ kz/2 per axis
    kxy=-k/2
    S[f'{m}_{g}']=dict(B0=B0,magnet_kg_each=mm,t_mm=t*1000,kz=k,kxy=kxy,pole_rad_s=math.sqrt(-kxy/m))
O['sized']=S

# closed loop simulation of the unstable lateral axis
def sim(m,g,dist=0.5,noise=2e-5,lam=200,seed=0,ff=False,T=4.0,dt=1e-3):
    B0=sized(m,g,lam); k=kz(g,B0=B0,lam=lam); ku=k/2
    w=math.sqrt(ku/m)
    Kp=3*ku; Kd=2*0.8*math.sqrt(2*ku*m)
    rng=np.random.default_rng(seed); x=1e-4; v=0.0; xp=x; vf=0
    Fs=[]; xs=[]
    # coil force constant from filed coil
    Bg=B0*math.exp(-2*math.pi*g/lam); kf=F['turns']*F['turn_m']/2*Bg*0.5
    for i in range(int(T/dt)):
        t=i*dt
        fd=dist*math.sin(2*math.pi*3*t)+0.3*dist*rng.standard_normal()
        meas=x+noise*rng.standard_normal()
        vf=0.9*vf+0.1*(meas-xp)/dt; xp=meas
        fc=-Kp*meas-Kd*vf
        if ff: fc-=dist*math.sin(2*math.pi*3*t)
        a=(ku*x+fd+fc)/m; v+=a*dt; x+=v*dt
        Fs.append(fc); xs.append(x)
    Fs=np.array(Fs[500:]); xs=np.array(xs[500:])
    Irms=np.sqrt(np.mean(Fs**2))/kf
    return dict(rms_um=float(np.std(xs)*1e6),F_rms=float(np.sqrt(np.mean(Fs**2))),kf=kf,I_rms=float(Irms),copper_W=float(Irms**2*F['coil_R']))
L={}
for m,g in ((3.0,17.5),(4.0,24),(5.25,30),(6.0,35)):
  for d in (0.2,0.5,1.0,2.0):
    L[f'{m}_{g}_{d}']=sim(m,g,d)
O['loop']=L
O['loop_ff']=sim(4.0,24,0.5,ff=True)
O['coil_copper']={str(c):L['4.0_24_0.5']['copper_W']/c for c in (1,2,4)}
# fan imbalance and reaction
O['fan_forces']=dict(imbalance_N=0.05*1e-4*(2*math.pi*25)**2, jet_N=RHO*0.03*3, torque_Nm=2/(2*math.pi*25))
save()

# wireless power: mutual inductance of two coaxial loops
def Mloop(r,z,n=400):
    th=(np.arange(n)+0.5)*2*np.pi/n
    return mu0*r*r*np.sum(np.cos(th)/np.sqrt(z*z+2*r*r*(1-np.cos(th))))*2*np.pi/n/2
def kcoup(r,z,a=0.004):
    Ls=mu0*r*(math.log(8*r/a)-2)
    return Mloop(r,z)/Ls
def wpt(g,r=0.075,Q=150,elec=0.90):
    k=kcoup(r,g/1000); U=k*Q; eta=U*U/(1+math.sqrt(1+U*U))**2
    return dict(k=float(k),link=float(eta),dc=float(eta*elec))
W={}
for g in (15,20,25,30,35):
  for e in (0.90,0.95,0.97):
    W[f'{g}_{e}']=wpt(g,elec=e)
O['wpt']=W
O['wpt_Q']={str(q):wpt(25,Q=q) for q in (50,100,150,300)}

# diamagnetic
def dia(chi,B,dBdz,V): return abs(chi)*B*dBdz*V/mu0
D={}
for nm,chi,rho in (('pyrolytic_graphite',4.5e-4,2200),('bismuth',1.66e-4,9780),('water',9.0e-6,1000)):
    V=0.036*0.005
    f=dia(chi,0.5,50,V)
    D[nm]=dict(force_N=f,self_weight_N=V*rho*9.81,net_N=f-V*rho*9.81,B_dBdz_to_float_self=rho*9.81*mu0/chi)
O['diamagnetic']=D

# fluid levitation: hydrostatic bearing / jet
Fl={}
m=4.0; Wt=m*9.81
for nm,rho,mu in (('water',1000,1e-3),('air',1.2,1.8e-5),('oil',870,0.03)):
    A=0.05; p=Wt/A
    for gap in (0.0001,0.001,0.005):
        # leakage through perimeter gap
        per=0.8; land=0.01
        Q=per*gap**3*p/(12*mu*land)
        Qmax=per*gap*math.sqrt(2*p/rho)
        Q=min(Q,Qmax)
        Fl[f'{nm}_{gap}']=dict(p_Pa=p,Q_Lps=Q*1000,pump_W=p*Q/0.5)
# jet levitation
for d in (0.05,0.1,0.2):
    A=math.pi*d*d/4; v=math.sqrt(Wt/(1000*A)); Q=v*A
    Fl[f'jet_{d}']=dict(v=v,Q_Lps=Q*1000,W=0.5*1000*Q*v*v/0.6)
# buoyancy
Fl['buoyant_volume_L']=m
# electrostatic / ionic wall
for E in (1e6,3e6,1e7):
    Fl[f'electrostatic_{E:g}']=dict(Pa=0.5*8.854e-12*E*E,N_on_0p05m2=0.5*8.854e-12*E*E*0.05)
# ferrofluid / magnetorheological: magnetic pressure
Fl['ferrofluid_pressure_Pa']=0.5*mu0*4e4*(1e5)
O['fluid']=Fl
save()

# accessories on the floating body
acc={}
for nm,dm,off in (('controller_on_facet',0.276,0.16),('flip_screen',0.5,0.12),('drone_perch',0.25,0.1),('two_controllers',0.552,0.16)):
    tq=dm*9.81*off; force=tq/0.2
    B0=sized(4.0,24); kf=F['turns']*F['turn_m']/2*B0*math.exp(-2*math.pi*24/200)*0.5
    kt=kz(24,B0=B0)*0.12**2/2
    acc[nm]=dict(torque_Nm=tq,trim_N=force,trim_W=(force/kf)**2*F['coil_R'],passive_tilt_deg=math.degrees(tq/kt),gap_shift_mm=eq_gap(4.0,B0=B0)-eq_gap(4.0+dm,B0=B0))
O['accessories']=acc
# soft land
O['soft_land']={str(g):dict(free_ms=math.sqrt(2*9.81*g/1000),PE_J=4*9.81*g/1000) for g in (15,25,35)}
# links
O['links']={'4k60_8bit':3840*2160*60*24/1e9,'4k120_8bit':3840*2160*120*24/1e9,'4k120_10bit':3840*2160*120*30/1e9,'4k144_10bit':3840*2160*144*30/1e9}
save()
for k,v in O.items(): print(k, json.dumps(v)[:900])
