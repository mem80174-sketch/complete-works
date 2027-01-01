# REAL-RESULTS-VS-PACKETS-DEC10 - SUMMARY

Run: Thu Dec 10, 2026, after (America/Los_Angeles), as project asked in..
No claim text. Nothing filed, signed, paid, sent or posted. No packet, earlier run folder (SUPER-COMBINE-DEC10*, LEFTOVERS-DEEP-SIMS-DEC10, DEEP-SIMS-31-DEC10) was edited. Nothing private or sealed was read.
Labels: [PUBLISHED], [DERIVED], [MODELED], [ASSUMED]. Recapture ledger: 13200 shares checked in the new script, all at or below 1. No over-unity.

## What this pass did, in plain words
1. Put every real-datasheet swap and every one of the 31 deeper sims against the exact numbers sitting in the unfiled public packets (PACKET-DELTA-AUDIT.md: 35 line deltas, 10 system-level re-checks).
2. Ran seven follow-up optimization sweeps on the items that hit physics limits (FOLLOWUP-OPT-RESULTS.md, sims/followup_opt_sims.py, sims/FOLLOWUP_OPT_SIMS.json).
3. Listed the rough numbers still left in the public packets, ranked (STILL-NEEDS-RUNS.md: 20 ranked items plus bench-only items and leftovers to watch).

## Top packet updates
- 053 chaos: alternating fins now have numbers, 2.54829 / 4.17112 / 6.16654x water and 1.26134 / 2.0646 / 3.05228x air at equal pumping power [DERIVED, Manglik-Bergles proxy]. UPGRADE.
- 042 desiccant: working LiCl regenerates from 40.79 / 33.72 / 27.64 C instead of 52.95 C [MODELED]; dilution heat adds 5.327 / 8.8861 / 12.3832 %. UPGRADE plus a correction.
- 051 vessel: sea-salt eutectic 388.5 C [PUBLISHED] replaces NaCl 800.7 C; exhaust top 537.78 C is 149.58 K above it, bottom 382.22 C is 5.98 K short of the 388.20 C onset. UPGRADE.
- 051 vessel: 200 m pressure 2,010,363.25 Pa becomes 2,012,365.76793 Pa with the ITTC density (the 2012370 printed earlier is 6-digit rounding). Magnetic supports drag (17.6875 deg at 0.3 T, aluminum). Wave rows are not independent (0 to 0.972472). CORRECTIONS.
- 055 see-through relay: real transparent OLED (38 %, 150 / 400 nit [PUBLISHED]) gives exact daylight match only up to 192.594 to 627.097 nit; this backs the relay and Version B story. Drone shell 5 to 15 % replaced by 30.2804 / 94.6263 / 204.393 %. CORRECTIONS.
- 044 LightGate: 73 / 95 % becomes 0.45261 to 0.520153 bare and 0.821046 / 0.899543 / 0.911938 with band-stop walls; the 0.5 door weight becomes high-Q-only. CORRECTIONS.
- 043 layers: square grid is 0.166251 of a hex comb off-axis (middle); the triangulated net is 133.666x the square grid at 45 deg (middle). The "about 6x" figure is hex comb over square grid, not triangulated net over square grid. UPGRADE.
- 041 hybrid store: real A123 cells make the battery alone lightest in 36 of 40 cases; the pair's value moves to heat (0.025447 to 0.144654 of battery resistive heat in a 10 s pulse). CORRECTION plus system re-check.
- 041 / 042 width-switched channels: cube law 125 is laminar only. CORRECTION.
- 045 waste hubs: 38.6 MJ/L is the HHV; on LHV 35.811696 MJ/L, d* is 56.9886 / 132.6954 / 162.4443 km. CORRECTION.

## Top optimization wins
- Wave barriers: rows at about 0.30 to 0.34 of the wavelength give 0.972472 (2 rows) to 0.997671 (3 rows) at draft/wavelength 0.1, against 0.71539 for one row; avoid 0.063 to 0.116 (dead zone). In a real sea with a 10 m draft, best two-row blocking is 0.984595 / 0.923691 / 0.834779 / 0.739079 at 6 / 8 / 10 / 12 s peak period. Positions depend on the barrier's real reflection phase.
- Clear drone shell: a 0.5 mm canopy reaches 11.8125 % on a 2 kg craft; a full 0.5 mm shell reaches 13.816 % at 10 kg and 10.1797 % at 25 kg; on a 249 g craft only relay windows (4.73131 %) or a small cap or skirt (11.8283 / 12.2455 %) fit.
- Magnetic supports: 50 mm slotted aluminum takes 0.3 T tilt from 17.6875 deg to 0.0435197 deg (first-order model); GFRP backing with a ferrite or Halbach return removes eddy drag. Active gap control still needed.
- 200 m hull at SF 2.0: ring frames bring mass to 0.374729 of an unstiffened tube with 80 ksi class steel at 5 m (18.5 mm shell, frames every 0.5 m); a sphere needs 14.4156 mm.
- Lock tabs: root taper to 2x the tip, or 2x root width, gives 4x capacity; Ti-6Al-4V gives 3.52x A36 at the same size.
- Channel switching: keep thin-gap Re near 20 to hold 123.102 at gap ratio 5; at thin Re 200 it is 43.0922.
- Loop plus door: CaF2 net 0.908084 / 0.90919 / 0.909695; Si3N4 0.233328 / 0.548114 / 0.809386; gel needs an electro-optic door (0.799575 / 0.848002 / 0.888847).

## What still needs a run (top 5 of STILL-NEEDS-RUNS)
1. 055 relay transmission 0.582 / 0.782 / 0.953 (ray-trace with published coatings).
2. 042 / 039 contactor and regenerator efficiency 0.5 / 0.7 / 0.85 (NTU model).
3. 051 fusion heat of the 388.5 C mix (literature, else DSC).
4. 041 cell temperature rise under pulses (thermal model).
5. 045 yield inputs and 047 round-trip efficiencies (published values).

## Files
PACKET-DELTA-AUDIT.md, FOLLOWUP-OPT-RESULTS.md, STILL-NEEDS-RUNS.md, sims/followup_opt_sims.py, sims/FOLLOWUP_OPT_SIMS.json, CHECKSUMS.txt.
