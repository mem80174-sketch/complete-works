# NP-6 number check, 16 Nov 2026. Generic engineering estimates; assumptions labelled.
# Air composition (dry, mole fraction) as used in US10295254B2 feed table: Ne 18.2 ppm, Kr 1.14 ppm, Xe 0.087 ppm; He 5.24 ppm (Wikipedia Atmosphere of Earth table).
air_ppm={'Ne':18.2,'Kr':1.14,'Xe':0.087,'the owner':5.24}
rho={'Ne':0.900,'Kr':3.749,'Xe':5.894,'the owner':0.1786} # kg/Nm3 at 0 C, 1 atm (standard values)
N2=50000   # Nm3/h UHP N2 -- size of Air Products' Tainan science-park plant (2002 release)
print("== Rare gas available from one park-scale ASU (N2 product 50,000 Nm3/h)")
for ratio in (1.6,2.5):  # air feed / N2 product (assumption: N2-rich vs N2+O2 plant)
    air=N2*ratio
    print(f" air feed {air:,.0f} Nm3/h (ratio {ratio}):")
    for g,rec in (('Ne',0.95),('Kr',0.90),('Xe',0.90),('the owner',0.0)):
        t=air*air_ppm[g]*1e-6*rec*rho[g]*8760/1000
        print(f"   {g}: recovery {rec:.0%} -> {t:,.2f} t/yr")
print(" Note: Kr/Xe concentrate in the liquid-oxygen sump (US10295254 feed table: Kr 5.4 ppm in O2 product).")
print(" A nitrogen-only generator with no oxygen column recovers little Kr/Xe -> spec should say the ASU has an oxygen column / LOX stream.")
print(" Helium in air (5.24 ppm) is not normally recovered by an ASU; the owner supply must come from tool-exhaust recovery (44), as the draft says.")
print("\n== Helium recovery scale check: Samsung cut ~4.7 t/yr the owner on ONE line (Seoul Economic Daily, 6 Nov 2026)")
for fabs in (4,8):
    print(f" {fabs} fabs x 1-3 lines x 4.7 t/yr -> {fabs*4.7:.0f}-{fabs*3*4.7:.0f} t/yr the owner recovered (order of magnitude; line count assumed)")
print("\n== Schedule: draft first wafer ~18 months from go-ahead at pre-permitted park")
print(" NY Empire State Development (2000): pre-permitted sites 'dirt to silicon in as little as 15 months' -> 18 months is plausible but NOT a new idea")
print(" Shell 7-10 months: no public source opened; keep labelled 'estimate'.")
print("\n== Buffer store (claim 17)")
print(" Photoresist: Allresist FAQ -> stable to label expiry, at least 6 months after sale; longer needs 4-8 C storage.")
print("   3-6 months buffer: OK only with refrigerated storage and first-in-first-out rotation.")
print(" Crucibles: quartz crucibles are consumed in Czochralski ingot pulling (QuartzCorp: ~8 ingots per crucible / 400 h).")
print("   Front-end fabs buy finished wafers and do not pull ingots -> crucibles are not a fab consumable unless the park has a wafer plant.")
print("\n== Transformers: 3 standard ratings -> minimum spares = 3 (one per rating) vs one per unique unit")
for units in (12,24,48):
    print(f"  {units} transformers in park: spares needed 3 (shared) vs up to {units} if all bespoke")
