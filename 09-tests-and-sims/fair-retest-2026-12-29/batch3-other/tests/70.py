import json
# Weight shares are the original estimate's assumptions (no breakdown in the filing).
o={}
full=101600
for lab,sf,cov,isl in (('A',0.5,0.6,400),('B',0.7,0.8,550)):
  for sand in (0.15,0.30,0.40):
    net=20250*sf*0.12+18000*cov*sand+isl-6000*0.14
    o[f'{lab}_net_pct_sand{sand}']=round(100*net/full,2)
o['foam_t_6000m3']=[6000*0.115,6000*0.165]
o['buoyancy_kept_t']=6000*0.85*(1025-115)/1000
o['fatigue_stress_increase_pct']=100*(1/0.88-1)
o['buckling_stress_ratio']=0.88**2
o['tension_capacity_ratio']=690*0.88/552
# whole hull
o['flood_water_empty_t']=6000*1.025
o['flood_water_filled_t']=6000*0.15*1.025
o['flood_avoided_pct_of_displacement']=100*6000*0.85*1.025/full
# fuel saving from lower displacement: resistance ~ disp^(2/3)
o['resistance_saving_pct']=[100*(1-(1-x)**(2/3)) for x in (0.024,0.071)]
# steel-cement-steel: 2x10 mm steel + 200 mm concrete vs 20 mm plate
o['scs_kg_m2']=0.02*7850+0.2*2400
o['plate_kg_m2']=0.02*7850*1.4
o['scs_to_plate']=o['scs_kg_m2']/o['plate_kg_m2']
# sandwich bending stiffness per mass: two 4 mm faces 100 mm apart vs 12 mm plate
I_s=2*(0.004*0.05**2); I_p=0.012**3/12
o['sandwich_stiffness_ratio_vs_12mm_plate']=I_s/I_p
print(json.dumps(o))
