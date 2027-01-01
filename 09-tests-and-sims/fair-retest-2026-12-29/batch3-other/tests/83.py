import json, math
o={}
m=2000; v=250/3.6
o['v_ms']=v
for R in (500,1000,2000):
    o[f'lateral_g_R{R}']=v*v/R/9.81
    o[f'lateral_kN_R{R}']=m*v*v/R/1000
# magnetic pressure B^2/2mu0
for Bt in (0.1,0.3,0.5):
    o[f'mag_kPa_{Bt}T']=Bt**2/(2*4e-7*math.pi)/1000
o['area_m2_for_0.3g_at_0.1T']=0.3*m*9.81/(0.1**2/(2*4e-7*math.pi))
# electrostatic limit in air
E=3e6
o['electrostatic_Pa']=0.5*8.854e-12*E**2
# tunnel drag: blockage
At=12; Ac=2.3
o['blockage']=Ac/At
o['drag_multiplier_in_tube']=1/(1-Ac/At)**2
o['drag_kW_open']=0.5*1.2*v**3*0.25*2.3/1000
o['drag_kW_tube']=o['drag_kW_open']*o['drag_multiplier_in_tube']
o['altitude_drag_saving_pct_100m']=100*(1-math.exp(-100/8400))
o['regen_kWh_100m_drop']=m*9.81*100*0.7/3.6e6
o['loop_M_per_mile']=47/1.7
o['viaduct_M_per_mile']=129
o['maglev_M_per_km_2002']=59.5
o['capacity_veh_h_2s_headway']=1800
print(json.dumps(o,default=float))
