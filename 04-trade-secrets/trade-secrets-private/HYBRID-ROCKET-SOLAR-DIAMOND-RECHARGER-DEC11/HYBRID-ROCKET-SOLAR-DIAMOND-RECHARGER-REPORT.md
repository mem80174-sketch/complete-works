# Hybrid Rocket Feed, Post-Unload Solar-Arm Recharger, Diamond / Compound-Eye Optics (public study)

Run: Fri Dec 11, 2026, evening PT (America/Los_Angeles). . Public-safe paper model only. Nothing was built, bench-tested, filed, sent or posted. No claim work and no claim text.

Every number below is a paper model with picked inputs and needs bench, hot-fire or flight testing. Tags: [PUBLISHED] outside source or standard value, [DERIVED] closed-form physics, [MODELED] this sim, [ASSUMED] input picked here. Figures are shown to 6 significant digits; results/sim_hybrid_rocket_solar_diamond.json holds full double-precision values. Sim: sims/sim_hybrid_rocket_solar_diamond.py.

the concept tested (Dec 11, 2026): an electric drive that is more powerful and feeds or assists the chemical engine, but the two are not connected, so if one fails the other still works (hybrid, fail-independent). After unloading in space, arms come out and unfold solar panels to recharge the battery while up there. Diamond convex/concave compound lenses or eyes to try to absorb more, faster, and maybe diodes too.

## 1. Decoupled (fail-independent) hybrid rocket / engine feed

Architecture modeled: a high-power electric pump loop feeds the LOX/CH4 engine with no hard mechanical shaft to a turbine. A second, separate path (pressure-fed, or a gas-generator turbopump on its own shaft) is isolated by check valves so either path can feed the injector alone. An optional Hall thruster with its own xenon is a third, independent low-thrust backup. Honest shared points that neither feed path removes: the combustion chamber, injector, nozzle, and the propellant tanks and manifold.

Inputs: Isp 360 s [ASSUMED], O/F 3.6 [ASSUMED], pump rise 8e+06 Pa [ASSUMED], pump efficiency 0.6 and motor+inverter 0.88 [ASSUMED], propellant 6000 kg and baseline dry 1800 kg [ASSUMED], payload before unload 2500 kg [ASSUMED].

Tank masses (spherical equivalent, aluminium): pump-fed 126.47 kg, pressure-fed 255.216 kg, pressure-fed penalty 128.747 kg [MODELED].

| Thrust, kN | mdot, kg/s | Pump electric power, W | Full-load burn, s | Pump energy, kWh | Electric loop mass, kg | Added mass pressure-fed fallback, kg | Added mass GG fallback, kg | Added GG + Hall + xenon, kg |
|---|---|---|---|---|---|---|---|---|
| 25 | 7.08136 | 128785 | 847.295 | 30.3109 | 170.422 | 174.747 | 31 | 236 |
| 50 | 14.1627 | 257571 | 423.647 | 30.3109 | 219.6 | 174.747 | 41 | 246 |
| 100 | 28.3255 | 515142 | 211.824 | 30.3109 | 317.957 | 174.747 | 61 | 266 |

Delta-v (Isp 360 s) and liftoff thrust-to-weight, before unload with payload, and delta-v after unload [MODELED]:

| Thrust, kN | dv single, m/s | dv dual PF, m/s | dv dual GG, m/s | dv dual GG+Hall, m/s | dv loss PF, m/s | dv loss GG, m/s | dv loss GG+Hall, m/s | dv after unload single, m/s | dv after unload GG, m/s | T/W single | T/W GG |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 25 | 3083.9 | 3002.66 | 3069.15 | 2975.25 | 81.239 | 14.7509 | 108.653 | 5176.75 | 5130.47 | 0.247504 | 0.246761 |
| 50 | 3083.9 | 3002.66 | 3064.42 | 2970.82 | 81.239 | 19.4773 | 113.078 | 5176.75 | 5115.74 | 0.495008 | 0.493045 |
| 100 | 3083.9 | 3002.66 | 3055.02 | 2962.01 | 81.239 | 28.8839 | 121.887 | 5176.75 | 5086.59 | 0.990016 | 0.984187 |

Path failure probabilities built from [ASSUMED] per-mission component values: electric path qE 0.0218217, pressure-fed path qP 0.005995, gas-generator path qG 0.00997302, shared chamber+tanks 0.002998, Hall backup 0.02 [DERIVED from ASSUMED]. Dual-path failure uses a beta-factor common-cause model: Q = (1-beta)^2 qA qB + beta sqrt(qA qB).

| beta | feed fail single | feed fail dual PF | feed fail dual GG | high-thrust fail single | high-thrust fail dual PF | high-thrust fail dual GG | single/dual GG feed-fail ratio | any-propulsion fail single+Hall | any-propulsion fail dual GG+Hall |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.0218217 | 0.000130821 | 0.000217628 | 0.0247542 | 0.00312843 | 0.00321498 | 100.271 | 0.000495085 | 6.42995e-05 |
| 0.01 | 0.0218217 | 0.000242594 | 0.000360819 | 0.0247542 | 0.00323987 | 0.00335774 | 60.4781 | 0.000495085 | 6.71547e-05 |
| 0.05 | 0.0218217 | 0.000689951 | 0.00093402 | 0.0247542 | 0.00368588 | 0.00392922 | 23.3632 | 0.000495085 | 7.85844e-05 |
| 0.1 | 0.0218217 | 0.00124973 | 0.0016515 | 0.0247542 | 0.00424399 | 0.00464455 | 13.2132 | 0.000495085 | 9.2891e-05 |
| 0.2 | 0.0218217 | 0.00237126 | 0.00308972 | 0.0247542 | 0.00536216 | 0.00607846 | 7.06266 | 0.000495085 | 0.000121569 |

Common-cause check: at beta 1 (every failure of the weaker path is common-cause) the dual gas-generator feed failure is 0.0147522 against single-string feed failure 0.0218217; high thrust including shared parts 0.017706 against 0.0247542 [MODELED]. Because the model uses beta times the geometric mean sqrt(qA qB), and the fallback path is more reliable than the electric path, the dual feed stays below the single string even at beta 1 under this model. A harsher model (beta times the larger q) would be less favorable and is listed in leftovers. The shared chamber, injector and tanks set a floor of 0.002998 on high-thrust failure that feed redundancy cannot remove [DERIVED].

## 2. Post-unload deployable solar-arm battery recharger in LEO

Orbit: 400 km, stated period 92.5 min, sunlit 57 min, eclipse 35.5 min, AM0 1361 W/m2 [PUBLISHED]. Kepler period computed here 92.5604 min [DERIVED]; stated minus computed -0.0604045 min. Sunlit + eclipse 92.5 min.

| Array, m2 | BOL array power, W | Bus power, W | Stored per sunlit pass, Wh | Array mass 100 W/kg, kg | Array mass 150 W/kg, kg | Arm + mechanism, kg | Array+arm 100 W/kg, kg | Specific power with arm (100 W/kg array), W/kg |
|---|---|---|---|---|---|---|---|---|
| 10 | 3701.92 | 3516.82 | 3006.88 | 37.0192 | 24.6795 | 7.2 | 44.2192 | 83.7175 |
| 30 | 11105.8 | 10550.5 | 9020.65 | 111.058 | 74.0384 | 15.6 | 126.658 | 87.6833 |
| 100 | 37019.2 | 35168.2 | 30068.8 | 370.192 | 246.795 | 45 | 415.192 | 89.1616 |

Recharge from empty to full, 90% charge efficiency, no hotel load subtracted [MODELED]:

| Array, m2 | Battery, kWh | Battery mass, kg | Orbits to full | Hours to full | Sunlit hours | Days to full |
|---|---|---|---|---|---|---|
| 10 | 50 | 200 | 16.6285 | 25.6356 | 15.7971 | 1.06815 |
| 10 | 200 | 800 | 66.514 | 102.542 | 63.1883 | 4.2726 |
| 10 | 500 | 2000 | 166.285 | 256.356 | 157.971 | 10.6815 |
| 30 | 50 | 200 | 5.54284 | 8.5452 | 5.26569 | 0.35605 |
| 30 | 200 | 800 | 22.1713 | 34.1808 | 21.0628 | 1.4242 |
| 30 | 500 | 2000 | 55.4284 | 85.452 | 52.6569 | 3.5605 |
| 100 | 50 | 200 | 1.66285 | 2.56356 | 1.57971 | 0.106815 |
| 100 | 200 | 800 | 6.6514 | 10.2542 | 6.31883 | 0.42726 |
| 100 | 500 | 2000 | 16.6285 | 25.6356 | 15.7971 | 1.06815 |

Extra delta-v per full recharge cycle. Read the chemical column carefully: the delta-v comes from burning the remaining chemical propellant; the recharged battery only supplies the pump power to feed it. Sunlight does not add chemical delta-v, and a heavier battery lowers it. Chemical relight: the battery drives the 50 kN electric pump loop, which needs 18186.5 J per kg of propellant [DERIVED]; tug dry mass (dual GG) 1841 kg plus array, arm and battery at the 100 W/kg array mass. Hall/ion: jet energy = battery energy x PPU 0.92 x thruster 0.55 [ASSUMED].

| Array, m2 | Battery, kWh | Remaining propellant, kg | Propellant pumpable, kg | Propellant used, kg | Limited by | Tug mass, kg | Chemical extra dv, m/s |
|---|---|---|---|---|---|---|---|
| 10 | 50 | 500 | 9897.43 | 500 | propellant | 2585.22 | 758.81 |
| 10 | 50 | 1500 | 9897.43 | 1500 | propellant | 3585.22 | 1913.28 |
| 10 | 50 | 3000 | 9897.43 | 3000 | propellant | 5085.22 | 3147.22 |
| 10 | 200 | 500 | 39589.7 | 500 | propellant | 3185.22 | 602.846 |
| 10 | 200 | 1500 | 39589.7 | 1500 | propellant | 4185.22 | 1566.78 |
| 10 | 200 | 3000 | 39589.7 | 3000 | propellant | 5685.22 | 2648.17 |
| 10 | 500 | 500 | 98974.3 | 500 | propellant | 4385.22 | 427.39 |
| 10 | 500 | 1500 | 98974.3 | 1500 | propellant | 5385.22 | 1152.6 |
| 10 | 500 | 3000 | 98974.3 | 3000 | propellant | 6885.22 | 2020.08 |
| 30 | 50 | 500 | 9897.43 | 500 | propellant | 2667.66 | 732.746 |
| 30 | 50 | 1500 | 9897.43 | 1500 | propellant | 3667.66 | 1856.66 |
| 30 | 50 | 3000 | 9897.43 | 3000 | propellant | 5167.66 | 3067.11 |
| 30 | 200 | 500 | 39589.7 | 500 | propellant | 3267.66 | 586.3 |
| 30 | 200 | 1500 | 39589.7 | 1500 | propellant | 4267.66 | 1528.89 |
| 30 | 200 | 3000 | 39589.7 | 3000 | propellant | 5767.66 | 2592.24 |
| 30 | 500 | 500 | 98974.3 | 500 | propellant | 4467.66 | 419.017 |
| 30 | 500 | 1500 | 98974.3 | 1500 | propellant | 5467.66 | 1132.11 |
| 30 | 500 | 3000 | 98974.3 | 3000 | propellant | 6967.66 | 1987.98 |
| 100 | 50 | 500 | 9897.43 | 500 | propellant | 2956.19 | 654.146 |
| 100 | 50 | 1500 | 9897.43 | 1500 | propellant | 3956.19 | 1682.83 |
| 100 | 50 | 3000 | 9897.43 | 3000 | propellant | 5456.19 | 2817.74 |
| 100 | 200 | 500 | 39589.7 | 500 | propellant | 3556.19 | 534.927 |
| 100 | 200 | 1500 | 39589.7 | 1500 | propellant | 4556.19 | 1409.75 |
| 100 | 200 | 3000 | 39589.7 | 3000 | propellant | 6056.19 | 2414.48 |
| 100 | 500 | 500 | 98974.3 | 500 | propellant | 4756.19 | 392.13 |
| 100 | 500 | 1500 | 98974.3 | 1500 | propellant | 5756.19 | 1065.83 |
| 100 | 500 | 3000 | 98974.3 | 3000 | propellant | 7256.19 | 1883.4 |

| Array, m2 | Battery, kWh | Hall Isp, s | Xenon used, kg | Tug mass incl. 150 kg xenon, kg | Hall extra dv, m/s | Thrust at array power, N | Burn time at array power, h | Xenon margin, kg |
|---|---|---|---|---|---|---|---|---|
| 10 | 50 | 1500 | 0.841839 | 2235.22 | 5.54119 | 0.241946 | 14.2174 | 149.158 |
| 10 | 50 | 2000 | 0.473535 | 2235.22 | 4.15555 | 0.18146 | 14.2174 | 149.526 |
| 10 | 50 | 3000 | 0.21046 | 2235.22 | 2.7702 | 0.120973 | 14.2174 | 149.79 |
| 10 | 200 | 1500 | 3.36736 | 2835.22 | 17.4812 | 0.241946 | 56.8695 | 146.633 |
| 10 | 200 | 2000 | 1.89414 | 2835.22 | 13.1075 | 0.18146 | 56.8695 | 148.106 |
| 10 | 200 | 3000 | 0.841839 | 2835.22 | 8.73673 | 0.120973 | 56.8695 | 149.158 |
| 10 | 500 | 1500 | 8.41839 | 4035.22 | 30.7204 | 0.241946 | 142.174 | 141.582 |
| 10 | 500 | 2000 | 4.73535 | 4035.22 | 23.0298 | 0.18146 | 142.174 | 145.265 |
| 10 | 500 | 3000 | 2.1046 | 4035.22 | 15.3482 | 0.120973 | 142.174 | 147.895 |
| 30 | 50 | 1500 | 0.841839 | 2317.66 | 5.34405 | 0.725839 | 4.73912 | 149.158 |
| 30 | 50 | 2000 | 0.473535 | 2317.66 | 4.00772 | 0.544379 | 4.73912 | 149.526 |
| 30 | 50 | 3000 | 0.21046 | 2317.66 | 2.67166 | 0.36292 | 4.73912 | 149.79 |
| 30 | 200 | 1500 | 3.36736 | 2917.66 | 16.987 | 0.725839 | 18.9565 | 146.633 |
| 30 | 200 | 2000 | 1.89414 | 2917.66 | 12.7371 | 0.544379 | 18.9565 | 148.106 |
| 30 | 200 | 3000 | 0.841839 | 2917.66 | 8.48984 | 0.36292 | 18.9565 | 149.158 |
| 30 | 500 | 1500 | 8.41839 | 4117.66 | 30.1048 | 0.725839 | 47.3912 | 141.582 |
| 30 | 500 | 2000 | 4.73535 | 4117.66 | 22.5685 | 0.544379 | 47.3912 | 145.265 |
| 30 | 500 | 3000 | 2.1046 | 4117.66 | 15.0408 | 0.36292 | 47.3912 | 147.895 |
| 100 | 50 | 1500 | 0.841839 | 2606.19 | 4.75231 | 2.41946 | 1.42174 | 149.158 |
| 100 | 50 | 2000 | 0.473535 | 2606.19 | 3.56398 | 1.8146 | 1.42174 | 149.526 |
| 100 | 50 | 3000 | 0.21046 | 2606.19 | 2.37587 | 1.20973 | 1.42174 | 149.79 |
| 100 | 200 | 1500 | 3.36736 | 3206.19 | 15.4575 | 2.41946 | 5.68695 | 146.633 |
| 100 | 200 | 2000 | 1.89414 | 3206.19 | 11.5905 | 1.8146 | 5.68695 | 148.106 |
| 100 | 200 | 3000 | 0.841839 | 3206.19 | 7.72571 | 1.20973 | 5.68695 | 149.158 |
| 100 | 500 | 1500 | 8.41839 | 4406.19 | 28.1315 | 2.41946 | 14.2174 | 141.582 |
| 100 | 500 | 2000 | 4.73535 | 4406.19 | 21.0898 | 1.8146 | 14.2174 | 145.265 |
| 100 | 500 | 3000 | 2.1046 | 4406.19 | 14.0557 | 1.20973 | 14.2174 | 147.895 |

## 3. Diamond convex/concave compound lenses (compound eyes) and optical diodes

Bare diamond (n 2.417 [PUBLISHED]) normal-incidence reflection per surface 0.171969 [DERIVED]; two-surface bare transmission 0.685636, loss 0.314364 [DERIVED]. Bare fused silica per-surface reflection 0.0347807, two-surface loss 0.0683517 [DERIVED]. Both need AR coats.

Concentration, acceptance and tracking. 3-D acceptance half-angle = asin(min(1, n / sqrt(C))); tracking margin = acceptance - solar half-angle 0.267 deg [DERIVED]. A negative margin means the design concentration is above the thermodynamic maximum for that exit index, so that C cannot be reached in that medium.

| C | Diamond C max 3-D | Diamond acceptance, deg | Silica acceptance, deg | Silica tracking margin, deg | Silicone acceptance, deg | Silicone tracking margin, deg | Silica 2-D acceptance, deg |
|---|---|---|---|---|---|---|---|
| 1 | 269017 | 90 | 90 | 89.733 | 90 | 89.733 | 90 |
| 5 | 269017 | 90 | 40.7123 | 40.4453 | 39.0923 | 38.8253 | 16.9598 |
| 10 | 269017 | 49.8468 | 27.4657 | 27.1987 | 26.4797 | 26.2127 | 8.3865 |
| 25 | 269017 | 28.9077 | 16.9598 | 16.6928 | 16.3796 | 16.1126 | 3.34453 |
| 50 | 269017 | 19.9875 | 11.9034 | 11.6364 | 11.5021 | 11.2351 | 1.67155 |
| 100 | 269017 | 13.9869 | 8.3865 | 8.1195 | 8.10572 | 7.83872 | 0.835689 |

3-D maxima: silicone 91551.2, fused silica 97957.7, diamond 269017 [DERIVED].

Solid diamond lens mass per m2 of aperture: 0.003 m: 10.545 kg/m2, 0.005 m: 17.575 kg/m2, 0.01 m: 35.15 kg/m2 [DERIVED]; ratio to a 0.6 kg/m2 lenslet array: 0.003 m: 17.575, 0.005 m: 29.2917, 0.01 m: 58.5833 [DERIVED]. Flat 1-sun reference: 1.35 kg/m2, 435.52 W/m2, 322.607 W/kg [MODELED].

Cell area, spreader temperature rise and W/kg. Small cell side 0.003 m [ASSUMED]. Lateral rise assumes each cell sits on a spreader tile whose radius is sqrt(C) times the cell radius, edge held at the sink temperature [ASSUMED geometry]. Through-thickness rise is conduction across the spreader under the cell.

| C | Spreader, mm | Cell area fraction | Cell area saved | dT lateral diamond, K | dT lateral copper, K | dT lateral aluminium, K | dT lateral silica, K | dT through diamond, K | Compound-eye mass, kg/m2 | Compound-eye W/kg | Solid diamond bare 5 mm W/kg |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.2 | 1 | 0 | 0 | 0 | 0 | 0 | 8.06299e-05 | 2.653 | 143.021 | 15.2134 |
| 1 | 0.3 | 1 | 0 | 0 | 0 | 0 | 0 | 0.000120945 | 3.0045 | 126.289 | 14.9457 |
| 1 | 0.5 | 1 | 0 | 0 | 0 | 0 | 0 | 0.000201575 | 3.7075 | 102.342 | 14.4377 |
| 5 | 0.2 | 0.2 | 0.8 | 0.0109341 | 0.0546706 | 0.106674 | 15.8466 | 0.000379435 | 1.0106 | 422.387 | 18.6779 |
| 5 | 0.3 | 0.2 | 0.8 | 0.00728941 | 0.0364471 | 0.0711162 | 10.5644 | 0.000569152 | 1.0809 | 394.915 | 18.6052 |
| 5 | 0.5 | 0.2 | 0.8 | 0.00437365 | 0.0218682 | 0.0426697 | 6.33862 | 0.000948587 | 1.2215 | 349.459 | 18.4615 |
| 10 | 0.2 | 0.1 | 0.9 | 0.0303087 | 0.151543 | 0.295694 | 43.9256 | 0.000735155 | 0.8053 | 559.516 | 19.9433 |
| 10 | 0.3 | 0.1 | 0.9 | 0.0202058 | 0.101029 | 0.19713 | 29.2837 | 0.00110273 | 0.84045 | 536.116 | 19.9039 |
| 10 | 0.5 | 0.1 | 0.9 | 0.0121235 | 0.0606174 | 0.118278 | 17.5702 | 0.00183789 | 0.91075 | 494.734 | 19.8257 |
| 25 | 0.2 | 0.04 | 0.96 | 0.102507 | 0.512537 | 1.00007 | 148.561 | 0.0017786 | 0.68212 | 695.322 | 21.1393 |
| 25 | 0.3 | 0.04 | 0.96 | 0.0683382 | 0.341691 | 0.666715 | 99.0409 | 0.0026679 | 0.69618 | 681.28 | 21.1225 |
| 25 | 0.5 | 0.04 | 0.96 | 0.0410029 | 0.205015 | 0.400029 | 59.4246 | 0.0044465 | 0.7243 | 654.83 | 21.089 |
| 50 | 0.2 | 0.02 | 0.98 | 0.24501 | 1.22505 | 2.39034 | 355.086 | 0.00349791 | 0.64106 | 758.354 | 21.7183 |
| 50 | 0.3 | 0.02 | 0.98 | 0.16334 | 0.816699 | 1.59356 | 236.724 | 0.00524687 | 0.64809 | 750.128 | 21.7097 |
| 50 | 0.5 | 0.02 | 0.98 | 0.0980038 | 0.490019 | 0.956135 | 142.035 | 0.00874478 | 0.66215 | 734.2 | 21.6924 |
| 100 | 0.2 | 0.01 | 0.99 | 0.567066 | 2.83533 | 5.53235 | 821.834 | 0.00687725 | 0.62053 | 802.553 | 22.274 |
| 100 | 0.3 | 0.01 | 0.99 | 0.378044 | 1.89022 | 3.68823 | 547.889 | 0.0103159 | 0.624045 | 798.032 | 22.2696 |
| 100 | 0.5 | 0.01 | 0.99 | 0.226826 | 1.13413 | 2.21294 | 328.734 | 0.0171931 | 0.631075 | 789.142 | 22.2607 |

### 3.1 Optical diodes: honest physics

- A passive linear reciprocal optic cannot raise radiance above the source value or move heat from the colder cell to a hotter reservoir; an ideal one-way element on isotropic thermal light would allow that, so it cannot.
- Concentration limit C_max = n^2 / sin^2(theta_s) (3-D); a passive diode does not change etendue.
- Faraday isolators: needs permanent magnets or coils around the rotator; mass scales with aperture; narrow, set by rotator dispersion and polarizer; one known beam, one direction, one band; not a broadband solar collector gain.
- Blackbody (5772 K) share of solar exitance above 1800 nm: 0.0783099; above 1100 nm: 0.23452 [DERIVED, blackbody approximation of AM0].

Where directional/spectral control does win: broadband AR + cold-mirror IR rejection (> 1800 nm) + cavity light trapping + photon recycling [MODELED on ASSUMED inputs].

| C | Electric bare, W/m2 | Electric AR, W/m2 | Electric full stack, W/m2 | Electric gain vs bare | Heat bare, W/m2 | Heat AR only, W/m2 | Heat AR + cold mirror, W/m2 | Heat full stack, W/m2 | Heat change full stack vs bare | Heat cut cold mirror vs AR only | Radiator mass saved full stack vs bare, kg/m2 | Radiator mass saved cold mirror vs AR only, kg/m2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 280.99 | 389.372 | 399.145 | 0.420496 | 693.026 | 923.337 | 837.008 | 851.57 | -0.228771 | 0.0934974 | -0.83212 | 0.453101 |
| 10 | 3336.76 | 4623.79 | 4739.85 | 0.420496 | 6403.4 | 8503.3 | 7640 | 7767.31 | -0.212997 | 0.101525 | -7.15844 | 4.53101 |
| 50 | 18000.9 | 24944.1 | 25570.2 | 0.420496 | 30699.9 | 40691.3 | 36374.8 | 36965.5 | -0.204094 | 0.106079 | -32.8853 | 22.655 |
| 100 | 36880 | 51105.1 | 52387.8 | 0.420496 | 60521.6 | 80165.9 | 71532.9 | 72683.7 | -0.200954 | 0.107689 | -63.8327 | 45.3101 |

Radiator rejects 571.592 W/m2 at 330 K [DERIVED]. At C = 1 the cell is not on a separate radiator, so the radiator-mass column is meaningful mainly for concentrated tiles.

## 4. Three-stage build chain

1. Today's hardware: LOX/CH4 upper-stage engine with one electric pump loop or one turbine loop; fixed body-mounted solar panels; flat 1-sun multi-junction cells; standard check valves and battery.
2. Compound-eye optics + CVD diamond spreader: fused-silica or silicone Fresnel micro-lenslet array under 1 kg/m2; small multi-junction cells at moderate concentration; 0.2-0.5 mm CVD diamond heat spreader under each cell tile; broadband AR coat, cold-mirror IR rejection above 1800 nm, cavity light trapping.
3. Full fail-independent hybrid tug with post-unload solar arms: electric pump loop and separate pressure-fed or gas-generator fallback, isolated by check valves, no shared shaft; optional independent Hall thruster backup with its own xenon; deployable arms that extend from the empty bay after payload unload and unfold solar arrays; battery recharge in sunlight, then chemical relight or electric-thruster burn.

## 5. Combination summary (description only, no claims)

The pieces that are individually public: electric pump-fed rocket engines, pressure-fed and gas-generator fallback feeds, check valves, Hall thrusters, deployable roll-out solar arrays, Fresnel lenslet concentrators, multi-junction cells, CVD diamond heat spreaders, AR coats and cold mirrors. What this study models as the combination is the arrangement: (a) an electric pump feed and a separate chemical or pressure fallback that share no shaft and no single power bus, isolated by check valves, so one feed can fail and the engine still runs; (b) solar arms stowed in the payload bay that deploy only after the payload is unloaded, recharging the same battery that drives the electric pump loop and the Hall backup; (c) compound-eye micro-lenslets on small cells with a thin CVD diamond spreader, plus spectral trapping (AR, cold mirror, cavity), on those deployed arms. A prior-art search on this arrangement has not been run in this study.

## 6. Leftovers to watch (near-misses and honest limits, exact gaps)

- Orbit period: stated 92.5 min vs Kepler 400 km 92.5604 min, gap -0.0604045 min [DERIVED]. Sunlit 57 + eclipse 35.5 = 92.5 min, which matches the stated 92.5 min exactly.
- Common-cause beta: under beta x geometric mean, dual GG feed failure at beta 1 is 0.0147522 vs single 0.0218217, gap 0.00706945. Under the harsher beta x max(qA, qB), common cause alone at beta 1 is 0.0218217, equal to the single string, so the redundancy gain depends on how common cause is modeled. Shared chamber/tanks floor 0.002998 remains whatever the feed redundancy.
- Thrust 25 kN: delta-v cost of redundancy before unload, pressure-fed fallback 81.239 m/s vs gas-generator fallback 14.7509 m/s vs GG + Hall + xenon 108.653 m/s [MODELED].
- Thrust 50 kN: delta-v cost of redundancy before unload, pressure-fed fallback 81.239 m/s vs gas-generator fallback 19.4773 m/s vs GG + Hall + xenon 113.078 m/s [MODELED].
- Thrust 100 kN: delta-v cost of redundancy before unload, pressure-fed fallback 81.239 m/s vs gas-generator fallback 28.8839 m/s vs GG + Hall + xenon 121.887 m/s [MODELED].
- Slowest recharge: 10 m2 array with 500 kWh battery takes 166.285 orbits, 256.356 h (10.6815 days). Fastest: 100 m2 with 50 kWh takes 1.66285 orbits, 2.56356 h.
- Chemical relight limited by battery energy rather than remaining propellant in 0 of 27 cases; in the rest the battery can pump more propellant than remains, so remaining propellant sets the chemical delta-v.
- Hall xenon: 0 of 27 cases use more xenon per full battery than the 150 kg backup load.
- Tracking: fused-silica 3-D acceptance margin under 1 deg at no tested C. High concentration needs fine sun tracking.
- Tracking, 2-D line-focus silica acceptance margin under 1 deg: C 100 margin 0.568689 deg. A 2-D trough needs tighter tracking than a 3-D lens at the same C.
- Bare diamond two-surface loss 0.314364 vs bare fused silica 0.0683517, gap 0.246013 [DERIVED]; diamond's higher index costs more reflection unless AR coated.
- W/kg: flat 1-sun reference 322.607 W/kg; best compound-eye row C 100, spreader 0.2 mm, 802.553 W/kg. Compound-eye rows below the flat reference: 3 of 18. Concentrator optics add mass per aperture, so the gain is cell-area and cost, not automatically W/kg.
- Spreader at C 100, 0.2 mm: lateral rise diamond 0.567066 K, copper 2.83533 K, aluminium 5.53235 K; copper minus diamond 2.26826 K [MODELED].
- Spectral stack heat: full stack vs bare cell heat change -0.228771 at C 1 (negative means more heat), because AR raises absorbed light from 0.7 to 0.97 and part of the extra becomes heat. Cold mirror vs AR only cuts heat by 0.0934974 at C 1 and saves 0.453101 kg/m2 radiator; the cold-mirror benefit is real but smaller than the AR absorption increase.
- Optical diode: no passive gain on isotropic light; the measured-style gain modeled is spectral: full stack electric gain vs bare cell 0.420496 at C 1, mostly from AR lowering reflection from 0.30 to 0.03 [ASSUMED inputs].

## Files

- sims/sim_hybrid_rocket_solar_diamond.py
- results/sim_hybrid_rocket_solar_diamond.json
- CHECKSUMS.txt, VERIFY-2RUN.txt
