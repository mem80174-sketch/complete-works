import json, math, os
H=os.path.dirname(os.path.abspath(__file__))
O={}
# 139: GEM as phase-change heat buffer in a signature skin
O['pcm_buffer_s_per_m2']={f'{t}mm {w}W/m2':t/1000*1000*0.5*200e3/w for t in (5,10,20) for w in (100,500,2000)}
# 181: helium lift vs GEM skin mass
for V in (100,300,500):
    r=(3*V/(4*math.pi))**(1/3); S=4*math.pi*r*r
    O[f'lift_{V}m3']=dict(lift_kg=V*1.05, area_m2=S, max_skin_kg_m2=V*1.05/S, gel_skin_mm_for_half_lift=0.5*V*1.05/S)
# 059: logging each transaction with a hash and a second verifier
for pkt in (64,512,4096):
    O[f'log_overhead_{pkt}B']=(32+16)/pkt
json.dump(O,open(os.path.join(H,'private_results.json'),'w'),indent=1)
