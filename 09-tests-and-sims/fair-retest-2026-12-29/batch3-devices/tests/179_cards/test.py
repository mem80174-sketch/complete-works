# Thermal interface resistance for 25 um bond line
t=25e-6
for n,k in (("standard paste",4),("premium non-conductive paste",12),("indium",86),("liquid metal",40)):
    print(n, f"{t/k*1e6:.2f} mm2K/W")
print("Fallback paste needs above", 12*1.1, "W/mK to beat premium non-conductive paste by 10 percent")
# Substrate spreading: 1D through-plane of 100 um
for n,k in (("SiC",490),("BAs",1300),("diamond",2000)):
    print(n, f"100 um through-plane {100e-6/k*1e6:.3f} mm2K/W")
