#!/usr/bin/env python3
"""Ceramic pass (b): hot-spot spreaders. Method 1 = 3-D finite-volume steady conduction (quarter symmetry). Method 2 = two-stage analytic
spreading resistance (Song-Lee-Au 1994 closed form, die stage then spreader stage). All geometry/flux/TIM/cold-plate numbers are ASSUMPTIONS (A).
Writes ../results/ceramic/spreader_sim.json"""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl, json, math, os
H=os.path.dirname(os.path.abspath(__file__))
A=dict(L_mm=10.0,hot_mm=1.0,q_bg=1.0,q_hot=3.0,die_t=0.3,k_si=130.0,tim2_t=0.05,tim2_k=4.0,h_cp=30000.0,
       note="A: 10x10 mm cell of a big die, 1 W/mm2 background (model GPU_FLUX ~1), 1x1 mm hot spot at 3 W/mm2; die thinned to 0.3 mm; "
            "TIM2 50 um k=4 to a cold plate h=30,000 W/m2K (sensitivity 100,000 = jet impingement)")
# material: k W/mK, CTE ppm/K, TIM1 (t mm, k) allowed by CTE match (A), country notes in report
CASES={
 "bare die (no spreader)":            dict(k=None,t=0,tim1=None),
 "Cu lid 1.5 mm + polymer TIM1":      dict(k=390,t=1.5,tim1=(0.05,4.0),cte=17),
 "Cu lid 1.5 mm + indium TIM1":       dict(k=390,t=1.5,tim1=(0.10,80.0),cte=17),
 "AlN 1.0 mm direct solder":          dict(k=170,t=1.0,tim1=(0.02,50.0),cte=4.5),
 "AlN 0.5 mm insert direct solder":   dict(k=170,t=0.5,tim1=(0.02,50.0),cte=4.5),
 "AlN 1.0 mm high-grade (230)":       dict(k=230,t=1.0,tim1=(0.02,50.0),cte=4.5),
 "SiC 1.0 mm (poly, 270)":            dict(k=270,t=1.0,tim1=(0.02,50.0),cte=4.0),
 "Si3N4 1.0 mm":                      dict(k=85,t=1.0,tim1=(0.02,50.0),cte=3.0),
 "Alumina 1.0 mm":                    dict(k=25,t=1.0,tim1=(0.02,50.0),cte=7.0),
 "LTCC 1.0 mm (plain)":               dict(k=3.3,t=1.0,tim1=(0.02,50.0),cte=5.8),
 "LTCC 1.0 mm + Ag thermal vias (k_eff~25, A)": dict(k=25,t=1.0,tim1=(0.02,50.0),cte=5.8),
 "Glass 1.0 mm (reference)":          dict(k=1.1,t=1.0,tim1=(0.02,50.0),cte=3.5),
 "BeO 1.0 mm (toxic dust; reference only)": dict(k=260,t=1.0,tim1=(0.02,50.0),cte=7.5),
 "AlSiC 1.5 mm (metal-matrix)":       dict(k=180,t=1.5,tim1=(0.05,4.0),cte=7.5),
 "Cu-diamond 1.0 mm (composite)":     dict(k=600,t=1.0,tim1=(0.02,50.0),cte=6.0),
 "CVD diamond 0.5 mm":                dict(k=1500,t=0.5,tim1=(0.02,50.0),cte=1.0),
 "CVD diamond 0.3 mm on Cu 1.2 mm":   dict(k=None,t=0,tim1=(0.02,50.0),stack=[(0.3,1500),(1.2,390)],cte=1.0),
}
def layers(c):
    L=[("die",A["die_t"],A["k_si"])]
    if c.get("tim1"): L.append(("tim1",c["tim1"][0],c["tim1"][1]))
    if c.get("stack"): L+= [("spr%d"%i,t,k) for i,(t,k) in enumerate(c["stack"])]
    elif c["k"]: L.append(("spr",c["t"],c["k"]))
    L.append(("tim2",A["tim2_t"],A["tim2_k"])); return L
def fv(c,h,dx=0.1):
    n=int(A["L_mm"]/2/dx); zs=[]
    for nm,t,k in layers(c):
        m=max(1,int(round(t/(0.05 if t<=0.3 else 0.125)))); zs+= [(t/m,k)]*m
    nz=len(zs); N=n*n*nz; idx=lambda i,j,l:(l*n+j)*n+i
    rows=[];cols=[];vals=[];bvec=np.zeros(N); dxm=dx*1e-3; Af=dxm*dxm
    for l,(dz,k) in enumerate(zs):
        dzm=dz*1e-3
        for j in range(n):
            for i in range(n):
                p=idx(i,j,l); diag=0.0
                for (ii,jj) in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                    if 0<=ii<n and 0<=jj<n:
                        G=k*dzm*dxm/dxm; rows.append(p);cols.append(idx(ii,jj,l));vals.append(-G); diag+=G
                if l>0:
                    dz2,k2=zs[l-1]; G=Af/(dzm/2/k+dz2*1e-3/2/k2); rows.append(p);cols.append(idx(i,j,l-1));vals.append(-G); diag+=G
                else:
                    x=(i+0.5)*dx; y=(j+0.5)*dx; q=A["q_hot"] if (x<A["hot_mm"]/2 and y<A["hot_mm"]/2) else A["q_bg"]; bvec[p]+=q*1e6*Af
                if l<nz-1:
                    dz2,k2=zs[l+1]; G=Af/(dzm/2/k+dz2*1e-3/2/k2); rows.append(p);cols.append(idx(i,j,l+1));vals.append(-G); diag+=G
                else:
                    G=Af/(dzm/2/k+1/h); diag+=G
                rows.append(p);cols.append(p);vals.append(diag)
    M=sp.csr_matrix((vals,(rows,cols)),shape=(N,N)); T=spl.spsolve(M,bvec)
    top=T[:n*n].reshape(n,n); Qin=bvec.sum(); 
    # energy check: heat out bottom
    dz,k=zs[-1]; Tb=T[(nz-1)*n*n:]; Qout=(Tb/(dz*1e-3/2/k+1/h)*Af).sum()
    return dict(peak=float(top.max()),far=float(top[-1,-1]),excess=float(top.max()-top[-1,-1]),energy_err=float(abs(Qout-Qin)/Qin))
def axisym(c,h,nr=200):
    """Method 2 (independent code + geometry): 2-D axisymmetric r-z finite volume on the EQUAL-AREA circle (hot spot radius a, cell radius b)."""
    a=math.sqrt(A["hot_mm"]**2/math.pi); b=math.sqrt(A["L_mm"]**2/math.pi); dr=b/nr
    zs=[]
    for nm,t,k in layers(c):
        m=max(2,int(round(t/0.05))); zs+=[(t/m,k)]*m
    nz=len(zs); N=nr*nz; M=sp.lil_matrix((N,N)); q=np.zeros(N)
    for l,(dz,k) in enumerate(zs):
        for i in range(nr):
            p=l*nr+i; r0=i*dr; r1=(i+1)*dr; Az=math.pi*(r1*r1-r0*r0)
            if i<nr-1: G=k*2*math.pi*r1*dz/dr; M[p,p+1]-=G; M[p,p]+=G; M[p+1,p]-=G; M[p+1,p+1]+=G
            if l<nz-1:
                dz2,k2=zs[l+1]; G=Az/(dz/2/k+dz2/2/k2); M[p,p+nr]-=G; M[p,p]+=G; M[p+nr,p]-=G; M[p+nr,p+nr]+=G
            else: M[p,p]+=Az/(dz/2/k+1e3/h)
            if l==0:
                rc=(i+0.5)*dr; q[p]=(A["q_hot"] if rc<a else A["q_bg"])*Az     # W (mm units: k in W/m/K -> use mm consistently below)
    # units: lengths in mm, k in W/(m K) -> conductance k*mm => W/K*1e-3 ; fix by scaling k terms: multiply matrix by 1e-3, h term: Az[mm2]*h*1e-6
    T=spl.spsolve((M.tocsr()*1e-3),q)
    top=T[:nr]; return float(top[0]-top[-1]), float(top[0])
out=dict(assumptions=A,cases={})
for h in (30000.0,100000.0):
    for nm,c in CASES.items():
        r=fv(c,h); ex2,pk2=axisym(c,h); r["excess_analytic"]=round(ex2,2); r["peak2"]=round(pk2,2)
        out["cases"][f"{nm} | h={int(h)}"]=dict(peak_C=round(r["peak"],2),far_C=round(r["far"],2),hotspot_excess_C=round(r["excess"],2),
             hotspot_excess_axisym_C=r["excess_analytic"],peak_axisym_C=r["peak2"],energy_err=round(r["energy_err"],5),cte=c.get("cte"))
        print(f"h={int(h):6d} {nm:45s} peak {r['peak']:6.2f} far {r['far']:6.2f} excess {r['excess']:5.2f} axisym excess {r['excess_analytic']:5.2f} peak {r['peak2']:6.2f} Eerr {r['energy_err']:.1e}",flush=True)
# grid check on two cases
for nm in ("Cu lid 1.5 mm + indium TIM1","AlN 1.0 mm direct solder"):
    r=fv(CASES[nm],30000.0,dx=0.05); out["cases"][f"{nm} | h=30000 | dx=0.05"]=dict(peak_C=round(r["peak"],2),hotspot_excess_C=round(r["excess"],2))
    print("grid 0.05",nm,round(r["peak"],2),round(r["excess"],2))
json.dump(out,open(os.path.join(H,"..","results","ceramic","spreader_sim.json"),"w"),indent=1)
