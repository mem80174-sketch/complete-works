# DEEP-SIMS-31-DEC10 - plain summary

Run Thu Dec 10, 2026 (Pacific time). . No claim text. Nothing filed, signed, paid, sent or posted.

## What was done
All 31 queued "deeper single-part" leftovers from the Dec 10 leftovers pass were run as real Python sims (worst / middle / best), using published constants and relations looked up this pass. Every number is labeled PUBLISHED, DERIVED, MODELED or ASSUMED. The recapture ledger checked 58 energy and power ratios; none is above 1.

- 23 completed.
- 7 partly completed (the main physics is done; one named piece still needs a bench test or a datasheet).
- 1 still a bench gap (trumpet lip model).

## Biggest wins
- Pipe pins (046): pin metal and spacing now set the largest safe hole. Magnesium pins at middle spacing keep about 94 % of the plain-pipe rating with a 12.7 mm hole. Zinc at worst-case water is too tight to build as through-wall pins.
- Alternating fins (chaos uses): the published interrupted-fin data give 2.54829 / 4.17112 / 6.16654 times the heat removal at the same pumping power with water (1.26134 / 2.0646 / 3.05228 with air), against a plain channel.
- Salt wick (anatomy sensing): the wick takes 2.52788 / 9.58629 / 13.6051 g of water per kg of humid 30 C air.
- Vessel store: a measured chloride eutectic (melt 401.4 C, fusion 248.32 kJ/kg) gives 12.251 / 10.1575 / 8.97418 kg of salt per kWh stored.
- Walnut tapers: going from blunt ends to a strong taper cuts the hull viscous form factor about 11 %.
- Apex ridge: a 30 degree ridge at the W-hull crotch brings slam down to 107.76 kPa at 5 m/s (Wagner).
- Camera lag (see-through relay): only the top-up part lags, which is an edge over camera-only pillars.

## Surprises and limits
- A round light loop traps less light than a flat sheet (about 0.45 to 0.52 in air, not 0.73). With band-stop walls it holds 0.82 to 0.91.
- A thermo-optic door works only on very high-Q loops. It keeps almost all the light in a CaF2 loop (0.998075 to 0.999846), a share of it in a silicon nitride ring (0.258692 to 0.897369), and effectively none in a gel loop.
- The square grid is stiff only along its walls. Off-axis it is about one sixth as stiff as a hex comb, so the triangulated net stays the in-plane pick.
- The lock's strength is set by tab bending, not tooth shear, so tab root width compared with tab height is the main lever.
- Even with the fastest published diffusion boost, meteorite-size iron-nickel plates would take about 247,427 years at 600 C. No furnace route gives them, which supports the "finer than natural" wording.
- The trumpet still reaches only 3 of 5 octave notes at every split point. Fifths and fourths reach 2 of 5, and valves weaken the pairing.
- A full clear shell on a sub-250 g drone adds 30.2804 to 204.393 % of its weight, not 5 to 15 %.
- Magnetic supports drag. Strong fields can tilt the inner hull a lot (17.6875 deg at 0.3 T with aluminum plates).
- Wave-barrier rows are not independent. Spacing against wavelength decides whether a second row helps or lets almost everything through.
- Channel switching follows the cube law only in the laminar range. Above a gap ratio of about 2 it is much smaller (gap ratio 5: 15.7846 turbulent vs 125.0 laminar).

## Files
- SIMS-31-RESULTS.md: all 31 items with before and after, worst / middle / best, labels, citations and packet impact.
- REMAINING-GAPS.md: the 8 items with a bench or datasheet piece left.
- sims/run_31_sims.py and sims/SIMS_31.json.
- CHECKSUMS.txt.
