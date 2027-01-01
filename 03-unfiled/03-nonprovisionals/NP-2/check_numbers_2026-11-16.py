# NP-2 number check, 16 Nov 2026. Re-derives the buoyancy and thermal figures in [0004], [0019]-[0022].
# Assumptions are labelled; all are design estimates, not test data.
rho_sw = 1025.0
print("== [0004] Habakkuk reserve buoyancy: pykrete 980 vs seawater 1025")
print("reserve = %.1f %%" % (100*(1-980/rho_sw)))

L,B,D = 50.0, 20.0, 6.0
V = L*B*D
print("\n== Module 50 x 20 x 6 m: volume %.0f m3" % V)
rho_foam = 140.0  # foam glass ~120-165 kg/m3 (assumption)
for rho_ice, label in ((980,"14% pulp pykrete"),(925,"~2% fibre, near plain ice (assumed)")):
    for R in (0.20, 0.30):
        rho_avg = rho_sw*(1-R)
        f = (rho_ice-rho_avg)/(rho_ice-rho_foam)
        print(f"{label}: reserve {R:.0%} needs foam fraction {max(f,0):.1%} of volume (~{max(f,0)*V:.0f} m3), lightship, no deck load")
# deck payload effect on reserve buoyancy (example 1000 t payload)
rho_ice=980; f=0.3125; rho_avg=(1-f)*rho_ice+f*rho_foam
W=rho_avg*V/1000
for pay in (0,500,1000):
    print(f"payload {pay} t: reserve {(1-(W+pay)/(rho_sw*V/1000)):.1%}")

print("\n== Heat leak (sides+base insulated 200 mm, deck uninsulated per [0022])")
A_sb = 2*(L+B)*D + L*B; A_deck = L*B
for k,name in ((0.024,"PIR dry"),(0.035,"PIR aged/wet (assumed)"),(0.045,"foam glass")):
    U=k/0.2
    for dT in (15,20,25):
        print(f"{name} U={U:.3f}: sides+base {A_sb:.0f} m2, dT {dT} K -> {U*A_sb*dT/1000:.1f} kW")
print("Deck 1000 m2 with only a wear skin: even U=1 W/m2K and dT=10 K adds", 1.0*A_deck*10/1000, "kW (deck insulation not stated)")

print("\n== First freeze 155 MWh? (water +5 C -> ice -15 C)")
q = 4.19*5 + 334 + 2.1*15  # kJ/kg
for frac_ice in (1.0, 0.69):
    m = V*frac_ice*1000  # kg water (approx)
    E = m*q/3.6e6  # MWh thermal
    print(f"ice volume {frac_ice:.0%} of body: {E:.0f} MWh thermal; electric at COP 3: {E/3:.0f} MWh")

print("\n== Chiller 5 kW vs 13 kW leak -> COP needed %.1f (plausible at -20 C evaporator: ~2-3)" % (13/5))

print("\n== Ride-through on cold mass (13 kW leak, no cooling)")
m_ice = V*0.69*1000
for dT in (5,10):
    t = m_ice*2.1e3*dT/13e3/86400
    print(f"warming {dT} K: {t:.0f} days")
print("(one month matches warming about -15 -> -11 C, i.e. close to the creep limit cited in [0004])")
