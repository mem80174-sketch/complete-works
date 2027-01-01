import numpy as np, json, math, os
from scipy.sparse import lil_matrix, csr_matrix
from scipy.sparse.linalg import spsolve
import scipy.sparse as sp
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R={}
kSi=130.0; kw=0.6; mu=8.9e-4; cp=4180.0; rho=997.0

# validation: 1D slab with volumetric generation, one side fixed
def slab(n=200,L=1e-3,q=1e9):
    dx=L/n; A=sp.lil_matrix((n,n)); b=np.full(n,q*dx)
    for i in range(n):
        g=kSi/dx
        if i>0: A[i,i-1]-=g; A[i,i]+=g
        if i<n-1: A[i,i+1]-=g; A[i,i]+=g
        else: A[i,i]+=2*g
    T=spsolve(A.tocsr(),b); return T[0], q*L**2/(2*kSi)
a,e=slab(); R['validation_slab']=dict(fd=a,analytic=e,rel_err=(a-e)/e)

# 3a hollow core: 2D plan of a silicon layer, thickness t, face cooled by h
def plan(area, core_frac, h, qflux, t=50e-6, n=120, edge_cooled=False, hcore=None):
    hcore=h if hcore is None else hcore
    tot=area/(1-core_frac)
    L=math.sqrt(tot); dx=L/n
    xs=(np.arange(n)+0.5)*dx-L/2
    X,Y=np.meshgrid(xs,xs,indexing='ij')
    rc=math.sqrt(core_frac*tot/math.pi)
    solid=(X**2+Y**2)>=rc**2
    idx=-np.ones((n,n),int); idx[solid]=np.arange(solid.sum())
    rows=[];cols=[];vals=[]; b=np.zeros(solid.sum())
    g=kSi*t
    for i,j in zip(*np.nonzero(solid)):
        k=idx[i,j]; d=h*dx*dx; b[k]=qflux*dx*dx
        for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
            ii,jj=i+di,j+dj
            if 0<=ii<n and 0<=jj<n:
                if solid[ii,jj]:
                    rows.append(k);cols.append(idx[ii,jj]);vals.append(-g); d+=g
                else:
                    d+=1/(1/(hcore*dx*t)+0.5/g)
            elif edge_cooled:
                d+=1/(1/(hcore*dx*t)+0.5/g)
        rows.append(k);cols.append(k);vals.append(d)
    A=csr_matrix((vals,(rows,cols)),shape=(len(b),len(b)))
    T=spsolve(A,b); return float(T.max()), float(T.mean())
area=858e-6; P=700.0; qf=P/area
hc={}
for h in (3500,12500,50000):
    base=plan(area,0,h,qf)
    for cf in (0.05,0.10,0.15):
        r=plan(area,cf,h,qf)
        hc[f'h{h}_core{cf}']=dict(base_peak=base[0],core_peak=r[0],change=r[0]/base[0]-1)
R['hollow_core']=hc
# edge-only cooling case (what the old distance metric assumed)
eo={}
b0=plan(area,0,1e-3,qf,t=1e-3,edge_cooled=True,hcore=12500)
for cf in (0.05,0.15):
    r=plan(area,cf,1e-3,qf,t=1e-3,edge_cooled=True,hcore=12500)
    eo[str(cf)]=dict(base_peak=b0[0],core_peak=r[0],change=r[0]/b0[0]-1)
R['hollow_core_edge_only']=eo

# 3b interlayer
Rcp=6.9e-3*5625  # mm2 K/W
R['cold_plate_mm2KW']=Rcp
def slot(hgt,width,length,Q):
    v=Q/(hgt*width); dp=12*mu*length*v/hgt**2
    h=8.235*kw/(2*hgt)  # parallel plates, constant flux
    return dp,h,v
# validation slot: compare with Darcy fRe=96
dp,h,v=slot(50e-6,0.03,0.03,1e-5)
Re=rho*v*100e-6/mu; dp2=(96/Re)*(0.03/100e-6)*0.5*rho*v*v
R['validation_slot']=dict(dp=dp,darcy=dp2,rel_err=(dp-dp2)/dp2)

def stack(nl, Ptot, A_layer, flow, hgt=50e-6, path_frac=1.0, bond=1.2):
    # A_layer mm2
    Amm=A_layer; L=math.sqrt(Amm)*1e-3
    q=Ptot/nl/Amm  # W/mm2 per layer
    # flat 2.5D
    flat=Ptot/(Amm*nl)*Rcp
    # stack under top cold plate: each layer's heat passes through bonds above
    top=Ptot/Amm*Rcp + sum(q*bond*i for i in range(nl))
    # interlayer: one slot per layer, flow split
    Q=flow/nl
    dp,hh,v=slot(hgt,L,L*path_frac,Q)
    # heat into slot from one side: R = 1/h
    Rc=1e6/hh
    rise=Ptot/(flow*rho*cp)
    inter=q*Rc+rise
    pump=dp*flow
    return dict(q_layer_Wmm2=q,flat_2p5D_K=flat,stack_top_plate_K=top,interlayer_K=inter,coolant_rise_K=rise,dp_kPa=dp/1e3,pump_W=pump,Re=rho*v*2*hgt/mu)
st={}
for nl in (2,4,8):
  for Ptot in (1800,):
    flow=Ptot/(rho*cp*10)  # 10 K coolant rise
    for hgt in (20e-6,50e-6,100e-6):
      for pf in (1.0,0.25):
        st[f'n{nl}_gap{int(hgt*1e6)}um_path{pf}']=stack(nl,Ptot,858,flow,hgt,pf)
R['stack']=st

# 3c memory cooling
# memory stack 11x11 mm, 12 dies, H200 248 W / 6 stacks = 41.3 W
Pm=248/6; Am=121.0; qm=Pm/Am
def mem(case,qlogic=1.0,bond=1.2,hgt=50e-6):
    # per die heat
    qd=qm/12
    if case=='2.5D':
        # cold plate on top of memory
        return qm*Rcp+sum(qd*bond*i for i in range(1,13))
    if case=='on_logic':
        # memory between logic and cold plate: logic heat passes through memory
        return (qlogic+qm)*Rcp+sum((qlogic+qd*i)*bond for i in range(1,13))
    if case=='tunnel':
        # tunnel layer between logic and memory; memory cooled through the tunnel layer
        hh=8.235*kw/(2*hgt); Rc=1e6/hh
        # both logic and memory dump into the same tunnel
        return (qlogic+qm)*Rc + sum(qd*bond*i for i in range(1,13)) + 10.0
mm={}
for ql in (0.5,1.0,2.0):
  for bond in (1.2,4.2):
    mm[f'q{ql}_bond{bond}']={c:mem(c,ql,bond) for c in ('2.5D','on_logic','tunnel')}
R['memory_rise_K']=mm; R['memory_stack_W']=Pm

# 3d water cube transient
def cube(V_cm3,k,rhoc,Pburst=180.0,T=60.0,dTmax=20.0):
    s=(V_cm3*1e-6)**(1/3); n=200; dx=s/n; A=s*s
    dt=0.2*dx*dx*rhoc/k
    temp=np.zeros(n); t=0; E=0; tcross=None
    while t<T:
        fl=np.zeros(n+1); fl[0]=Pburst/A; fl[1:-1]=k*(temp[:-1]-temp[1:])/dx
        temp+= (fl[:-1]-fl[1:])*dt/(rhoc*dx); t+=dt; E+=Pburst*dt
        if tcross is None and temp[0]>dTmax: tcross=t; break
    return dict(seconds_until_face_plus_20K=tcross if tcross else T, energy_J=E, capacity_J=V_cm3*1e-6*rhoc*dTmax)
R['water_cube']={str(V):dict(gel=cube(V,0.484,4.18e6),copper=cube(V,400,3.45e6)) for V in (10,100)}

# 3e power feed
I=1800/0.65
pf={}
for lat in (50e-6,25e-6):
    par=1/(1/5e-6+1/lat)
    pf[str(lat)]=dict(vertical_W=I*I*5e-6,combined_W=I*I*par,reduction=1-par/5e-6)
R['power_feed']=pf
json.dump(R,open('results.json','w'),indent=1); print(json.dumps(R,indent=1))
