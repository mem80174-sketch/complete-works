import math
# Drip stage: gravity drip from a pinhole. Tate's law drop radius for water.
sig,rho,g=0.072,1000,9.81
for r in (1e-3,1e-4,1e-5,1e-6):
    V=2*math.pi*r*sig/(rho*g)
    d=(6*V/math.pi)**(1/3)
    P=2*sig/r
    print(f"pinhole radius {r*1e6:.0f} um: gravity drop diameter {d*1e6:.0f} um, capillary pressure to push through {P/1e3:.1f} kPa")
print("inkjet drops are about 10-50 um; aerosol jet lines about 10 um")
# Beam stages: diffraction limit ~ lambda/2
for n,l in (("visible light",500e-9),("EUV light",13.5e-9),("electron 100 keV",3.7e-12),("thermal neutron",0.18e-9)):
    print(n,"wavelength",l*1e9,"nm")
print("Practical resolution: optical lithography ~40 nm, EUV ~13 nm, e-beam ~5-10 nm, gas deposition is conformal and not patterned by itself.")
# Magnetic alignment of a paramagnetic molecule: U=chi_m B^2/(2 mu0 N_A)
mu0=4e-7*math.pi; kT=1.38e-23*300; NA=6.022e23
for chi in (1e-9,1e-7):  # m3/mol
    for B in (1,10):
        U=chi*B*B/(2*mu0*NA)
        print(f"molar susceptibility {chi} at {B} T: U/kT = {U/kT:.2e}")
# Particle of radius R with volume susceptibility chi_v
for R in (10e-9,100e-9,1e-6):
    vol=4/3*math.pi*R**3
    U=1e-3*vol*1.0/(2*mu0)
    print(f"particle radius {R*1e9:.0f} nm, chi_v 1e-3, 1 T: U/kT = {U/kT:.2e}")
# Stretch-bond: parts bonded on a prestretched mat. On release, spacing shrinks by the stretch ratio s.
for s in (1.5,2,3):
    print(f"stretch ratio {s}: feature pitch after release {1/s:.2f} of as-bonded; rigid parts must buckle or wrinkle")
