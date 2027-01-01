#!/usr/bin/env python3
"""TASK 1c: cooling PIN-FIN shape screen with a real 2-D flow + heat solver (lattice Boltzmann, D2Q9 flow + D2Q5 heat, BGK).
One pin per transverse period (periodic top/bottom = an in-line row of pins at 4 D pitch), uniform inflow, open outlet.
Every pin has the SAME cross-section area (same metal, same conduction path) as a circle of diameter D (A).
Pin wall held at T=1, inflow T=0; Pr = 1 (A: ranks shapes; water is Pr ~4-7, absolute numbers will differ, ranking usually holds).
Outputs per shape: heat picked up Q, pressure drop dP, merit Q / dP^(1/3) (heat at EQUAL pumping power, laminar), all normalised to the circle.
No randomness used (deterministic); seed 3301 is set anyway for the record.
Second method: grid refinement (D=20 vs D=30 lattice units) for circle + winners. Writes ../results/t3_pinfin.json"""
import os,sys,json,math,time
import numpy as np
np.random.seed(3301)
c=np.array([[0,0],[1,0],[0,1],[-1,0],[0,-1],[1,1],[-1,1],[-1,-1],[1,-1]]); w=np.array([4/9]+[1/9]*4+[1/36]*4); opp=[0,3,4,1,2,7,8,5,6]
c5=np.array([[0,0],[1,0],[0,1],[-1,0],[0,-1]]); w5=np.array([1/3]+[1/6]*4); opp5=[0,3,4,1,2]
def mask(shape,nx,ny,x0,y0,D):
    Y,X=np.mgrid[0:ny,0:nx]+0.5; x=X-x0; y=Y-y0; R=D/2; A=math.pi*R*R
    if shape=="circle": return x*x+y*y<=R*R
    if shape=="square (flat face to flow)": s=math.sqrt(A)/2; return (abs(x)<=s)&(abs(y)<=s)
    if shape=="diamond (square, corner to flow)": s=math.sqrt(A)/2*math.sqrt(2); return abs(x)+abs(y)<=s
    if shape.startswith("hexagon"):
        s=math.sqrt(2*A/(3*math.sqrt(3)))
        if "corner" in shape: x,y=y,x
        return (abs(y)<=s*math.sqrt(3)/2)&(abs(y)*0.5+abs(x)*math.sqrt(3)/2<=s*math.sqrt(3)/2)
    if shape.startswith("oval"):  # ellipse a:b = 2:1, long axis along flow
        b=math.sqrt(A/(2*math.pi)); a=2*b; return (x/a)**2+(y/b)**2<=1
    if shape.startswith("oval 3:1"): pass
    if shape.startswith("teardrop"):  # circle nose radius r + straight taper to a point at 3r behind the centre (A)
        r=math.sqrt(A/(math.pi/2+3)) ; Lt=3*r
        # area: half circle (pi r^2/2) + triangle base 2r height Lt (r*Lt) -> pi/2 r^2 + 3 r^2  (centre at nose-circle centre)
        front=(x<=0)&(x*x+y*y<=r*r); back=(x>0)&(x<=Lt)&(abs(y)<=r*(1-x/Lt)); return front|back
    if shape.startswith("triangle"):  # equilateral, flat face to flow (A)
        a=math.sqrt(4*A/math.sqrt(3)); h=a*math.sqrt(3)/2; xx=x+h/3
        return (xx>=0)&(xx<=h)&(abs(y)<=a/2*(1-xx/h))
    raise ValueError(shape)
def run(shape,D=20,Re=60,U=0.05,steps=None):
    ny=4*D; nx=int(18*D); x0=5*D; y0=ny/2
    nu=U*D/Re; tau=3*nu+0.5; alpha=nu; tg=2*alpha*1.0+0.5   # D2Q5 cs^2=1/3 with w0=1/3 -> alpha=(tg-0.5)/3*... use standard: alpha = (tg-0.5)/3
    tg=3*alpha+0.5
    S=mask(shape,nx,ny,x0,y0,D); area=S.sum()
    rho=np.ones((ny,nx)); ux=np.full((ny,nx),U); uy=np.zeros((ny,nx)); ux[S]=0
    def feq(rho,ux,uy):
        cu=3*(c[:,0,None,None]*ux+c[:,1,None,None]*uy); usq=1.5*(ux*ux+uy*uy)
        return w[:,None,None]*rho*(1+cu+0.5*cu*cu-usq)
    def geq(T,ux,uy): return w5[:,None,None]*T*(1+3*(c5[:,0,None,None]*ux+c5[:,1,None,None]*uy))
    f=feq(rho,ux,uy); T=np.zeros((ny,nx)); T[S]=1.0; g=geq(T,ux,uy)
    FI=feq(np.ones((ny,1)),np.full((ny,1),U),np.zeros((ny,1)))[:,:,0]; GI=geq(np.zeros((ny,1)),np.full((ny,1),U),np.zeros((ny,1)))[:,:,0]
    steps=steps or int(2.5*nx/U); acc=None; nacc=0
    for it in range(steps):
        rho=f.sum(0); ux=(f[1]-f[3]+f[5]-f[6]-f[7]+f[8])/rho; uy=(f[2]-f[4]+f[5]+f[6]-f[7]-f[8])/rho
        # inlet (Zou-He velocity)
        T=g.sum(0); T[:,0]=0.0
        fo=f-(f-feq(rho,ux,uy))/tau; go=g-(g-geq(T,ux,uy))/tg
        fo[:,S]=f[opp][:,S]                     # full bounce-back in solid
        Tw=1.0; 
        for k in range(9): f[k]=np.roll(np.roll(fo[k],c[k,0],axis=1),c[k,1],axis=0)
        for k in range(5): g[k]=np.roll(np.roll(go[k],c5[k,0],axis=1),c5[k,1],axis=0)
        # heat: solid nodes reset to equilibrium at T=1 with zero velocity (Dirichlet wall, A: first-order)
        g[:,S]=(w5[:,None]*Tw)
        # inlet BC
        f[:,:,0]=FI; g[:,:,0]=GI
        # outlet zero-gradient
        f[:,:,-1]=f[:,:,-2]; g[:,:,-1]=g[:,:,-2]
        if it>=steps*0.6:
            rho_=f.sum(0); ux_=(f[1]-f[3]+f[5]-f[6]-f[7]+f[8])/rho_; T_=g.sum(0)
            xi,xo=2*D,nx-3*D
            dP=(rho_[:,xi].mean()-rho_[:,xo].mean())/3.0
            Q=(ux_[:,xo]*T_[:,xo]).sum()
            v=np.array([dP,Q]); acc=v if acc is None else acc+v; nacc+=1
    dP,Q=acc/nacc
    return dict(D=D,Re=Re,area_lu=int(area),dP_lu=float(dP),Q_lu=float(Q),steps=steps)
SH=["circle","square (flat face to flow)","diamond (square, corner to flow)","hexagon (flat to flow)","hexagon (corner to flow)","oval 2:1 (ellipse, long axis along flow)","teardrop (round nose, tapered tail)","triangle (flat face to flow)"]
if __name__=="__main__":
    out={"seed":3301,"rows":{}}; OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","results","t3_pinfin.json")
    plan=[(s,20,Re) for Re in (60,150) for s in SH]
    for s,D,Re in plan:
        t0=time.time(); r=run(s,D,Re); r["secs"]=round(time.time()-t0); out["rows"][f"{s}|D{D}|Re{Re}"]=r; print(s,D,Re,r,flush=True)
        json.dump(out,open(OUT,"w"),indent=1)
    # normalise + merit
    for Re in (60,150):
        c0=out["rows"][f"circle|D20|Re{Re}"]
        for s in SH:
            r=out["rows"][f"{s}|D20|Re{Re}"]; r["Q_rel"]=round(r["Q_lu"]/c0["Q_lu"],3); r["dP_rel"]=round(r["dP_lu"]/c0["dP_lu"],3); r["merit_equal_pump_rel"]=round(r["Q_rel"]/r["dP_rel"]**(1/3),3)
    json.dump(out,open(OUT,"w"),indent=1)
    # second method: grid refinement for circle + top-2 merit at Re 60
    top=sorted(SH[1:],key=lambda s:-out["rows"][f"{s}|D20|Re60"]["merit_equal_pump_rel"])[:2]
    for s in ["circle"]+top:
        t0=time.time(); r=run(s,30,60); r["secs"]=round(time.time()-t0); out["rows"][f"{s}|D30|Re60"]=r; print("refine",s,r,flush=True)
    c0=out["rows"]["circle|D30|Re60"]
    for s in top:
        r=out["rows"][f"{s}|D30|Re60"]; r["Q_rel"]=round(r["Q_lu"]/c0["Q_lu"],3); r["dP_rel"]=round(r["dP_lu"]/c0["dP_lu"],3); r["merit_equal_pump_rel"]=round(r["Q_rel"]/r["dP_rel"]**(1/3),3)
    out["refine_top"]=top; json.dump(out,open(OUT,"w"),indent=1); print("DONE")
