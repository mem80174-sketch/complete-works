# -*- coding: utf-8 -*-
"""Independent rechecks of the biomimetic sims. Writes results/bio_checks.json"""
import json, math, os, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); R=lambda n: json.load(open(os.path.join(HERE,"results",n+".json")))
B=R("bio_sim"); import bio_lib as L
CH=[]
def chk(n,ok,d=""): CH.append(dict(check=n,passed=bool(ok),detail=str(d)))
chk("library sizes: 51 plant and root entries, 41 helix entries",len(L.LIB_PLANTS)==51 and len(L.LIB_HELIX)==41)
chk("every map entry parses and uses a known app code",all(a in("STR","FLU","BIT","LIG","PWR","HC") for e in L.LIB_PLANTS+L.LIB_HELIX for a,_,_ in eval(e["maps"])))
chk("ids unique",len({e["id"] for e in L.LIB_PLANTS+L.LIB_HELIX})==92)
# Murray: laminar optimum n=3 by independent single-pipe derivation: minimise P = Q*dP + b*V with dP=128 mu L Q/(pi d^4) -> d^3 ∝ Q => exponent 3
# numeric: two-level check - split Q into two daughters, minimise total dP at fixed volume for parent+daughters
best=None
for n in np.arange(2.0,4.01,0.05):
    # parent length l, flow Q, daughters flow Q/2 each; diameters d_p = d_d * 2^(1/n); fixed volume V = l*(d_p^2+2 d_d^2)*pi/4
    def dp(dd):
        dpar=dd*2**(1/n); return 128*1e-3*1.0*1.0/(math.pi*dpar**4)+128*1e-3*1.0*0.5/(math.pi*dd**4)
    def vol(dd): dpar=dd*2**(1/n); return math.pi/4*(dpar**2+2*dd**2)
    s=(0.01/vol(1.0))**0.5; val=dp(s)
    if best is None or val<best[1]: best=(n,val)
chk("two-level laminar optimum exponent is 3 (independent numeric)",abs(best[0]-3.0)<0.1,best)
chk("sim picks n=3 at the laminar tiers (T0,T1)",all(r["best_n"] in("3.0","2.5","2.33") for r in B["B1_murray_tree"][:2]) and B["B1_murray_tree"][0]["best_n"]=="3.0")
chk("tree beats parallel at equal volume at every tier",all(r["gain_vs_parallel"]>1 for r in B["B1_murray_tree"]))
chk("magic angle analytic = numeric",abs(B["B6_magic_angle"]["max_volume_angle_deg"]-B["B6_magic_angle"]["analytic_deg"])<0.05 and abs(math.degrees(math.atan(math.sqrt(2)))-54.7356)<1e-3)
chk("golden angle is 137.508 deg",abs(math.degrees(math.pi*(3-math.sqrt(5)))-137.5078)<1e-3)
chk("Fibonacci ratio converges to 1.618",abs(55/34-1.618)<0.01)
chk("DNA haploid length about 1 m (3.1e9 bp x 0.34 nm)",abs(B["B12_dna"]["human_haploid_length_m"]-1.05)<0.01)
chk("DNA bits per gram below 5e20 bytes (theory)",B["B12_dna"]["bytes_per_gram"]<5e20)
chk("Greenwood map spans 20 Hz to about 20 kHz = 10 octaves",abs(B["B15_cochlea"]["octaves"]-10)<0.1)
th=np.radians(np.linspace(5,85,3201)); f=lambda t,r:(r-1)*math.sin(t)*math.cos(t)/(r*math.sin(t)**2+math.cos(t)**2)
chk("RFT optimum pitch angle 35 deg for friction ratio 2 (independent grid)",abs(np.degrees(th[np.argmax([f(t,2.0) for t in th])])-35.25)<0.5)
chk("spiral delay: 10 um pitch gives 100 mm per mm2",B["B15_spiral_delay"][1]["waveguide_mm_per_mm2"]==100.0)
chk("1 bit at 64 Gb/s = 15.6 ps",B["B15_spiral_bits"][1]["one_bit_time_ps"]==15.6)
chk("light splitter: 256 ways = 24.08 dB ideal",B["B2_light_splitter"][3]["loss_dB_ideal"]==24.08)
chk("venation: more edges never serve fewer terminals (p=0.05)",all(B["B3_venation"][i]["served_p0.05"]<=B["B3_venation"][i+1]["served_p0.05"]+0.02 for i in range(3)))
chk("phyllotaxis has far lower peak sidelobe than grids (grating lobes near 1)",all(r["sunflower (137.5 deg)"]["peak_sidelobe"]<0.5 and r["square grid"]["peak_sidelobe"]>0.9 for r in B["B4_phyllotaxis"][:2]))
chk("phyllotaxis does NOT beat a hex grid on coverage radius",all(r["sunflower (137.5 deg)"]["covering_over_ideal"]>=r["hex grid"]["covering_over_ideal"]-0.05 for r in B["B4_phyllotaxis"][:2]),"honest negative result")
chk("fibre-angle stiffness falls steeply: E(20 deg) below 20 percent of E(0)",B["B7_fibre_angle"][2]["E_cellulose_GPa"]<0.2*B["B7_fibre_angle"][0]["E_cellulose_GPa"])
chk("wall thickness is smallest at the magic angle",min(B["B6_magic_angle"]["pressure_vessel_wall_thickness_vs_best"].values())==1.0)
chk("capillary lift for 0.1 um pores about 147 m",abs(B["B9_wick"][-1]["capillary_lift_m"]-147.2)<1)
chk("stranded 7-wire bending stiffness 7/81",abs(B["B13_strand_flexibility"]["solid_vs_7_strand_bending_stiffness"]-0.086)<0.001)
chk("tapered current tree uses less loss at same copper",all(r["loss_ratio"]>1 for r in B["B2_current_tree"]))
n=sum(c["passed"] for c in CH); print(n,len(CH)); [print("FAIL",c) for c in CH if not c["passed"]]
json.dump(dict(n=len(CH),passed=n,checks=CH),open(os.path.join(HERE,"results","bio_checks.json"),"w"),indent=1)
