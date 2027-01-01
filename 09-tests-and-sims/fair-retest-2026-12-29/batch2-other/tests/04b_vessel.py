
import json, math
import numpy as np
o={}
g=9.81; M=25000; GM=1.0; T=4.0; wn=2*math.pi/T
K=M*g*GM; I=K/wn**2; zeta=0.05; C=2*zeta*I*wn
H=9000.0
F0=math.radians(15)*2*zeta*K
dt=0.002; n=int(200/dt)
def sim(mode, cd=0.0, gate=0.0, lever=1.0):
    two = mode in ('free','stack')
    Io=0.2*I; Ii=0.8*I; mi=0.8*M; Ki=mi*g*GM
    th=w=ti=wi=0.0; phi=0.0
    rec=[]; shell=[]; pw=0.0; cnt=0
    c=cd*C
    for s in range(n):
        t=s*dt
        tau=F0*math.sin(wn*t)
        G=0.0
        if mode in ('gyro','stack'):
            target = wi if two else w
            pr = (-target*20 - 0.5*phi) if abs(target)>gate else -0.5*phi
            pr=max(-2.0,min(2.0,pr))
            if abs(phi+pr*dt)>math.radians(70): pr=0
            phi+=pr*dt
            G=H*pr*math.cos(phi)
        if not two:
            a=(tau-K*th-C*w+G)/I
            w+=a*dt; th+=w*dt; occ=th
        else:
            d=c*(w-wi)
            # coupled: inner CG is GM below axis; axis moves with shell by lever
            # mass matrix coupling term mi*GM*lever
            m12=mi*GM*lever
            A11=Io+mi*lever**2; A22=Ii
            f1=tau-K*th-C*w-d
            f2=-Ki*ti+d+G
            det=A11*A22-m12*m12
            ao=(A22*f1-m12*f2)/det; ai=(A11*f2-m12*f1)/det
            w+=ao*dt; th+=w*dt; wi+=ai*dt; ti+=wi*dt; occ=ti
            if t>100: pw+=c*(w-wi)**2
        if t>100: rec.append(occ); shell.append(th); cnt+=1
    r=np.array(rec); sh=np.array(shell)
    return {'rms_deg':float(np.degrees(np.sqrt(np.mean(r**2)))),'peak_deg':float(np.degrees(np.max(np.abs(r)))),'shell_peak_deg':float(np.degrees(np.max(np.abs(sh)))),'damper_W':pw/cnt,'recaptured_W':0.5*pw/cnt}
o['bare']=sim('bare'); o['validation_bare_peak_err_pct']=100*(o['bare']['peak_deg']/15-1)
o['gyro']=sim('gyro')
for cd in [0.01,0.05,0.2,1.0]:
    o[f'free_damper_{cd}']=sim('free',cd)
o['free_damper_0.05_lever0']=sim('free',0.05,lever=0.0)
o['stack_0.05']=sim('stack',0.05,0.02)
o['stack_0.2']=sim('stack',0.2,0.02)
# sweep forcing frequency for the free case to find its own resonance
res=[]
for fr in [0.5,0.75,1.0,1.25,1.5,2.0,2.5]:
    wn_save=wn
    globals()['wn']=wn_save*fr
    res.append([fr, sim('free',0.05)['rms_deg'], sim('gyro')['rms_deg'], sim('bare')['rms_deg']])
    globals()['wn']=wn_save
o['freq_sweep [ratio, free0.05, gyro, bare]']=res
print(json.dumps(o,indent=1))
