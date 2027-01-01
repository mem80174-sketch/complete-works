import json,sys,os
def fmt(o, ind=0):
    if isinstance(o, dict):
        keys=['mass','Whkg','daily_cost','energy_cost','capex','E_nom','sofc_kW','al_kW','eff','standby_kW','heat_elec_kWh_day','life_days','ins_mm','cool_kW','sofc_kg','fuel_kg','al_kg','al_Whkg','h2_kWh','batt_kg']
        if 'mass' in o and 'daily_cost' in o:
            print(' '*ind + ' '.join(f"{k}={o[k]:.2f}" if k=='eff' or k=='standby_kW' else f"{k}={o[k]:.0f}" for k in keys if k in o and isinstance(o[k],(int,float))))
            return
        for k,v in o.items():
            if isinstance(v,(dict,)):
                print(' '*ind+str(k)+':'); fmt(v, ind+2)
            elif isinstance(v,float): print(' '*ind+f"{k}={v:.3f}")
            else: print(' '*ind+f"{k}={v}")
for n in sys.argv[1:]:
    print('=====',n); fmt(json.load(open(f'raw/{n}.json')))
