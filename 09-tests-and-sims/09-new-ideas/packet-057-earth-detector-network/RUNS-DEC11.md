# RUNS, JX-PPA-057, Dec 11, 2026

Source runs: SUPER-COMBINE-DEC10-R2 and R3 (rows EDN-POWER, EDN-DAMP, EDN-LOC, surge recapture; CH3-CATCH, CH3-DAMP, DCX5-SENSOR). Labels as in the spec. No measured value is rounded.

| Row | Values (worst / mid / best) | Label |
|---|---|---|
| CH3-CATCH | 1.4629 / 2.3607 / 2.4709 bistable over linear catch, multi-tone bands | MODELED |
| EDN-POWER | 1.0 / 2.3607 / 2.4709 sensor duty vs linear catcher | DERIVED from MODELED |
| EDN-DAMP | 0.707107 / 0.316228 / 0.1 rms left at 50 / 90 / 99 percent cancel | DERIVED |
| EDN-LOC | 1.0 / 0.5 / 0.25 scatter vs 4 stations (N 4 / 16 / 64) | DERIVED |
| Surge | 0.7 / 0.85 / 0.95 share returned or held | DERIVED, converter ASSUMED |

Leftover to watch (exact gap kept): EDN-POWER worst 1.0 vs CH3-CATCH worst 1.4629 (gap 0.4629). At resonance a linear catcher wins, which is why the latch switch picks per band.

Public practice opened today: NOAA DART pages (15 s sampling; about 30 mm North Pacific threshold).
Not run: absolute location error for a named station spacing (needs site data), world-best benchmark against public seismic and tsunami networks, bench test of the latch switch.
