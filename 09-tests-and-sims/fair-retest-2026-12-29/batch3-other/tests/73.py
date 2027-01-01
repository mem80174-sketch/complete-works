import json
o={}
o['us_total']=38; o['us_build']=24; o['taiwan_total']=19; o['taiwan_build']=13
o['target_after_permit']=18
o['saving_vs_us_build_pct']=100*(1-18/24)
o['vs_taiwan_build_pct']=100*(18/13-1)
o['first_fab_total_months']=[18+24,18+48]
o['neon_t_yr']=50000*2.0*18.2e-6*0.95*0.9*8760/1000
o['kr_t_yr']=50000*2.0*1.14e-6*0.9*3.749*8760/1000
o['xe_t_yr']=50000*2.0*0.087e-6*0.9*5.894*8760/1000
# whole park
for n in (4,8):
    for pre in (24,48):
        # average months from each fab's go-ahead to first wafer, pre-permitting charged to the first fab
        o[f'park_{n}_pre{pre}_avg_months']=(pre+18*n)/n
o['neon_m3_yr']=o['neon_t_yr']*1000/0.9
o['neon_value_M_yr']=[o['neon_m3_yr']*12.23/1e6,o['neon_m3_yr']*38.5/1e6]
o['neon_scanners_supplied']=o['neon_m3_yr']/800
o['spares_saved_share_4fabs']=1-3/(3*4)
print(json.dumps(o))
