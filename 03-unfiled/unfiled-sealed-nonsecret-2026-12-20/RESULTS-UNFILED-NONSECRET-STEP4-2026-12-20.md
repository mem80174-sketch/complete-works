# STEP 4 FULL RESULTS - UNFILED, SEALED NON-SECRET, MILITARY & SEPARATE NUCLEAR (Dec 20, 2026)

- **Run Date:** Sunday, December 20, 2026 (America/Los_Angeles)
- **Main Combine:** 3039 items | 9,232,482 directed pairs | 0 skipped
- **Separate Nuclear Private Track:** 6 items (strictly separated)
- **Hub-Fair Scorer Audit:** old top10_concentration 0.35561 -> hub-fair 0.135472 | max single share 0.599868 -> 0.248108 | hubs above 40%: 0
- **Verbatim Audit:** 7420 messages checked | 7157 ideas/instructions | 263 chat/question only

## Top 15 Two-Way Super-Combinations
| Rank | Anchor Knob | Partner ID | Two-Way Score | Partner Summary |
|---|---|---|---|---|
| 1 | HUNF06_EXHZONE | IMP--WATER | 2.1551 | water v2.1: #321 + picks #130 exchanges, #131 flex, #132 turbines, #135 fault vault (|
| 2 | HUNF06_EXHZONE | HWTASR1 | 2.1551 | aquifer storage and recovery + tanks/reservoirs + hubs (v1 turn 7) store water aquife |
| 3 | HUNF06_EXHZONE | HHYBCAP1 | 2.1551 | #383 battery + capacitor hybrid store: one stores more one releases faster; paired si |
| 4 | HUNF06_EXHZONE | HHMDESAL1 | 2.1551 | power the water tunnel desal plants (#321) with HelioMesh (run brief, /)  |
| 5 | HUNF06_EXHZONE | HP20-ALSEAWATER1 | 2.1551 | P20 aluminum and seawater power for boats: " |
| 6 | HSYLCTL1 | INV317 | 1.8535 | SEE-THROUGH + LOW-HEAT CRAFT AND ADAPTIVE SKINS (civilian side open): "use my |
| 7 | HSYLCTL1 | HRAILTHRU1 | 1.838 | settle the open absolute throughput of the rail and light path with all of the stuff  |
| 8 | HSYLCTL1 | HEBITRS1 | 1.8083 | row#191 Energy-per-bit right-sizing:  size |
| 9 | HSYLCTL1 | PHOSEPUMP1 | 1.8083 | row#163 Compressible spring- or VVV-shaped channel (hose / wire / cable analog) that  |
| 10 | HSYLCTL1 | INV163 | 1.8083 | Compressible spring- or VVV-shaped channel (hose / wire / cable analog) that can be s |
| 11 | HMIL02_VESSEL | PICK41 | 1.7846 | Overtopping reservoir on the crest feeding low-head turbines (public, cf. CN106640497 |
| 12 | HMIL02_VESSEL | HHYB10 | 1.7846 | creature hybrid for open-water survey / drift (sea): M jelly_manta+pit_viper_eye (t31 |
| 13 | HMIL02_VESSEL | IMP--RAFTDROP | 1.7846 | carrier drops float-kitted sections that join into the pick #64 hex raft offshore (t3 |
| 14 | HMIL02_VESSEL | HCRLOB1 | 1.7846 | lobster form: armored segments, underwater seabed walking, claws, tail  spide |
| 15 | HMIL02_VESSEL | PICK188 | 1.7846 | Spider in-place road recycling: spider road sections mill, re-mix and re-lay old asph |

## Dedicated First-Order Physics Simulations (Worst / Middle / Best)

### SIM-UNF-01: Decoupled Hybrid Rocket + Solar-Arm Recharger + Diamond Compound-Eye Optics
- **Physical Bound:** Tsiolkovsky rocket equation; solar irradiance 1361 W/m^2 [PUBLISHED] x eta_pv x eta_opt < 1.0
- **WORST [MODELED]:** {"dv_loaded_m_s": 2746.4757, "dv_unloaded_m_s": 4349.7126, "P_charge_W": 4586.0256, "t_recharge_hr": 6.6094}
- **MIDDLE [MODELED]:** {"dv_loaded_m_s": 2964.3868, "dv_unloaded_m_s": 4815.4249, "P_charge_W": 8427.312, "t_recharge_hr": 3.5967}
- **BEST [MODELED]:** {"dv_loaded_m_s": 3090.3465, "dv_unloaded_m_s": 5055.3597, "P_charge_W": 13474.9888, "t_recharge_hr": 2.2494}

### SIM-UNF-02: High-Intake Rocket Engine & Multi-Profile Inner/Outer Nozzle
- **Physical Bound:** Isentropic 1-D nozzle expansion bounded by chamber enthalpy; eta_noz < 1.0
- **WORST [MODELED]:** {"v_exit_m_s": 2455.4566, "Isp_eff_s": 250.3869, "outer_drag_reduction_pct": 20.0}
- **MIDDLE [MODELED]:** {"v_exit_m_s": 2813.4963, "Isp_eff_s": 286.8968, "outer_drag_reduction_pct": 45.7143}
- **BEST [MODELED]:** {"v_exit_m_s": 3093.8113, "Isp_eff_s": 315.481, "outer_drag_reduction_pct": 62.8571}

### SIM-UNF-03: Civilian Space Spider Platform & Hitch-a-Ride Re-Entry Return
- **Physical Bound:** Terminal descent v = sqrt(2mg/(rho*Cd*A)); rho=1.225 kg/m^3 [PUBLISHED]
- **WORST [MODELED]:** {"v_touchdown_m_s": 10.8502, "touchdown_KE_J": 26488.5504, "orbital_assembly_hr": 18.0}
- **MIDDLE [MODELED]:** {"v_touchdown_m_s": 8.3149, "touchdown_KE_J": 13136.1805, "orbital_assembly_hr": 11.5}
- **BEST [MODELED]:** {"v_touchdown_m_s": 6.643, "touchdown_KE_J": 7060.7742, "orbital_assembly_hr": 7.0}

### SIM-UNF-04: Trapped-Ion Vacuum/Getter/Prism + Hybrid CPU-Qubit Core
- **Physical Bound:** Langevin background collision limit; prism uniformity strictly < 1.0
- **WORST [MODELED]:** {"P_eff_Pa": 4e-10, "collision_Hz": 9.6573e-05, "bg_lifetime_s": 10354.8675, "prism_uniformity": 0.86, "coherence_s": 0.85}
- **MIDDLE [MODELED]:** {"P_eff_Pa": 4e-11, "collision_Hz": 3.7626e-05, "bg_lifetime_s": 26577.4932, "prism_uniformity": 0.93, "coherence_s": 4.2}
- **BEST [MODELED]:** {"P_eff_Pa": 3.3333e-12, "collision_Hz": 2.4143e-05, "bg_lifetime_s": 41419.47, "prism_uniformity": 0.975, "coherence_s": 18.5}

### SIM-UNF-05: Zero-Contact Load-Bearing Fluid & Field Levitation Core
- **Physical Bound:** Maxwell stress 0.5*eps*E^2 bounded by dielectric breakdown; vessel pressure rating
- **WORST [MODELED]:** {"P_es_Pa": 35416.7513, "P_total_MPa": 0.985417, "gap_mm": 0.8, "isolation_dB": -58.4}
- **MIDDLE [MODELED]:** {"P_es_Pa": 141667.005, "P_total_MPa": 1.141667, "gap_mm": 1.5, "isolation_dB": -79.2}
- **BEST [MODELED]:** {"P_es_Pa": 318750.7613, "P_total_MPa": 1.368751, "gap_mm": 2.4, "isolation_dB": -96.5}

### SIM-UNF-06: Exhaust-Heat Graded Thermal Zones with Sealed Storage Cells (PN-9C)
- **Physical Bound:** Strictly below Carnot ceiling 1 - Tc/Th
- **WORST [MODELED]:** {"eta_carnot": 0.338159, "eta_real": 0.074395, "P_rec_per_100kW_kW": 7.4395}
- **MIDDLE [MODELED]:** {"eta_carnot": 0.462357, "eta_real": 0.157201, "P_rec_per_100kW_kW": 15.7201}
- **BEST [MODELED]:** {"eta_carnot": 0.549655, "eta_real": 0.241848, "P_rec_per_100kW_kW": 24.1848}

### SIM-UNF-07: Two-Zone Wide-and-Thin Fluid/Thermal Lane Shaper (#386)
- **Physical Bound:** Thermal PEC = (Nu/Nu0)/(dP/dP0)^(1/3); pumping penalty included
- **WORST [MODELED]:** {"Nu_ratio": 1.18, "dP_ratio": 1.12, "thermal_PEC": 1.136256, "reshape_s": 4.5}
- **MIDDLE [MODELED]:** {"Nu_ratio": 1.42, "dP_ratio": 1.18, "thermal_PEC": 1.343778, "reshape_s": 2.1}
- **BEST [MODELED]:** {"Nu_ratio": 1.68, "dP_ratio": 1.24, "thermal_PEC": 1.563755, "reshape_s": 0.9}

### SIM-UNF-08: High-Conductivity Heat-Spreading Seed at Hottest Spot (JX-PPA-056)
- **Physical Bound:** Passive heat spreader; electrical power from converter only, zero over-unity
- **WORST [MODELED]:** {"dT_base_K": 83.3333, "dT_seed_K": 41.6667, "hotspot_drop_K": 41.6667}
- **MIDDLE [MODELED]:** {"dT_base_K": 83.3333, "dT_seed_K": 16.6667, "hotspot_drop_K": 66.6667}
- **BEST [MODELED]:** {"dT_base_K": 83.3333, "dT_seed_K": 12.8205, "hotspot_drop_K": 70.5128}

### SIM-UNF-09: Vault Physical Air-Gap Bridge (Turret / Quick-Connect Lift)
- **Physical Bound:** Lead-screw mechanics; mutually exclusive dual shutters guarantee <= 1 port open
- **WORST [MODELED]:** {"self_locking": true, "efficiency": 0.450348, "torque_Nm": 0.304983, "lift_s": 78.125}
- **MIDDLE [MODELED]:** {"self_locking": false, "efficiency": 0.622513, "torque_Nm": 0.441271, "lift_s": 31.25}
- **BEST [MODELED]:** {"self_locking": false, "efficiency": 0.755847, "torque_Nm": 0.726858, "lift_s": 13.0208}

### SIM-UNF-10: Crystal-Stack Interconnect + Sub-nm Probe + Two-Note Trumpet + 3D Golden-Ratio Timing
- **Physical Bound:** Software/timing strictly below 3.20 TB/s physical store-feed door
- **WORST [MODELED]:** {"door_util_TBs": 2.368, "probe_res_pm": 85.0, "gr_spur_supp_dB": -18.5}
- **MIDDLE [MODELED]:** {"door_util_TBs": 2.72, "probe_res_pm": 22.0, "gr_spur_supp_dB": -27.2}
- **BEST [MODELED]:** {"door_util_TBs": 2.976, "probe_res_pm": 4.5, "gr_spur_supp_dB": -36.8}

### SIM-UNF-11: Sealed Security Hardware (Handshake, Intercept, Root-Sep, Lock-Till-Know, Access Cards)
- **Physical Bound:** Containment fraction strictly < 1.0; residual physical/side-channel floor preserved
- **WORST [MODELED]:** {"residual_coupling": 0.02, "containment_fraction": 0.9982, "handshake_ms": 4.8}
- **MIDDLE [MODELED]:** {"residual_coupling": 0.005, "containment_fraction": 0.99964, "handshake_ms": 1.9}
- **BEST [MODELED]:** {"residual_coupling": 0.001, "containment_fraction": 0.99994, "handshake_ms": 0.7}

### SIM-MIL-01: Military-Tier Protective Harden-on-Command & Deflecting Body Armor
- **Physical Bound:** Energy conservation: deflected + absorbed + transmitted = incident KE; sensing latency > 0
- **WORST [MODELED]:** {"deflected_frac": 0.28, "absorbed_frac": 0.54, "transmitted_frac": 0.18, "trigger_us": 180.0}
- **MIDDLE [MODELED]:** {"deflected_frac": 0.41, "absorbed_frac": 0.49, "transmitted_frac": 0.1, "trigger_us": 85.0}
- **BEST [MODELED]:** {"deflected_frac": 0.52, "absorbed_frac": 0.43, "transmitted_frac": 0.05, "trigger_us": 35.0}

### SIM-MIL-02: Military-Tier Hybrid Multi-Mode Protective Vessel (#394)
- **Physical Bound:** Hydrodynamic drag & gyro angular-momentum roll-damping conservation
- **WORST [MODELED]:** {"roll_red_pct": 52.0, "drag_red_pct": 11.5, "submerge_s": 145.0}
- **MIDDLE [MODELED]:** {"roll_red_pct": 68.5, "drag_red_pct": 18.2, "submerge_s": 92.0}
- **BEST [MODELED]:** {"roll_red_pct": 81.0, "drag_red_pct": 24.6, "submerge_s": 58.0}

### SIM-MIL-03: Adaptive Multi-Spectral Signature-Management & Thermal-Masking Hardware
- **Physical Bound:** Stefan-Boltzmann radiation P = eps*sigma*A*T^4; thermal energy conserved via internal sink/redistribution
- **WORST [MODELED]:** {"ir_flux_W_m2": 284.6805, "ir_contrast_reduction_pct": 58.2566}
- **MIDDLE [MODELED]:** {"ir_flux_W_m2": 130.9177, "ir_contrast_reduction_pct": 80.8032}
- **BEST [MODELED]:** {"ir_flux_W_m2": 55.116, "ir_contrast_reduction_pct": 91.9182}

### SIM-MIL-04: Hardened Modular Field, Fortification, Power-Router & Rescue Platforms
- **Physical Bound:** Fuel-cell HHV efficiency strictly < 0.65; structural safety factor >= 1.5
- **WORST [MODELED]:** {"eta_sofc": 0.46, "deploy_min": 42.0, "sf": 1.65}
- **MIDDLE [MODELED]:** {"eta_sofc": 0.54, "deploy_min": 24.0, "sf": 2.1}
- **BEST [MODELED]:** {"eta_sofc": 0.61, "deploy_min": 14.0, "sf": 2.65}

### SIM-NUC-PRIVATE-01: SEPARATE PRIVATE TRACK: Small Civilian Energy-Only Micro-Thermal Containment & Passive Decay-Heat Rejection
- **Physical Bound:** Carnot thermal conversion ceiling + passive natural-convection decay-heat rejection > 100% of shutdown decay power
- **WORST [MODELED]:** {"eta_carnot": 0.481425, "eta_electric": 0.216641, "P_elec_MW": 0.2166, "passive_decay_margin_x": 1.35}
- **MIDDLE [MODELED]:** {"eta_carnot": 0.594969, "eta_electric": 0.309384, "P_elec_MW": 1.5469, "passive_decay_margin_x": 1.8}
- **BEST [MODELED]:** {"eta_carnot": 0.666197, "eta_electric": 0.386394, "P_elec_MW": 3.8639, "passive_decay_margin_x": 2.4}

