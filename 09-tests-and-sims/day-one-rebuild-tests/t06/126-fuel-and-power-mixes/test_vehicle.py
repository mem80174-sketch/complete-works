"""Vehicle and carrier loads, with drivetrain masses counted on both sides, sweeps and break-evens."""
import json, math
exec(open("test_fuel.py").read().split("# ---------------- loads ----------------")[0])

# drivetrain specific power, kW per kg (public typical ranges; swept)
DT = dict(diesel_engine=0.75, electric_motor=2.5, sofc=0.10, pemfc=0.65, gt_bottom=1.0)
out = {}

def veh_diesel(E, P, eta=0.38):
    f = E / (eta * LHV["diesel"]); tank = f * 0.10
    eng = P / DT["diesel_engine"]
    return dict(mass=f + tank + eng, fuel=f, heat=E * (1 - eta) / eta, vol=f / 0.835 * 1.08)

def veh_battery(E, P, whkg=150.0, dod=0.9):
    m = E * 1000 / (whkg * dod)
    return dict(mass=m + P / DT["electric_motor"], heat=E * 0.08, vol=E * 1000 / (250 * dod))

def veh_sofc(E, P, eta=0.55, fuel="efuel", buffer_frac=0.05, sofc_kwkg=0.10, avg_frac=1.0):
    """avg_frac: fuel cell sized to this fraction of peak power P; the battery buffer takes the peaks."""
    f = E / (eta * LHV[fuel])
    if fuel == "lh2":
        store = f / LH2_GRAV
    else:
        store = f * 1.10
    buf = E * buffer_frac * 1000 / (150 * 0.9)
    return dict(mass=store + P * avg_frac / sofc_kwkg + buf + P / DT["electric_motor"], fuel=f, heat=E * (1 - eta) / eta)

def veh_lh2_pem(E, P):
    f = E / (0.50 * LHV["lh2"])
    return dict(mass=f / LH2_GRAV + P / DT["pemfc"] + P / DT["electric_motor"], fuel=f, heat=E)

def veh_al_air(E, P, whkg=400.0):
    return dict(mass=E * 1000 / whkg + P / DT["electric_motor"], heat=E * 0.5)

def veh_al_h2(E, P, carried=False):
    h2 = E / (0.50 * LHV["lh2"]); al = h2 / h2_per_al
    water = water_per_al * al if carried else 0.0
    return dict(mass=al * 1.15 + water + P * 5.0 + P / DT["pemfc"] + P / DT["electric_motor"], fuel=al)

cases = {
 "craft_61km": dict(E=61 * 0.20, P=50.0),
 "carrier_1200km": dict(E=1200 * 3.0, P=1500.0),
}
for nm, c in cases.items():
    E, P = c["E"], c["P"]
    d = dict(diesel_engine=veh_diesel(E, P), LFP_battery=veh_battery(E, P), NMC_battery=veh_battery(E, P, 200.0),
             sofc_efuel_buffer=veh_sofc(E, P), sofc_gt_efuel=veh_sofc(E, P, 0.65), sofc_diesel=veh_sofc(E, P, fuel="diesel"),
             lh2_pemfc=veh_lh2_pem(E, P), al_air_400=veh_al_air(E, P), al_seawater_h2=veh_al_h2(E, P), al_water_carried=veh_al_h2(E, P, True))
    for k, v in d.items():
        v["kWh_per_kg"] = E / v["mass"]
    out[nm] = dict(E_kwh=E, P_kw=P, systems=d)

# break-even trip energy: where SOFC efuel mass equals LFP battery mass, craft power 50 kW, and diesel
def crossover(P, f_a, f_b, lo=0.1, hi=1e6):
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if f_a(mid, P) - f_b(mid, P) > 0: lo = mid
        else: hi = mid
    return math.sqrt(lo * hi)
out["crossover_kWh"] = {}
for P in [20, 50, 200, 1000, 1500]:
    out["crossover_kWh"][P] = dict(
        sofc_vs_LFP=crossover(P, lambda E, P: veh_battery(E, P)["mass"] - veh_sofc(E, P)["mass"], lambda E, P: 0) if False else None)
# simpler: scan
def find_cross(fa, fb, P):
    prev = None
    E = 0.5
    while E < 1e6:
        s = fa(E, P)["mass"] - fb(E, P)["mass"]
        if prev is not None and s * prev < 0:
            return E
        prev = s; E *= 1.02
    return None
for P in [20, 50, 200, 1000, 1500]:
    out["crossover_kWh"][P] = dict(sofc_lighter_than_LFP_above=find_cross(veh_battery, veh_sofc, P),
                                   sofc_lighter_than_diesel_above=find_cross(veh_diesel, veh_sofc, P),
                                   diesel_lighter_than_LFP_above=find_cross(veh_battery, veh_diesel, P),
                                   lh2_lighter_than_LFP_above=find_cross(veh_battery, veh_lh2_pem, P))

# sweeps for carrier and craft: SOFC specific power, LH2 tank gravimetric, Al-air Wh/kg
sw = {}
for nm, c in cases.items():
    E, P = c["E"], c["P"]
    sw[nm] = dict(
        sofc_kwkg={s: veh_sofc(E, P, sofc_kwkg=s)["mass"] for s in [0.05, 0.1, 0.2, 0.4]},
        al_air_whkg={w: veh_al_air(E, P, w)["mass"] for w in [250, 400, 600, 1000]},
        lh2_grav={g: (lambda: (globals().__setitem__("LH2_GRAV", g), veh_lh2_pem(E, P)["mass"])[1])() for g in [0.06, 0.08, 0.12, 0.20]},
        LFP=veh_battery(E, P)["mass"], diesel=veh_diesel(E, P)["mass"])
    LH2_GRAV = 0.12
out["sweeps"] = sw

# island kit stationary, genset baseline, 100 kW, with sweeps of SOFC efficiency
isl = {}
for E in [2400.0, 16800.0]:
    isl[E] = dict(diesel=diesel_system(E)["mass_kg"], sofc_efuel_55=sofc_system(E, "efuel", 0.55, 100, 10)["mass_kg"],
                  sofc_gt_65=sofc_system(E, "efuel", 0.65, 100, 10)["mass_kg"], LFP=battery_system(E)["mass_kg"],
                  lh2=pemfc_h2(E)["mass_kg"], al_sea=al_seawater_h2(E)["mass_kg"], al_air=al_air(E)["mass_kg"])
out["island"] = isl
# diesel price and e-fuel cost per delivered kWh
cost = {}
for ef_price in [0.15, 0.30, 0.50]:
    cost[ef_price] = dict(efuel_sofc_55=ef_price / 0.55, diesel_gen_40=PRICE["diesel_usd_kwh"] / 0.40, grid_battery=PRICE["elec_usd_kwh"] / 0.92)
out["fuel_cost_usd_per_delivered_kwh"] = cost

avg = {}
for nm, c in cases.items():
    avg[nm] = {af: veh_sofc(c["E"], c["P"], avg_frac=af)["mass"] for af in [0.25, 0.5, 0.75, 1.0]}
    avg[nm]["LFP"] = veh_battery(c["E"], c["P"])["mass"]; avg[nm]["diesel"] = veh_diesel(c["E"], c["P"])["mass"]
out["sofc_avg_fraction_sweep"] = avg
ces = {}
for kpk in [1.0, 2.0, 3.0, 5.0]:
    E = 1200 * kpk; P = 1500.0
    ces[kpk] = dict(diesel=veh_diesel(E, P)["mass"], LFP=veh_battery(E, P)["mass"], sofc=veh_sofc(E, P, avg_frac=0.5)["mass"], lh2=veh_lh2_pem(E, P)["mass"], al_air=veh_al_air(E, P)["mass"])
out["carrier_kwh_per_km_sweep"] = ces
json.dump(out, open("results_vehicle.json", "w"), indent=1, default=float)
for nm in cases:
    print("==", nm, out[nm]["E_kwh"], "kWh", out[nm]["P_kw"], "kW")
    for k, v in out[nm]["systems"].items():
        print(f"  {k:20s} {v['mass']:9.1f} kg  {v['kWh_per_kg']:.3f} kWh/kg")
print(json.dumps(out["crossover_kWh"], indent=0))
print(json.dumps(sw, indent=0))
print(json.dumps(isl, indent=0))
print(json.dumps(cost))
print(json.dumps(avg))
print(json.dumps(ces))
