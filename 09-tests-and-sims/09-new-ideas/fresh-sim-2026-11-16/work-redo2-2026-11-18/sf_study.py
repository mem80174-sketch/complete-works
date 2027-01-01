# -*- coding: utf-8 -*-
"""Superfluids, supersolids, 'supergases' (ultracold quantum gases, condensates, supercritical fluids) tested against the parts. worst / normal / best.
Public anchors (opened 18 Nov 2026): CERN He II notes (1.2 W/cm2 over 1 m, 1.9->1.8 K, ~3 orders above OFHC copper; Kapitza dominates below 2 K); NIST TN675 (limit ~1 W/cm2 of tube cross-section, +-30 %);
Daunt-Mendelssohn / Rollin film 7.5e-5 cm3/s per cm of rim near 1.4 K, zero-head ~5e-5; fountain head per mK 2 mm (1.2 K) to 47 mm (2.0 K); He-3 about $2,500/L, about $20M/kg, US output about 1 kg/yr; CoolProp 8.0 for supercritical fluid properties.
(A) = optional assumption."""
import json, math, os
import CoolProp.CoolProp as C
HERE=os.path.dirname(os.path.abspath(__file__)); O={}
# ---- A. He II heat transport
cases=("worst","mid","best")
q_lim=dict(worst=0.7,mid=1.0,best=1.3)           # W/cm2 of cross-section (NIST TN675 +-30 %)
kCu=dict(worst=400,mid=200,best=100)              # W/m/K OFHC copper near 1.9 K (A, RRR 100-200); worst = copper is better
hK=dict(worst=0.5,mid=1.0,best=1.5)               # Kapitza boundary conductance W/cm2/K near 1.9 K (A; public: dominates below 2 K)
Lcol=1.0
A=[]
for c in cases:
    q1=1.2*(1.0/Lcol)**(1/3.4)*(q_lim[c]/1.0)        # W/cm2 for 1.9->1.8 K over Lcol, scaled by the limit uncertainty
    qcap=min(q1,q_lim[c]*1.0)
    cu=kCu[c]*0.1/Lcol/1e4                          # W/cm2 in copper for 0.1 K over 1 m
    A.append(dict(case=c,q_counterflow_W_cm2=round(q1,2),q_usable_W_cm2=round(qcap,2),copper_W_cm2=round(cu,5),ratio=round(q1/cu),kapitza_dT_K_at_0p1W_cm2=round(0.1/hK[c],3),
                  max_W_per_cm2_tube=q_lim[c]))
O["heat_transport"]=A
# refrigeration electrical cost at 1.8 K (reason the chip package cannot sit there)
Wel=[]
for c,eta in (("worst",0.10),("mid",0.18),("best",0.30)):
    carnot=(300-1.8)/1.8; Wel.append(dict(case=c,frac_carnot=eta,W_el_per_W_cold=round(carnot/eta)))
O["fridge_cost"]=Wel
O["package_at_1p8K"]=[dict(case=x["case"],pkg_kW=4.1,MW_el=round(4.1*x["W_el_per_W_cold"]/1e3,2)) for x in Wel]   # Gen-1 today P line wall power 4.1 kW (derating study)
# ---- B. film creep
Lh=22.8; rho=0.1455   # J/g, g/cm3 (He II near 1.8 K)
B=[]
for c,r in (("worst",5e-5),("mid",7.5e-5),("best",1.0e-4)):
    for perim in (1.0,10.0):
        B.append(dict(case=c,rim_cm=perim,rate_cm3_s=r*perim,heat_mW=round(r*perim*rho*Lh*1e3,3),leak_cm3_per_day=round(r*perim*86400,2)))
O["film"]=B
# ---- C. fountain pump
s=dict(worst=300,mid=340,best=380)   # J/kg/K near 1.8 K (A, from the 2 mm to 47 mm per mK curve)
Cp=[]
for c in cases:
    dPdT=145.5*s[c]                    # Pa/K
    for P_mW in (1,10,100):
        mdot=P_mW*1e-3/(1.8*s[c])
        Cp.append(dict(case=c,heater_mW=P_mW,dP_Pa_per_mK=round(dPdT/1000,1),head_mm_per_mK=round(s[c]/9.81,1),flow_cm3_s=round(mdot/145.5*1e6,3)))
O["fountain"]=Cp
# ---- D. He-3 supply and cost
D3=dict(price_per_L_STP=2500,price_per_kg=20e6,L_per_kg=round(1/0.1346e-3/1000*1000),us_kg_per_yr=1)
D3["L_per_kg"]=round(1/(0.1346e-3))        # g/L=0.1346 -> L per kg
D3["usd_per_L_from_kg"]=round(20e6/D3["L_per_kg"])
D3["US_output_L_per_yr"]=D3["L_per_kg"]
D3["charge_cases"]=[dict(case=c,charge_L_STP=L,cost_usd=L*p) for c,L,p in (("best",10,2500),("mid",30,2700),("worst",50,3500))]   # per dilution unit (A charge); price spread (A)
O["he3"]=D3
# ---- E. supercritical CO2 and other supercritical fluids as coolant, vs water (the baseline loop and cavity fluid)
def cool_props(fl,P,T1,T2):
    T1+=273.15;T2+=273.15
    h1=C.PropsSI('H','T',T1,'P',P,fl); h2=C.PropsSI('H','T',T2,'P',P,fl)
    Tm=(T1+T2)/2
    cpe=(h2-h1)/(T2-T1)
    rho=sum(C.PropsSI('D','T',T1+(T2-T1)*i/10,'P',P,fl) for i in range(11))/11
    k=min(C.PropsSI('L','T',T1+(T2-T1)*i/10,'P',P,fl) for i in range(11))   # conservative: lowest k along the path
    mu=sum(C.PropsSI('V','T',T1+(T2-T1)*i/10,'P',P,fl) for i in range(11))/11
    return dict(rho=rho,cpe=cpe,k=k,mu=mu,vol_cap=rho*cpe)
W=cool_props('Water',101325*3,30,45)
gap=150e-6; Dh=2*gap; u=1.0; Lc=0.011
def figs(p):
    h=5.385*p["k"]/Dh; dp=12*p["mu"]*u*Lc/gap**2
    return dict(vol_cap_MJ_m3K=round(p["vol_cap"]/1e6,2),h_kW_m2K=round(h/1e3,1),dp_kPa=round(dp/1e3,2),heat_per_flow_ratio=round(p["vol_cap"]/W["vol_cap"],2),h_ratio=round(h/(5.385*W["k"]/Dh),2),dp_ratio=round(dp/(12*W["mu"]*u*Lc/gap**2),3))
E={}
E["water_ref"]=figs(W)
for name,fl,P,T1,T2 in (("best: CO2 7.6 MPa, 28 to 43 C (straddles the pseudo-critical point)","CO2",7.6e6,28,43),("normal: CO2 8 MPa, 30 to 45 C","CO2",8e6,30,45),("worst: CO2 12 MPa, 35 to 50 C (far from the peak)","CO2",12e6,35,50)):
    E[name]=dict(P_MPa=P/1e6,**figs(cool_props(fl,P,T1,T2)))
O["sco2_vs_water"]=E
FL=[]
for fl,lab in (("CO2","carbon dioxide"),("Ethane","ethane"),("N2O","nitrous oxide"),("Xenon","xenon"),("Propane","propane"),("Ammonia","ammonia"),("R134a","R134a"),("Water","water (supercritical)")):
    Tc=C.PropsSI('Tcrit',fl)-273.15; Pc=C.PropsSI('Pcrit',fl)/1e6
    FL.append(dict(fluid=lab,Tc_C=round(Tc,1),Pc_MPa=round(Pc,2)))
O["critical_points"]=FL
# ---- F. sCO2 mini power cycle on the reverse-mode heat store (45-120 C source, 25 C sink)
R=[]
for Th in (80,100,120):
    car=1-(25+273.15)/(Th+273.15)
    for c,f in (("worst",0.35),("mid",0.5),("best",0.6)):
        R.append(dict(source_C=Th,case=c,carnot=round(car,3),frac_of_carnot=f,eff=round(car*f,3)))
O["reverse_mode_cycle"]=R
json.dump(O,open(HERE+"/results/sf_study.json","w"),indent=1)
print(json.dumps(O["sco2_vs_water"],indent=1)); print(O["heat_transport"]); print(O["he3"]); print(O["package_at_1p8K"])
