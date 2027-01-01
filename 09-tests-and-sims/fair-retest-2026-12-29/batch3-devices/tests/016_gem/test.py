for k in (0.2,1.2,2.0):
  for t in (0.5e-3,1e-3,5e-3):
    print(f"k={k} t={t*1e3}mm R={t/k*1e4:.2f} cm2K/W vs pad {t/6*1e4:.2f}; trigger time {t*t/1.4e-7:.1f} s")
print("break-even k equals the pad conductivity, 6 W/mK")
# bending strain of a 25 um silicon island
for R in (6.2e-3,8.1e-3):
  print(f"25um Si at R={R*1e3}mm surface strain {12.5e-6/R*100:.3f}%")
