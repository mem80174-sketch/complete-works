import json, math
o={}
salt=35.9
o['boil_MJ_per_m3']=989*2.257
o['latent_MJ_per_m3_salt']=salt*0.248
o['cycles_to_repay_boiling']=o['boil_MJ_per_m3']/o['latent_MJ_per_m3_salt']
o['salt_Wh_per_kg']=1000/11
o['liion_Wh_per_kg']=200
o['conc_kWh_per_m3']=0.85
o['conc_Wh_per_kg']=0.85/2
o['conc_round_trip']=[0.21,0.42]
o['mg_kWh_per_kg']=2.2*1.3
o['ro_kWh_per_m3']=3.5
# exhaust availability: large two-stroke exhaust ~250 C after turbo
o['melt_C']=388.5
o['share_of_exhaust_above_melt_from_450']= (450-388.5)/(450-150)
print(json.dumps(o,default=float))
