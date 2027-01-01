# 052 Four-way sensing

## Versions retained

- Nov 18 and 21: sense all appropriate functions and a mark list holding the correct behaviors for every device.
- Dec 10 to 11: living logs of normal and not-normal for each connected piece, sensitive flicker measuring, a one-bit log and the heat and energy measure, kept in the sealed Syldrun track (private/059).
- Dec 27: the heat-measuring trick was released and energy frequency for NCC and SSC, then added EM waves, laser or light and multiple laser colors and asked for Step 4 everything vs everything.

## Latest complete design

Purpose: catch wrong-sized bits, spoofed devices and hidden activity by measuring physical signals and comparing them to archives of known devices, and use the same readings to run the code better.

The design: Syldrun's heat-measuring trick detects bits of wrong sizes compared with archives, libraries and logs of all known devices, plus energy frequency, for both NCC and SSC, with EM waves, laser or light and multiple laser colors added. confirmed again on Dec 28 that the owner uses heat measuring.

optional proposal accepted: the readings also improve the code by catching silent faults for failover and steering work around hotspots (optional replies before and; answered "yes please step4 everything vs everything").

Filed form: four channels (heat, power-rail energy frequency, EM emissions, multi-color WDM optical parity) compared with temperature-normalized baselines indexed by signed kernel hash; corroboration across channels for ordinary alarms and a fast path for optical taps; responses to temp-cloud quarantine, rollback, key revocation, path cut or plane failover; and NCC scheduling from the same readings.

Tiers: Table 17 gives three options each in Tier C, M and P, from two channels with 4 colors to four channels with 32 colors (T/60.txt:1477-1498).

Works with: the Temp-cloud undo, the Crystal wrap and hardware path-cut, the Security hooks and multi-CUDA fallback, Sealed backup containers and color control, and the filed known-device list.

## What is in the filed text

- Filing of 12/27/2026 (64/235,581), T/60.txt:1429-1498: Four-modality telemetry, baselines, responses, NCC scheduling and Table 17.
- Filing of 12/27/2026 (64/235,581), T/60.txt:1844-1861: SSC four-modality guard.
- Filing of 12/27/2026 (64/235,581), T/60.txt:3326-3340: Claims 112 to 114.
- Filing of 11/23/2026 (64/205,101), T/15.txt:1172-1172: Correct behaviors for every device in the mark list.


## Missing or altered

- No parts list entry, reference numerals, assembly step or drawing for the four sensing channels. FIGS. 14 to 16 are cited (T/60.txt:1429) but their numerals do not show sensors, and the Part VI parts list omits them (T/60.txt:2499-2566), despite. draft notes.
- The living logs per connected piece, sensitive flicker measuring, the one-bit log and the pasta-maker squeeze that makes the heat and energy measure work better are held in the sealed track (private/059) by the choice and are not in T/60. Only the heat and energy measure itself was released.
- Detection rates, false-positive rates, sensing windows and performance-per-watt figures are assistant model inputs, not the numbers or measurements.

## Assumed values (not measured)

- Given value: None given for this item.
- Assumed value: Sensing windows, false-positive rates, SDC catch rates, containment and performance-per-watt figures, and color counts in Table 17.

## Parts, assembly and drawings

No dedicated parts or assembly text. Related Part VI parts: T/60.txt:2499-2566.

## Scope note

Read all 24 rows tagged to this entry in the source map, searched all rows for heat, energy frequency, EM, laser, light, colors, archives and living logs, and checked ALL-tagged design changes. Quoted 13 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 2038), (row 6238), (row 6426).

## Test inputs

- Intended purpose: Detect hostile or faulty activity from physical signals against known-device baselines and use them for scheduling.
- Metric that matters: Detection, false positives, response time, SDC catch, performance per watt and sensor cost.
- Strongest real-world alternative: A multi-sensor hardware anomaly detector with power and thermal side-channel monitoring.
- Versions to test separately: Heat only; heat plus energy frequency; plus WDM optical; all four; each Table 17 option; with the sealed living logs and one-bit log.
- Combinations from the full day-one set: The known-device list, sense all functions, the sealed living logs and pasta-maker squeeze in private/059, the Temp-cloud undo, the Crystal wrap, Sealed backups and color control, multi-CUDA fallback, and the light, prism and WDM lanes. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/sim_4modality_telemetry_.py; 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/step4/run_step4_4modality_.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-devices/tests/052_sensing/test.py
