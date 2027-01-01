# NP-4 number check, 16 Nov 2026. Re-derives figures in [0004], [0015]-[0022]. Assumptions labelled.
import math
IT=1.0; FULL=1.15  # GW
print("== Sizing [0016]")
print("PUE implied 1.15/1.0 =", FULL/IT)
print("firm 1.0 GW / full draw 1.15 =", round(1.0/FULL,3), "-> curtail", round(1-1.0/FULL,3))
print("N+1: 1.25 GW minus one 50 MW unit =", 1.25-0.05, "GW >= 1.15 ->", 1.20>=FULL)
print("batteries 800 x 5 MWh =", 800*5/1000, "GWh; 800 x 2.5 MW =", 800*2.5/1000, "GW")
print("ride-through batteries alone at full draw:", round(4.0/FULL,2), "h (spec 3.5); at 90% usable:", round(3.6/FULL,2), "h")
solar_cf=0.25  # assumption
print("average supply firm 1.0 + solar 1.5 x CF 0.25 =", 1.0+1.5*solar_cf, "GW (spec 'about 1.3 GW')")
print("\n== What does 'combined capacity ~1.3x load' mean? [0015] vs [0016]")
for name,cap in (("nameplate firm+solar+battery",1.0+1.5+2.0),("firm+battery discharge",1.0+2.0),("firm+solar",2.5),("average supply",1.3)):
    print(f"{name}: {cap:.2f} GW = {cap/FULL:.2f}x full draw, {cap/IT:.2f}x IT")
print("Only the 'average supply / IT load' reading gives ~1.3x; claim 7 range 1.1-2.0x fails under nameplate readings.")
print("\n== Stress event S4: carry campus + export 0.3 GW per GW")
for firm in (1.0,1.25):
    need=FULL+0.3-firm
    print(f"firm {firm} GW at night (no solar): battery must supply {need:.2f} GW -> lasts {4.0/need:.1f} h")
print("\n== 'Single medium-voltage tie' current at GW scale")
for kv in (13.8,34.5,69):
    for p in (FULL, FULL+0.3):
        I=p*1e9/(math.sqrt(3)*kv*1e3)
        print(f"{p:.2f} GW at {kv} kV -> {I/1000:.1f} kA (typical MV switchgear bus ~3-5 kA)")
print("\n== Block and rack [0018], [0022]")
print("50 MW / 350 racks =", round(50e3/350), "kW per rack (claim 3 range 130-250 kW)")
print("1 GW / 50 MW =", int(1000/50), "blocks")
print("250 kW rack at 800 V DC =", 250e3/800, "A")
print("\n== Cooling loop and heat pumps [0020]-[0021]")
m=50e6/(4180*10); print(f"50 MW block, 10 K loop rise: {m:.0f} kg/s (~{m/1000:.2f} m3/s)")
for Tc,Th in ((50,86),(30,86)):
    cop_c=(Th+273.15)/(Th-Tc); cop=0.5*cop_c
    print(f"lift {Tc}->{Th} C: Carnot heating COP {cop_c:.1f}; ~50% of Carnot -> {cop:.1f}; electricity per 1 GW heat out ~{1000/cop:.0f} MW")
print("\n== Thermal store sizing [0021] (shift 20% of heat for 6 h, store dT 10 K) - assumption")
E=0.2*FULL*6*3.6e12  # J
V=E/(4.18e6*10); print(f"{E/3.6e12:.2f} GWh_th -> {V:,.0f} m3 of water")
print("\n== Background [0004]")
print("LBNL Queued Up 2025: 1,400 GW gen + 890 GW storage =", 1400+890, "GW (end 2024) OK")
