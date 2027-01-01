#!/usr/bin/env python3
"""Builds STATIC-DAMPENER-ACDC-ROD-REPORT.md from results/sim_static_acdc_rod.json. Deterministic."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
d = json.load(open(os.path.join(ROOT, "results", "sim_static_acdc_rod.json")))

def g(x):
    if isinstance(x, bool):
        return "yes" if x else "no"
    if x is None:
        return "-"
    if isinstance(x, float):
        return "%.6g" % x
    return str(x)

L = []
A = L.append
A("# Static Dampener, AC/DC Collector Rod, and 064 Hull Textures (public sweep)")
A("")
A("Run: Fri Dec 11, 2026, evening PT (America/Los_Angeles). . Public-safe paper model only. Nothing was built, bench-tested, filed, sent or posted. No claim work and no claim text.")
A("")
A("Every number below is a paper model with picked inputs and needs bench verification. Tags: [PUBLISHED] outside source or standard formula, [DERIVED] closed-form physics, [MODELED] this sim, [ASSUMED] input picked here. Figures are shown to 6 significant digits; results/sim_static_acdc_rod.json holds the full double-precision values. Sim: sims/sim_static_acdc_rod.py. Re-run with sims/run_all.sh.")
A("")
A("the ideas tested (Dec 11, 2026):")
A("1. Static dampener, or better an AC/DC collector and/or a rod to catch charge, which could be used for something ().")
A("2.  bowls in the hexagons for the 064 hulls ().")
A("3. Hull texture  ().")
A("")
i64 = d["inputs_064"]
A("064 inputs carried from the earlier ballast run: gauge head at 100 m " + g(i64["gauge_head_Pa"]) + " Pa [DERIVED], nozzle jet " + g(i64["jet_velocity_m_s"]) + " m/s [DERIVED], nozzle diameter " + g(i64["nozzle_d_m"]) + " m [ASSUMED]. Collector channel length " + g(i64["channel_length_m"]) + " m [ASSUMED].")
A("")

# ---------------- Section 1 ----------------
A("## 1. Static dampener / charge collector rod in flow (064 seawater, 040 freshwater, 039/042 air)")
A("")
A("### 1.1 Streaming potential, Helmholtz-Smoluchowski: dV/dP = eps zeta / (mu kappa) [DERIVED formula]")
A("")
A("| Medium | kappa, S/m | zeta, V | dP, Pa | dV/dP, mV/bar | Open-circuit V_oc, V | Short-circuit I_sc, A | Channel R, ohm | Matched power, W | Charge relaxation eps/kappa, s | SNR vs 1 uV, dB |")
A("|---|---|---|---|---|---|---|---|---|---|---|")
S = d["streaming"]
for k in ("064 seawater", "040 freshwater 0.01 S/m", "040 freshwater 0.05 S/m"):
    r = S[k]
    A("| " + k + " | " + " | ".join(g(r[x]) for x in ("kappa_S_per_m", "zeta_V", "dP_Pa", "hs_coeff_mV_per_bar", "V_oc_V", "I_sc_A", "R_channel_ohm", "P_matched_W", "charge_relaxation_tau_s", "SNR_vs_1uV_dB")) + " |")
st = S["064 seawater per staged tooth (12 teeth)"]
A("")
A("- 064 seawater across the full " + g(i64["gauge_head_Pa"]) + " Pa head: V_oc " + g(S["064 seawater"]["V_oc_V"]) + " V [MODELED], that is " + g(abs(S["064 seawater"]["V_oc_V"]) * 1e3) + " mV. Across one tooth of the 12-tooth staggered letdown (" + g(st["dP_Pa"]) + " Pa) it is " + g(st["V_oc_V"]) + " V [MODELED].")
A("- Honest seawater check: the charge relaxation time in seawater is " + g(S["064 seawater"]["charge_relaxation_tau_s"]) + " s [DERIVED], so free charge on a surface bleeds almost instantly; the steady streaming voltage survives only as the balance of streaming current against conduction, and it is small because kappa is large. Matched streaming power in seawater is " + g(S["064 seawater"]["P_matched_W"]) + " W [MODELED] (tens of nW). In freshwater at the low laminar drop of " + g(S["040 freshwater 0.01 S/m"]["dP_Pa"]) + " Pa the voltage is " + g(S["040 freshwater 0.01 S/m"]["V_oc_V"]) + " V to " + g(S["040 freshwater 0.05 S/m"]["V_oc_V"]) + " V and power is " + g(S["040 freshwater 0.01 S/m"]["P_matched_W"]) + " W to " + g(S["040 freshwater 0.05 S/m"]["P_matched_W"]) + " W [MODELED].")
A("- Electrode caveat: Ag/AgCl or metal electrodes in seawater carry offset potentials and drift of order mV [ASSUMED], the same size as the " + g(abs(S["064 seawater"]["V_oc_V"]) * 1e3) + " mV seawater streaming signal, so streaming potential is a weak flow sensor in seawater. It is a better pressure-drop sensor in low-conductivity water, where the coefficient is " + g(S["040 freshwater 0.01 S/m"]["hs_coeff_mV_per_bar"]) + " mV/bar [MODELED].")
A("- Static dampener reading: a grounded conducting rod or wall bleeds surface charge with the relaxation times above. In water it damps static charge by conduction through the liquid itself; its value is ESD control, not power.")
A("")
A("### 1.2 Triboelectric charging and bleed in air (039/042) [MODELED]")
A("")
T = d["triboelectric_air"]
A("| Humidity | Surface resistivity, ohm/sq | Leak resistance, ohm | Isolated rod bleed tau, s |")
A("|---|---|---|---|")
for k in ("dry air 20% RH", "normal air 50% RH", "humid air 80% RH"):
    r = T["humidity"][k]
    A("| " + k + " | " + g(r["surface_resistivity_ohm_sq"]) + " | " + g(r["R_leak_ohm"]) + " | " + g(r["bleed_tau_isolated_s"]) + " |")
A("")
A("| Airflow charging case | I_charge, A | Dry 20% RH equilibrium V | Normal 50% RH equilibrium V | Humid 80% RH equilibrium V |")
A("|---|---|---|---|---|")
for k, r in T["charging"].items():
    bh = r["by_humidity"]
    A("| " + k + " | " + g(r["I_charge_A"]) + " | " + g(bh["dry air 20% RH"]["V_eq_V"]) + " | " + g(bh["normal air 50% RH"]["V_eq_V"]) + " | " + g(bh["humid air 80% RH"]["V_eq_V"]) + " |")
gb = T["grounded_bleed_rod"]
A("")
A("- Rod capacitance " + "5e-12" + " F and corona limit 3000 V [ASSUMED]. An isolated rod in dry air holds charge for " + g(T["humidity"]["dry air 20% RH"]["bleed_tau_isolated_s"]) + " s and can reach hundreds to thousands of volts; in humid air it bleeds in " + g(T["humidity"]["humid air 80% RH"]["bleed_tau_isolated_s"]) + " s [MODELED].")
A("- A grounded bleed rod through " + g(gb["R_to_ground_ohm"]) + " ohm bleeds with tau " + g(gb["tau_s"]) + " s [MODELED]. The steady power in that resistor equals the charging current times the rod voltage: at 1e-12 A and 100 V it is 1e-10 W [DERIVED], so triboelectric charge on a passive rod is a static-control and dust signal, not a power source. (The 1 W figure for 1000 V across 1 Mohm applies only while a 1000 V source drives 1 mA, which airflow charging does not.)")
A("")
A("### 1.3 MHD voltage across the flow, V = B v d [DERIVED]")
A("")
M = d["mhd"]
A("Electrode gap " + g(M["gap_m"]) + " m, electrode area " + g(M["electrode_area_m2"]) + " m2 [ASSUMED]. 064 jet flow " + g(M["jet_flow_m3_s"]) + " m3/s, jet kinetic power " + g(M["jet_kinetic_power_W"]) + " W [DERIVED].")
A("")
A("| Medium | B, T | v, m/s | V_oc, V | R_int, ohm | I_sc, A | Matched power, W | Brake pressure, Pa | Brake share of 064 head | 1% speed change, V | SNR of 1% speed change, dB |")
A("|---|---|---|---|---|---|---|---|---|---|---|")
for r in M["rows"]:
    A("| " + r["medium"] + " | " + " | ".join(g(r[x]) for x in ("B_T", "v_m_s", "V_oc_V", "R_int_ohm", "I_sc_A", "P_matched_W", "brake_pressure_Pa", "brake_share_of_064_head", "V_for_1pct_speed_change_V", "SNR_1pct_speed_change_dB")) + " |")
A("")
m05 = [r for r in M["rows"] if r["medium"] == "064 seawater" and r["B_T"] == 0.5][0]
A("- 064 seawater jet at 0.5 T: V_oc " + g(m05["V_oc_V"]) + " V, matched power " + g(m05["P_matched_W"]) + " W (mW range), which is " + g(m05["P_share_of_jet_kinetic"]) + " of the jet kinetic power [MODELED]. The braking pressure is " + g(m05["brake_pressure_Pa"]) + " Pa, " + g(m05["brake_share_of_064_head"]) + " of the head, so using the electrodes open-circuit or lightly loaded as a flow sensor barely touches the flow.")
A("- Flow sensing: the MHD voltage is linear in speed, " + g(m05["sensitivity_V_per_m_s"]) + " V per m/s at 0.5 T, and a 1% speed change is " + g(m05["V_for_1pct_speed_change_V"]) + " V, " + g(m05["SNR_1pct_speed_change_dB"]) + " dB over a 1 uV floor [MODELED]. This works with zero added power because the permanent magnet supplies the field.")
A("- Freshwater 040 at 2 m/s gives the same voltage per speed but internal resistance 100 to 500 times higher, so matched power falls to " + g([r for r in M['rows'] if r['medium']=='040 freshwater 0.01 S/m' and r['B_T']==0.5][0]['P_matched_W']) + " W to " + g([r for r in M['rows'] if r['medium']=='040 freshwater 0.05 S/m' and r['B_T']==0.5][0]['P_matched_W']) + " W at 0.5 T [MODELED]; still usable as a voltage sensor.")
A("- Rectifier caveat: a diode bridge drops about 0.3 V [ASSUMED]; the 064 MHD voltage at 0.5 T is " + g(m05["V_oc_V"]) + " V, so a passive bridge would lose a large share. Sensing should read the DC electrode voltage directly.")
A("")
A("### 1.4 Galvanic / sacrificial anode / ICCP rod and seawater battery tie-in on 064 [MODELED]")
A("")
Gv = d["galvanic"]
A("| Anode | Area, m2 | Drive V | j, A/m2 | I, A | Chemical power V x I, W | Bond-wire harvest limit at 0.05 V drop, W |")
A("|---|---|---|---|---|---|---|")
for r in Gv["anodes"]:
    A("| " + r["anode"] + " | " + " | ".join(g(r[x]) for x in ("area_m2", "V_drive_V", "j_A_m2", "I_A", "chemical_power_W", "bond_harvest_limit_W")) + " |")
A("")
A("| Seawater battery cell V | j, A/m2 | Area, m2 | I, A | Power at half load, W |")
A("|---|---|---|---|---|")
for r in Gv["seawater_battery"]:
    A("| " + " | ".join(g(r[x]) for x in ("V_cell_V", "j_A_m2", "area_m2", "I_A", "P_W")) + " |")
ic = Gv["iccp"]
A("")
A("- Anode potentials vs Ag/AgCl: zinc -1.03 V, magnesium -1.55 V, protected steel -0.80 V [PUBLISHED typical values]. The sacrificial rod protects the hull; its chemical power (" + g(Gv["anodes"][4]["chemical_power_W"]) + " W for a 0.01 m2 zinc rod at 0.1 A/m2) goes into protection. Harvesting from the bond wire is limited to " + g(Gv["anodes"][4]["bond_harvest_limit_W"]) + " W if the bond drop stays within 0.05 V [ASSUMED limit], otherwise protection is reduced.")
A("- ICCP rod: " + g(ic["I_A"]) + " A for " + g(ic["steel_area_m2"]) + " m2 of steel at " + g(ic["supply_V"]) + " V supply uses " + g(ic["P_supply_W"]) + " W [MODELED]; it consumes power rather than catching it.")
A("- Seawater battery flushed by ballast flow: " + g(Gv["seawater_battery"][0]["P_W"]) + " W to " + g(Gv["seawater_battery"][2]["P_W"]) + " W [MODELED] for the small cells listed, chemical energy of the anode, usable for sensors.")
A("")
A("### 1.5 Piezo / inductive vortex-shedding rod [MODELED]")
A("")
A("Strouhal number 0.2 [PUBLISHED]. Rod modeled as a stiff aluminium cantilever; power is the mean power dissipated in the rod's own damping, y taken as rms tip amplitude. Piezo voltage = g31 x root stress x 0.5 mm patch [ASSUMED g31 0.011 V m/N]; upper bound because the patch is assumed to see the full surface stress.")
A("")
A("| Case | v, m/s | Shedding f, Hz | Rod natural f, Hz | F_rms, N | Tip amplitude, m | Root strain | Damped power, W | Electric at 5%, W | Piezo V_rms, V | SNR vs 1 uV, dB |")
A("|---|---|---|---|---|---|---|---|---|---|---|")
for r in d["vortex_rod"]:
    A("| " + r["case"] + " | " + " | ".join(g(r[x]) for x in ("v_m_s", "f_shed_Hz", "f_natural_Hz", "F_rms_N", "tip_amplitude_m", "root_strain", "P_damped_W", "P_elec_W", "V_piezo_rms_V", "SNR_vs_1uV_dB")) + " |")
A("")
vr = d["vortex_rod"]
A("- No case locks in: shedding stays below the rod natural frequency (ratio " + g(vr[0]["freq_ratio"]) + " for the 064 jet rod) [MODELED], so amplitudes stay small and the rod works as a stiff sensor.")
A("- 064 jet rod: damped power " + g(vr[0]["P_damped_W"]) + " W, electric " + g(vr[0]["P_elec_W"]) + " W; root strain " + g(vr[0]["root_strain"]) + " is high for a piezo patch (fatigue and depoling risk) [MODELED]. The 4 mm rod blocks 0.2 of the 20 mm bore diameter, so it belongs downstream of the jet, not in the nozzle.")
A("- 040 freshwater: electric " + g(vr[2]["P_elec_W"]) + " W; 039/042 air: electric " + g(vr[3]["P_elec_W"]) + " W [MODELED]. Voltage signals are large against 1 uV, so flow-rate sensing by shedding frequency (f = St v / D) is the real use.")
A("")
A("### 1.6 Cavitation acoustic sensing and fouling readout on 064 [MODELED]")
A("")
C = d["cavitation_acoustic"]
A("Piezo sensitivity " + g(C["sensitivity_dB_re_1V_per_uPa"]) + " dB re 1 V/uPa [ASSUMED]. Acoustic levels [ASSUMED].")
A("")
A("| State | p_rms, Pa | Sensor V_rms, V | Level vs flow noise, dB |")
A("|---|---|---|---|")
for r in C["rows"]:
    A("| " + r["state"] + " | " + g(r["p_rms_Pa"]) + " | " + g(r["V_sensor_rms_V"]) + " | " + g(r["level_vs_flow_noise_dB"]) + " |")
A("")
F = d["fouling_mhd"]
A("Fouling readout from MHD electrodes at " + g(F["B_T"]) + " T, open-circuit " + g(F["V_oc_V"]) + " V, internal resistance " + g(F["R_int_ohm"]) + " ohm, load equal to clean internal resistance:")
A("")
A("| Electrode state | Film R / R_int | Load voltage, V | Change vs clean, dB |")
A("|---|---|---|---|")
for r in F["rows"]:
    A("| " + r["state"] + " | " + g(r["R_film_over_R_int"]) + " | " + g(r["V_load_V"]) + " | " + g(r["change_vs_clean_dB"]) + " |")
A("")
A("- Cavitation onset raises the piezo rod signal by " + g(C["rows"][1]["level_vs_flow_noise_dB"]) + " dB and developed cavitation by " + g(C["rows"][2]["level_vs_flow_noise_dB"]) + " dB over flow noise [MODELED, assumed levels]. This gives a live check on whether the staggered teeth are keeping sigma up.")
A("- Fouling on the MHD electrodes lowers the loaded voltage by " + g(F["rows"][1]["change_vs_clean_dB"]) + " dB (light biofilm) to " + g(F["rows"][3]["change_vs_clean_dB"]) + " dB (scaled) [MODELED]. Comparing loaded and open-circuit readings separates fouling from speed change, because open-circuit voltage does not depend on film resistance.")
A("")

# ---------------- Section 2 ----------------
A("## 2. AC/DC damping and harvesting rod (051 mounts and 063 enclosures)")
A("")
D = d["damping"]
A("Voice coil Bl " + g(D["Bl_T_m"]) + " T m, coil " + g(D["R_coil_ohm"]) + " ohm, suspended mass " + g(D["mass_kg"]) + " kg, mount natural frequency " + g(D["fn_Hz"]) + " Hz [ASSUMED].")
A("")
A("| Damper | c, N s/m | Damping ratio zeta |")
A("|---|---|---|")
A("| Passive mount | " + g(D["c_passive_N_s_m"]) + " | " + g(D["zeta_passive"]) + " |")
A("| Voice coil, matched load | " + g(D["c_matched_N_s_m"]) + " | " + g(D["zeta_matched"]) + " |")
A("| Voice coil, shorted | " + g(D["c_short_N_s_m"]) + " | " + g(D["zeta_short"]) + " |")
A("| Shorted voice coil plus passive | " + g(D["c_short_N_s_m"] + D["c_passive_N_s_m"]) + " | " + g(D["zeta_short_plus_passive"]) + " |")
A("| Eddy-current conducting rod (order of magnitude) | " + g(D["c_eddy_rod_N_s_m"]) + " | " + g(D["zeta_eddy_rod"]) + " |")
A("")
A("- The shorted voice coil adds zeta " + g(D["zeta_short"]) + " to the passive " + g(D["zeta_passive"]) + ", total " + g(D["zeta_short_plus_passive"]) + " [MODELED]. The eddy rod estimate uses c = sigma t B^2 A_pole with copper sigma " + g(D["eddy_inputs"]["sigma"]) + " S/m [PUBLISHED], wall " + g(D["eddy_inputs"]["wall_m"]) + " m, pole area " + g(D["eddy_inputs"]["pole_area_m2"]) + " m2, B " + g(D["eddy_inputs"]["B_T"]) + " T [ASSUMED]; it is frictionless and needs no wiring, but turns motion into heat only.")
A("")
A("### 2.1 Regenerative power from base vibration [MODELED]")
A("")
A("Relative velocity taken equal to base velocity (above resonance) [ASSUMED]. Matched-load power = (Bl v_rms)^2 / (4 R).")
A("")
A("| Base amplitude | f, Hz | v_rms, m/s | V_rms, V | V_peak, V | Matched-load power, W | Shorted heat, W | Peak above 0.3 V rectifier drop |")
A("|---|---|---|---|---|---|---|---|")
for r in d["harvest_vibration"]:
    A("| " + g(r["X_m"]) + " m | " + " | ".join(g(r[x]) for x in ("f_Hz", "v_rms_m_s", "V_rms_V", "V_peak_V", "P_matched_load_W", "P_shorted_heat_W", "peak_above_rectifier_drop")) + " |")
A("")
H = {(r["X_m"], r["f_Hz"]): r for r in d["harvest_vibration"]}
A("- 1 um: " + g(H[(1e-6, 1.0)]["P_matched_load_W"]) + " W at 1 Hz to " + g(H[(1e-6, 50.0)]["P_matched_load_W"]) + " W at 50 Hz (pW to nW) [MODELED].")
A("- 100 um: " + g(H[(1e-4, 1.0)]["P_matched_load_W"]) + " W at 1 Hz to " + g(H[(1e-4, 50.0)]["P_matched_load_W"]) + " W at 50 Hz (uW to mW) [MODELED].")
A("- 1 mm: " + g(H[(1e-3, 1.0)]["P_matched_load_W"]) + " W at 1 Hz to " + g(H[(1e-3, 50.0)]["P_matched_load_W"]) + " W at 50 Hz (uW to about 0.13 W); 5 mm at 50 Hz reaches " + g(H[(5e-3, 50.0)]["P_matched_load_W"]) + " W [MODELED].")
A("- Honest limits: micro-vibration gives nW to uW, enough for a self-powered vibration sensor or for passive damping, not for main loads. Only mm-scale motion at tens of Hz gives mW to W. Below a 0.3 V peak the diode bridge does not conduct, so DC harvesting needs a boost or active rectifier; the AC voltage itself still serves as a sensor signal.")
A("")
A("### 2.2 Eddy-current rod heat dissipation [MODELED]")
A("")
A("| Base amplitude | f, Hz | Heat dissipated, W |")
A("|---|---|---|")
for r in d["eddy_rod"]:
    A("| " + g(r["X_m"]) + " m | " + g(r["f_Hz"]) + " | " + g(r["P_dissipated_heat_W"]) + " |")
A("")
A("### 2.3 Electrostatic / AC-DC charge-bleed rod inside 063 [MODELED]")
A("")
E = d["esd_063"]
A("Dust particle " + g(E["dust_diameter_m"]) + " m, weight " + g(E["dust_weight_N"]) + " N [DERIVED]; charge from the Pauthenier saturation limit for a conducting sphere [DERIVED formula].")
A("")
A("| Charged surface, V | Gap, m | Field, V/m | Dust charge, C | Electric force, N | Electric / gravity |")
A("|---|---|---|---|---|---|")
for r in E["rows"]:
    A("| " + " | ".join(g(r[x]) for x in ("surface_V", "gap_m", "E_V_m", "q_dust_C", "F_electric_N", "electric_over_gravity")) + " |")
A("")
A("| Bleed path | R, ohm | C, F | tau, s | Time to 1% charge, s |")
A("|---|---|---|---|---|")
for r in E["bleed"]:
    A("| " + r["path"] + " | " + " | ".join(g(r[x]) for x in ("R_ohm", "C_F", "tau_s", "time_to_1pct_s")) + " |")
A("")
A("- At 100 V across 0.01 m the electric force on 10 um dust is " + g(E["rows"][0]["electric_over_gravity"]) + " of its weight; at 1000 V it is " + g(E["rows"][1]["electric_over_gravity"]) + " times its weight and at 5000 V " + g(E["rows"][2]["electric_over_gravity"]) + " times [MODELED]. So charged optics pull dust in, and dust on optics adds scatter.")
A("- An isolated optic in dry air holds charge with tau " + g(E["bleed"][0]["tau_s"]) + " s; a bleed rod at 1 Mohm to ground drops tau to " + g(E["bleed"][3]["tau_s"]) + " s, time to 1% charge " + g(E["bleed"][3]["time_to_1pct_s"]) + " s [MODELED]. The rod should sit outside the optical path and be finished black so it does not add stray reflections.")
A("")

# ---------------- Section 3 ----------------
A("## 3. What the collector / AC-DC rod can actually be used for")
A("")
A("| Rank | Use | Where | Modeled signal or effect | Harvested power | Honest limit |")
A("|---|---|---|---|---|---|")
A("| 1 | Live self-powered cavitation and flow sensor | 064 seawater jet and staged teeth, 040 pipes | MHD " + g(m05["V_oc_V"]) + " V at 0.5 T, 1% speed change " + g(m05["V_for_1pct_speed_change_V"]) + " V; cavitation +" + g(C["rows"][1]["level_vs_flow_noise_dB"]) + " dB on piezo rod; shedding frequency gives flow | MHD " + g(m05["P_matched_W"]) + " W; vortex rod electric " + g(vr[0]["P_elec_W"]) + " W in the jet, " + g(vr[2]["P_elec_W"]) + " W in 040 | Streaming potential only mV in seawater; electrode drift; piezo strain high in the jet |")
A("| 2 | ESD and optical dust-control bleed rod | 063 enclosures, 039 air paths | Bleed tau " + g(E["bleed"][3]["tau_s"]) + " s vs " + g(E["bleed"][0]["tau_s"]) + " s isolated dry; dust force up to " + g(E["rows"][2]["electric_over_gravity"]) + " times weight at 5000 V | about 1e-10 W from triboelectric charging | Must sit out of the beam and be black; dry air holds charge longest without it |")
A("| 3 | Cathodic corrosion protection and seawater-battery electrode tie-in | 064 hull and ballast | Zinc drive " + g(Gv["anodes"][0]["V_drive_V"]) + " V, magnesium " + g(Gv["anodes"][6]["V_drive_V"]) + " V | Bond harvest " + g(Gv["anodes"][4]["bond_harvest_limit_W"]) + " W; battery " + g(Gv["seawater_battery"][0]["P_W"]) + " W to " + g(Gv["seawater_battery"][2]["P_W"]) + " W | Chemical energy, anode consumed; ICCP uses " + g(ic["P_supply_W"]) + " W |")
A("| 4 | Regenerative eddy-current / voice-coil damper and vibration sensor | 051 mounts | zeta " + g(D["zeta_passive"]) + " passive to " + g(D["zeta_short_plus_passive"]) + " with shorted coil; eddy rod zeta " + g(D["zeta_eddy_rod"]) + " | 1 um: pW to nW; 100 um: uW to mW; 1 mm: up to " + g(H[(1e-3, 50.0)]["P_matched_load_W"]) + " W at 50 Hz | Micro-vibration power too small for main loads; rectifier drop below 0.3 V peak |")
A("")
A("Where harvested power is too small to run main loads: streaming potential (pW to tens of nW), triboelectric air charging (about 1e-10 W steady), bond-wire harvest from sacrificial anodes (uW), and micro-vibration regeneration (nW to uW). The useful outputs are signals (flow, cavitation, fouling, vibration), static control, corrosion protection, and damping.")
A("")

# ---------------- Section 4 ----------------
HU = d["hull_064"]
A("## 4. 064 hull surface and core textures at 100 m (, )")
A("")
hi = HU["inputs"]
A("Inputs: seawater nu " + g(hi["nu_m2_s"]) + " m2/s [PUBLISHED approx], rho " + g(hi["rho"]) + " kg/m3, gauge pressure at 100 m " + g(hi["p_gauge_100m_Pa"]) + " Pa, absolute " + g(hi["p_abs_100m_Pa"]) + " Pa [DERIVED]. Hull cases: 10 m at 2.5 m/s and 100 m at 5 m/s, same as the earlier dimple hull bound. Skin friction Cf0 from the ITTC-57 line; roughness allowance dCf = (105 (ks/L)^(1/3) - 0.64) x 1e-3 with ks equal to texture depth (upper bound) [PUBLISHED formulas].")
A("")
A("### 4.1 Open wet hexcomb bowls vs circular dimples vs smooth hull [MODELED]")
A("")
A("Coverage weighting is linear in the area that has cavities [ASSUMED]. Maximum circular dimple packing " + g(HU["circular_dimple_max_packing"]) + " [DERIVED].")
A("")
A("| L, m | U, m/s | Re | Texture | Depth, mm | Coverage | Penalty, full upper bound | Penalty, coverage weighted |")
A("|---|---|---|---|---|---|---|---|")
for r in HU["open_cavities"]:
    A("| " + " | ".join(g(r[x]) for x in ("L_m", "U_m_s", "Re", "texture", "depth_mm", "coverage", "penalty_full_bound", "penalty_coverage_weighted")) + " |")
A("")
A("Extra wetted area of cavity walls divided by plan area: " + ", ".join("depth/width " + g(r["depth_over_width"]) + " gives " + g(r["extra_wetted_circular"]) for r in HU["wetted_area"]) + " [DERIVED]; the same for circular and hexagonal bowls at equal depth over width.")
A("")
A("Christmascene-like stepped hexagonal bowls (tiered), 0.25 mm per tier [ASSUMED]:")
A("")
A("| L, m | Tiers | Effective depth, mm | Penalty, full bound | Penalty, coverage 0.9 |")
A("|---|---|---|---|---|")
for r in HU["christmascene_stepped_hex_bowls"]:
    A("| " + " | ".join(g(r[x]) for x in ("L_m", "tiers", "effective_depth_mm", "penalty", "penalty_coverage_0p9")) + " |")
A("")
oc = {(r["L_m"], r["texture"], r["depth_mm"]): r for r in HU["open_cavities"]}
A("- Open cavities on a streamlined hull add skin friction. At Re " + g(oc[(10.0, 'hexcomb bowls, tiled (coverage 0.9)', 0.1)]["Re"]) + " (10 m hull), 0.1 mm deep hexcomb bowls cost " + g(oc[(10.0, 'hexcomb bowls, tiled (coverage 0.9)', 0.1)]["penalty_coverage_weighted"]) + " extra Cf coverage-weighted (" + g(oc[(10.0, 'hexcomb bowls, tiled (coverage 0.9)', 0.1)]["penalty_full_bound"]) + " full bound), and close-packed circular dimples " + g(oc[(10.0, 'circular dimples, close packed', 0.1)]["penalty_coverage_weighted"]) + " [MODELED]. Hex and circular bowls of equal depth behave nearly the same in this bound; the hex shape does not remove the roughness penalty.")
A("- Stepped Christmascene-like bowls get deeper with each tier, so the penalty rises: 4 tiers on the 10 m hull " + g(HU["christmascene_stepped_hex_bowls"][2]["penalty"]) + " full bound [MODELED]. The stepped-tier geometry is an optical light trap; as a wet outer hull texture it acts as roughness.")
A("- These are roughness upper bounds with depth as ks; real shallow bowls may sit below the bound. Needs a towing-tank or CFD point.")
A("")
A("### 4.2 Superhydrophobic air layer (plastron) in hexcomb bowls at 100 m [MODELED]")
A("")
P = HU["plastron"]
A("Surface tension " + g(P["sigma"]) + " N/m [PUBLISHED], contact angle " + g(P["theta_deg"]) + " deg [ASSUMED]. Breakthrough pressure of a circular pore dp = -4 sigma cos(theta) / d [DERIVED formula].")
A("")
A("| Pore width, um | Breakthrough pressure, Pa | Holds against 100 m gauge pressure | Margin |")
A("|---|---|---|---|")
for r in P["rows"]:
    A("| " + " | ".join(g(r[x]) for x in ("pore_width_um", "breakthrough_pressure_Pa", "holds_against_gauge_100m", "margin_vs_gauge")) + " |")
A("")
A("| Plastron thickness at surface, um | Compressed thickness at 100 m, um | Gas, mol/m2 | Dissolution flux, mol/m2/s | Time to dissolve, s |")
A("|---|---|---|---|---|")
for r in P["dissolution"]:
    A("| " + " | ".join(g(r[x]) for x in ("surface_thickness_um", "compressed_thickness_um", "gas_mol_m2", "flux_mol_m2_s", "dissolve_time_s")) + " |")
A("")
A("- Largest pore that holds the 100 m gauge pressure: " + g(P["max_pore_width_holding_100m_um"]) + " um [DERIVED]. Macro hexcomb bowls (mm to cm) and ordinary micro textures of 1 um and up are flooded by the hydrostatic pressure; only sub-micrometre pores hold the meniscus.")
A("- Compression: a plastron sealed at the surface shrinks to " + g(P["compression_ratio"]) + " of its thickness at 100 m absolute pressure [DERIVED].")
A("- Dissolution: with bulk water near 1 atm gas equilibrium, a compressed 50 um surface plastron dissolves in about " + g(P["dissolution"][1]["dissolve_time_s"]) + " s, 200 um in " + g(P["dissolution"][2]["dissolve_time_s"]) + " s [MODELED, diffusion layer 50 um ASSUMED]. So an air layer is not credited for drag reduction at 100 m depth; any slip benefit would need continuous gas supply or would be limited to near-surface operation.")
A("")
A("### 4.3 Streamwise Christmascene-like micro-riblets (V-grooves, s+ about 15) [MODELED]")
A("")
A("| L, m | U, m/s | Re | u_tau, m/s | Spacing s+ 10, um | Spacing s+ 15, um | Spacing s+ 20, um | Drag reduction | Cf with riblets |")
A("|---|---|---|---|---|---|---|---|---|")
for r in HU["riblets"]:
    A("| " + " | ".join(g(r[x]) for x in ("L_m", "U_m_s", "Re", "u_tau_m_s", "spacing_s10_um", "spacing_s15_um", "spacing_s20_um", "drag_reduction", "Cf_riblet")) + " |")
A("")
A("- Optimum spacing s+ about 15 is " + g(HU["riblets"][0]["spacing_s15_um"]) + " um on the 10 m hull and " + g(HU["riblets"][3]["spacing_s15_um"]) + " um on the 100 m hull [DERIVED]. Published turbulent skin-friction reduction for optimized riblets is about 5% to 10% [PUBLISHED range, sources not opened in this run], giving Cf " + g(HU["riblets"][0]["Cf_riblet"]) + " to " + g(HU["riblets"][2]["Cf_riblet"]) + " on the 10 m hull [MODELED].")
A("- Limits: riblets work only when aligned with the flow, lose benefit when fouled or coated, and the 5% to 10% range is for clean laboratory or flight surfaces. This is the only outer-surface texture in this section that lowers drag.")
A("")
A("### 4.4 Internal hexcomb sandwich core under 10 bar external pressure [MODELED]")
A("")
A("Solid reference: long-cylinder elastic buckling p = E / (4 (1 - nu^2)) (t/R)^3 [PUBLISHED formula], hull radius 1 m, design pressure 3 x gauge [ASSUMED safety factor]. Sandwich bending stiffness D = E tf d^2 / 2(1 - nu^2) + 2 E tf^3 / 12(1 - nu^2); buckling scaled by D ratio [ASSUMED scaling]. Core relative density 0.05 [ASSUMED]. Face wrinkling, core shear and ring frames are not included.")
A("")
A("| Material | Solid t, m | Solid mass, kg/m2 | Face, mm | Core, mm | Sandwich mass, kg/m2 | Mass ratio | Stiffness ratio | Stiffness per mass ratio | Reaches solid stiffness |")
A("|---|---|---|---|---|---|---|---|---|---|")
for r in HU["sandwich"]:
    A("| " + r["material"] + " | " + " | ".join(g(r[x]) for x in ("t_solid_m", "mass_solid_kg_m2", "face_mm", "core_mm", "mass_sandwich_kg_m2", "mass_ratio", "stiffness_ratio", "stiffness_per_mass_ratio", "reaches_solid_stiffness")) + " |")
A("")
A("### 4.5 Wave-slap breakdown, roll and heave stability, and displacement () [MODELED]")
A("")
W = HU["waves"]
A("Wave height " + g(W["wave_height_m"]) + " m, period " + g(W["period_s"]) + " s [ASSUMED]; mean wave energy " + g(W["energy_J_m2"]) + " J/m2 [DERIVED]; orbital velocity " + g(W["orbital_velocity_m_s"]) + " m/s, slap pressure estimate " + g(W["slap_pressure_Pa"]) + " Pa [DERIVED]. Dissipated fractions [ASSUMED].")
A("")
A("| Waterline surface | Dissipated fraction | Energy dissipated, J/m2 | Remaining fraction |")
A("|---|---|---|---|")
for r in W["collars"]:
    A("| " + r["surface"] + " | " + g(r["dissipated_fraction"]) + " | " + g(r["energy_dissipated_J_m2"]) + " | " + g(r["remaining_fraction"]) + " |")
A("")
A("| Roll case | Cd | Peak moment, N m | Energy per roll cycle, J |")
A("|---|---|---|---|")
for r in W["roll"]:
    A("| " + r["case"] + " | " + g(r["Cd"]) + " | " + g(r["peak_moment_N_m"]) + " | " + g(r["energy_per_roll_cycle_J"]) + " |")
A("")
A("| Heave case | Cd | Peak force, N | Energy per cycle, J |")
A("|---|---|---|---|")
for r in W["heave"]:
    A("| " + r["case"] + " | " + g(r["Cd"]) + " | " + g(r["peak_force_N"]) + " | " + g(r["energy_per_cycle_J"]) + " |")
A("")
A("Forward-speed drag at 2.5 m/s; hull friction reference " + g(W["hull_friction_reference_N"]) + " N for 60 m2 wetted area [MODELED]:")
A("")
A("| Collar case | Cd | Frontal area, m2 | Drag, N | Power, W | Share of hull friction |")
A("|---|---|---|---|---|---|")
for r in W["forward_drag"]:
    A("| " + r["case"] + " | " + " | ".join(g(r[x]) for x in ("Cd", "frontal_area_m2", "drag_N", "power_W", "share_of_hull_friction")) + " |")
A("")
A("Displacement margin, lightest sandwich in the sweep that reaches the solid reference stiffness, 60 m2 hull area [ASSUMED]:")
A("")
A("| Material | Face, mm | Core, mm | Stiffness ratio | Solid mass, kg/m2 | Sandwich mass, kg/m2 | Mass saved, kg/m2 | Mass saved, kg | Extra buoyancy volume, m3 |")
A("|---|---|---|---|---|---|---|---|---|")
for r in HU["displacement_margin"]:
    if r["found"]:
        A("| " + r["material"] + " | " + " | ".join(g(r[x]) for x in ("face_mm", "core_mm", "stiffness_ratio", "mass_solid_kg_m2", "mass_sandwich_kg_m2", "mass_saved_kg_m2", "mass_saved_kg", "extra_buoyancy_volume_m3")) + " |")
    else:
        A("| " + r["material"] + " | none in sweep | - | - | - | - | - | - | - |")
A("")
A("- Wave slap: on the assumed fractions, a bowled hexcomb collar at the waterline dissipates " + g(W["collars"][1]["energy_dissipated_J_m2"]) + " J/m2 and a baffled collar " + g(W["collars"][2]["energy_dissipated_J_m2"]) + " J/m2 of the " + g(W["energy_J_m2"]) + " J/m2 wave energy, vs " + g(W["collars"][0]["energy_dissipated_J_m2"]) + " J/m2 for a smooth topside [MODELED]. The fractions are picked inputs; treat the ranking as a hypothesis to test.")
A("- Stability: the baffled collar dissipates " + g(W["roll"][2]["energy_per_roll_cycle_J"]) + " J per roll cycle vs " + g(W["roll"][1]["energy_per_roll_cycle_J"]) + " J plain, and " + g(W["heave"][1]["energy_per_cycle_J"]) + " J per heave cycle vs " + g(W["heave"][0]["energy_per_cycle_J"]) + " J plain [MODELED].")
A("- Drag penalty: a collar left fully submerged adds " + g(W["forward_drag"][0]["drag_N"]) + " N plain or " + g(W["forward_drag"][1]["drag_N"]) + " N baffled, " + g(W["forward_drag"][0]["share_of_hull_friction"]) + " to " + g(W["forward_drag"][1]["share_of_hull_friction"]) + " of the hull friction reference; half submerged " + g(W["forward_drag"][2]["share_of_hull_friction"]) + "; stowed retractable collar " + g(W["forward_drag"][3]["share_of_hull_friction"]) + " [MODELED]. So the collar helps most at the surface at low speed or station keeping, and should fold or sit at the waterline when running submerged.")
A("- Strength and displacement: the internal hexcomb core sits under a smooth or riblet outer skin, so it adds stiffness without outer roughness. The lightest steel sandwich reaching the solid stiffness (2 mm faces, 80 mm core) saves " + g(HU["displacement_margin"][0]["mass_saved_kg_m2"]) + " kg/m2, " + g(HU["displacement_margin"][0]["mass_saved_kg"]) + " kg on 60 m2, about " + g(HU["displacement_margin"][0]["extra_buoyancy_volume_m3"]) + " m3 of buoyancy margin [MODELED]. CFRP needs 2 mm faces and 120 mm core to reach its solid reference and saves " + g(HU["displacement_margin"][1]["mass_saved_kg_m2"]) + " kg/m2 [MODELED]. The solid reference is a thick unstiffened tube; a ring-stiffened solid hull is lighter than this reference, so the savings against real practice are smaller and need a stiffener comparison.")
A("")
A("## 5. Leftovers to watch")
A("")
A("1. Seawater streaming signal " + g(S["064 seawater"]["V_oc_V"]) + " V sits near electrode offset drift; test with differential electrodes and flow reversal.")
A("2. MHD electrode fouling readout depends on film resistance ratios that are assumed; measure clean vs fouled electrodes.")
A("3. Piezo root strain " + g(vr[0]["root_strain"]) + " on the 064 jet rod is high; try a shorter or thicker rod downstream of the jet.")
A("4. Eddy-rod damping coefficient is an order-of-magnitude estimate; geometry factor not modeled.")
A("5. Open-cavity hull penalties are roughness upper bounds; shallow bowls may be lower.")
A("6. Plastron dissolution uses an assumed 50 um diffusion layer and 1 atm bulk equilibrium.")
A("7. Sandwich scaling ignores face wrinkling, core shear, ring frames and the buoyant volume the thicker sandwich occupies.")
A("8. Wave collar dissipation fractions and drag coefficients are assumed.")
A("")
A("Deterministic script (fixed constants, no randomness). sims/run_all.sh runs the sim and builds this report; sims/verify_twice.sh runs the full set twice and compares SHA-256 of the results file and this report. Verified hashes are in CHECKSUMS.txt and VERIFY-2RUN.txt. Hygiene scan (dashes, verdict words, private terms) is in sims/hygiene_check.py.")
A("")
txt = "\n".join(L)
open(os.path.join(ROOT, "STATIC-DAMPENER-ACDC-ROD-REPORT.md"), "w").write(txt)
print("wrote report", len(txt))
