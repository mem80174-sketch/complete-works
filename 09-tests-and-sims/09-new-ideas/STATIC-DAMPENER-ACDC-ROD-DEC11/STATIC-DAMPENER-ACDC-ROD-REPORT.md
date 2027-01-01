# Static Dampener, AC/DC Collector Rod, and 064 Hull Textures (public sweep)

Run: Fri Dec 11, 2026, evening PT (America/Los_Angeles). . Public-safe paper model only. Nothing was built, bench-tested, filed, sent or posted. No claim work and no claim text.

Every number below is a paper model with picked inputs and needs bench verification. Tags: [PUBLISHED] outside source or standard formula, [DERIVED] closed-form physics, [MODELED] this sim, [ASSUMED] input picked here. Figures are shown to 6 significant digits; results/sim_static_acdc_rod.json holds the full double-precision values. Sim: sims/sim_static_acdc_rod.py. Re-run with sims/run_all.sh.

the ideas tested (Dec 11, 2026):
1. Static dampener, or better an AC/DC collector and/or a rod to catch charge, which could be used for something .
2.  bowls in the hexagons for the 064 hulls .
3. Hull texture  .

064 inputs carried from the earlier ballast run: gauge head at 100 m 1.00518e+06 Pa [DERIVED], nozzle jet 42.9583 m/s [DERIVED], nozzle diameter 0.02 m [ASSUMED]. Collector channel length 0.1 m [ASSUMED].

## 1. Static dampener / charge collector rod in flow (064 seawater, 040 freshwater, 039/042 air)

### 1.1 Streaming potential, Helmholtz-Smoluchowski: dV/dP = eps zeta / (mu kappa) [DERIVED formula]

| Medium | kappa, S/m | zeta, V | dP, Pa | dV/dP, mV/bar | Open-circuit V_oc, V | Short-circuit I_sc, A | Channel R, ohm | Matched power, W | Charge relaxation eps/kappa, s | SNR vs 1 uV, dB |
|---|---|---|---|---|---|---|---|---|---|---|
| 064 seawater | 5 | -0.02 | 1.00518e+06 | -0.236112 | -0.00237335 | 3.72805e-05 | 63.662 | 2.21199e-08 | 1.275e-10 | 67.5072 |
| 040 freshwater 0.01 S/m | 0.01 | -0.05 | 16.032 | -353.902 | -5.67376e-05 | 1.78247e-09 | 31831 | 2.52832e-14 | 7.0922e-08 | 35.0774 |
| 040 freshwater 0.05 S/m | 0.05 | -0.05 | 16.032 | -70.7805 | -1.13475e-05 | 1.78247e-09 | 6366.2 | 5.05664e-15 | 1.41844e-08 | 21.098 |

- 064 seawater across the full 1.00518e+06 Pa head: V_oc -0.00237335 V [MODELED], that is 2.37335 mV. Across one tooth of the 12-tooth staggered letdown (83765.1 Pa) it is -0.000197779 V [MODELED].
- Honest seawater check: the charge relaxation time in seawater is 1.275e-10 s [DERIVED], so free charge on a surface bleeds almost instantly; the steady streaming voltage survives only as the balance of streaming current against conduction, and it is small because kappa is large. Matched streaming power in seawater is 2.21199e-08 W [MODELED] (tens of nW). In freshwater at the low laminar drop of 16.032 Pa the voltage is -5.67376e-05 V to -1.13475e-05 V and power is 2.52832e-14 W to 5.05664e-15 W [MODELED].
- Electrode caveat: Ag/AgCl or metal electrodes in seawater carry offset potentials and drift of order mV [ASSUMED], the same size as the 2.37335 mV seawater streaming signal, so streaming potential is a weak flow sensor in seawater. It is a better pressure-drop sensor in low-conductivity water, where the coefficient is -353.902 mV/bar [MODELED].
- Static dampener reading: a grounded conducting rod or wall bleeds surface charge with the relaxation times above. In water it damps static charge by conduction through the liquid itself; its value is ESD control, not power.

### 1.2 Triboelectric charging and bleed in air (039/042) [MODELED]

| Humidity | Surface resistivity, ohm/sq | Leak resistance, ohm | Isolated rod bleed tau, s |
|---|---|---|---|
| dry air 20% RH | 1e+15 | 1e+16 | 50000 |
| normal air 50% RH | 1e+13 | 1e+14 | 500 |
| humid air 80% RH | 1e+10 | 1e+11 | 0.5 |

| Airflow charging case | I_charge, A | Dry 20% RH equilibrium V | Normal 50% RH equilibrium V | Humid 80% RH equilibrium V |
|---|---|---|---|---|
| 039 clean dry air, sparse dust | 1e-14 | 100 | 1 | 0.001 |
| 039 dry air, dusty | 1e-12 | 3000 | 100 | 0.1 |
| 042 droplet laden air | 1e-10 | 3000 | 3000 | 10 |

- Rod capacitance 5e-12 F and corona limit 3000 V [ASSUMED]. An isolated rod in dry air holds charge for 50000 s and can reach hundreds to thousands of volts; in humid air it bleeds in 0.5 s [MODELED].
- A grounded bleed rod through 1e+06 ohm bleeds with tau 5e-06 s [MODELED]. The steady power in that resistor equals the charging current times the rod voltage: at 1e-12 A and 100 V it is 1e-10 W [DERIVED], so triboelectric charge on a passive rod is a static-control and dust signal, not a power source. (The 1 W figure for 1000 V across 1 Mohm applies only while a 1000 V source drives 1 mA, which airflow charging does not.)

### 1.3 MHD voltage across the flow, V = B v d [DERIVED]

Electrode gap 0.02 m, electrode area 0.0006 m2 [ASSUMED]. 064 jet flow 0.0134957 m3/s, jet kinetic power 12763.9 W [DERIVED].

| Medium | B, T | v, m/s | V_oc, V | R_int, ohm | I_sc, A | Matched power, W | Brake pressure, Pa | Brake share of 064 head | 1% speed change, V | SNR of 1% speed change, dB |
|---|---|---|---|---|---|---|---|---|---|---|
| 064 seawater | 0.1 | 42.9583 | 0.0859166 | 6.66667 | 0.0128875 | 0.000276812 | 0.0410222 | 4.08107e-08 | 0.000859166 | 58.6815 |
| 064 seawater | 0.3 | 42.9583 | 0.25775 | 6.66667 | 0.0386625 | 0.00249131 | 0.369199 | 3.67296e-07 | 0.0025775 | 68.224 |
| 064 seawater | 0.5 | 42.9583 | 0.429583 | 6.66667 | 0.0644374 | 0.00692031 | 1.02555 | 1.02027e-06 | 0.00429583 | 72.6609 |
| 064 seawater | 1 | 42.9583 | 0.859166 | 6.66667 | 0.128875 | 0.0276812 | 4.10222 | 4.08107e-06 | 0.00859166 | 78.6815 |
| 064 seawater 12-tooth stage | 0.1 | 12.401 | 0.024802 | 6.66667 | 0.0037203 | 2.30677e-05 | 0.0118421 | 1.1781e-08 | 0.00024802 | 47.8897 |
| 064 seawater 12-tooth stage | 0.3 | 12.401 | 0.074406 | 6.66667 | 0.0111609 | 0.000207609 | 0.106579 | 1.06029e-07 | 0.00074406 | 57.4322 |
| 064 seawater 12-tooth stage | 0.5 | 12.401 | 0.12401 | 6.66667 | 0.0186015 | 0.000576693 | 0.296052 | 2.94526e-07 | 0.0012401 | 61.8691 |
| 064 seawater 12-tooth stage | 1 | 12.401 | 0.24802 | 6.66667 | 0.037203 | 0.00230677 | 1.18421 | 1.1781e-06 | 0.0024802 | 67.8897 |
| 040 freshwater 0.05 S/m | 0.1 | 2 | 0.004 | 666.667 | 6e-06 | 6e-09 | 1.90986e-05 | - | 4e-05 | 32.0412 |
| 040 freshwater 0.05 S/m | 0.3 | 2 | 0.012 | 666.667 | 1.8e-05 | 5.4e-08 | 0.000171887 | - | 0.00012 | 41.5836 |
| 040 freshwater 0.05 S/m | 0.5 | 2 | 0.02 | 666.667 | 3e-05 | 1.5e-07 | 0.000477465 | - | 0.0002 | 46.0206 |
| 040 freshwater 0.05 S/m | 1 | 2 | 0.04 | 666.667 | 6e-05 | 6e-07 | 0.00190986 | - | 0.0004 | 52.0412 |
| 040 freshwater 0.01 S/m | 0.1 | 2 | 0.004 | 3333.33 | 1.2e-06 | 1.2e-09 | 3.81972e-06 | - | 4e-05 | 32.0412 |
| 040 freshwater 0.01 S/m | 0.3 | 2 | 0.012 | 3333.33 | 3.6e-06 | 1.08e-08 | 3.43775e-05 | - | 0.00012 | 41.5836 |
| 040 freshwater 0.01 S/m | 0.5 | 2 | 0.02 | 3333.33 | 6e-06 | 3e-08 | 9.5493e-05 | - | 0.0002 | 46.0206 |
| 040 freshwater 0.01 S/m | 1 | 2 | 0.04 | 3333.33 | 1.2e-05 | 1.2e-07 | 0.000381972 | - | 0.0004 | 52.0412 |

- 064 seawater jet at 0.5 T: V_oc 0.429583 V, matched power 0.00692031 W (mW range), which is 5.42176e-07 of the jet kinetic power [MODELED]. The braking pressure is 1.02555 Pa, 1.02027e-06 of the head, so using the electrodes open-circuit or lightly loaded as a flow sensor barely touches the flow.
- Flow sensing: the MHD voltage is linear in speed, 0.01 V per m/s at 0.5 T, and a 1% speed change is 0.00429583 V, 72.6609 dB over a 1 uV floor [MODELED]. This works with zero added power because the permanent magnet supplies the field.
- Freshwater 040 at 2 m/s gives the same voltage per speed but internal resistance 100 to 500 times higher, so matched power falls to 3e-08 W to 1.5e-07 W at 0.5 T [MODELED]; still usable as a voltage sensor.
- Rectifier caveat: a diode bridge drops about 0.3 V [ASSUMED]; the 064 MHD voltage at 0.5 T is 0.429583 V, so a passive bridge would lose a large share. Sensing should read the DC electrode voltage directly.

### 1.4 Galvanic / sacrificial anode / ICCP rod and seawater battery tie-in on 064 [MODELED]

| Anode | Area, m2 | Drive V | j, A/m2 | I, A | Chemical power V x I, W | Bond-wire harvest limit at 0.05 V drop, W |
|---|---|---|---|---|---|---|
| zinc rod | 0.001 | 0.23 | 0.05 | 5e-05 | 1.15e-05 | 2.5e-06 |
| zinc rod | 0.001 | 0.23 | 0.1 | 0.0001 | 2.3e-05 | 5e-06 |
| zinc rod | 0.001 | 0.23 | 0.5 | 0.0005 | 0.000115 | 2.5e-05 |
| zinc rod | 0.01 | 0.23 | 0.05 | 0.0005 | 0.000115 | 2.5e-05 |
| zinc rod | 0.01 | 0.23 | 0.1 | 0.001 | 0.00023 | 5e-05 |
| zinc rod | 0.01 | 0.23 | 0.5 | 0.005 | 0.00115 | 0.00025 |
| magnesium rod | 0.001 | 0.75 | 0.05 | 5e-05 | 3.75e-05 | 2.5e-06 |
| magnesium rod | 0.001 | 0.75 | 0.1 | 0.0001 | 7.5e-05 | 5e-06 |
| magnesium rod | 0.001 | 0.75 | 0.5 | 0.0005 | 0.000375 | 2.5e-05 |
| magnesium rod | 0.01 | 0.75 | 0.05 | 0.0005 | 0.000375 | 2.5e-05 |
| magnesium rod | 0.01 | 0.75 | 0.1 | 0.001 | 0.00075 | 5e-05 |
| magnesium rod | 0.01 | 0.75 | 0.5 | 0.005 | 0.00375 | 0.00025 |

| Seawater battery cell V | j, A/m2 | Area, m2 | I, A | Power at half load, W |
|---|---|---|---|---|
| 1.2 | 1 | 0.01 | 0.01 | 0.006 |
| 1.2 | 5 | 0.01 | 0.05 | 0.03 |
| 1 | 10 | 0.05 | 0.5 | 0.25 |

- Anode potentials vs Ag/AgCl: zinc -1.03 V, magnesium -1.55 V, protected steel -0.80 V [PUBLISHED typical values]. The sacrificial rod protects the hull; its chemical power (0.00023 W for a 0.01 m2 zinc rod at 0.1 A/m2) goes into protection. Harvesting from the bond wire is limited to 5e-05 W if the bond drop stays within 0.05 V [ASSUMED limit], otherwise protection is reduced.
- ICCP rod: 0.1 A for 1 m2 of steel at 12 V supply uses 1.2 W [MODELED]; it consumes power rather than catching it.
- Seawater battery flushed by ballast flow: 0.006 W to 0.25 W [MODELED] for the small cells listed, chemical energy of the anode, usable for sensors.

### 1.5 Piezo / inductive vortex-shedding rod [MODELED]

Strouhal number 0.2 [PUBLISHED]. Rod modeled as a stiff aluminium cantilever; power is the mean power dissipated in the rod's own damping, y taken as rms tip amplitude. Piezo voltage = g31 x root stress x 0.5 mm patch [ASSUMED g31 0.011 V m/N]; upper bound because the patch is assumed to see the full surface stress.

| Case | v, m/s | Shedding f, Hz | Rod natural f, Hz | F_rms, N | Tip amplitude, m | Root strain | Damped power, W | Electric at 5%, W | Piezo V_rms, V | SNR vs 1 uV, dB |
|---|---|---|---|---|---|---|---|---|---|---|
| 064 seawater jet, 4 mm rod | 42.9583 | 2147.91 | 7018.07 | 37.831 | 0.000126527 | 0.00172028 | 0.436245 | 0.0218123 | 662.309 | 176.421 |
| 064 seawater 12-tooth stage, 4 mm rod | 12.401 | 620.05 | 7018.07 | 3.15259 | 9.63227e-06 | 0.000143357 | 0.000210689 | 1.05345e-05 | 55.1925 | 154.838 |
| 040 freshwater pipe, 6 mm rod | 2 | 66.6667 | 1684.34 | 0.29946 | 2.80631e-06 | 1.00869e-05 | 2.79095e-07 | 1.39548e-08 | 3.88345 | 131.784 |
| 039/042 air duct, 6 mm rod | 10 | 333.333 | 1684.34 | 0.00903 | 8.79306e-08 | 3.04163e-07 | 6.85019e-09 | 3.42509e-10 | 0.117103 | 101.371 |

- No case locks in: shedding stays below the rod natural frequency (ratio 0.306055 for the 064 jet rod) [MODELED], so amplitudes stay small and the rod works as a stiff sensor.
- 064 jet rod: damped power 0.436245 W, electric 0.0218123 W; root strain 0.00172028 is high for a piezo patch (fatigue and depoling risk) [MODELED]. The 4 mm rod blocks 0.2 of the 20 mm bore diameter, so it belongs downstream of the jet, not in the nozzle.
- 040 freshwater: electric 1.39548e-08 W; 039/042 air: electric 3.42509e-10 W [MODELED]. Voltage signals are large against 1 uV, so flow-rate sensing by shedding frequency (f = St v / D) is the real use.

### 1.6 Cavitation acoustic sensing and fouling readout on 064 [MODELED]

Piezo sensitivity -190 dB re 1 V/uPa [ASSUMED]. Acoustic levels [ASSUMED].

| State | p_rms, Pa | Sensor V_rms, V | Level vs flow noise, dB |
|---|---|---|---|
| non cavitating flow noise | 10 | 0.00316228 | 0 |
| incipient cavitation | 300 | 0.0948683 | 29.5424 |
| developed cavitation | 3000 | 0.948683 | 49.5424 |

Fouling readout from MHD electrodes at 0.5 T, open-circuit 0.429583 V, internal resistance 6.66667 ohm, load equal to clean internal resistance:

| Electrode state | Film R / R_int | Load voltage, V | Change vs clean, dB |
|---|---|---|---|
| clean | 0 | 0.214791 | 0 |
| light biofilm | 0.2 | 0.195265 | -0.827854 |
| heavy fouling | 1 | 0.143194 | -3.52183 |
| scaled | 3 | 0.0859166 | -7.9588 |

- Cavitation onset raises the piezo rod signal by 29.5424 dB and developed cavitation by 49.5424 dB over flow noise [MODELED, assumed levels]. This gives a live check on whether the staggered teeth are keeping sigma up.
- Fouling on the MHD electrodes lowers the loaded voltage by -0.827854 dB (light biofilm) to -7.9588 dB (scaled) [MODELED]. Comparing loaded and open-circuit readings separates fouling from speed change, because open-circuit voltage does not depend on film resistance.

## 2. AC/DC damping and harvesting rod (051 mounts and 063 enclosures)

Voice coil Bl 8 T m, coil 6 ohm, suspended mass 2 kg, mount natural frequency 10 Hz [ASSUMED].

| Damper | c, N s/m | Damping ratio zeta |
|---|---|---|
| Passive mount | 5.02655 | 0.02 |
| Voice coil, matched load | 5.33333 | 0.0212207 |
| Voice coil, shorted | 10.6667 | 0.0424413 |
| Shorted voice coil plus passive | 15.6932 | 0.0624413 |
| Eddy-current conducting rod (order of magnitude) | 29 | 0.115387 |

- The shorted voice coil adds zeta 0.0424413 to the passive 0.02, total 0.0624413 [MODELED]. The eddy rod estimate uses c = sigma t B^2 A_pole with copper sigma 5.8e+07 S/m [PUBLISHED], wall 0.002 m, pole area 0.001 m2, B 0.5 T [ASSUMED]; it is frictionless and needs no wiring, but turns motion into heat only.

### 2.1 Regenerative power from base vibration [MODELED]

Relative velocity taken equal to base velocity (above resonance) [ASSUMED]. Matched-load power = (Bl v_rms)^2 / (4 R).

| Base amplitude | f, Hz | v_rms, m/s | V_rms, V | V_peak, V | Matched-load power, W | Shorted heat, W | Peak above 0.3 V rectifier drop |
|---|---|---|---|---|---|---|---|
| 1e-06 m | 1 | 4.44288e-06 | 3.55431e-05 | 5.02655e-05 | 5.26379e-11 | 2.10552e-10 | no |
| 1e-06 m | 5 | 2.22144e-05 | 0.000177715 | 0.000251327 | 1.31595e-09 | 5.26379e-09 | no |
| 1e-06 m | 10 | 4.44288e-05 | 0.000355431 | 0.000502655 | 5.26379e-09 | 2.10552e-08 | no |
| 1e-06 m | 20 | 8.88577e-05 | 0.000710861 | 0.00100531 | 2.10552e-08 | 8.42206e-08 | no |
| 1e-06 m | 50 | 0.000222144 | 0.00177715 | 0.00251327 | 1.31595e-07 | 5.26379e-07 | no |
| 0.0001 m | 1 | 0.000444288 | 0.00355431 | 0.00502655 | 5.26379e-07 | 2.10552e-06 | no |
| 0.0001 m | 5 | 0.00222144 | 0.0177715 | 0.0251327 | 1.31595e-05 | 5.26379e-05 | no |
| 0.0001 m | 10 | 0.00444288 | 0.0355431 | 0.0502655 | 5.26379e-05 | 0.000210552 | no |
| 0.0001 m | 20 | 0.00888577 | 0.0710861 | 0.100531 | 0.000210552 | 0.000842206 | no |
| 0.0001 m | 50 | 0.0222144 | 0.177715 | 0.251327 | 0.00131595 | 0.00526379 | no |
| 0.001 m | 1 | 0.00444288 | 0.0355431 | 0.0502655 | 5.26379e-05 | 0.000210552 | no |
| 0.001 m | 5 | 0.0222144 | 0.177715 | 0.251327 | 0.00131595 | 0.00526379 | no |
| 0.001 m | 10 | 0.0444288 | 0.355431 | 0.502655 | 0.00526379 | 0.0210552 | yes |
| 0.001 m | 20 | 0.0888577 | 0.710861 | 1.00531 | 0.0210552 | 0.0842206 | yes |
| 0.001 m | 50 | 0.222144 | 1.77715 | 2.51327 | 0.131595 | 0.526379 | yes |
| 0.005 m | 1 | 0.0222144 | 0.177715 | 0.251327 | 0.00131595 | 0.00526379 | no |
| 0.005 m | 5 | 0.111072 | 0.888577 | 1.25664 | 0.0328987 | 0.131595 | yes |
| 0.005 m | 10 | 0.222144 | 1.77715 | 2.51327 | 0.131595 | 0.526379 | yes |
| 0.005 m | 20 | 0.444288 | 3.55431 | 5.02655 | 0.526379 | 2.10552 | yes |
| 0.005 m | 50 | 1.11072 | 8.88577 | 12.5664 | 3.28987 | 13.1595 | yes |

- 1 um: 5.26379e-11 W at 1 Hz to 1.31595e-07 W at 50 Hz (pW to nW) [MODELED].
- 100 um: 5.26379e-07 W at 1 Hz to 0.00131595 W at 50 Hz (uW to mW) [MODELED].
- 1 mm: 5.26379e-05 W at 1 Hz to 0.131595 W at 50 Hz (uW to about 0.13 W); 5 mm at 50 Hz reaches 3.28987 W [MODELED].
- Honest limits: micro-vibration gives nW to uW, enough for a self-powered vibration sensor or for passive damping, not for main loads. Only mm-scale motion at tens of Hz gives mW to W. Below a 0.3 V peak the diode bridge does not conduct, so DC harvesting needs a boost or active rectifier; the AC voltage itself still serves as a sensor signal.

### 2.2 Eddy-current rod heat dissipation [MODELED]

| Base amplitude | f, Hz | Heat dissipated, W |
|---|---|---|
| 1e-06 m | 1 | 5.72437e-10 |
| 1e-06 m | 10 | 5.72437e-08 |
| 1e-06 m | 50 | 1.43109e-06 |
| 0.0001 m | 1 | 5.72437e-06 |
| 0.0001 m | 10 | 0.000572437 |
| 0.0001 m | 50 | 0.0143109 |
| 0.001 m | 1 | 0.000572437 |
| 0.001 m | 10 | 0.0572437 |
| 0.001 m | 50 | 1.43109 |

### 2.3 Electrostatic / AC-DC charge-bleed rod inside 063 [MODELED]

Dust particle 1e-05 m, weight 1.02695e-11 N [DERIVED]; charge from the Pauthenier saturation limit for a conducting sphere [DERIVED formula].

| Charged surface, V | Gap, m | Field, V/m | Dust charge, C | Electric force, N | Electric / gravity |
|---|---|---|---|---|---|
| 100 | 0.01 | 10000 | 8.34488e-17 | 8.34488e-13 | 0.0812588 |
| 1000 | 0.01 | 100000 | 8.34488e-16 | 8.34488e-11 | 8.12588 |
| 5000 | 0.01 | 500000 | 4.17244e-15 | 2.08622e-09 | 203.147 |

| Bleed path | R, ohm | C, F | tau, s | Time to 1% charge, s |
|---|---|---|---|---|
| isolated optic, dry | 1e+16 | 2e-12 | 20000 | 92103.4 |
| isolated optic, humid | 1e+11 | 2e-12 | 0.2 | 0.921034 |
| antistatic bleed path 1 Gohm | 1e+09 | 2e-12 | 0.002 | 0.00921034 |
| bleed rod 1 Mohm to ground | 1e+06 | 2e-12 | 2e-06 | 9.21034e-06 |

- At 100 V across 0.01 m the electric force on 10 um dust is 0.0812588 of its weight; at 1000 V it is 8.12588 times its weight and at 5000 V 203.147 times [MODELED]. So charged optics pull dust in, and dust on optics adds scatter.
- An isolated optic in dry air holds charge with tau 20000 s; a bleed rod at 1 Mohm to ground drops tau to 2e-06 s, time to 1% charge 9.21034e-06 s [MODELED]. The rod should sit outside the optical path and be finished black so it does not add stray reflections.

## 3. What the collector / AC-DC rod can actually be used for

| Rank | Use | Where | Modeled signal or effect | Harvested power | Honest limit |
|---|---|---|---|---|---|
| 1 | Live self-powered cavitation and flow sensor | 064 seawater jet and staged teeth, 040 pipes | MHD 0.429583 V at 0.5 T, 1% speed change 0.00429583 V; cavitation +29.5424 dB on piezo rod; shedding frequency gives flow | MHD 0.00692031 W; vortex rod electric 0.0218123 W in the jet, 1.39548e-08 W in 040 | Streaming potential only mV in seawater; electrode drift; piezo strain high in the jet |
| 2 | ESD and optical dust-control bleed rod | 063 enclosures, 039 air paths | Bleed tau 2e-06 s vs 20000 s isolated dry; dust force up to 203.147 times weight at 5000 V | about 1e-10 W from triboelectric charging | Must sit out of the beam and be black; dry air holds charge longest without it |
| 3 | Cathodic corrosion protection and seawater-battery electrode tie-in | 064 hull and ballast | Zinc drive 0.23 V, magnesium 0.75 V | Bond harvest 5e-05 W; battery 0.006 W to 0.25 W | Chemical energy, anode consumed; ICCP uses 1.2 W |
| 4 | Regenerative eddy-current / voice-coil damper and vibration sensor | 051 mounts | zeta 0.02 passive to 0.0624413 with shorted coil; eddy rod zeta 0.115387 | 1 um: pW to nW; 100 um: uW to mW; 1 mm: up to 0.131595 W at 50 Hz | Micro-vibration power too small for main loads; rectifier drop below 0.3 V peak |

Where harvested power is too small to run main loads: streaming potential (pW to tens of nW), triboelectric air charging (about 1e-10 W steady), bond-wire harvest from sacrificial anodes (uW), and micro-vibration regeneration (nW to uW). The useful outputs are signals (flow, cavitation, fouling, vibration), static control, corrosion protection, and damping.

## 4. 064 hull surface and core textures at 100 m 

Inputs: seawater nu 1.19e-06 m2/s [PUBLISHED approx], rho 1025 kg/m3, gauge pressure at 100 m 1.00518e+06 Pa, absolute 1.10651e+06 Pa [DERIVED]. Hull cases: 10 m at 2.5 m/s and 100 m at 5 m/s, same as the earlier dimple hull bound. Skin friction Cf0 from the ITTC-57 line; roughness allowance dCf = (105 (ks/L)^(1/3) - 0.64) x 1e-3 with ks equal to texture depth (upper bound) [PUBLISHED formulas].

### 4.1 Open wet hexcomb bowls vs circular dimples vs smooth hull [MODELED]

Coverage weighting is linear in the area that has cavities [ASSUMED]. Maximum circular dimple packing 0.9069 [DERIVED].

| L, m | U, m/s | Re | Texture | Depth, mm | Coverage | Penalty, full upper bound | Penalty, coverage weighted |
|---|---|---|---|---|---|---|---|
| 10 | 2.5 | 2.10084e+07 | circular dimples, spaced (coverage 0.5) | 0.1 | 0.5 | 0.612696 | 0.306348 |
| 10 | 2.5 | 2.10084e+07 | circular dimples, close packed | 0.1 | 0.9069 | 0.612696 | 0.555654 |
| 10 | 2.5 | 2.10084e+07 | hexcomb bowls, tiled (coverage 0.9) | 0.1 | 0.9 | 0.612696 | 0.551427 |
| 10 | 2.5 | 2.10084e+07 | circular dimples, spaced (coverage 0.5) | 0.25 | 0.5 | 0.917905 | 0.458953 |
| 10 | 2.5 | 2.10084e+07 | circular dimples, close packed | 0.25 | 0.9069 | 0.917905 | 0.832448 |
| 10 | 2.5 | 2.10084e+07 | hexcomb bowls, tiled (coverage 0.9) | 0.25 | 0.9 | 0.917905 | 0.826115 |
| 10 | 2.5 | 2.10084e+07 | circular dimples, spaced (coverage 0.5) | 0.5 | 0.5 | 1.21932 | 0.60966 |
| 10 | 2.5 | 2.10084e+07 | circular dimples, close packed | 0.5 | 0.9069 | 1.21932 | 1.1058 |
| 10 | 2.5 | 2.10084e+07 | hexcomb bowls, tiled (coverage 0.9) | 0.5 | 0.9 | 1.21932 | 1.09739 |
| 10 | 2.5 | 2.10084e+07 | circular dimples, spaced (coverage 0.5) | 1 | 0.5 | 1.59908 | 0.799539 |
| 10 | 2.5 | 2.10084e+07 | circular dimples, close packed | 1 | 0.9069 | 1.59908 | 1.4502 |
| 10 | 2.5 | 2.10084e+07 | hexcomb bowls, tiled (coverage 0.9) | 1 | 0.9 | 1.59908 | 1.43917 |
| 100 | 5 | 4.20168e+08 | circular dimples, spaced (coverage 0.5) | 0.1 | 0.5 | 0.239821 | 0.119911 |
| 100 | 5 | 4.20168e+08 | circular dimples, close packed | 0.1 | 0.9069 | 0.239821 | 0.217494 |
| 100 | 5 | 4.20168e+08 | hexcomb bowls, tiled (coverage 0.9) | 0.1 | 0.9 | 0.239821 | 0.215839 |
| 100 | 5 | 4.20168e+08 | circular dimples, spaced (coverage 0.5) | 0.25 | 0.5 | 0.45921 | 0.229605 |
| 100 | 5 | 4.20168e+08 | circular dimples, close packed | 0.25 | 0.9069 | 0.45921 | 0.416458 |
| 100 | 5 | 4.20168e+08 | hexcomb bowls, tiled (coverage 0.9) | 0.25 | 0.9 | 0.45921 | 0.413289 |
| 100 | 5 | 4.20168e+08 | circular dimples, spaced (coverage 0.5) | 0.5 | 0.5 | 0.675872 | 0.337936 |
| 100 | 5 | 4.20168e+08 | circular dimples, close packed | 0.5 | 0.9069 | 0.675872 | 0.612948 |
| 100 | 5 | 4.20168e+08 | hexcomb bowls, tiled (coverage 0.9) | 0.5 | 0.9 | 0.675872 | 0.608284 |
| 100 | 5 | 4.20168e+08 | circular dimples, spaced (coverage 0.5) | 1 | 0.5 | 0.948848 | 0.474424 |
| 100 | 5 | 4.20168e+08 | circular dimples, close packed | 1 | 0.9069 | 0.948848 | 0.86051 |
| 100 | 5 | 4.20168e+08 | hexcomb bowls, tiled (coverage 0.9) | 1 | 0.9 | 0.948848 | 0.853963 |

Extra wetted area of cavity walls divided by plan area: depth/width 0.1 gives 0.4, depth/width 0.25 gives 1, depth/width 0.5 gives 2 [DERIVED]; the same for circular and hexagonal bowls at equal depth over width.

Christmascene-like stepped hexagonal bowls (tiered), 0.25 mm per tier [ASSUMED]:

| L, m | Tiers | Effective depth, mm | Penalty, full bound | Penalty, coverage 0.9 |
|---|---|---|---|---|
| 10 | 1 | 0.25 | 0.917905 | 0.826115 |
| 10 | 2 | 0.5 | 1.21932 | 1.09739 |
| 10 | 4 | 1 | 1.59908 | 1.43917 |
| 100 | 1 | 0.25 | 0.45921 | 0.413289 |
| 100 | 2 | 0.5 | 0.675872 | 0.608284 |
| 100 | 4 | 1 | 0.948848 | 0.853963 |

- Open cavities on a streamlined hull add skin friction. At Re 2.10084e+07 (10 m hull), 0.1 mm deep hexcomb bowls cost 0.551427 extra Cf coverage-weighted (0.612696 full bound), and close-packed circular dimples 0.555654 [MODELED]. Hex and circular bowls of equal depth behave nearly the same in this bound; the hex shape does not remove the roughness penalty.
- Stepped Christmascene-like bowls get deeper with each tier, so the penalty rises: 4 tiers on the 10 m hull 1.59908 full bound [MODELED]. The stepped-tier geometry is an optical light trap; as a wet outer hull texture it acts as roughness.
- These are roughness upper bounds with depth as ks; real shallow bowls may sit below the bound. Needs a towing-tank or CFD point.

### 4.2 Superhydrophobic air layer (plastron) in hexcomb bowls at 100 m [MODELED]

Surface tension 0.0728 N/m [PUBLISHED], contact angle 120 deg [ASSUMED]. Breakthrough pressure of a circular pore dp = -4 sigma cos(theta) / d [DERIVED formula].

| Pore width, um | Breakthrough pressure, Pa | Holds against 100 m gauge pressure | Margin |
|---|---|---|---|
| 100 | 1456 | no | 0.00144849 |
| 10 | 14560 | no | 0.0144849 |
| 1 | 145600 | no | 0.144849 |
| 0.5 | 291200 | no | 0.289699 |
| 0.2 | 728000 | no | 0.724247 |
| 0.1 | 1.456e+06 | yes | 1.44849 |

| Plastron thickness at surface, um | Compressed thickness at 100 m, um | Gas, mol/m2 | Dissolution flux, mol/m2/s | Time to dissolve, s |
|---|---|---|---|---|
| 10 | 0.91572 | 0.000415712 | 0.000309516 | 1.34311 |
| 50 | 4.5786 | 0.00207856 | 0.000309516 | 6.71553 |
| 200 | 18.3144 | 0.00831424 | 0.000309516 | 26.8621 |

- Largest pore that holds the 100 m gauge pressure: 0.144849 um [DERIVED]. Macro hexcomb bowls (mm to cm) and ordinary micro textures of 1 um and up are flooded by the hydrostatic pressure; only sub-micrometre pores hold the meniscus.
- Compression: a plastron sealed at the surface shrinks to 0.091572 of its thickness at 100 m absolute pressure [DERIVED].
- Dissolution: with bulk water near 1 atm gas equilibrium, a compressed 50 um surface plastron dissolves in about 6.71553 s, 200 um in 26.8621 s [MODELED, diffusion layer 50 um ASSUMED]. So an air layer is not credited for drag reduction at 100 m depth; any slip benefit would need continuous gas supply or would be limited to near-surface operation.

### 4.3 Streamwise Christmascene-like micro-riblets (V-grooves, s+ about 15) [MODELED]

| L, m | U, m/s | Re | u_tau, m/s | Spacing s+ 10, um | Spacing s+ 15, um | Spacing s+ 20, um | Drag reduction | Cf with riblets |
|---|---|---|---|---|---|---|---|---|
| 10 | 2.5 | 2.10084e+07 | 0.0909596 | 130.827 | 196.241 | 261.655 | 0.05 | 0.00251519 |
| 10 | 2.5 | 2.10084e+07 | 0.0909596 | 130.827 | 196.241 | 261.655 | 0.08 | 0.00243576 |
| 10 | 2.5 | 2.10084e+07 | 0.0909596 | 130.827 | 196.241 | 261.655 | 0.1 | 0.00238281 |
| 100 | 5 | 4.20168e+08 | 0.146185 | 81.4036 | 122.105 | 162.807 | 0.05 | 0.00162413 |
| 100 | 5 | 4.20168e+08 | 0.146185 | 81.4036 | 122.105 | 162.807 | 0.08 | 0.00157284 |
| 100 | 5 | 4.20168e+08 | 0.146185 | 81.4036 | 122.105 | 162.807 | 0.1 | 0.00153865 |

- Optimum spacing s+ about 15 is 196.241 um on the 10 m hull and 122.105 um on the 100 m hull [DERIVED]. Published turbulent skin-friction reduction for optimized riblets is about 5% to 10% [PUBLISHED range, sources not opened in this run], giving Cf 0.00251519 to 0.00238281 on the 10 m hull [MODELED].
- Limits: riblets work only when aligned with the flow, lose benefit when fouled or coated, and the 5% to 10% range is for clean laboratory or flight surfaces. This is the only outer-surface texture in this section that lowers drag.

### 4.4 Internal hexcomb sandwich core under 10 bar external pressure [MODELED]

Solid reference: long-cylinder elastic buckling p = E / (4 (1 - nu^2)) (t/R)^3 [PUBLISHED formula], hull radius 1 m, design pressure 3 x gauge [ASSUMED safety factor]. Sandwich bending stiffness D = E tf d^2 / 2(1 - nu^2) + 2 E tf^3 / 12(1 - nu^2); buckling scaled by D ratio [ASSUMED scaling]. Core relative density 0.05 [ASSUMED]. Face wrinkling, core shear and ring frames are not included.

| Material | Solid t, m | Solid mass, kg/m2 | Face, mm | Core, mm | Sandwich mass, kg/m2 | Mass ratio | Stiffness ratio | Stiffness per mass ratio | Reaches solid stiffness |
|---|---|---|---|---|---|---|---|---|---|
| steel | 0.0380025 | 298.32 | 2 | 20 | 39.25 | 0.13157 | 0.106117 | 0.806541 | no |
| steel | 0.0380025 | 298.32 | 2 | 40 | 47.1 | 0.157884 | 0.385985 | 2.44474 | no |
| steel | 0.0380025 | 298.32 | 2 | 60 | 54.95 | 0.184198 | 0.840772 | 4.56449 | no |
| steel | 0.0380025 | 298.32 | 2 | 80 | 62.8 | 0.210512 | 1.47048 | 6.98522 | yes |
| steel | 0.0380025 | 298.32 | 2 | 100 | 70.65 | 0.236826 | 2.2751 | 9.60661 | yes |
| steel | 0.0380025 | 298.32 | 2 | 120 | 78.5 | 0.26314 | 3.25464 | 12.3684 | yes |
| steel | 0.0380025 | 298.32 | 3 | 20 | 54.95 | 0.184198 | 0.174481 | 0.947243 | no |
| steel | 0.0380025 | 298.32 | 3 | 40 | 62.8 | 0.210512 | 0.607402 | 2.88535 | no |
| steel | 0.0380025 | 298.32 | 3 | 60 | 70.65 | 0.236826 | 1.3027 | 5.50066 | yes |
| steel | 0.0380025 | 298.32 | 3 | 80 | 78.5 | 0.26314 | 2.26038 | 8.59 | yes |
| steel | 0.0380025 | 298.32 | 3 | 100 | 86.35 | 0.289454 | 3.48043 | 12.0241 | yes |
| steel | 0.0380025 | 298.32 | 3 | 120 | 94.2 | 0.315769 | 4.96286 | 15.7168 | yes |
| steel | 0.0380025 | 298.32 | 4 | 20 | 70.65 | 0.236826 | 0.254214 | 1.07342 | no |
| steel | 0.0380025 | 298.32 | 4 | 40 | 78.5 | 0.26314 | 0.848934 | 3.22616 | no |
| steel | 0.0380025 | 298.32 | 4 | 60 | 86.35 | 0.289454 | 1.79349 | 6.19611 | yes |
| steel | 0.0380025 | 298.32 | 4 | 80 | 94.2 | 0.315769 | 3.08788 | 9.77894 | yes |
| steel | 0.0380025 | 298.32 | 4 | 100 | 102.05 | 0.342083 | 4.73211 | 13.8332 | yes |
| steel | 0.0380025 | 298.32 | 4 | 120 | 109.9 | 0.368397 | 6.72617 | 18.258 | yes |
| CFRP | 0.0539249 | 86.2799 | 2 | 20 | 8 | 0.0927215 | 0.0371409 | 0.400564 | no |
| CFRP | 0.0539249 | 86.2799 | 2 | 40 | 9.6 | 0.111266 | 0.135095 | 1.21416 | no |
| CFRP | 0.0539249 | 86.2799 | 2 | 60 | 11.2 | 0.12981 | 0.29427 | 2.26693 | no |
| CFRP | 0.0539249 | 86.2799 | 2 | 80 | 12.8 | 0.148354 | 0.514667 | 3.46917 | no |
| CFRP | 0.0539249 | 86.2799 | 2 | 100 | 14.4 | 0.166899 | 0.796284 | 4.77106 | no |
| CFRP | 0.0539249 | 86.2799 | 2 | 120 | 16 | 0.185443 | 1.13912 | 6.14272 | yes |
| CFRP | 0.0539249 | 86.2799 | 3 | 20 | 11.2 | 0.12981 | 0.0610682 | 0.470443 | no |
| CFRP | 0.0539249 | 86.2799 | 3 | 40 | 12.8 | 0.148354 | 0.212591 | 1.43299 | no |
| CFRP | 0.0539249 | 86.2799 | 3 | 60 | 14.4 | 0.166899 | 0.455945 | 2.73187 | no |
| CFRP | 0.0539249 | 86.2799 | 3 | 80 | 16 | 0.185443 | 0.791131 | 4.26617 | no |
| CFRP | 0.0539249 | 86.2799 | 3 | 100 | 17.6 | 0.203987 | 1.21815 | 5.9717 | yes |
| CFRP | 0.0539249 | 86.2799 | 3 | 120 | 19.2 | 0.222532 | 1.737 | 7.80563 | yes |
| CFRP | 0.0539249 | 86.2799 | 4 | 20 | 14.4 | 0.166899 | 0.0889749 | 0.533107 | no |
| CFRP | 0.0539249 | 86.2799 | 4 | 40 | 16 | 0.185443 | 0.297127 | 1.60226 | no |
| CFRP | 0.0539249 | 86.2799 | 4 | 60 | 17.6 | 0.203987 | 0.627722 | 3.07726 | no |
| CFRP | 0.0539249 | 86.2799 | 4 | 80 | 19.2 | 0.222532 | 1.08076 | 4.85666 | yes |
| CFRP | 0.0539249 | 86.2799 | 4 | 100 | 20.8 | 0.241076 | 1.65624 | 6.8702 | yes |
| CFRP | 0.0539249 | 86.2799 | 4 | 120 | 22.4 | 0.25962 | 2.35416 | 9.06771 | yes |

### 4.5 Wave-slap breakdown, roll and heave stability, and displacement  [MODELED]

Wave height 1 m, period 5 s [ASSUMED]; mean wave energy 1256.48 J/m2 [DERIVED]; orbital velocity 0.628319 m/s, slap pressure estimate 202.327 Pa [DERIVED]. Dissipated fractions [ASSUMED].

| Waterline surface | Dissipated fraction | Energy dissipated, J/m2 | Remaining fraction |
|---|---|---|---|
| smooth topside | 0.05 | 62.8239 | 0.95 |
| open bowled hexcomb collar | 0.35 | 439.767 | 0.65 |
| baffled hexcomb collar | 0.5 | 628.239 | 0.5 |

| Roll case | Cd | Peak moment, N m | Energy per roll cycle, J |
|---|---|---|---|
| no collar | 0 | 0 | 0 |
| plain collar | 2 | 142.001 | 63.1115 |
| baffled hexcomb collar | 3 | 213.001 | 94.6672 |

| Heave case | Cd | Peak force, N | Energy per cycle, J |
|---|---|---|---|
| plain collar | 2 | 242.792 | 185.48 |
| baffled hexcomb collar | 3 | 364.188 | 278.219 |

Forward-speed drag at 2.5 m/s; hull friction reference 508.83 N for 60 m2 wetted area [MODELED]:

| Collar case | Cd | Frontal area, m2 | Drag, N | Power, W | Share of hull friction |
|---|---|---|---|---|---|
| collar frontal drag, plain | 1 | 0.6 | 1921.88 | 4804.69 | 3.77705 |
| collar frontal drag, baffled | 1.3 | 0.6 | 2498.44 | 6246.09 | 4.91016 |
| collar at waterline, half submerged | 1 | 0.3 | 960.938 | 2402.34 | 1.88852 |
| retractable collar, stowed | 0.05 | 0.6 | 96.0938 | 240.234 | 0.188852 |

Displacement margin, lightest sandwich in the sweep that reaches the solid reference stiffness, 60 m2 hull area [ASSUMED]:

| Material | Face, mm | Core, mm | Stiffness ratio | Solid mass, kg/m2 | Sandwich mass, kg/m2 | Mass saved, kg/m2 | Mass saved, kg | Extra buoyancy volume, m3 |
|---|---|---|---|---|---|---|---|---|
| steel | 2 | 80 | 1.47048 | 298.32 | 62.8 | 235.52 | 14131.2 | 13.7865 |
| CFRP | 2 | 120 | 1.13912 | 86.2799 | 16 | 70.2799 | 4216.79 | 4.11395 |

- Wave slap: on the assumed fractions, a bowled hexcomb collar at the waterline dissipates 439.767 J/m2 and a baffled collar 628.239 J/m2 of the 1256.48 J/m2 wave energy, vs 62.8239 J/m2 for a smooth topside [MODELED]. The fractions are picked inputs; treat the ranking as a hypothesis to test.
- Stability: the baffled collar dissipates 94.6672 J per roll cycle vs 63.1115 J plain, and 278.219 J per heave cycle vs 185.48 J plain [MODELED].
- Drag penalty: a collar left fully submerged adds 1921.88 N plain or 2498.44 N baffled, 3.77705 to 4.91016 of the hull friction reference; half submerged 1.88852; stowed retractable collar 0.188852 [MODELED]. So the collar helps most at the surface at low speed or station keeping, and should fold or sit at the waterline when running submerged.
- Strength and displacement: the internal hexcomb core sits under a smooth or riblet outer skin, so it adds stiffness without outer roughness. The lightest steel sandwich reaching the solid stiffness (2 mm faces, 80 mm core) saves 235.52 kg/m2, 14131.2 kg on 60 m2, about 13.7865 m3 of buoyancy margin [MODELED]. CFRP needs 2 mm faces and 120 mm core to reach its solid reference and saves 70.2799 kg/m2 [MODELED]. The solid reference is a thick unstiffened tube; a ring-stiffened solid hull is lighter than this reference, so the savings against real practice are smaller and need a stiffener comparison.

## 5. Leftovers to watch

1. Seawater streaming signal -0.00237335 V sits near electrode offset drift; test with differential electrodes and flow reversal.
2. MHD electrode fouling readout depends on film resistance ratios that are assumed; measure clean vs fouled electrodes.
3. Piezo root strain 0.00172028 on the 064 jet rod is high; try a shorter or thicker rod downstream of the jet.
4. Eddy-rod damping coefficient is an order-of-magnitude estimate; geometry factor not modeled.
5. Open-cavity hull penalties are roughness upper bounds; shallow bowls may be lower.
6. Plastron dissolution uses an assumed 50 um diffusion layer and 1 atm bulk equilibrium.
7. Sandwich scaling ignores face wrinkling, core shear, ring frames and the buoyant volume the thicker sandwich occupies.
8. Wave collar dissipation fractions and drag coefficients are assumed.

Deterministic script (fixed constants, no randomness). sims/run_all.sh runs the sim and builds this report; sims/verify_twice.sh runs the full set twice and compares SHA-256 of the results file and this report. Verified hashes are in CHECKSUMS.txt and VERIFY-2RUN.txt. Hygiene scan (dashes, verdict words, private terms) is in sims/hygiene_check.py.
