#!/usr/bin/env python3
"""Lawyer-package simulations (enablement support). Engineering estimates, simple models, ASSUMPTION-tagged.
Reuses ../../verification (link, timing, crosstalk) and ../../prism_materials.py (thermal ladder), ../../prism_lineup.json.
the conception: 0/1 short/long prism split (common bit short), top latching storage (hold-until-changed, deskew),
per-layer colour, hybrid shaft-to-edge route, latch-coordinated laser gating. Everything else = implementation options."""
import json, os, sys, math, contextlib, io
import numpy as np
from scipy.special import erfc
import scipy.sparse as sp, scipy.sparse.linalg as spl
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE=os.path.dirname(os.path.abspath(__file__)); PC=os.path.abspath(os.path.join(HERE,"..","..")); VER=os.path.join(PC,"verification")
sys.path.insert(0,VER); sys.path.insert(0,PC)
sys.path.insert(0,'/workspace/legal/09-new-ideas/prism-concept/lawyer-package/v3'); from sandbox import load  # 16 Nov fix: never import originals (side effects)
S,M=load('simulate','prism_materials')
SIM=json.load(open(os.path.join(VER,"sim_results.json"))); LU=json.load(open(os.path.join(PC,"prism_lineup.json")))
OUT={}
# ---------- A. link margin and BER per lineup model ----------
LIMIT=17.0  # dBm per-lane launch ceiling used by redesign.link ('feasible' if p95 worst lane <= 17 dBm)
A=[]
for r in LU["rows"]:
    m=LIMIT-r["worst_dBm"]; q=S.Q_MEM*10**(m/10)        # thermal-noise-limited: Q linear in received power
    A.append(dict(model=f'{r["gen"]} {r["level"]} {r["line"]}',bits=r["bits"],worst_lane_dBm=r["worst_dBm"],margin_dB=round(m,2),
                  BER_at_design=1e-12,BER_with_margin=float(f"{S.ber_from_q(q):.1e}") if q<40 else "<1e-300"))
OUT["A_link"]=A
# ---------- B. colour-channel crosstalk (existing MC) ----------
OUT["B_crosstalk_dB_penalty"]={k:v for k,v in SIM["xt"].items()}
# ---------- C. latency / deskew ----------
H=775e-6; n_g=2.0; c=299792458
OUT["C_latency"]=dict(optical_transit_ps=round(H*n_g/c*1e12,2),fold_path_extra_ps_p99_9=round(SIM["timing"]["unequalised 0/1 only"]["p99.9"],1),
    bit_period_ps={str(g):round(1e3/g,1) for g in (16,17,18)},skew_fraction_of_UI_p99_9={k:round(v,3) for k,v in SIM["timing"]["unequalised 0/1 only"].items() if k.startswith("frac_of_1")},
    note="Unequal 0/1 paths: p99.9 skew 19.4 ps = 31-35 % of a 16-18 Gb/s bit -> fits inside one UI, so the top latch can deskew on the next clock edge.")
# ---------- D. receiverless top latch: can the photodiode charge the latch node in one bit? ----------
D={}
for C_fF in (1,2,5,10,40):
    for P_dBm in (-10,-5,0):
        I=0.8*1e-3*10**(P_dBm/10)                                # ASSUMPTION responsivity 0.8 A/W (Ge, O-band)
        t=C_fF*1e-15*0.4/I*1e12                                   # ps to swing 0.4 V
        D[f"{C_fF} fF @ {P_dBm} dBm"]=dict(t_ps=round(t,1),fits_18G_UI=bool(t<0.5*55.6))
OUT["D_latch_charge_time"]=D
# ---------- E. on-top hotspot: 2-D finite-difference cross-section (x along die, z through layers) ----------
def hotspot(q_hot, q_avg=0.75, tower_W=230.0, top_R=13.0, int_R=13.0, w_hot=1.0, width=12.0, dx=0.1):
    """Planar 2-D (conservative: less spreading than 3-D). Layers (thickness mm, k W/mK): GPU Si 0.1; cooling die Si 0.3 (coolant sink
    h=1/int_R mm2K/W spread over it); bond; tower base Si 0.05; 16 x (bond R 0.84 mm2K/W + DRAM Si 0.035); top sink R'' top_R.
    Units mm, W/mm2, K. Hotspot strip w_hot centred."""
    layers=[("gpu",0.1,0.148),("cool",0.3,0.148),("base",0.05,0.148)]+[(f"d{i}",0.035,0.148) for i in range(16)]
    nx=int(width/dx); nz=len(layers); N=nx*nz; G=sp.lil_matrix((N,N)); b=np.zeros(N)
    idx=lambda i,j: j*nx+i
    Rb=0.84   # mm2K/W hybrid bond interface (RIF scaled: 0.00694 K/W x 121 mm2)
    x=(np.arange(nx)+0.5)*dx-width/2
    for j,(nm,t,k) in enumerate(layers):
        for i in range(nx):
            p=idx(i,j)
            if i<nx-1: g=k*t/dx; G[p,p]+=g; q2=idx(i+1,j); G[q2,q2]+=g; G[p,q2]-=g; G[q2,p]-=g      # lateral (per mm depth)
            if j<nz-1:
                t2,k2=layers[j+1][1],layers[j+1][2]; R=t/(2*k)+t2/(2*k2)+(Rb if j>=1 else 0.84)
                g=dx/R; q2=idx(i,j+1); G[p,p]+=g; G[q2,q2]+=g; G[p,q2]-=g; G[q2,p]-=g
            if nm=="gpu": b[p]+=(q_hot if abs(x[i])<=w_hot/2 else q_avg)*dx
            if nm=="cool": G[p,p]+=dx/int_R
            if nm.startswith("d"): b[p]+=tower_W/121.0/16*dx
            if nm=="d15": G[p,p]+=dx/top_R
            if nm=="gpu": G[p,p]+=dx/700.0                       # weak bottom path through bumps/substrate (ASSUMPTION 700 mm2K/W)
    T=spl.spsolve(G.tocsr(),b).reshape(nz,nx)
    return float(T[0].max()), float(T[3:].max()), float(T[3:,:5].mean())
E={}
for qh in (0.75,5,10,14.6,20):
    for intR in (13.0,6.0,3.0):
        g,d,_=hotspot(qh,int_R=intR); E[f"{qh} W/mm2, cooling die {intR} mm2K/W"]=dict(gpu_rise_K=round(g,1),dram_rise_K=round(d,1),gpu_ok=g<=65,dram_ok=d<=45)
OUT["E_hotspot_2D"]=E
# ---------- F. mechanical: CTE stress and warpage ----------
CTE=dict(Si=2.6,Cu=17.0,LN_a=14.4,LN_c=7.5,SiN=3.3,diamond=1.0,SiO2=0.5)   # ppm/K (Si, LN: McMaster/J-STAGE sources; Cu 17: GT CAD; diamond E6; SiN, SiO2 ASSUMPTION typical)
Emod=dict(Si=130,Cu=120,LN=170,SiN=250,diamond=1050,SiO2=70); nu=dict(Si=0.28,Cu=0.34,LN=0.25,SiN=0.23,diamond=0.1,SiO2=0.17)   # GPa ASSUMPTION handbook-typical
def film_stress(f,fk,dT): return Emod[fk]/(1-nu[fk])*abs(CTE[f]-CTE["Si"])*1e-6*dT*1e3   # MPa, thin film on Si, biaxial
F={}
for f,fk in (("LN_a","LN"),("LN_c","LN"),("SiN","SiN"),("diamond","diamond"),("SiO2","SiO2")):
    F[f"{f} film on Si"]={"bond 250 C->25 C (dT 225 K) MPa":round(film_stress(f,fk,225)),"operating 40->85 C (dT 45 K) MPa":round(film_stress(f,fk,45))}
F["Cu TSV in Si (radial, Lame approx E_Si*da*dT/(2(1+nu)))"]={"anneal dT 225 K MPa":round(130e3*(17-2.6)*1e-6*225/(2*1.28)),"operating dT 45 K MPa":round(130e3*(17-2.6)*1e-6*45/(2*1.28))}
def stoney_warp_um(fk,f,tf_um,ts_um,dT,L_mm=12.8):
    Ef=Emod[fk]/(1-nu[fk]); Es=Emod["Si"]/(1-nu["Si"]); eps=abs(CTE[f]-CTE["Si"])*1e-6*dT
    kappa=6*Ef*tf_um*1e-6*eps/(Es*(ts_um*1e-6)**2); return kappa*(L_mm*1e-3)**2/8*1e6
F["warp of one 35 um DRAM die with 0.6 um x-cut TFLN layer, 45 K (um)"]=round(stoney_warp_um("LN","LN_a",0.6,35,45),2)
F["warp of same after 225 K bond cool-down (um)"]=round(stoney_warp_um("LN","LN_a",0.6,35,225),2)
F["warp, 0.6 um TFLN on 775 um full stack (bonded rigid), 225 K (um)"]=round(stoney_warp_um("LN","LN_a",0.6,775,225),4)
OUT["F_mechanical"]=F
# ---------- G. reliability: electromigration / power delivery / thermal cycling ----------
k_B=8.617e-5
def black_AF(Ea,Tu,Tt): return math.exp(Ea/k_B*(1/(Tu+273.15)-1/(Tt+273.15)))
Gd={}
AF=black_AF(0.9,85,130); Gd["Cu-Cu EM: test 1e5 A/cm2 @130 C MTTF 7,900 h (ECTC 2024) -> 85 C use, Ea 0.9 eV (ASSUMPTION)"]=dict(AF=round(AF,1),MTTF_years=round(7900*AF/8766,1))
rows=[]
for r in LU["rows"]:
    if r["line"]!="Private": continue
    I=r["instack_W"]/1.1                                         # ASSUMPTION 1.1 V supply into the tower
    for d_um,lab in ((5,"5 um TSV"),(10,"10 um TSV in cooling-die pin fin (Bakir)")):
        a=math.pi*(d_um*1e-4/2)**2; n=math.ceil(I/(1e5*a))*2       # x2 for return path, J<=1e5 A/cm2
        area_mm2=n*(4*d_um*1e-3)**2                               # ASSUMPTION pitch = 4x diameter
        rows.append(dict(model=f'{r["gen"]} {r["level"]} P',tower_W=r["instack_W"],amps=round(I),via=lab,vias_needed=n,area_mm2=round(area_mm2,1),pct_of_141mm2=round(100*area_mm2/140.8,1)))
Gd["power_delivery_per_tower"]=rows
# Norris-Landzberg style acceleration (solder exponents as placeholder; Cu-Cu bonds: no public exponent found)
def NL(dTt,dTf,ft,ff,Tmt,Tmf,n=1.9,m=1/3,Ea=0.122): return (dTt/dTf)**n*(ff/ft)**m*math.exp(Ea/k_B*(1/(Tmf+273.15)-1/(Tmt+273.15)))
Gd["thermal_cycling_AF (JESD22-A104 -40/125 vs field 40/85, 2 cycles/h test vs 4/day field; solder exponents, placeholder)"]=round(NL(165,45,48,4,125,85),1)
OUT["G_reliability"]=Gd
# ---------- H. yield vs tower height (known-good-die) ----------
Y={}
for N in (8,12,16,20):
    for yd in (0.99,0.995,0.999):
        for yb in (0.99,0.995,0.999):
            Y[f"{N} dies, die {yd}, bond {yb}"]=round(100*(yd**N)*(yb**N),1)       # N bond steps incl. base
OUT["H_yield_pct"]=Y
# ---------- I. coolant optical absorption + Fresnel ----------
alpha={"water 1311 nm":1.25,"water 1331 nm":1.6,"water 1550 nm":10.8}            # 1/cm, Hale & Querry 1973 (interp: 1300 1.11, 1320 1.38, 1340 1.83, 1540 11.83, 1560 9.67)
I={}
for k,a in alpha.items():
    for L_um in (50,150,300):
        I[f"{k}, {L_um} um gap"]=round(10*math.log10(math.e)*a*L_um*1e-4,3)
def fres(n1,n2): R=((n1-n2)/(n1+n2))**2; return round(-10*math.log10(1-R),2)
I["Fresnel Si(3.5)/water(1.32) per face, no AR, dB"]=fres(3.5,1.32)
I["Fresnel SiN(2.0)/water per face, dB"]=fres(2.0,1.32)
I["Fresnel glass(1.45)/water per face, dB"]=fres(1.45,1.32)
I["sealed index-matched Si or glass pillar through cavity (light never in fluid)"]=0.0
OUT["I_coolant_optics"]=I
# ---------- J. gating timing ----------
J={}
for rate in (16,17,18):
    ui=1e3/rate; J[f"{rate} Gb/s"]=dict(UI_ps=round(ui,1),window_32bit_ns=round(32*ui/1e3,2),SOA_gate_1ns_fraction_of_window=round(1.0/(32*ui/1e3),2),
        comb_wake_5us_in_bits=int(5e-6*rate*1e9))
J["note"]="Gate edge (~1 ns, ASSUMPTION) must land outside the data eye: gate opens >=1 window early, latch holds the last value while dark (the top latch). Comb-wide gating only for idle >=100 us (5 us wake)."
OUT["J_gating_timing"]=J
json.dump(OUT,open(os.path.join(HERE,"lawyer_sims_results.json"),"w"),indent=1,default=str)
# ---------- charts ----------
fig,ax=plt.subplots(2,2,figsize=(12,8))
labs=[a["model"].replace("Commercial","C").replace("Military","M").replace("Private","P") for a in A]
ax[0,0].barh(range(len(A)),[a["margin_dB"] for a in A],color="k"); ax[0,0].set_yticks(range(len(A))); ax[0,0].set_yticklabels(labs,fontsize=6); ax[0,0].invert_yaxis()
ax[0,0].axvline(3,ls="--",c="grey"); ax[0,0].set_xlabel("Optical link margin vs 17 dBm/lane limit (dB)"); ax[0,0].set_title("A. Link margin, all 18 lineup models")
ks=[k for k in E if "13.0" in k]; ax[0,1].plot([float(k.split()[0]) for k in ks],[E[k]["dram_rise_K"] for k in ks],"k-o",label="DRAM rise, die 13")
ks6=[k for k in E if " 3.0 " in k]; ax[0,1].plot([float(k.split()[0]) for k in ks6],[E[k]["dram_rise_K"] for k in ks6],"k--s",label="DRAM rise, die 3")
ax[0,1].plot([float(k.split()[0]) for k in ks],[E[k]["gpu_rise_K"] for k in ks],"k:^",label="GPU rise, die 13")
ax[0,1].plot([float(k.split()[0]) for k in ks6],[E[k]["gpu_rise_K"] for k in ks6],"k-.v",label="GPU rise, die 3")
ax[0,1].axhline(45,c="grey"); ax[0,1].axhline(65,c="grey",ls=":"); ax[0,1].set_xlabel("GPU hotspot under tower (W/mm², 1 mm strip)"); ax[0,1].set_ylabel("K above coolant"); ax[0,1].legend(fontsize=7); ax[0,1].set_title("E. On-top hotspot (2-D FD)")
ks=list(D); ax[1,0].barh(range(len(ks)),[D[k]["t_ps"] for k in ks],color=["k" if D[k]["fits_18G_UI"] else "w" for k in ks],edgecolor="k"); ax[1,0].set_xscale("log")
ax[1,0].axvline(27.8,ls="--",c="grey"); ax[1,0].set_yticks(range(len(ks))); ax[1,0].set_yticklabels(ks,fontsize=6); ax[1,0].set_xlabel("ps to swing latch 0.4 V (filled = fits half a UI at 18 Gb/s)"); ax[1,0].set_title("D. Receiverless top latch")
ks=[k for k in Y if k.startswith("16")]; ax[1,1].barh(range(len(ks)),[Y[k] for k in ks],color="k"); ax[1,1].set_yticks(range(len(ks))); ax[1,1].set_yticklabels(ks,fontsize=6); ax[1,1].set_xlabel("Stack yield %"); ax[1,1].set_title("H. 16-high stack yield (KGD)")
fig.suptitle("Lawyer package — enablement simulations (engineering estimates)",fontsize=10); fig.tight_layout(); fig.savefig(os.path.join(HERE,"figL-sims.png"),dpi=130)
print(json.dumps({k:OUT[k] for k in ("C_latency","E_hotspot_2D","F_mechanical","G_reliability","I_coolant_optics")},indent=1,default=str))
print("link margins",[(a["model"],a["margin_dB"]) for a in A])
print({k:v for k,v in D.items()})
print({k:v for k,v in Y.items() if k.startswith("16")})
