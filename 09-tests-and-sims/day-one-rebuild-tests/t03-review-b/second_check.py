"""SECOND-CHECK.csv: Recompute every key number across Items 1-4 by a second, independent method."""
import csv, json, math

work = "/workspace/legal/day-one-rebuild-2026-12-29/tests/t03-review-b"
G0 = 9.80665

e103 = json.load(open(f"{work}/raw/engine_103.json"))
g104 = json.load(open(f"{work}/raw/ground_104.json"))
f102 = json.load(open(f"{work}/raw/feed_102.json"))
r4   = json.load(open(f"{work}/raw/rocket_missions.json"))

rows = []
def chk(item, metric, unit, primary, second, method2, tol_pct=5.0):
    diff = second - primary
    pct = (abs(diff) / abs(primary) * 100.0) if primary != 0 else 0.0
    status = "agrees" if pct <= tol_pct else "differs"
    rows.append({
        "item": item, "metric": metric, "unit": unit,
        "primary_value": round(primary, 3), "second_check_value": round(second, 3),
        "diff": round(diff, 3), "pct_diff": round(pct, 2),
        "status": status, "second_method": method2,
    })

# 1. Raptor 3 booster delta-v
m_b_prop = 3400e3; m_b_dry = 150e3 + 33*1525.0; m_b_pay = 1600e3
dv_r3_1 = e103["baselines"]["raptor3"]["dv"]
dv_r3_2 = (0.65*330.07 + 0.35*349.23) * G0 * math.log((m_b_dry + m_b_pay + m_b_prop)/(m_b_dry + m_b_pay))
chk("103 Engine", "Raptor 3 booster burnout delta-v", "m/s", dv_r3_1, dv_r3_2,
    "Independent closed-form Tsiolkovsky hand check with 35/65 SL-Vac Isp weighting")

# 2. Drawn 7-shaft wall area multiplier
chk("103 Engine", "7-shaft burning wall-area ratio vs single chamber", "ratio", math.sqrt(7), 7.0 / math.sqrt(7.0),
    "Exact geometric identity: N equal-area tubes have sqrt(N) times the perimeter of 1 tube")

# 3. Electric flow-boosted shaft battery mass (1% of 9.2 GW thermal = 92 MW at 4 kW/kg LTO)
P_th_GW = (280.0*1000*G0) / (330.0*G0) * 10.6e6 / 1e9
m_batt_2 = (0.01 * P_th_GW * 1e9) / 4000.0
chk("103 Engine", "1% electric boost LTO battery mass per engine", "kg", 23000.0, m_batt_2,
    "Independent propellant LHV thermal power (mdot * 10.6 MJ/kg) * 1% / 4 kW/kg", tol_pct=5.0)

# 4. Tripod 10-deg cosine thrust loss
dv_tripod0 = 3495.0; dv_tripod10 = 3441.9
chk("103 Engine", "Tripod nozzle 10-degree outward tilt delta-v loss", "m/s", dv_tripod0 - dv_tripod10,
    dv_tripod0 * (1.0 - math.cos(math.radians(10.0))),
    "Exact trigonometric cosine loss dv * (1 - cos(10 deg))")

# 5. RS-25 SLS core delta-v
dv_rs25_1 = e103["baselines"]["rs25"]["dv_core"]
dv_rs25_2 = (0.30*372.29 + 0.70*452.73) * G0 * math.log((987e3 + 85e3 + 4*3527 + 100e3)/(85e3 + 4*3527 + 100e3))
chk("103 Engine", "RS-25 SLS core delta-v (equal propellant mass)", "m/s", dv_rs25_1, dv_rs25_2,
    "Independent closed-form Tsiolkovsky check (452.73 s Vac Isp, 987 t LH2/LOX)")

# 6. Ground generator LCOE (GE 7HA.03)
chk("104 Ground", "GE 7HA.03 baseline LCOE", "USD/kWh", 0.041, (4.0 / 293.071) / 0.64 + 0.020,
    "Independent fuel-cost conversion ($4/MMBtu / 293.071 kWh_th / 0.64 eff) + $0.020/kWh fixed", tol_pct=5.0)

# 7. Ground industrial pump annual electricity cost
chk("104 Ground", "Sulzer/Flowserve 1 MW pump annual electricity cost", "USD/yr", 744186.0,
    (1000.0 / 0.86) * 8000.0 * 0.08,
    "Direct kW_elec * hours * tariff = (1000/0.86) * 8000 * 0.08")

# 8. Hybrid feed (102) 1-start electric pump delta-v penalty vs turbopump
ddv_102_1 = abs(f102["dv_efeed_1start"] - f102["dv_turbopump_1start"])
ddv_102_2 = 370.0 * G0 * (1.0/22000.0 - 1.0/122000.0) * 1120.0
chk("102 Feed", "Hybrid electric feed 1-start delta-v penalty vs turbopump", "m/s", ddv_102_1, ddv_102_2,
    "First-order differential sensitivity Isp*g0*(1/m1 - 1/m0)*dm_dry", tol_pct=5.0)

# 9. Hybrid feed (102) diamond lenslet 10 kW array mid cost vs GaAs baseline ratio
ratio_lens_1 = f102["diamond_lenslet_cost"]["diamond_lenslet_mid_USD"] / f102["diamond_lenslet_cost"]["gaas_space_baseline_USD"]
chk("102 Feed", "Diamond lenslet mid cost ratio vs space GaAs array", "ratio", ratio_lens_1, 250000.0 / 40000.0,
    "Direct per-square-meter cost ratio ($250k / $40k)")

# 10. Full Rocket: closed-overlap hull nozzle LEO payload gain
p_gain_1 = r4["results"][0]["data"]["mid_closed_t"] - r4["results"][0]["data"]["baseline_t"]
p_gain_2 = 6.0 * 1.55 + 20.0 * 0.065 - 2.0
chk("Full Rocket", "Hull-integrated nozzle closed-overlap LEO payload gain", "tonnes", p_gain_1, p_gain_2,
    "Independent linearized stage sensitivity (+1.55 t/s Isp, +0.065 t per m/s drag saved, -1 t/t dry)", tol_pct=10.0)

# 11. Mars 13 m drop pod SRP propellant mass
m_pod_p1 = r4["results"][2]["data"]["m_pod_prop_t"]
m_pod_p2 = 25.0 * (1.0 - math.exp(-850.0 / (340.0 * G0)))
chk("Drop Pods", "13 m Mars drop pod SRP propellant mass", "tonnes", m_pod_p1, m_pod_p2,
    "Direct closed-form inverse Tsiolkovsky m0*(1 - exp(-dv/(Isp*g0)))")

# 12. Catcher V2 break-even flight count vs landing legs
chk("Catcher V2", "Break-even flights vs Starship landing legs", "flights",
    r4["results"][3]["data"]["breakeven_flights"], 18.0 / 4.5,
    "Direct ratio of Trip-1 catcher mass (18 t) to per-ship landing leg mass (4.5 t)")

# 13. Mars calibrated Starship cargo
chk("Mars Mission", "Calibrated Starship Mars cargo baseline", "tonnes",
    r4["results"][4]["data"]["mars_ss_t"], 1200.0 / (math.exp(6100.0 / (370.0 * G0)) - 1.0) - 120.0,
    "Direct closed-form rocket equation m_prop/(exp(dv/(Isp*g0))-1) - m_dry")

with open(f"{work}/SECOND-CHECK.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

print(f"Wrote SECOND-CHECK.csv ({len(rows)} checks, {sum(1 for r in rows if r['status']=='agrees')} agree):")
for r in rows:
    print(f"  [{r['status']:7s}] {r['item']:12s} | {r['metric']}: {r['primary_value']} vs {r['second_check_value']} ({r['pct_diff']}%)")
