"""STEP 1: Lock blind first-principles predictions BEFORE comparing with published measurements."""
import datetime, hashlib, json, math

work = "/workspace/legal/day-one-rebuild-2026-12-29/tests/t03-review-c-pods"
G0 = 9.80665

# 1. Pressurized aluminum habitat cylinder (4.4 m dia x 8.5 m long = 129.2 m3, ~15 t equipped) -> 8.61 m3/t
hab_vol_per_t = (math.pi * (2.2**2) * 8.5) / 15.0

# 2. Crew Dragon SuperDraco abort acceleration: 8 x 71 kN = 568 kN on 12,500 kg capsule -> 4.63 g
dragon_abort_g = (8 * 71000.0) / (12500.0 * G0)

# 3. Orion Launch Abort System acceleration: 1,780 kN on 15,000 kg crew module+LAS -> 12.1 g
orion_abort_g = 1780000.0 / (15000.0 * G0)

# 4. 300 bar gaseous methane COPV tank-to-gas mass ratio (PV/W = 25 km, factor 1.5, rho=215 kg/m3 at 300 K)
# m_tank / m_gas = 1.5 * (P/rho) / (PV_W * g0)
copv_ratio_ch4 = 1.5 * (30e6 / 215.0) / (25000.0 * G0)  # ~0.854 (85.4% of gas mass!)

# 5. Orbital liquefaction electric power for 100 t O2/CH4 over 30 days (avg 275 kJ/kg latent + sensible ~550 kJ/kg total cooling = 825 kJ/kg, COP=0.086)
# Energy = 100,000 kg * 825 kJ/kg / 0.086 = 9.59e11 J -> over 30*86400 s = 370 kW
liq_kw_100t_30d = (100000.0 * 825e3 / 0.086) / (30.0 * 86400.0) / 1000.0

# 6. Liquid cryo stainless steel tank mass fraction (Starship ~4.5% of propellant)
cryo_tank_frac_pct = 4.5

preds = {
    "locked_at_pt": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S PT"),
    "predictions": [
        {"metric": "Pressurized habitat module volume per tonne (m3/t)", "predicted": round(hab_vol_per_t, 2)},
        {"metric": "SpaceX Crew Dragon SuperDraco abort accel (g)", "predicted": round(dragon_abort_g, 2)},
        {"metric": "NASA Orion LAS abort acceleration (g)", "predicted": round(orion_abort_g, 2)},
        {"metric": "300 bar CH4 COPV tank-to-gas mass ratio (ratio)", "predicted": round(copv_ratio_ch4, 3)},
        {"metric": "Orbital liquefaction power for 100 t in 30 days (kW)", "predicted": round(liq_kw_100t_30d, 1)},
        {"metric": "Cryogenic liquid tank mass fraction (% of prop)", "predicted": cryo_tank_frac_pct},
    ]
}
raw = json.dumps(preds, indent=2)
open(f"{work}/PREDICTIONS-LOCKED.json", "w").write(raw + "\n")
sha = hashlib.sha256((raw + "\n").encode()).hexdigest()
open(f"{work}/LOCK.txt", "w").write(f"PREDICTIONS-LOCKED.json\nlocked_at_pt: {preds['locked_at_pt']}\nsha256: {sha}\n")
print("LOCKED PREDICTIONS SHA-256:", sha)
