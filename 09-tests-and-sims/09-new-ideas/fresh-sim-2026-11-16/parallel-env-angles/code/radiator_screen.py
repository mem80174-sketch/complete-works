#!/usr/bin/env python3
"""Radiator design screen (project, 16 Nov 2026 10:44 PM: "").
Stefan-Boltzmann radiator sizing for space and for a sealed vacuum case on Earth, plus the levers: latch-signal-predicted heat routing into a
thermal store (size radiator for MEAN heat, not peak), signal-switched variable emissivity / deployable panels, hotter radiator via hot-tolerant
towers or a heat pump, shapes and coatings. Activity traces = the vent sim's (same seed). Every assumption marked A. Writes ../results/radiator_screen.json"""
import os,json,math
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get("PRISM_WORK",os.path.join(H,"..","work-rngfix","prism-concept"))
sig=5.670e-8; out={}
ENV=150.0      # A: absorbed sun/Earth IR per m2 of panel, edge-on LEO panel (Starcloud-type net ~633 W/m2 at 20 C two-sided)
def q2(Tc,e=0.9,env=ENV,sides=2): return sides*e*sig*(Tc+273.15)**4-env
# 1. flux vs radiator temperature and emissivity
out["flux_W_m2"]={f"{T} C, e {e}":round(q2(T,e)) for T in (15,25,45,60,80,100) for e in (0.8,0.9,0.95)}
# 2. loads (RNG-fixed rack study + gpu tiers): wall kW
R=json.load(open(os.path.join(W,"ceiling-v4","results","rack_v4.json")))["steps"]
loads={"Gen-2 ceiling package, S3 gated (72.6 kW wall)":[s for s in R["Gen-2|ceiling"] if s["step"].startswith("S3")][0]["P_wall_kW"],
       "Gen-2 Value T4 package (12 kW cap)":12.0,"Gen-1 T2 workstation package (2 kW cap)":2.0,"1 MW rack":1000.0}
out["area_m2"]={k:{f"radiator {T} C":round(kW*1e3/q2(T),1) for T in (25,45,60,80)} for k,kW in loads.items}
# 3. the lever A: size for mean heat with a latch-predicted thermal store (vent-sim activity traces, idle 0.35)
VS=os.path.join(H,"vent_sim.py"); g={"__file__":VS,"__name__":"vs"}; exec(compile(open(VS).read.split('\nif __name__=="__main__":')[0],VS,"exec"),g)
A=g["A"]; rng=np.random.default_rng(A["seed"]); store={}
sysd=g["SYS"]["Gen-2 Best T4 (liquid, 7 pkgs/rack)"]
for wname,wv in g["WORK"].items:
    act=g["trace"](sysd,wv,np.random.default_rng(A["seed"])); p=A["idle"]+(1-A["idle"])*act; P=p.mean(axis=0)   # rack-average power, 1 = full
    mean=float(P.mean); dt=A["dt"]; e=np.cumsum((P-mean)*dt); buf_s=float(e.max-e.min)                 # full-power-seconds of storage
    store[wname]=dict(mean_of_peak=round(mean,3),radiator_cut_pct=round(100*(1-mean/P.max),1),peak_of_full=round(float(P.max),3),
        store_MJ_per_MW_rack=round(buf_s*1.0,1),pcm_kg_per_MW_rack=round(buf_s*1e6/200e3,0))   # A: paraffin-class PCM 200 kJ/kg
out["predicted_store"]=dict(by_workload=store,note="Radiator sized for mean instead of peak; the latch activity signal pre-charges / pre-drains the store ahead of each burst. Store sized over a 600 s trace (A). Long idle-to-full swings longer than the trace need more store.")
# 4. the lever B: signal-switched variable emissivity (hold loop temperature at low load, no heater)
idle=A["idle"]; out["variable_emissivity"]=dict(turndown_needed=round(1/idle,2),eps_range_needed=(round(0.9*idle,2),0.9),
    public_ranges={"electrochromic EclipseVED (LWIR band)":"delta e ~0.8 in 7-12 um","ESA/CNES ECH / VO2":"delta e 0.3 / 0.4","VO2 tiles":"0.38-0.76"},
    verdict=f"Idle is {idle:.0%} of full heat, so a fixed panel sized for full load over-cools at idle by {1/idle:.1f}x. A {0.9*idle:.2f}-0.9 emissivity range (delta ~0.6) holds the loop temperature with no heater; electrochromic devices reach delta 0.3-0.8, so 1-2 stages or a louvre/deployable section is needed. Switching AHEAD of load from the latch signal avoids a cold-coolant overshoot at the start of a burst.")
# 5. the lever C: hotter radiator. Allowed by hot-tolerant towers (DRAM 85 C limit today) or a heat pump (A: 50 % of Carnot, power also radiated)
hp=[]
for Tr in (25,45,60,80,100):
    Tl=25.0; cop=0.5*(Tr+273.15)/max(Tr-Tl,1e-9) if Tr>Tl else None
    Ptot=1.0+(1.0/cop if cop else 0.0); hp.append(dict(T_rad_C=Tr,COP=(round(cop,2) if cop else None),extra_power_pct=round(100*(Ptot-1),1),m2_per_MW=round(Ptot*1e6/q2(Tr))))
out["hotter_radiator"]=dict(heat_pump=hp,no_pump_if_towers_run_hotter={f"{T} C":round(1e6/q2(T)) for T in (25,45,60,80)},
    verdict="A heat pump shrinks the radiator (1,523 -> 767 m2 per MW at 100 C) but adds 13-40 % power that the solar array must make; at A 2.45 m2 of array per kW (1,361 W/m2 x 30 %) the radiator+extra-array total is never smaller than the plain 25 C radiator (e.g. 60 C: 1.09 + 0.51 = 1.60 vs 1.52 m2 per kW). Running the loop hotter WITHOUT a pump is the big lever: 25 -> 60 C radiator cuts area ~40 %, 25 -> 80 C ~55 %. That needs the memory towers to tolerate ~95-105 C instead of 85 C.")
# 6. shapes and coatings
out["shapes_coatings"]=dict(two_sided_flat_fin="best per projected area and mass; a fin sees only space",
    V_groove_or_honeycomb="raises effective e of a LOW-e surface (cavity effect) but never above a black flat panel of the same projected area; useful only on bare metal",
    body_mounted_cylinder_or_box="views itself and the Earth; ~30-50 % less flux per m2 than a free fin (A)",
    coatings={"white ceramic (Z-93 type, A)":"e ~0.9, solar absorptance ~0.15-0.2","OSR / silvered quartz":"e ~0.8, absorptance ~0.08","SiC / AlN ceramic panel":"e ~0.85-0.9 (A), rigid, atomic-oxygen and UV tolerant"},
    end_of_life="IEEE Spectrum: ~+40 % area after 5 years from emissivity loss; a stable ceramic surface cuts that margin (A: to ~10-15 %)")
# 7. sealed vacuum case on Earth (radiation only from case to room)
qE=0.9*sig*((60+273.15)**4-(25+273.15)**4)
out["earth_vacuum_case"]=dict(W_m2_case_60C_room_25C=round(qE),m2_for_126kW_tray=round(126.5e3/qE),m2_for_2kW_workstation=round(2e3/qE,1),
    verdict="Radiation alone from a 60 C case sheds ~225 W/m2: a 126.5 kW tray would need ~560 m2. An evacuated case on Earth must still pipe liquid through the wall to a normal cooler; radiators only fit space.")
json.dump(out,open(os.path.join(os.environ.get("OUTDIR",os.path.join(H,"..","results")),"radiator_screen.json"),"w"),indent=1)
print(json.dumps({k:out[k] for k in ("area_m2","predicted_store","hotter_radiator","earth_vacuum_case")},indent=0)[:3500])
