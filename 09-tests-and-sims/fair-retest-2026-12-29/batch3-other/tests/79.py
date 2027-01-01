import json, math
o={}
j=0.0215
for rho_,r,Rp in ((200,0.05,1),(50,0.1,5),(20,0.15,10)):
    a=math.sqrt(2*rho_/(r*Rp))
    o[f'atten_{rho_}']=a
    o[f'spacing_Mg_{rho_}']=2*math.acosh(0.9/0.1)/a
    o[f'spacing_Zn_{rho_}']=2*math.acosh(0.25/0.1)/a
sp=o['spacing_Mg_50']
o['pins_per_km_4_per_ring']=4*1000/0.0968
area=2*math.pi*0.1*1000
o['wall_m2_per_km']=area
# Mg 1000 Ah/lb at 50%
mg=1000/0.4536*0.5; al=1280/0.4536*0.9
o['mg_kg_per_km_yr_bare']=j*area*8760/mg
o['mg_kg_per_km_yr_coated']=j*area*0.1*8760/mg
o['al_kg_per_km_yr_coated']=j*area*0.1*8760/al
o['pin_g_for_5yr_coated']=o['mg_kg_per_km_yr_coated']*5*1000/o['pins_per_km_4_per_ring']
o['lining_mm_for_10yr_coated_al']=o['al_kg_per_km_yr_coated']*10/area/2700*1000
o['pressure_rating_left']=0.94
o['coil_nT_10mA']=4e-7*math.pi*0.01/(2*math.pi*0.1)*1e9
o['flow_mV']=2e-3*1*0.2*1000
print(json.dumps(o,default=float))
