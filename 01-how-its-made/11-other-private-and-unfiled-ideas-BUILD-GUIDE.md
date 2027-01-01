# Build Guide: Other Private and Unfiled Ideas

## 1. What It Is

This family covers 9 early-stage, exploratory, or software-modeling entries: civilian fusion mini-sun containment concepts (#176), element-changing/isotope ideas (#177), sealed outline-only notes (#178, #179), private tuning rules for bursty power-gating (#180), Helium GEM lighter-than-air craft (#181), jiggly-hiss heat-floor calorimeter study (#182), private science notes (#183), and the Hunger and Solvency economic models (#184). Several physics entries here are early conceptual outlines with thin build specifications and require benchtop characterization before hardware fabrication.

## 2. Materials

| Subsystem | Commercial / Benchtop Tier | Middle / Prototype Tier | Best / Research Tier |
| --- | --- | --- | --- |
| Helium GEM craft (#181) | Commercial EVOH / Tedlar multi-layer gas-barrier envelope; carbon-fiber gondola frame; Li-ion pack | Ripstop nylon + polyurethane/EVOH laminate hull; thin-film flexible solar skin; brushless ducted thrusters | Ultra-low-permeability metallized fluoropolymer laminate + integrated structural gel/buoyancy cells (permeability over 1 year: to be set by testing) |
| Jiggly-hiss heat floor (#182) | Standard copper/ceramic calorimeter cell, RTD temperature sensors, low-noise DAQ | Vacuum-jacketed differential calorimeter with NIST-traceable reference heater | Cryogenic-to-ambient high-precision thermal-noise test rig (sub-unity floor behavior: to be set by testing) |
| Power-gating tuning (#180) & Economic models (#184) | Standard Linux/Python workstation; open-source time-series & optimization libraries | Hardware power-monitor probe (INA226 / Keysight) + FPGA/MCU bursty power-gate controller | Automated CI backtest suite for Hunger & Solvency models + hardware-in-the-loop power telemetry |
| Civilian fusion / isotope concepts (#176, #177, #183) | Thin build info: conceptual physics outlines only; no validated hardware BOM exists yet | Laboratory vacuum chamber, magnetic confinement coils, and radiation-shielded diagnostics (civilian research only) | Full civilian fusion/isotope test stand gated by independent lab metrology and NRC/radiation safety licensing (all operating parameters: to be set by testing) |

## 3. Parts List (BOM)

- **Helium GEM craft (#181):** Multi-layer EVOH/Tedlar helium bladder, pressure-relief ballonet valve, lightweight carbon-fiber/aluminum gondola, brushless motor/ESC/propeller set, flight controller with GPS/IMU, flexible solar array.
- **Heat-floor bench rig (#182):** Vacuum-insulated calorimeter chamber, matched reference and test thermal loads, calibrated RTD/thermistor array, 24-bit ADC logger.
- **Power-gating tuning (#180):** High-speed MOSFET power-gate switches, current-sense shunt, microcontroller burst scheduler.
- **Hunger & Solvency models (#184):** Pure software; Python/CSV datasets and simulation scripts in `04-trade-secrets/dossiers/184-...`.
- **Entries #176, #177, #178, #179, #183:** No concrete hardware BOM in source files; these are conceptual outlines or sealed high-level notes.

## 4. How Each Part Is Made

- **Helium craft envelope:** Cut EVOH/Tedlar laminate gores on a CNC plotter; impulse-heat-seal or RF-weld seams with 15 to 25 mm overlap; install bonded aluminum inflation/relief ports.
- **Calorimeter rig:** Machine copper thermal-mass block; mount inside a stainless vacuum bell jar with low-conductivity G10 standoffs to minimize parasitic heat leaks.
- **Software models (#184):** Version-controlled Python scripts run against public macroeconomic and food-supply datasets.

## 5. Step-by-Step Assembly

1. **Helium GEM craft:** Leak-test sealed EVOH/Tedlar bladder with dry nitrogen, evacuate, and fill with helium; attach carbon gondola via load-curtain cables; mount thrusters, battery, and flight controller; verify neutral buoyancy trim indoors.
2. **Heat-floor bench test:** Mount test sample and reference resistor inside vacuum calorimeter; pull vacuum; run baseline calibration sweep with known electrical power input before testing any candidate material.
3. **Power-gating & economic models:** Run bursty power-gating scripts on bench MCU/GPU load; run open backtests of Hunger and Solvency models against historical datasets.

## 6. How to Test It and What "Working" Looks Like

- **Helium craft:** 72-hour indoor buoyancy hold test (helium loss rate: to be set by testing) and tethered flight stability test.
- **Heat-floor rig:** Differential calorimetry confirms energy balance within instrument uncertainty; any claimed thermal-floor effect must replicate across blinded calibration runs (to be set by testing).
- **Power-gating tuning (#180):** Measure idle and burst power draw on oscilloscope; working means clean wake latency with zero brownout resets.
- **Hunger & Solvency models (#184):** Out-of-sample backtest reproducibility on public data.

## 7. Options, Choices, and Tiers

- **Tier 1 (Cheapest / Software & Bench Ready):** Bursty power-gating tuning (#180) + Hunger and Solvency software models (#184).
- **Tier 2 (Middle / Benchtop Hardware):** Helium GEM craft prototype (#181) with COTS EVOH/Tedlar bladder + differential calorimeter test rig (#182).
- **Tier 3 (Best / Long-Horizon Civilian Physics):** Civilian fusion mini-sun (#176), isotope/element-changing concepts (#177), and private science notes (#183), strictly gated by independent lab metrology and civilian radiation licensing.

## 8. Safety Notes

- **Helium & aviation:** Follow FAA Part 107 / unmanned free-balloon rules; never breathe helium (asphyxiation hazard); tether indoor/outdoor prototypes.
- **Radiation & fusion concepts (#176, #177):** Strictly civilian research scope. Never operate high-voltage plasma or neutron-producing apparatus without institutional radiation-safety oversight, shielding, and dosimetry.
- **Sealed outlines (#178, #179):** Kept strictly to existing descriptive records; no new weapon or hazardous capability is added.

## 9. Source Files in This Repo

- `04-trade-secrets/dossiers/176-fusion-mini-sun-294.md` through `184-hunger-model-and-solvency-debt-model-325-326.md`
- `04-trade-secrets/dossiers/IMPROVED-DESIGN.md`
- `03-unfiled/improved-designs/11-other-private-and-unfiled-ideas/IMPROVED-DESIGN.md`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`
