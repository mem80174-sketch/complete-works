import csv
from model import *
A=load('006'); B=load('006b'); C=load('007'); c6=load('comb6'); c7=load('comb7')
rows=[
('','Syldrun control across clock, cooling and links','three brains',f"{100*(A['the']['work_per_kJ']/A['jobcap']['work_per_kJ']-1):.0f} percent over a per-job power cap, {100*A['gain']:.1f} percent over a per-phase controller"),
('','vending-machine metering with a store','2.6 L capacitor',f"{100*A['vending']['vend']['served']:.1f} percent served against {100*A['vending']['cap']['served']:.1f}"),
('','optical spoke clock with throttle','1024 receivers',f"{c6['hybrid_res_W']:.1f} W against {A['clock']['resonant_global_W']:.1f} W resonant"),
('','brains and observers','3 brains',f"{A['brains']['3']['miss']} missed targets against {A['brains']['1']['miss']} for one brain"),
('','lookahead lane shifting','8 ticks ahead',f"delay {B['matched']['1.95']['perfect']:.2f} with a true preview, {B['matched']['1.95']['observed']:.2f} from recent traffic, {B['matched']['1.95']['adaptive']:.2f} standard"),
('','serializer lane assignment','real AI data',f"{100*(1-B['serdes']['L11_q_proj_x']['lane_assign']):.0f} percent less switching energy"),
('','adaptive converter resolution','7 to 8 bits',f"{100*(1-B['converter']['adaptive_E']/B['converter']['fixed_E']):.0f} percent less converter energy"),
('','container-as-rack','30 percent service, 30 percent utilities',f"{C['container']['packed']['0.3_0.3']['kW_weight_limited']/1000:.1f} MW weight limited"),
('','warehouse room-as-rack','two levels',f"{C['room']['packed']['L2_k0.85']['units']/C['room']['standard_units']:.1f} times one standard level"),
('','drain-and-open compartments','10 L',f"{C['service']['compartment_s']:.0f} s to drain"),
('','finned housings in water','0.6 m/s',f"{C['housing']['water']['fins']['0.6']['R']:.4f} K/W against {C['coldplate_model']['R']:.4f}"),
('','gravity two-phase loop','0.1 m pipe',f"carries 132 kW with no pump"),
('','wall feeds','six feeds',f"{C['wallfeed']['wall']:.0f} W against {C['wallfeed']['both']:.0f} W"),
('','container-as-rack hub','combined enclosure',f"{c7['combined']['kW']/1000:.1f} MW at {100*c7['combined']['overhead']:.1f} percent overhead"),
('bundle-10','overflow lanes','4 shoulder lanes',f"delay {B['matched']['2.0']['observed']:.2f} against {B['matched']['2.0']['adaptive']:.2f}"),
('bundle-11','branching coolant channels','1 mm',f"{C['tiles']['0.001']:.0f} W/m2K"),
]
with open('BEST-COMBOS.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['source','combo','settings','retest_result']); w.writerows(rows)
