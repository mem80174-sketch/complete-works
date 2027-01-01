import json, math
o={}
base=33700/176
o['base_Wh_mi']=base
o['target_Wh_mi']=33700/200
o['cut_needed_pct']=100*(1-o['target_Wh_mi']/base)
aero=60.73/0.892; roll=49.02/0.892
for lab,a,r in (('low',0.0,0.0),('mid',0.04,0.05),('high',0.08,0.10),('generous',0.15,0.15)):
    w=base-aero*a-roll*r
    o[f'mpge_{lab}']=round(33700/w,1)
o['aero_cut_needed_alone_pct']=100*(base-o['target_Wh_mi'])/aero
o['lossless_charging_mpge']=33700/(base-20.69)
o['filed_mid_mpge']=179.16
print(json.dumps(o,default=float))
