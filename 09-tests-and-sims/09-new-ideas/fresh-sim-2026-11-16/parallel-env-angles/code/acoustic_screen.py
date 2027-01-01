#!/usr/bin/env python3
"""Acoustic / vibration / frequency class screen (project, 16 Nov 2026 10:40 PM): 'Would sound or frequency or vibrations ... work better
than anything in any capacity?'  Part 1 (simulated): piezo valves as the fast package actuator in the vented enclosure, rerun of the
vent model (vent_sim.py, same seed/workloads) with the package valve time constant 0.2 s (design, A) -> 0.05 s and 0.005 s (piezo, A from
public 0.7 ms microvalve / <10 ms piezo valves). Part 2 (closed-form screens with public anchors; every assumption marked A).
Writes ../results/acoustic_screen.json"""
import os,json,math,copy
H=os.path.dirname(os.path.abspath(__file__)); VS=os.path.join(H,"vent_sim.py")
g={"__file__":VS,"__name__":"vs"}; exec(compile(open(VS).read().split('\nif __name__=="__main__":')[0],VS,"exec"),g)
A=g["A"]; SYS=g["SYS"]; WORK=g["WORK"]; out={"part1_piezo_valve":{},"part2":{}}
from multiprocessing import Pool
def job(a):
    s,w,valved,tau=a; A["tau_valve"]["package"]=tau; return a,g["solve"]((s,w,valved,"predictive",0.0))[1]
if __name__=="__main__":
    jobs=[]
    for s,sd in SYS.items():
        if sd["cool"]!="liquid": continue
        for w in WORK:
            jobs.append((s,w,(),0.2))
            for tau in (0.2,0.05,0.005): jobs.append((s,w,("package",),tau))
    with Pool(4) as P: R=dict(P.map(job,jobs))
    for s,sd in SYS.items():
        if sd["cool"]!="liquid": continue
        for w in WORK:
            cur=R[(s,w,(),0.2)]
            for tau in (0.2,0.05,0.005):
                r=R[(s,w,("package",),tau)]; margin=max(A["margin_floor"],A["margin_current"]*r["guard"]/cur["guard"])
                pump=sd["share"]*r["pump_rel"]/cur["pump_rel"]; act=sd["pkgs_rack"]*A["actuator_W"]/(sd["rack_kW"]*1000)
                d_cool=100*(pump+act-sd["share"]); d_tot=d_cool/(1+sd["share"])
                out["part1_piezo_valve"][f"{s}|{w}|tau_pkg_valve={tau}s"]=dict(guard_K=round(r["guard"],2),margin=round(margin,3),
                    d_total_power_pct=round(d_tot,3),T_mean_C=round(40+r["T_mean"],1),perf_headroom_pct=round(100*((1-margin)/(1-A["margin_current"])-1),2))
                print(s,w,tau,out["part1_piezo_valve"][f"{s}|{w}|tau_pkg_valve={tau}s"],flush=True)
    P2=out["part2"]
    # ---- cooling: synthetic jets / piezo fans / acoustic streaming (air), vs design liquid microchannels
    dT=45.0                                   # model DT budget (K), vent_sim / ceiling-v4
    h_air=(72,650)                            # W/m2K public: 69 mW MEMS jet 72; impinging jet 650 (UMN); 576 fin tip (IMECE 2011)
    h_liq=(30e3,100e3)                        # W/m2K: design microchannel range used in spreader_sim (A, same as §16 spreader screen)
    flux_need={"GPU average 0.75 W/mm2":75.0,"endpoint cap 1 W/mm2":100.0,"hot spot 3 W/mm2":300.0}   # W/cm2
    P2["synthetic_jet_cooling"]=dict(max_flux_W_cm2=[round(h*dT/1e4,2) for h in h_air],design_liquid_max_flux_W_cm2=[round(h*dT/1e4) for h in h_liq],
        shortfall_vs_GPU_avg=[round(75.0/(h*dT/1e4)) for h in h_air],fin_area_m2_for_83kW_pkg=[round(83150/(h*dT),1) for h in h_air[::-1]],
        air_workstation_boost=dict(h_gain=(0.093,0.217),conv_share=A["split"]["conv"],margin_gain_pct_of_budget=[round(100*A["split"]["conv"]*(1-(1+x)**-A["conv_exp"]),1) for x in (0.093,0.217)],
            power_W=1.6,note="UMN 20-jet array: +9.3-21.7 % channel h at 1.6 W (public). Applied to the T2 air workstation convective share (A 0.3)"))
    # ---- piezo pumps: flow needed vs available
    q_need=83150/(4180*10)                    # kg/s at 10 K coolant rise (A) for the Gen-2 Best package
    P2["piezo_pump"]=dict(flow_need_L_min=round(q_need*60,1),piezo_micropump_L_min=(0.01,1.0),shortfall_x=(round(q_need*60/1.0),round(q_need*60/0.01)),
        note="piezo micropumps: tens of mL/min to ~1 L/min class (A); design needs ~119 L/min per Gen-2 Best package")
    # ---- ultrasonic boiling enhancement (two-phase variant only)
    P2["ultrasonic_boiling"]=dict(CHF_plain_W_cm2=(110,183),CHF_textured_W_cm2=(351,460),CHF_gain_pct=(31,106),hotspot_need_W_cm2=300,
        verdict="Design is single-phase microfluidic (embedded channels already hold a 3 W/mm2 hot spot at 48 C in spreader_sim). Acoustics only matter for a two-phase / immersion variant, where textured+acoustic (460 W/cm2) covers the 300 W/cm2 hot spot and plain+acoustic (183) does not.",
        sources=["Georgia Tech IJHMT 2017 (plain 183 W/cm2 +66 %, textured 460 +31 %)","IJHMT 2026 ethanol 45->72 W/cm2 (+60 %)","VIBE water 107->191 W/cm2 (+78 %), 50/50 glycol 235->485 (+106 %)"])
    # ---- acousto-optic modulator as data modulator / switch / filter
    rows=[]
    for mat,v in (("TeO2",4200.0),("GaP",6320.0),("fused silica",5900.0)):
        for D in (100e-6,30e-6,10e-6):
            Tr=0.66*D/v; bw=0.35/Tr; rate=2*bw/1e9            # NRZ ~ 2 x analogue 3 dB bandwidth (optimistic, A)
            rows.append(dict(material=mat,beam_um=round(D*1e6),rise_ns=round(Tr*1e9,2),bw_MHz=round(bw/1e6),max_Gbps_NRZ=round(rate,2)))
    best=max(r["max_Gbps_NRZ"] for r in rows)
    P2["acousto_optic"]=dict(rows=rows,best_Gbps=best,design_lane_Gbps=(25,32),shortfall_x=(round(25/best),round(32/best)),
        energy_pJ_b=[round(Pw/(best*1e9)*1e12) for Pw in (0.5,1.0)],design_link_pJ_b=(0.16,0.38),
        anchors=["Tr=0.66 D/v (Photoniques 2023; AA Opto)","G&H AOMO 3200-121: 60 um -> 14 ns, 52 MHz","drive power often <1 W (laser course table)"])
    # ---- acoustic (Brillouin) light storage vs HoldGate latch
    P2["brillouin_storage"]=dict(storage_ns=(3.5,15,40),readout_eff=(0.15,0.32),latch_hold="until changed (no refresh)",
        verdict="Stores light for ns only and loses 68-85 % on read-out; HoldGate holds until change. Loses as a latch; possible only as a short optical delay / deskew buffer (A).")
    # ---- MEMS / acoustic resonators for clock or latch
    UI=1/32e9; jit=7e-15
    P2["mems_resonator"]=dict(clock_jitter_fs=(7,150),UI_ps=round(UI*1e12,2),jitter_fraction_of_UI_pct=round(100*jit/UI,3),
        mechanical_latch_switch_us=(1,100),latch_needed_ps=round(UI*1e12,2),slower_x=(round(1e-6/UI),round(1e-4/UI)),
        verdict="MEMS reference clock: as good as quartz (7 fs typ. SiT9371) - an equal alternate, no gain. MEMS/acoustic bistable latch: 10^4-10^6x too slow for the data latch; usable only for set-and-forget states (lane map, fuse-bin, safe-state) with zero hold power (A).")
    # ---- SAW / BAW signal paths
    P2["saw_baw"]=dict(acoustic_velocity_km_s=(3,11),delay_per_mm_ns=(round(1e-3/11e3*1e9),round(1e-3/3e3*1e9)),filter_bw_MHz=(50,1000),
        verdict="Bandwidth tens of MHz to ~1 GHz per path vs 25-32 Gb/s lanes; 90-330 ns per mm delay. Loses as a data path or deskew; fine only in RF/management radios (no claim value).")
    # ---- vibration energy harvesting
    tray_kW=126.5
    P2["vibration_harvest"]=dict(uW_cm3=(50,1450),harvester_cm3_per_tray=10,mW_per_tray=(0.5,14.5),fraction_of_tray=[f"{x/1e3/(tray_kW*1e3):.1e}" for x in (0.5,14.5)],
        verdict="10^-8 to 10^-7 of tray power. Useless for energy; can run battery-free wireless sensors on pumps/valves.")
    # ---- vibration / acoustic health monitoring
    vf={k:v for k,v in (("Gen-2 Best T4: 7 package valves",7),("Gen-2 Value T4: 46 package valves",46))}
    P2["vibration_health"]=dict(valve_failures_per_rack_yr={k:[round(n*8760/m,3) for m in (1_000_000,200_000)] for k,n in vf.items()},
        sensor_cost_usd=(5,30),verdict="Cheap and useful as a reliability add-on: the latch activity signal tells the controller what each pump/valve SHOULD be doing next, so a vibration/acoustic signature that disagrees flags a stuck valve, cavitation or bearing wear early. No TB/s gain; claim value as a dependent claim.")
    json.dump(out,open(os.path.join(os.environ.get("OUTDIR",os.path.join(H,"..","results")),"acoustic_screen.json"),"w"),indent=1); print(json.dumps(out["part2"],indent=0)[:3000])
