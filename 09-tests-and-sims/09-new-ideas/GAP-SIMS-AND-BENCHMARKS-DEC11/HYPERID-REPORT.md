# HYPERID: ALL-IN-ONE FLUID OR GEL WITH VORTEX, RADIO-FREQUENCY DRIVE AND READOUT - physics limits and honest status of the open points

Run: Fri Dec 11, 2026, PT (America/Los_Angeles). Public physics and published figures only. No claim work and no claim text. Nothing was built, bench-tested, filed, sent or posted. Existing packets and master files were read only.
Tags: [PUBLISHED] = figure printed by a source named below; [DERIVED] = arithmetic on published relations; [MODELED] = output of the sim in this folder; [ASSUMED] = input chosen for a sweep. No measured or published value is rounded; computed values are printed to 5 significant digits (full values are in results/).
Script: sims/hyperid_fluid_sim.py. Numbers: results/hyperid_results.json. Row source: the words of Dec 4, 6 and 8, 2026 as logged in the unfiled inventory (fluid or gel that is the material and the computer, in a shaped container, vortex, pressure container, radio waves, magnets). noted the owner forgot how the power part is done; that stays open.

## 1. Findings in brief (hard limits first)

1. **No new substance is made or measured here.** Every number below is a public relation applied to public material constants. The fluid is a model fluid (water, tap water, seawater, FC-72, a mineral-oil class, a hydrogel-like gel), not the material.
2. **Radio-frequency drive of a polar fluid is heating first.** Pure water at 2.45 GHz has relative permittivity 78.583 and loss tangent 0.134 [MODELED from the published Debye fit: static 80.1, relaxation 9.36 ps, high-frequency limit about 5.5 [PUBLISHED, Kaatze]], power penetration depth 0.016431 m and in-medium wavelength 0.013773 m. At a field of 100,000 V/m it heats at 3438.2 K/s [MODELED]. A cylinder of 0.15 m radius and 0.30 m height [ASSUMED] holds 64934 half-wavelength cubes of that wave, and only 0.39017 of the volume lies within two power depths of the side wall (end caps ignored) [MODELED], so the interior of a water-class fluid is not reached by a 2.45 GHz field.
3. **Non-polar fluids are nearly transparent to radio waves.** FC-72 [PUBLISHED: relative permittivity 1.75, dissipation factor below 0.0003 at 1 kHz; held flat to higher frequency as an [ASSUMED] extrapolation] has a power depth of 49.072 m at 2.45 GHz and 1202.3 m at 100 MHz [MODELED]. Low loss means the field passes through but also that the fluid barely couples to it; coupling would need dispersed particles or a polar component, which are not modeled.
4. **Conducting fluids shield induction.** Seawater at 1 MHz has a skin depth of 0.25165 m and the liquid metal Galinstan [PUBLISHED conductivity about 3.46e6 S/m] 0.00027057 m [MODELED]. A 0.1 m container is therefore shielded for fields of 1 MHz and above.
5. **Vortices are short-lived without constant drive.** A water column of radius 0.05 m loses its swirl with a viscous time of 430.83 s; radius 0.01 m 17.233 s; radius 0.15 m 3877.5 s [MODELED, Bessel first-zero decay]. Spin-up of a 0.30 m column takes 299.49, 94.707 and 29.949 s at 1, 10 and 100 rad/s [MODELED, Greenspan time]. Taylor-Couette instability (Taylor number 1708 [PUBLISHED], gap 5 mm, inner radius 45 mm [ASSUMED]) starts at 0.55291 rad/s (5.2799 rpm) in water, 0.20939 rad/s in FC-72 and 5.5104 rad/s in the 10 cSt oil class [MODELED].
6. **A yield-stress gel resists the swirl.** With wall shear estimated from water viscosity (0.009014 Pa at 1 rad/s [DERIVED]), a gel with yield stress 0.143 Pa (the value used in an existing packet [PUBLISHED, abstract only]) flows only at 100 rad/s; gels of 1, 10 and 100 Pa do not flow at any of 1, 10 or 100 rad/s [MODELED]. A gel hyperid therefore needs either a much higher drive, a lower yield stress, or no bulk swirl.
7. **Fluid logic is far slower and less dense than chips.** Published microfluidic bubble logic switches at 803 Hz [PUBLISHED]; a pneumatic microfluidic ring oscillator at 22.1 Hz [PUBLISHED]. One HBM3E stack moves 9420800000000 bit/s (1.1776 TB/s [PUBLISHED: 9.2 Gbit/s per pin x 1024 pins about 1.18 TB/s]), which is 11732000000 times the 803 Hz switch rate [DERIVED]. A sound crossing of 1 mm of water takes 6.7568e-7 s (1,480,000 Hz ceiling [DERIVED at 1480 m/s]); heat diffuses across 1 mm of water in 6.993 s [DERIVED]. The honest role is a hybrid: fluid for transport, cooling and slow state, chips for fast logic.
8. **A radio readout channel is bandwidth-limited.** One 1 GHz channel at 30 dB signal-to-noise ratio carries at most 9967200000 bit/s (Shannon [DERIVED]); matching one HBM3E stack needs 945.18 such independent channels [DERIVED]. In one container they would share the same medium and the same loss, which the sim does not model.
9. **Pressure containment is cheap in steel at these pressures.** Water in a 0.15 m radius S355 shell with safety factor 1.5 [ASSUMED] needs 0.6338 mm at 1 MPa, 6.338 mm at 10 MPa and 63.38 mm at 100 MPa [MODELED]; water compresses by 0.45455 percent at 10 MPa, storing 0.022727 kJ per litre [MODELED].
10. **Quantized-vortex helium needs a cryostat.** He-4 has a lambda point of 2.1768 K and a circulation quantum of 9.96930259147517e-8 m2/s [PUBLISHED 9.97e-8; modeled 9.96930259147517e-8]. Swirl speed at 1 um from a vortex line is 0.015867 m/s and at 100 um 0.00015867 m/s [MODELED]. This is not a room-temperature fluid.
11. **Bit-density references.** Landauer limit at 300 K: 2.871e-21 J per bit [DERIVED]; DNA storage record 215 PB per gram (Erlich and Zielinski 2017 [PUBLISHED]), i.e. 1.72e18 bits per gram [DERIVED]. Molecular storage is dense but is read-write by sequencing machines, not by fluid flow.

## 2. Radio-frequency penetration by fluid [MODELED]

Debye plus conductivity model; water constants [PUBLISHED, Kaatze]; tap-water conductivity 0.05 S/m, seawater 4 S/m (and relative permittivity 74), the oil class (relative permittivity 2.7, loss tangent 0.001), the hydrogel-like gel (78, 0.05 S/m) and FC-72 beyond 1 kHz are [ASSUMED].

| Fluid | Frequency Hz | eps real | eps imag | tan delta | Power depth m | Wavelength in medium m |
|---|---|---|---|---|---|---|
| water 20C | 1e+06 | 80.1 | 0.10325 | 0.001289 | 4135.9 | 33.497 |
| water 20C | 1e+08 | 80.097 | 0.4397 | 0.0054896 | 9.7117 | 0.33497 |
| water 20C | 9.15e+08 | 79.885 | 4.0029 | 0.050108 | 0.11647 | 0.036646 |
| water 20C | 2.45e+09 | 78.583 | 10.53 | 0.134 | 0.016431 | 0.013773 |
| water 20C | 1e+10 | 60.929 | 32.598 | 0.53502 | 0.0011802 | 0.003718 |
| tap water | 1e+06 | 80.1 | 898.76 | 11.22 | 1.1766 | 13.527 |
| tap water | 1e+08 | 80.097 | 9.4263 | 0.11768 | 0.45379 | 0.3344 |
| tap water | 9.15e+08 | 79.885 | 4.985 | 0.062403 | 0.09354 | 0.03664 |
| tap water | 2.45e+09 | 78.583 | 10.897 | 0.13867 | 0.015881 | 0.013771 |
| tap water | 1e+10 | 60.929 | 32.688 | 0.53649 | 0.0011771 | 0.0037174 |
| seawater 35 psu | 1e+06 | 74 | 71900 | 971.63 | 0.12589 | 1.5803 |
| seawater 35 psu | 1e+08 | 73.998 | 719.41 | 9.7221 | 0.013241 | 0.15016 |
| seawater 35 psu | 9.15e+08 | 73.801 | 82.271 | 1.1148 | 0.0060848 | 0.034129 |
| seawater 35 psu | 2.45e+09 | 72.595 | 39.056 | 0.538 | 0.0043902 | 0.013898 |
| seawater 35 psu | 1e+10 | 56.285 | 37.184 | 0.66065 | 0.0010093 | 0.0038113 |
| FC-72 (3M) | 1e+06 | 1.75 | 0.000525 | 0.0003 | 120230 | 226.62 |
| FC-72 (3M) | 1e+08 | 1.75 | 0.000525 | 0.0003 | 1202.3 | 2.2662 |
| FC-72 (3M) | 9.15e+08 | 1.75 | 0.000525 | 0.0003 | 131.4 | 0.24767 |
| FC-72 (3M) | 2.45e+09 | 1.75 | 0.000525 | 0.0003 | 49.072 | 0.092499 |
| FC-72 (3M) | 1e+10 | 1.75 | 0.000525 | 0.0003 | 12.023 | 0.022662 |
| mineral/silicone oil 10 cSt | 1e+06 | 2.7 | 0.0027 | 0.001 | 29037 | 182.45 |
| mineral/silicone oil 10 cSt | 1e+08 | 2.7 | 0.0027 | 0.001 | 290.37 | 1.8245 |
| mineral/silicone oil 10 cSt | 9.15e+08 | 2.7 | 0.0027 | 0.001 | 31.735 | 0.1994 |
| mineral/silicone oil 10 cSt | 2.45e+09 | 2.7 | 0.0027 | 0.001 | 11.852 | 0.074469 |
| mineral/silicone oil 10 cSt | 1e+10 | 2.7 | 0.0027 | 0.001 | 2.9037 | 0.018245 |
| water-based gel (hydrogel-like) | 1e+06 | 78 | 898.76 | 11.523 | 1.1752 | 13.542 |
| water-based gel (hydrogel-like) | 1e+08 | 77.997 | 9.4157 | 0.12072 | 0.44835 | 0.33884 |
| water-based gel (hydrogel-like) | 9.15e+08 | 77.789 | 4.8889 | 0.062848 | 0.094121 | 0.03713 |
| water-based gel (hydrogel-like) | 2.45e+09 | 76.513 | 10.643 | 0.13909 | 0.016045 | 0.013955 |
| water-based gel (hydrogel-like) | 1e+10 | 59.25 | 31.836 | 0.53731 | 0.001192 | 0.0037694 |

## 3. Dielectric heating at 2.45 GHz for three field strengths [MODELED]

| Fluid | Case | Power W/m3 | Heating K/s |
|---|---|---|---|
| water 20C | 2.45e+09_Hz_E1000 | 1435300 | 0.34382 |
| water 20C | 2.45e+09_Hz_E10000 | 143530000 | 34.382 |
| water 20C | 2.45e+09_Hz_E100000 | 14353000000 | 3438.2 |
| tap water | 2.45e+09_Hz_E1000 | 1485300 | 0.3558 |
| tap water | 2.45e+09_Hz_E10000 | 148530000 | 35.58 |
| tap water | 2.45e+09_Hz_E100000 | 14853000000 | 3558 |
| seawater 35 psu | 2.45e+09_Hz_E1000 | 5323300 | 1.3016 |
| seawater 35 psu | 2.45e+09_Hz_E10000 | 532330000 | 130.16 |
| seawater 35 psu | 2.45e+09_Hz_E100000 | 53233000000 | 13016 |
| FC-72 (3M) | 2.45e+09_Hz_E1000 | 71.557 | 0.000038721 |
| FC-72 (3M) | 2.45e+09_Hz_E10000 | 7155.7 | 0.0038721 |
| FC-72 (3M) | 2.45e+09_Hz_E100000 | 715570 | 0.38721 |
| mineral/silicone oil 10 cSt | 2.45e+09_Hz_E1000 | 368.01 | 0.00026381 |
| mineral/silicone oil 10 cSt | 2.45e+09_Hz_E10000 | 36801 | 0.026381 |
| mineral/silicone oil 10 cSt | 2.45e+09_Hz_E100000 | 3680100 | 2.6381 |
| water-based gel (hydrogel-like) | 2.45e+09_Hz_E1000 | 1450600 | 0.36264 |
| water-based gel (hydrogel-like) | 2.45e+09_Hz_E10000 | 145060000 | 36.264 |
| water-based gel (hydrogel-like) | 2.45e+09_Hz_E100000 | 14506000000 | 3626.4 |

## 4. Induction skin depth, metres [MODELED]

| Fluid | 1 kHz | 10 kHz | 100 kHz | 1 MHz | 10 MHz |
|---|---|---|---|---|---|
| seawater | 7.9577 | 2.5165 | 0.79577 | 0.25165 | 0.079577 |
| Galinstan | 0.0085562 | 0.0027057 | 0.00085562 | 0.00027057 | 0.000085562 |
| mercury | 0.015606 | 0.0049352 | 0.0015606 | 0.00049352 | 0.00015606 |

## 5. Taylor-Couette, vortex decay and spin-up (gap 5 mm, inner radius 45 mm, column height 0.30 m) [MODELED]

| Fluid | Critical Omega rad/s | Critical rpm | Re at critical | Decay Rc 0.01 s | Decay 0.05 s | Decay 0.15 s | Spin-up 1 rad/s s | 10 rad/s s | 100 rad/s s |
|---|---|---|---|---|---|---|---|---|---|
| water 20C | 0.55291 | 5.2799 | 123.98 | 17.233 | 430.83 | 3877.5 | 299.49 | 94.707 | 29.949 |
| tap water | 0.55291 | 5.2799 | 123.98 | 17.233 | 430.83 | 3877.5 | 299.49 | 94.707 | 29.949 |
| seawater 35 psu | 0.57859 | 5.5251 | 123.98 | 16.468 | 411.71 | 3705.4 | 292.77 | 92.582 | 29.277 |
| FC-72 (3M) | 0.20939 | 1.9996 | 123.98 | 45.505 | 1137.6 | 10239 | 486.66 | 153.9 | 48.666 |
| mineral/silicone oil 10 cSt | 5.5104 | 52.62 | 123.98 | 1.7292 | 43.23 | 389.07 | 94.868 | 30 | 9.4868 |
| water-based gel (hydrogel-like) | 0.55104 | 5.262 | 123.98 | 17.292 | 432.3 | 3890.7 | 300 | 94.868 | 30 |

Yield-stress gel, wall shear from water viscosity (Oldroyd ratio = yield stress over wall shear; above 1 means the gel does not flow) [MODELED]:

| Yield stress | Omega rad/s | Wall shear Pa | Ratio | Flows |
|---|---|---|---|---|
| tau_y=0.143 Pa | Omega=1 | 0.0090143 | 15.864 | false |
| tau_y=0.143 Pa | Omega=10 | 0.090143 | 1.5864 | false |
| tau_y=0.143 Pa | Omega=100 | 0.90143 | 0.15864 | true |
| tau_y=1 Pa | Omega=1 | 0.0090143 | 110.93 | false |
| tau_y=1 Pa | Omega=10 | 0.090143 | 11.093 | false |
| tau_y=1 Pa | Omega=100 | 0.90143 | 1.1093 | false |
| tau_y=10 Pa | Omega=1 | 0.0090143 | 1109.3 | false |
| tau_y=10 Pa | Omega=10 | 0.090143 | 110.93 | false |
| tau_y=10 Pa | Omega=100 | 0.90143 | 11.093 | false |
| tau_y=100 Pa | Omega=1 | 0.0090143 | 11093 | false |
| tau_y=100 Pa | Omega=10 | 0.090143 | 1109.3 | false |
| tau_y=100 Pa | Omega=100 | 0.90143 | 110.93 | false |

## 6. Pressure container [MODELED]

| Case | Wall mm (R 0.15 m) | Water volume change percent | Stored energy kJ/L |
|---|---|---|---|
| p=1MPa S355 /1.5 | 0.6338 | 0.045455 | 0.00022727 |
| p=1MPa HY-80 /1.5 | 0.40761 | 0.045455 | 0.00022727 |
| p=10MPa S355 /1.5 | 6.338 | 0.45455 | 0.022727 |
| p=10MPa HY-80 /1.5 | 4.0761 | 0.45455 | 0.022727 |
| p=100MPa S355 /1.5 | 63.38 | 4.5455 | 2.2727 |
| p=100MPa HY-80 /1.5 | 40.761 | 4.5455 | 2.2727 |

## 7. Informal prior-art check (not a legal opinion, not a search)

| Item | What published work shows | Source | Level |
|---|---|---|---|
| Computing in a fluid | Fernando and Sojakka 2003 used the ripples of water in a bucket as a physical reservoir to classify signals; the readout was a camera plus a trained linear layer | https://doi.org/10.1007/978-3-540-39432-7_63 | listing |
| Bubble and microfluidic logic | Switching rates in the hundreds of Hz and ring oscillators of 22.1 Hz | search listings, see the sim notes | listing |
| Molecular storage | 215 PB per gram DNA | Erlich and Zielinski, Science 2017 | listing |
| Superfluid vortices | Circulation quantum h/m4 | standard physics | listing |

Gap statement: a single fluid or gel that holds memory, graphics and general processing together was not found in the searched public sources. The public record shows reservoir computing in fluids, which is a signal classifier and not a general processor. This is a screening finding, not a freedom-to-operate statement.

## 8. Honest status of the open points (from the Dec 4 run and the Dec 9 inventory)

| # | Open point (public wording) | Status after this run |
|---|---|---|
| 1 | No new substance made or measured | Still true. This run models public fluids only. |
| 2 | Fluid logic is slower and less dense than chips, so a hybrid with chips is needed | Confirmed by the numbers in findings 7 and 8: 803 Hz against 9420800000000 bit/s. |
| 3 | Force-path residual is zero by model only; no measurement | Unchanged; no measurement was made. |
| 4 | Helical-stack raster resolution, about 0.001 open fraction | Not modeled here; unchanged. |
| 5 | Hex lock weave | Not modeled here; unchanged. |
| 6 | Wring-out and cascade | Not modeled here; unchanged. |
| 7 | The "5.82 frequency" | Its input is undefined in the public files; unchanged. Any value would be a guess. |
| 8 | One further point is held in the private notes | Not discussed in this file. |

Also still open: how the power part is done was not recorded. Nothing in this run supplies it; the only power paths modeled are dielectric heating, induction and pumping, all of which are losses or drive power.

## 9. Not modeled, and leftovers to watch (exact gaps kept)

- Nonlinear or particle-loaded fluids, magnetorheological and electrorheological fluids, and any magnet-driven vortex.
- A readout that images the flow (acoustic, optical or radio) with its resolution and speed; only the channel capacity ceiling was computed.
- Pump-driven flow power and turbulence-limited dissipation (laminar relations only).
- Near-miss kept: the 0.143 Pa gel flows at 100 rad/s only, with a ratio of 0.15864 against 1.5864 at 10 rad/s, so the threshold lies between 10 and 100 rad/s and was not bracketed.
