import json, math
o={}
MW=100; A=1e5  # filing: 1 kW/m2 hall floor
fac=MW*17.6e6
o['facility_cost_B']=fac/1e9
acre=4046.86
o['land_returned_acres']=A/acre
o['farmland_value_M']=A/acre*6020/1e6
o['farmland_value_pacific_M']=A/acre*10080/1e6
o['campus_acres_0.35_0.9']= [MW*0.35,MW*0.9]
o['returned_share_of_campus_pct']=[100*(A/acre)/(MW*x) for x in (0.9,0.35)]
yd=1.30795
# excavation: hall height 8 m (assumed) + 2 m cover; half buried and fully buried
for name,depth in [('half',4+2),('full',8+2)]:
    v=A*depth*yd
    o[f'excavation_{name}_Myd3']=v/1e6
    o[f'excavation_{name}_M_highway_8'] = v*8/1e6
    o[f'excavation_{name}_M_building_18_35']=[v*18/1e6,v*35/1e6]
# roof load
cover=2.0; rho=1800
q=cover*rho*9.81/1000
o['cover_load_kPa']=q
o['cover_load_psf']=q*20.885
# slab thickness for a two-way slab: span/thickness ~ 20 under heavy load (engineering rule of thumb, assumed)
for L in (6,8,10):
    h=L/20
    o[f'roof_thickness_m_span{L}']=h
# cost: elevated deck $16-24/sqft for 5-8 in. Scale by thickness.
sqft=A*10.7639
h=0.4
scale=h/0.165
o['roof_cost_M_0.4m']=[sqft*16*scale/1e6, sqft*24*scale/1e6]
o['waterproofing_M']=[sqft*12/1e6, sqft*18/1e6]
# credit for the ordinary roof not built: assume $15-25/sqft (assumed)
credit=[sqft*25/1e6, sqft*15/1e6]
o['ordinary_roof_credit_M']=credit
lo=o['excavation_half_M_highway_8']+o['roof_cost_M_0.4m'][0]+o['waterproofing_M'][0]-credit[0]
hi=o['excavation_full_M_building_18_35'][1]+o['roof_cost_M_0.4m'][1]+o['waterproofing_M'][1]-credit[1]
o['extra_cost_M']=[lo,hi]
o['extra_cost_pct_of_facility']=[100*lo*1e6/fac,100*hi*1e6/fac]
o['land_price_per_acre_to_pay_back']=[lo*1e6/(A/acre),hi*1e6/(A/acre)]
# noise: mass law
m=cover*rho+0.4*2400
o['mass_law_TL_dB_250Hz']=20*math.log10(m*250)-47
o['mass_law_TL_dB_63Hz']=20*math.log10(m*63)-47
# heat reuse
for g in (250,430):
    o[f'greenhouse_heat_on_hall_footprint_GWh_yr_{g}']=A*g/1e6
    o[f'share_of_IT_heat_pct_{g}']=100*(A*g)/(MW*1000*8760)
o['greenhouse_km2_for_30pct_export_340']=(0.3*MW*1000*8760)/340/1e6
# water capture with equal cooling plant
def psat(T): return 0.61094*math.exp(17.625*T/(T+243.04))
o['validation_psat30']=psat(30); o['err30_pct']=100*(psat(30)/4.247-1)
k=1.741; z=2.0
for Tm in (5,10,15,20,24):
    flux=k*(30-Tm)/z
    o[f'flux_W_m2_mean{Tm}']=flux
    o[f'capture_pct_hall_mean{Tm}']=100*flux*A/1e8
    o[f'capture_pct_1.1km2_mean{Tm}']=100*flux*1.1e6/1e8
o['WUE_equal_plant_baseline']=1.8
o['WUE_dataplex_hall_10C']=1.8*(1-o['capture_pct_hall_mean10']/100)
o['WUE_dataplex_1.1km2_10C']=1.8*(1-o['capture_pct_1.1km2_mean10']/100)
# cover temperature swing
o['swing_left_2m']=[0.316,0.532]
print(json.dumps(o,indent=1))
