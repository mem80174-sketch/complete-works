# Leftovers deep sims and datasheet swaps - SUMMARY

Run: Thursday, Dec 10, 2026, after, after the R2 / R3 super-combine runs, as project approved.. Nothing filed, signed, paid, sent or posted. No claim text. Source folders were only read; nothing in SUPER-COMBINE-DEC10, SUPER-COMBINE-DEC10-R2 or any filed packet was changed.

## What this pass did, in plain words
The fast run used rough guesses for ordinary parts in the today-equipment versions. This pass swapped in real published datasheets and tables where they exist, and ran deeper single-part sims on the box. the own inventions and every Version B stay as they were. Sealed and lawyer-held items were only noted for the separate private run.

## Counts (all 137 leftovers)
- A, published datasheet or table: 30
- B, deeper single-part sim: 60
- C, held for the lawyer or sealed (left for the private run): 7
- D, needs real-world input: 40. Of these, 18 need a physical bench or prototype test, and 22 need site data, a regulator, or the own words.
- Fully resolved this pass: 17. Partly resolved: 7. Closed earlier or closed by the decision (no compute needed): 17. Queued for a later sim pass: 31. Literature or datasheet not obtained yet: the rest of A.

## Biggest changes and surprises
1. Salt-liquid drying (#384, JX-PPA-042): working solutions regenerate far cooler than the saturated-table numbers. LiCl at 0.40 / 0.35 / 0.30 starts regenerating at 40.79 / 33.72 / 27.64 C in 25 C 50 % air, against 52.95 C before (MODELED from Conde 2004 and NIST). Heat of dilution adds 5.327 / 8.8861 / 12.3832 percent to the regeneration heat (LiCl 0.30 / 0.35 / 0.40 at 80 C), so the PN-9C warm-loop water output drops 5.0575 / 8.1609 / 11.0185 percent (best / middle / worst, MODELED).
2. Battery waste heat CAN regenerate a working LiCl solution. The R2 near-miss (L7 / U7) said 35-45 C battery heat was not hot enough, but that was for a saturated solution. At 40 C battery heat, LiCl up to 0.3925 can start regenerating in 25 C 50 % air and still dries air to 20.0836 %RH (MODELED, threshold only). At 45 C battery heat it works in all five climates. It does not dry below the outside air at 35 C battery heat in 35 C 40 % and 40 C 30 % air, or at 40 C battery heat in 40 C 30 % air.
3. Calcium chloride (CaCl2) is a cheaper, weaker partner: floor 41.068 %RH at 0.40 and 25 C, mean wet-bulb gain 1.4192 C (mid) against 5.3561 C for LiCl, but it regenerates from 28.00 C (MODELED).
4. Hybrid store (#383, JX-PPA-041): real cells change the picture. The A123 LFP power cell runs at 20C continuous and 48C for 10 s (PUBLISHED), far above the 1 / 2 / 4C assumed. With it, the battery alone is lightest in 36 of 40 load cases (was 17 / 20 / 26). The capacitor still carries 0.64826 to 0.855193 of a 10 s pulse in a passive parallel pack (MODELED from datasheet R and C), which replaces the 0.5 guess.
5. Cycle life surprise: in the published Wang 2011 model at 25 C, fade per amp-hour barely changes from C/2 to 6C (0.857612 to 1.0 of the C/2 rate), so shaving peaks alone gives 0.915679 to 1.011438 times the life. The real life gain comes from heat: the capacitor cuts battery resistive heat during a 10 s pulse to 0.025447 to 0.144654 of the battery-alone value, and a cell running 10 K warmer fades 1.514342 times faster (DERIVED). The heat route needs a cell temperature measurement.
6. Vessel salt store (proposed 051): a published low-melting mix made only of sea-salt chlorides, MgCl2-KCl-NaCl 49.0-18.5-32.5 mol%, melts at 388.5 C (onset 388.20 +/- 0.14 C). Engine exhaust (382.22 to 537.78 C) now covers it with 149.58 K of margin at the top. Only the very bottom of the exhaust range sits 5.98 K short (a leftover to watch). Before, the gap to NaCl was 418.48 / 262.92 K.
7. PN-9C heat store hold time now has a number: a NaCl latent store in Microtherm panels holds 32.4699 h (100 kg, 50 mm) / 142.3963 h (1000 kg, 100 mm) / 623.7756 h (10000 kg, 200 mm), counting latent heat only (MODELED).
8. Waste hubs (JX-PPA-045): the exhaust duct share at the published top, 537.78 C, is 0.16278 (DERIVED). The 38.6 MJ/L diesel figure is the higher heating value (AFDC 38.599416). On the lower heating value (35.811696), the break-even distance rises to 56.9886 / 132.6954 / 162.4443 km.
9. Smaller swaps: CSZ conducts 0.34375 as well as 8YSZ at 1000 C (needs 2.909091 times the area or thinness). The steel resistivity guess sits inside the published 1.43e-7 to 1.66e-7 ohm m. The PVDF strip band shifts by 0.894427 to 1.264911. A real transparent OLED passes 38 percent and reaches 150 / 400 nit, below the 400-1500 nit assumed for the see-through relay. The gel hold-time near-miss was rounding (exact 0.850295 ns).
10. Gravity, per the choice, both ways: 047 stays standalone and whole (0.0227912 / 0.0243648 / 0.0251147 kWh per tonne per 10 m), and 045 also carries the folded drop line (0.069721 / 0.124469 / 0.278231 kWh_e per tonne).

## Leftovers to watch (exact gaps)
- Chloride mix vs the exhaust low end: 5.98 K short of onset (388.20 C vs 382.22 C).
- NaCl melting point: 800.7 C (R2 basis) vs NIST 1075.2 K (802.05 C), a 1.35 K difference between published sources.
- Conde LiCl at 0.45 and 25 C gives 11.5186 %RH vs Greenspan saturated 11.30 +/- 0.27 %RH (inside 0.2186 points; different concentrations).
- Battery peak shaving gives no cycle-life gain in the Wang model at 25 C; recheck when cell temperature data exist.
- Wang 2011 10C point not used (fetched copy truncated after "15,").

## Recapture ledger
No over-unity. Every recovered or returned value stays below its input (asserted in the script).

## Files
LEFTOVER-CLASSIFICATION.csv, DATASHEET-SWAPS.md, DEEP-SIMS.md, sims/deep_sims.py, sims/DEEP_SIMS.json, REMAINING-BENCH-LEFTOVERS.md, CHECKSUMS.txt.
