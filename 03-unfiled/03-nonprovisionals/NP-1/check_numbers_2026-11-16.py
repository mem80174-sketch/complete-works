# NP-1 number check (16 Nov 2026). Re-derives the energy, mass and dimension figures in [0019].
IN=0.0254; FT=0.3048
print("102 in =", round(102*IN,3), "m (spec 2.59)")
print("224 in =", round(224*IN,3), "m (spec 5.69)")
print("45 ft  =", round(45*FT,2), "m (spec range 7-14 m)")
# Energy budget
for kwh_mi in (1.5, 2.0, 2.5):
    drive = 200*kwh_mi
    for work in (80, 160):
        print(f"{kwh_mi} kWh/mi: drive {drive:.0f} + work {work} = {drive+work:.0f} kWh")
print("work load check: 10kW*8h =", 10*8, "kWh; 20kW*8h =", 20*8, "kWh (spec 80-160)")
# Pack mass at 150 Wh/kg
for cap in (400, 700):
    m_usable = cap/0.150/1000
    m_gross = cap/0.90/0.150/1000   # if usable = 90% of nameplate (assumption)
    print(f"{cap} kWh usable: {m_usable:.2f} t at 150 Wh/kg on usable; {m_gross:.2f} t if usable is 90% of nameplate")
# Margin: worst case need vs pack
worst = 200*2.5+160
print("worst-case need", worst, "kWh vs 700 kWh max ->", "OK" if worst<=700 else "SHORT")
best_low = 200*1.5+80
print("lowest need", best_low, "kWh; 400 kWh pack covers it with", 400-best_low, "kWh spare")
print("400 kWh pack vs worst case 660 kWh ->", "SHORT by %d kWh" % (worst-400))
# Mass sanity: gross mass lower bound 5 t vs pack mass in the 400-700 kWh embodiment
print("5 t gross lower bound minus 2.67 t pack leaves", round(5-2.67,2), "t for a 7-14 m body + lift: implausible for that embodiment")
