# Fuel-as-coolant property set, used in the fin sweep

PRIVATE. 29 Nov 2026. Not a recommendation to pump fuel as a coolant. Every fuel mode has a flash / safety flag. Sealed military fuel is named only; no details from `new-fuel-/sealed/S-E-MILITARY-FUEL-POWER-FILE-READY-SEALED.md` are copied here.

Sources for the *list* of the fuels and diesels: `09-new-ideas/new-fuel-/RESULTS-.md`, `09-new-ideas/fuel-energy-/FUEL-ENERGY-.md`, and a search of `WORDS-MASTER.txt` (diesel, biodiesel, e-diesel, "new fuel"; the specific chemical names such as JP-10 and dibenzyltoluene come from the study, not from the everyday wording).: .

The original three coolants (water, dielectric, mineral oil) are unchanged from `_LIQ73` .

| Mode | T_ref, °C | k, W/m·K | rho, kg/m³ | nu, m²/s | cp, J/kg·K | Flash, °C | Sourced | Assumed | Safety flag |
|---|---:|---:|---:|---:|---:|---:|---|---|---|
| water | 25 | 0.60 | 1000 | 7e-7 | 4180 | n/a | prior _LIQ73 | — | none |
| dielectric (fluorinated class) | 25 | 0.065 | 1700 | 7e-7 | 1100 | n/a (confirm grade) | prior _LIQ73 | all dielectric properties in that table | confirm grade |
| oil (mineral-oil class) | ~40 | 0.13 | 850 | 1.0e-5 (10 cSt) | 1900 | not in prior table | prior _LIQ73 | flash not stored previously | confirm oil flash |
| diesel (ULSD class) | 20 | 0.14 | 830 | 3.614e-6 | 2050 | min 52 | Engineer Underground ~20 °C table (CRC / Çengel-type); flash ASTM D975 No. 2 min | — | flammable; keep leak/bulk below flash |
| JP-8 / F-34 class | ~15 | 0.13 | 820 | 2.93e-6 | 2000 | min ~38 | Martinez kerosene / Jet A-1 row; JP-8 flash minimum | beta = diesel-class 8.3e-4 | flammable, lower flash than ULSD |
| renewable diesel (HVO) | 40 | 0.14 | 780 | 3.0e-6 | 2050 | min 59 (range 59 to >125) | CRC-673 / DP-08-18 Table 3.2 for rho, vis, flash | **k and cp assumed = diesel 20 °C table**; beta = diesel-class; vis is 40 °C | flammable |
| biodiesel B100 | 40 | 0.144 | 880 | 4.0e-6 | 1940 | typ. 130 | AFDC basics (rho, vis range, flash); Fuel 285 (2021) 119049 for k and cp | nu mid of 1.9–6.0 cSt at 40 °C; beta = diesel-class | combustible; flash much higher than ULSD |
| e-diesel / e-kerosene (drop-in) | 20 | 0.14 | 793 | 3.614e-6 | 2050 | 52 assumed | rho from 34.5 MJ/L / 43.5 MJ/kg | **k, nu, cp, flash, beta assumed drop-in diesel** | flammable; treat as diesel |
| dense e-cycloalkane (JP-10-class) | 25 | 0.1114 | ~931.7 | 2.9697e-6 | ~1588 | 54.4 | NIST IR 6640 (k near 300 K, nu at 298.15 K, density table); flash MIL-DTL-87107 / Haltermann SDS | **rho interpolated** 283–353 K table; **cp interpolated** from Fortin MDSC endpoints 1.282 J/g·K at 233 K and 2.266 at 442 K; k = mean of ~302 K, 0.067 MPa NIST points | flammable |
| e-methanol / methanol | 20 | 0.20 | 791 | 0.746e-6 | 2530 | ~11 | Engineer Underground ~20 °C table; flash standard methanol SDS / NFPA ~11 °C | beta 1.20e-3 not pinned to one table this run | **HIGH FIRE RISK** (flash below room temperature); toxic; model mode only |
| LOHC dibenzyltoluene (40 °C) | 40 | 0.1279 | 1029 | 16.4e-6 | 1630 | 219 COC | Eastman Marlotherm SH product guide (MT10741) 40 °C row and flash 219 °C | beta from 20–40 °C density slope | combustible HTF; much higher flash; at 20 °C nu = 47.3 cSt (same guide), sluggish until warm |

Named but not swept as ambient pumped liquids: LNG / e-methane (cryogenic); liquid hydrogen (cryogenic); ammonia pressurized liquid (toxic refrigerant; a sourced state was not locked in time); CNG / 700-bar H2 (gas); iron powder, metal hydride, Al-seawater, Al-air, batteries (not pumped liquids); concept-only boron / strained-cage / self-oxidizing classes (no routes); **S-E-MILITARY-FUEL-POWER-FILE-READY-SEALED** (named only).
