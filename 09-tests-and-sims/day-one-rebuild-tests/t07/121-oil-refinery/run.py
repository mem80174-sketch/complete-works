"""Run all versions, write raw outputs. Per barrel of crude (135.1 kg)."""
import json, csv
import numpy as np
from compare import *
from dumps import dump

MJ = BBL_KG/1e3   # kJ/kg -> MJ/bbl
def mjb(x): return x*MJ

def usd_bbl_fuel(kJkg): return mjb(kJkg)*GAS_USD_GJ/1e3
def usd_bbl_elec(kJkg, price=ELEC_USD_MWH): return mjb(kJkg)/3600*price

res = {"basis": dict(kg_per_bbl=BBL_KG, bpd=150000, gas_usd_per_GJ=GAS_USD_GJ, elec_usd_per_MWh=ELEC_USD_MWH)}
S = [350*M, 350*M, 30*M, 30*M, 30*M]
b = baseline_gross()
base_sep = b['gross']/ETA_FIRED
q_cake, cake_fired = cake_finishing()
cake_elec = q_cake/ETA_ELEC
fcc = fcc_surplus()
res['baseline'] = dict(sep_fuel_MJ_bbl=mjb(base_sep), sep_fuel_model_vs_DOE=base_sep/ (doe_baseline_kJ_kg(0.45)[0]+doe_baseline_kJ_kg(0.45)[1]),
                       pump_MJ_bbl=mjb(b['pump']), cake_fired_MJ_bbl=mjb(cake_fired), fcc_surplus_MJ_bbl=mjb(fcc))

# Design 1: fired heating rods/furnace plus FCC heat; give both sides the same FCC surplus credit
d1 = staged_model(S, reflux=0.3)
d1_fuel = d1['gross_kJ']/ETA_FIRED
res['design1'] = dict(sep_fuel_MJ_bbl=mjb(d1_fuel), pump_MJ_bbl=mjb(d1['pump_kJ']), hvdc_rods_MJ_bbl=mjb(1.45),
                      cake_fired_MJ_bbl=mjb(cake_fired), T_max_C=d1['T_max_C'], stages=d1['stages'])
# Design 1 sensitivity: reflux 0.1 to 0.6, vacuum pump efficiency 0.2 to 0.6, stage pressure
sens = []
for rf in (0.1, 0.3, 0.6):
    d = staged_model(S, reflux=rf); sens.append(dict(reflux=rf, sep_fuel_MJ_bbl=mjb(d['gross_kJ']/ETA_FIRED)))
for pe in (0.2, 0.3, 0.6):
    d = staged_model(S, reflux=0.3, pump_eff=pe); sens.append(dict(pump_eff=pe, pump_MJ_bbl=mjb(d['pump_kJ'])))
for pp in ([100*M]*2+[30*M]*3, [350*M]*2+[75*M]*3, [ATM, ATM, 40*M, 40*M, 40*M]):
    d = staged_model(pp, reflux=0.3); sens.append(dict(pressures_mmHg=[round(p/M) for p in pp], sep_fuel_MJ_bbl=mjb(d['gross_kJ']/ETA_FIRED), pump_MJ_bbl=mjb(d['pump_kJ']), T_max_C=d['T_max_C']))
res['design1_sensitivity'] = sens

# Design 2: all electric, with and without naphtha at each dump; elevated vs buried heat loss
def heat_loss(buried, area_per_kg=0.002, dT=250):
    U = 0.6 if buried else 1.5   # W/m2K insulated buried vs elevated, assumed
    W_per_kg_s = U*area_per_kg*dT
    return W_per_kg_s/1e3  # kJ per kg crude (per second basis cancels)
for tag, naph in (("design2_without_naphtha", 0.0), ("design2_with_naphtha", 0.05)):
    d = staged_model(S, reflux=0.0 if naph == 0 else 0.0, naphtha=naph)
    e = d['gross_kJ']/ETA_ELEC
    res[tag] = dict(sep_elec_MJ_bbl=mjb(e), pump_MJ_bbl=mjb(d['pump_kJ']), hvdc_MJ_bbl=mjb(1.45*2),
                    cake_elec_MJ_bbl=mjb(cake_elec), loss_elevated_MJ_bbl=mjb(heat_loss(False)/ETA_ELEC),
                    loss_buried_MJ_bbl=mjb(heat_loss(True)/ETA_ELEC), naphtha_duty_MJ_bbl=mjb(d['Qref_kJ']))
# naphtha sweep
sw = []
for nn in (0.02, 0.05, 0.10):
    d = staged_model(S, reflux=0.0, naphtha=nn); sw.append(dict(naphtha_kg_per_kg=nn, sep_elec_MJ_bbl=mjb(d['gross_kJ']/ETA_ELEC)))
res['design2_naphtha_sweep'] = sw

# dump purity: diesel-range overhead
feed = W0.copy(); feed[:3] = 0
P = 30*M
T = flash_T_for_vap(feed, P, W0[3]+0.5*W0[4], 653.15)
vap, liq = flash(feed, T, P)
pur = []
for mode, amt in (("none", 0), ("reflux", 0.5), ("naphtha", 0.03), ("naphtha", 0.06), ("naphtha", 0.10)):
    for nc in ((0,) if mode == "none" else (1, 2)):
        vo, lo, Tc = dump(vap, P, mode, amt, nc)
        nonnaph = vo.sum() - vo[1]
        pur.append(dict(mode=mode, amount=amt, contacts=nc, diesel_share_excl_naphtha=vo[3]/nonnaph,
                        heavy_share_excl_naphtha=(vo[4]+vo[5]+vo[6])/nonnaph, diesel_recovery=vo[3]/W0[3]))
res['dump_purity_diesel_stage'] = pur

# Design 3 hybrid: design 1 thermal + mesh pre-strip HVDC + hydrotreater polisher
ht_base = 81e3*BTU/BBL_KG/1e3   # DOE hydrotreating CAE per bbl feed
res['design3'] = dict(sep_fuel_MJ_bbl=mjb(d1_fuel), pump_MJ_bbl=mjb(d1['pump_kJ']), hvdc_MJ_bbl=mjb(1.45*2),
                      cake_fired_MJ_bbl=mjb(cake_fired), hydrotreater_MJ_bbl_feed=mjb(ht_base))

# totals and costs
def totals():
    t = {}
    B = res['baseline']
    t['baseline'] = dict(site_MJ=B['sep_fuel_MJ_bbl']+B['pump_MJ_bbl']+B['cake_fired_MJ_bbl'])
    D = res['design1']
    t['design1'] = dict(site_MJ=D['sep_fuel_MJ_bbl']+D['pump_MJ_bbl']+D['hvdc_rods_MJ_bbl']+D['cake_fired_MJ_bbl'])
    for tag in ('design2_without_naphtha', 'design2_with_naphtha'):
        D = res[tag]
        t[tag] = dict(site_MJ_buried=D['sep_elec_MJ_bbl']+D['pump_MJ_bbl']+D['hvdc_MJ_bbl']+D['cake_elec_MJ_bbl']+D['loss_buried_MJ_bbl'])
    D = res['design3']
    t['design3'] = dict(site_MJ=D['sep_fuel_MJ_bbl']+D['pump_MJ_bbl']+D['hvdc_MJ_bbl']+D['cake_fired_MJ_bbl'])
    return t
res['totals'] = totals()

# costs per barrel: fuel and electricity, with FCC surplus credited to whichever design uses it; baseline can use it too
def cost(site_fuel_MJ, elec_MJ, price=ELEC_USD_MWH):
    return site_fuel_MJ*GAS_USD_GJ/1e3 + elec_MJ/3600*price
B = res['baseline']; D1 = res['design1']
costs = {}
for price in (20, 40, 80, 120):
    c = {}
    c['baseline'] = cost(B['sep_fuel_MJ_bbl']+B['cake_fired_MJ_bbl'], B['pump_MJ_bbl'], price)
    c['design1'] = cost(D1['sep_fuel_MJ_bbl']+D1['cake_fired_MJ_bbl'], D1['pump_MJ_bbl']+D1['hvdc_rods_MJ_bbl'], price)
    for tag in ('design2_without_naphtha', 'design2_with_naphtha'):
        D = res[tag]
        c[tag] = cost(0, D['sep_elec_MJ_bbl']+D['pump_MJ_bbl']+D['hvdc_MJ_bbl']+D['cake_elec_MJ_bbl']+D['loss_buried_MJ_bbl'], price)
    D = res['design3']
    c['design3'] = cost(D['sep_fuel_MJ_bbl']+D['cake_fired_MJ_bbl'], D['pump_MJ_bbl']+D['hvdc_MJ_bbl'], price)
    costs[price] = c
res['energy_cost_usd_per_bbl'] = costs
# break-even electricity price where design 2 equals baseline
def be(tag):
    D = res[tag]
    elec = D['sep_elec_MJ_bbl']+D['pump_MJ_bbl']+D['hvdc_MJ_bbl']+D['cake_elec_MJ_bbl']+D['loss_buried_MJ_bbl']
    base_cost = cost(B['sep_fuel_MJ_bbl']+B['cake_fired_MJ_bbl'], B['pump_MJ_bbl'])
    return base_cost/(elec/3600)
res['design2_breakeven_elec_usd_MWh'] = {tag: be(tag) for tag in ('design2_without_naphtha', 'design2_with_naphtha')}

# byproducts, same crude on both sides: coke, sulfur, fuel gas. Values per barrel crude.
# coke: 24% of vacuum resid; resid ~0.23 kg/kg -> 0.055 kg/kg
coke_kg = 0.24*0.23*BBL_KG
sulfur_kg = 0.02*BBL_KG*0.90   # 2 wt% S crude, 90% recovered to sulfur/acid
res['byproducts'] = dict(coke_kg_bbl=coke_kg, coke_usd_bbl=coke_kg/1000*80, sulfur_kg_bbl=sulfur_kg,
                         sulfur_usd_bbl=sulfur_kg/1000*150, acid_if_converted_kg_bbl=sulfur_kg*98/32,
                         acid_usd_bbl=sulfur_kg*98/32/1000*120,
                         note="Same crude and same coke and sulfur yield on both sides; value differs only if recovery differs. Prices assumed: coke $80/t, sulfur $150/t, sulfuric acid $120/t.")

json.dump(res, open("raw_results.json", "w"), indent=1, default=float)
for k in ('baseline','design1','design2_without_naphtha','design2_with_naphtha','design3','totals','energy_cost_usd_per_bbl','design2_breakeven_elec_usd_MWh','byproducts'):
    print(k, json.dumps(res[k], default=lambda x: round(float(x),3))[:900])
print(json.dumps(res['design1_sensitivity'], default=lambda x: round(float(x),3)))
print(json.dumps(res['design2_naphtha_sweep'], default=lambda x: round(float(x),3)))
print(json.dumps(res['dump_purity_diesel_stage'], default=lambda x: round(float(x),3)))
