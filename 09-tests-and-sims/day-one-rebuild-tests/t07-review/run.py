import json, math
from system import *
import plants

def rnd(o):
    if isinstance(o, dict): return {k: rnd(v) for k, v in o.items}
    if isinstance(o, (list, tuple)): return [rnd(v) for v in o]
    if isinstance(o, (bool, np.bool_)): return bool(o)
    if isinstance(o, (float, np.floating)): return round(float(o), 3)
    return o
def save:
    json.dump(rnd(OUT), open("raw_results.json", "w"), indent=1)

def sep(pl, dT=DTP):
    s = summary(pl, dT)
    return dict(heat=s['net']*MJ, steam=s['steam']*MJ, vac=s['vac']*MJ, total=(s['net']+s['steam']+s['vac'])*MJ,
                Tmax_C=s['Tmax_C'], balance_kJkg=s['balance'], gaps=[s_['gap'] for s_ in pl.info['secs']])

# ---------- validation ----------
conv = conventional
ar = conv.info['ar']
doe_cae = (kbtu(109.1)+ar*kbtu(89.1))*MJ
doe_pme = (kbtu(50)+ar*kbtu(54))*MJ
prog = best_cascade("progressive", [2*ATM, 1.5*ATM, ATM], HEAVY)
OUT['validation'] = dict(bbl_kg=BBL_KG, cuts=FRAC, doe_cae_MJ=doe_cae, doe_pme_MJ=doe_pme,
    conv_ideal=sep(conv, 20), conv=sep(conv), prog=sep(prog), prog_steps=prog.info['steps'],
    prog_saving=1-sep(prog)['total']/sep(conv)['total'],
    vap10mmHg={t: tsat(10*MM, t+273.15)-273.15 for t in (400, 510, 630)})
save

# ---------- Design 1 ----------
filed = cascade("filed", FILED)
sketch = cascade("sketch", SKETCH)
best = best_cascade("tuned", LIGHT, HEAVY)
pool = open_pool(P=20*MM)
D1 = {}
for n, pl in (("sketch_partitioned_base", sketch), ("filed_two_zone", filed), ("tuned_pressures", best), ("open_shared_base", pool)):
    D1[n] = sep(pl)
D1['tuned_steps'] = best.info['steps']

# naphtha routings
nr = naphtha_routes(FILED)
routes = {"direct": sep(filed)['total']}
# diagonal: warmer naphtha means more circulation; extra pumping only, same duty
routes['diagonal'] = sep(filed)['total'] + (nr['diagonal']-nr['direct'])*0.5*MJ
for lab, sl in (("layoutC_10pct_slip", 0.10), ("reverse_R_first_30pct", 0.30), ("reverse_R_first_full", 1.0)):
    x, i = with_slip(FILED, sl)
    routes[lab] = sep(x)['total']
    D1[lab+'_T_C'] = i['T_slip_C']
D1['naphtha_routes_MJ'] = routes
D1['naphtha_circulated_kg_per_kg'] = dict(direct=nr['direct'], diagonal=nr['diagonal'])

# FCC integration
vgo = FRAC['lvgo'] + FRAC['hvgo']; vr = FRAC['resid']
whole = vgo + vr
cases = {}
for crude, ccr_vr, met in (("medium", 0.18, 20), ("medium_metals", 0.18, 40), ("sweet_low_ccr", 0.08, 8), ("heavy_sour", 0.25, 150)):
    ccr_w = (vgo*0.005 + vr*ccr_vr)/whole
    met_w = met/whole
    f_w = fcc(whole, ccr_w, met_w, vr/whole)
    f_v = fcc(vgo, 0.005, 1.0, 0)
    use = f_w if f_w['rfcc_ok'] else f_v
    row = dict(whole_ccr=ccr_w, whole_metals=met_w, rfcc_feasible=f_w['rfcc_ok'], fcc_feed=use['feed'],
               fcc_heat_MJ=use['gross']*MJ, fcc_net_MJ=use['net']*MJ, fcc_fuel_in_MJ=use['fuel_in']*MJ, fcc_elec_in_MJ=use['elec_in']*MJ)
    for n, pl in (("conv", conv), ("prog", prog), ("filed", filed), ("tuned", best)):
        H, C = integrate(pl, use['streams'])
        s0 = summary(pl, DTP)
        row[n+'_after_fcc_MJ'] = (H + s0['steam'] + s0['vac'])*MJ
        row[n+'_fcc_share'] = 1 - H/s0['net']
    row['coker_MJ'] = 0.0 if f_w['rfcc_ok'] else coker(vr)*MJ
    # forced: send whole bottom anyway
    H, C = integrate(filed, f_w['streams'])
    row['forced_whole_fcc_share'] = 1 - H/summary(filed, DTP)['net']
    row['forced_whole_heat_MJ'] = f_w['net']*MJ
    cases[crude] = row
D1['fcc'] = cases
OUT['design1'] = D1; save

# ---------- sensitivity ----------
sens = {}
for lab, kw, dT in (("base", {}, 40), ("dT20", {}, 20), ("dT60", {}, 60), ("sharp", dict(width=15), 40), ("loose", dict(width=30), 40),
                    ("rfac1.1", dict(rfac=1.1), 40), ("rfac1.6", dict(rfac=1.6), 40)):
    c_ = sep(conventional(**kw), dT)['total']; p_ = sep(cascade("p", prog.steps, **kw), dT)['total']
    f_ = sep(cascade("f", FILED, **kw), dT)['total']; t_ = sep(cascade("t", best.steps, **kw), dT)['total']
    sens[lab] = dict(conv=c_, prog=p_, filed=f_, tuned=t_, filed_vs_prog=1-f_/p_, tuned_vs_prog=1-t_/p_)
for k in (0.04, 0.16):
    plants.STEAM_K = k
    c_ = sep(conventional)['total']; p_ = sep(cascade("p", prog.steps))['total']; f_ = sep(cascade("f", FILED))['total']; t_ = sep(cascade("t", best.steps))['total']
    sens[f"steam{k}"] = dict(conv=c_, prog=p_, filed=f_, tuned=t_, filed_vs_prog=1-f_/p_, tuned_vs_prog=1-t_/p_)
plants.STEAM_K = 0.08
OUT['sensitivity'] = sens; save

# ---------- shared ----------
med = cases['medium']
mm = cases['medium_metals']
OUT['shared'] = dict(brine=brine(metals_ppm=40), acid=acid_loop, nanofilter=nanofilter(mm['fcc_feed'], 0.005),
                     byproducts=byproducts(mm['fcc_feed'], 40), byproducts_sour=byproducts(mm['fcc_feed'], 150))
save

# ---------- Design 2 ----------
MESH = [(177, 350*MM), (204, 350*MM), (343, 200*MM), (455, 40*MM), (565, 30*MM)]
mesh = cascade("mesh", MESH)
# single flash per mesh, no reflux: measure purity
f = W0.copy; flashes = []; cum = 0
for c, P in MESH:
    want = W0[TBC < c].sum - cum
    T = brentq(lambda T: flash(f, T, P)[0].sum-want, 250, 1200)
    v, l = flash(f, T, P)
    flashes.append(dict(cut=c, T_C=T-273.15, gap=overlap(v, l), on_cut=v[TBC < c].sum/v.sum))
    cum += v.sum; f = l
# naphtha at each dump: extra naphtha beyond the reflux need, and naphtha as the reflux itself
extra_n = cascade("mesh_extra", MESH, naph=[0.05]*5)
hvdc = 0.34e6/(BPD*BBL_KG/86400)/1e3*MJ
cake = coker(vr)*MJ
def elec_total(pl, fin=True):
    s = sep(pl)
    return (s['heat']+s['steam'])/ETA_E + s['vac'] + hvdc + ((cake/ETA_E) if fin else 0)
D2 = dict(single_flash=flashes, target_gaps=sep(mesh)['gaps'])
D2['sep_with_naphtha_as_reflux'] = sep(mesh)
D2['sep_with_extra_naphtha_0.05'] = sep(extra_n)
D2['elec_MJ'] = elec_total(mesh)
D2['elec_extra_naphtha_MJ'] = elec_total(extra_n)
D2['elec_no_finisher_MJ'] = elec_total(mesh, False)
# electrified conventional baseline
D2['electrified_conv_MJ'] = elec_total(conv) - hvdc
D2['electrified_prog_MJ'] = elec_total(prog) - hvdc
fired_conv = (sep(conv)['heat']+sep(conv)['steam']+cake)/ETA_F
fired_prog = (sep(prog)['heat']+sep(prog)['steam']+cake)/ETA_F
D2['fired_conv_MJ'] = fired_conv; D2['fired_prog_MJ'] = fired_prog
D2['breakeven_usd_MWh_vs_conv'] = fired_conv*GAS/D2['elec_MJ']*3600
D2['breakeven_usd_MWh_vs_prog'] = fired_prog*GAS/D2['elec_MJ']*3600
D2['cost_at_80'] = D2['elec_MJ']*ELEC
D2['cost_fired_prog'] = fired_prog*GAS
# share of separation heat the mesh would need to replace to match fired progressive at $80
need = fired_prog*GAS/ELEC
D2['heat_replaced_to_match_at_80'] = 1 - (need - (cake/ETA_E + sep(mesh)['vac'] + hvdc))/((sep(mesh)['heat']+sep(mesh)['steam'])/ETA_E)
D2['heat_replaced_no_finisher'] = 1 - ((sep(prog)['heat']+sep(prog)['steam'])/ETA_F*GAS/ELEC - sep(mesh)['vac'] - hvdc)/((sep(mesh)['heat']+sep(mesh)['steam'])/ETA_E)
# asphaltene electrodeposition energy from published 6.6-10 kJ/kg asphaltene
D2['asphaltene_field_MJ_bbl'] = 0.03*10*MJ
# hydrotreating saving needed to pay for mesh
ht = kbtu(81)*(FRAC['kero']+FRAC['diesel']+vgo)*MJ
D2['hydrotreat_MJ'] = ht
OUT['design2'] = D2; save

# ---------- power and storage partners ----------
offgas = W0[TBC < 30].sum
offgas_MJ = offgas*46.0*BBL_KG
P2 = {}
for lab, eta, hrec, Th in (("gas_turbine_chp", 0.35, 0.45, 500), ("his_fuel_cell_mix", 0.55, 0.25, 350), ("fuel_cell_turbine_hybrid", 0.65, 0.15, 300), ("ground_engine_chp", 0.40, 0.40, 450)):
    e = offgas_MJ*eta; h = offgas_MJ*hrec
    H0, _ = integrate(mesh); H1, _ = integrate(mesh, [(Th+273.15, 393.15, h/MJ*1e3)])
    used = (H0-H1)*MJ
    grid = max(D2['elec_MJ'] - e - used/ETA_E, 0)
    P2[lab] = dict(elec_MJ=e, heat_used_MJ=used, share=(e+used)/D2['elec_MJ'], grid_MJ=grid, cost=grid*ELEC + offgas_MJ*GAS)
P2['offgas_MJ'] = offgas_MJ
P2['grid_only_cost'] = D2['elec_MJ']*ELEC
# storage shifting: buy cheap for 8 h, run 24 h. Round trip 0.85
def shift(cheap, dear, hours=8, rte=0.85):
    stored = (24-hours)/24
    avg = (1-stored)*cheap + stored*cheap/rte
    return avg
P2['storage_avg_price_20_80'] = shift(20, 80)
P2['storage_cost'] = D2['elec_MJ']*shift(20, 80)/3600
load_MW = D2['elec_MJ']*BPD/86400
P2['load_MW'] = load_MW
P2['storage_MWh'] = load_MW*16
P2['storage_capex_M_at_250kWh'] = load_MW*16*0.25
# break-even delivered price from the power tech
P2['needed_delivered_usd_MWh'] = D2['breakeven_usd_MWh_vs_prog']
OUT['power'] = P2; save

# ---------- Design 3 ----------
D3 = {}
D3['sep_MJ'] = sep(filed)['total'] + hvdc
D3['sep_tuned_MJ'] = sep(best)['total'] + hvdc
# hydrotreating saving as function of polar removal
for r_ in (0.1, 0.3, 0.5):
    D3[f'ht_saving_{r_}'] = ht*r_*0.5   # half of hydrotreater energy scales with sulfur load (assumed)
# break-even removal: saving equals mesh electricity cost
D3['breakeven_removal'] = (hvdc*ELEC)/(ht*0.5*GAS)
# front metal removal effect on RFCC feasibility
for crude, ccr_vr, met in (("medium_metals", 0.18, 40), ("heavy_sour", 0.25, 150)):
    D3[crude+'_metal_removal_needed_for_rfcc'] = max(0, 1-50/(met/whole))
    D3[crude+'_ccr_removal_needed_for_rfcc'] = max(0, 1-0.09/cases[crude]['whole_ccr'])
OUT['design3'] = D3; save

# ---------- Syldrun control ----------
S = {}
for n, mk in (("conv", lambda o: conventional(overflash=o)), ("prog", lambda o: cascade("p", prog.steps, overflash=o)), ("filed", lambda o: cascade("f", FILED, overflash=o))):
    S[n+'_margin_value'] = 1 - sep(mk(0.01))['total']/sep(mk(0.05))['total']
S['tuning_value_filed_to_tuned'] = 1 - sep(best)['total']/sep(filed)['total']
OUT['control'] = S; save

# ---------- capital ----------
esc = 1.35   # 2015 to 2026 construction escalation, assumed
adu = 1500*esc
vdu = 0.5*adu*ar
base_cap = (adu+vdu)*BPD/1e6
def vf(pl):
    return sum((s['top_C']+273.15)/(s['P_mmHg']*MM) for s in pl.info['secs'])
ref = vf(cascade('ref', [(177, ATM), (204, ATM), (343, ATM), (455, 30*MM), (565, 30*MM)]))
cap = dict(base_M=base_cap, base_per_bpd=adu+vdu)
for n, pl in (("filed", filed), ("tuned", cascade("t30", [(177, 250*MM), (204, 250*MM), (343, 250*MM), (455, 30*MM), (565, 30*MM)])), ("mesh", cascade("m30", MESH[:3]+[(455, 30*MM), (565, 30*MM)]))):
    r_ = vf(pl)/ref
    # vessel and vacuum share ~30% of ISBL, scaling with vapor volume^0.6
    cap[n+'_M'] = base_cap*(0.7 + 0.3*r_**0.6)
    cap[n+'_vapor_ratio'] = r_
cap['electric_heater_M'] = load_MW*0.3
cap['nanofilter_M'] = OUT['shared']['nanofilter']['capex_gas_M'] + OUT['shared']['nanofilter']['capex_liq_M']
saving = (sep(conv)['total']-sep(filed)['total'])/ETA_F*GAS*BPD*350/1e6
cap['saving_vs_conv_M_yr'] = saving
cap['saving_tuned_vs_conv_M_yr'] = (sep(conv)['total']-sep(best)['total'])/ETA_F*GAS*BPD*350/1e6
# retrofit alongside: avoided downtime vs a 30-day shutdown, margin $10/bbl
cap['avoided_downtime_M'] = (30-3)*BPD*10/1e6
cap['pod_10k_M'] = base_cap*(10000/BPD)**0.6
OUT['capital'] = cap; save

# ---------- whole system per barrel ----------
def whole_sys(key, pl, electric=False):
    c = cases['medium_metals']
    if electric:
        e = elec_total(pl); fu = 0.0
    else:
        s = sep(pl)
        H, _ = integrate(pl, fcc(vgo, 0.005, 1.0, 0)['streams'])
        fu = (H + s['steam']/MJ + coker(vr))*MJ/ETA_F
        e = s['vac']
    return dict(fuel_MJ=fu, elec_MJ=e, cost=energy_cost(fu, e))
OUT['whole'] = {k: whole_sys(k, p) for k, p in (("conv", conv), ("prog", prog), ("filed", filed), ("tuned", best))}
OUT['whole']['mesh'] = whole_sys("mesh", mesh, True)
save
print(json.dumps(rnd(OUT), indent=0))

# electrified conventional with the same FCC heat
st = fcc(vgo, 0.005, 1.0, 0)['streams']
for k, p in (("conv_electric_with_fcc", conv), ("prog_electric_with_fcc", prog), ("mesh_with_fcc", mesh)):
    H, _ = integrate(p, st); s = sep(p)
    e = (H*MJ + s['steam'] + cake)/ETA_E + s['vac']
    OUT['whole'][k] = dict(fuel_MJ=0.0, elec_MJ=e, cost=energy_cost(0, e))
# design 3 with front metal removal enabling RFCC on medium_metals crude
f_w = fcc(whole, cases['medium_metals']['whole_ccr'], 50, vr/whole)
H, _ = integrate(filed, f_w['streams'])
s = sep(filed)
OUT['design3']['rfcc_enabled_fuel_MJ'] = (H*MJ + s['steam'])/ETA_F
OUT['design3']['rfcc_enabled_cost'] = energy_cost((H*MJ + s['steam'])/ETA_F, s['vac']+hvdc)
# coal refinery shared acid: acid demand of leach
OUT['shared']['leach_acid_t_yr'] = 1800*0.3
OUT['shared']['acid_supply_t_yr'] = OUT['shared']['acid']['h2so4_kg_bbl']*BPD*350/1000
# scaled to DOE practical minimum for cost context
k = doe_pme/((sep(conv)['heat']+sep(conv)['steam'])/ETA_F)
OUT['validation']['scale_to_doe_pme'] = k
OUT['capital']['saving_vs_conv_scaled_M_yr'] = saving*k
OUT['capital']['payback_years_scaled'] = cap['filed_M']/(saving*k)
save
