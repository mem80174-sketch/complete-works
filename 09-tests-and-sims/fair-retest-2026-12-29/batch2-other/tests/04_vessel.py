
import json, math
import numpy as np
o={}
g=9.81; M=25000; GM=1.0; T=4.0; wn=2*math.pi/T
K=M*g*GM; I=K/wn**2; zeta=0.05; C=2*zeta*I*wn
H=9000.0
o['gyro_rotor_inertia_kgm2']=H/(9000*2*math.pi/60)
o['gyro_kinetic_MJ']=0.5*H*9000*2*math.pi/60/1e6
F0=math.radians(15)*2*zeta*K
dt=0.002; n=int(200/dt)
def sim(mode, cd=0.0, gate=0.0):
    # mode bare, gyro, free, stack
    two = mode in ('free','stack')
    Io=0.2*I if two else I; Ii=0.8*I
    # inner hull pendulum stiffness: same GM on inner mass
    Ki=0.8*K
    th=w=ti=wi=0.0; phi=0.0
    rec=[]; pw=0.0; cnt=0
    c=cd*C
    for s in range(n):
        t=s*dt
        tau=F0*math.sin(wn*t)
        G=0.0
        if mode in ('gyro','stack'):
            target = wi if two else w
            if abs(target)>gate:
                # precession rate proportional to roll rate, with centering
                pr=-target*20 - 0.5*phi
                pr=max(-2.0,min(2.0,pr))
                if abs(phi+pr*dt)>math.radians(70): pr=0
                phi+=pr*dt
                G=H*pr*math.cos(phi)
            else:
                pr=-0.5*phi; phi+=pr*dt; G=H*pr*math.cos(phi)
        if not two:
            a=(tau-K*th-C*w+G)/Io
            w+=a*dt; th+=w*dt; occ=th
        else:
            d=c*(w-wi)
            ao=(tau-K*th-C*w-d)/Io
            ai=(-Ki*ti+d+G)/Ii
            w+=ao*dt; th+=w*dt; wi+=ai*dt; ti+=wi*dt; occ=ti
            if t>100: pw+=c*(w-wi)**2
        if t>100: rec.append(occ); cnt+=1
    r=np.array(rec)
    return float(np.degrees(np.sqrt(np.mean(r**2)))), float(np.degrees(np.max(np.abs(r)))), pw/cnt
bare=sim('bare'); o['bare_rms_deg'],o['bare_peak_deg'],_=bare
o['validation_bare_peak_err_pct']=100*(bare[1]/15-1)
gy=sim('gyro'); o['gyro_rms_deg'],o['gyro_peak_deg'],_=gy
o['gyro_reduction_pct']=100*(1-gy[0]/bare[0])
for cd in [0.01,0.05,0.2,1.0]:
    f=sim('free',cd); o[f'free_inner_damper_{cd}']={'rms_deg':f[0],'peak_deg':f[1],'damper_W':f[2],'recaptured_W':0.5*f[2]}
st=sim('stack',0.2,0.02); o['stack_damper_0.2_gated_gyro']={'rms_deg':st[0],'peak_deg':st[1],'recaptured_W':0.5*st[2]}
st2=sim('stack',1.0,0.02); o['stack_damper_1.0_gated_gyro']={'rms_deg':st2[0],'peak_deg':st2[1],'recaptured_W':0.5*st2[2]}
o['seakeeper_operating_W']=[1250,2000]
# geometry: hexagon inscribed in circle
o['hex_area_over_circle']=3*math.sqrt(3)/2/math.pi
o['circle_area_over_square']=math.pi/4
o['hex_in_circle_over_square_envelope']=3*math.sqrt(3)/8
# submerged cargo hull 5 m diameter
D=5.0; disp=math.pi*(D/2)**2*1026
o['sub_displacement_kg_per_m']=disp
o['sub_hull_steel_share']=4833/disp
p=1026*g*200
o['pressure_200m_MPa']=p/1e6
t=0.0185
o['hoop_stress_MPa']=p*(D/2)/t/1e6
o['hoop_safety_factor_80ksi']=552e6/(p*(D/2)/t)
# Windenburg-Trilling interframe buckling
L=0.5
pcr=2.42*200e9*(t/D)**2.5/((1-0.3**2)**0.75*(L/D-0.45*(t/D)**0.5))
o['interframe_buckling_MPa']=pcr/1e6; o['interframe_sf']=pcr/p
# wetted area same volume: surface box half submerged vs cylinder
# surface hull: rectangular section B=2T, area A. girth = B+2T = 4T, A=2T^2
A=math.pi*(D/2)**2
Tt=math.sqrt(A/2); girth_surface=4*Tt
o['girth_submerged']=math.pi*D; o['girth_surface_box']=girth_surface
o['friction_area_ratio_sub_over_surface']=math.pi*D/girth_surface
# wave decay
for Tp in [10,14,20]:
    lam=g*Tp**2/(2*math.pi); o[f'wave_motion_left_200m_T{Tp}']=math.exp(-2*math.pi*200/lam)
print(json.dumps(o,indent=1))
