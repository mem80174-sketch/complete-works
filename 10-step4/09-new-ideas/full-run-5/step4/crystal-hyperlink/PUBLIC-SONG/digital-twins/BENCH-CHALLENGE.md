# BENCH CHALLENGE: build it, run it, beat our floor

The twins say how small an effect each home rig could catch. The challenge is to build the real rig, show your floor, and report honestly, null results included.

1. **Build** the TIER-1 rig from `../DETECTOR-BUILD.md`, in the order given in `../../BUILD-ORDER.md`: oil laser lever, smoke PIV, still point / dark port, KNOWN-FAINT-REFERENCE, orientation flip, thermal floor. Budget under $300. Follow the safety notes (eye-safe Class 2 laser of 1 mW or less, no combustion beyond one incense stick in a ventilated room, no high voltage beyond a current-limited supply, no lead water, no radioactive sources).
2. **Calibrate first.** Recover the KNOWN-FAINT-REFERENCE at the dark port every session. A session that does not recover it is void.
3. **Freeze** your analysis (hash it) before you take data. Use the stimulus order from `../evolve/EVOLVE-SEARCH-RESULTS-.json`, randomized among equivalent sequences with a logged seed.
4. **Run** song, timing-scrambled, non-antiphase, silence and ghost pass-through controls.
5. **Report**: your measured floor per channel against the twin floor (README table), raw data and code, every null, the calibration recovery, and environment logs (temperature, humidity). A candidate needs global 5 sigma, must appear in at least 2 independent senses, must be absent in controls, and must follow its predicted scaling (orientation, T60, Sun phase where relevant).
6. **Beat our floor**: a smaller minimum detectable eps on real hardware, with the calibration recovered, is a win even if every result is null. A publishable null with a good floor is a real contribution.

What does NOT count: any entanglement-mediated signal (no-signaling theorem: classify it as a leak), a single-channel blip, anything that fails calibration, or anything that does not survive the controls.

## RIG-NETWORK (many home rigs, one clock)
- **Time stamps:** GPS module with PPS output (u-blox NEO-6M/M8N class, ~$12-20) on the ESP32 interrupt: ~1 us. Phone GNSS time or NTP: ~1-50 ms. Log UTC ns timestamps. BOM add-on: GPS-PPS module ~$12-20 (optional; phone GNSS/NTP is free and good enough for slow sweeps).
- **Common data format:** Per site: one CSV/Parquet per session, columns utc_ns, channel, value, unit, calib_flag; a JSON header with rig id, coarse lat/lon (1 deg), firmware hash, prereg hash, KNOWN-FAINT recovery result.
- **Participant privacy:** Coarse location only (rounded to 1 deg, about 100 km); no names, addresses or exact coordinates; random rig IDs; participants can withdraw data; no audio of rooms beyond the measurement band is uploaded.
- **Coincidence analysis** (`rig_network.py`): local flukes are random, while a common or sweeping signal lines up in time across sites and fits one direction of arrival. With every site at z = 2 (invisible alone):

| N rigs | detection fraction | expected network z |
|---|---|---|
| 1 | 0.005 | 2.0 |
| 2 | 0.033 | 2.8 |
| 4 | 0.245 | 4.0 |
| 8 | 0.812 | 5.7 |
| 16 | 0.998 | 8.0 |
| 32 | 1.000 | 11.3 |
| 64 | 1.000 | 16.0 |

Common-signal network z grows ~ a sqrt(N): with per-site z = 2 (invisible at any single rig), ~8 rigs reach 80% detection and 16 reach ~100% at a global threshold covering 1e4 look-elsewhere trials. Accidental k-fold coincidences fall ~ (fluke rate)^k x window^(k-1). Timing: a 300 km/s sweep crosses Earth in ~42 s, so NTP (10 ms) is enough; for light-speed signals (~42 ms across Earth) NTP gives ~10-15 deg DOA error and GPS-PPS is needed. In practice each rig's own event-time resolution (its response time, ~0.1-1 s for oil/smoke/droplet) dominates the DOA error, not the clock: ~1 s on a 42 s crossing is about a 1-3 deg-per-site-scale error before averaging. Precedent: GNOME: a global network of optical magnetometers searching for exotic-field transients (Afach et al., Nature Physics 17, 1396 (2021)).

## Blind salting
Before any real analysis, a second person salts the data streams (`blind_salt.py`) and commits the key hash in a prereg addendum. Twin dry run: 36 hidden injections in 160 rig-sessions; per-rig rule recovered 32/36 (89%) with 2 false positives (1.6%); eps recovered at a median 1.07 x truth (IQR 0.97-1.13).

## Lock-in, dummy rig, material swap
Run every protocol with the 13 s ON/OFF lock-in (m-sequence as a check), next to an undriven dummy rig, and repeat across fluids and beads. Details and twin numbers: `virtual-bench/VIRTUAL-BENCH.md` (LOCK-IN, DUMMY-RIG, MATERIAL-SWAP). Code: `python lockin_dummy.py`, `python material_swap.py`.
