import json, math
import numpy as np
o={}
g=9.81; M=25000.0; GM=1.0; Tn=4.0; wn=2*math.pi/Tn
K=M*g*GM; I=K/wn**2; zeta=0.05; C=2*zeta*I*wn
H=9000.0; Tmax=18810.0
dt=0.005; tend=400; n=int(tend/dt)
rng=np.random.default_rng(7)
# irregular beam sea: sum of 60 components, Pierson-Moskowitz shape, peak period Tp
def sea(Tp, scale):
    w=np.linspace(0.4,3.2,80)
    wp=2*math.pi/Tp
    S=(w**-5)*np.exp(-1.25*(wp/w)**4)
    dw=w[1]-w[0]
    a=np.sqrt(2*S*dw)
    ph=rng.uniform(0,2*math.pi,len(w))
    t=np.arange(n)*dt
    x=np.zeros(n)
    for ai,wi,pi in zip(a,w,ph): x+=ai*np.sin(wi*t+pi)
    x/=np.std(x)
    return x*scale
class Gyro:
    def __init__(s,gain,gate=0.0):
        s.phi=0.0; s.gain=gain; s.gate=gate; s.on=0
    def step(s,rate):
        act = abs(rate)>s.gate
        pr = (-s.gain*rate if act else 0.0) - 0.3*s.phi
        lim=Tmax/H
        pr=max(-lim,min(lim,pr))
        if abs(s.phi+pr*dt)>math.radians(70) and pr*s.phi>0: pr=0.0
        s.phi+=pr*dt
        if act: s.on+=1
        return H*pr*math.cos(s.phi)
def single(F,gain=0.0):
    th=w=0.0; gy=Gyro(gain) if gain else None
    rec=np.zeros(n); acc=np.zeros(n)
    for i in range(n):
        G=gy.step(w) if gy else 0.0
        a=(F[i]-K*th-C*w+G)/I
        w+=a*dt; th+=w*dt; rec[i]=th
        acc[i]=a*1.0 + g*math.sin(th)   # lateral accel felt 1 m above roll center
    k=int(60/dt)
    return rec[k:],acc[k:]
def two(F,h,r,cd,gain=0.0,gate=0.0,keep_gm=False,sway=0.0,fi=0.7):
    mi=fi*M; mo=M-mi
    # outer shell inertia about O: shell mass at radius ~1.6 m plus added mass share
    Io=(1-fi)*I*1.5
    Ii=fi*I*0.8 + mi*r*r   # inner inertia about support axis
    # outer stiffness: locked GM=1; free, inner weight acts at axis r above inner CG
    GMo = GM if keep_gm else GM-fi*r
    Ko=M*g*GMo
    Ki=mi*g*r
    # axis h above O. inner CG offset: x = h*th - r*ti (same sign convention)
    m12=-mi*h*r
    A11=Io+mi*h*h; A22=Ii
    det=A11*A22-m12*m12
    Co=C*math.sqrt(max(Ko,1)/K)
    c=cd*2*math.sqrt(Ki*Ii)
    th=w=ti=wi=0.0
    gy=Gyro(gain,gate) if gain else None
    rec=np.zeros(n); sh=np.zeros(n); acc=np.zeros(n); pw=0.0
    for i in range(n):
        G=gy.step(wi) if gy else 0.0
        d=c*(w-wi)
        f1=F[i]-Ko*th-Co*w-d
        # sway acceleration of the hull, proportional to wave slope
        ax=sway*F[i]/K*g
        f2=-Ki*ti+d+G+mi*r*ax
        ao=(A22*f1-m12*f2)/det; ai=(A11*f2-m12*f1)/det
        w+=ao*dt; th+=w*dt; wi+=ai*dt; ti+=wi*dt
        rec[i]=ti; sh[i]=th
        acc[i]=h*ao - r*ai + g*math.sin(ti) + ax
        if i>60/dt: pw+=c*(w-wi)**2
    k=int(60/dt)
    return rec[k:],sh[k:],acc[k:],pw/(n-k),GMo
rms=lambda x: float(np.sqrt(np.mean(x**2)))
deg=lambda x: math.degrees(rms(x))
# validation: resonant sine
tt=np.arange(n)*dt
Fs=math.radians(10)*2*zeta*K*np.sin(wn*tt)
b,_=single(Fs)
o['validation_resonant_peak_deg_expected10']=float(np.degrees(np.max(np.abs(b))))
results={}
for Tp in (4.0,6.0,8.0):
    F=sea(Tp, 0.035*K)
    b,ba=single(F)
    best=None
    for gain in (5,10,20,40,80):
        gg,ga=single(F,gain)
        red=1-rms(gg)/rms(b)
        if best is None or red>best[0]: best=(red,gain,gg,ga)
    red,gain,gg,ga=best
    R={'bare_rms_deg':deg(b),'gyro_rms_deg':deg(gg),'gyro_reduction_pct':100*red,'gyro_gain':gain,'gyro_lat_acc':rms(ga),'bare_lat_acc':rms(ba)}
    cases=[]
    for h in (0.0,0.5,1.0):
      for r in (0.2,0.4,0.6):
        for keep in (False,True):
          bestc=None
          for cd in (0.02,0.1,0.3):
            x,s,ac,pw,GMo=two(F,h,r,cd,gain,0.01,keep)
            if bestc is None or rms(x)<bestc[0]: bestc=(rms(x),cd,x,s,ac,pw,GMo)
          _,cd,x,s,ac,pw,GMo=bestc
          cases.append(dict(h=h,r=r,keep_gm=keep,cd=cd,GMo=round(GMo,2),inner_rms=round(deg(x),3),shell_rms=round(deg(s),2),rel_peak=round(float(np.degrees(np.max(np.abs(s-x)))),1),lat_acc=round(rms(ac),3),damper_W=round(pw,1)))
    R['cases']=cases
    # sway sensitivity on a mid case
    x,s,ac,pw,GMo=two(F,0.5,0.4,0.1,gain,0.01,True,sway=1.0)
    R['sway_case_inner_rms']=deg(x)
    x,s,ac,pw,GMo=two(F,0.5,0.4,0.1,0.0,0.0,True)
    R['no_gyro_mid_inner_rms']=deg(x)
    results[str(Tp)]=R
o['seas']=results
# volume: inner section that only needs limited relative roll
o['hex_in_circle_full_rotation']=3*math.sqrt(3)/2/math.pi
# submerged hull
D=5.0; disp=math.pi*(D/2)**2*1026
o['sub_steel_share_200m']=4833/disp
for Tp in (12,14,16,20):
    z=max(200,(g*Tp**2/(2*math.pi))*math.log(100)/(2*math.pi))
    o[f'depth_rule_T{Tp}']=z
    # scale shell thickness roughly with pressure for yield-limited, and buckling scales as p^0.4
    o[f'steel_share_T{Tp}_yield_scaled']=4833/disp*(z/200)
    o[f'steel_share_T{Tp}_buckling_scaled']=4833/disp*(z/200)**0.4
print(json.dumps(o,indent=1))
