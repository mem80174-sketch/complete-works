# RESULTS — Q68 FULL STEP-4 RUN: LIGHT-KNOT HOLDER + REVERSE-PRISM GEL DIODE MAT 

 (America/Los_Angeles). Private. 100% the project. review is not a co-inventor. Nothing filed, sent, posted or paid. PN-9A (64/210,233) not touched.

The go , verbatim: "'"

Live adds folded in: (double-sided walls -> Test 50), (gel feed between the walls -> Test 51),.

Sims are first-order pointers, not proof. Every number is from the words, a cited public source (Sources section) or the sim itself; unknowns are marked needs_measurement.

## 1. Answers to the questions (plain)

**Does it trap?** Only with a door that changes after the light is in, or by turning the light into stored energy. A passive entry (plain prism point, shared tip, magnets alone, the gel feed) lets the light back out about as fast as it came in (Tests 41, 44, 46, 51). Working doors: the prism point made of an electro-optic crystal that shifts the loop colors off the way out (Test 47), a HoldGate-style fast switch (Tests 5/42), a latching self-closing exit (lab tier, Test 18), or conversion into rare-earth / glow storage (Tests 13, 38).

**Does it separate?** Yes. The reverse prism splitting white light into per-color loops is sound; per-color loops and per-color walls beat one mixed ring (Test 33). Blue loses about 4.4x more to scattering than red, so blue loops get the best material.

**Does it cool?** Cooling is the strongest lever for the STORED versions: Pr:YSO and Eu:YSO only hold at cryogenic temperatures (42 s and 53 min), and a cooled glow gel freezes its traps so it holds longer and can be released by heat or IR. For light held as light, cooling helps little because its loss is mostly scattering (Test 21). Heat reuse is capped by Carnot: 0.33% / 3.2% / 14.4% of the heat at 1 / 10 / 50 K above room (Test 22).

**Does it hold?** Light held as light (worst / mid / best): the gel loops 81.5 ps (2.4 dB/cm), Si3N4 chip loops 351 ns (Q 4.2e8), crystal whispering-gallery loops 247 us (Q 3e11) (Test 4). Light stored in the material: Er glass 10 ms; glow gel about 5 h (glow, decays by itself); Pr:YSO 42.3 s; Eu:YSO 52.9 min (1/e), all cited (Tests 13, 36).

**Does it make a real light knot?** The path can be knotted: the coils, linked rings or pretzel built in 3D inside the mat have no crossings and hold the same as a plain ring (Tests 3, 31, 48). A truly knotted light field can be made at the exit with a shaped plate (public method, Test 14). Either way it is a pattern of light, not a particle, and gives no particle masses.

## 2. Best picks by sim

- **Best door:** the switchable prism point: the tip made of electro-optic crystal (e.g. lithium niobate) that detunes the loops so the colors cannot find the way out (shift 0.00075 (=314542 linewidths at Q 4.2e8)), one door for all loops at the shared tip, no extra parts (Tests 45, 47). Bending alone is too small for narrow beams (Test 47 worst). Magnets: routing only, not holding (Test 16).

- **Door strength walk** (start at a published 7.6 dB switch, walk up): hold reaches the material limit once the door blocks more than about 10 dB beyond the fill rate; improvement loop settled at 31 dB.

- **Best loop shape:** in 3D every shape (the coils, pretzel, trefoil, linked rings) holds the same as a ring; pick by bend radius and footprint. Coil radius must stay well above the critical bend radius: 253 um / 7.08 um / 0.283 um (Test 48).

- **Best sizing:** golden-ratio steps shared the fewest colors between loops: 131 shared resonances vs Fibonacci (rational ratios): 23834; plain integer steps: 26114 vs 41979 shared resonances for all-same (7 loops). Fibonacci lengths behave like whole-number ratios and share more. One scaled coil is cheapest to make (Test 49).

- **Walls:** gel pair 1.35/1.50 (the gel walls): 40 periods for 1e-3 leak, stopband 6.7% of the color; SiO2/Si3N4 1.45/2.0: 24 periods for 1e-6; SiO2/TiO2 1.45/2.4: 16 periods for 1e-6, stopband 32% (Tests 25, 34). Never exactly zero (about 1.6 ppm best-mirror floor).

## 3. Rare-earth mix per cost tier vs no-absorb version

| tier | mix | hold | release | crustal abundance / notes |
|---|---|---|---|---|
| LOW-COST | SrAl2O4:Eu2+,Dy3+ glow powder sealed in clear gel (green); Er3+ in silica glass (telecom band) | 5 h in gel / >24 h powder (glow, room temp); Er 10 ms | glow by itself; add photostimulable BaFBr:Eu2+ for on-demand (needs_measurement) | Eu 2.0 (tiny dopant share), Dy 5.2, Er 3.5; hosts Sr/Al common |
| MID | Pr3+:Y2SiO5 crystal (606 nm, orange) | 42.3 s 1/e, image after 1 min | on demand, coherent | Pr 9.2, Y 33; needs <4 K + field |
| BEST | 151Eu3+:Y2SiO5, 1000 ppm, isotope enriched (580 nm, yellow-orange) | 52.9 min 1/e, 96.4% fidelity at 60 min | on demand, coherent | Eu 2.0 + isotope enrichment; cryogenic + field + decoupling |

Prices: needs_measurement (only abundance ranking is cited). The no-absorb version (no rare earth) holds light as light, so its hold is the loop-material limit (ns to about 0.25 ms) and it needs a working door; the rare-earth versions hold far longer but need cooling for data-grade (coherent) storage.

## 4. Versions after the improvement loop

| version | tier | hold | release | temperature | notes |
|---|---|---|---|---|---|
| V1 no-absorb light loops + switchable prism-point door (/) | P | 134 us | on demand (EO door) | room | improved: CaF2 whispering-gallery, door walked to 31 dB, walls tio2 x15; material limit 247 us |
| V1-chip same door on Si3N4 loops (on-chip build) | M | 348 ns | on demand | room | Si3N4 Q 4.22e8, material limit 352 ns |
| V1-gel same door in the gel loops | C | 843 ps | on demand | room | gel 0.23 dB/cm, visible band |
| V2 low-cost glow gel (SrAl2O4:Eu,Dy sealed in clear gel) hold-only | C | about 5 h in gel (>24 h powder) | self-decaying glow | room (cooling freezes traps -> longer) | + photostimulable phosphor for on-demand release (needs_measurement) |
| V3 Pr:YSO crystal region in the mat | M/P | 42.3 s 1/e (image at 1 min) | on demand, coherent | <4 K + field | superfluid-cooled region |
| V4 151Eu:YSO crystal region in the mat | P | 52.9 min 1/e (96.4% fidelity at 60 min) | on demand, coherent | cryogenic + field + decoupling | best tier |
| V5 double-wall + conversion top-off  on V2/V3/V4 | C-P | as host version; top-off keeps it filled | as host | as host | 73-95% of re-emitted held color stays in (LSC data) |
| V6 gel feed between walls, no rare earth  | C | drains to outside level when input stops (Test 51) | n/a | room | feed for V1 / V5, not a holder alone |

Improvement loop (start: the gel, a published 7.6 dB door, few gel wall periods, 1 mm loop; walk up):

- iter 1: 5.76 ps -> 128 ns; material->Si3N4 0.060 dB/m; walls->tio2 x15 periods; loop length walked to 0.01 m
- iter 2: 128 ns -> 132 us; material->CaF2 whispering-gallery; door extinction walked 7.6->23.6 dB; loop length walked to 0.1 m
- iter 3: 132 us -> 134 us; door extinction walked 23.6->30.6 dB
- iter 4: 134 us -> 134 us; none (converged)

Wall bound used: the held light meets one wall every round trip (conservative). Loops guided by total internal reflection meet walls only at the door, so real builds sit between this bound and the material limit.

Syldrun lock learning passes (HSYLCTL1; 12 passes each; share of time on color):

- worst: drift step 1.0 linewidth: 0.1643 -> 0.392
- mid: 0.3 linewidth: 0.4893 -> 0.8977
- best: 0.1 linewidth: 0.957 -> 1.0

## 5. Tests 50 and 51 (the live adds)

**Test 50 — Double-sided pattern wall, entry from any surface, natural top-off .** Worst: (b) no-absorb: outer passes the held color inward, so it also passes it outward (reciprocity): top-off = added leak, net 0; hold after input stops shorter (more open surface). Mid: (a) conversion, no band-stop: about 73% of re-emitted held-color light stays in (LSC data). Best: (a) conversion + inner/outer band-stop at the held color: about 95% stays in (96% stopband LSC); outside light at pump colors tops it off with no reverse path. Works only with color conversion: outside lets in pump colors, the mat converts to the held color, both wall sides reflect the held color. Sunlight top-off fills each mode to only about 2.4e-07 photons in the no-absorb version.

**Test 51 — Gel mat between the two walls as a passive same-color feed (coolant-injection style), no rare earth .** Worst: steady fill <= outside brightness in that color; sunlight = about 2.4e-07 photons per mode; leak = fill; after input stops it drains in 32 ns. Mid: narrow feed: fill 0.50 of outside level, hold after stop 176 ns. Best: very narrow feed: hold after stop 320 ns but fill only 0.09 of outside level; vs Test 50 conversion (can top up without a reverse path) and vs gated door (fill then shut: hold -> 352 ns). Same color in = same color out: a passive feed channel never fills above the outside brightness, and whatever it lets in it lets out. It is a nice coolant-style feed for the gated or conversion versions, not a holder by itself.

## 6. All 51 queue tests (worst / mid / best)

| # | test | worst | mid | best | test |
|---|---|---|---|---|---|
| 1 | Prior-art scan (generic terms only, no claim text searched) | Broad "split + per-color ring buffer + gate" is taken by public art (US 7,313,329; dynamic-Q; coupled-ring store) | Single parts (rare-earth, glow gel, LSC wall, knot hologram, isolator, data diode) are each public | No single reference found combining: one shared entry tip that is itself the switchable reverse-prism point + coiled intertwined per-color loops in one gel/solid mat + per-color pattern walls (double-sided, with conversion top-off) + cooled storage with HoldGate trigger + Syldrun control + monitor-PIN recapture | PASS |
| 2 | One-way entry at the prism edge (isolator / circulator) | on-chip Ce:YIG isolator: 18.8 dB insertion loss, 19.5 dB isolation (measured) | intrinsic estimate 5-6 dB insertion loss, 19.5 dB isolation | bulk isolators: lower loss (needs_measurement for the size) | PASS |
| 3 | Loop / gate shape sweep from the pretzel ribbon | planar knot shapes (pretzel, trefoil) need 3 crossings: each crossing adds loss and cross-talk (needs_measurement per crossing) | in 3D inside a solid or gel (the HSOLIDWG1) every shape has 0 crossings -> hold set only by material loss and bend radius | best by sim for hold per footprint: whispering-gallery / smooth ring or the 3D coil with radius >> critical bend radius; knot shapes give the same hold when built in 3D | PASS |
| 4 | Hold-time / loss budget for light held as light | gel loop: 81.5 ps (2.4 dB/cm) | Si3N4 ring: 351 ns (Q 4.2e8) | CaF2 whispering-gallery: 247 us (Q 3e11) | PASS |
| 5 | Release gate (HoldGate-style switch out of the loop) | Tanaka-type Q switch, 3,800->22,000 (7.6 dB): hold 128 ns (open door 32 ns) | isolator-class extinction 19.5 dB: hold 316 ns | sim walk: once extinction > 10 dB the door leak drops below the material leak; hold -> material limit 352 ns | PASS |
| 6 | Read-out / sensing (monitor PINs, HCAMPATH1) | tap read: every read removes its tap share (destructive) | read the light the loop already scatters: in Si3N4 about 77% of loss is scattering (free signal, no extra drain) | PIN/camera on scattered light + Syldrun lock: zero added drain; SNR worst/mid/best 7.2/26.4/83.7 (registered camera_snr sim) | PASS |
| 7 | Use as memory: bits held, refresh, density vs electronic and vs #7 prism memory | gel loop at 10 Gb/s x 81.5 ps = 1 bits | Si3N4 ring hold 352 ns x 10 Gb/s = 3.52e+03 bits per loop | Eu:YSO time-bandwidth product 3.6e+09 (cited) ; #7 prism store density 0.42-610 bits/um^2 (registered sim) | PASS |
| 8 | Heat and drift: heater-free lock (PN-9A monitor PINs), cooling tie | Si3N4 Q 4.2e8: hold temperature within 0.00014 K | gel (water-like dn/dT), Q 3.3e6: within 0.0042 K | monitor-PIN lock with Syldrun timing (HSYLCTL1) holds it; no ring heater needed if the lock steers the source color instead | PASS |
| 9 | Materials pass across all the mats | gel: visible band only | Si3N4 / LN / silica: main build | CaF2 + rare-earth YSO: best tier; toxic ones lab tier only | PASS |
| 11 | Air-gap one-way link (the air-gap computer + prism + gate) | one-way for data: yes (no return path built) | same as public data diodes (PUBLIC) | optional version kept | PASS |
| 12 | Low-loss lining / coating sweep | silver-lined 1 cm cavity: 667 ps-1.67 ns | total internal reflection walls: no coating loss, only scattering | 1 cm cavity with 1.6 ppm supermirrors: 20.8 us | PASS |
| 13 | Conversion holder: light -> stored energy -> light (incl.  "absorbed into its clear knot") | Er glass: 10 ms (room temperature; incoherent) | SrAl2O4 glow gel: about 5 h in gel, >24 h powder (room temp; glow decays by itself; at most 70% of each UV photon energy comes back as green, by Stokes) | Eu:YSO crystal: 52.9 min 1/e coherent, on-demand (cryogenic) | PASS |
| 14 | Knot at release vs knotted path inside | knotted path inside only: the beam that leaves is not knotted | hologram / shaped plate at the exit makes a trefoil vortex knot in the beam (PUBLIC method) | the combo: knot plate merged into the exit funnel (Test 35); efficiency needs_measurement | PASS |
| 15 | Heat-opening / closing gel door (thermo-responsive gel) | 100 um gel: closes in 16.7 min | 10 um: 10 s | 1 um: 100 ms vs light crossing 1 cm of gel in 45 ps | PASS |
| 16 | Magnetic polarity gate (Faraday one-way, incl. altermagnetism row #381) | on-chip Ce:YIG: 19.5 dB one-way, 18.8 dB insertion loss | intrinsic 5-6 dB insertion loss | altermagnet (#381): one-way without stray field, so parts can sit right next to the loops; strength needs_measurement | PASS |
| 17 | Ionize option: plasma wall at the exits (lab tier) | needs about 1e13 W/cm2 to switch on (800 nm fs) | about 80% reflective above threshold | 1 mm2 wall for 100 fs at threshold: about 0.01 J per shot; lasts only picoseconds | PASS |
| 18 | Light closes its own exit (the web-door / finger-trap): nonlinear self-closing | Kerr self-closing: closes only while strong light is present; backward light at other colors still passes (dynamic reciprocity) | optical bistability: door stays shut while the held light is above threshold, opens as it fades (releases the rest) | latching material (phase-change, lab tier): light trips the latch, door stays shut, reverse trigger frees it (the "reverse motion"); closing must beat the fill time 32 ns; switching energy needs_measurement | PASS |
| 19 | Carrier for the nonlinear material: clear gel vs crystal vs glass | gel: 0.23-2.4 dB/cm loss, slow, water-sensitive | glass: low loss, moderate nonlinearity | crystal (LN): fast electro-optic, low loss (best carrier for the door) | PASS |
| 20 | Hold-only vs hold-and-release versions | hold-only: no trigger, glow/leak decides when light leaves | hold-and-release: HoldGate trigger, on-demand | both kept (use open); licensable as separate tiers | PASS |
| 21 | Cooled gel / mat tiers | room: light loops gain little from cooling | 77 K: frozen glow traps, release on heat/IR | <4 K: rare-earth crystal holds 42 s - 53 min | PASS |
| 22 | Heat reuse back into light (recapture rule) | gel 1 K above room: Carnot cap 0.33% | 10 K: 3.2% | 50 K: 14.4% cap (real converters lower; needs_measurement) | PASS |
| 23 | Refresh / top-up to keep the knot full | Si3N4 loop: top-up power = held energy / 352 ns (1 pJ held -> 2.8e-06 W) | Pr:YSO: 1 pJ / 42 s -> 2.4e-14 W | Eu:YSO: 1 pJ / 53 min -> 3.2e-16 W | PASS |
| 24 | Storage crystals vs quartz | quartz: clear window/host only, stores nothing | Pr:YSO 42 s (cryo) | Eu:YSO 52.9 min (cryo) | PASS |
| 25 | Photonic-crystal (pattern) walls at the exits | gel pair 1.35/1.50 (the gel walls): 40 periods for 1e-3 leak, stopband 6.7% of the color | SiO2/Si3N4 1.45/2.0: 24 periods for 1e-6 | SiO2/TiO2 1.45/2.4: 16 periods for 1e-6, stopband 32% | PASS |
| 26 | Whispering-gallery shapes with the knot path wound on them | silica-class sphere/toroid: Q 1e8-class | Si3N4 ring Q 4.2e8: 0.35 us | CaF2: Q 3e11: 247 us | PASS |
| 27 | Slow light in the hold material | slow light shrinks the length needed, not the hold time | gives the gate more time per unit length | EIT stop (Pr:YSO) turns into storage (Test 13) | PASS |
| 28 | Topological one-way paths tied to knot shape and magnetic gate (#381) | microwave proof: ~50 dB one-way, defect-immune | optical versions need strong magneto-optics (weak at light colors) | altermagnet version: needs_measurement | PASS |
| 29 | Sealed / dry enclosure | open air: glow powder degrades in water; gel at 1550 nm absorbs (~10/cm) | sealed dry case | sealed + gel run in blue-green window | PASS |
| 30 | Gentle read-out tap (ties Test 6) | tap read: every read removes its tap share (destructive) | read the light the loop already scatters: in Si3N4 about 77% of loss is scattering (free signal, no extra drain) | PIN/camera on scattered light + Syldrun lock: zero added drain; SNR worst/mid/best 7.2/26.4/83.7 (registered camera_snr sim) | PASS |
| 31 | Linked-ring knot (interlocking rings) vs one knotted path | linked rings in one plane: must cross -> crossing loss | linked rings in 3D (Hopf / chain): no contact; same-color rings couple, different colors barely couple (phase mismatch) | 3D linked per-color rings: hold = each ring's material limit; knot is in the layout | PASS |
| 32 | Gold / silver inside the hold vs as mirror only | metal inside the hold: absorbs strongly, shortens the hold (worst) | silver mirror 2-5% loss: 1 cm cavity 667 ps-1.67 ns | dielectric wall instead: 20.8 us | PASS |
| 33 | Per-color rings via the reverse prism vs one mixed ring | one mixed ring: only colors that land on its comb resonate; others leak | per-color rings: each ring and wall tuned; Rayleigh scattering makes blue lose 4.4x more than red -> blue rings get the best material | per-color + per-color walls: every color held at its own best | PASS |
| 34 | Per-color pattern walls (design only, no coating) | gel walls: 40 periods to 1e-3 | Si3N4/SiO2: 24 periods to 1e-6 | TiO2/SiO2: 16 periods to 1e-6 | PASS |
| 35 | Funnel-to-exit merge (prism-in recombine + knot plate) | uncoated reverse-prism exit: 0.922 transmitted | coated: 0.980 | best coated / monolithic: 0.9950 | PASS |
| 36 | Rare-earth mix sweep, per color and hold time, with cost tiers | LOW-COST: SrAl2O4:Eu,Dy glow gel (hours) / Er glass (10 ms) | MID: Pr:YSO (42 s, cryo) | BEST: 151Eu:YSO (53 min, cryo) | PASS |
| 37 | All-in-one mat vs multi-part build | multi-part, uncoated (5 parts, 10 faces): 0.665 through | multi-part coated: 0.904 | all-in-one mat: no internal faces -> interface loss removed; best coated multi-part 0.975 | PASS |
| 38 | What stops light leaving by the entry in the all-in-one mat | nothing (passive): entry drains the loops (Test 41) | conversion into rare-earth / glow storage: light becomes stored energy, cannot retrace | fast switch at the entry (switchable prism point / HoldGate) or latching self-closing exit | PASS |
| 39 | HoldGate release trigger built into the mat | hold-only: none needed | EO switch in LN region (electrical trigger) | optical trigger: IR/red for photostimulable store, control pulse for rare-earth | PASS |
| 40 | Tie-in to the superfluid mat (the mat is the compute/memory) | room-temperature mat: light-loop buffer + glow store | cooled mat region: frozen glow store with heat/IR release | superfluid-cooled region (<4 K): rare-earth crystal memory layer inside the mat | PASS |
| 41 | Entry back-leak, no-absorb no-magnet version | fast-fill entry (port 100x): captures 0.79, drains in 3.48 ns | port 10x: captures 0.73, drains in 32 ns | port = loss: captures 0.40, drains in 176 ns (half the material hold) | PASS |
| 42 | HoldGate as the entry door (open to fill, shut, reopen to release) | Tanaka-type Q switch, 3,800->22,000 (7.6 dB): hold 128 ns (open door 32 ns) | isolator-class extinction 19.5 dB: hold 316 ns | sim walk: once extinction > 10 dB the door leak drops below the material leak; hold -> material limit 352 ns | PASS |
| 43 | Entry-door options compared (no-absorb version) | magnetic one-way: routes, no hold gain (drains to through side) | self-closing nonlinear latch: holds if closing beats fill; dynamic-reciprocity limits | fast switch (HoldGate / switchable prism point): hold 316 ns at 19.5 dB, -> material limit above 10 dB beyond port ratio | PASS |
| 44 | Shared-entry point: all rings meet at one point | open shared entry: every ring drains at its own port rate (32 ns) | light hopping ring to ring does not lower total drain | one gate at the shared point: 316 ns for all rings | PASS |
| 45 | One HoldGate for all rings vs one gate per ring | one gate per ring: N switches, N drives | one broadband gate at the shared point (EO switching is color-wide): 1 switch | one gate merged into the prism point: 0 added parts | PASS |
| 46 | Passive prism-point drain | returning colors recombine at the prism and leave as white light | drain time 32 ns (port 10x) | same as any open entry: a plain prism works both ways | PASS |
| 47 | Switchable prism point (gate merged into the prism) | at 10 V/um in LN (field needs_measurement per build): EO bend change 0.0016 rad vs beam spread 0.019 rad (10 um beam): bending alone too small | 1 mm beam: spread 0.00019 rad, bend change 9x larger -> steering works for wide beams | use the same EO region to shift the loop color by 0.00075 (=314542 linewidths at Q 4.2e8): closes the door fully | PASS |
| 48 | Coiled intertwined loop cluster per the drawing (phone-cord / silly-straw coils, shared tip entry) | low-contrast glass coil: critical bend radius 253 um -> big coils | gel coil: 7.08 um | Si3N4 coil: 0.283 um -> tight coils, smallest footprint | PASS |
| 49 | Fibonacci / golden-ratio loop sizing | all-same loops: 41979 shared resonances (max cross-talk) | Fibonacci (rational ratios): 23834; plain integer steps: 26114 | golden-ratio steps: 131 shared resonances (fewest) | PASS |
| 50 | Double-sided pattern wall, entry from any surface, natural top-off  | (b) no-absorb: outer passes the held color inward, so it also passes it outward (reciprocity): top-off = added leak, net 0; hold after input stops shorter (more open surface) | (a) conversion, no band-stop: about 73% of re-emitted held-color light stays in (LSC data) | (a) conversion + inner/outer band-stop at the held color: about 95% stays in (96% stopband LSC); outside light at pump colors tops it off with no reverse path | PASS |
| 51 | Gel mat between the two walls as a passive same-color feed (coolant-injection style), no rare earth  | steady fill <= outside brightness in that color; sunlight = about 2.4e-07 photons per mode; leak = fill; after input stops it drains in 32 ns | narrow feed: fill 0.50 of outside level, hold after stop 176 ns | very narrow feed: hold after stop 320 ns but fill only 0.09 of outside level; vs Test 50 conversion (can top up without a reverse path) and vs gated door (fill then shut: hold -> 352 ns) | PASS |
| 10 | Worth-filing check | see section 7 | | | facts |

## 7. Prior art and worth-filing (facts, not a filing verdict)

Scan used generic technical terms only (no claim text). Top overlaps:

- **US 7,313,329** — WDM demultiplexer feeding wavelength-specific microresonator delay units as an optical buffer. Overlap: HIGH: takes "split by color, each color into its own resonator buffer" in broad form.
- **US 2014/0003810, WO 2017/181505** — per-wavelength ring sets / AWG-based all-optical buffer. Overlap: MED.
- **Tanaka 2007 / Upham 2008** — catch and release light by switching cavity Q after entry. Overlap: HIGH for "door shuts after light enters" in general.
- **Xu-Dong-Lipson 2007; Zhang 2019** — coupled rings tuned to store and release (all-optical / electro-optic). Overlap: HIGH for gated ring store/release.
- **Heinze 2013; Ma 2021** — rare-earth crystal stores light 1 min / 1 h. Overlap: HIGH for rare-earth storage itself (material is public).
- **CN 108277002 A; ACS Omega 2023** — afterglow phosphor in a transparent hydrogel. Overlap: HIGH for "glow gel" by itself.
- **LSC + photonic band-stop top mirror** — outer surface passes pump colors, band-stop keeps the converted color in. Overlap: HIGH for double-sided wall with conversion (Test 50) by itself.
- **Dennis 2010** — knotted light field made at the exit by a hologram. Overlap: HIGH for "knot at release" by itself.
- **Fibonacci / quasi-periodic ring arrays; Vernier rings** — ring sizes in Fibonacci / incommensurate ratios. Overlap: MED for golden-ratio sizing.
- **3D laser-written microcoils / helical waveguides** — coiled 3D light paths in glass. Overlap: MED for coiled loops.
- **Bi 2011; Wang 2009** — magneto-optic one-way parts and one-way edge channels. Overlap: HIGH for magnetic one-way door by itself.
- **Data diodes** — one-way optical data link (transmitter only). Overlap: HIGH for air-gap one-way by itself.
- **the PN-9A (64/210,233, filed)** — reverse prism in a clear mat, light-trap rooms with prism / holdgate / PIN catch (claims 19-21). Overlap: the: not counted against the owner; a new filing may claim benefit of it for the overlapping matter (counsel to confirm).

What prior art takes (broad forms): split by color into per-color resonator buffers (US 7,313,329); a cavity door that shuts after light enters (dynamic-Q, coupled-ring store); rare-earth crystal light storage itself; afterglow phosphor in a clear hydrogel; conversion + band-stop mirror keeping converted light in (LSC); knotted beam made by a hologram; magneto-optic one-way parts; data diodes; Fibonacci / incommensurate ring sizing; 3D coiled waveguides.

Not found as one reference in this scan (the combination):
- ONE shared entry tip where all color loops converge, and that tip is itself the switchable reverse-prism point (gate merged into the prism, no separate gate)
- coiled, intertwined per-color loops (phone-cord / silly-straw coils) with tips tied at that point, in one gel/solid mat, sized in golden-ratio steps
- per-color pattern walls, double-sided, with conversion top-off from any surface (Test 50) and the between-walls gel feed (Test 51) as a feed into gated loops
- version ladder in one mat: no-absorb gated loops / glow-gel hold-only / Pr / Eu crystal regions, cooled region tied to the superfluid mat
- HoldGate trigger + monitor-PIN read-out on already-scattered light + Syldrun lock / refresh scheduling + recapture of leak

the overlap: PN-9A (64/210,233, filed Dec 1 2026): reverse prism in a clear mat; light-trap rooms with prism / holdgate / PIN catch (claims 19-21). the; a new filing could claim benefit of it for overlapping matter within 12 months (counsel to confirm). PN-9A is not edited.

What a provisional requires: a written description that shows possession of the invention (35 USC 112(a)); enough detail for a skilled person to make and use it (enablement); drawings where needed to understand it (35 USC 113); cover sheet + fee (no claims, oath or IDS needed for a provisional). Parts: entry tip / switchable reverse-prism point (EO region); per-color coiled loops (material versions); per-color pattern walls (single and double-sided); mat body (gel or solid; sealed case); storage regions (no-absorb, glow-gel, Pr, Eu); door versions (EO switch, latch self-closing, magnetic routing as add-on); HoldGate trigger; monitor PINs + lock / Syldrun; cooling region; exit funnel + knot plate. Assembly: how the loops meet and tie at the tip; wall layering around each loop; where the door sits in the tip; where storage / cooled regions sit; exit funnel order. Drawings: the Dec 6 sketch (light -> entry -> coiled loop cluster); tip cross-section with the door; one coil with its wall stack; double-wall cross-section (pump colors in, held color kept); versions block diagram.

Colors / bands, coil radius rule, wall periods, door extinction and materials are not in the words; the run fills them from public sources and sims (start at the gel / pretzel / one entry, walk up). These are not cards.

Licensable versions / tiers: C: glow-gel hold-only (room temp, low cost); M: Si3N4 + LN on-chip gated light buffer (ns-us) and Pr crystal region; P: CaF2 / whispering-gallery gated loops (up to ~0.1-0.25 ms) and Eu:YSO crystal region (~53 min) in a superfluid-cooled mat; hold-only and hold-and-release kept as separate licensable tiers.

Facts: Broad forms are taken by public art. The specific combination (shared switchable prism-point tip + coiled intertwined golden-sized per-color loops + per-color double walls with conversion top-off + version ladder + HoldGate / PIN / Syldrun) was not found as one reference in this scan. The scan is a first pass with generic terms, not a full search. No packet written (none is named); nothing filed.

## 8. Combine against ALL the items

Every inventions-master row (428 rows parsed, #1-#405 incl. sub-rows) and 13 registered enablers were scored against all 37 Q68 knobs two ways (row helps the holder; holder helps the row) with the hub-fair scorer (top-10 concentration 0.132, largest single-item share 0.176, no item above 40%). Rows by physical channel into the holder: cool 209, control 88, none 28, gate 24, power 21, material 14, shape 8, sense 6, prism 5, gel 5, store 4, security 4, compute 4, wall 3, cost 3, magnet 1, light 1. Rows with no channel (space, vehicles, buildings and similar) stay listed in SKIPPED-AND-LOW-RANKED with scores.

Registered the enablers pulled in: HoldGate (#9, #188), TwinPath (#8), #7 prism optical memory, HANGLE1 (#19), HSOLIDWG1, HCAMPATH1, PN-9A edge + monitor PINs (#399), altermagnetism #381, Syldrun HSYLCTL1 (control only, no invented utilization), recapture rule, cooling rows #30/#93/#104, superfluid row #31 and the mat-is-everything idea , air-gap computer .

## 9. Wording fixes

- Test 48 earliest id: old " (queue Test 48)"; the words: "......."; fix: earliest id for the coil shape is; drawing.
- storage record told to the owner on Dec 6 (reply): old The best labs have held light for about a minute in special cold crystals; the words "...hold it there"; fix: public record is about one hour (52.9 min 1/e) in 151Eu:YSO, Ma et al. 2021; one minute was the 2013 Pr:YSO record.
- the go message typo: old real light know; the words "give us a real light know possibly"; fix: read as "real light knot" (typo-accurate quote kept).
- magnetic door role: old "queue Test 16 "the way back is blocked" (could read as a trap)"; the words ; fix: sim: a one-way part blocks the way back to the source but a loop with an open port still empties to the through side; magnet = routing, not holding.
- double-wall top-off: old "(none: new)"; the words ; fix: outer wall passing the held color in also passes it out (reciprocity); the working form lets pump colors in and converts (Test 50).

## 10. Cards

None. Three-part check: the open choices (use case, colors, door, gel vs solid) are either already answered in the words (both hold-only and release kept, ; "Ok this works" for the switchable prism point) or filled by the sims from where the owner started. No hint-free card is needed.

## 11. Sources (PUBLIC)

- AG: Silver reflectance in the visible about 95-98% (handbook, e.g. Palik); gold reflectance drops below about 550 nm.
- BEND: Bend-loss critical radius estimate R_c ~ 3 n1 lambda / (4 pi (n1^2 - n2^2)^1.5) (standard waveguide textbook estimate, e.g. Ghatak & Thyagarajan).
- BI2011: Bi et al., "On-chip optical isolation in monolithically integrated non-reciprocal optical resonators", Nature Photonics 5, 758 (2011): Ce:YIG on silicon racetrack, isolation 19.5 dB at 1541 nm, measured insertion loss 18.8 dB (5-6 dB intrinsic estimate).
- CHOI2013: Choi et al., "Light-guiding hydrogels...", Nature Photonics 7, 987 (2013): PEG hydrogel waveguide loss 0.23 dB/cm bare (450-550 nm), < 1 dB/cm with cells, 2.4 dB/cm at high cell density.
- CRC: CRC Handbook (97th ed.) crustal abundance, ppm by mass: Ce 66.5, Nd 41.5, Y 33, Pr 9.2, Dy 5.2, Er 3.5, Eu 2.0, Tm 0.52.
- DATADIODE: Data diodes (one-way fibre links with a transmitter only on one side) are commercial public products (e.g. Owl Cyber Defense, Waterfall Security).
- DENNIS2010: Dennis, King, Jack, O'Holleran, Padgett, "Isolated optical vortex knots", Nature Physics 6, 118 (2010): trefoil vortex knot made in a laser beam by a computer-generated hologram.
- DNDT: Thermo-optic coefficients (public handbook values): fused silica about 1e-5 /K, Si3N4 about 2.45e-5 /K, water about -1e-4 /K near 20 C.
- ERLIFE: Er3+ in silica, 4I13/2 metastable lifetime about 8-10 ms (10.0 ms measured, JJAP 56, 112501 (2017); RP Photonics encyclopedia).
- FIBER: Standard single-mode silica fibre loss about 0.2 dB/km at 1550 nm (ITU-T G.652 class), group index about 1.468.
- FIBRING: EPJ B (2005) doi 10.1140/epjb/e2005-00299-7 "Optical transmission ... Fibonacci-class ring-resonators"; Opt. Express 17, 5176 (2009) quasi-periodic microring CROWs.
- GELKIN: Tanaka & Fillmore, J. Chem. Phys. 70, 1214 (1979): gel swelling time scales as size^2 / D, D of order 1e-7 cm^2/s (order of magnitude). PNIPAM lower critical solution temperature about 32 C (public).
- HEINZE2013: Heinze, Hubrich, Halfmann, PRL 111, 033601 (2013): EIT light/image storage in Pr3+:Y2SiO5 (0.05%), below 4 K, 606 nm, storage > 40 s, images after 1 min.
- HELIX: J. Micromech. Microeng. 22, 105017 (2012): true 3D microcoils inside fused silica by femtosecond laser; Opt. Lett. 49, 1217 (2024) helical-ring-core waveguides; Photonics Research (2025/26) doi 10.1364/prj.586188 stacked spiral delay coil 25.21 m, 125.98 ns, 0.29 dB/m.
- LN: Lithium niobate: n_e about 2.2, r33 about 30.8 pm/V (Weis & Gaylord, Appl. Phys. A 37, 191 (1985)).
- LSC: LSC with photonic band-stop top mirror: ACS Photonics (2015) doi 10.1021/acsphotonics.5b00630; J. Opt. 20 (2018) aaa074; QD-LSC with 96%-reflective stopband at 650 nm raised trapping efficiency 73.3% -> 95.1% (par.nsf.gov 10174584). Yablonovitch, JOSA 70, 1362 (1980): thermodynamic limit of luminescent concentration via Stokes shift.
- MA2021: Ma et al., "One-hour coherent optical storage in an atomic frequency comb memory", Nature Communications 12:2381 (2021): 151Eu3+:Y2SiO5, 1000 ppm, 99.3% isotope enriched, ZEFOZ field + dynamical decoupling, 1/e storage lifetime 52.9 min (CPMG), 96.4% fidelity after 60 min, time-bandwidth product 3.6e9.
- MATSUZAWA1996: Matsuzawa et al., J. Electrochem. Soc. 143, 2670 (1996): SrAl2O4:Eu2+,Dy3+ long-persistent phosphor, afterglow detectable > 24 h; green emission (~520 nm), UV/blue excitation.
- PLASMA: Plasma mirrors: Ziener et al., J. Appl. Phys. 93, 768 (2003) doi 10.1063/1.1525062: 800 nm fs pulses, reflectivity rises near 1e13 W/cm2, about 80% above threshold.
- PSL: Photostimulable storage phosphors (BaFBr:Eu2+ imaging plates, Sonoda et al., Radiology 148, 833 (1983)): energy stored in traps, released on demand by red/IR stimulation.
- PUCKETT2021: Puckett et al., Nature Communications 12:934 (2021): Si3N4 ring, intrinsic Q 422 million at 1570 nm, total loss 0.060 dB/m (0.046 scattering + 0.014 absorption), FSR 2.720 GHz, finesse 3005.
- PVAGEL2023: ACS Omega 8, 45483 (2023): SrAl2O4:Eu2+,Dy3+ in a transparent flexible PVA hydrogel/film (DMSO:water 80:20), afterglow about 5 h; CN 108277002 A (long-afterglow luminescent hydrogel); encapsulation studies for water resistance of strontium aluminate.
- REMPE1992: Rempe, Thompson, Kimble, Lalezari, Opt. Lett. 17, 363 (1992): dielectric supermirror total loss about 1.6 ppm per bounce.
- SAVCHENKOV2007: Savchenkov, Matsko, Ilchenko, Maleki, CLEO/QELS 2007 and NASA NTRS 20080048131: CaF2 crystalline whispering-gallery resonator Q > 1e11 (about 3e11) at 1.55 um, finesse > 1e7.
- SHI2015: Shi, Yu, Fan, "Limitations of nonlinear optical isolators due to dynamic reciprocity", Nature Photonics 9, 388 (2015): Kerr-type nonlinear isolators cannot isolate backward noise in the presence of a forward signal.
- SUN: Blackbody photon occupation 1/(exp(h nu/kT)-1); Sun T about 5778 K, solid-angle dilution about 2.16e-5 (public astrophysics values).
- TANAKA2007: Tanaka et al., Nature Materials 6, 862 (2007); Upham et al., Optics Express 16, 21721 (2008): dynamic Q control of a photonic-crystal nanocavity; Q raised 3,800 -> 22,000 within picoseconds captured a 4 ps pulse (18 ps photon lifetime) and released it on demand.
- US20140003810: US 2014/0003810 A1 "Reconfigurable optical networks": per-wavelength ring sets on demultiplexer outputs (routing).
- US7313329: US 7,313,329 B2 "All optical variable buffer queue useful in optical packet networks": WDM demultiplexer feeding wavelength-specific microresonator delay units as an optical buffer.
- WANG2009: Wang, Chong, Joannopoulos, Soljacic, Nature 461, 772 (2009): one-way backscatter-immune topological edge states in a gyromagnetic photonic crystal (microwave), forward/backward contrast near 50 dB.
- WATER: Water absorption: very low in the blue-green window (order 1e-4 to 1e-3 /cm), about 10 /cm order near 1550 nm (Hale & Querry, Appl. Opt. 12, 555 (1973)).
- XU2007: Xu, Dong, Lipson, "Breaking the delay-bandwidth limit in a photonic structure", Nature Physics 3, 406 (2007): all-optical tuning of coupled silicon rings stored light for 41 ps.
- ZHANG2019: Zhang et al., "Electronically programmable photonic molecule", Nature Photonics 13, 36 (2019): lithium-niobate coupled microrings, electro-optic dark-mode store and release.

optional suggestions made during this run are in sealed/SEALED-SUGGESTIONS-.md as numbered choices; they are not the until selection open.
