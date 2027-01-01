# Graphite side-wrap thickness test, 19 Nov 2026 (). Reads the saved tower model (read-only); writes only ck/graphite.json.
import sys, json, math, numpy as np
sys.path.insert(0,"/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-redo-2026-11-18")
sys.path.insert(0,"/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19")
import mlib
G=mlib.load; M=G["M"]; SHAPE=G["SHAPE"]
# Panasonic PGS datasheet (a-b plane k W/mK, density g/cm3, thickness tolerance um); 35 and 75 um interpolated (not catalog sizes)
PGS={10:(1950,2.13,None),17:(1850,2.10,5),25:(1600,1.90,10),40:(1350,1.80,None),50:(1300,1.70,None),70:(1000,1.21,15),100:(700,0.85,30)}
def kt(t):
    if t in PGS: return PGS[t][0],PGS[t][1]
    xs=sorted(PGS); 
    for a,b in zip(xs,xs[1:]):
        if a<t<b: f=(t-a)/(b-a); return PGS[a][0]+f*(PGS[b][0]-PGS[a][0]), PGS[a][1]+f*(PGS[b][1]-PGS[a][1])
CASES={"worst":dict(kf=0.90,Rc=20.0,kz=10.0,bond_k=0.15),"middle":dict(kf=1.0,Rc=10.0,kz=15.0,bond_k=0.20),"best":dict(kf=1.0,Rc=5.0,kz=20.0,bond_k=0.50)}
P_mm=44.0; H_mm=2.0; A_mm2=P_mm*H_mm   # full perimeter of the 11x11 mm column x 2 mm tower height (as the saved media pass)
# calibrate the sheet path length so the saved 25 um sheet = 2.0 W/K in the middle case
c=CASES["middle"]; k25,_=kt(25); Rc_tot=c["Rc"]+25/(2*c["kz"]); gc=A_mm2/Rc_tot; gs_need=1/(1/2.0-1/gc)
L_eff_mm=k25*25e-6*P_mm/gs_need
def g_single(t,case):
    c=CASES[case]; k,_=kt(t); gc=A_mm2/(c["Rc"]+t/(2*c["kz"])); gs=k*c["kf"]*t*1e-6*P_mm/L_eff_mm; return 1/(1/gc+1/gs)
def g_laminate(n,t,case,bond_um=5.0):
    """n sheets of t um bonded with bond_um adhesive. Ladder: entry contact -> layer1; layer i <-> i+1 via bond + sheet through-plane; each layer -> sink via its sheet conductance."""
    c=CASES[case]; k,_=kt(t); gc=A_mm2/(c["Rc"]+t/(2*c["kz"])); gs=k*c["kf"]*t*1e-6*P_mm/L_eff_mm
    gb=A_mm2/(bond_um/c["bond_k"]+t/c["kz"])
    Gm=np.zeros((n+1,n+1)); q=np.zeros(n+1); q[0]=1.0     # node 0 = tower edge (1 W injected), nodes 1..n layers
    def link(i,j,g): Gm[i,i]+=g; Gm[j,j]+=g; Gm[i,j]-=g; Gm[j,i]-=g
    link(0,1,gc)
    for i in range(1,n): link(i,i+1,gb)
    for i in range(1,n+1): Gm[i,i]+=gs
    T=np.linalg.solve(Gm,q); return 1.0/T[0]
COOLS={"C1 today":"C1","C2 near":"C2","C3 future":"C3"}
def tower(g,cool,shape):
    cf=G["cool"](cool,shape); cf["g_side"]=g*SHAPE[shape]["side_mm"]/44.0; return M.ceiling(cf)
OPTS=[("single",t,1) for t in (25,35,50,75,100)]+[("catalog",t,1) for t in (40,70)]+[("laminate",25,2),("laminate",25,3),("laminate",17,4),("laminate",10,5)]
def thick(kind,t,n,bond_um=5.0): return t if n==1 else n*t+(n-1)*bond_um
COST_PER_CM2=10.63/(11.5*18.0)   # retail, 25 um sheet (EYG-S121803 qty-1 listing); thicker assumed same per area (A)
out=dict(L_eff_mm=L_eff_mm,cases=CASES,rows=[])
base={}
for case in CASES:
    for kind,t,n in OPTS:
        g=g_single(t,case) if n==1 else g_laminate(n,t,case)
        tt=thick(kind,t,n); k,rho=kt(t)
        mass_mg=rho*n*t*1e-4*A_mm2/100*1000    # g/cm3 * cm * cm2 -> g -> mg
        row=dict(case=case,kind=kind,t=t,n=n,total_um=tt,k_inplane=round(k,0),g=round(g,3),mass_mg=round(mass_mg,2),cost_usd=round(COST_PER_CM2*n*A_mm2/100,3))
        for lab,cl in COOLS.items:
            for sh in ("square","rect4"):
                W=tower(g,cl,sh); row[f"W|{lab}|{sh}"]=round(W,1)
        out["rows"].append(row)
# temperatures at fixed power (saved 25 um middle ceiling for each cooling class), square
mid25={lab:[r for r in out["rows"] if r["case"]=="middle" and r["kind"]=="single" and r["t"]==25][0][f"W|{lab}|square"] for lab in COOLS}
for r in out["rows"]:
    for lab in COOLS: r[f"T|{lab}"]=round(40+M.DT*mid25[lab]/r[f"W|{lab}|square"],1)
out["mid25"]=mid25; out["DT"]=M.DT
# no-wrap reference
out["nowrap"]={lab:round(tower(0.0,cl,"square"),1) for lab,cl in COOLS.items}
# top spreader foil (U3 use) - graphite sheet alone between top die and lid, Song spreading model of the group-1 race
import diamond_race as D
u=D.USES[[k for k in D.USES if k.startswith("U3")][0]]
out["topfoil"]=[]
for case in CASES:
    c=CASES[case]
    for t in (25,35,50,75,100):
        k,_=kt(t); R=D.song(k*c["kf"],c["kz"],t*1e-3,u["a"],u["b"],u["h"]); out["topfoil"].append(dict(case=case,t=t,R_KW=round(R,4),through_mm2KW=round(t/c["kz"],2)))
json.dump(out,open("ck/graphite.json","w"),indent=1)
print("L_eff",L_eff_mm, "mid25",mid25,"nowrap",out["nowrap"])
for r in out["rows"]:
    print(r["case"],r["kind"],r["t"],r["n"],r["total_um"],r["g"],r["W|C1 today|square"],r["W|C2 near|square"],r["W|C3 future|square"],r["W|C1 today|rect4"],r["T|C1 today"],r["mass_mg"],r["cost_usd"])
for x in out["topfoil"]: print(x)
