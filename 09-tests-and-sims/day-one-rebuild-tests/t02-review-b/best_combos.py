from model import *
import csv
a=load('004'); b=load('005'); s=load('system'); q=load('partners')
# ceramic thermal frame: lateral spreading resistance of a 12 mm frame
def spread(k,t): return 0.006/(k*t*0.048)
cer=dict(AlN=spread(170,0.5e-3),Cu=spread(390,0.5e-3),SiC=spread(370,0.5e-3))
# alternating coolant channels in store layers: heat per drive removed by a 1 mm channel
dp,pw=pipe(25/(4180*10)/994,0.001,0.3)
save('best',dict(ceramic_KW=cer,store_channel_pump_W=pw))
rows=[
('','edge-length store with focal feed','18 edge segments',f"{a['delivery_stub']['18']:.0f} W against {a['delivery']['top_bottom_stub']:.0f} W for top and bottom shelves"),
('','store placed by the loss map','one store at mid height',f"{a['placement']['1.0']:.0f} W against {a['placement']['0']:.0f} W at one end"),
('','store combined with cache','30 percent hit rate',f"{a['feed']['cache']['mean']:.1f} ticks against {a['feed']['rows']['mean']:.1f}"),
('','two staggered feeders and pre-waking','8 banks',f"two feeders {a['feed']['two_servers']['mean']:.1f} ticks, one feeder {a['feed']['one_server']['mean']:.0f}"),
('','jam recycled into a depot','depot of 64',f"{100*a['jam']['recycle']['drop']:.1f} percent dropped against {100*a['jam']['bigger_buffer']['drop']:.1f} for an equal larger buffer"),
('','materials placed by math','lowest five-year cost',f"{b['math_choice']} chosen inside the rack"),
('','superconductor at the outside intake','10 MW, 800 V, 200 m',f"{b['hts_hall']['10MW_800V_200m']['hts_W']/1e3:.0f} kW against {b['hts_hall']['10MW_800V_200m']['cu_W']/1e3:.0f} kW copper"),
('','frame shortcuts','10 percent neighbor traffic',f"{b['shortcut_W']['0.1']:.0f} W saved"),
('','large outside plus small inside supply','70/30 split',f"{b['dual']['0.3']:.0f} W against {b['base_W']:.0f} W for top and bottom shelves"),
('','container-as-rack','aisles removed',f"{b['packing']['ratio']:.1f} times the floor use"),
('','light through the rack itself','2 m fused silica or expanded beam',f"{b['optical']['fused_silica_2.0']:.2f} dB against {b['optical']['fiber_2.0']:.2f} dB fiber"),
('bundle-11','ceramic thermal frame','0.5 mm spreader',f"AlN {cer['AlN']:.1f} K/W against copper {cer['Cu']:.1f} K/W laterally"),
('bundle-11','coolant channels between store layers','1 mm channel per drive',f"{pw*1000:.1f} mW pumping per drive"),
('bundle-10','overflow lane','25 percent spare',f"{100*a['jam']['divert']['drop']:.1f} percent dropped"),
('this run','best whole rack','18-segment edge store, frame shortcuts, heat recovery',f"net {s['best']['net_W']:.0f} W against {s['base']['net_W']:.0f} W"),
]
with open('BEST-COMBOS.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['source','combo','settings','retest_result']); w.writerows(rows)
