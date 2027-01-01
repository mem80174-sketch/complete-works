import json
o={}
lhv=35.8/3.6
fuel=98*lhv
par=59.1
o['fuel_kWh_t']=fuel
o['validation_tedom_Q800_kW']=1856*0.431
hub=0.431
gge=120214*0.000293071
refuse=gge/(5.2392*1.609344); c8=gge/(6.3048*1.609344)
o['refuse_kWh_km']=refuse; o['class8_kWh_km']=c8
e_ref=2*refuse/10
e_c8=2*c8/20
o['e_refuse_10t']=e_ref; o['e_class8_20t']=e_c8
def e_best(d):
    # baseline picks the cheaper haul: direct refuse truck or transfer + Class 8. Transfer handling ignored (favors baseline).
    return min(e_ref,e_c8)
cont_fuel_kW=1000/365*fuel/24
o['container_fuel_kW']=cont_fuel_kW
engines=[(30,0.309),(50,0.326),(80,0.350),(100,0.366),(180,0.391),(350,0.402)]
rows=[]
for kw,eff in engines:
    gap=fuel*(hub-eff)
    gapf=gap/hub
    n=kw/eff/cont_fuel_kW
    rows.append(dict(kW=kw,eff=eff,containers_linked=round(n,1),gap_elec=round(gap,1),dstar_refuse=round(gapf/e_ref,1),dstar_class8=round(gapf/e_c8,1)))
o['engines']=rows
# digestate backhaul: return trip of a truck that would otherwise run empty. Extra fuel for loaded return.
biogas=98*0.717+(98/0.626*0.374)*1.977
dig=(1000-biogas)/1000
o['digestate_fraction']=dig
# If digestate must be hauled back on a dedicated trip, the haul saving shrinks to the biogas share.
o['dstar_dedicated_digestate_haul_micro30']=rows[0]['dstar_class8']/(1-dig)
# Backhaul: loaded truck uses more than empty. Use 30% extra over empty as a sensitivity (assumed).
o['dstar_backhaul_extra_30pct_micro30']=rows[0]['dstar_class8']/(1-0.15)
def net(d,eff=None):
    h=fuel*hub-par-e_best(d)*d*hub
    if eff is None: return h
    m=fuel*eff-par
    return max(h,m)
for eff,name in [(0.309,'single'),(0.366,'linked100'),(0.391,'linked180')]:
    ds=list(range(5,61,5))
    b=sum(net(d) for d in ds); s=sum(net(d,eff) for d in ds)
    o[f'typical_5_60km_gain_pct_{name}']=100*(s/b-1)
    for d in (100,200,300,500,800):
        o[f'remote_{d}km_gain_pct_{name}']=100*(net(d,eff)/net(d)-1)
    # distance where gain reaches 10%
    d=1
    while net(d,eff)/net(d)<1.1 and d<5000: d+=1
    o[f'distance_for_10pct_gain_{name}']=d
# refuse truck only baseline sensitivity
d=1
while (fuel*0.309-par)/(fuel*hub-par-e_ref*d*hub)<1.1: d+=1
o['distance_for_10pct_gain_single_vs_refuse_truck']=d
o['hub_net']=fuel*hub-par
o['digester_m3_at_9.2kgVS']=1000/365*1000*(98/402)/9.2
# sensitivity: filing counts diesel kWh one for one against electricity kWh
for kw,eff in engines:
    o[f'dstar_1to1_refuse_{kw}']=fuel*(hub-eff)/e_ref
    o[f'dstar_1to1_class8_{kw}']=fuel*(hub-eff)/e_c8
# if no hub exists within reach, mobile unit output per container
o['single_container_output_kW']=cont_fuel_kW*0.309
print(json.dumps(o,indent=1))
