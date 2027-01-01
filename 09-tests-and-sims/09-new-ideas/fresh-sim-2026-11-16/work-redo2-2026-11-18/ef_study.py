# -*- coding: utf-8 -*-
"""Ionization, electrolysis, dissociation, thermochemical storage, caloric and thermoelectric effects tested against the parts. worst / normal / best.
Public anchors (opened 18 Nov 2026): EHD ionic wind h enhancement 30-320 % vs natural convection, up to >2x local; ozone about 10 ppm in a pin-to-plate micro fan (IJHMT 2024 review; Purdue; Waseda);
NiTi elastocaloric dT_ad 12-38 K, device specific cooling power 12-13 W/g at 2-3.5 Hz, system COP 1.4-1.8 (3.5 best), kW-scale device 1,284 W (Nature 2025; Cell Rep Phys 2025);
PEM electrolysis about 50 kWh/kg H2 (about 60-79 %), fuel cell 50-70 %, round trip about 25-42 %, Li-ion 75-90 % (ESIG; EES); MgH2 75 kJ/mol H2, 450-500 C, 40-100 bar; TiH2 150 kJ/mol 650-700 C (Energies 2015);
particulate photocatalytic solar-to-hydrogen record 9.2 % concentrated light, about 1 % flat panel, 100 m2 array above 0.4 % (Edgepedia). (A) = optional assumption or textbook value."""
import json, math, os
HERE=os.path.dirname(os.path.abspath(__file__)); O={}
cases=("worst","mid","best")
PKG_W=4100.0; TOWER_W=PKG_W/8; TOWER_CM2=1.21; TOWER_FLUX=TOWER_W/TOWER_CM2   # Gen-1 today P line (derating study)
O["ref"]=dict(pkg_W=PKG_W,tower_W=round(TOWER_W),tower_flux_W_cm2=round(TOWER_FLUX),his_limit_W_mm2=1.0)
# 1 ionic wind
E1=[]
for c,enh in (("worst",1.3),("mid",2.0),("best",4.2)):
    hnat=10.0; E1.append(dict(case=c,enh=enh,h_W_m2K=hnat*enh,vs_his_cold_plate=round(hnat*enh/11000.0,4)))
O["ionic_wind"]=dict(rows=E1,note="h enhancement 30-320 % over natural convection; the saved liquid cold plate class is about 3 orders of magnitude higher; ozone about 10 ppm")
# 2 electrolysis / fuel cell round trip
E2=[]
for c,(el,fc) in (("worst",(0.60,0.45)),("mid",(0.68,0.55)),("best",(0.79,0.70))):
    rt=el*fc; E2.append(dict(case=c,electrolyzer=el,fuel_cell=fc,round_trip=round(rt,3),kWh_back_per_kWh_in=round(rt,3)))
O["h2_store"]=dict(rows=E2,li_ion=dict(worst=0.75,mid=0.83,best=0.90),H2_kWh_per_kg_LHV=33.3,flammable_range_pct="4 to 75 in air")
# 3 hot-filament / catalytic dissociation (HFCVD diamond for the bond-fill / spreader) : thermal conductivity of film classes
E3=[dict(case="worst",k_W_mK=300,note="polycrystalline, thin, grain boundaries (A)"),dict(case="mid",k_W_mK=1000,note="typical HFCVD polycrystalline diamond (A)"),dict(case="best",k_W_mK=1800,note="high-quality CVD diamond (A)")]
O["hfcvd"]=dict(rows=E3,note="The saved ceiling bond-fill 'diamond-like film + Cu pillars' is already in class C5; copper 400 W/m/K is the spreader baseline")
# 4 thermochemical stores vs the reverse-mode stores
def vol(MJ_kg,rho_kg_m3,void): return MJ_kg*rho_kg_m3*void/1000.0   # GJ/m3
TC=[("the baseline: sodium acetate store (K22, latent)",0.264,1450,1.0,"58 C","latent, no gas, reversible"),
    ("the baseline: soy wax (heater pack)",0.20,900,1.0,"55-60 C","latent"),
    ("salt hydrate (MgSO4 7H2O, charge about 150 C) (A)",1.7,1100,1.0,"150 C charge","water vapour loop; slow kinetics"),
    ("zeolite 13X + water (A)",0.9,650,1.0,"180 C charge","adsorption; vacuum loop"),
    ("Ca(OH)2 / CaO (A)",1.4,1000,1.0,"500 C charge","needs high temperature; not in the 45-120 C band"),
    ("LaNi5 metal hydride (30.8 kJ/mol H2, 1.4 wt %) (A)",0.0,0,1.0,"about 20-80 C","hydrogen gas, flammable"),
    ("MgH2 (75 kJ/mol H2, 7.6 wt %), 450-500 C, 40-100 bar",0.0,0,1.0,"450 C","hot, high pressure"),
    ("ammonia cracking / synthesis (46 kJ/mol NH3) (A)",2.7,680,1.0,"400-500 C","toxic, 150-300 bar synthesis")]
rows=[]
for name,mj,rho,v,T,note in TC:
    if "LaNi5" in name: mj=0.014*30.8e3/2.016e-3/1e6*1.0; rho=6500  # MJ/kg alloy
    if "MgH2" in name: mj=0.076*75e3/2.016e-3/1e6; rho=1450
    base=vol(mj,rho,1.0)
    rows.append(dict(name=name,T=T,note=note,MJ_kg=round(mj,2),GJ_m3={c:round(base*f,2) for c,f in (("worst",0.6),("mid",0.8),("best",1.0))}))
O["thermochem"]=rows
# 5 caloric and thermoelectric for cooling the package
CAL=[]
for name,dT,rc,f,cop in (("elastocaloric NiTi",{"worst":12,"mid":20,"best":30},3.2,{"worst":1.0,"mid":2.0,"best":3.5},{"worst":1.4,"mid":1.8,"best":3.5}),
                         ("magnetocaloric gadolinium (A)",{"worst":2,"mid":3,"best":5},2.4,{"worst":1.0,"mid":2.0,"best":5.0},{"worst":1.0,"mid":2.0,"best":4.0}),
                         ("electrocaloric ceramic/polymer film (A)",{"worst":1,"mid":3,"best":8},2.5,{"worst":1.0,"mid":5.0,"best":10.0},{"worst":2.0,"mid":5.0,"best":10.0})):
    for c in cases:
        W_cm3=rc*dT[c]*f[c]*0.5         # cooling power per cm3 of active material, half for regeneration/utilisation (A)
        tower_cm3=TOWER_W/W_cm3
        CAL.append(dict(effect=name,case=c,dTad_K=dT[c],freq_Hz=f[c],W_per_cm3=round(W_cm3,1),cm3_to_cool_one_tower=round(tower_cm3,1),tower_volume_cm3=round(TOWER_CM2*0.16,2),cop=cop[c]))
O["caloric"]=CAL
def te_cop(Tc,Th,ZT):
    dT=Th-Tc; Tm=(Th+Tc)/2; s=math.sqrt(1+ZT)
    return (Tc/dT)*(s-Th/Tc)/(s+1)
def te_eta(Tc,Th,ZT):
    s=math.sqrt(1+ZT); car=1-Tc/Th
    return car*(s-1)/(s+Tc/Th)
TE=[]
for c,ZT in (("worst",0.5),("mid",1.0),("best",2.0)):
    TE.append(dict(case=c,ZT=ZT,cop_lift20K=round(max(te_cop(358.15,378.15,ZT),0),2),cop_lift10K=round(max(te_cop(358.15,368.15,ZT),0),2),eta_gen_70_vs_30C=round(te_eta(303.15,343.15,ZT),4),eta_gen_100_vs_30C=round(te_eta(303.15,373.15,ZT),4)))
O["thermoelectric"]=TE
# 6 sCO2 minicycle numbers imported from sf_study
O["photochem"]=[dict(case="worst",STH=0.004,note="large panel array, 1600 h (Edgepedia)"),dict(case="mid",STH=0.01,note="lab flat panel"),dict(case="best",STH=0.092,note="record, concentrated light, 70 C")]
json.dump(O,open(HERE+"/results/ef_study.json","w"),indent=1)
for k in O: print(k, json.dumps(O[k])[:260])
