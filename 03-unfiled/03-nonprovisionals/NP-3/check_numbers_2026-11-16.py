# NP-3 number check, 16 Nov 2026. Re-derives the figures in [0018], [0019], [0022], [0026]-[0027].
KSI = 6.894757  # MPa per ksi
print("== Steel grades (nominal minimum yield)")
for g,k in (("HSLA-65",65),("HSLA-80 / HY-80",80),("HSLA-100",100),("HSLA-115",115)):
    print(f"{g}: {k} ksi = {k*KSI:.0f} MPa")
print("Definition [0018] 'at least 450 MPa (65 ksi)': 65 ksi =", round(65*KSI,1), "MPa -> HSLA-65 falls just BELOW 450")

print("\n== [0019] thinning check: 690 MPa at 88% thickness vs 552 MPa reference")
r = 690*0.88/552
print(f"tension capacity ratio = {r:.3f} (spec 'about 1.10')")
print("plate bending stiffness ~ t^3:", round(0.88**3,3), "; elastic buckling stress ~ t^2:", round(0.88**2,3))
print("stress at same load rises by", round(1/0.88-1,3), "-> fatigue stress range +13.6% (fatigue strength of welded steel does not rise with yield)")
for t in (0.88,):
    print("hull-girder section modulus of thinned strakes scales ~t ->", t, "; girder deflection rises up to", round(1/t-1,3))

print("\n== [0022] flood limitation")
for fill in (0.80, 0.85, 0.90):
    print(f"blocks fill {fill:.0%} of void -> water entering reduced by about {fill:.0%} (ignoring surface cell uptake)")
print("spec 'about 85% less' is consistent with ~85% fill; the claimed minimum (>=80%) gives ~80%")

print("\n== Foam-glass weight and retained buoyancy")
for vol in (6000, 15000):
    for rho in (115, 165):
        w = vol*rho/1000
        kept = vol*0.85*(1025-rho)/1000
        print(f"{vol} m3 at {rho} kg/m3: adds {w:.0f} t; if voids breached, keeps ~{kept:.0f} t of buoyancy (85% fill)")
print("Displacement savings 4.5% / 7.3% [0023]-[0024]: no weight breakdown in the spec; foam-glass mass (690-2,475 t) must be netted in. Cannot verify.")

print("\n== [0027] cranes and blocks")
for m in (500,1000,2000):
    print(f"block {m} t with 1,000 t gantries: needs {-(-m//1000)} crane(s) in tandem (plus rigging margin)")
