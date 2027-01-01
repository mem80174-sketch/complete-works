# / — converter-prism chain, second station, laser face-off, missing tests

PRIVATE. NOT A FILING. 100% the project for the ideas. review is not a co-inventor.
No invented ev. No over-unity. Headlines unchanged.

Self-tests: **PASS** (15 passed, 0 failed).

## The path is not solved


The leftover path cap is still OPEN at 1.167. Store-feed 1.198 / 1.258 is also still open. CARD2 result remains path-capped at 1.167, solved=False. The path is not solved. The energy door 1.875 vs 2.8 is a separate open leftover. The door did not 'hold back' an already-closed path.

Adopted headlines (unchanged): path cap 1.167 still open; store-feed 1.198 / 1.258 still open; energy door 1.875 vs 2.8 still open; CARD1 mid 4.888 vs 5.0; CARD1 best 18.476 vs 21.238.

## Idea A — pinholes, storing converters, prisms

Pinhole beams shoot through a charger/storing converter (or straight through); . The owner asks if this may help the energy door.

Prisms redirect or split light and add loss; they do not add energy. Every converter stage is under 100%. A storing converter only buffers energy already supplied. Recapture cannot exceed unused return minus losses .

Folded into: #155 HPINLAS1, #119 recapture, #150 energy-door / HDVPOW1, #85 chargers / HPWR1.

Public Fresnel illustration (uncoated n=1.5 glass, two surfaces, normal incidence): R per surface = 0.0400; T through entrance+exit = 0.9216. A TIR hypotenuse can be very high if the condition is met; the entrance and exit faces still have this class of loss unless coated. This is not a measured the prism.

Illustrations (scenarios, not the measurements):

- thru then uncoated-prism pair then 90% converter, no split: eta_chain = 0.8294 (82.944% of input).
- 90% store-converter, uncoated-prism pair, 90% converter, no split: eta_chain = 0.7465 (74.65% of input).
- 90% / 0.98 prism / 90%, then 50/50 split (sum of arms): eta_chain = 0.7938 (79.38% of input).
- optimistic 96% / 0.99 prism / 96%, no split: eta_chain = 0.9124 (91.238% of input).

Parametric sweep of converter etas 50/80/90/96% and prism etas (Fresnel pair, 0.98, 0.99), through-first or not: 96 cases, all under 100%, min eta 0.2304, max eta 0.9504. A 50/50 split conserves energy (arms sum to the no-split eta); it does not create energy.

**Door / path:** No measured move of 1.875 vs 2.8. Routing / refocus / split / recapture can reshape and may recover some loss (fraction needs_real_world_test) but cannot manufacture the missing usable watts. Does not close or lift the 1.167 path cap.

## Idea B — second power station feeding the path feed

power>store>paths, and before leaving the circular or best-shape path into other lane types, a second power station on either side runs the same progression and links .

If the second station is a real source adding real watts (#3 / #43 / #85 or another real feed), this is the type-correct #1 supply lever for the energy door. Delivery and linking losses count: W_feed <= eta1*W1 + eta2*W2, always <= W1+W2. Stores only buffer (E_out <= E_in * eta_rte). The path cap still applies and is still open at 1.167.

Folded into: #146, #148, #150, #151, #3, #43, #85, #86.

Illustrations (normalized watts, not a measured plant):

- W1=1.0, W2=0.0, eta1=0.96, eta2=0.96 -> W_feed <= 0.960.
- W1=1.0, W2=0.0, eta1=0.9, eta2=0.9 -> W_feed <= 0.900.
- W1=1.0, W2=0.0, eta1=0.96, eta2=0.8 -> W_feed <= 0.960.
- W1=1.0, W2=1.0, eta1=0.96, eta2=0.96 -> W_feed <= 1.920.
- W1=1.0, W2=1.0, eta1=0.9, eta2=0.9 -> W_feed <= 1.800.
- W1=1.0, W2=1.0, eta1=0.96, eta2=0.8 -> W_feed <= 1.760.

Stores: at a 90% round-trip, 1.0 in returns at most 0.90. Never a net source.

**Door / path:** No measured move of 1.875 vs 2.8 in this wrap. A second REAL station can narrow the door only after usable watts are measured at the feed. Amount needs_real_world_test. No invented watt close. Does not, by itself, close the 1.167 path cap. Added supply is the energy-door lever, not a path-geometry close.

## Laser energy-per-bit face-off

Public / on-record energy-per-bit face-off for the pinhole-laser work (#155) plus the optical chain. Not a claim that the hardware beats or loses to Intel OCI until the pJ/bit is measured.

Lower pJ/bit is better. Public shipped ceiling in this briefing is Intel OCI about 5 pJ/bit (26 Jun 2024); roadmap about 3 pJ/bit is not a shipped measurement in the hardware; pluggables about 15 pJ/bit. The on-record mid model needs 0.965 pJ/bit to beat 2.8 in THAT model, versus an assumed 2.0 pJ/bit (not a the pinhole measurement). the measured pJ/bit is not on hand, so the face-off cannot declare a winner. Adding converter and prism stages after a source makes effective pJ/bit worse (higher) unless a measured recapture exceeds the added stage loss — and recapture still cannot exceed unused return minus losses. A lossy chain applied to the on-record assumed 2.0 pJ/bit does not reach the 0.965 target.

Sources compared:

- Landauer floor at 300 K (textbook kT ln 2): 2.87098e-09 pJ/bit (physical_floor; textbook; also)
- On-record mid model, pJ/bit needed to beat 2.8 in THAT model: 0.965 pJ/bit (on_record_model_target; STEP4B-FULL-WRITEUP-2026-11-20 mid table (20 Nov 2026, PT))
- On-record mid model assumed 64G figure (not the pinhole): 2 pJ/bit (on_record_assumption; STEP4B-FULL-WRITEUP-2026-11-20 mid table)
- Intel OCI official (26 Jun 2024): 5 pJ/bit (public_shipped_claim; Intel newsroom 26 June 2024, ~5 pJ/bit vs ~15 pJ/bit pluggable)
- Intel OCI roadmap (Hot Chips / ECOC 2024): 3 pJ/bit (public_roadmap_not_shipped_in_his_hardware; Intel presentations 2024)
- Public pluggable optical modules (Intel comparison): 15 pJ/bit (public_baseline; Intel newsroom 26 June 2024)
- project the pinhole measured pJ/bit: NOT MEASURED — needs real-world test (needs_real_world_test; not measured)

If a lossy chain is added after a source, effective pJ/bit gets worse. Examples:

- Starting from On-record mid model assumed 64G figure (not the pinhole) (2.0 pJ/bit):
  - thru + uncoated Fresnel pair + 90% converter: eta=0.8294 -> effective 2.4113 pJ/bit (beats OCI 5? True; reaches on-record 0.965 target? False).
  - 90% converter + 0.98 prism + 90% converter: eta=0.7938 -> effective 2.5195 pJ/bit (beats OCI 5? True; reaches on-record 0.965 target? False).
- Starting from Intel OCI official (26 Jun 2024) (5.0 pJ/bit):
  - thru + uncoated Fresnel pair + 90% converter: eta=0.8294 -> effective 6.0282 pJ/bit (beats OCI 5? False; reaches on-record 0.965 target? False).
  - 90% converter + 0.98 prism + 90% converter: eta=0.7938 -> effective 6.2988 pJ/bit (beats OCI 5? False; reaches on-record 0.965 target? False).

## Sims already on hand (not re-invented)

- public bounds: Landauer floor, on-record mid 2.0 / 0.965 pJ/bit, Intel OCI ~5 and roadmap ~3, #156 no-recycle bound, heat-reuse Carnot table, #33 gear/clock eta**n (self-tests PASS).
- / virtual-core utilization bound (self-tests PASS). Virtual cores are not a watt source.
- lever bounds: idea 1 type-correct supply, heat-reuse <100%, pinhole pJ/bit needs_sim, no-recycle needs_sim.
- / public SOTA briefing / large-font card (cited figures, not a sim).

## New sims added this wrap

- idea A: multi-stage converter-prism-converter energy chain and 50/50 split conservation (public / parametric etas; textbook Fresnel uncoated-pair illustration).
- idea B: two-station path-feed addition after delivery losses, plus store round-trip bound (parametric).
- Laser energy-per-bit face-off: public and on-record pJ/bit table, plus the effect of the new lossy chain on effective pJ/bit (no invented the pJ/bit).

## Needs a real-world test (exactly what to measure)

These cannot be honestly computed from public physics alone:

1. **the pinhole-laser energy per delivered bit (#155).** Measure: pJ/bit (or J/bit) at the operating rate, including launch, coupling, alignment, detection, coding, and any pinhole aperture loss. Wall-plug and optical-out figures should both be recorded. Why not here: Public OCI / pluggable / Landauer figures and the on-record mid-model 2.0 / 0.965 pJ/bit numbers are not measurements of the pinhole design.

2. **Each converter stage.** Measure: Stage efficiency eta_c = P_out_useful / P_in at the used power and wavelength (charger / storing converter, and the second converter after the prisms). If it stores, also measure storage round-trip efficiency and hold time. Why not here: Only parametric etas can be computed without the hardware.

3. **Each prism / reflector / splitter.** Measure: Insertion loss (dB) or eta_prism, plus actual split ratios and excess loss. For a refocus, also the captured fraction at the next aperture (coupling efficiency). Why not here: Fresnel n=1.5 uncoated-pair transmission is a textbook illustration, not the prism train.

4. **Second power station (idea B) added usable watts.** Measure: Source output watts at each station, delivery / linking efficiency to the circle and into the path feed, and delivered watts at the path-feed coupling point. Name the real source (grid / PPA / #3 / #43 / #85, etc.). Why not here: Addition after losses is public arithmetic; the watt numbers are the to measure.

5. **Store buffers in the power>store>paths progression.** Measure: Round-trip efficiency, usable stored energy, and discharge power at the feed point. Confirm the store is not being treated as a source. Why not here: A store can only return what was put in minus losses; the RTE is unmeasured here.

6. **Unique-worst leftover path result (path cap).** Measure: Re-run / re-measure the adopted unique-worst leftover path result. The current on-record figure is 1.167 vs the 1.198 store-feed / path-related door, and CARD2 remains path-capped at 1.167. This is still OPEN — it is not solved. Why not here: No new path-geometry measurement was provided.

7. **Energy-door leftover 1.875 vs 2.8.** Measure: Usable watts (or the model's energy-door units) actually arriving after all conversion, storage, linking, and path losses, compared with the adopted 1.875 vs 2.8 door. A second real station can narrow this only if measured usable watts arrive. Why not here: Idea A cannot manufacture the missing watts. Idea B is type-correct supply but unmeasured.

Nothing filed.
