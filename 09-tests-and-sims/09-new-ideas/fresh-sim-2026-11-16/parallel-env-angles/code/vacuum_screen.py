#!/usr/bin/env python3
"""Vacuum class screen (project, 16 Nov 2026 10:43 PM: ""). Closed-form physics with public
anchors; every assumption marked A. Uses the RNG-fixed ceiling-v4 rack study for the space/radiator part. Writes ../results/vacuum_screen.json"""
import os,json,math
H=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get("PRISM_WORK",os.path.join(H,"..","work-rngfix","prism-concept"))
sig=5.670e-8; out={}
# 1. evacuated light path / gaps: Fresnel loss per uncoated interface, flight time per mm
def fres(n1,n2): R=((n1-n2)/(n1+n2))**2; return round(100*R,2),round(-10*math.log10(1-R),3)
out["light_path"]=dict(interfaces={f"{a}->{b}":fres(na,nb) for a,na,b,nb in (("glass 1.45",1.45,"vacuum/air",1.0),("SiN 2.0",2.0,"vacuum/air",1.0),("Si 3.48",3.48,"vacuum/air",1.0),("glass",1.45,"index-matched fill 1.45",1.45))},
    ps_per_mm={"vacuum":round(1e-3/2.998e8*1e12,3),"air (n 1.0003)":round(1.0003e-3/2.998e8*1e12,3),"glass n 1.45":round(1.45e-3/2.998e8*1e12,2),"SiN group ~2.0 (A)":round(2.0e-3/2.998e8*1e12,2)},
    air_vs_vacuum_loss_dB_per_10mm="<1e-4 (A: dry air is transparent at 1.3-1.55 um over mm paths)",
    verdict="Vacuum and dry air give the same loss and almost the same speed (0.03 % slower in air). A vacuum gap adds a reflection at each uncoated face (0.15 dB glass, 0.5 dB SiN, 1.6 dB Si), so it only wins over a solid path if faces are AR-coated. Benefit: no fogging, dust or outgassing film on the prisms. Claim value: say 'free-space path of air, dry/inert gas or vacuum'.")
# 2. thermal break between GPU and towers: vacuum vs aerogel vs air, 1 mm gap, GPU 95 C, tower 70 C (A)
Th,Tc,d=368.15,343.15,1e-3; dT=Th-Tc
def rad(e): ee=1/(1/e+1/e-1); return ee*sig*(Th**4-Tc**4)
out["thermal_break"]=dict(gap_mm=1,dT_K=dT,W_per_m2={"air k 0.026":round(0.026*dT/d),"silica aerogel k 0.015 (A)":round(0.015*dT/d),"vacuum, low-e faces e 0.05":round(rad(0.05),1),"vacuum, bare faces e 0.9":round(rad(0.9),1)},
    side_area_example_m2=1e-4, W_through_1cm2_side={"air":round(0.026*dT/d*1e-4,3),"aerogel":round(0.015*dT/d*1e-4,3),"vacuum low-e":round(rad(0.05)*1e-4,5)},
    base_conduction_W_example=round(1.1*0.5e-3*30e-3*dT/2e-3,2),
    verdict="Vacuum is 60-100x better insulation than air or aerogel across the gap, but the gap carries only ~0.04-0.07 W per cm2 of facing wall even with air, and the design already cools GPU and towers on separate liquid paths (intercept die). Heat really crosses through the base and wiring (example 0.2 W through a glass-core strip), which a vacuum gap does not stop. Net: no TB/s gain in liquid builds; small value in air-cooled or space builds. Claim value: thermal break 'gas, aerogel or vacuum'.")
# 3. vacuum-sealed enclosure on the ground
out["sealed_enclosure_ground"]=dict(wall_leak_W_air=45,wall_load_kN_per_m2=101.3,
    verdict="Liquid-cooled trays do not need air, so a vacuum case costs no TB/s, but its walls must carry 101 kN per m2 (10 t per m2) of air pressure; vents (sec. 9) stop working. The useful effects (no condensation at a cold inlet, no dust, no oxidation) are also had with a dry nitrogen fill at 1 atm. Loses on cost and service; keep only as a space / harsh-site embodiment.")
# 4. vacuum microelectronics
out["vacuum_transistor"]=dict(fT_THz=(0.45,0.46),operating_V=(2,7),cmos_V=0.7,switch_energy_x_vs_cmos=[round((v/0.7)**2) for v in (2,7)],status="devices and on-chip passives; flip-flop circuit not yet shown (NASA Ames 2025)",
    verdict="Fast and radiation-immune, but 8-100x the switching energy at 2-7 V and no working logic yet. Loses for the latch and drivers today; a far-term rad-hard option for space latch control or laser drivers.")
# 5. heat pipes / vapor chambers (already evacuated)
sp=json.load(open(os.path.join(os.environ.get("OUTDIR",os.path.join(H,"..","results")),"ceramic","spreader_sim.json"))) if os.path.exists(os.path.join(os.environ.get("OUTDIR",os.path.join(H,"..","results")),"ceramic","spreader_sim.json")) else None
out["vapor_chamber"]=dict(peak_C={"Cu + indium (reference)":60.24,"vapour chamber + indium":63.27,"embedded channels":48.13},
    verdict="Heat pipes and vapour chambers are already sealed vacuum devices. At a 1 mm2, 3 W/mm2 hot spot under a 30k W/m2K cold plate the vapour chamber is 3 K worse than copper (sec. 16 spreader sim). Useful only for moving heat over distance: tray-to-radiator in space, or air-cooled workstations.")
# 6. space / orbital: radiative only. radiator flux two-sided, e 0.9, absorbed environment A 150 W/m2 per m2 of panel (Starcloud-type net ~633 W/m2 at 20 C)
def flux(Tc): return 2*0.9*sig*(Tc+273.15)**4-150
R=json.load(open(os.path.join(W,"ceiling-v4","results","rack_v4.json")))["steps"]
rows=[]
for k in ("Gen-2|ceiling","Gen-1|today"):
    for s in R[k]:
        Trad=15 if "30 C" in s["step"] else (30 if "45 C" in s["step"] else 25)   # A: radiator ~15 K below coolant inlet (30/40/45 C)
        q=flux(Trad); kW=s["P_wall_kW"]; area=kW*1e3/q
        rows.append(dict(case=k,step=s["step"][:60],pkg_TBs=s["P_pkg_TBs"],wall_kW=kW,T_radiator_C=Trad,W_per_m2=round(q),radiator_m2=round(area,1),TBs_per_m2=round(s["P_pkg_TBs"]/area,1)))
out["space"]=dict(rows=rows,anchors=["Starcloud white paper: ~633 W/m2 net at 20 C, ~1,580 m2 per MW","IEEE Spectrum: emissivity loss -> +40 % area after 5 years","NASA ISS main loop ~70 kW"],
    note="radiator temperature, absorbed 150 W/m2 and two-sided e 0.9 are assumptions (A). Vents irrelevant (vacuum); ceramics help (fatigue, hermetic); latch gating cuts average heat and so radiator area.")
json.dump(out,open(os.path.join(os.environ.get("OUTDIR",os.path.join(H,"..","results")),"vacuum_screen.json"),"w"),indent=1)
for r in rows: print(r)
print({k:v for k,v in out.items() if k!="space"})
