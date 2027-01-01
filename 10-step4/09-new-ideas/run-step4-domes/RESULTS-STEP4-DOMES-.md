# Step 4 Combine & Physics Optimization Results - Modular Interconnected Breathable Active-Optics Hex Dome & Comms Hub 

- **Inventor:** the project
- **Date:** Thursday, Dec 17, 2026 (America/Los_Angeles, PT)
- **Source Messages:** ``, ``, ``
- **Verification Script:** `sim_step4_domes_.py` (exit 0, all assertions passing)
- **Status:** Unfiled engineering optimization and Step 4 all-against-all combine (nothing filed, sent, paid, or published).

## Executive Summary - Exact Winners
- **#1 Dome Shape:** **Hex-Body Capsule Dome** (6 flat vertical/canted hexagonal perimeter walls + faceted low-profile domed roof, `h/D = 0.35`) - middle composite score **`86.6000`** (worst `79.7500`, best `92.6000`), **`1.0000` (100.00%)** cluster land utilization, **`1.0000`** usable floor fraction, lowest acoustic echo-focusing risk (`0.22`), and shared flat walls that act as wide inter-dome transit/airflow portals.
- **#1 Cluster Geometry:** **Interconnected Honeycomb Multi-Dome Clusters (`N = 7` or `N = 19` Hex-Body Capsule Domes)** - `N = 7` cuts exterior perimeter wall area by **`57.1429%`** (`12` shared portal walls); `N = 19` cuts exterior wall area by **`73.6842%`** (`42` shared portal walls).
- **Best Span Diameter Sweet Spot:** **`D = 100 m`** (`rel_cost = 1.0000` minimum installed cost per `m^2`, `27.527 kg/m^2` ribs, `8.1040 MN` uplift) with **`100-150 m`** as the optimal modular band (`D = 150 m` is only `1.1125x` cost for `2.25x` clear span area). Single mega-domes explode in cost (`500 m` = `7.8068x`; `1000 m` = `57.3591x`).
- **Best Material & Hybrid Weave Ratio:** **Multi-Layer Breathable/Stretchable ETFE/ePTFE** with **`30%` active smart weave + `70%` clear breathable span** (`75.2006` composite score, `74.200%` visible daylight, `71.280%` summer IR rejection, `10.0980 W/m^2` daily average solar harvest, `0.1844 ACH` passive venting, `0.5859` NRC, `USD 561.00/m^2`), with **`20%` active + `80%` breathable ETFE/ePTFE** a close `#2` (`74.5359`, `USD 434.00/m^2`, `78.800%` daylight, `0.2107 ACH`).
- **Best Joints & Overhead Comms Hub:** **Self-Centering Tapered-Cone Collar + Foaming/Damped Gasket** (`94.8`, `19.5 dB` damping, `3.45x` safety factor at `150 km/h`) for panels + **Racklink Structural Rail** (`88.6`) for portals. Canopy delivers **`74.1181%`** clear sky above `15 deg` elevation, **`+30.002 dB`** middle margin on `10 Gbps` LEO FSO (`1550 nm`), **`506.72 Mbps`** GEO Ka-band relay, and **`68.0 / 86.0 / 94.0 Gbps`** inter-dome optical backbone hops under `HSYLCTL1`.
- **Full Step 4 All-Against-All Combine:** `3,100` items (`450/450` master rows + `HSYLCTL1` + 5 new dome knobs), `9,606,900` directed pairs (`0` skipped), `top10_concentration` dropped from `0.3554` to `0.1328` (max hub `0.2435`, `0` hubs above `40%`), `126,769` earlier pairs revived.

## 1. Dome & Cluster Shape Comparison (Sim 1)
| Rank | Geometry | h/D | Wind Uplift |Cp| (B/M/W) | Arch Eff (M) | Echo Risk (M) | Usable Floor | 2D Land Util | Composite (W / M / B) |
|---:|---|---:|---|---:|---:|---:|---:|---|
| 1 | Hex-Body Capsule Dome (6 flat walls + faceted low dome) | 0.35 | 0.72 / 0.88 / 1.05 | 0.90 | 0.22 | 1.0000 | 1.0000 | 79.7500 / **86.6000** / 92.6000 |
| 2 | Vaulted Capsule / Barrel Arch (Stadium L/D = 2.0) | 0.40 | 0.70 / 0.96 / 1.18 | 0.85 | 0.55 | 0.9400 | 0.9719 | 66.2374 / **75.5374** / 85.2374 |
| 3 | Low-Profile Ellipsoidal / Flattened Dome (h/D = 0.30) | 0.30 | 0.75 / 0.90 / 1.08 | 0.78 | 0.72 | 0.8600 | 0.9069 | 62.0380 / **69.7380** / 77.0880 |
| 4 | Geodesic Hex-Pentagon Hemisphere (h/D = 0.50) | 0.50 | 1.05 / 1.20 / 1.38 | 0.94 | 0.92 | 0.9850 | 0.9069 | 56.8130 / **63.3130** / 69.4630 |

### Interconnected Honeycomb Multi-Dome Clusters (`D = 150 m` Hex-Body Capsule Domes)
| N Domes | Outer Walls | Shared Portal Walls | Exterior Wall Reduction (%) | Total Floor Area (m^2) | Total Area (km^2) | Ext Perim/Area (m^-1) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 6 | 0 | 0.0000% | 19,485.57 | 0.019486 | 0.026667 |
| 3 | 12 | 3 | 33.3333% | 58,456.71 | 0.058457 | 0.017778 |
| 7 | 18 | 12 | 57.1429% | 136,399.00 | 0.136399 | 0.011429 |
| 19 | 30 | 42 | 73.6842% | 370,225.86 | 0.370226 | 0.007018 |

## 2. Span Diameter Sweep (Sim 2 - Worst / Middle / Best Cases)
Middle case: `150 km/h` wind (`q = 1,063.37 Pa`), `1.2 kPa` snow, `4.5 m` hex panels. Best: `100 km/h`, `0.5 kPa`, `6.0 m` panels. Worst: `220 km/h`, `2.5 kPa`, `3.0 m` panels.

| D (m) | Plan Area (m^2) | Hoop Tension Mid (N/m) | Rib Mass Mid (kg/m^2) | Wind Uplift Mid (MN) | Seismic Shear Mid (MN) | Panels (4.5 m) | Rel Cost/m^2 (B / M / W) |
|---:|---:|---:|---:|---:|---:|---:|---|
| 50 | 2,165.06 | 24,565.29 | 16.408 | 2.0260 | 0.0893 | 204 | 1.4091 / **1.4295** / 1.4685 |
| 100 | 8,660.25 | 49,130.59 | 27.527 | 8.1040 | 0.5460 | 815 | 0.9603 / **1.0000** / 1.0757 |
| 150 | 19,485.57 | 73,695.88 | 42.357 | 18.2339 | 1.7953 | 1,834 | 1.0405 / **1.1125** / 1.2497 |
| 200 | 34,641.02 | 98,261.18 | 60.611 | 32.4158 | 4.4319 | 3,260 | 1.2857 / **1.4071** / 1.6384 |
| 300 | 77,942.29 | 147,391.76 | 106.924 | 72.9356 | 17.0518 | 7,334 | 2.2293 / **2.5208** / 3.0766 |
| 500 | 216,506.35 | 245,652.94 | 237.621 | 202.5988 | 102.8654 | 20,371 | 6.7239 / **7.8068** / 9.8709 |
| 1000 | 866,025.40 | 491,305.88 | 784.761 | 810.3953 | 1340.8127 | 81,482 | 48.8757 / **57.3591** / 73.5297 |

## 3. Hybrid Active-Smart vs Regular Clear Mesh Weave Ratios (Sim 3)
Primary substrate: **Multi-Layer Breathable/Stretchable ETFE/ePTFE** (PV efficiency strictly bounded below 33.7% Shockley-Queisser limit: `14%` worst, `18%` middle, `24%` best, `x 0.85` BOS; zero over-unity).

| Active Weave (%) | Daylight T_vis (%) | Summer IR Rej (%) | Avg Solar Harvest (W/m^2) | Peak Harvest (W/m^2) | Breathable Flow (L/m^2/s) | Passive ACH | Acoustic NRC | Cost (USD/m^2) | Score (W / M / B) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 5% | 85.700% | 26.880% | 1.6830 | 7.2675 | 1.5675 | 0.2502 | 0.5601 | 243.50 | 63.8844 / **69.4489** / 70.0390 |
| 10% | 83.400% | 35.760% | 3.3660 | 14.5350 | 1.4850 | 0.2371 | 0.5714 | 307.00 | 65.0432 / **71.5414** / 72.7217 |
| 15% | 81.100% | 44.640% | 5.0490 | 21.8025 | 1.4025 | 0.2239 | 0.5779 | 370.50 | 66.1290 / **73.5610** / 75.3314 |
| 20% | 78.800% | 53.520% | 6.7320 | 29.0700 | 1.3200 | 0.2107 | 0.5820 | 434.00 | 66.8021 / **74.5359** / 77.5284 |
| 30% | 74.200% | 71.280% | 10.0980 | 43.6050 | 1.1550 | 0.1844 | 0.5859 | 561.00 | 67.3953 / **75.2006** / 81.1694 |
| 50% | 65.000% | 92.000% | 16.8300 | 72.6750 | 0.8250 | 0.1317 | 0.5846 | 815.00 | 65.2235 / **73.1718** / 81.6863 |
| 100% | 42.000% | 92.000% | 33.6600 | 145.3500 | 0.0000 | 0.0000 | 0.5580 | 1450.00 | 48.1758 / **56.4815** / 57.0558 |

### Substrate Comparison at `20%` and `30%` Active Weave (Middle Case)
- **Multi-Layer Breathable/Stretchable ETFE/ePTFE:** at `20%` -> score `74.5359`, `ACH = 0.2107`, `NRC = 0.5820`, `USD 434.00/m^2`; at `30%` -> score `75.2006`, `ACH = 0.1844`, `NRC = 0.5859`, `USD 561.00/m^2`.
- **Multi-Wall Clear Polycarbonate:** at `20%` -> score `52.3431`, `ACH = 0.0000`, `NRC = 0.2100`, `USD 482.00/m^2`; at `30%` -> score `55.1297`, `ACH = 0.0000`, `NRC = 0.2279`, `USD 603.00/m^2`.
- **Laminated Low-E Architectural Glass:** at `20%` -> score `51.3582`, `ACH = 0.0000`, `NRC = 0.1449`, `USD 626.00/m^2`; at `30%` -> score `53.9522`, `ACH = 0.0000`, `NRC = 0.1652`, `USD 729.00/m^2`.

## 4. Modular Joints, Thermal Ribs & Overhead Wireless / Laser / Space-Link Relay Hub (Sim 4)
- **Thermal expansion over `-40 C` to `+55 C` (`dT = 95 K`) on a `4.5 m` panel:** CFRP rib `1.0688 mm`, Steel rib `5.13 mm`, Aluminum rib `9.8325 mm`, ETFE span `38.475 mm` (absorbed by stretchable border).

| Coupler Family | Align Tol (mm) | Thermal Slip (mm) | 150 km/h Gust SF (W/M/B) | Vib Damping (W/M/B dB) | Seal Rating | Score (M) |
|---|---:|---:|---|---|---|---:|
| Self-Centering Tapered-Cone Collar + Foaming/Damped Gasket | 0.15 | 14.0 | 2.60 / 3.45 / 4.20 | 14.0 / 19.5 / 24.0 | IP68 weather-tight + thermal-break | **94.8** |
| Quick-Swap Snap-Lock Coupler + Elastomer-Foam Seal | 0.80 | 11.0 | 2.05 / 2.75 / 3.40 | 10.5 / 14.5 / 18.0 | IP66 rapid-replace panel seal | **84.2** |
| Modular Racklink Structural Rail + Damped Pad | 1.20 | 16.0 | 2.35 / 3.10 / 3.80 | 11.5 / 16.0 / 20.0 | IP67 inter-dome portal busbar/rail | **88.6** |

### Overhead RF / FSO Laser / Satellite Relay Hub Link Budgets
- **Clear-aperture sky access (`>15 deg` elevation):** `74.1181%` of upper hemisphere solid angle (`98.5%` ETFE RF transparency).
- **LEO Satellite FSO Downlink (`1550 nm`, `2 W` tx, `0.25 m` canopy rib aperture, `10 Gbps` coherent rx `-38 dBm`):**
  - Best (`550 km`, `0.5 dB` atm): `P_rx = -1.243 dBm`, margin `+36.757 dB` (`LOCKED_FSO`)
  - Middle (`800 km`, `3.0 dB` atm): `P_rx = -7.998 dBm`, margin `+30.002 dB` (`LOCKED_FSO`)
  - Worst (`1100 km`, `15.0 dB` heavy cloud): `P_rx = -24.264 dBm`, margin `+13.736 dB` (dense storm cloud >30 dB triggers automatic Ka-band RF fallback).
- **GEO Satellite Ka-Band RF Relay (`35,786 km`, `20 GHz`, `2.0 m^2` canopy phased-array weave, `48.62 dBi` gain, `100 MHz` BW):**
  - Best (`0.5 dB` rain): `SNR = 25.448 dB`, practical `549.75 Mbps` (Shannon bound `845.78 Mbps`)
  - Middle (`2.5 dB` rain): `SNR = 23.448 dB`, practical `506.72 Mbps` (Shannon bound `779.58 Mbps`)
  - Worst (`10.0 dB` heavy rain): `SNR = 15.948 dB`, practical `346.71 Mbps` (Shannon bound `533.4 Mbps`)
- **Inter-Dome Optical Backbone (`150 m` hop, `100 Gbps` SuperCable + FSO rib-to-rib + `HyperID` + `HSYLCTL1`):** worst `68.0 Gbps` (`0.68`), middle `86.0 Gbps` (`0.86`), best `94.0 Gbps` (`0.94`).
- **Honest `needs_sim` Flags:**
  - `needs_sim`: Long-term UV/dust optical aperture fouling rate (field-calibrated weather data required)
  - `needs_sim`: Multi-hour dense-fog/storm FSO-to-RF seamless handoff jitter under 150 km/h canopy flex

## 5. Step 4 Full Portfolio Two-Way Combine Results (``/`` Standing ALL Rule)
- **Corpus:** `3,100` total items (`450/450` master rows + `HSYLCTL1` + `NEWK_` + 5 new dome knobs).
- **Directed Pairs Scored:** `9,606,900` / `9,606,900` (`0` skipped).
- **Hub-Fair Concentration (`step4_scorer.hub_fair_scores`):** `top10_concentration` dropped from `0.3554` to **`0.1328`**; max single hub share dropped from `0.6013` to **`0.2435`** (`0` hubs above `40%`).
- **Revived Earlier Pairs:** `126,769` | **Low-Ranked Cycled Back:** `543,433`.

### Top 15 Newly Discovered Dome x Portfolio Pairings
| Rank | Two-Way Score | Dome Knob | Portfolio Partner | Partner Description |
|---:|---:|---|---|---|
| 1 | 3.5506 | `DOME-COMMS-HUB-1` | `INV-362` | Syldrun software runs the count, using whichever of the measuring methods fits, in conjunc |
| 2 | 3.5414 | `DOME-COMMS-HUB-1` | `INV285` | EYE-LIKE SENSING of all kinds: compound arrays (wide view, no moving parts), mantis-shrimp |
| 3 | 3.5289 | `DOME-COMMS-HUB-1` | `INV275` | SYLDRUN BAIT / DECEPTION LAYER: baits with no legitimate use placed all over the invention |
| 4 | 3.5021 | `DOME-COMMS-HUB-1` | `INV317` | SEE-THROUGH + LOW-HEAT CRAFT AND ADAPTIVE SKINS (civilian side open): "use my thin |
| 5 | 3.4907 | `DOME-COMMS-HUB-1` | `HMOBIUS-TIER1` | chips / prism builds made WITH and WITHOUT the Mobius-map design tool: without still very  |
| 6 | 3.4784 | `DOME-COMMS-HUB-1` | `PTHROTL1` | row#148 Card 2 path / flow throttle-check: when the tough road is at a standstill or super |
| 7 | 3.4784 | `DOME-COMMS-HUB-1` | `PSTACKROT1` | row#148 Card 2 path / flow throttle-check: when the tough road is at a standstill or super |
| 8 | 3.4784 | `DOME-COMMS-HUB-1` | `INV148` | Card 2 path / flow throttle-check: when the tough road is at a standstill or super slow, t |
| 9 | 3.4764 | `DOME-COMMS-HUB-1` | `HSILAPP1` | row#247 Silicon applied to a storecell-feed or store-feed concept, or to a silicon core, o |
| 10 | 3.4764 | `DOME-COMMS-HUB-1` | `INV181` | Direction, 100% project: use all of the already-logged stuff, words, ideas, and methods to  |
| 11 | 3.4764 | `DOME-COMMS-HUB-1` | `INV247` | Silicon applied to a storecell-feed or store-feed concept, or to a silicon core, or to a c |
| 12 | 3.4764 | `DOME-COMMS-HUB-1` | `PSILAPP1` | row#247 Silicon applied to a storecell-feed or store-feed concept, or to a silicon core, o |
| 13 | 3.2383 | `DOME-JOINTS-RIBS-1` | `HFUELBATT-INDEX-T4128U1` | INDEX (pointers to the existing text, no new spec) of the fuels, batteries and energy conv |
| 14 | 3.2190 | `DOME-JOINTS-RIBS-1` | `INV317` | SEE-THROUGH + LOW-HEAT CRAFT AND ADAPTIVE SKINS (civilian side open): "use my thin |
| 15 | 3.2123 | `DOME-CLUSTER-1` | `INV325` | IN-SITU HUNGER MODEL (the project-tooling share "In-Situ Hunger Model: 3D Climate Solution", |

### Top Partners by Individual Dome Knob
- **`DOME-CLUSTER-1`** (`2716` nonzero open partners): `INV325` (3.2123), `HENG-SPLIT-TRIPOD-T4124U1` (3.1743), `HMATSTR1` (3.1564)
- **`DOME-BREATHABLE-MEMBRANE-1`** (`2722` nonzero open partners): `HRAILTHRU1` (3.0734), `PICK210` (3.0699), `HCANTRAP1` (2.9781)
- **`DOME-HYBRID-WEAVE-1`** (`2716` nonzero open partners): `HLATHGHUB1` (3.1309), `PICK--2` (3.1154), `HCLEANCHIP1` (3.1154)
- **`DOME-COMMS-HUB-1`** (`2722` nonzero open partners): `INV-362` (3.5506), `INV285` (3.5414), `INV275` (3.5289)
- **`DOME-JOINTS-RIBS-1`** (`2716` nonzero open partners): `HFUELBATT-INDEX-T4128U1` (3.2383), `INV317` (3.2190), `PTHROTL1` (3.1499)
