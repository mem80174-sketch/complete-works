#!/usr/bin/env python3
"""TASK 1d: heat-spreader PLANFORM / insert-pattern screen (2-D finite volume, plate conduction + cold plate below).
Spreader 30 x 30 mm, 1.0 mm thick copper (k 390); die 20 x 20 mm centred, 1 W/mm2 background + four 1 mm2 hot spots at 3 W/mm2 (A);
cold plate under the whole spreader at 20 mm2K/W (A); edges adiabatic. Diamond (k 1800, A: CVD diamond) inserts use the SAME 15 %
of plate area in every patterned case. Deterministic (no random numbers); seed 3501 recorded for the log only.
Second methods: (1) grid refinement 0.25 -> 0.167 mm; (2) uniform-plate result vs a 1-D series-resistance estimate.
Writes ../results/t4_spreader.json"""
import os,json,math
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl
RES=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","results")
L=30.0; t=1.0e-3; kCu=390.0; kD=1800.0; Rs=20e-6  # m2K/W
def qmap(n,dx):
    X,Y=np.meshgrid((np.arange(n)+.5)*dx,(np.arange(n)+.5)*dx); q=np.zeros((n,n)); die=(abs(X-L/2)<=10)&(abs(Y-L/2)<=10); q[die]=1.0
    for cx,cy in ((L/2-4,L/2-4),(L/2+4,L/2-4),(L/2-4,L/2+4),(L/2+4,L/2+4)): q[(abs(X-cx)<=0.5)&(abs(Y-cy)<=0.5)]=3.0
    return q,X,Y
def pattern(name,X,Y,frac=0.15):
    c=L/2; x=X-c; y=Y-c; r=np.hypot(x,y); th=np.arctan2(y,x)
    def width_for(maskfun,lo=0.01,hi=10.0):
        for _ in range(40):
            m=(lo+hi)/2
            if maskfun(m).mean()<frac: lo=m
            else: hi=m
        return maskfun(hi)
    if name=="uniform copper": return np.zeros_like(X,bool)
    if name=="uniform Cu-diamond composite (15 % mixed in)": return None
    if name=="cross (2 bars)": return width_for(lambda w:(abs(x)<=w)|(abs(y)<=w))
    if name=="8-arm star (radial veins)": return width_for(lambda w:np.min([abs(r*np.sin(th-k*np.pi/4)) for k in range(4)],axis=0)<=w)
    if name=="leaf-vein (midrib + side veins)":
        return width_for(lambda w:(abs(y)<=w*1.6)|(np.min([abs((x-s*abs(y))-o) for o in (-12,-6,0,6,12) for s in (1,)],axis=0)<=w/1.4))
    if name=="H-tree fractal (3 levels)":
        def ht(w):
            m=np.zeros_like(X,bool)
            def H(cx,cy,s,lev):
                nonlocal m
                m|=(abs(Y-cy)<=w)&(abs(X-cx)<=s/2); m|=(abs(X-(cx-s/2))<=w)&(abs(Y-cy)<=s/2); m|=(abs(X-(cx+s/2))<=w)&(abs(Y-cy)<=s/2)
                if lev>1:
                    for dx_ in (-s/2,s/2):
                        for dy_ in (-s/2,s/2): H(cx+dx_,cy+dy_,s/2,lev-1)
            H(c,c,14,3); return m
        return width_for(ht)
    if name=="honeycomb (hex grid lines)":
        def hc(w,a=4.0):
            # distance to hex grid lines: use 3 line families at 0/60/120 deg spaced a*sqrt3/2
            d=np.min([abs(((x*np.cos(t_)+y*np.sin(t_))/(a*math.sqrt(3)/2))%1-0.5) for t_ in (0,np.pi/3,2*np.pi/3)],axis=0)*a*math.sqrt(3)/2
            return (0.5*a*math.sqrt(3)/2-d)<=w
        return width_for(hc)
    if name=="concentric rings": return width_for(lambda w:abs((r%4.0)-2.0)<=w)
    if name=="islands under hot spots + 4 radial veins":
        isl=np.zeros_like(X,bool)
        for cx,cy in ((-4,-4),(4,-4),(-4,4),(4,4)): isl|=(abs(x-cx)<=1.5)&(abs(y-cy)<=1.5)
        return width_for(lambda w:isl|(np.min([abs(r*np.sin(th-k*np.pi/4-np.pi/4)) for k in range(2)],axis=0)<=w))
    raise ValueError(name)
def solve(name,dx=0.25):
    n=int(round(L/dx)); q,X,Y=qmap(n,dx); m=pattern(name,X,Y)
    if m is None: k=np.full((n,n),0.85*kCu+0.15*kD)
    else: k=np.where(m,kD,kCu)
    dm=dx*1e-3; A=dm*dm; N=n*n; idx=lambda i,j:j*n+i
    rows=[];cols=[];vals=[]; diag=np.zeros(N); b=q.ravel()*1e6*A
    kx=2*k[:,1:]*k[:,:-1]/(k[:,1:]+k[:,:-1]); ky=2*k[1:,:]*k[:-1,:]/(k[1:,:]+k[:-1,:])
    J,I=np.mgrid[0:n,0:n-1]; Gx=(kx*t).ravel(); p=(J*n+I).ravel(); p2=p+1
    J2,I2=np.mgrid[0:n-1,0:n]; Gy=(ky*t).ravel(); s=(J2*n+I2).ravel(); s2=s+n
    rr=np.concatenate([p,p2,s,s2]); cc=np.concatenate([p2,p,s2,s]); vv=-np.concatenate([Gx,Gx,Gy,Gy])
    np.add.at(diag,p,Gx); np.add.at(diag,p2,Gx); np.add.at(diag,s,Gy); np.add.at(diag,s2,Gy)
    Gs=A/(t/(2*k.ravel())+Rs); diag+=Gs
    M=sp.csr_matrix((np.concatenate([vv,diag]),(np.concatenate([rr,np.arange(N)]),np.concatenate([cc,np.arange(N)]))),shape=(N,N))
    T=spl.spsolve(M,b).reshape(n,n)
    return dict(peak_C_rise=round(float(T.max()),2),die_mean_C_rise=round(float(T[q>0].mean()),2),diamond_frac=None if m is None else round(float(m.mean()),3))
NAMES=["uniform copper","uniform Cu-diamond composite (15 % mixed in)","cross (2 bars)","8-arm star (radial veins)","leaf-vein (midrib + side veins)",
       "H-tree fractal (3 levels)","honeycomb (hex grid lines)","concentric rings","islands under hot spots + 4 radial veins"]
if __name__=="__main__":
    out={"seed_for_record":3501,"rows":{},"refined":{}}
    for nm in NAMES: out["rows"][nm]=solve(nm); print(nm,out["rows"][nm],flush=True)
    base=out["rows"]["uniform copper"]["peak_C_rise"]
    for nm in NAMES: out["rows"][nm]["peak_vs_copper_C"]=round(out["rows"][nm]["peak_C_rise"]-base,2)
    best=sorted(NAMES[2:],key=lambda n:out["rows"][n]["peak_C_rise"])[:2]
    for nm in ["uniform copper"]+best: out["refined"][nm]=solve(nm,dx=1/6); print("refined",nm,out["refined"][nm],flush=True)
    # 1-D estimate for uniform copper: die-mean rise ~ q_avg x (Rs + t/k) spread over the plate fraction (crude, second method)
    qavg=(400*1.0+4*2.0)/900; out["one_d_check_uniform_plate_mean_C"]=round(qavg*(Rs+t/kCu)*1e6,2)
    out["note"]="1-D check = plate-average rise if heat spread perfectly over the whole 30 x 30 mm cold plate (lower bound for the die-mean)."
    json.dump(out,open(os.path.join(RES,"t4_spreader.json"),"w"),indent=1); print("DONE")
