
import json, math
import numpy as np
from scipy.optimize import brentq
R=8.314
dS=105.0
def psat(T,Tb): return 760*np.exp(dS/R*(1-Tb/T))
o={}
A,Bc,C=4.17312,1845.672,-117.054
Tb16=Bc/(A-math.log10(1.01325))-C
ref=10**(A-Bc/(470+C))*750.06
o['validation_hexadecane_470K_mmHg']=[float(psat(470,Tb16)),ref,100*(float(psat(470,Tb16))/ref-1)]
# crude
edges=np.array([20,170,250,350,500,750.]); fr=np.array([.22,.16,.24,.24,.14])
tbs=[];ms=[];grp=[]
for i in range(5):
    n=12
    for k in range(n):
        tbs.append(edges[i]+(k+0.5)*(edges[i+1]-edges[i])/n); ms.append(fr[i]/n); grp.append(i)
Tb=np.array(tbs)+273.15; mass=np.array(ms); grp=np.array(grp)
MW=0.0004*Tb**2.0  # approx g/mol, hexadecane 560K -> 125? fix below
MW=np.interp(Tb-273.15,[20,100,200,300,400,500,750],[70,110,170,250,350,480,900])
lam=dS*Tb/MW  # kJ/kg
cp=2.4
F=244.8
def flash(z,T,P):
    K=psat(T,Tb)/P
    f=lambda v: np.sum(z*(K-1)/(1+v*(K-1)))
    if f(0)<=0: v=0.0
    elif f(1)>=0: v=1.0
    else: v=brentq(f,0,1)
    x=z/(1+v*(K-1)); y=K*x
    return v,x,y
def split(m,T,P):
    n=m/MW; z=n/n.sum()
    v,x,y=flash(z,T,P)
    vap=v*y*n.sum()*MW
    return vap, m-vap
def solveT(m,P,target):
    return brentq(lambda T: split(m,T,P)[0].sum()-target, 200, 1100)
def purity(m,i): return float(m[grp==i].sum()/m.sum())
def overlap(m):
    c=np.cumsum(m)/m.sum()
    return [float(Tb[np.searchsorted(c,0.05)]-273.15), float(Tb[min(len(Tb)-1,np.searchsorted(c,0.95))]-273.15)]
# staged
liq=mass.copy(); Tprev=298.15; gross=0; streams=[]; st=[]
for i,P in enumerate([350,350,30,30]):
    T=solveT(liq,P,fr[i])
    vap,rest=split(liq,T,P)
    gross+=liq.sum()*cp*(T-Tprev)+np.sum(vap*lam)
    streams.append((vap,T,True))
    st.append(dict(stage=i,P=P,T_C=T-273.15,purity=purity(vap,i),range5_95=overlap(vap)))
    liq=rest; Tprev=T
streams.append((liq,Tprev,False))
o['staged']=st; o['staged_gross_MW']=gross*F/1000
# conventional: atmospheric vaporizes first three cuts, vacuum the fourth
Ta=solveT(mass,1125,0.62)
va,ra=split(mass,Ta,1125)
Tv=solveT(ra,30,0.24)
vv,rv=split(ra,Tv,30)
gc=mass.sum()*cp*(Ta-298.15)+np.sum(va*lam)+ra.sum()*cp*(Tv-Ta)+np.sum(vv*lam)
o['conventional']={'atm_T_C':Ta-273.15,'vac_T_C':Tv-273.15,'gross_MW':gc*F/1000,'vac_purity':purity(vv,3),'vac_range':overlap(vv)}
# net heat with recovery: hot streams are products cooling from their draw temperature to 313 K
def net(streams, cold_profile):
    # cold_profile: list of (T_lo,T_hi,Q) ; hot: products
    grid=np.arange(290,1000,1.0)
    hot=np.zeros_like(grid)
    for m,T,isv in streams:
        if isv:
            j=int(T-290); hot[j]+=np.sum(m*lam)
        idx=(grid>=313)&(grid<T)
        hot[idx]+=m.sum()*cp
    cold=np.zeros_like(grid)
    for lo,hi,Q in cold_profile:
        if hi<=lo: cold[int(hi-290)]+=Q
        else:
            idx=(grid>=lo)&(grid<hi); cold[idx]+=Q/idx.sum()
    # shift hot down 20 K and cascade
    hs=np.roll(hot,-20); hs[-20:]=0
    d=hs-cold
    casc=0; mn=0
    for k in range(len(grid)-1,-1,-1):
        casc+=d[k]; mn=min(mn,casc)
    return -mn*F/1000
# staged cold profile
liq=mass.copy(); Tprev=298.15; prof=[]
for s,(m,T,_) in zip(st,streams):
    prof.append((Tprev,T,liq.sum()*cp*(T-Tprev))); prof.append((T,T,np.sum(m*lam)))
    liq=liq-m; Tprev=T
o['staged_net_MW']=net(streams,prof)
# conventional products leave at their own condensing temperatures: approximate by splitting atmospheric vapor into 3 cuts drawn at their dew points
cprof=[(298.15,Ta,cp*(Ta-298.15)),(Ta,Ta,np.sum(va*lam)),(Ta,Tv,ra.sum()*cp*(Tv-Ta)),(Tv,Tv,np.sum(vv*lam))]
cs=[]
for i in range(3):
    m=np.where(grp==i,va,0.0)
    # draw temperature ~ bubble/dew of that cut at 1.5 bar
    Td=np.average(Tb,weights=m+1e-12)
    Td=Td/(1-R/dS*math.log(1125/760))
    cs.append((m,min(Td,Ta),True))
cs.append((np.where(grp>=3,va,0.0),Ta,True))
cs+= [(vv,Tv,True),(rv,Tv,False)]
o['conventional_net_MW']=net(cs,cprof)
o['net_saving_pct']=100*(1-o['staged_net_MW']/o['conventional_net_MW'])
o['two_pct_of_crude_MW']=0.02*F*42.7
# vacuum compression of uncondensed light vapor at 40 C
def uncond(m,P):
    v,_=split(m,313.15,P)
    n=(v/MW).sum()*F  # kmol/s
    W=n*R*313.15*math.log(760/P)/0.7/1000
    return float(v.sum()), float(W)
o['staged_uncondensed_B']=uncond(streams[0][0],350)
o['staged_uncondensed_Y']=uncond(streams[1][0],350)
o['staged_uncondensed_O']=uncond(streams[2][0],30)
o['staged_uncondensed_R']=uncond(streams[3][0],30)
o['conv_uncondensed_vac']=uncond(vv,30)
# naphtha slip 10% into R
slip=0.10*fr[0]
o['naphtha_slip_revaporize_MW']=slip*F*(np.average(lam[grp==0])+cp*(streams[3][1]-313))/1000
# what atmospheric equivalent boiling point corresponds to 281 C at 30 mmHg
o['AET_of_281C_at_30mmHg_C']=554.15*(1-R/dS*math.log(30/760))-273.15
o['AET_of_400C_at_30mmHg_C']=673.15*(1-R/dS*math.log(30/760))-273.15
# vapor volume
o['vapor_volume_ratio_350_vs_1125']=1125/350
o['vapor_volume_ratio_30_vs_1125']=1125/30
print(json.dumps(o,indent=1,default=float))
