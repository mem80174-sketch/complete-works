# Vortex Tube, Outward Heat Reuse, and Fluidic Lift Test (Dec 11, 2026)

Public-safe paper model. Every number carries a tag: [PUBLISHED], [MODELED], [DERIVED], or [ASSUMED]. All results need bench testing. Script: sims/sim_vortex_fluidic.py; results: results/sim_vortex_fluidic.json.

Ideas under test: (1) a Ranque-Hilsch vortex tube to force heat outward and cool the 063 walls; (2) intake-versus-opposite-side flow with a smaller valve or restrictor in the middle to float and push a heavy object up (hydraulic ram, Venturi jet pump, opposing-flow hydrostatic lift); (3) outward heat reuse and outward blow-off with tapered diamond-graphite spreading.

## 1. 063 anchor (reproduced from the 063 Wave-3 formula)

| Wall T | open floor dB | fiber floor dB | open total with 181.99 parts sum dB |
|---|---|---|---|
| T300K | 137.258 [DERIVED] | 180.297 [DERIVED] | 137.258 [DERIVED] |
| T250K | 164.134 [DERIVED] | 207.172 [DERIVED] | 164.063 [DERIVED] |
| T77K | 526.428 [DERIVED] | 569.466 [DERIVED] | 181.99 [DERIVED] |

- Wall temperature where the open floor reaches the 158.923 dB one-photon line: 258.348 [DERIVED] K.
- Wall temperature where the open floor reaches the 181.99 dB parts sum: 225.076 [DERIVED] K.

## 2. 063 wall cooling with a vortex tube, against a Peltier stack and a mini vapor-compression unit

Model: isentropic drop from 4-8 bar gauge [ASSUMED range] air at 300 K [ASSUMED]; cold-end efficiency 0.62 (1 - mu)^0.7 [ASSUMED, shape fitted to typical vendor charts]; compressor isothermal efficiency 0.6 [ASSUMED]; 8 SCFM reference tube at 6.9 bar gauge [ASSUMED]; 5 K wall-to-air approach [ASSUMED]; wall heat leak UA 0.072 W/K full box [ASSUMED] or 0.005 W/K small cold shield around the detector view [ASSUMED].

Fixed 8 SCFM tube, best wall temperature (8 bar gauge, cold fraction 0.2):

- Full box: wall 235.565 [MODELED] K, open floor 174.015 [MODELED] dB, total 173.373 [MODELED] dB, compressor 1624.13 [MODELED] W.
- Small cold shield: wall 231.436 [MODELED] K, open floor 177.068 [MODELED] dB, total 175.856 [MODELED] dB.
- Cold stream 226.107 [MODELED] K, hot stream 318.473 [MODELED] K (the hot outer stream is the heat forced outward).
- So the vortex tube does lift the T2 open detector from 137.258 [DERIVED] dB past the 158.923 line, to 173.373 [MODELED] dB in the full box (a +36.115 [MODELED] dB gain).
- Lowest wall with no load, plain tube: 231.107 [MODELED] K (open floor 177.316 [MODELED] dB). Regenerative tube (spent cold air precools the inlet, effectiveness 0.8 [ASSUMED]): cold stream 215.974 [MODELED] K, open floor 185.315 [MODELED] dB at zero load. A plain tube cannot reach 77 K.

Efficiency for holding the walls at 250 K (heat rejected at 310 K [ASSUMED]; Carnot COP 3.76923 [DERIVED]):

| Cooler | COP | input W, full box | input W, small shield |
|---|---|---|---|
| vortex tube, best grid point (8 bar, mu 0.2) | 0.0121063 [MODELED] | 297.365 [MODELED] | 20.6504 [MODELED] |
| vortex tube plus 0.15 [ASSUMED] dryer purge so the air does not frost | 0.0102904 [MODELED] | 349.841 [MODELED] | 24.2945 [MODELED] |
| regenerative vortex tube (8 bar, mu 0.5) | 0.0260748 [MODELED] | 138.064 [MODELED] | 9.58779 [MODELED] |
| Peltier, 1 stage, ZT 0.8 [ASSUMED] | 0.122872 [MODELED] | 29.2987 [MODELED] | 2.03463 [MODELED] |
| Peltier, 2 stage | 0.221417 [MODELED] | 16.2589 [MODELED] | 1.12909 [MODELED] |
| mini vapor compression, 0.35 of Carnot [ASSUMED] | 1.31923 [MODELED] | 2.72886 [MODELED] | 0.189504 [MODELED] |

- Honest result: at a 250 K wall the vortex COP is 0.0121063 [MODELED], far under the 0.1-0.2 [ASSUMED] figure usually quoted for spot cooling near room temperature. A 2-stage Peltier beats it 18.2894 [MODELED]x; mini vapor compression beats it 108.971 [MODELED]x; even the regenerative tube trails the 2-stage Peltier 8.49161 [MODELED]x.
- For 77 K walls (526.428 [DERIVED] dB open), a small Stirling cooler at 0.12 of Carnot [ASSUMED] gives COP 0.0363025 [MODELED], 442.283 [MODELED] W full box, 30.7141 [MODELED] W small shield.
- Where the vortex tube does win: no moving parts or electronics at the cold end, no refrigerant, and it works where compressed air is already present or electronics are not allowed.

Acoustic and vibration penalty on an optical cavity (95 dB at 1 m unmuffled [ASSUMED], 20 dB muffler [ASSUMED], 0.01 m2 panel on a 1e6 N/m mount [ASSUMED]):

| Placement | SPL dB | panel motion m | share of 0.1 nm lock [ASSUMED tolerance] | share of lambda/100 |
|---|---|---|---|---|
| tube on box unmuffled | 95 [MODELED] | 1.12468e-08 [MODELED] | 112.468 [MODELED] | 0.725602 [MODELED] |
| tube on box muffled | 75 [MODELED] | 1.12468e-09 [MODELED] | 11.2468 [MODELED] | 0.0725602 [MODELED] |
| muffled 3m away | 65.4576 [MODELED] | 3.74894e-10 [MODELED] | 3.74894 [MODELED] | 0.0241867 [MODELED] |
| muffled 3m away inside 30dB enclosure | 35.4576 [MODELED] | 1.18552e-11 [MODELED] | 0.118552 [MODELED] | 0.000764851 [MODELED] |

- A tube mounted on the box moves a panel 11.2468 [MODELED] times the 0.1 nm lock even with a muffler. Placing it 3 m away and piping the cold air in, inside a 30 dB [ASSUMED] enclosure, brings that to 0.118552 [MODELED] of the lock. The cold-air hose itself still carries flow noise that is not modeled here.

## 3. Vortex tube on 039 / 042 water capture and drying (dual stream)

Ambient 30 C, RH 0.6 [ASSUMED]; cold stream condenses ambient air on a 5 C surface [ASSUMED]; hot stream regenerates desiccant above 60 C [ASSUMED] at 3.5 MJ/kg [ASSUMED], 0.7 captured [ASSUMED]; compressor aftercooler condensate at 40 C [ASSUMED] also counted.

- Best point (8 bar gauge, mu 0.6): 0.183514 [MODELED] L/kWh with all three sources; cold stream alone 0.0264107 [MODELED] L/kWh; cold plus hot 0.0587797 [MODELED] L/kWh.
- Typical compressor dehumidifier 2 [ASSUMED] L/kWh beats the best vortex point 10.8983 [MODELED] times. Thermodynamic floor for this air: 50.3733 [DERIVED] L/kWh.
- The dual-stream pairing is real (cold stream condenses, hot stream reaches 386.776 [MODELED] K to dry desiccant at 8 bar, mu 0.7), and the hot stream roughly doubles the cold-only yield, but most of the water comes from the compressor aftercooler, not the vortex split.
- Only where compressed air is free (waste or already paid for) does it give 0.298051 [MODELED] L/h at no added electric cost.

## 4. Outward heat reuse (vortex hot stream and compressor heat)

| Point | hot stream K | hot heat W | TEG W [ZT 0.8 ASSUMED] | TEG share of compressor | ORC W [0.4 Carnot ASSUMED] | low-grade preheat reuse W | useful out per electric in |
|---|---|---|---|---|---|---|---|
| p6.9bar_mu0.5 | 350.853 [MODELED] | 116.162 [MODELED] | 1.36989 [MODELED] | 0.00102155 [MODELED] | 3.63044 [MODELED] | 1165.73 [MODELED] | 0.869299 [MODELED] |
| p6.9bar_mu0.7 | 382.985 [MODELED] | 113.736 [MODELED] | 2.12656 [MODELED] | 0.0015858 [MODELED] | 5.52773 [MODELED] | 1163.79 [MODELED] | 0.867851 [MODELED] |
| p8bar_mu0.5 | 353.176 [MODELED] | 138.354 [MODELED] | 1.70254 [MODELED] | 0.00104828 [MODELED] | 4.50547 [MODELED] | 1409.99 [MODELED] | 0.868149 [MODELED] |
| p8bar_mu0.7 | 386.776 [MODELED] | 135.465 [MODELED] | 2.63968 [MODELED] | 0.00162529 [MODELED] | 6.84656 [MODELED] | 1407.68 [MODELED] | 0.866726 [MODELED] |

- Turning the hot stream back into electricity returns only 0.00102155 to 0.00162529 [MODELED] of the compressor input (TEG). Reusing it as heat (desiccant regeneration as in section 3, water or space preheat) plus compressor heat recovery at 0.8 [ASSUMED] returns about 0.867 to 0.869 [MODELED] of the input as low-grade heat. Heat reuse is the larger lever, electricity recovery is small.
- Battery 041: a TEG across a 20 K [ASSUMED] pack-to-air gap converts 0.00936868 [MODELED] of the heat (0.936868 [MODELED] W per 100 W); outward blow-off to air or cabin preheat matters more.

## 5. Outward blow-off and tapered diamond-graphite spreading

063 fluorescence or absorber heat is at the 1 mW signal scale (heat share 0.986818 to 0.995749 [MODELED] from 063 Wave-3):

- T300K copper 0p1mm: spot rise 0.0118394 [DERIVED] K, open floor 137.258 [MODELED] dB, loss vs uniform wall 1.66698e-06 [MODELED] dB.
- T300K tapered diamond 0p3mm then graphite 0p1mm: spot rise 0.00261581 [DERIVED] K, open floor 137.258 [MODELED] dB, loss vs uniform wall 3.68142e-07 [MODELED] dB.
- T250K copper 0p1mm: spot rise 0.0118394 [DERIVED] K, open floor 164.134 [MODELED] dB, loss vs uniform wall 2.40108e-06 [MODELED] dB.
- T250K tapered diamond 0p3mm then graphite 0p1mm: spot rise 0.00261581 [DERIVED] K, open floor 164.134 [MODELED] dB, loss vs uniform wall 5.30155e-07 [MODELED] dB.

- Tapered spreading cuts the spot rise 4.52612 [DERIVED]x versus copper, but the floor change is under 3e-6 [MODELED] dB either way. Fluorescence heat is not what sets the 063 floor; the whole wall temperature is. Spreading is still worth keeping so the heat reaches the cooled wall evenly.
- 048 / 050 hot spot, 1 W into 1 mm radius (simple radial model): copper 1 mm 1.18899 [DERIVED] K, 0.3 mm diamond then 1 mm graphite 0.428175 [DERIVED] K. The prior public Christmas-tree taper figure 7.01791 [MODELED] K used a different geometry and model, so the two are not directly comparable.

## 6. Vortex spot cooling on 048 / 050 against liquid / gel cooling

- Chip at 330 K [ASSUMED]: best vortex COP 0.166658 [MODELED] (4 bar, mu 0.7); plain compressed-air jet with the same air 0.0851701 [MODELED]; Wave-2 liquid gel pump COP 103.037 [MODELED]; liquid plus radiator fan (fan COP 50 [ASSUMED]) 33.6641 [MODELED]. Liquid plus fan beats the vortex tube 201.995 [MODELED] times.
- Heat flux on a bare 1 cm2 footprint: air jet at h 500 [ASSUMED] W/m2K gives 2.96824 [MODELED] W/cm2; water channel (h 15428.1 [DERIVED] W/m2K) gives 53.9983 [MODELED] W/cm2 at a 35 K rise.
- Below ambient (chip held at 280 K): vortex COP 0.0453869 [MODELED] vs Peltier 0.719291 [MODELED]. Liquid loops cannot go below ambient at all, so a sub-ambient niche exists, but Peltier still wins on energy.
- Honest call: the vortex tube loses on bulk COP. It only fits where compressed air is free or waste, or where zero electronics at the cooled point are required (hazardous or explosive-gas zones).

## 7. Hydraulic ram for 040 / 064 (intake flow, waste valve, check valve, air vessel)

Drive flow 1 L/s, 50 mm pipe, 10 m long, wave speed 1200 m/s [ASSUMED]; efficiency 0.75 - 0.02 x lift ratio, floor 0.2 [ASSUMED].

- Drive velocity 0.509296 [DERIVED] m/s; water-hammer surge 609322 [DERIVED] Pa, about 62.3205 [DERIVED] m of head; the waste valve must close faster than 0.0166667 [DERIVED] s.

| Fall H | lift | efficiency | delivered L/day | waste share | hydraulic W | electric pump kWh/yr saved (0.5 [ASSUMED] wire-to-water) | brine 1200 kg/m3 head m | inside surge limit |
|---|---|---|---|---|---|---|---|---|
| 1 m | 2 m | 0.71 [ASSUMED] | 30672 [MODELED] | 0.645 [MODELED] | 6.94183 [MODELED] | 121.621 [MODELED] | 1.66667 [DERIVED] | yes |
| 1 m | 5 m | 0.65 [ASSUMED] | 11232 [MODELED] | 0.87 [MODELED] | 6.3552 [MODELED] | 111.343 [MODELED] | 4.16667 [DERIVED] | yes |
| 1 m | 10 m | 0.55 [ASSUMED] | 4752 [MODELED] | 0.945 [MODELED] | 5.37748 [MODELED] | 94.2134 [MODELED] | 8.33333 [DERIVED] | yes |
| 1 m | 20 m | 0.35 [ASSUMED] | 1512 [MODELED] | 0.9825 [MODELED] | 3.42203 [MODELED] | 59.954 [MODELED] | 16.6667 [DERIVED] | yes |
| 2 m | 4 m | 0.71 [ASSUMED] | 30672 [MODELED] | 0.645 [MODELED] | 13.8837 [MODELED] | 243.242 [MODELED] | 3.33333 [DERIVED] | yes |
| 2 m | 10 m | 0.65 [ASSUMED] | 11232 [MODELED] | 0.87 [MODELED] | 12.7104 [MODELED] | 222.686 [MODELED] | 8.33333 [DERIVED] | yes |
| 2 m | 20 m | 0.55 [ASSUMED] | 4752 [MODELED] | 0.945 [MODELED] | 10.755 [MODELED] | 188.427 [MODELED] | 16.6667 [DERIVED] | yes |
| 2 m | 40 m | 0.35 [ASSUMED] | 1512 [MODELED] | 0.9825 [MODELED] | 6.84406 [MODELED] | 119.908 [MODELED] | 33.3333 [DERIVED] | yes |
| 3 m | 6 m | 0.71 [ASSUMED] | 30672 [MODELED] | 0.645 [MODELED] | 20.8255 [MODELED] | 364.863 [MODELED] | 5 [DERIVED] | yes |
| 3 m | 15 m | 0.65 [ASSUMED] | 11232 [MODELED] | 0.87 [MODELED] | 19.0656 [MODELED] | 334.029 [MODELED] | 12.5 [DERIVED] | yes |
| 3 m | 30 m | 0.55 [ASSUMED] | 4752 [MODELED] | 0.945 [MODELED] | 16.1324 [MODELED] | 282.64 [MODELED] | 25 [DERIVED] | yes |
| 3 m | 60 m | 0.35 [ASSUMED] | 1512 [MODELED] | 0.9825 [MODELED] | 10.2661 [MODELED] | 179.862 [MODELED] | 50 [DERIVED] | yes |
| 5 m | 10 m | 0.71 [ASSUMED] | 30672 [MODELED] | 0.645 [MODELED] | 34.7092 [MODELED] | 608.105 [MODELED] | 8.33333 [DERIVED] | yes |
| 5 m | 25 m | 0.65 [ASSUMED] | 11232 [MODELED] | 0.87 [MODELED] | 31.776 [MODELED] | 556.715 [MODELED] | 20.8333 [DERIVED] | yes |
| 5 m | 50 m | 0.55 [ASSUMED] | 4752 [MODELED] | 0.945 [MODELED] | 26.8874 [MODELED] | 471.067 [MODELED] | 41.6667 [DERIVED] | yes |
| 5 m | 100 m | 0.35 [ASSUMED] | 1512 [MODELED] | 0.9825 [MODELED] | 17.1102 [MODELED] | 299.77 [MODELED] | 83.3333 [DERIVED] | no |

- 040 on land with a natural fall: zero electricity, but 0.645 to 0.9825 [MODELED] of the drive water goes out the waste valve, and output is only a few to tens of watts. Heavy brine ballast is lifted through a diaphragm transfer chamber at 1000/1200 of the water head.
- 064 at 100 m depth: no natural fall. A current at 1 m/s [ASSUMED] gives only 0.0509858 [DERIVED] m of dynamic head (lift ratio 1961.33 [DERIVED] needed, 0.000101972 [MODELED] of drive flow delivered). An internal 1 atm sink costs more to empty than the ram returns (net -0.29 [MODELED] of the energy). The ram does not help 064 without an outside fall.

## 8. Opposing-flow lift with a mid restrictor (hydrostatic pad) and mounts for 043 and heavy objects

Water pad, outer radius 0.1 m, pocket radius 0.05 m [ASSUMED]; the small restrictor between supply and pocket is the mid valve, set so pocket pressure is half of supply [ASSUMED]; water viscosity 0.89e-3 Pa s [PUBLISHED]; pump efficiency 0.5 [ASSUMED]; horizontal centering spring 100 N/m [ASSUMED]. Effective area 0.0169964 [DERIVED] m2.

| Load | gap um | supply kPa | flow L/min | pump W | vertical fn Hz | vertical worst 10-200 Hz dB | horizontal worst 10-200 Hz dB |
|---|---|---|---|---|---|---|---|
| 100 kg | 25 | 115.397 [DERIVED] | 0.0459113 [DERIVED] | 0.176601 [MODELED] | 122.083 [DERIVED] | 0.0043303 [MODELED] | -70.8894 [MODELED] |
| 100 kg | 50 | 115.397 [DERIVED] | 0.36729 [DERIVED] | 1.41281 [MODELED] | 86.3259 [DERIVED] | 0.12098 [MODELED] | -71.6648 [MODELED] |
| 100 kg | 100 | 115.397 [DERIVED] | 2.93832 [DERIVED] | 11.3025 [MODELED] | 61.0416 [DERIVED] | 2.1687 [MODELED] | -71.8824 [MODELED] |
| 1000 kg | 25 | 1153.97 [DERIVED] | 0.459113 [DERIVED] | 17.6601 [MODELED] | 122.083 [DERIVED] | 0.337497 [MODELED] | -90.8914 [MODELED] |
| 1000 kg | 50 | 1153.97 [DERIVED] | 3.6729 [DERIVED] | 141.281 [MODELED] | 86.3259 [DERIVED] | 4.51093 [MODELED] | -91.6668 [MODELED] |
| 1000 kg | 100 | 1153.97 [DERIVED] | 29.3832 [DERIVED] | 1130.25 [MODELED] | 61.0416 [DERIVED] | 17.3104 [MODELED] | -91.8844 [MODELED] |

- Clear win: the pad floats 100 kg on 1.41281 [MODELED] W and 1000 kg on 141.281 [MODELED] W at a 50 um gap, with zero solid contact, and isolates horizontal motion by -70.8894 to -91.8844 [MODELED] dB across 10-200 Hz.
- Honest loss: vertically it is a stiff bearing (fn 61.0416 to 122.083 [DERIVED] Hz, inside the band), so vertical worst-band transmission is 0.0043303 to 17.3104 [MODELED] dB, no isolation at all. Pump power grows with gap cubed.
- Pure opposing water jet (no pad) for 100 kg: 2451.66 [DERIVED] W at 5 m/s, 4903.32 [DERIVED] W at 10 m/s. The restrictor pad needs 1735.27 [DERIVED]x less power than the 5 m/s jet at a 50 um gap.
- Plain floating: a floating or neutrally buoyant body in a rigid tank moves with the tank vertically (0 [DERIVED] dB), because its draft does not change with effective gravity. Floating decouples horizontal motion only.

Hybrid: air-vessel gas spring (the ram-pump air chamber idea) for vertical, pad for horizontal; same two-stage model as Wave-2 (core mass 3, equal stiffness, damping 0.05 [ASSUMED]):

| Gas spring fn | single-stage worst dB | two-stage worst dB | two-stage peak | gas volume L for 100 kg on the pad |
|---|---|---|---|---|
| 2Hz | -26.6675 [MODELED] | -51.2495 [MODELED] | 24.6427 [MODELED] | 4.07269 [DERIVED] |
| 1Hz | -36.9275 [MODELED] | -73.7432 [MODELED] | 24.5809 [MODELED] | 16.2908 [DERIVED] |
| 0.5Hz | -45.0494 [MODELED] | -92.0125 [MODELED] | 24.7172 [MODELED] | 65.163 [DERIVED] |

- The 2 Hz row reproduces Wave-2 (-51.2495 [MODELED] dB two-stage, -26.6675 [DERIVED] single). A 1 Hz air vessel gives -73.7432 [MODELED] dB (22.4937 [DERIVED] dB better) and 0.5 Hz gives -92.0125 [MODELED] dB (40.763 [DERIVED] dB better) at 16.2908 and 65.163 [DERIVED] L of gas. The resonance peak stays near 24.5809 to 24.7172 [MODELED], so the tuned-mass bypass (peak 4.34047 [MODELED]) is still needed on top.

## 9. Venturi jet pump (eductor) for 048 / 050 / 040

Drive 300 kPa gauge [ASSUMED], open suction at 1 atm, losses nozzle 0.05, suction 0.1, throat 0.1, diffuser 0.1 [ASSUMED], vapor pressure 3169 Pa [PUBLISHED].

| Area ratio | max efficiency | entrainment M at max | head ratio N | cavitation onset M |
|---|---|---|---|---|
| 0.1 | 0.312912 [MODELED] | 2.64 [MODELED] | 0.118527 [MODELED] | 4.37 [MODELED] |
| 0.15 | 0.339544 [MODELED] | 1.86 [MODELED] | 0.18255 [MODELED] | 2.75 [MODELED] |
| 0.2 | 0.354131 [MODELED] | 1.41 [MODELED] | 0.251157 [MODELED] | 1.95 [MODELED] |
| 0.25 | 0.361276 [MODELED] | 1.11 [MODELED] | 0.325474 [MODELED] | 1.46 [MODELED] |
| 0.3 | 0.363065 [MODELED] | 0.89 [MODELED] | 0.407938 [MODELED] | 1.14 [MODELED] |
| 0.4 | 0.354287 [MODELED] | 0.6 [MODELED] | 0.590479 [MODELED] | 0.73 [MODELED] |

- Best efficiency 0.363065 [MODELED] at area ratio 0.3, M 0.89. Using a jet pump to run a zero-moving-parts secondary gel loop drops the Wave-2 COP 103.037 [MODELED] to 37.4092 [MODELED], which still beats liquid plus fan 33.6641 [MODELED] only because the fan is not counted in the jet row; with the same fan it is 1/(1/37.4092 + 1/50) = 21.3992 [DERIVED].
- Cavitation limits entrainment to just above the best-efficiency point at each area ratio (for example M 1.14 [MODELED] at area ratio 0.3), so there is little room to push more secondary flow.

## 10. Summary of wins and losses

| Test | Result | Against |
|---|---|---|
| 063 walls, vortex tube | 137.258 [DERIVED] to 173.373 [MODELED] dB full box, past the 158.923 line | uses 1624.13 [MODELED] W; 2-stage Peltier needs 16.2589 [MODELED] W, mini vapor compression 2.72886 [MODELED] W for 250 K |
| 063 vibration | 11.2468 [MODELED]x the 0.1 nm lock on the box | 0.118552 [MODELED] of the lock remote plus enclosure |
| 039 / 042 water | 0.183514 [MODELED] L/kWh | dehumidifier 2 [ASSUMED] L/kWh |
| heat reuse | 0.867 to 0.869 [MODELED] of input as low-grade heat | TEG only 0.00102155 to 0.00162529 [MODELED] |
| 048 / 050 vortex spot | COP 0.166658 [MODELED] | liquid plus fan 33.6641 [MODELED] |
| 040 ram | zero electricity, 1512 to 30672 [MODELED] L/day | 0.645 to 0.9825 [MODELED] waste share |
| 064 ram | net -0.29 [MODELED] with an internal sink | needs an outside fall |
| pad lift | 100 kg on 1.41281 [MODELED] W, horizontal -71.6648 [MODELED] dB | vertical +0.12098 [MODELED] dB, no vertical isolation |
| air-vessel mount | -73.7432 [MODELED] dB at 1 Hz | Wave-2 -51.2495 [MODELED] dB |
| jet pump | efficiency 0.363065 [MODELED] | an electric pump at 0.5 [ASSUMED] |

## 11. Physics limits and leftovers to watch

1. Vortex COP at a 250 K wall is 0.0121063 [MODELED]; the gap to a 2-stage Peltier is 18.2894 [MODELED]x and to mini vapor compression 108.971 [MODELED]x.
2. The full-box vortex wall 235.565 [MODELED] K stays 10.4891 [DERIVED] K above the 225.076 [DERIVED] K needed for the 181.99 parts sum; the total 173.373 [MODELED] dB is 8.617 [DERIVED] dB under 181.99.
3. Air colder than about 250 K frosts unless dried; dryer purge cuts COP to 0.0102904 [MODELED].
4. Cold-air hose flow noise into the optical box is not modeled; remote mounting still leaves 0.118552 [MODELED] of a 0.1 nm lock from airborne sound alone.
5. The cold-end efficiency curve is a fitted shape [ASSUMED], not a measured curve for a chosen tube; bench data is needed.
6. Water capture: 10.8983 [MODELED]x behind a dehumidifier, and most of the yield is aftercooler condensate, not the vortex split.
7. The hydrostatic pad is vertically stiff; the in-band vertical peak reaches 17.3104 [MODELED] dB at 1000 kg and a 100 um gap.
8. Air-vessel mounts keep a 24.5809 to 24.7172 [MODELED] resonance peak; the gas volume grows 4x per halving of fn (65.163 [DERIVED] L at 0.5 Hz for 100 kg); gas temperature drift and leakage are not modeled.
9. Ram delivery at fall 5 m and lift 20 runs past the 62.3205 [DERIVED] m surge limit; ram efficiency vs lift ratio is [ASSUMED].
10. 064 ram: lift ratio 1961.33 [DERIVED] from a 1 m/s current; not usable without an outside fall.
11. Jet pump cavitation onset sits close to best efficiency (M 0.89 vs 1.14 [MODELED] at area ratio 0.3).
12. Fluorescence heat spreading changes the 063 floor by under 3e-6 [MODELED] dB; the wall temperature itself is the lever.

## 12. Build chain

- Today: 063 with a single-mode fiber at 300 K (180.297 [DERIVED] dB) or a 2-stage Peltier cold shield at 250 K (164.134 [DERIVED] dB open); vortex tube only where compressed air is free, mounted 3 m away with a muffler; water hydrostatic pads for horizontal float, gas springs for vertical; rams where a natural fall exists.
- Next: regenerative vortex tube (COP 0.0260748 [MODELED]) on plant compressed air, hot stream to desiccant drying; 1 Hz air-vessel two-stage mount with tuned-mass bypass; jet-pump secondary loops where moving parts must be avoided.
- Advanced: Stirling or mini vapor-compression cold walls toward 77 K (526.428 [DERIVED] dB open) on a pad-plus-gas-spring isolated stage, with tapered diamond-graphite spreading carrying heat evenly to the cold walls and all compressor and hot-side heat reused outward.
