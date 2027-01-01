import json, math
o={}
o['recx_days']=6
o['hexformer_days']=[2,5]
o['structural_stray_share']=0.05
o['loss_cut_pct']=[100*0.05*x for x in (0.5,0.7,0.9)]
# value on 100 MVA at 0.5% loss
loss=100*0.005
o['loss_MW_100MVA']=loss
o['saving_usd_yr']=[loss*x/100*8760*86.2 for x in o['loss_cut_pct']]
# spare inventory cost
o['spare_fleet_share_1_per_20']=0.05
# splitting into pods raises surface and losses: scaling ~ rating^0.75
for n in (6,9):
    o[f'pod_loss_increase_pct_{n}']=100*(n*(1/n)**0.75-1)
o['n1_capacity']=[5/6,8/9]
# heat available
o['waste_heat_kW']=loss*1000
o['field_kV_mm_500kV_15mm']=500/15
print(json.dumps(o,default=float))
