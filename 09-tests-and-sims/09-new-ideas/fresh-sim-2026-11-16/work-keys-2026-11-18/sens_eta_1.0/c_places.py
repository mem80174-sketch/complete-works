# -*- coding: utf-8 -*-
"""PHASE A content: places and the gap screens requested to close ( 18 Nov: "Gaps? Moon etc?"), under the 12:58 AM words 'all the climates n space'
and 16 Nov 10:43 PM '', 10:55 PM 'optimize for each place and climate'. Inputs only; every number is A (public-typical, spot-checked later)."""
import sys; sys.path.insert(0,"/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-space-2026-11-18")
import content as SP
OLD=[(a,b,c,d) for a,b,c,d in SP.CLIM]          # E01..E14 from the space pass (id, name, source, the words)
# ambient inputs for the old places used by the media pack ranking (C): Tmin, Tmax, pressure kPa, humidity (0 dry..2 saturated/condensing), salt (0..2), dust (0..2), vacuum (bool), radiation (0..3)
ENVX={
"E01":dict(Tmin=10,Tmax=35,p=101,hum=1,salt=0,dust=0,vac=False,rad=0,g=9.81),
"E02":dict(Tmin=0,Tmax=50,p=101,hum=0,salt=0,dust=2,vac=False,rad=0,g=9.81),
"E03":dict(Tmin=5,Tmax=48,p=101,hum=1,salt=0,dust=2,vac=False,rad=0,g=9.81),
"E04":dict(Tmin=18,Tmax=38,p=101,hum=2,salt=1,dust=0,vac=False,rad=0,g=9.81),
"E05":dict(Tmin=-10,Tmax=36,p=101,hum=1,salt=0,dust=0,vac=False,rad=0,g=9.81),
"E06":dict(Tmin=-45,Tmax=25,p=101,hum=0,salt=0,dust=0,vac=False,rad=0,g=9.81),
"E07":dict(Tmin=-20,Tmax=28,p=70,hum=0,salt=0,dust=1,vac=False,rad=1,g=9.78),
"E08":dict(Tmin=10,Tmax=20,p=101,hum=1,salt=0,dust=1,vac=False,rad=0,g=9.81),
"E09":dict(Tmin=5,Tmax=15,p=101,hum=2,salt=1,dust=0,vac=False,rad=0,g=9.81),
"E10":dict(Tmin=4,Tmax=14,p=300,hum=2,salt=2,dust=0,vac=False,rad=0,g=9.81),
"E11":dict(Tmin=3,Tmax=8,p=300,hum=2,salt=0,dust=0,vac=False,rad=0,g=9.81),
"E12":dict(Tmin=-150,Tmax=120,p=0,hum=0,salt=0,dust=0,vac=True,rad=2,g=0.0),
"E13":dict(Tmin=-150,Tmax=120,p=0,hum=0,salt=0,dust=0,vac=True,rad=1,g=9.81),   # vacuum enclosure on Earth
"E14":dict(Tmin=0,Tmax=30,p=101,hum=2,salt=0,dust=0,vac=False,rad=0,g=9.81),
}
# NEW places to close the gaps. 'kind' tells which screen runs (sims_gap.py).
NEW=[
dict(id="P01",name="Moon surface, equator (day and night, about 29.5 Earth days)",kind="moon",Tmin=-173,Tmax=127,p=0,hum=0,salt=0,dust=2,vac=True,rad=3,g=1.62,
 days_dark_h=354.0,sun_S=1361.0,regolith_T_below_K=250.0,the="1:39 AM 18 Nov 'Gaps? Moon etc?'; 10:43 PM 16 Nov 'vacuums like in outer space'; 12:51 AM 17 Nov 'volcanic stuff'",src="public lunar data (A)"),
dict(id="P02",name="Moon pole, sunlit ridge and permanently shadowed crater",kind="moonpole",Tmin=-233,Tmax=-23,p=0,hum=0,salt=0,dust=2,vac=True,rad=3,g=1.62,
 shadow_T_K=(40.0,100.0),sun_elev_deg=1.5,the="1:39 AM 18 Nov 'Moon etc'",src="public lunar data (A)"),
dict(id="P03",name="Mars surface (thin carbon-dioxide air, dust storms)",kind="mars",Tmin=-125,Tmax=20,p=0.6,hum=0,salt=0,dust=2,vac=False,rad=2,g=3.71,
 gas="CO2",the="1:39 AM 18 Nov 'Moon etc' (planet surfaces)",src="public Mars data (A)"),
dict(id="P04",name="Venus surface (737 K, 92 bar) - stated honestly, not a target",kind="venus",Tmin=462,Tmax=470,p=9200,hum=0,salt=0,dust=0,vac=False,rad=0,g=8.87,
 the="1:39 AM 18 Nov 'Moon etc' (planet surfaces)",src="public Venus data (A)"),
]
GAPS=[   # X01..X07 from the space pass, now to be screened
dict(id="X01",name="Humid corrosion, salt air (coastal)",kind="corrosion",the="12:58 AM 18 Nov 'all the climates'; 10:55 PM 16 Nov 'each place and climate'"),
dict(id="X02",name="Dust and sand storms",kind="dust",the="12:58 AM 18 Nov 'all the climates'; 16 Nov question 'dust ... sand ... mud dirt'"),
dict(id="X03",name="Deep-sea pressure (1,000 m, 4,000 m, 11,000 m)",kind="deepsea",the="10:55 PM 16 Nov ''"),
dict(id="X04",name="Moon and planet surfaces (see P01 to P04)",kind="moonmars",the="1:39 AM 18 Nov 'Gaps? Moon etc?'"),
dict(id="X05",name="Radiation dose (orbit, high altitude, Moon, Mars)",kind="radiation",the="10:43 PM 16 Nov 'outer space'; CONCEPT 11.3 rad-hard latches (draft)"),
dict(id="X06",name="Shock, vibration and seismic loads",kind="shock",the="1:39 AM 18 Nov 'Gaps?'; the 1:23 AM 17 Nov sound / vibration direction (cooling, not shock)"),
dict(id="X07",name="Cold start (below freezing)",kind="coldstart",the="12:51 AM 17 Nov 'reverse' mode; 12:58 AM 18 Nov 'all the climates'"),
]
# gap-screen inputs
SHOCK=dict(
 loads=[("Handling drop, ground",100,0.5,"ms"),("Truck or rail transport",30,5,"ms"),("Vehicle (PPA-1 body, rough road)",15,10,"ms"),("Launch random vibration (GEVS-class)",6.8,None,"Grms"),
        ("Launch pyroshock",2000,0.2,"ms"),("Seismic floor, strong (PGA 0.5 g, floor x3)",1.5,None,"g"),("Seismic floor, very strong (PGA 1.0 g, floor x3)",3.0,None,"g"),("Moon or Mars landing (est.)",30,10,"ms")],
 asd_plateau_g2Hz=0.04, band=(20,2000),
 tower=dict(area_mm2=140.8,H_mm=1.0,rho_si=2330.0,bond_shear_MPa=50.0),
 package=dict(mass_g=1500.0,solder_balls=8000,ball_dia_mm=0.5,ball_shear_MPa=30.0),
 damping=dict(Q_bare=15.0,Q_gel=6.0,Q_foam=5.0,Q_powder=3.5),      # transmissibility at resonance (A)
 fn_Hz=[100,200,400,800,1600],
)
CORR=dict(  # ISO 9223 first-year corrosion rate bands, um per year (H)
 cats=["C1","C2","C3","C4","C5","CX"],
 Cu=[0.1,0.6,1.3,2.8,5.6,10.0],Zn=[0.1,0.7,2.1,4.2,8.4,25.0],Steel=[1.3,25,50,80,200,700],
 seals=dict(silicone=dict(P=4.0e-14),epoxy=dict(P=2.0e-15),hermetic=dict(P=0.0)),   # moisture permeability kg m / (m2 s Pa)  (A)
 case_L=10.0, wall_t_mm=3.0, life_yr=15.0, rh_out=0.8, T_out=30.0,
)
DUST=dict(conc_mg_m3=dict(clean=0.05,desert=0.3,storm=3.0),face_v_m_s=1.0,filter_g_m2=150.0,fouling_alpha_dust=0.30,alpha_clean=0.08)
DEEP=dict(depths_m=[1000,4000,11000],rho_sw=1030,g=9.81,vessel=dict(R_m=0.5,L_m=1.5),steel_allow_MPa=300.0,ti_allow_MPa=500.0,barus_1_per_Pa=2.0e-8,oil_bulk_GPa=1.5)
RADN=dict(
 # accumulated total ionising dose behind shield, krad(Si), for the mission life shown (H, order of magnitude)
 GEO_15yr_by_Al_mm={1:1000,3:300,6:100,10:50,15:25},
 LEO_5yr_by_Al_mm={1:60,3:20,6:8,10:4,15:2},
 moon_surface_mSv_per_day=0.38,mars_surface_mSv_per_day=0.67,
 # media tolerance, Mrad (H)
 polymer_Mrad={"PTFE":0.1,"silicone":10,"epoxy":100,"polyimide":1000,"polyethylene":100,"PIR foam":10,"mineral oil":50,"natural ester":20,"fluorinated fluid":5},
 chip_TID_krad=dict(commercial=30,hardened_by_design=300,rad_hard=1000),
 regolith_g_cm3=1.5,
)
COLD=dict(Tamb=[-20,-40,-55],T_dram_min=0,mass_g=1500.0,cp=0.8,self_heat_W=[50,200,500],coolants=["water","pgw","egw","glycw","soyester","pao","siloil","kformate"],
          viscosity_ratio_per_10C=1.9)
# place rows used for media ranking (C): old E01..E14 + new P01..P04
def all_places:
    out=[]
    for i,n,s,w in OLD: out.append(dict(id=i,name=n,src=s,the=w,**ENVX[i]))
    for p in NEW: out.append(dict(p))
    return out
