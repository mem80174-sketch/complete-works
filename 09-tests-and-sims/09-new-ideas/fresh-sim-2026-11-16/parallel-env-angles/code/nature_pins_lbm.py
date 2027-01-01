#!/usr/bin/env python3
"""the nature/egg/golden-ratio idea (17 Nov 2026 ): cooling-pin cross-sections through the SAME 2-D lattice-Boltzmann
solver as the shapes job (t3_pinfin_lbm.py, copied unchanged). Same cross-section area as a circle of diameter D. Merit = Q/dP^(1/3)
(heat at equal pumping power), normalised to the circle at the same Re. Solver is deterministic; seed 1116108 logged for the record.
Shapes: egg (ovoid, blunt end facing flow, 1.3:1 like a hen egg, A), egg reversed (pointed end facing flow), golden ellipse 1.618:1,
phi^2 ellipse 2.618:1, oval 2:1 (current winner, re-run as control), circle. Second method: D=30 grid refinement of the best new shape."""
import os,sys,json,math,time
import numpy as np
from multiprocessing import Pool
np.random.seed(1116108)
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import t3_pinfin_lbm as T3
base_mask=T3.mask
def egg(x,y,A,ratio=1.3,k=0.2,blunt_front=True):
    # Ovoid (Hugelschaffer-type simplification): ellipse whose half-width varies along the axis: y_half = b*sqrt(1-(x/a)^2)*(1+k*x/a)
    # blunt end at negative x if blunt_front (flow goes +x). Scale a,b so the area equals A (numerical).
    s=1 if blunt_front else -1
    def area(a,b):
        xs=np.linspace(-a,a,4001); yh=b*np.sqrt(np.clip(1-(xs/a)**2,0,1))*(1-s*k*xs/a); return 2*np.trapezoid(yh,xs)
    b=1.0; a=ratio*b; sc=math.sqrt(A/area(a,b)); a*=sc; b*=sc
    yh=b*np.sqrt(np.clip(1-(x/a)**2,0,1))*(1-s*k*x/a); return (np.abs(x)<=a)&(np.abs(y)<=yh)
def mask(shape,nx,ny,x0,y0,D):
    Y,X=np.mgrid[0:ny,0:nx]+0.5; x=X-x0; y=Y-y0; A=math.pi*(D/2)**2
    if shape.startswith("egg blunt-front"): return egg(x,y,A,1.3,0.2,True)
    if shape.startswith("egg pointed-front"): return egg(x,y,A,1.3,0.2,False)
    if shape.startswith("egg-oval 2:1 blunt-front"): return egg(x,y,A,2.0,0.2,True)
    if shape.startswith("ellipse"):
        r=float(shape.split()[1].split(":")[0]); b=math.sqrt(A/(r*math.pi)); a=r*b; return (x/a)**2+(y/b)**2<=1
    return base_mask(shape,nx,ny,x0,y0,D)
T3.mask=mask
SH=["circle","ellipse 2:1 (current winner, control)","ellipse 1.618:1 (golden ratio)","ellipse 2.618:1 (golden ratio squared)",
    "egg blunt-front 1.3:1 (hen-egg ovoid)","egg pointed-front 1.3:1","egg-oval 2:1 blunt-front (ovoid, 2:1)"]
def job(a):
    s,D,Re=a; t0=time.time(); r=T3.run(s,D,Re); r["secs"]=round(time.time()-t0); return (f"{s}|D{D}|Re{Re}",r)
if __name__=="__main__":
    OUT=os.path.join(os.environ.get("OUTDIR",os.path.join(H,"..","results")),"nature_pins.json"); os.makedirs(os.path.dirname(OUT),exist_ok=True)
    out={"seed":1116108,"rows":{}}
    with Pool(int(os.environ.get("NP","3"))) as P:
        for k,r in P.imap_unordered(job,[(s,20,Re) for Re in (60,150) for s in SH]):
            out["rows"][k]=r; print(k,r,flush=True); json.dump(out,open(OUT,"w"),indent=1)
    for Re in (60,150):
        c0=out["rows"][f"circle|D20|Re{Re}"]
        for s in SH:
            r=out["rows"][f"{s}|D20|Re{Re}"]; r["Q_rel"]=round(r["Q_lu"]/c0["Q_lu"],3); r["dP_rel"]=round(r["dP_lu"]/c0["dP_lu"],3); r["merit_rel"]=round(r["Q_rel"]/r["dP_rel"]**(1/3),3)
    json.dump(out,open(OUT,"w"),indent=1)
    new=[s for s in SH[2:]]; best=max(new,key=lambda s:out["rows"][f"{s}|D20|Re60"]["merit_rel"]); out["refine"]=best
    with Pool(2) as P:
        for k,r in P.imap_unordered(job,[("circle",30,60),(best,30,60)]): out["rows"][k]=r
    c0=out["rows"]["circle|D30|Re60"]; r=out["rows"][f"{best}|D30|Re60"]; r["Q_rel"]=round(r["Q_lu"]/c0["Q_lu"],3); r["dP_rel"]=round(r["dP_lu"]/c0["dP_lu"],3); r["merit_rel"]=round(r["Q_rel"]/r["dP_rel"]**(1/3),3)
    json.dump(out,open(OUT,"w"),indent=1); print("DONE",flush=True)
