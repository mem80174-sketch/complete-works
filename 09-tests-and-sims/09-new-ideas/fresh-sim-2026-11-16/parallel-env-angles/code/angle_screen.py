#!/usr/bin/env python3
"""Angle sweep (project, 16 Nov 2026 11:08 PM: "").
Closed-form optics / flow / radiation for each angle, then every optical loss change or cooling change is pushed through the
RNG-fixed ceiling-v4 model (loss_cut offset; Rcav/Rtop scaling) to get package TB/s. All material values (A) unless cited.
Writes ../results/angle_screen.json"""
import os,json,math
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get("PRISM_WORK",os.path.join(H,"..","work-rngfix","prism-concept")); C4=os.path.join(W,"ceiling-v4","sims","ceiling_v4.py")
g={"__file__":C4,"__name__":"c4"}; exec(compile(open(C4).read().split('\nif __name__=="__main__":')[0],C4,"exec"),g)
KN=json.load(open(os.path.join(W,"ceiling-v4","results","ceiling_v4.json")))["results"]
out={}; d2r=math.pi/180
# ---------- 1. prism face: TIR with finite beam divergence ----------
def fresnel_R(n1,n2,th):
    s=n1*math.sin(th)/n2
    if s>=1: return 1.0
    ct=math.sqrt(1-s*s); ci=math.cos(th)
    rs=((n1*ci-n2*ct)/(n1*ci+n2*ct))**2; rp=((n1*ct-n2*ci)/(n1*ct+n2*ci))**2; return 0.5*(rs+rp)
def tir_loss_dB(n1,n2,alpha_deg,w0_um,lam_um):
    th0=lam_um/(math.pi*n1*w0_um)                       # 1/e^2 far-field half-angle inside the prism (rad)
    d=np.linspace(-3*th0,3*th0,2001); p=np.exp(-2*(d/th0)**2); p/=p.sum()
    R=sum(pi*fresnel_R(n1,n2,alpha_deg*d2r+di) for pi,di in zip(p,d)); return -10*math.log10(max(R,1e-12)), th0/d2r
MAT={"glass (n 1.447)":1.447,"SiN (n 1.99)":1.99,"LN (n 2.14, A)":2.14,"Si (n 3.48)":3.48}
BACK={"air/vacuum":1.0,"dielectric coolant (n 1.29, A)":1.29,"water coolant (n 1.33)":1.33,"oxide (n 1.447)":1.447,"underfill (n 1.50)":1.50}
MIRROR={"gold mirror coat (R 0.98, A)":0.98,"dielectric HR stack (R 0.995, A)":0.995}
LAM=1.31; prism=[]
for w0 in (5.0,20.0):                                    # 5 um = bare guided mode; 20 um = expanded/collimated beam (A)
  for k,inc in ((1,45.0),(2,67.5),(3,75.0)):             # k reflections make one 90 deg turn: incidence = 90 - 45/k
    for mn,n1 in MAT.items():
      for bn,n2 in BACK.items():
        L,div=tir_loss_dB(n1,n2,inc,w0,LAM); crit=math.degrees(math.asin(n2/n1)) if n2<n1 else None
        prism.append(dict(w0_um=w0,reflections=k,incidence=inc,material=mn,behind=bn,crit_deg=round(crit,1) if crit else None,
             margin_deg=round(inc-crit,1) if crit else None,beam_half_angle_deg=round(div,2),loss_dB_per_turn=round(k*L,3)))
    for mn,R in MIRROR.items(): prism.append(dict(w0_um=w0,reflections=k,incidence=inc,material=mn,behind="any",loss_dB_per_turn=round(-10*k*math.log10(R),3)))
out["prism"]=prism
# face-angle sweep, single reflection, glass and Si, 5 um beam (turn angle = 180 - 2*alpha; off-90 turns need tilted path)
out["face_sweep"]={f"{mn}|{bn}":{a:round(tir_loss_dB(n1,n2,a,5.0,LAM)[0],3) for a in (40,43,45,47,50,55,60,67.5,75)}
                   for mn,n1 in (("glass",1.447),("Si",3.48),("LN",2.14)) for bn,n2 in (("air",1.0),("coolant1.33",1.33),("oxide",1.447))}
# ---------- 2. beam entry angle (Gaussian mode overlap) and facet back-reflection ----------
ent={}
for w in (2.5,5.2):
  for lam in (1.31,1.55):
    th1=math.sqrt(math.log(10**0.1))*lam/(math.pi*w); th05=math.sqrt(math.log(10**0.05))*lam/(math.pi*w)
    back={a:round(10*math.log10(0.035)+10*math.log10(math.exp(-(math.pi*1.45*w*2*a*d2r/lam)**2)),1) for a in (0,4,6,8,10)}  # 3.5 % glass-air Fresnel x tilt overlap
    ent[f"w{w}|{lam}"]=dict(tilt_1dB_deg=round(th1/d2r,2),tilt_0p5dB_deg=round(th05/d2r,2),back_reflection_dB_vs_facet_angle=back)
out["entry"]=ent
# ---------- 3. latch detector incidence: Ge (n 4.2, A) with quarter-wave SiN AR at normal ----------
def ar_R(th_deg,n0=1.447,n1=2.0,n2=4.2,lam=1.31):
    th0=th_deg*d2r; res=[]
    for pol in "sp":
        s0=n0*math.sin(th0); c=[math.sqrt(1-(s0/n)**2) for n in (n0,n1,n2)]
        eta=[(n*ci if pol=="s" else n/ci) for n,ci in zip((n0,n1,n2),c)]
        dlt=2*math.pi*n1*(lam/(4*n1))*c[1]/lam
        M=np.array([[math.cos(dlt),1j*math.sin(dlt)/eta[1]],[1j*eta[1]*math.sin(dlt),math.cos(dlt)]])
        B,C=M@np.array([1,eta[2]]); r=(eta[0]*B-C)/(eta[0]*B+C); res.append(abs(r)**2)
    return 0.5*sum(res)
out["detector"]={a:dict(R_pct=round(100*ar_R(a),3),loss_dB=round(-10*math.log10(1-ar_R(a)),4)) for a in (0,5,8,10,15,20,30,40)}
# ---------- 4. model mapping: optical loss offset -> package TB/s ----------
def run(key,dloss=0.0,hmul=1.0):
    gen=key.split("|")[0]; K=dict(KN[key]["knobs"]); K["g1fixed"]=key.endswith("today"); K["loss_cut"]=K.get("loss_cut",0.0)+dloss
    base_cool=g["cool"]
    def cool2(name,*a):   # parallel-env-angles: pass shape arg through (merged model)
        c=dict(base_cool(name,*a))
        for r in ("Rcav","Rtop"):
            if r in c: c[r]=c[r]/hmul
        return c
    g["cool"]=cool2; g["_C"].clear()
    try: f=g["family"](gen,K)
    finally: g["cool"]=base_cool
    return round(f["P"]["n"]*f["P"]["TBs"],1) if f else None
KEYS=("Gen-1|today","Gen-2|near","Gen-2|ceiling")
out["loss_map"]={k:{d:run(k,dloss=d) for d in (-3.0,-2.0,-1.0,-0.5,-0.25,0.0,0.25,0.5)} for k in KEYS}; print("loss_map",out["loss_map"],flush=True)
# ---------- 5. cooling pin attack angle (2:1 oval pins vs equal-area round pin), equal pump power (A, crude; needs CFD) ----------
def pin_h(alpha_deg,a=2.0,b=1.0,cd0=0.6,cd90=1.6):
    s=math.sin(alpha_deg*d2r); D=math.sqrt((a*s)**2+(b*math.cos(alpha_deg*d2r))**2); Cd=cd0+(cd90-cd0)*s*s
    return D**-0.4*(Cd*D)**-0.2
hr=1.414**-0.4*(1.0*1.414)**-0.2
out["pin"]={a:round(pin_h(a)/hr,3) for a in (0,10,15,20,30,45,60,90)}
out["pin_map"]={k:{m:run(k,hmul=m) for m in (0.9,0.95,1.0,1.05,1.1,1.2)} for k in ("Gen-2|ceiling","Gen-2|near")}; print("pin_map",out["pin_map"],flush=True)
# ---------- 6. coolant branch angle (Murray minimum-work symmetric bifurcation) ----------
r0=1.0; r1=r0*2**(-1/3); out["branch"]=dict(murray_half_angle_deg=round(math.degrees(math.acos((r0**4+r1**4-r1**4)/(2*r0**2*r1**2))),1))
# ---------- 7. louvers / inlet angle: K = (1/(0.62*phi*cos th) - 1)^2, phi 0.8 free area (A); louver share of fan dp at 0 deg 20 % (A); fan = 6 % of IT for air workstation (A) ----------
K=lambda th:(1/(0.62*0.8*math.cos(th*d2r))-1)**2; K0=K(0)
out["louver"]={t:dict(K=round(K(t),2),fan_power_x=round(0.8+0.2*K(t)/K0,3),it_power_pct=round(6*(0.2*K(t)/K0-0.2),2)) for t in (0,10,15,20,30,45,60)}
# ---------- 8. space radiator panel sun angle and V-fold (two-sided, eps 0.9, 45 C, env 150 W/m2 as section 21; solar 1361, alpha_s 0.1 BOL / 0.25 EOL, A) ----------
sig=5.670e-8; T=318.15; emit=2*0.9*sig*T**4
rad={}
for asol in (0.10,0.25):
  for beta in (0,5,10,20,30,60,90):
    net=emit-150-asol*1361*math.sin(beta*d2r); rad[f"a{asol}|{beta}"]=dict(net_W_m2=round(net,1),area_x=round((emit-150)/net,3))
for phi in (180,150,120,90,60):
    F=1-math.sin(phi*d2r/2); net=0.9*sig*T**4*(1+(1-F))-150; rad[f"fold{phi}"]=dict(view_factor=round(F,3),net_W_m2=round(net,1),area_x=round((emit-150)/net,3))
out["radiator"]=rad
json.dump(out,open(os.path.join(os.environ.get("OUTDIR",os.path.join(H,"..","results")),"angle_screen.json"),"w"),indent=1); print("done")
