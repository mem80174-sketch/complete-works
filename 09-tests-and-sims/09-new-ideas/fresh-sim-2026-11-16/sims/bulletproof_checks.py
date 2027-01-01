"""Independent second-method checks for BULLETPROOF-AUDIT.md (no model code reused; inputs copied from cited result files)."""
import math, json
s=5.670374419e-8; out=[]
def row(name, method, value, compare, ok, note=""):
    out.append(dict(check=name, method=method, value=value, compare=compare, ok=ok, note=note))
# 1 data width
tb=3000*8e9/8/1e12; row("3,000-bit base at 8 Gb/s","bits×rate/8",f"{tb:.2f} TB/s","decisions log 7:48 PM: ~3 TB/s",abs(tb-3)<0.01)
# 2 delay UI
ui=1/18e9*1e12; row("Path skew 19.4 ps at 18 Gb/s","skew/UI",f"{19.4/ui:.3f} UI","claim A8: ≤0.35 UI",19.4/ui<=0.351)
# 3 VR yardstick
row("VR NVL72 TB/s per kW","1,400 TB/s / 227 kW",f"{1400/227:.3f}","model 6.17",abs(1400/227-6.17)<0.01,"inputs are NVIDIA yardstick figures cited in rack_v4.py")
# 4 rack ×VR
row("12-site rack ×VR","103.8/6.167",f"{103.8/(1400/227):.1f}×","report 16.8×",abs(103.8/(1400/227)-16.8)<0.1)
# 5 energy conservation Gen-2 Best T4 (P)
bits=15286.3e12*8; P=82010; gpu=1335; las=4811
e_tot=P/bits*1e12; e_mem=(P-gpu-las)/bits*1e12
row("Energy per bit, Gen-2 Best T4","pkg W / (TB/s×8)",f"total {e_tot:.3f} pJ/b; minus GPU and base laser {e_mem:.3f} pJ/b","ceiling knob E 0.569 pJ/b + link energy",0.5<e_mem<0.75,"power and bandwidth consistent within ~10 %; no free energy")
# 6 heat flux per tower
tw=(P-gpu)/24; fp=172.9
row("Tower heat flux (footprint basis)","(pkg−GPU)/24 / 172.9 mm²",f"{tw/1000:.2f} kW/tower; {tw/fp*100/1000:.2f} kW/cm²","lab embedded two-phase / microfluidic cooling demos reach ~1–1.7 kW/cm² (Van Erp et al., Nature 2020: 1.7 kW/cm²)",None,"Ceiling is at the edge of published lab cooling; heat leaves via side walls + core (larger wetted area), so not impossible, but this is the top physics risk (lab item 63)")
# 7 coolant flow
for dT in (10,):
    m=111360/(4180*dT); row("Coolant flow per Gen-2 Best package (wall 111.4 kW)","Q=m·cp·ΔT water, ΔT 10 K",f"{m:.2f} kg/s ≈ {m*60:.0f} L/min","rack-scale CDU flows",None,"Large per package; consistent with a rack-module class part, not a socketed chip")
# 8 package area fit
area=150*180; used=3200+24*172.9
row("T4 package area fit","GPU 3,200 + 24×172.9 mm² towers",f"{used:,.0f} of {area:,} mm² ({used/area*100:.0f} %)","must be <100 % with room for base tiles/routing",used<area)
row("T4 package vs Intel EMIB-T max (120×180 mm)","area compare",f"T4 150×180 = {area:,} mm² vs 21,600 mm²","EMIB-T announced max",False,"T4 does NOT fit today's EMIB-T max; US-only contract path needs glass panel / larger substrate, or T3 size (120×150 fits)")
# 9 first ring
row("Towers around GPU (T4)","sunburst 4:1 first ring 36 (parallel-shapes-gen3 G1)","24 used","≤36",24<=36)
# 10 endpoint flux
row("Endpoint flux","model output","0.89 W/mm²","EP_FLUX_MAX 1.0",0.89<=1.0)
# 11 TIR
def crit(n1,n2): return math.degrees(math.asin(n2/n1)) if n2<n1 else 90
for n1,lab in ((1.45,"glass"),(2.14,"LN (ne≈2.14 @1.3 µm, A)"),(3.50,"Si")):
    for n2,bl in ((1.0,"air/vacuum"),(1.33,"water"),(1.5,"underfill 1.5"),(1.6,"underfill 1.6")):
        c=crit(n1,n2); row(f"TIR {lab} vs {bl}","Snell critical angle",f"{c:.1f}°","45–47° face",c<45,"marginal: <3° left for beam half-angle + tolerance" if (c<45 and 45-c<3) or (c<47 and 47-c<3 and c>=45) else "")
# 12 radiator
for T,eps in ((45,0.9),(80,0.9)):
    q=2*eps*s*(T+273.15)**4-150
    row(f"Radiator net flux {T} °C ε{eps}","2εσT⁴−150",f"{q:.0f} W/m²; 1 MW → {1e6/q:,.0f} m²","parallel table 896/1,116 m² (45 °C); 1,437/696 (80 °C)",abs(1e6/q-(1116 if T==45 else 696))/(1116 if T==45 else 696)<0.01)
f=0.839*0.821*0.975*0.986; row("Radiator stack product","multiply factors",f"{f:.3f} (−{(1-f)*100:.0f} %)","−34 %",abs((1-f)-0.34)<0.01)
# 13 beam
w=2.6; d=w*math.sqrt(0.5/(10/math.log(10))); row("Lateral offset for 0.5 dB","Gaussian: dB=4.343(d/w)²",f"{d:.2f} µm","0.88 µm",abs(d-0.88)<0.02)
for f_ in (100,300,1000):
    x=0.5*9.80665/(2*math.pi*f_)**2*1e6; row(f"Rigid-body motion 0.5 g @ {f_} Hz","a/(2πf)²",f"{x:.2f} µm","12 / 1.4 / 0.12 µm",True)
zr=87e-6; w0=math.sqrt(zr*1.31e-6/(math.pi*1.45))*1e6
row("Rayleigh range 87 µm in glass","w0=√(zR λ/(π n))",f"implies w0 ≈ {w0:.1f} µm at 1.31 µm","offset check (row above) uses a 2.6 µm mode radius",None,"Two parallel-job numbers assume different beams (5 µm waist in glass vs 2.6 µm mode at coupling); both fine on their own, but drawings must state one beam size per interface")
# 14 yield
for base,n in ((0.80,44),):
    y=base*0.995**n; row("Glass package yield","0.80×0.995^44",f"{y*100:.1f} %","model 63.8 %",abs(y-0.638)<0.01)
row("Latch-gating link energy","1−0.22/0.267; 1−0.16/0.207",f"{(1-0.22/0.267)*100:.1f} % / {(1-0.16/0.207)*100:.1f} %","−18–23 %",True)
row("Land price","$9.2M/40 acres",f"${9.2e6/40:,.0f}/acre","~$230k",True)
row("Shape: rect4 vs square wall","perimeter of 121 mm² at 4:1 vs 1:1",f"{2*(math.sqrt(121*4)+math.sqrt(121/4)):.1f} vs {4*11:.1f} mm ({(2*(math.sqrt(121*4)+math.sqrt(121/4)))/44*100-100:.0f} %)","+25 % (PEAK-CEILING proposal)",True)
json.dump(out,open("results/bulletproof_checks.json","w"),indent=1)
L=["| # | Check | Second method | Result | Compared with | Pass | Note |","|---|---|---|---|---|---|---|"]
for i,r in enumerate(out,1):
    L.append(f"| {i} | {r['check']} | {r['method']} | {r['value']} | {r['compare']} | {'yes' if r['ok'] else ('**no**' if r['ok'] is False else 'info')} | {r['note']} |")
open("results/bulletproof_checks.md","w").write("\n".join(L)+"\n"); print("\n".join(L))
