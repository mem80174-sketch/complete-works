#!/usr/bin/env python3
"""parallel-env-angles extension + second-method checks (16-17 Nov 2026 PT). the ideas: sound 10:40/10:42 PM, vacuum 10:43,
radiator 10:44, place/climate 10:55, angles 11:08. Every value marked A is an assumption. Seed: EXT_SEED (default 1116106).
Writes ../results/ext_checks.json only."""
import os, json, math
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.environ.get("OUTDIR",os.path.join(H,"..","results")); os.makedirs(OUT,exist_ok=True)
SEED=int(os.environ.get("EXT_SEED","1116106")); rng=np.random.default_rng(SEED)
SIG=5.670374419e-8; d2r=math.pi/180; out={"seed":SEED}

# ---------- A. Prism turn: independent 3-D ray Monte Carlo (second method for angle_screen's 1-D average) + tolerance stack ----------
def fres(n1,n2,ci):           # unpolarised Fresnel reflectance, vectorised; ci = cos(incidence)
    s=n1*np.sqrt(np.clip(1-ci**2,0,1))/n2; tir=s>=1; ct=np.sqrt(np.clip(1-s**2,0,1))
    rs=((n1*ci-n2*ct)/(n1*ci+n2*ct))**2; rp=((n1*ct-n2*ci)/(n1*ct+n2*ci))**2; R=0.5*(rs+rp); R[tir]=1.0; return R
def turn_loss(n1,n2,k,w0=5.0,lam=1.31,N=200000,face_err_deg=0.0,rng=rng):
    """k reflections make a 90-deg turn; each face incidence 90-45/k on the axis. 3-D Gaussian angular spectrum (std = th0/2 per axis).
    Rays are propagated face to face with true vector reflection, so out-of-plane spread is included (the 1-D method ignores it)."""
    th0=lam/(math.pi*n1*w0); ax,ay=rng.normal(0,th0/2,N),rng.normal(0,th0/2,N)
    v=np.stack([np.sin(ax),np.sin(ay),np.ones(N)],1); v/=np.linalg.norm(v,axis=1)[:,None]
    T=np.ones(N); turn=0.0
    for j in range(k):
        inc=90-45/k; # face normal in x-z plane, rotated so the axial ray turns by 90/k
        # axial direction after previous turns: (sin(turn), 0, cos(turn)); face normal makes angle inc with it
        a=turn*d2r; d_ax=np.array([math.sin(a),0,math.cos(a)]); b=(turn+90/k)*d2r; d_out=np.array([math.sin(b),0,math.cos(b)])
        nrm=d_out-d_ax; nrm/=np.linalg.norm(nrm)
        if face_err_deg:
            e=rng.normal(0,face_err_deg*d2r); ca,sa=math.cos(e),math.sin(e); nrm=np.array([ca*nrm[0]+sa*nrm[2],0,-sa*nrm[0]+ca*nrm[2]])
        ci=np.abs(v@nrm); T*=fres(n1,n2,ci); v=v-2*(v@nrm)[:,None]*nrm[None,:]; turn+=90/k
    return float(-10*math.log10(max(T.mean,1e-12)))
cases=[("glass 45 air",1.447,1.0,1),("glass 45 vacuum",1.447,1.0,1),("glass 45 coolant1.29",1.447,1.29,1),("glass 2x67.5 air",1.447,1.0,2),
       ("glass 2x67.5 coolant1.29",1.447,1.29,2),("glass 2x67.5 water1.33",1.447,1.33,2),("glass 3x75 coolant1.29",1.447,1.29,3),
       ("Si 45 underfill1.50",3.48,1.50,1),("Si 45 oxide",3.48,1.447,1),("LN 45 underfill1.50",2.14,1.50,1),("SiN 45 oxide",1.99,1.447,1),("SiN 2x67.5 oxide",1.99,1.447,2)]
A={}
for nm,n1,n2,k in cases:
    A[nm]=dict(loss_dB_3D=round(turn_loss(n1,n2,k),3),crit_deg=round(math.degrees(math.asin(n2/n1)),2),face_inc=90-45/k,
               margin_deg=round(90-45/k-math.degrees(math.asin(n2/n1)),2),beam_half_angle_deg=round(math.degrees(1.31/(math.pi*n1*5.0)),2))
# tolerance stack (A): face angle sigma 0.3 deg (polished/etched facet), coolant index 1.27-1.31 (temperature, blend), beam w0 4.5-5.5 um
tol={}
for nm,n1,n2lo,n2hi,k in (("glass 2x67.5 coolant",1.447,1.27,1.31,2),("glass 45 air",1.447,1.0,1.0,1),("Si 45 underfill",3.48,1.45,1.60,1),("LN 47 underfill",2.14,1.45,1.60,1)):
    L=[]
    for i in range(300):
        n2=rng.uniform(n2lo,n2hi); w0=rng.uniform(4.5,5.5)
        L.append(turn_loss(n1,n2,k,w0=w0,N=4000,face_err_deg=0.3))
    L=np.array(L); tol[nm]=dict(median_dB=round(float(np.median(L)),3),p95_dB=round(float(np.percentile(L,95)),3),p99_dB=round(float(np.percentile(L,99)),3),max_dB=round(float(L.max),3))
out["prism_3D"]=A; out["prism_tolerance_MC"]=tol
# fan-out / tower tilt geometry: Rayleigh range of the 5 um-waist beam in glass, and extra path at tilt
zR=math.pi*5.0**2*1.447/1.31
out["fanout"]=dict(rayleigh_um_glass=round(zR,1),extra_path_pct={t:round(100*(1/math.cos(t*d2r)-1),2) for t in (0,5,10,15,20,30,45)},
   note="free-space hops longer than ~2 zR (~175 um) need a lens/taper whatever the tilt; tilt adds 1/cos path only")

# ---------- B. Radiator: second-method flux + package/rack areas + the-method stack ----------
def flux(Tc,eps,q_abs=150.0,sides=2): return sides*eps*SIG*(Tc+273.15)**4-q_abs
def planck_flux(Tc):          # numeric Planck integral (second method for sigma T^4), 0.5-200 um
    T=Tc+273.15; lam=np.linspace(0.5e-6,1000e-6,400000); h,c,k=6.62607015e-34,2.99792458e8,1.380649e-23
    B=2*math.pi*h*c**2/lam**5/(np.exp(h*c/(lam*k*T))-1); return float(np.trapezoid(B,lam))
chk={t:dict(sigmaT4=round(SIG*(t+273.15)**4,2),planck_numeric=round(planck_flux(t),2)) for t in (25,45,60,80,100)}
F={t:{e:round(flux(t,e),1) for e in (0.8,0.85,0.9,0.92,0.95)} for t in (25,40,45,60,80,95,105)}
# loads (A from model files): Gen-2 Best T4 pkg 83.15 kW (vent_sim SYS), Value T4 11.97 kW, T2 2 kW, project 1 MW rack (Best T4 103.1 TB/s per kW,
# FRESH-SIM §3), VR NVL72 227 kW / 1,400 TB/s (public datasheet). Radiator surface 5 K below loop outlet (A).
loads={"Gen-2 Best T4 package":83.15,"Gen-2 Value T4 package":11.97,"Gen-1/2 T2 workstation package":2.0,"project 1 MW rack (Best T4)":1000.0,"VR NVL72 rack (227 kW)":227.0}
area={n:{t:round(kw*1e3/flux(t,0.9),1) for t in (25,45,60,80,95,105)} for n,kw in loads.items}
# project-method stack vs plain radiator at the same loop temperature (45 C), Best T4 rack 1 MW
plain=dict(eps=0.9,eol=1.40,store=1.00,sun=1.027,fold=1.00)          # peak-sized, organic white paint EOL +40 %, +/-10 deg sun pointing error mid
the  =dict(eps=0.92,eol=1.15,store=1-0.161,sun=1.013,fold=1.00)      # ceramic coat (A eps .92, EOL +15 %), latch-predicted store mid of 13.6-18.7 %, edge-on +/-5 deg
def stack_area(kw,T,p): return kw*1e3/flux(T,p["eps"])*p["eol"]*p["store"]*p["sun"]*p["fold"]
stk={}
for T in (45,60,80,95):
    a0=stack_area(1000,45,plain); a1=stack_area(1000,T,the); stk[T]=dict(plain_45C_m2=round(a0,0),his_m2=round(a1,0),cut_pct=round(100*(1-a1/a0),1))
# TB/s per m2 of radiator: project space build (warm loop, TB/s per kW ~ baseline x 143.6/141.05, env_screen) vs NVL72 (both 45 C loop, A)
j_tbkw=103.1*143.57/141.05; nv=1400/227
tb_m2=dict(design_TBs_per_kW_space=round(j_tbkw,1),design_TBs_per_m2_45C=round(j_tbkw*flux(40,0.9)/1e3,1),nvl72_TBs_per_m2_45C=round(nv*flux(40,0.9)/1e3,2),
           ratio=round(j_tbkw/nv,1))
# mass (A): rigid deployable panel 4-8 kg/m2 incl. loop; PCM store 13-19 kg per MW (radiator_screen)
mass={T:dict(plain_t=[round(stk[45]["plain_45C_m2"]*m/1e3,1) for m in (4,8)],his_t=[round(stk[T]["his_m2"]*m/1e3,1) for m in (4,8)]) for T in (45,80)}
# variable-emissivity requirement, second method: hold loop T at idle fraction f -> eps_min = f*eps_max (linear in Q at fixed T, ignoring q_abs)
vare={f:round(0.9*f+150/(2*SIG*(318.15)**4)*(1-f),3) for f in (0.35,0.5,0.72)}
out["radiator"]=dict(planck_check=chk,flux_W_m2=F,area_m2=area,his_stack_vs_plain=stk,TBs_per_m2=tb_m2,mass_t=mass,eps_needed_at_idle_fraction=vare)

# ---------- C. Vacuum second checks ----------
def gap(e1,e2,T1=85,T2=60): return SIG*((T1+273.15)**4-(T2+273.15)**4)/(1/e1+1/e2-1)
out["vacuum"]=dict(air_1mm_25K=round(0.026*25/1e-3,0),aerogel_k0p015=round(0.015*25/1e-3,0),rad_bare_e0p9=round(gap(0.9,0.9),1),rad_black=round(gap(1,1),1),
   rad_lowe_0p03=round(gap(0.03,0.03),2),rad_lowe_0p05=round(gap(0.05,0.05),2),pressure_kN_m2=101.3,
   earth_vacuum_case_60C_e0p9_room25=round(0.9*SIG*((333.15)**4-(298.15)**4),0))
# ---------- D. Acoustic second checks ----------
def martin_h(D=1e-3,Hd=5.0,U=15.0,rD=(2.5,7.5)):     # Martin (1977) single round impinging jet, area-averaged, air 300 K
    nu,k,Pr=1.6e-5,0.026,0.71; Re=U*D/nu; out=[]
    for r in np.linspace(rD[0],rD[1],21):
        Dr=1/r; G=Dr*(1-1.1*Dr)/(1+0.1*(Hd-6)*Dr); Fre=2*Re**0.5*(1+0.005*Re**0.55)**0.5; out.append(G*Fre*Pr**0.42*k/D)
    return float(np.mean(out)), Re
jets={f"U{U}_D{D*1e3:g}mm":dict(h=round(martin_h(D,5,U)[0],0),Re=round(martin_h(D,5,U)[1],0),Wcm2_at45K=round(martin_h(D,5,U)[0]*45/1e4,2)) for U in (10,20,40) for D in (1e-3,2e-3)}
aom=dict(rise_ns_GaP_10um=round(0.66*10e-6/6320*1e9,2),rise_ns_TeO2_60um=round(0.66*60e-6/4200*1e9,1),NRZ_Gbps_from_rise_1ns=round(0.7/1.0,2))  # BW 0.35/tr; NRZ ~ 2xBW
# vibration vs alignment: lateral offset for 0.5 dB with 2.6 um mode radius; displacement of 0.5 g at 100-1000 Hz (rigid-body, A)
w=2.6; dx05=w*math.sqrt(math.log(10**0.05)); disp={f:round(0.5*9.81/(2*math.pi*f)**2*1e6,2) for f in (100,300,1000,3000)}
out["acoustic"]=dict(synthetic_jet_martin=jets,aom=aom,lateral_0p5dB_um=round(dx05,2),rigid_body_disp_um_0p5g=disp,
    pool_K_per_h_1MW_1000m3=round(1e6*3600/(1000*4.18e6),3))
json.dump(out,open(os.path.join(OUT,"ext_checks.json"),"w"),indent=1); print(json.dumps(out,indent=1))
