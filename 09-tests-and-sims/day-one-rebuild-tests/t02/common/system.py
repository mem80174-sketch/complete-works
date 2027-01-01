import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from model import *
RAW=os.path.join(HERE,'..','raw')
R={n:json.load(open(os.path.join(RAW,n+'.json'))) for n in ('001','002','003','004','005','006','007')}
P=I('rack','power_kW')*1e3; npk=I('rack','packages'); V=I('rack','bus_V')
bits=R['001']['tower']['package_Tbps']*1e12
hbm=R['001']['tower']['hbm_pJ']
# The rest of the rack is the same on both sides; only the memory link, power path, storage and cooling change.
other=P-hbm*1e-12*bits*npk
def system(link_pJ,bus_W,contact_W,intake_W,cool_frac,recycle_W,ctrl_gain=0.0,ctrl_W=0.0):
    it=other+link_pJ*1e-12*bits*npk
    dist=bus_W+contact_W+intake_W
    shelf=(it+dist)*(1/I('rack','shelf_eff')-1)
    cool=cool_frac*it
    total=it+dist+shelf+cool-recycle_W+ctrl_W
    work=npk*(1+ctrl_gain)
    return dict(it_W=it,link_W=link_pJ*1e-12*bits*npk,dist_W=dist,shelf_W=shelf,cool_W=cool,recycle_W=recycle_W,total_W=total,work_per_kW=work/(total/1000))
bus=R['005']['conductors']['copper']['loss_W']; con=R['002']['contact_W']
cool=R['007']['immersion_overhead']
base=system(hbm,bus,con,0,cool,0)
out={'baseline':base}
t=R['001']['tower']
out['as_filed_combined']=system(t['combined_pJ'],R['005']['split_feed_with_feeder']['0.2'],con,R['002']['hts_intake']['cryo_W'],cool,R['004']['heat_recycle']['ZT1.0_share0.5']['W'])
out['best_kept_options']=system(t['holdgate_single_path_pJ'],R['005']['split_feed_with_feeder']['0.2'],R['002']['open_side']['4']['contact_W'],0,cool,R['004']['heat_recycle']['ZT1.0_share0.5']['W'],R['006']['oracle_gain'])
out['optimistic_parts']=system(t['native_8G_best_pJ'],R['005']['split_feed_with_feeder']['0.2'],R['002']['open_side']['4']['contact_W'],0,cool,R['004']['heat_recycle']['ZT1.0_share0.5']['W'],R['006']['oracle_gain'])
# baseline given the same freedoms: multi-feed, heat recovery, oracle control
out['baseline_same_freedom']=system(hbm,R['005']['split_feed_with_feeder']['0.2'],R['002']['open_side']['4']['contact_W'],0,cool,R['004']['heat_recycle']['ZT1.0_share0.5']['W'],R['006']['oracle_gain'])
for k,v in out.items(): v['vs_baseline_pct']=100*(v['total_W']/base['total_W']-1); v['energy_usd_yr']=v['total_W']/1000*8760*I('cost','usd_kWh')
# break-even link energy for the best-kept system to match baseline
def f(x): return system(x,R['005']['split_feed_with_feeder']['0.2'],R['002']['open_side']['4']['contact_W'],0,cool,R['004']['heat_recycle']['ZT1.0_share0.5']['W'])['total_W']-base['total_W']
out['breakeven_link_pJ']=bisect(f,0.01,2)
# energy balance check
b=out['baseline']; assert abs(b['it_W']+b['dist_W']+b['shelf_W']+b['cool_W']-b['total_W'])<1e-6
# density
out['density']=dict(rack_kW_m3=R['007']['rack_kW_m3'],container_ratio=R['007']['container']['packed_svc0.3_util0.2']['ratio'])
save('system',out)
