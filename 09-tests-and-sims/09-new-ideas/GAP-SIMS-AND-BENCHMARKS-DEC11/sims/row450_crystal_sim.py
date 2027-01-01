#!/usr/bin/env python3
"""Row 450 (air-gapped unit + prism parts + light gate, PUBLIC side only) and crystal hyperlink / crystal monitor feasibility.
Public physics only. The internals of the gate parts are NOT modelled. No claims. Tags: [PUBLISHED] [MODELED] [DERIVED] [ASSUMED]."""
import math, json
c=299792458.0; h=6.62607015e-34; kB=1.380649e-23
R={}
# ---------------- A. Sellmeier N-BK7 [PUBLISHED SCHOTT]
B=(1.03961212,0.231792344,1.01046945); C=(0.00600069867,0.0200179144,103.560653)
def n_bk7(lam_um):
    l2=lam_um**2
    return math.sqrt(1+sum(b*l2/(l2-cc) for b,cc in zip(B,C)))
R["n_BK7"]={f"{l}um":n_bk7(l) for l in (0.4,0.45,0.5,0.5876,0.65,0.7,1.0,1.55)}
def dev(n,A=60.0):
    Ar=math.radians(A); return math.degrees(2*math.asin(n*math.sin(Ar/2))-Ar)
prism={}
for A in (30.0,45.0,60.0):
    dB=dev(n_bk7(0.45),A); dG=dev(n_bk7(0.55),A); dR=dev(n_bk7(0.65),A)
    sep_BR=dB-dR
    prism[f"apex_{A:g}deg"]={"dev_450_deg":dB,"dev_550_deg":dG,"dev_650_deg":dR,"blue_minus_red_deg":sep_BR,
        "path_for_1mm_beam_separation_m_450_vs_650":1e-3/math.radians(sep_BR),"path_for_5mm_beam_m":5e-3/math.radians(sep_BR)}
R["prism_dispersion_BK7_minimum_deviation"]=prism
# critical angle: glass against air, water, gel
crit={}
nglass=n_bk7(0.5876)
for nm,nm2 in (("air",1.0),("water-like gel 1.33",1.33),("silicone gel 1.40 [PUBLISHED LS-3440]",1.40),("silicone gel 1.43 [PUBLISHED LS-3443]",1.43),("silicone 1.46 [PUBLISHED OC-431A]",1.46)):
    th=math.degrees(math.asin(nm2/nglass))
    crit[nm]={"critical_angle_deg":th,"right_angle_prism_45deg_hits_TIR":45.0>th}
R["critical_angle_BK7_to_X"]=crit
# ---------------- B. Passive light trapping (static glass body) : escape cone and 4n^2
trap={}
for nm,n in (("BK7",nglass),("gel 1.40",1.40),("gel 1.43",1.43)):
    thc=math.asin(1/n)
    f_esc=(1-math.cos(thc))/2          # isotropic interior light escaping one face per hit [DERIVED]
    for a in (0.02,0.05,0.20):
        chord=2*a/3.0                  # 4V/A for a cube of side a
        t_b=chord*n/c
        trap[f"{nm}|cube {a:g} m"]={"yablonovitch_4n2":4*n*n,"escape_fraction_per_face_hit_one_face":f_esc,"mean_bounces_to_escape_6faces_approx":1/(6*f_esc/6),
                                    "passive_hold_time_ns":t_b/f_esc*1e9}
R["passive_trap"]=trap
R["reciprocity_note"]="Linear, time-invariant, reciprocal media cannot isolate: a static prism or gel structure cannot make light enter and never leave (Jalas et al. 2013). Isolation needs magneto-optics, nonlinearity or time modulation; each has finite isolation."
# ---------------- C. Active gate: loop storage time, switch speed, leak after closing
lam=1570e-9; omega=2*math.pi*c/lam; E_ph=h*c/lam
act={}
for nm,Q in (("Si3N4 intrinsic Q 4.22e8 [PUBLISHED Puckett 2021]",4.22e8),("CaF2 whispering gallery Q 3e11 [PUBLISHED Savchenkov 2007]",3e11)):
    act[nm]={"tau_s":Q/omega}
for loss_dB_cm in (0.01,0.03,0.1,0.3,1.0):          # gel waveguide loss sweep [ASSUMED]
    ng=1.40
    alpha=loss_dB_cm*100/ (10/math.log(10))        # 1/m power
    Q=2*math.pi*ng/(lam*alpha)
    tau=Q/omega
    act[f"gel loop loss {loss_dB_cm} dB/cm"]={"Q":Q,"tau_ns":tau*1e9,"switch_needed_for_10_percent_tau_ps":tau*0.1*1e12,
                                           "published_switch_3ns_over_tau":3e-9/tau}
R["gate_storage"]=act
leak={}
for ER in (20,30,40,55,80,120):
    frac=10**(-ER/10)
    for Pin in (1e-3,):
        P=Pin*frac
        leak[f"ER={ER}dB"]={"fraction_of_stored_energy_leaving_via_port":frac,"leak_power_W_for_1mW_stored":P,"photons_per_s_at_1570nm":P/E_ph}
R["leak_through_closed_gate"]=leak
R["leak_refs"]={"Faraday isolator typical dB [PUBLISHED]":(30,40),"tandem isolator min dB [PUBLISHED]":55}
R["photon_energy_J_1570nm"]=E_ph
R["bits_stored_in_loop_at_100Gbps"]={nm:(v["tau_s"] if "tau_s" in v else v["tau_ns"]*1e-9)*100e9 for nm,v in act.items()}
# thermal side channel after absorption
R["thermal_channel"]={"BitWhisper_bits_per_hour_PUBLISHED":(1,8),"LED_it_GO_bit_per_s_PUBLISHED":4000,"note":"Absorbed light becomes heat and leaves as heat and infrared; closing the light path does not close thermal, acoustic or electrical paths."}
# ---------------- D. Crystal hyperlink throughput and thermal
cry={}
for pitch_um in (50.0,9.0,3.0):
    dens=(1000.0/pitch_um)**2
    for side_mm in (10.0,20.0):
        area=3*math.sqrt(3)/2*side_mm**2 if False else (3*math.sqrt(3)/2)*(side_mm**2)    # regular hexagon of side a [mm2]
        for rate in (2e9,):
            cry[f"pitch={pitch_um:g}um|hex side={side_mm:g}mm"]={"bonds_per_mm2":dens,"joint_area_mm2":area,"bonds":dens*area,"Tbps_joint_at_2Gbps_each":dens*area*rate/1e12,
               "HBM3E_stack_multiples":dens*area*rate/(9.2e9*1024)}
R["bridge_bandwidth_vertical"]=cry
R["tsmc_soic_max_interconnects_per_mm2_PUBLISHED_listing"]=1.2e6
# optical edge links (WDM) [ASSUMED]
edge={}
for pitch_um in (127.0,250.0):
    for lanes in (4,8,16):
        n=20.0e3/pitch_um
        edge[f"edge 20mm|wg pitch {pitch_um:g}um|{lanes} lambda x 100Gbps"]={"waveguides_per_edge":n,"Tbps_per_edge":n*lanes*100e9/1e12,"Tbps_six_edges":6*n*lanes*100e9/1e12}
R["optical_edge_bandwidth"]=edge
# series coolant check and tall stack
dT={}
for nu_,P,mdot in ((60,100.0,0.05),(30,100.0,0.05),(60,100.0,0.2),(60,500.0,0.5)):
    dT[f"{nu_} units x {P:g} W, mdot {mdot} kg/s"]={"last_inlet_rise_K":(nu_-1)*P/(mdot*4182.0)}
R["series_coolant_rise_K"]=dT
# display data rates [DERIVED] and panel thermal
disp={}
for (w,hh,hz,bits,lab) in ((3840,2160,60,30,"4K60 10-bit"),(3840,2160,240,30,"4K240 10-bit"),(7680,4320,60,30,"8K60 10-bit")):
    disp[lab]={"Gbps":w*hh*hz*bits/1e9}
disp["DP2.1 UHBR20 payload Gbps [PUBLISHED]"]=77.37
R["display_data_rate"]=disp
pan={}
for h_ in (5.0,8.0,25.0):          # natural convection 5-8, forced air ~25 [ASSUMED]
    for A in (0.2,):
        for dTp in (15.0,25.0,40.0):
            pan[f"h={h_}|dT={dTp}K"]={"W_shed_0.2m2":h_*A*dTp}
for P in (100.0,700.0,1200.0):
    pan[f"dT_needed_for_{P:g}W_natural_h6.5"]=P/(6.5*0.2)
R["panel_back_thermal"]=pan
R["filter_vs_prism_backlight"]={"absorbing_ideal_pass":1/3.0,"prism_split_eff_0.5_gain":0.5*3,"0.7":0.7*3,"0.9":0.9*3}
# power by light to units [DERIVED]
pl={}
eta_best=0.689      # Fraunhofer ISE 68.9 % at 858 nm, 11.4 W/cm2 [PUBLISHED]; efficiency at low irradiance is lower
for Pel in (100.0,500.0):
    for faces,catch in ((20,0.71862),):
        Popt=Pel*faces/eta_best/catch
        r=0.3
        pl[f"{faces} units x {Pel:g} W electric"]={"source_optical_W_if_68.9pct_all_the_time":Popt,"flux_W_cm2_at_0.3m":Popt/(4*math.pi*r*r)/1e4,
                 "flux_vs_record_test_11.4W_cm2":Popt/(4*math.pi*r*r)/1e4/11.4}
pl["face_area_hex_side_10mm_cm2"]=(3*math.sqrt(3)/2)*(10.0**2)/100
pl["electric_W_from_one_10mm_hex_face_at_record_11.4Wcm2_and_68.9pct"]=11.4*pl["face_area_hex_side_10mm_cm2"]*eta_best
R["power_by_light"]=pl
R["published_compute_density_refs"]={"NVL72_rack_kW_PUBLISHED":120.0,"per_GPU_slot_kW_DERIVED":120.0/72,"CS3_system_kW_PUBLISHED":23.0}
json.dump(R,open("/workspace/legal/09-new-ideas/GAP-SIMS-AND-BENCHMARKS-DEC11/results/row450_crystal_results.json","w"),indent=1,default=float)
print("done")
