
import json
o={}
def H(T,p):
    A,B,C,D,E,F,Hh=p; t=T/1000
    return A*t+B*t**2/2+C*t**3/3+D*t**4/4-E/t+F-Hh
liq=(46.024,0,0,0,0,-10.80543,0)
sol=( -776.7387,919.4005,-383.7184,57.08148,242.1369,697.6234,0)
k=lambda kjmol: kjmol/55.845*1000/3.6
E1600=k(H(1873.15,liq)); E1180=k(H(1453.15,sol))
o['iron_to_1600_kWh_t']=E1600; o['validation_pct']=100*(E1600/377-1)
o['iron_to_1180_kWh_t']=E1180
# oxyfuel CH4 + 2 O2 -> CO2 + 2 H2O, LHV 802.3 kJ/mol
def flue_loss(Tc):
    dT=Tc-25
    # mean cp J/molK
    return (45*dT+2*36*dT)/1000
eta_f=1-flue_loss(300)/802.3
o['oxyfuel_eff_300C_exit']=eta_f
o['oxyfuel_eff_1180C_exit_no_recovery']=1-((52+2*41)*(1155)/1000)/802.3
pe=0.0862; pg=5.00/(1036*0.29307)
o['gas_usd_kWh']=pg
pc=104/1000*(32.8/25.1)
o['carbon_usd_kg']=pc
o2=0.46
base_e=325+36*o2
base_c=20*9.184
base_cost=base_e*pe+20*pc+0.95*3.9
o['baseline']={'elec':base_e,'carbon_kWh':base_c,'total_kWh':base_e+base_c,'cost':base_cost,'electrode_cost':0.95*3.9}
slag=40; par=3.8
def case(ei,ef):
    ind=(E1600-E1180)/ei
    fuel=(E1180+slag)/ef
    # 2 mol O2 per mol CH4
    nm3=fuel*3600/802.3*2*0.022414
    el=ind+par+nm3*o2
    return {'elec':el,'fuel':fuel,'total_kWh':el+fuel,'cost':el*pe+fuel*pg}
o['design_oxyfuel']=case(0.75,eta_f)
o['design_60pct_reheat']=case(0.75,0.60)
o['design_70pct_induction']=case(0.70,eta_f)
# all induction from cold
o['all_induction_kWh']=(E1600+slag)/0.75+par
# break-even induction efficiency
f=(E1180+slag)/eta_f
fixed=f*pg+(par+f*3600/802.3*2*0.022414*o2)*pe
o['breakeven_induction_eff']=(E1600-E1180)*pe/(base_cost-fixed)
# same gas preheat ahead of an EAF: give EAF the same preheat
o['old_mid']={'elec':208.0,'fuel':268.8,'total':476.8}
o['old_coil_loss_counted_as_hot_gas']=210.9*0.22*0.5
o['old_top_heater_double_count']=32*0.5
o['old_fuel_eff']=1/1.22

# fairness: same oxyfuel preheat to 1180 C ahead of the baseline EAF.
# EAF electrical efficiency from TERI/JICA balance: 397/700 = 0.567 overall
eaf_eff=397/700
o['eaf_overall_eff']=eaf_eff
saved=E1180/eaf_eff
rem=max(0,base_e+base_c-saved)
o['eaf_with_same_preheat']={'remaining_eaf_kWh':rem,'fuel':E1180/eta_f,'total_kWh':rem+E1180/eta_f+E1180/eta_f*3600/802.3*2*0.022414*o2,
 'cost':rem*(base_cost/(base_e+base_c))+(E1180/eta_f)*pg+E1180/eta_f*3600/802.3*2*0.022414*o2*pe}
o['induction_only_cost']=o['all_induction_kWh']*pe
print(json.dumps(o,indent=1))
