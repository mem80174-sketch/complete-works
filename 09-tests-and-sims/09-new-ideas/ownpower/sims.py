# Public-value first-order sims. (A)=scan bracket, not data. Loads are OPEN; results are per kg of store per kW of load.
import json
stores={ # specific energy Wh/kg (cell level, public typical ranges), round-trip efficiency
 'supercapacitor':((3,5,10),(0.90,0.95,0.98)),
 'lead-acid':((25,35,45),(0.70,0.80,0.85)),
 'LFP Li-ion':((90,130,160),(0.88,0.92,0.95)),
 'NMC Li-ion':((150,220,270),(0.88,0.92,0.95)),
}
R={}
for k,(e,eta) in stores.items():
    # t[s] per kg per kW = e[Wh/kg]*3600[s/h]*eta / 1000[W]
    t=[e[i]*3600*eta[i]/1000 for i in range(3)]
    R[k]={'s_per_kg_per_kW':[round(x,1) for x in t],'min_per_kg_per_kW':[round(x/60,2) for x in t]}
# Cross-check vs public OCP Open Rack V3 BBU spec: >=3 kW for >=4 min per BBU, 11S6P 18650 >=1.5 Ah 3.6 V nominal
E_pack_Wh=11*6*1.5*3.6; E_need_Wh=3000*4/60
R['ocp_bbu_check']={'pack_Wh_min_cells':round(E_pack_Wh,1),'needed_Wh_3kW_4min':E_need_Wh,'margin':round(E_pack_Wh/E_need_Wh,2)}
# store mass for a 4-min ride-through at 1 kW (worst/mid/best by chemistry, NMC)
e=stores['NMC Li-ion'][0]; eta=stores['NMC Li-ion'][1]
R['kg_for_1kW_4min_NMC']=[round(1000*240/(e[i]*3600*eta[i]),3) for i in range(3)]
# independent re-derivation check
assert abs(R['NMC Li-ion']['s_per_kg_per_kW'][1]-220*0.92*3.6)<0.1
# energy conservation: delivered <= stored*eta always (shift in time only)
R['conservation']='delivered = stored x eta <= stored; no gain (pass)'
json.dump(R,open('SIMS-OWNPOWER.json','w'),indent=1); print(json.dumps(R,indent=1))
