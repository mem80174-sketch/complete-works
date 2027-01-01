"""STEP 2: Compare locked predictions with published engineering data."""
import csv, json

work = "/workspace/legal/day-one-rebuild-2026-12-29/tests/t03-review-c-pods"
locked = json.load(open(f"{work}/PREDICTIONS-LOCKED.json"))["predictions"]

published = {
    "Pressurized habitat module volume per tonne (m3/t)": (7.3, "NASA ISS Destiny Lab (106 m3 / 14.5 t = 7.3 m3/t; whole ISS is 2.18 m3/t incl. truss/solar)"),
    "SpaceX Crew Dragon SuperDraco abort accel (g)": (4.3, "SpaceX Crew Dragon IFA 2020 telemetry (~4.0 to 4.5 g peak abort accel)"),
    "NASA Orion LAS abort acceleration (g)": (11.5, "NASA Orion Ascent Abort-2 / LAS spec (~11 to 12 g peak)"),
    "300 bar CH4 COPV tank-to-gas mass ratio (ratio)": (0.80, "Aerospace Type-IV/V COPV spec (PV/W ~25 to 28 km, ~0.75 to 0.85 kg tank per kg CH4 at 300 bar)"),
    "Orbital liquefaction power for 100 t in 30 days (kW)": (400.0, "NASA Cryogenic Fluid Management / reverse-Brayton 90 K liquefaction (~3.0 to 4.0 kWh_e/kg -> ~400 kW for 100 t/30 d)"),
    "Cryogenic liquid tank mass fraction (% of prop)": (5.0, "SpaceX Starship / Saturn V / Centaur cryo tank mass fraction (~4 to 6% of propellant)"),
}

rows = []
for p in locked:
    m = p["metric"]; pred = p["predicted"]
    pub, src = published[m]
    miss = round(pred - pub, 3)
    pct = round((miss / pub) * 100.0, 2) if pub else 0.0
    rows.append({"metric": m, "locked_prediction": pred, "published_value": pub,
                 "miss_abs": miss, "miss_pct": pct, "source": src})

with open(f"{work}/PREDICTIONS-COMPARE.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

print("=== BLIND PREDICTIONS vs PUBLISHED DATA ===")
for r in rows:
    print(f"  {r['metric']:52s}: pred={r['locked_prediction']:7} vs pub={r['published_value']:7} (miss={r['miss_abs']:+7}, {r['miss_pct']:+6.2f}%)")
