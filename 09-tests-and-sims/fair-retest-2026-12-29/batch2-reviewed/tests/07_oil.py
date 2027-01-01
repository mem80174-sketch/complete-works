import json, math
import numpy as np
from scipy.optimize import brentq
R=8.314; dS=105.0
def psat(T,Tb): return 760*np.exp(dS/R*(1-Tb/T))
o={}
A,Bc,C=4.17312,1845.672,-117.054
Tb16=Bc/(A-math.log10(1.01325))-C
ref=10**(A-Bc/(470+C))*750.06
o['validation_hexadecane_err_pct']=100*(float(psat(470,Tb16))/ref-1)
edges=np.array([20,170,250,350,500,750.]); fr=np.array([.22,.16,.24,.24,.14])
tbs=[];ms=[];grp=[]
for i in range(5):
    for k in range(12):
        tbs.append(edges[i]+(k+0.5)*(edges[i+1]-edges[i])/12); ms.append(fr[i]/12); grp.append(i)
Tb=np.array(tbs)+273.15; mass=np.array(ms); grp=np.array(grp)
MW=np.interp(Tb-273.15,[20,100,200,300,400,500,750],[70,110,170,250,350,480,900])
lam=dS*Tb/MW; cp=2.4; F=244.8
def split(m,T,P):
    n=m/MW; z=n/n.sum(); K=psat(T,Tb)/P
    f=lambda v: np.sum(z*(K-1)/(1+v*(K-1)))
    v=0.0 if f(0)<=0 else (1.0 if f(1)>=0 else brentq(f,0,1))
    x=z/(1+v*(K-1)); vap=v*K*x*n.sum()*MW
    return vap,m-vap
def solveT(m,P,target): return brentq(lambda T: split(m,T,P)[0].sum()-target,200,1100)
grid=np.arange(280,1000,1.0)
def add(arr,lo,hi,Q):
    if hi<lo: lo,hi=hi,lo
    idx=(grid>=lo)&(grid<hi)
    if idx.sum()==0: arr[int(lo-280)]+=Q
    else: arr[idx]+=Q/idx.sum()
def run(stages,reflux=0.0,cond_drop=0.0):
    """stages: list of (P, cumulative vapor fraction target). Same heat accounting for every layout."""
    liq=mass.copy(); Tprev=298.15; hot=np.zeros_like(grid); cold=np.zeros_like(grid)
    done=0.0; info=[]; gross=0.0; peak=0
    for P,cum in stages:
        target=cum-done
        T=solveT(liq,P,target)
        vap,rest=split(liq,T,P)
        qs=liq.sum()*cp*(T-Tprev); ql=float(np.sum(vap*lam))
        if qs>=0: add(cold,Tprev,T,qs)
        else: add(hot,T,Tprev,-qs)
        add(cold,T,T+1,ql*(1+reflux))
        # vapor condenses over a range below the flash temperature
        Tc=T-cond_drop
        add(hot,Tc-10,Tc,ql*(1+reflux))
        add(hot,313,Tc,vap.sum()*cp*(Tc-313))
        gross+=qs+ql*(1+reflux)
        peak=max(peak,T)
        info.append(dict(P=P,T_C=round(T-273.15,1),vap=round(float(vap.sum()),3),pur=[round(float(vap[grp==i].sum()/vap.sum()),3) for i in range(5)]))
        done+=float(vap.sum()); liq=rest; Tprev=T
    add(hot,313,Tprev,liq.sum()*cp*(Tprev-313))
    hs=np.roll(hot,-20); hs[-20:]=0
    d=hs-cold; casc=0; mn=0
    for k in range(len(grid)-1,-1,-1):
        casc+=d[k]; mn=min(mn,casc)
    # energy closure: net cold - hot should equal sensible heat of products from 298 to 313
    closure=(cold.sum()-hot.sum())
    return dict(stages=info,gross_MW=round(gross*F/1000,1),net_MW=round(-mn*F/1000,1),peak_C=round(peak-273.15,1),closure=round(closure,2))
L={
 'staged_vacuum':[(350,.22),(350,.38),(30,.62),(30,.86)],
 'staged_atm_first':[(1125,.22),(1125,.38),(30,.62),(30,.86)],
 'conventional':[(1125,.62),(30,.86)],
 'conventional_preflash':[(1125,.22),(1125,.62),(30,.86)],
 'all_30':[(30,.22),(30,.38),(30,.62),(30,.86)],
}
for name,st in L.items():
    o[name]=run(st)
    o[name+'_reflux1']=run(st,reflux=1.0)['net_MW']
    o[name+'_conddrop30']=run(st,cond_drop=30)['net_MW']
# Conventional atmospheric column: side draws leave below furnace temperature. Apply a draw-temperature penalty only to conventional to show sensitivity.
o['industry_2pct_MW']=0.02*F*42.7
o['AET_281C_30mmHg']=554.15*(1-R/dS*math.log(30/760))-273.15
# vapor volume
o['vol_350']=1125/350; o['vol_30']=1125/30
# naphtha slip cost
slip=0.10*fr[0]
o['naphtha_slip_MW']=slip*F*(float(np.average(lam[grp==0]))+cp*(o['staged_vacuum']['peak_C']+273.15-313))/1000
# vacuum pump for uncondensed
def uncond(P,cum_prev,cum):
    pass
v,_=split(mass,solveT(mass,350,.22),350)
u,_=split(v,313.15,350)
o['uncondensed_350_share']=float(u.sum())
v2,_=split(mass,solveT(mass,30,.22),30)
u2,_=split(v2,313.15,30)
o['uncondensed_30_share']=float(u2.sum())
o['pump_MW_30']=float((u2/MW).sum()*F*R*313.15*math.log(760/30)/0.7/1000)
o['pump_MW_350']=float((u/MW).sum()*F*R*313.15*math.log(760/350)/0.7/1000)
print(json.dumps(o,indent=1,default=float))
