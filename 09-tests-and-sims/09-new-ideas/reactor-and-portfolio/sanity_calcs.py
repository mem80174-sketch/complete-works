# Sanity calculations for REACTOR-CONCEPTS.md (16 Nov 2026). Inputs marked SRC are sourced in the .md; EST are estimates.
import json
r={}
# 1 NuScale module heat balance (SRC: nuscalepower.com: 250 MWt, 77 MWe)
mwt,mwe=250,77; r['nuscale_eff']=mwe/mwt; r['nuscale_reject_MWt']=mwt-mwe
# 2 Steam extraction at 90C to drive absorption chillers vs electric chillers
Tc,Th=273.15+35,273.15+90          # EST condenser 35C, extraction 90C
carnot=1-Tc/Th; real_frac=0.65     # EST: real turbine loses ~65% of ideal
Q=10.0                              # MWt extracted
lost_MWe=Q*carnot*real_frac
cool_abs=Q*0.7                      # EST single-effect LiBr COP 0.7
elec_chiller_MWe=cool_abs/5.0       # EST electric chiller COP 5
r.update(extract_lost_MWe=lost_MWe, absorption_cooling_MW=cool_abs, electric_chiller_equiv_MWe=elec_chiller_MWe)
# 3 Gas-cooled: hot-channel fibre sensing lets conservatism drop (EST 1-3%) on an 80 MWe Xe-100 (SRC x-energy)
for up in (0.01,0.02,0.03):
    r[f'uprate_{int(up*100)}pct_USD_per_yr']=80*up*8000*60   # EST 8,000 h/yr, $60/MWh
# 4 Ice store for reactor-backed DC cooling peaks (Cold-Core idea): 10 MW cooling for 6 h
E=10*6*3.6e9; latent=334e3
r['ice_t']=E/latent/1000; r['ice_m3']=E/latent/917
# 5 Fibre sensing data rate with hold-until-change reporting
pts,bits,hz=10000,16,100; raw=pts*bits*hz/1e6
r['dts_raw_Mbps']=raw; r['dts_hold_5pct_Mbps']=raw*0.05
# 6 Amazon 5 GW by 2039 as Xe-100 80 MWe units (SRC) -> per-unit licence pool (EST $50k-$250k/unit)
units=5000/80; r['xe100_units']=units; r['licence_pool_low']=units*50e3; r['licence_pool_high']=units*250e3
print(json.dumps({k:round(v,3) for k,v in r.items()},indent=1))
json.dump(r,open('sanity_results.json','w'),indent=1)
