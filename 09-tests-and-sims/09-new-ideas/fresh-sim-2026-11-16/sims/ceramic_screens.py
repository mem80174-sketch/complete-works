#!/usr/bin/env python3
"""Ceramic pass + options-coverage quick screens (16 Nov 2026 PT). Reads the ceramic base runs and spreader_sim; runs quick screens:
 S1 base comparison with cost/yield (tiers_v6 pkg_cost formula, ceramic C_AREA/Y_BASE are ASSUMPTIONS)
 S2 extra spreaders / TIMs (anisotropic graphite, vapour chamber, liquid-metal TIM) on the same 3-D FV grid as spreader_sim
 S3 finer endpoint pitch (hybrid bonding 10 um) on the preferred Gen-2 Best T4 knobs
 S4 rugged/space/military thermal-cycling fatigue (Coffin-Manson exp 2 and Engelmaier as second method)
 S5 vented-case material (wall heat leak, mass, EMI)
Writes ../results/ceramic/screens.json"""
import os,json,math,sys
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl
H=os.path.dirname(os.path.abspath(__file__)); RC=os.path.join(H,"..","results",os.environ.get("CER_OUT","ceramic")); W=os.environ.get("PRISM_WORK",os.path.join(H,"..","work","prism-concept"))   # PRISM_WORK=../work-rngfix/prism-concept for the RNG-fixed rerun
B6=os.path.join(W,"base-v6","sims","base_v6.py"); R6=os.path.join(W,"base-v6","results")
b={"__file__":B6,"__name__":"b6"}; exec(compile(open(B6).read().split('\nif __name__=="__main__":')[0],B6,"exec"),b)
OUT={}
# ---------- S1 base comparison ----------
C_AREA={"B0opt":1.0,"B2":0.7,"B1":2.5,"C_AlN":1.2,"C_LTCC":0.9}            # A: ceramic values assumed (AlN blank $0.35-0.84/cm2 public listings; polish + thin-film RDL dominate)
C_AREA_RANGE={"C_AlN":(0.9,1.6),"C_LTCC":(0.7,1.2)}
Y_BASE={"B0opt":0.98,"B2":0.80,"B1":0.13,"C_AlN":0.82,"C_LTCC":0.78}       # A: AlN thin-film on polished small sheets; LTCC firing shrink (+-0.2-0.5 %) vs fine pitch
T_BASE={"B0opt":12,"B2":24,"B1":18,"C_AlN":24,"C_LTCC":18}                 # A: months to a qualified base line
def tiles(c,tier): kn=c["v6_knobs"]; return math.ceil(b["TIER_GPU_MM2"][tier]*kn["io_area_frac"]/50)+kn["around"]+1
def pkg_cost(c,tier,base,ca=None):
    a=b["TIER_PKG_MM"][tier][0]*b["TIER_PKG_MM"][tier][1]; n=tiles(c,tier); y=Y_BASE[base]*0.995**n
    return (a*(ca or C_AREA[base])*1.05+n*30*1.10)/y,y
src={"B2":(os.path.join(R6,"base_cells.json"),None),"B1":(os.path.join(R6,"variants","base_B1.json"),os.path.join(R6,"variants","base_B1_rack.json")),
     "B0opt":(os.path.join(R6,"variants","base_B0opt.json"),os.path.join(R6,"variants","base_B0opt_rack.json")),
     "C_AlN":(os.path.join(RC,"C_AlN.json"),None),"C_LTCC":(os.path.join(RC,"C_LTCC.json"),None),"C_AlN24":(os.path.join(RC,"C_AlN24.json"),None)}
BR_pref=json.load(open(os.path.join(R6,"board_tray_rack.json")))
S1={}
for nm,(p,pr) in src.items():
    if not os.path.exists(p): continue
    d=json.load(open(p)); br=json.load(open(pr)) if pr else (BR_pref if nm=="B2" else None); basek="C_AlN" if nm=="C_AlN24" else nm
    for k,c in d["cells"].items():
        tier=k.split("|")[2]; x=c["v6"]["P"]; cost,y=pkg_cost(c,tier,basek)
        rk=(d.get("racks",{}) or {}).get(k) or ((br or {}).get(k,{}).get("rack",{}) or {}).get("final")
        row=dict(TBs=x["delivered_TBs"],pkg_kW=x["pkg_kW_with_base"],yield_=round(y,3),cost_idx=round(cost),cost_per_TBs=round(cost/max(x["delivered_TBs"],1e-6),2),
                 rack_TBs_kW=(rk or {}).get("TBs_per_kW"),xNVL72=round((rk or {}).get("TBs_per_kW",0)/(1400/227),1) if rk else None,first_unit_months=max(T_BASE[basek],12)+6)
        if basek in C_AREA_RANGE: row["cost_per_TBs_range"]=[round(pkg_cost(c,tier,basek,ca)[0]/max(x["delivered_TBs"],1e-6),2) for ca in C_AREA_RANGE[basek]]
        S1.setdefault(k,{})[nm]=row
OUT["S1_base"]=S1
OUT["S1_link_pJ_ceiling"]={n:b["link_pJ"]("ceiling",base=n)["total"] for n in ("B2","B1","B0opt")}
b["BASEV"]["C_AlN"]=dict(b["BASEV"]["B0opt"],attach_dB=1.5,wg_dB=1.0); OUT["S1_link_pJ_ceiling"]["C_AlN/C_LTCC (bridge routing, 1.5 dB attach)"]=b["link_pJ"]("ceiling",base="C_AlN")["total"]
# ---------- S2 extra spreaders / TIMs (anisotropic FV, same grid/assumptions as spreader_sim) ----------
A=dict(L_mm=10.0,hot_mm=1.0,q_bg=1.0,q_hot=3.0,die_t=0.3,k_si=130.0,tim2_t=0.05,tim2_k=4.0)
def fv(L,h,dx=0.1):
    n=int(A["L_mm"]/2/dx); zs=[]
    for t,kz,kx in L:
        m=max(1,int(round(t/(0.05 if t<=0.3 else 0.125)))); zs+=[(t/m,kz,kx)]*m
    nz=len(zs); N=n*n*nz; idx=lambda i,j,l:(l*n+j)*n+i; r=[];cc=[];v=[];q=np.zeros(N); dm=dx*1e-3; Af=dm*dm
    for l,(dz,kz,kx) in enumerate(zs):
        dzm=dz*1e-3
        for j in range(n):
            for i in range(n):
                p=idx(i,j,l); dg=0.0
                for ii,jj in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                    if 0<=ii<n and 0<=jj<n: G=kx*dzm; r.append(p);cc.append(idx(ii,jj,l));v.append(-G);dg+=G
                for l2 in (l-1,l+1):
                    if 0<=l2<nz: d2,kz2,_=zs[l2]; G=Af/(dzm/2/kz+d2*1e-3/2/kz2); r.append(p);cc.append(idx(i,j,l2));v.append(-G);dg+=G
                if l==nz-1: dg+=Af/(dzm/2/kz+1/h)
                if l==0: x=(i+.5)*dx;y=(j+.5)*dx; q[p]=(A["q_hot"] if x<.5 and y<.5 else A["q_bg"])*1e6*Af
                r.append(p);cc.append(p);v.append(dg)
    T=spl.spsolve(sp.csr_matrix((v,(r,cc)),shape=(N,N)),q); top=T[:n*n].reshape(n,n); return round(float(top.max()),2)
die=(A["die_t"],A["k_si"],A["k_si"]); tim2=(0.05,4.0,4.0)
CASES={"Cu lid + indium TIM1 (reference)":[die,(0.10,80,80),(1.5,390,390),tim2],
       "Cu lid + liquid-metal TIM1 (25 um, k 30, A)":[die,(0.025,30,30),(1.5,390,390),tim2],
       "Pyrolytic graphite 1.0 mm (kxy 1500, kz 10, A)":[die,(0.02,50,50),(1.0,10,1500),tim2],
       "Vapour chamber 1.5 mm (kxy 5000, kz 200 eff, A)":[die,(0.05,4,4),(1.5,200,5000),tim2],
       "Vapour chamber 1.5 mm + indium TIM1":[die,(0.10,80,80),(1.5,200,5000),tim2],
       "CVD diamond 0.5 mm direct solder":[die,(0.02,50,50),(0.5,1500,1500),tim2],
       "Bare die + liquid-metal TIM to cold plate":[die,(0.025,30,30)],
       "Embedded die microchannels (cold plate h on die back, no TIM, A)":[die]}
S2={}
for h in (30000.0,100000.0):
    for nm,L in CASES.items():
        S2[f"{nm} | h={int(h)}"]=fv(L,h); print("S2",h,nm,S2[f"{nm} | h={int(h)}"],flush=True)
OUT["S2_spreaders_extra_peak_C"]=S2
# ---------- S3 finer endpoint pitch ----------
pc=json.load(open(os.path.join(R6,"base_cells.json")))["cells"]["Gen-2|Best|T4 Hyperscale"]; kn=dict(pc["v6_knobs"]); ep_p=kn.pop("endpoint_pitch_um"); ep_f=kn.pop("io_area_frac")
K,f,gW,cap=b["run"]("Gen-2","Best","T4 Hyperscale",kn)
S3={}
for p in (40,30,20,10):
    for fi in (0.15,0.25,0.35,0.5):
        bc=b["base_check"]("T4 Hyperscale","ceiling",K,f,(p,fi)); S3[f"{p}um|{fi}"]=dict(delivered=bc["P"]["delivered_TBs"],built=bc["P"]["TBs"],cap=bc["P"]["endpoint_cap_TBs"],W_mm2=bc["P"]["endpoint_W_mm2"],kW=bc["P"]["pkg_kW_with_base"])
OUT["S3_endpoint_pitch_GEN2_BEST_T4"]=dict(chosen=f"{ep_p}um|{ep_f}",rows=S3,note="same towers as the fresh preferred cell; no refit for the base-watt cap (screen only)")
print("S3",json.dumps(S3)[:600])
# ---------- S4 rugged fatigue ----------
CTE={"Si":2.6,"glass (B2, tuned)":3.5,"AlN":4.5,"Si3N4":3.0,"LTCC":5.8,"alumina/HTCC":7.0,"organic ABF core":15.0,"FR-4/organic board":17.0}
def cm(da,dT,dnp=15.0,hgt=0.03): return (dnp*da*1e-6*dT/hgt)          # shear strain proxy
def engel(dg,Tm,f=1.0): c=-0.442-6e-4*Tm+1.74e-2*math.log(1+f); return 0.5*(dg/(2*0.325))**(1/c)
S4={}
for nm,a in CTE.items():
    if nm in ("Si","FR-4/organic board"): continue
    da=max(abs(a-CTE["Si"]),0.5)                                          # A: 0.5 ppm floor (local mismatch, underfill)
    db=max(abs(CTE["FR-4/organic board"]-a),0.5)
    row={}
    for env,dT,Tm,fq in (("data-centre 0-40 K swing (A: 20 K)",20,60,24),("military -55..125 C (180 K)",180,35,1),("LEO space -40..85 C (125 K)",125,22,15)):
        s1=cm(da,dT); s2=cm(db,dT,dnp=40.0,hgt=0.4)
        row[env]=dict(die_to_base_CM_rel=None,die_strain=round(s1,5),pkg_to_board_strain=round(s2,5),Nf_die_engel=engel(s1,Tm,fq),Nf_board_engel=engel(s2,Tm,fq))
    S4[nm]=row
ref=S4["organic ABF core"]
for nm,row in S4.items():
    for env,r in row.items():
        r["die_life_vs_organic_CM"]=round((ref[env]["die_strain"]/r["die_strain"])**2,1)
        r["die_life_vs_organic_Engel"]=round(r["Nf_die_engel"]/ref[env]["Nf_die_engel"],1)
        r["board_life_vs_organic_CM"]=round((ref[env]["pkg_to_board_strain"]/r["pkg_to_board_strain"])**2,2)
        r["board_life_vs_organic_Engel"]=round(r["Nf_board_engel"]/ref[env]["Nf_board_engel"],2)
OUT["S4_fatigue"]=dict(assumptions="die DNP 15 mm, 30 um underfilled micro-bump (A); package-to-board DNP 40 mm, 0.4 mm BGA (A); 0.5 ppm/K floor; Coffin-Manson exponent 2; Engelmaier c(Tm,f), eps_f 0.325",rows=S4)
# ---------- S5 vented-case material ----------
MAT={"Aluminium 6061 (2 mm)":dict(rho=2.70,k=167,usd_kg=(4,8),emi="yes (conductive)",Tmax=150,KIc=29,us="Yes (US rolling mills; alumina 71 % imported, USGS)"),
     "Steel (1 mm)":dict(rho=7.85,k=50,usd_kg=(1,3),emi="yes",Tmax=400,KIc=50,us="Yes"),
     "Polycarbonate / PEEK (3 mm)":dict(rho=1.2,k=0.2,usd_kg=(3,90),emi="no (needs coating)",Tmax=120,KIc=2.5,us="Yes"),
     "Alumina 96 % (2 mm)":dict(rho=3.75,k=25,usd_kg=(20,80),emi="no (needs metallising)",Tmax=1500,KIc=3.5,us="Partial (CoorsTek US; bauxite >75 % imported)"),
     "AlN (2 mm)":dict(rho=3.3,k=170,usd_kg=(200,600),emi="no",Tmax=1000,KIc=3.0,us="Partial (CoorsTek; powder mostly Japan)"),
     "Si3N4 (2 mm)":dict(rho=3.2,k=85,usd_kg=(300,1000),emi="no",Tmax=1200,KIc=6.5,us="Partial"),
     "SiC/SiC CMC (2 mm)":dict(rho=2.7,k=15,usd_kg=(2000,10000),emi="partly",Tmax=1300,KIc=25,us="Yes (GE Aerospace Huntsville AL; NGS Japan)"),
     "Silica fibre heat-shield tile (10 mm)":dict(rho=0.14,k=0.05,usd_kg=(200,2000),emi="no",Tmax=1260,KIc=0.1,us="Yes (A)")}
area=0.6; dT=15.0; hin=hout=10.0; tray_kW=126.5   # A: tray enclosure 0.6 m2 skin, 15 K inside-outside; Gen-2 Best T4 per-package wall kW from base-v6
S5={}
for nm,m in MAT.items():
    t=float(nm.split("(")[-1].split(" mm")[0])*1e-3; U=1/(1/hin+t/m["k"]+1/hout); Q=U*area*dT
    S5[nm]=dict(wall_leak_W=round(Q,1),leak_pct_of_tray=round(Q/(tray_kW*1000)*100,4),mass_kg=round(m["rho"]*1000*area*t,2),
                cost_usd=[round(m["rho"]*1000*area*t*c) for c in m["usd_kg"]],emi=m["emi"],Tmax_C=m["Tmax"],toughness=m["KIc"],us=m["us"])
OUT["S5_case_material"]=dict(assumptions=dict(area_m2=area,dT_K=dT,h_in=hin,h_out=hout,tray_kW=tray_kW,note="vented case: heat leaves with the coolant/air stream, the skin only leaks"),rows=S5)
json.dump(OUT,open(os.path.join(RC,"screens.json"),"w"),indent=1); print("done")
