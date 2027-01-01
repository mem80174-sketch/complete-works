"""New fuel and power mixes: whole-system energy, mass, volume, waste heat and cost for each kept version.
Loads: 61 km hybrid craft trip (the figure), 1,200 km carrier trip (the figure), and a 100 kW island or site kit for 24 h and 7 days.
Energy demand per km is an assumed input and is swept."""
import json, math
import numpy as np

# ---------------- public inputs ----------------
LHV = dict(diesel=11.94, efuel=11.94, jet=11.9, lh2=33.33, ethanol=7.42, ammonia=5.17)   # kWh per kg
DENS = dict(diesel=0.835, efuel=0.80, lh2=0.0708)                                       # kg per L
ETA = dict(diesel_gen=0.40, diesel_engine_vehicle=0.38, sofc=0.55, sofc_gt=0.65, pemfc=0.50, battery_rt=0.92)
# storage system overheads (tank or pack), public typical values
TANK = dict(diesel_kg_per_kg=0.10, diesel_L_per_L=1.08, lh2_kg_per_kg=1.6, lh2_L_per_L=2.6)  # LH2: tank ~ 0.38 kg per kg fuel? see note
# LH2 tank: gravimetric efficiency ~ 0.10 to 0.15 kg H2 per kg system for small tanks? Use system mass = fuel / 0.12 -> tank overhead 7.3 kg per kg. Use published range.
LH2_GRAV = 0.12   # kg H2 per kg of tank system (assumed mid, swept)
LH2_VOL = 0.040   # kg H2 per litre of tank system (assumed)
PACK = dict(lfp_pack=150.0, lfp_best=170.0, nmc_pack=200.0, na_ion_pack=120.0)  # Wh/kg pack level
PACK_VL = dict(lfp_pack=250.0, nmc_pack=350.0)  # Wh/L pack level
CONV = dict(sofc_kw_per_kg=0.10, pemfc_kw_per_kg=0.65, diesel_gen_kw_per_kg=0.05, motor_kw_per_kg=2.0)  # specific power, assumed from public ranges
PRICE = dict(diesel_usd_kwh=0.10, elec_usd_kwh=0.08, al_usd_kg=2.5, lfp_pack_usd_kwh=110.0)

res = {"inputs": {}}

def diesel_system(E_kwh, eta=ETA["diesel_gen"], power_kw=100.0):
    """Diesel generator: fuel for E_kwh electric, tank, genset."""
    fuel = E_kwh / (eta * LHV["diesel"])
    tank = fuel * TANK["diesel_kg_per_kg"]
    gen = power_kw / CONV["diesel_gen_kw_per_kg"]
    vol = fuel / DENS["diesel"] * TANK["diesel_L_per_L"] + gen / 0.3
    heat = E_kwh * (1 - eta) / eta
    return dict(mass_kg=fuel + tank + gen, vol_L=vol, fuel_kg=fuel, waste_heat_kwh=heat, fuel_cost=fuel * LHV["diesel"] * PRICE["diesel_usd_kwh"])

def battery_system(E_kwh, whkg=PACK["lfp_pack"], whl=PACK_VL["lfp_pack"], dod=0.9):
    m = E_kwh * 1000 / (whkg * dod)
    v = E_kwh * 1000 / (whl * dod)
    heat = E_kwh * (1 - ETA["battery_rt"])
    return dict(mass_kg=m, vol_L=v, waste_heat_kwh=heat, charge_kwh=E_kwh / ETA["battery_rt"])

def sofc_system(E_kwh, fuel="efuel", eta=ETA["sofc"], power_kw=100.0, battery_kwh=0.0):
    f = E_kwh / (eta * LHV[fuel])
    if fuel == "lh2":
        store_m = f / LH2_GRAV; store_v = f / LH2_VOL
    else:
        store_m = f * (1 + TANK["diesel_kg_per_kg"]); store_v = f / DENS[fuel] * TANK["diesel_L_per_L"]
    conv = power_kw / CONV["sofc_kw_per_kg"]
    batt = battery_system(battery_kwh)["mass_kg"] if battery_kwh else 0.0
    heat = E_kwh * (1 - eta) / eta
    return dict(mass_kg=f + (store_m - f) + conv + batt, vol_L=store_v + conv / 0.25, fuel_kg=f, waste_heat_kwh=heat,
                fuel_cost=f * LHV[fuel] * (PRICE["diesel_usd_kwh"] if fuel == "diesel" else 0.30))

def pemfc_h2(E_kwh, power_kw=100.0):
    f = E_kwh / (ETA["pemfc"] * LHV["lh2"])
    store_m = f / LH2_GRAV; store_v = f / LH2_VOL
    conv = power_kw / CONV["pemfc_kw_per_kg"]
    return dict(mass_kg=store_m + conv, vol_L=store_v + conv / 0.3, fuel_kg=f, waste_heat_kwh=E_kwh * (1 - ETA["pemfc"]) / ETA["pemfc"])

# aluminium routes: stoichiometry
M_AL = 26.9815; M_H2O = 18.0153; M_H2 = 2.0159
h2_per_al = 3 * M_H2 / (2 * M_AL)           # kg H2 per kg Al
water_per_al = 6 * M_H2O / (2 * M_AL)       # kg water per kg Al
res["aluminium_stoich"] = dict(h2_per_kg_al=h2_per_al, water_per_kg_al=water_per_al,
                               h2_kwh_per_kg_al=h2_per_al * LHV["lh2"],
                               oxidation_kwh_per_kg_al=1675.7e3 / (2 * M_AL) / 3600)

def al_seawater_h2(E_kwh, power_kw=100.0, seawater_carried=False, reactor_kg_per_kw=5.0):
    """Aluminium + water makes hydrogen, used in a PEM fuel cell. Seawater from surroundings unless carried."""
    h2 = E_kwh / (ETA["pemfc"] * LHV["lh2"])
    al = h2 / h2_per_al
    water = water_per_al * al if seawater_carried else 0.0
    fc = power_kw / CONV["pemfc_kw_per_kg"]
    reactor = power_kw * reactor_kg_per_kw
    # byproduct Al(OH)3 stays aboard: mass conserved, so system mass does not fall as it reacts
    return dict(mass_kg=al + water + fc + reactor + al * 0.15, fuel_kg=al, waste_heat_kwh=E_kwh * (1 - ETA["pemfc"]) / ETA["pemfc"] + al * res["aluminium_stoich"]["oxidation_kwh_per_kg_al"] - h2 * LHV["lh2"],
                al_cost=al * PRICE["al_usd_kg"])

def al_air(E_kwh, whkg_system=400.0, power_kw=100.0):
    """Swappable aluminium-air pack. Practical system specific energy is an assumed input (swept)."""
    m = E_kwh * 1000 / whkg_system
    return dict(mass_kg=m, fuel_kg=m * 0.3, waste_heat_kwh=E_kwh * 0.5)

# ---------------- loads ----------------
loads = {}
# 61 km hybrid craft: road-vehicle-like energy use. Assume 0.20 kWh/km at the wheels (swept 0.15 to 0.30)
for name, km, kwh_per_km in [("craft_61km", 61, 0.20), ("carrier_1200km", 1200, 3.0)]:
    E = km * kwh_per_km
    loads[name] = dict(km=km, kwh_per_km=kwh_per_km, E_kwh=E)
loads["island_100kW_24h"] = dict(E_kwh=2400.0, power_kw=100.0)
loads["island_100kW_7d"] = dict(E_kwh=16800.0, power_kw=100.0)
res["loads"] = loads

def compare(E, power_kw):
    out = {}
    out["baseline_diesel_genset"] = diesel_system(E, power_kw=power_kw)
    out["baseline_LFP_battery"] = battery_system(E)
    out["short_range_electric_NMC"] = battery_system(E, PACK["nmc_pack"], PACK_VL["nmc_pack"])
    out["long_range_sofc_efuel_plus_battery_buffer"] = sofc_system(E, "efuel", ETA["sofc"], power_kw, battery_kwh=0.1 * power_kw)
    out["long_range_sofc_gt_hybrid_efuel"] = sofc_system(E, "efuel", ETA["sofc_gt"], power_kw, battery_kwh=0.1 * power_kw)
    out["sofc_on_diesel_for_reference"] = sofc_system(E, "diesel", ETA["sofc"], power_kw)
    out["liquid_hydrogen_pemfc"] = pemfc_h2(E, power_kw)
    out["aluminium_seawater_h2_water_from_sea"] = al_seawater_h2(E, power_kw, False)
    out["aluminium_water_h2_water_carried"] = al_seawater_h2(E, power_kw, True)
    out["aluminium_air_swap_pack_400Whkg"] = al_air(E, 400.0)
    return out

for name, ld in loads.items:
    p = ld.get("power_kw", max(20.0, ld["E_kwh"] / 2))
    c = compare(ld["E_kwh"], p)
    base = c["baseline_diesel_genset"]["mass_kg"]
    baseb = c["baseline_LFP_battery"]["mass_kg"]
    for k, v in c.items:
        v["usable_kWh_per_kg"] = ld["E_kwh"] / v["mass_kg"]
        v["mass_ratio_to_diesel"] = v["mass_kg"] / base
        v["mass_ratio_to_LFP"] = v["mass_kg"] / baseb
        v["waste_heat_per_kWh"] = v["waste_heat_kwh"] / ld["E_kwh"]
    res[name] = c

# e-fuel supply chain: electricity per kWh of delivered traction or electric output
ptl = {}
for eta_ptl in [0.35, 0.40, 0.45, 0.50]:
    ptl[eta_ptl] = dict(sofc_55=1 / (eta_ptl * 0.55), sofc_gt_65=1 / (eta_ptl * 0.65), diesel_engine_40=1 / (eta_ptl * 0.40))
ptl["battery_electric"] = 1 / (0.92 * 0.95 * 0.90)
res["electricity_kwh_per_delivered_kwh"] = ptl

# denser packs: honeycomb seating of cylindrical cells, hex vs square lattice, plus wall share
pack = {}
for wall_frac in [0.03, 0.06, 0.10]:
    hexf = 0.9069 * (1 - wall_frac); sq = 0.7854 * (1 - wall_frac)
    pack[wall_frac] = dict(hex_fill=hexf, square_fill=sq, gain_vs_square=hexf / sq - 1)
# prismatic cells in a rectangular pack: fill ~0.90 to 0.95 already
pack["prismatic_reference_fill"] = 0.92
pack["hex_cylindrical_vs_prismatic"] = 0.9069 * 0.94 / 0.92 - 1
res["denser_packs"] = pack

# chaos-mixed waste fuel: break-even yield gain. Baseline anaerobic digestion ~ 0.3 m3 methane per kg VS? use relative.
# If mixing raises yield by x and costs extra mixing energy m (fraction of output), net gain = x - m.
res["chaos_mixing_note"] = "yield gain unmeasured; net gain = yield gain minus extra mixing energy share"

# Super-battery cascade: SOFC (ethanol/ammonia/H2) + Al-S buffer at 100-110 C + Al-air cassette
sb = {}
for E, p, nm in [(loads["craft_61km"]["E_kwh"], 20, "craft_61km"), (loads["carrier_1200km"]["E_kwh"], 300, "carrier_1200km")]:
    s = sofc_system(E, "efuel", 0.55, p, battery_kwh=0.05 * E)
    sb[nm] = s
res["super_battery_cascade_like_sofc"] = sb

json.dump(res, open("results.json", "w"), indent=1, default=float)
for name in loads:
    print("==", name, loads[name])
    for k, v in res[name].items:
        print(f"  {k:45s} mass {v['mass_kg']:9.1f} kg  {v['usable_kWh_per_kg']:7.3f} kWh/kg  x diesel {v['mass_ratio_to_diesel']:6.2f}  x LFP {v['mass_ratio_to_LFP']:6.2f}  heat/kWh {v['waste_heat_per_kWh']:.2f}")
print(res["aluminium_stoich"])
print(json.dumps(ptl, indent=0))
print(pack)
