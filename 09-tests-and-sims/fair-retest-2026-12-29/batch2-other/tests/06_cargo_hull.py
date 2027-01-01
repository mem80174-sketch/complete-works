
import json, math
rho=1025.0; nu=1.18831e-6; g=9.81; KT=0.514444
def holtrop(L,B,T,Vol,Cm,Cwp,V,lcb=-0.75,S=None,c2=1.0,c5=1.0,iE=None,Cstern=0.0):
    Cb=Vol/(L*B*T); Cp=Cb/Cm
    if S is None: S=L*(2*T+B)*math.sqrt(Cm)*(0.453+0.4425*Cb-0.2862*Cm-0.003467*B/T+0.3696*Cwp)
    LR=L*(1-Cp+0.06*Cp*lcb/(4*Cp-1))
    TL=T/L
    c12=TL**0.2228446 if TL>0.05 else (48.20*(TL-0.02)**2.078+0.479948 if TL>0.02 else 0.479948)
    c13=1+0.003*Cstern
    k1=0.93+c12*(B/L)**0.92497*(0.95-Cp)**-0.521448*(1-Cp+0.0225*lcb)**0.6906
    k1=c13*k1
    iEe=1+89*math.exp(-(L/B)**0.80856*(1-Cwp)**0.30484*(1-Cp-0.0225*lcb)**0.6367*(LR/B)**0.34574*(100*Vol/L**3)**0.16302)
    iE=iEe if iE is None else iE
    BL=B/L
    c7=0.229577*BL**0.33333 if BL<0.11 else (BL if BL<=0.25 else 0.5-0.0625*L/B)
    c1=2223105*c7**3.78613*(T/B)**1.07961*(90-iE)**-1.37565
    c16=8.07981*Cp-13.8673*Cp**2+6.984388*Cp**3 if Cp<0.8 else 1.73014-0.7067*Cp
    m1=0.0140407*L/T-1.75254*Vol**(1/3)/L-4.79323*B/L-c16
    L3V=L**3/Vol
    c15=-1.69385 if L3V<512 else (-1.69385+(L/Vol**(1/3)-8.0)/2.36 if L3V<1727 else 0.0)
    lam=1.446*Cp-0.03*L/B if L/B<12 else 1.446*Cp-0.36
    Fn=V/math.sqrt(g*L)
    m2=c15*Cp**2*math.exp(-0.1*Fn**-2)
    Rw=c1*c2*c5*Vol*rho*g*math.exp(m1*Fn**-0.9+m2*math.cos(lam*Fn**-2))
    Re=V*L/nu; Cf=0.075/(math.log10(Re)-2)**2
    q=0.5*rho*V*V
    Rf=q*S*Cf
    c4=min(T/L,0.04)
    Ca=0.006*(L+100)**-0.16-0.00205+0.003*math.sqrt(L/7.5)*Cb**4*c2*(0.04-c4)
    Ra=q*S*Ca
    return dict(Fn=Fn,Cf=Cf,k1=k1,iE=iE,S=S,Rf=Rf,Rv=Rf*k1,Rw=Rw,Ra=Ra,Rt=Rf*k1+Rw+Ra)
o={}
v=holtrop(205,32,10,37500,0.98,0.75,25*KT,S=7381.45,c2=0.7595,c5=0.9592,Cstern=10)
o['validation']={k:[v[k],ref,100*(v[k]/ref-1)] for k,ref in [('Cf',0.001390),('Rf',869630),('k1',1.156),('iE',12.08),('Rw',557110),('Ra',221980)]}
ships=[(100,16,6.5,0.70,0.98,0.82,14),(200,32.2,12,0.72,0.99,0.84,18),(300,43,14.5,0.65,0.98,0.80,22)]
o['ships']=[]
for L,B,T,Cb,Cm,Cwp,kt in ships:
    V=kt*KT; Vol=Cb*L*B*T
    h=holtrop(L,B,T,Vol,Cm,Cwp,V)
    share=h['Rf']/h['Rt']
    rib=0.06*share
    q=0.5*rho*V*V
    # upper bound stem strip drag change from 0.6 m to 0.05 m radius, Cd 0.6
    stem=q*0.6*2*(0.6-0.05)*T/h['Rt']
    ut=V*math.sqrt(h['Cf']/2)
    s=15*nu/ut
    # off design: s+ at 70% speed
    V2=0.7*V; h2=holtrop(L,B,T,Vol,Cm,Cwp,V2)
    splus2=s*V2*math.sqrt(h2['Cf']/2)/nu
    # finer entrance angle sensitivity, available to both
    hf=holtrop(L,B,T,Vol,Cm,Cwp,V,iE=h['iE']-4)
    o['ships'].append(dict(L=L,kt=kt,Rt_kN=h['Rt']/1e3,PE_MW=h['Rt']*V/1e6,friction_share=share,wave_share=h['Rw']/h['Rt'],
        riblet_saving_pct=100*rib, stem_upper_bound_pct=100*stem, riblet_spacing_um=s*1e6, riblet_height_um=0.5*s*1e6,
        splus_at_70pct_speed=splus2, iE=h['iE'], finer_bow_4deg_pct=100*(1-hf['Rt']/h['Rt']),
        breakeven_skin_friction_cut_pct=100*0.035/share))
o['baseline_air_lubrication_pct']=3.5
print(json.dumps(o,indent=1))
