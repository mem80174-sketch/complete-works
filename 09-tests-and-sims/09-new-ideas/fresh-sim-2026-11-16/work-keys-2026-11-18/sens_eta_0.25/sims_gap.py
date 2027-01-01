# -*- coding: utf-8 -*-
"""PHASE B3: gap screens X01..X07 and places P01..P04. Inputs from c_places.py (frozen content, with fix F2). Writes results/gaps.json. All numbers are screens (A), not designs."""
import json, math, random
import c_places as P, c_media as C
MAT=C.MATS; SIG=5.670374419e-8; R={}
# ---------------- X06 shock / vibration / seismic
S=P.SHOCK; g=9.81; T=S["tower"]; K=S["package"]; D=S["damping"]
m_t=T["area_mm2"]*1e-6*T["H_mm"]*1e-3*T["rho_si"]
ball_area=K["solder_balls"]*math.pi/4*(K["ball_dia_mm"]*1e-3)**2
rows=[]
for nm,a,dur,u in S["loads"]:
    if u=="Grms": a_pk=3*a; note="3-sigma of the random load"
    else: a_pk=a; note="peak"
    F_t=m_t*a_pk*g; tau_t=F_t/(T["area_mm2"]*1e-6)/1e6
    F_p=K["mass_g"]*1e-3*a_pk*g; tau_p=F_p/ball_area/1e6
    rows.append(dict(load=nm,peak_g=a_pk,note=note,tower_bond_shear_MPa=round(tau_t,4),tower_SF=round(T["bond_shear_MPa"]/tau_t,0),package_ball_shear_MPa=round(tau_p,2),package_SF=round(K["ball_shear_MPa"]/tau_p,1)))
R["X06_static"]=rows
# Miles random vibration: g_rms = sqrt(pi/2 * fn * Q * ASD)
mi=[]
for fn in S["fn_Hz"]:
    for med,Q in D.items():
        grms=math.sqrt(math.pi/2*fn*Q*S["asd_plateau_g2Hz"]); a3=3*grms; disp=a3*g/(2*math.pi*fn)**2*1e6
        mi.append(dict(fn=fn,medium=med,Q=Q,g_rms=round(grms,1),g_3sigma=round(a3,1),disp_3sigma_um=round(disp,1),ball_SF=round(K["ball_shear_MPa"]/(K["mass_g"]*1e-3*a3*g/ball_area/1e6),1)))
R["X06_miles"]=mi
# Steinberg-style 3-sigma displacement limit (A): Z_allow[in]=0.00022 B/(C h r sqrt(L)); B board 6 in, C 1.0, h 0.062 in, r 1.0, L 0.43 in
Zin=0.00022*6/(1.0*0.062*1.0*math.sqrt(0.43)); R["X06_steinberg_limit_um"]=round(Zin*25400,0)
R["X06_best_damping"]={fn:min([m for m in mi if m["fn"]==fn],key=lambda m:m["g_rms"])["medium"] for fn in S["fn_Hz"]}
R["X06_worst_case_ok"]=all(m["disp_3sigma_um"]<R["X06_steinberg_limit_um"] for m in mi if m["fn"]>=200)
# ---------------- X01 corrosion
Cc=P.CORR; cor=[]
for i,c in enumerate(Cc["cats"]):
    cor.append(dict(cat=c,Cu_um_yr=Cc["Cu"][i],Zn_um_yr=Cc["Zn"][i],Steel_um_yr=Cc["Steel"][i],years_to_lose_5um_Cu=round(5/Cc["Cu"][i],1),Cu100um_life_yr=round(100/Cc["Cu"][i],0),Steel6mm_loss_mm_in_life=round(Cc["Steel"][i]*Cc["life_yr"]/1000,2)))
R["X01_corrosion"]=cor
# seal ingress over life: seal ring perimeter 2 m, bead 3 mm high, path 5 mm
A=2.0*3e-3; Lp=5e-3; psat=4240.0*Cc["rh_out"]; t=Cc["life_yr"]*3.156e7
ing={}
for k,v in Cc["seals"].items():
    mass=v["P"]*A*psat/Lp*t; ing[k]=dict(P=v["P"],water_g_over_life=round(mass*1e3,2),silica_gel_kg=round(mass/0.25,3))
R["X01_seal"]=ing
R["X01_note"]="hermetic (glass or metal) seals give zero ingress; desiccant sizing for the silicone-ring case = water / 0.25 g per g (A)"
# ---------------- X02 dust
Dd=P.DUST; du=[]
for nm,c in Dd["conc_mg_m3"].items():
    flux=c*1e-3*Dd["face_v_m_s"]*3600     # g/m2/h
    du.append(dict(env=nm,mg_m3=c,filter_load_g_m2_h=round(flux,3),hours_to_full=round(Dd["filter_g_m2"]/flux,0),days_to_full=round(Dd["filter_g_m2"]/flux/24,1)))
R["X02_filter"]=du
R["X02_sealed_note"]="sealed case with liquid loop and outside radiator removes the filter; radiator fouling takes dust coat alpha from 0.08 to 0.30 (see X04 for the cost)"
# ---------------- X03 deep sea
De=P.DEEP; deep=[]
for h in De["depths_m"]:
    p=De["rho_sw"]*De["g"]*h
    sph_steel=0.5*(1/(1-1.5*p/(De["steel_allow_MPa"]*1e6))**(1/3)-1) if 1.5*p<De["steel_allow_MPa"]*1e6 else None
    cyl=0.5*(1/math.sqrt(1-2*p/(De["steel_allow_MPa"]*1e6))-1) if 2*p<De["steel_allow_MPa"]*1e6 else None
    cylTi=0.5*(1/math.sqrt(1-2*p/(De["ti_allow_MPa"]*1e6))-1) if 2*p<De["ti_allow_MPa"]*1e6 else None
    dens=lambda ro,ri,L,rho: math.pi*(ro**2-ri**2)*L*rho/1e3
    cyl_mass=dens(0.5+cyl,0.5,1.5,7850) if cyl else None
    deep.append(dict(depth_m=h,P_MPa=round(p/1e6,1),sealed_sphere_wall_mm_steel=round(sph_steel*1e3,0) if sph_steel else None,sealed_cyl_wall_mm_steel=round(cyl*1e3,0) if cyl else None,sealed_cyl_wall_mm_ti=round(cylTi*1e3,0) if cylTi else None,
        sealed_cyl_steel_tonnes=round(cyl_mass,1) if cyl_mass else None,oil_filled_wall_mm=3,oil_viscosity_rise=round(math.exp(De["barus_1_per_Pa"]*p),2),oil_compression_pct=round(100*p/(De["oil_bulk_GPa"]*1e9),2),foamglass_ok=h<100))
R["X03_deep"]=deep
R["X03_note"]="oil-filled pressure-compensated case keeps the wall thin; cost is oil viscosity (x10 at 11 km) and 7.6 % volume compensator. Foam glass crushes near 100 m depth (closed cell, A)."
# ---------------- X05 radiation
Rd=P.RADN; rad={}
rad["GEO_15yr"]=[dict(Al_mm=k,krad=v,Al_g_cm2=round(k/10*2.7,2),regolith_cm_equiv=round(k/10*2.7/Rd["regolith_g_cm3"],1)) for k,v in Rd["GEO_15yr_by_Al_mm"].items()]
rad["LEO_5yr"]=[dict(Al_mm=k,krad=v) for k,v in Rd["LEO_5yr_by_Al_mm"].items()]
def need(table,limit): 
    ok=[k for k,v in sorted(table.items()) if v<=limit]; return ok[0] if ok else None
rad["shield_needed_Al_mm"]={f"{cl} ({lim} krad)":dict(GEO=need(Rd["GEO_15yr_by_Al_mm"],lim),LEO=need(Rd["LEO_5yr_by_Al_mm"],lim)) for cl,lim in Rd["chip_TID_krad"].items()}
# surface TID: absorbed ~ dose-equivalent / 2.5 (A); mSv/day -> krad over 15 yr: 1 mGy = 0.1 rad
def surf(msv_day): mgy=msv_day/2.5; return mgy*365*15*0.1/1000.0
rad["moon_15yr_krad"]=round(surf(Rd["moon_surface_mSv_per_day"]),3); rad["mars_15yr_krad"]=round(surf(Rd["mars_surface_mSv_per_day"]),3)
rad["polymer_vs_GEO_1mmAl_Mrad"]=[dict(poly=k,tol_Mrad=v,ok=v>1.0) for k,v in Rd["polymer_Mrad"].items()]
rad["note"]="Moon and Mars surface TID is tiny over 15 years; the surface risk is single-event upsets (error correction) and solar particle events, not total dose"
R["X05_rad"]=rad
# ---------------- X07 cold start
Co=P.COLD; cs=[]
for Ta in Co["Tamb"]:
    dT=0-Ta; Q_pkg=Co["mass_g"]*1e-3*Co["cp"]*1e3*dT
    for Lloop,m_cool in ((5,5.5),(40,44)):
        Q_loop=m_cool*3.3e3*dT
        for sh in Co["self_heat_W"]:
            cs.append(dict(Tamb=Ta,loop_L=Lloop,self_heat_W=sh,Q_pkg_kJ=round(Q_pkg/1e3,1),Q_loop_MJ=round(Q_loop/1e6,2),warm_min=round((Q_pkg+Q_loop)/sh/60,1),naac_pack_kg=round((Q_pkg+Q_loop)/(MAT["naac"]["Lh"]*1e3),2)))
R["X07_heat"]=cs
fr=[]
for c in Co["coolants"]:
    m=MAT[c]; mu=m.get("mu",1.0); row=dict(coolant=c,Tlo=m["Tlo"])
    for Ta in Co["Tamb"]:
        if Ta<m["Tlo"]: row[f"{Ta}C"]="frozen or past pour point"
        else: row[f"{Ta}C"]=f"{mu*Co['viscosity_ratio_per_10C']**((20-Ta)/10):.0f} mPa s"
    fr.append(row)
R["X07_coolant"]=fr
# ---------------- X04 Moon / Mars / Venus
def qnet(Tr_C,eps,alpha,S_in,Tg,Fg,Tsky=3.0,sides=1):
    Tr=Tr_C+273.15; return sides*(eps*SIG*(Tr**4-Fg*Tg**4-(1-Fg)*Tsky**4))-alpha*S_in
moon=[]
for geom,Fg,S_noon in (("horizontal facing up (OSR)",0.0,1361.0),("vertical, edge-on to noon sun",0.5,0.0)):
    for Tr in (45,65,85):
        for alp,tag in ((0.08,"clean OSR"),(0.30,"dust-coated")):
            for phase,Tg,S_in in (("noon",390.0,S_noon),("night",100.0,0.0)):
                q=qnet(Tr,0.8,alp,S_in,Tg,Fg)
                moon.append(dict(geom=geom,T_loop_C=Tr,surface=tag,phase=phase,q_W_m2=round(q,0),area_m2_per_100kW=round(1e5/q,0) if q>20 else None))
R["X04_moon_radiator"]=moon
dust_cut={}
for Tr in (45,65,85):
    cl=qnet(Tr,0.8,0.08,1361.0,390.0,0.0); du_=qnet(Tr,0.8,0.30,1361.0,390.0,0.0); dust_cut[Tr]=dict(clean=round(cl),dusty=round(du_),loss_pct=round(100*(1-du_/cl),0))
R["X04_moon_dust_loss_noon"]=dust_cut
# survival over the 354 h night for a 2 m2 enclosure holding 273 K: bare black vs MLI vs regolith burial
Aenc=2.0; Tin=273.0; hours=C.__dict__.get("x",354.0)
night_h=354.0
bare=Aenc*0.8*SIG*(Tin**4-100.0**4)                      # W, bare surface, sees 100 K regolith
mli=Aenc*0.0003*(Tin-100.0)/0.05                          # W, 50 mm effective MLI, k_vac 0.0003 (A)
bury=4*math.pi*0.5*0.01*(Tin-250.0)                       # W, buried sphere R 0.5 m, loose regolith k 0.01 (A), sub-surface 250 K
bury2=4*math.pi*0.5*0.01*(Tin-250.0)
R["X04_moon_night_hold"]=dict(bare_W=round(bare,0),bare_kWh=round(bare*night_h/1e3,0),MLI_W=round(mli,2),MLI_kWh=round(mli*night_h/1e3,2),buried_W=round(bury,2),buried_kWh=round(bury*night_h/1e3,2),
    note="to hold 273 K for 354 h; bare black box needs about a hundred kWh, MLI or regolith burial about 1 kWh or less (A)")
# burial cannot reject heat: steady conduction to sub-surface regolith from a 330 K box
R["X04_moon_burial_reject_W"]=dict(k_loose_0p01=round(4*math.pi*0.5*0.01*(330.0-250.0),1),k_compact_0p1=round(4*math.pi*0.5*0.1*(330.0-250.0),1),note="buried box rejects only a few to tens of watts; burial is an insulator and shield, not a radiator")
# Moon pole
pole=[]
for Tr_C in (-190,-150,25,65,85):
    q=0.9*SIG*((Tr_C+273.15)**4-50.0**4)*2
    pole.append(dict(radiator_C=Tr_C,q_W_m2_two_sided=round(q,1),area_m2_per_100kW=round(1e5/q,0) if q>1 else None))
R["X04_moon_pole"]=pole
R["X04_moon_pole_note"]="a 83 to 123 K (-190 to -150 C) radiator rejects only about 4 to 23 W/m2 two-sided (thousands of m2 per 100 kW); polar shadow helps room-temperature radiators (1,300 W/m2 two-sided at 65 C) and cold quantum racks need a cryocooler anyway (HoldGate and TwinPath are classical, so no cryo is required for them)"
# Mars
mars=[]
for Tr in (45,65,85):
    q=qnet(Tr,0.9,0.15,0.0,200.0,0.5,Tsky=150.0)       # vertical radiator, ground 200 K, sky 150 K (A), night/clean
    qd=qnet(Tr,0.9,0.45,0.0,200.0,0.5,Tsky=150.0)
    mars.append(dict(T_loop_C=Tr,q_clean_W_m2=round(q,0),area_m2_per_100kW=round(1e5/q,0)))
R["X04_mars_radiator"]=mars
rho_m=0.6e3/(188.9*210.0); rho_e=1.2
R["X04_mars_convection"]=dict(rho_kg_m3=round(rho_m,3),forced_h_ratio_vs_earth=round((rho_m/rho_e)**0.8,3),note="forced air convection about 30 times weaker than on Earth at equal speed; radiators and sealed liquid loops are the cooling path")
R["X04_mars_gravity"]=dict(g=3.71,thermosyphon_head_ratio=round(9.81/3.71,2),note="gravity-driven loops (thermosyphon, flood-gate) need 2.6x the height or a pump; wick or capillary loops are gravity-independent")
# Paschen CO2 at 600 Pa (4.5 Torr): V_b = B p d / (ln(A p d) - ln ln(1+1/gamma)); A=20, B=466 per (cm Torr), gamma 0.01 (A)
A_,B_,gam=20.0,466.0,0.01; p_torr=600/133.322; pas=[]
for d_mm in (0.05,0.1,0.2,0.5,1,2,5,10,15,20,30,50):
    pd=p_torr*d_mm/10; den=math.log(A_*pd)-math.log(math.log(1+1/gam))
    V=B_*pd/den if den>0.05 else None
    pas.append(dict(gap_mm=d_mm,pd_torr_cm=round(pd,3),V_breakdown=round(V,0) if V else None,state=("gas breakdown at %d V"%round(V,0) if V else "below the formula range: no gas breakdown, limited by field emission and surface")))
Vmin=2.718*B_/A_*math.log(1+1/gam); R["X04_paschen_mars"]=dict(rows=pas,V_min_CO2=round(Vmin,0),bus_V=800,unsafe_gaps_mm=[r["gap_mm"] for r in pas if r["V_breakdown"] and 0<r["V_breakdown"]<800],
    note="gaps in the range where breakdown voltage is near or below the 800 V DC bus need solid insulation, a pressurised sealed case, or gaps under 0.1 mm (A)")
# Venus
Th=737.0+50; Tc=358.0; cop=0.5*Tc/(Th-Tc); R["X04_venus"]=dict(cop=round(cop,2),total_reject_multiple=round(1+1/cop,1),note="reject to a 737 K sink needs a heat pump: about 3.4x the package power must leave through a 92 bar, 737 K surface; not a target")
json.dump(R,open("results/gaps.json","w"),indent=1)
print({k:(v if not isinstance(v,(list,dict)) else "...") for k,v in R.items()})
