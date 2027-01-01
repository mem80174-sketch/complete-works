import json
o={}
for k in (1.5,1.7,2.5):
  for w in (80,160): o[f'need_{k}_{w}']=200*k+w
o['pack_mass_t_400_700']=[400/150,700/150]
o['semi_500mi_kWh']=500*1.7
o['ePTO_8h_kWh']=25*8
# whole vehicle
o['floor_gain_pct']=100*(224/102-1)
o['bay_floor_m2_closed_open']=[2.59*10,5.69*10]
o['lift_energy_kWh_3t_1.8m']=3000*9.81*1.8/0.5/3.6e6
o['pack_share_of_30t_pct']=[100*400/150/30,100*700/150/30]
# interlock: each of five hazards guarded by an enforced sensor instead of an operator check.
# Human error per step 0.01 and sensor miss 0.001 are illustrative assumptions.
o['unsafe_prob_operator_5steps']=1-(1-0.01)**5
o['unsafe_prob_interlock_5steps']=1-(1-0.001)**5
o['clinic_cost_range']=[150000,400000]
print(json.dumps(o))
