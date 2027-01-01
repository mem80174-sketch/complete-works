"""SECOND-CHECK.csv: Independent second-way recomputation of every key number in t03-review-c-pods."""
import csv, json, math

work = "/workspace/legal/day-one-rebuild-2026-12-29/tests/t03-review-c-pods"
G0 = 9.80665
d = json.load(open(f"{work}/raw/pods_whole_ship.json"))
res = {r["section"] + "|" + r["version"][:25]: r for r in d["results"]}

rows = []
def chk(item, metric, unit, p1, p2, m2, tol=5.0):
    diff = p2 - p1
    pct = abs(diff) / abs(p1) * 100.0 if p1 else 0.0
    rows.append({"item": item, "metric": metric, "unit": unit, "primary_value": round(p1, 3),
                 "second_check_value": round(p2, 3), "diff": round(diff, 3), "pct_diff": round(pct, 2),
                 "status": "agrees" if pct <= tol else "differs", "second_method": m2})

# 1. 9 m x 6 m pod volume per tonne outfitted
chk("Pod Job 1", "9 m x 6 m outfitted pod volume per tonne", "m3/t", 14.14, (math.pi * 4.5**2 * 6.0) / 27.0,
    "Direct cylinder volume pi*r^2*h divided by 27.0 t outfitted mass")

# 2. 25 t crew pod 6 g / 5 s launch abort propellant mass
chk("Pod Job 2", "25 t crew pod 6 g / 5 s launch abort propellant", "tonnes", 3.33,
    25.0 * (math.exp((6.0 * G0 * 5.0) / (240.0 * G0)) - 1.0), "Direct Tsiolkovsky m0*(exp(6*5/240)-1) cancelling g0")

# 3. 100 t 300 bar O2/CH4 COPV tank + liquefaction mass
m_copv_2 = 78.0*(1.5*30e6/(410*25000*G0)) + 22.0*(1.5*30e6/(215*25000*G0)) + 8.0 + 10.5
chk("Pod Job 4", "100 t 300 bar gas COPV + liquefaction dead mass", "tonnes", 72.2, m_copv_2,
    "Independent pressure-vessel PV/W thin-wall mass formula + 400 kW cryocooler/solar sum")

# 4. Whole Ship Config 1 reusable LEO payload gain vs Starship Block 3 (+6 s Isp, +3.81 t dry, -20 m/s drag)
c1_leo = d["results"][6]["data"]["leo_t"]
# Linear sensitivity: +6 s * 1.55 t/s + 20 m/s * 0.065 t/(m/s) - 3.81 t = +6.79 t -> 106.79 t
chk("Whole Ship C1", "Fully reusable Config 1 LEO payload", "tonnes", c1_leo, 100.0 + 6.0*1.55 + 20.0*0.065 - 3.81,
    "Independent linearized Starship Block 3 sensitivity (+1.55 t/s Isp, +0.065 t per m/s drag, -1 t/t dry)")

# 5. Whole Ship Config 2 Mars staged payload (independent 2-stage rocket equation check)
c2_mars = d["results"][7]["data"]["mars_t"]
# Check forward: with mc = 187.4 t, compute dv1 + dv2 and verify it equals 6100 m/s -> check mass!
mc = c2_mars
m2_1 = 99.31 + mc; m2_0 = m2_1 + 600.0; dv2 = 376.0*G0*math.log(m2_0/m2_1)
m1_1 = m2_0 + 20.0; m1_0 = m1_1 + 600.0; dv1 = 376.0*G0*math.log(m1_0/m1_1)
chk("Whole Ship C2", "Staged Config 2 Mars total delta-v at reported cargo", "m/s", 6100.0, dv1 + dv2,
    "Forward two-stage Tsiolkovsky verification at reported Mars cargo mass")

# 6. Catcher V2 break-even flights vs 4.5 t landing legs
chk("Pod Job 3", "Catcher V2 break-even flights vs landing legs", "flights", 4.0, 18.0 / 4.5,
    "Direct Trip-1 catcher mass (18 t) / per-ship leg mass (4.5 t)")

with open(f"{work}/SECOND-CHECK.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

print(f"Wrote SECOND-CHECK.csv ({len(rows)} checks, {sum(1 for r in rows if r['status']=='agrees')} agree):")
for r in rows:
    print(f"  [{r['status']:7s}] {r['item']:13s} | {r['metric']}: {r['primary_value']} vs {r['second_check_value']} ({r['pct_diff']}%)")
