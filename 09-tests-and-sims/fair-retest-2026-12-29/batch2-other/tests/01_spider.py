
import json, math
out={}
# validation
P=63.64; v=2.0; cot=0.1
out['validation_anymal_implied_mass_kg']=P/(cot*9.81*v)
asimo=(38.4*10/0.5)/(510*(1600/3600))
out['validation_asimo_cot']=asimo; out['validation_asimo_error_pct']=100*(asimo-3.2)/3.2
trot=0.1/(1-0.83)
out['walk_vs_roll_same_robot']={'roll':0.1,'walk':trot,'walk_over_roll':trot/0.1}
out['hexapod_secondary']={'roll':2.41,'walk':6.05,'ratio':6.05/2.41}
# locomotion energy for a 13.5 t machine over 1 km
m=13500
for n,c in [('roll',0.1),('walk',trot)]:
    out[f'kWh_per_km_13.5t_{n}']=c*m*9.81*1000/3.6e6
# concrete printing upper bound from BOD2 geometry
vmax=0.5; h=0.075; w=0.5
out['bod2_geometric_ceiling_m3h']=vmax*h*w*3600
# hose DN50 velocity needed for that
A=math.pi*0.025**2
out['hose_velocity_at_ceiling_ms']=vmax*h*w/A
# equal-head comparison, 1000 t
mass=1000.0; heads=4; base_rate=0.8
base_h=mass/(heads*base_rate)
out['equal_heads_baseline_h_1000t_4heads_0.8th']=base_h
out['old_spider_rate_th']=0.4
out['old_spider_rate_equal_heads_h']=mass/(heads*0.4)
out['old_spider_rate_slowdown']=base_rate/0.4
out['breakeven_head_rate_th_for_10pct_win']=base_rate/0.9
# setup saving: gantry 6 h, spider assumed 0
for job in [10,50,100,500,1000]:
    t=job/(heads*base_rate)
    out[f'setup_saving_pct_{job}t']=100*6/(t+6)
# pouring vs printing
out['pump_m3h']=137
out['pump_th_at_2.4t_m3']=137*2.4
out['pump_over_0.8th_printer']=137*2.4/0.8
# WAAM
out['waam_kg_h']=3.2
out['waam_hours_per_tonne_one_head']=1000/3.2
# hexagon inside 2.6 m width
W=2.6
hexA=math.sqrt(3)/2*W*W  # flat-to-flat = W
out['hexagon_area_m2_flat_to_flat_2.6']=hexA
out['rectangle_same_length_area_m2']=W*(2*W/math.sqrt(3))
out['hexagon_share_of_bounding_rectangle']=hexA/(W*(2*W/math.sqrt(3)))
out['iso40_container_area_m2']=12.19*2.44
print(json.dumps(out,indent=1))
