# telecom / photodiodes / UV-radio-IR mix — public-physics sim

Written:, America/Los_Angeles. PRIVATE. NOT A FILING. 100% the project; review is not a co-inventor.

project (typo-accurate): "."

## What is the vs PUBLIC

- **HPDTEL1:** using telecom and photodiode device physics/math as levers on the path / interconnect / detector family (responsivity, QE, bandwidth, dark current, coupling loss), under Syldrun as control.
- **PPDTEL1 (PUBLIC):** the standard photodiode and telecom device equations standing alone (R = η λ / 1.2398 A/W with λ in µm, Iph = R Popt η_c, f_3dB vs capacitance or transit time, dark current as noise not signal). Not the.
- **HSPECMIX1:** mixing UV, radio, and infrared concepts, and long-distance space/free-space travel, into the already-logged path / interconnect family.
- **PSPECMIX1 (PUBLIC):** Friis free-space path loss, Beer's-law atmospheric attenuation, diffraction / aperture tradeoffs, and the usual band properties standing alone. Not the.
- **HNEWPD1 (the patentable-CANDIDATE):** creating new diodes, photodiodes, and new telecoms. Prior-art check and real fab are required. A sim does not invent a device.
- **PNEWPD1 (PUBLIC):** existing public diode, photodiode, and telecom device classes standing alone. Not the.

## Photodiode illustrations (PUBLIC textbook cases, not the measurements)

| case | QE | λ (µm) | R (A/W) | coupling | Iph at 1 µW (A) | unused optical W | recaptured W |
|---|---|---|---|---|---|---|---|
| worst | 0.3 | 0.85 | 0.2057 | 0.3 | 6.170141e-08 | 9.100000e-07 | 4.550000e-08 |
| mid | 0.8 | 1.55 | 1.0001 | 0.63 | 6.300803e-07 | 4.960000e-07 | 7.440000e-08 |
| best | 0.95 | 1.55 | 1.1877 | 0.9 | 1.068886e-06 | 1.450000e-07 | 4.350000e-08 |

QE and coupling stay under 100%. Recapture stays <= the unused optical return. Dark current is a noise/offset term, not a source of bits or watts. Bandwidth vs capacitance or transit time is needs_measurement for any the device.

## Propagation illustrations (PUBLIC, not the measurements)

Friis received power from 1 W, unity gains. Atmosphere applied on 1 m and 1 km only, with order-of-magnitude clear-air alphas (radio ~1e-6 /m, IR window ~1e-4 /m, UV ~1e-2 /m). The 1000 km column is vacuum Friis only (space: no air, still 1/d^2).

- **radio_2p4GHz** (λ = 1.249e-01 m):
  - 1m: Friis 9.881e-05 W, after atmosphere 9.881e-05 W (-40.1 dB vs 1 W)
  - 1km: Friis 9.881e-11 W, after atmosphere 9.871e-11 W (-100.1 dB vs 1 W)
  - 1000km_vacuum_friis_only: Friis 9.881e-17 W, after atmosphere 9.881e-17 W (-160.1 dB vs 1 W)
- **ir_1550nm** (λ = 1.550e-06 m):
  - 1m: Friis 1.521e-14 W, after atmosphere 1.521e-14 W (-138.2 dB vs 1 W)
  - 1km: Friis 1.521e-20 W, after atmosphere 1.377e-20 W (-198.6 dB vs 1 W)
  - 1000km_vacuum_friis_only: Friis 1.521e-26 W, after atmosphere 1.521e-26 W (-258.2 dB vs 1 W)
- **uv_300nm** (λ = 3.000e-07 m):
  - 1m: Friis 5.699e-16 W, after atmosphere 5.643e-16 W (-152.5 dB vs 1 W)
  - 1km: Friis 5.699e-22 W, after atmosphere 2.587e-26 W (-255.9 dB vs 1 W)
  - 1000km_vacuum_friis_only: Friis 5.699e-28 W, after atmosphere 5.699e-28 W (-272.4 dB vs 1 W)

Public mid SMF fiber over 10 km is about 2.0 dB (0.2 dB/km illustration). That is a different stack from free-space.

## Honesty

Free-space and space (vacuum) long-range propagation is real: power still falls with distance (Friis 1/d^2 in far-field), atmosphere can tax UV hard and can tax IR in weather, and radio often covers farther for a given aperture at the cost of bandwidth and antenna size. That does NOT manufacture watts, and it does NOT automatically beat on-package or short-reach solid/fiber tradeoffs, which are usually coupling-, loss-per-length-, and heat-limited rather than horizon-limited. Data-rate potential can be higher at optical carriers; delivery and pointing can be harder. needs_measurement for any the mix.

Creating new diodes, photodiodes, and new telecoms is a patentable-CANDIDATE direction only. A sim cannot invent a device. Prior-art check and real fab/measurement are required. No device, material, or ev number was invented here.

## Headlines (unchanged)

- energy_door: 1.875 vs 2.8 — moved: False, closed: False, needs_measurement
- path_cap: 1.167 — moved: False, closed: False, needs_measurement
- store_feed: 1.198 / generous 1.258 — moved: False, closed: False, needs_measurement

## Verdict

HPDTEL1 (telecom/photodiode math as levers) is a real public-physics direction: responsivity, QE, bandwidth, dark current, and coupling honestly bound a detector, always under 100% for QE and coupling, and recapture of unused optical stays <= the unused return. HSPECMIX1 (UV / radio / IR and long-distance 'space' mix into the path family) is a real propagation direction and does not make watts or cancel on-package reach tradeoffs. HNEWPD1 is a patentable-candidate only, not a sim-invented device. None of this moves or closes energy door 1.875 vs 2.8, leftover path cap 1.167, or store-feed 1.198 / generous 1.258. needs_measurement. No invented ev. No over-unity. Headlines unchanged.

Self-test: PASS

Nothing filed.
