# NP-5 number check, 16 Nov 2026. Re-derives the figures in [0017], [0019] and the return-pack energy balance.
# Generic physics only. Assumptions labelled.
import math
s=5.670374e-8; eps=0.90  # emissivity assumption
print("== Radiators [0017] (two-sided, eps 0.90, deep-space sink, radiator at coolant temp)")
for T in (27,60):
    q=2*eps*s*(T+273.15)**4
    print(f"{T} C: {q:.0f} W/m2 two-sided -> {1e6/q:.0f} m2 per MW; with 25% Earth-IR/albedo derate -> {1e6/(0.75*q):.0f} m2/MW")
print("claim 2 allows 800 m2/MW at 27 C: rejects only", round(800*2*eps*s*300.15**4/1e6,2), "MW per MW of load -> inoperative pairing")
print("radiator area 100 MW block: 80,000-120,000 m2 (0.08-0.12 km2) before derate")
print("\n== Solar arrays")
for wkg in (80,120):
    P=110e6  # 100 MW IT + ~10% bus overhead (assumption)
    print(f"{wkg} W/kg: array mass for 110 MW = {P/wkg/1000:.0f} t ({P/wkg/1000/100:.1f} t per MW of IT)")
print("array area at 30% cell efficiency, 1361 W/m2:", round(110e6/(1361*0.30)/1e6,3), "km2")
print("\n== Mass and launch")
for tpm in (20,40):
    print(f"{tpm} t/MW -> {tpm*100} t per 100 MW block -> {tpm*100/100:.0f} flights of 100 t")
print("public comparison: SpaceX AI1 75 kW/t = 13.3 t/MW; Starcloud-3 200 kW/3 t = 15 t/MW (draft 20-40 t/MW is conservative)")
print("\n== Dawn-dusk eclipse (cylindrical shadow), solstice worst case")
Re=6378.137
for h in (550,650,800):
    a=Re+h; n=math.sqrt(398600.4418/a**3)
    i=math.degrees(math.acos(-(2*1.99106e-7*a**3.5*(1)/(3*1.08263e-3*Re**2*math.sqrt(398600.4418)))))
    beta_min=180-i-23.44
    beta_crit=math.degrees(math.asin(Re/a))
    if beta_min<beta_crit:
        frac=math.degrees(math.acos(math.sqrt(h**2+2*Re*h)/(a*math.cos(math.radians(beta_min)))))/180
    else: frac=0
    T=2*math.pi/n/60
    print(f"h {h} km: incl {i:.1f} deg, beta_min {beta_min:.1f}, beta_crit {beta_crit:.1f} -> worst eclipse {frac*T:.1f} min of {T:.1f} min orbit")
print("=> 'sunlight for nearly all of each orbit' is true most of the year, but a ~2-3 month solstice season needs storage or planned throttling (not in spec)")
print("\n== Ground power freed [0019]: 100 MW IT x PUE 1.15 =", 100*1.15, "MW (spec 115) OK")
print("\n== Return-pack energy balance (claims 8-13)")
wh_kg=250  # pack-level Li-ion, assumption
E_kwh=wh_kg/1000
print(f"pack at {wh_kg} Wh/kg returns {E_kwh} kWh per kg ({E_kwh*3.6:.1f} MJ/kg)")
orb=0.5*7.6e3**2/1e6 + 9.81*500e3/1e6
print(f"orbital energy per kg to 500 km: {orb:.1f} MJ/kg = {orb/3.6:.1f} kWh/kg; ratio vs pack energy {orb/(E_kwh*3.6):.0f}x")
prop_chem=10*13.0  # ~10 kg methalox per kg to LEO (assumption) x ~13 MJ/kg combustion (assumption)
print(f"propellant chemical energy ~{prop_chem:.0f} MJ per kg to LEO -> ~{prop_chem/(E_kwh*3.6):.0f}x the energy the pack brings back (per trip)")
for usd_kg in (200,1000):
    print(f"launch ${usd_kg}/kg vs electricity ${0.10*E_kwh:.3f}/kg-trip at $0.10/kWh -> cost ratio {usd_kg/(0.10*E_kwh):,.0f}x")
print("Lunar case: delivered energy value is higher (lunar night ~354 h), but launch+landing costs also higher; plausible niche, not grid supply.")
