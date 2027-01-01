import json, math
o={}
D=100; s=D/math.sqrt(3); A=3*math.sqrt(3)/2*s*s
o['area_m2']=A
o['rib_kg_m2']=27.5
o['rib_vs_spaceframe_pct']=100*(27.5/22.5-1)
# area-weighted IR rejection without the 2.4 multiplier
f=0.3
o['ir_rejection_area_weighted']=(1-f)*0.18+f*0.92
o['ir_rejection_filed']=0.7128
o['daylight']=(1-f)*0.88+f*0.42
o['pv_avg_W_m2']=f*220*0.18*0.85
o['pv_MWh_yr_per_dome']=o['pv_avg_W_m2']*A*8760/1e6
# heat loss
skin=A*1.3
o['heat_loss_kW_at_20K']=1.9*skin*20/1000
o['vent_loss_kW_at_20K']=1.155/1000*skin*1.2*1005*20/1000
o['pv_share_of_heat_loss_pct']=100*o['pv_avg_W_m2']*A/1000/(o['heat_loss_kW_at_20K']+o['vent_loss_kW_at_20K'])
# solar gain
o['solar_gain_MW_peak']=950*A*(1-o['ir_rejection_area_weighted']*0.5-0.3*0.4)/1e6
# cluster wall savings: roof dominates envelope
wall=6*s*10
for n,red in ((3,1/3),(7,4/7),(19,14/19)):
    env=skin+wall
    o[f'envelope_saving_pct_N{n}']=100*wall*red/env
o['cladding_usd_m2_filed']=561
o['etfe_installed']=[650,950]
o['land_gain_vs_circles_pct']=100*(1/0.9069-1)
print(json.dumps(o,default=float))
