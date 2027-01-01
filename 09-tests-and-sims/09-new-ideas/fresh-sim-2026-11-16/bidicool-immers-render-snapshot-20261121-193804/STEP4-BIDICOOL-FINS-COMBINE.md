# – — double-sided cooling, fin geometry, immersion, on-paper door combine

PRIVATE. NOT A FILING. 100% the project. review is not a co-inventor.
No invented ev. No over-unity. Headlines unchanged.

Self-tests: **PASS** (19 passed, 0 failed).

## Knob HBIDICOOL1 (folded, not a new unique row)

Removing heat from both the top and the bottom (cold plate/coolant below plus fins or a second plate above) adds heat-removal surface and puts two thermal paths in parallel, so package thermal resistance can fall and the part can run denser or faster at the same temperature, or cooler at the same power. Underneath-only can already be strong if it is a liquid cold plate. Both is the more complete option when both faces are usable. Always under 100%. Pumping and extra hardware cost energy. Heat sent into the reuse channels is recapture only, never more than unused return minus losses , and a heat-engine ceiling is Carnot.

Double-sided cold plates, lid + back-side cooling, and immersion of both faces already exist publicly. The patentable-candidate angle is the specific combination with the reuse / recapture loops and Syldrun routing of where the heat goes — not inventing two-sided cooling as such.

If both sides had equal thermal resistance and spreading were perfect, conductance would approach 2x a single equal side. Real packages fall short of 2x. This is a bound, not a the measurement.

Normalized illustrations (R in K/W, 20 K rise, not the measurements):

- equal_quality_both_sides: Q ≈ 40.00 W, vs a 1 K/W top-only path 2.00x.
- bottom_cold_plate_better_than_top_fins: Q ≈ 60.00 W, vs a 1 K/W top-only path 3.00x.
- top_only: Q ≈ 20.00 W, vs a 1 K/W top-only path 1.00x.
- bottom_only_strong_cold_plate: Q ≈ 50.00 W, vs a 1 K/W top-only path 2.50x.

Needs measurement: Package thermal resistance (K/W) with top-only, bottom-only, and both, at the actual heat map and TIM. Coolant or airflow rate, pressure drop, and pumping power. Fin/base temperatures and the fraction of heat actually reaching the reuse / recapture loops.

## fin geometry / orientation

In this public-physics model, for natural convection, stretched VERTICAL rectangular plate fins are the better-aligned option (buoyancy can run the channels; the horizontal-natural scenario at a lower h rejects less heat for the same aluminum array). Elongated hex pin-fins can present more surface and a more direction-tolerant array, but packing and pressure drop matter; they are not automatically better. For forced air, align the channels with the intended flow — vertical vs horizontal depends on that path. Taller fins add area but fin efficiency falls as mH grows (tanh(mH)/(mH)). Copper bases/fins conduct better than aluminum but are heavier and costlier (see - options/tiers). No invented closed winner. needs_measurement to confirm on the part.

Illustration envelope (100 mm × 80 mm base, 40 mm stretch, 20 K rise, aluminum unless noted — not a the part):

- Natural convection h=15 W/m²K: rectangular plate fins Q ≈ 41.2 W (eta=0.957); elongated hex pins Q ≈ 23.9 W (eta=0.979); hex/rect ratio 0.58.
- Forced air h=100 W/m²K: rectangular Q ≈ 223.5 W (eta=0.779); hex Q ≈ 142.8 W (eta=0.877); ratio 0.64.

Orientation scenarios (same aluminum rectangular array, labeled h, not measured):

- vertical_natural_scenario (h=15.0 W/m²K): rect Q ≈ 41.2 W, hex Q ≈ 23.9 W.
- horizontal_natural_scenario (h=8.0 W/m²K): rect Q ≈ 22.4 W, hex Q ≈ 12.9 W.

Needs measurement: A side-by-side test of stretched vertical rectangular fins vs elongated hex pins, vertical and horizontal, on the same base and the same fan or natural-convection orientation: measure heat rejected, die or base temperature, airflow, and pressure drop.


## immersion / gel / mat / water-if-protected / gas (instead of or with fins)

Encasing everything in a compatible cooling gel, mat, dielectric liquid, water (only if protected), or even a gas, can remove heat from every wetted surface at once, not just a finned top or a bottom plate. In this public-physics comparison, mid-band single-phase dielectric immersion and especially two-phase boiling, and liquid WITH submerged fins, reject more heat at the same 20 K rise than the air-cooled rectangular-fin array in the same envelope. A gel or mat can fill gaps and conduct where air would sit, usually more weakly than a flowing or boiling liquid but often more strongly than still air. Gas alone is typically the weakest. Always under 100%. Pumping, filtration, boiling management, and compatible coatings or materials cost energy and work. Heat sent to the reuse loops is recapture only . Water is not a default on bare electronics — only with the protection named.

Single-phase and two-phase immersion, dielectric fluids, gap-filler gels/mats, and conformal coatings already exist publicly. The patentable-candidate angle is the specific combination with the reuse / recapture / Syldrun routing and with components protected or made so the gel, fluid, or gas will not bother them — not inventing immersion as such. This can be used instead of air fins, or with submerged fins.

Illustration at 20 K rise (public h bands, not the measurements):

- gas_or_air_natural: h=15.0 W/m²K, area=0.0232 m², Q ≈ 7.0 W. Gas or still air around a bare compatible package. Weakest of these bands.
- thermal_gel_or_mat_conduction_equiv: h=50.0 W/m²K, area=0.0232 m², Q ≈ 23.2 W. Equivalent-h illustration for a gap-filling gel or mat (actually conduction through the fill; equivalent-h is only a comparison device, not a measured k). Public gap-fillers and gel packs exist.
- single_phase_dielectric_liquid: h=300.0 W/m²K, area=0.0232 m², Q ≈ 139.2 W. Mid-band illustration for single-phase dielectric immersion (real h depends strongly on fluid and flow; public range is wide).
- water_if_electrically_isolated: h=1000.0 W/m²K, area=0.0232 m², Q ≈ 464.0 W. Water can cool well but is electrically conductive. Only if components are protected, coated, or made so the fluid will not bother them, as noted. Illustration mid-band, not a the measurement.
- two_phase_dielectric_boiling: h=3000.0 W/m²K, area=0.0232 m², Q ≈ 1392.0 W. Order-of-magnitude illustration for two-phase / boiling immersion (public; flux and fluid dependent; can be lower or much higher).
- single_phase_dielectric_WITH_submerged_fins: h=300.0 W/m²K, area=0.1666 m², Q ≈ 999.8 W. Same mid-band liquid h, plus submerged fins (instead-or-with). Fins still add area in the fluid.

Same-envelope air rectangular fins for comparison: natural h=15 ≈ 41.2 W; forced h=100 ≈ 223.5 W.

Needs measurement: Package K/W (or heat rejected and temperature rise) in gel/mat, single-phase dielectric, two-phase, and water-if-protected, each with and without submerged fins, versus air-fins and versus double-sided cold plate. Compatibility / coating integrity, leakage, pumping or circulation power, and the fraction of heat actually reaching reuse / recapture loops.

## On-paper combine toward the energy door (/)

The adopted leftovers stay OPEN on paper: energy door 1.875 vs 2.8, path cap 1.167, store-feed 1.198/1.258. This wrap does not fabricate a new closed ev or a new door number. Direction: the stacked efficiency, cooling (including both faces and better fin geometry), loss-cuts, recapture, and utilization can help the owner use watts better and recover some leftover heat, and a real external of any honest size is still the supply lever. None of that is a measured close. is logged: a full step-4 comparison pass should be done on the next full step4 so this kind of stack is known going in.

Not a measured close of 2.8 or of 1.167. Best-in-world public ceilings remain those already cited on the / card (peak datasheet ≠ sustained; Green500, OCI pJ/bit, PUE, etc.). The concept render is not a performance measurement and the '64 TFLOPS' text on it is placeholder art, not a spec, so it cannot be used to say by how much the owner is better or worse than a public H100/B200 or a Green500 system.

The owner cannot honestly hit or go over 100% efficiency. 100% is a ceiling, not a bar you pass. No over-unity, no free energy. Superconductors and better cooling do not change that.

Stack considered:

- Double-sided cooling HBIDICOOL1 + fin-geometry options + HIMMERS1 (gel/mat/dielectric/water-if-protected/gas, instead of or with fins): can raise removable heat or lower temperature (density/speed / less throttle). Does not manufacture missing door watts. Recapture of the removed heat stays <100% and under unused-return-minus-losses.
- Optical / pinhole I/O #155: on-record mid model still needs 0.965 pJ/bit to beat 2.8 in THAT model vs an assumed 2.0 (not a the measurement). the pJ/bit needs_measurement. A lossy prism/converter chain makes effective pJ/bit worse unless measured recapture exceeds added loss.
- Recapture / #119 / #150 / #106: leftover heat and unused returns only, always <100%.
- Syldrun #107: schedules cooling, routing, and utilization; controller energy is a cost; cannot exceed the hardware ceiling.
- Virtual cores #139: utilization only, real watts, not a supply lever.
- Semiconductor / Cu-Al / doping options: lower I2R or finer control, under 100%.
- Superconductor buses where chosen: cut DC I2R, cooling work counted, not new energy.
- External / best real source: still the #1 supply lever for the energy door, and it can be a small real feed (a wall circuit, a modest PSU, later a small PPA or solar-plus-storage). A campus-scale data-center supply is not required for the lever to be type-correct. the 'I'm poor / no data-center externals'  does not make efficiency work useless, and it does not make a small real external impossible.

## Concept render pointer (/)

Path: /cursor/stores/user/grok-bot/agents/b567aaf5-ed93-4f3e-8af5-c11023c07b09/assets/1439f8eb821258d9e025583b90454a66df8fdc6c3b3804b4e27639b98e4c7a7c.jpg

Label: CONCEPT ART, not a photo, not a filing drawing. The '64 TFLOPS' text on the image is placeholder art, NOT a real spec and not a measurement.

Shows (concept only): double-sided cooling fins, prism/optical-laser ports replacing wires, liquid-cooling veins, central core + Syldrun control. asked about a better design shape; that stays an open option under tiers, not a claim that this shape is best. Keep rendering in step4.

 logged: do a full step-4 comparison pass on the next full step4 so the stacked paper design is known going in.

Nothing filed.
