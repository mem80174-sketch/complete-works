# Row #316: tsunami stop / bounce-back + energy. Results (+)

PRIVATE.; options section added (America/Los_Angeles). This is 100% the project idea. Nothing was filed, sent or paid. The sims are honest first-order checks (linear long-wave theory plus a linearized drag belt), not proof. Unknowns are marked needs_sim. There is no over-unity: any energy captured comes out of the wave. Sims are run in worst / mid / best cases. Pieces and sources are in PIECES-.md, and raw numbers are in sims/SIMS--RESULTS.json. Tests: 14 of 14 pass (sims/TEST-OUTPUT-.txt).

Scenarios (deep-water amplitude, period):
- Worst: 2.0 m, 60 min.
- Mid: 0.5 m, 20 min.
- Best: 0.2 m, 10 min.
- Each event is taken as 3 main waves.

## Bottom line
- **Viable: yes for protection, near shore. No for "far out", and no as a tsunami power plant.**
- The working design is the layered bounce-back plus "pillar rows" idea, placed at the **bay mouth or nearshore (10–63 m deep)**:
  - an emergent caisson wall built from the hex sections, which reflects the wave;
  - a seaward belt of the pillar rows and columns, which drags energy out;
  - daily wave-power chambers to make it earn between rare tsunamis.
- **Protection:**
  - Real-world proof is Kamaishi 2011: shore height went from 13.7 to 8.0 m, and arrival came 6–8 min later.
  - The sims show the pillar belt cuts amplitude by about 30–50% (mid), and a near-surface reef 1 km wide reflects 46–80% of amplitude.
  - It reduces the wave and buys time. It does not "stop" a big one.
- **Energy:**
  - Tsunami energy is worth almost nothing to catch: about 37 MWh per km per event (mid), about $3.7k, from a 75 MW power take-off that sits idle for about 200 years.
  - Daily waves are the real money: about 25 GWh/yr per km (mid) and up to about 90 GWh/yr per km (best, about 8,600 homes). That pays back in about 6.5 years only at energetic sites.
- **Physics hard limit:** energy that is bounced back is not captured. R² + T + D = 1, and harvest can only come from D, the part the device absorbs.

## S1. What a tsunami carries (mid)
| Depth | Speed | Wavelength | Amplitude | Flow speed |
|---|---|---|---|---|
| Deep, 4000 m | 198 m/s | 238 km | 0.5 m | 0.025 m/s |
| Shelf, 200 m | 44 m/s | 53 km | 1.1 m | 0.23 m/s |
| Nearshore, 20 m | 14 m/s | 17 km | 1.9 m | 1.3 m/s |

- Energy flux is about 249 kW per m of crest (40 kW/m best, 3,980 kW/m worst).
- One event carries about 0.9 GJ per m (best 0.07, worst 43).
- Over 1,000 km of crest that is about 9e14 J, which matches the ~1e15 J order.

## S2. Bounce-back / reflection
- **Nature already bounces back a lot.** A sharp shelf break (4000 → 200 m) reflects about 63% of amplitude (40% of energy).
- **Far out (shelf, 200 m):**
  - A block half the depth tall and 1 km wide reflects only 2–12% of amplitude.
  - Even 90% of the depth and 5 km wide reaches only 62–81%.
  - Cost is about $0.9–3.5B per km just for a basic mound (S6).
  - **NO.**
- **Nearshore (20 m), near-surface reef (0.9 of depth, 1 km wide):**
  - Reflects 48% / 80% / 71% of amplitude (worst / mid / best).
  - Energy that gets through: 77% / 37% / 50%.
  - Cost about $0.45–1.8B per km.
- **Emergent wall (the "a little above"):**
  - Reflects fully in linear theory.
  - The crest doubles at the wall: 15 m worst, 3.8 m mid, 1.5 m best. Needed freeboard is 20 / 4.9 / 2 m.
  - In the worst case the wave becomes a breaking bore: needs_sim.
- **Bragg (anti-phase "reverse" by many bars):**
  - 8 tuned bars reflect 99% of amplitude.
  - But the bar spacing is 3.5–21 km, the array is 28–165 km long, and it needs 138–827 million m³ per km of coast.
  - **FAIL at tsunami scale.** It is only good against storm waves.

## S3. Catching the tsunami's own energy
| Case | Captured per event per km | Power take-off needed | Its cost | Event every | Value per year |
|---|---|---|---|---|---|
| Worst | 598 MWh | 398 MW | $1.2B | 500 yr | about $72 |
| Mid | 37 MWh | 75 MW | $112M | 200 yr | about $19 |
| Best | 6 MWh | 24 MW | $19M | 50 yr | about $22 |

**FAIL economically.** Use the power take-off only as a damper (sealed choice #42) and size it for daily waves.

## S4. Dual use: daily wave power (makes or breaks the money)
| Case | Resource | Average power | Energy | Wave-plant cost | Net per year | Payback |
|---|---|---|---|---|---|---|
| Worst | 8 kW/m | 0.6 MW/km | 5 GWh/yr | $31M/km | −$1.2M | never |
| Mid | 15 kW/m | 2.8 MW/km | 25 GWh/yr | $57M/km | +$0.2M | about 263 yr |
| Best | 30 kW/m | 10.3 MW/km | 90 GWh/yr | $88M/km | +$13.5M at $180/MWh | 6.5 yr |

- Public anchor: Mutriku (Spain) is 259 kW and about 246 MWh/yr, with a capacity factor of about 0.11 and a cost of about €500/MWh.
- Sharing the breakwater cost is what helps.

## S5. Survivability (emergent wall, 20 m deep)
- Net push is 4.2 / 0.83 / 0.31 MN per m (worst / mid / best).
- To resist sliding it needs 707 / 141 / 53 t per m of submerged weight.
- For reference, Kamaishi was about 1,200 t/m and still failed, from overflow plus scour of its foundation mound.
- Scour and overtopping: needs_sim (CFD plus a physical model).

## S6. Cost per km (rubble/caisson volume, $25–100 per m³)
| Depth | Cost per km |
|---|---|
| 10 m | $17–67M |
| 20 m | $37–146M |
| 40 m | $98–394M |
| 63 m | $207–827M |
| 200 m | $1.7–6.7B |

Calibration: Kamaishi actual was about $800M per km at 63 m (about $1.6B total).

## knobs (each one the, tagged)
| Knob | Energy or power needed vs what the tsunami carries (mid) | Verdict |
|---|---|---|
| Pillar rows and columns, heights and shapes (S10; 648 configs per case) | Passive, so no input power needed. A 2 km belt of 10 m pillars at 30 m spacing, 0.8 of the depth tall, leaves this much amplitude behind it: 20 m deep: square 0.57, hex 0.69, round 0.73. 10 m deep: square 0.32, hex 0.46, round 0.51. Square / flat faces beat hex, and hex beats round. Taller is better. Shallower is better. Bigger waves are cut harder, because drag grows with speed. The cheapest ≥30% cut is about $241–342M per km (a 500 m belt). The near-total cut is about $12.5–14B per km. In the worst case linear theory breaks: needs_sim | **WORKS** (cost-limited) |
| Best spot (S13) | Deep: none. Shelf: mega-cost. Bay mouth / nearshore 10–63 m: best. Local tsunamis arrive in 10–30 min, so inflatables (hours to fill) work only for distant tsunamis (4–15 h of warning) | Bay mouth + nearshore |
| Disperse sideways (lens/cloak "steer") (S12) | The lens must be about one wavelength across: 8–50 km. That is 277–9,985 million m³, about $11–400B. Spreading 2× cuts amplitude to 0.71, but the energy lands on neighbors | FAIL at coast scale. Point assets only: needs_sim |
| Disperse up "into the air" (S12) | The flow alone lifts a jet only 0.01–1.4 m. Run-up at a wall is 1.5–15 m. The water falls back, so only turbulence loss is real. Lifting the whole crest 10 m equals about 1e9 J/m, which is the whole wave energy | Partial (spray/breaking). Share needs_sim (CFD) |
| Ionizing (S8) | Ionizing 1% of the crest water takes about 7.8e3× the tsunami energy (1.9e3–1.9e4×) | **FAIL** |
| Breaking bonds/electrons (S8) | Boiling (H-bonds) takes 2.6e4× (6.5e3–6.5e4×). Electrolysis takes 1.8e5× (4.6e4–4.6e5×). Neither removes the water's momentum | **FAIL** |
| Reverse polarity (S8) | Diamagnetic "push" needs 65–205 T to hold the wave head. The strongest continuous lab magnets are about 45 T. An electric field in seawater (5 S/m) only makes current, heat and chlorine | **FAIL** |
| Magnetic move / MHD (S7) | The wave carries 0.25 GW/km. Over a 5 km belt at 1 T it needs 38 MA per km, 1.1 GW/km of heat and 14 kg/s of chlorine per km, and the magnet stores about 970× ITER's magnet energy per km. At 10 T the heat is small but the magnet is about 97,000× ITER. Passive MHD harvest is 2 W/m³ | **FAIL** |
| Thinning/stretching (S12) | Stretching along the coast (spread): see the lens row. Stretching by frequency dispersion happens naturally in deep water. Not controllable | FAIL as a device |
| Taking and using (S3/S4) | Tsunami harvest is worthless (S3). Daily waves pay only at good sites (S4) | Daily waves only |
| Active anti-phase "reverse" wave (S9) | Must put in power equal to the wave: 0.04 / 0.25 / 4 GW per km, perfectly timed | **FAIL** (a cost, not a source) |
| Grid export to cities (S4 + S11) | 33 kV subsea cable is about $0.6–1.5M per km, losing 0.8–3% per 10 km. Mid 25 GWh/yr per km is about 2,400 homes. Best is about 8,600 | WORKS (cable) |
| Undersea cable vs "using waves" link (S11) | Radio in seawater loses 1,220–38,600 dB per km, so no power can pass. Acoustic: data yes, bulk power needs_sim. Microwave through the air from pillar tops: 35–60%. Laser: 15–35% | Cable for power; waves for data (#284) |

## Best configuration (from the pieces)
1. **Line 1, seaward (10–20 m deep):** the pillar rows and columns. Square or flat-faced, 0.8 of the depth or more tall, 0.5–2 km belt. It is permeable to boats, sediment and sea life.
2. **Line 2, bay mouth:** an emergent caisson wall of the hex sections (#305/#1).
   - Floated out and joined, with ballast fill (#163/#167) and layered build (#145).
   - Angled so the bounce-back goes out to sea (sealed #44).
3. **Daily power:** wave chambers in the caissons (sealed #40) and/or an overtopping reservoir (#151, sealed #41).
   - Reversible power take-off (#171/#293) that turns into a damper during events (sealed #42).
   - Storage in the #3 battery blocks, and export by #264/#286 cable.
4. **Control:** Syldrun (#107) with ask-first (#302) and a one-time token tied to the exact action (pick #17).
   - Vessel interlock on the gate.
   - Optional standing emergency rule (sealed #43, OFF until picked).
   - Fuzz test: 0 violations in 9,000 runs.
5. **Inflatable crest/pillars (#262):** for distant tsunamis only.

## Versions and scale
Tiers regraded: C < M < P (C least, M middle, P best), listed C, M, P; P at any scale. The words: "."; .

| Version | Scale | Configuration | Cost (structure + power) | Money |
|---|---|---|---|---|
| Commercial (C, base) | 1–10 km, port or bay mouth, 15–63 m deep | Single-line hex caisson wall (B1) + B6 wave chambers at 10 MW/km + pressure-only sensors; no pillar belt | $0.1–0.9B per km + about $31M per km | Best site, 5 km: about $27M/yr from energy (10 of 30 MW/km); mid about $0.3M/yr. Crest at the wall: no belt, so 1.0 of the arriving wave |
| Military (M, middle) | Naval harbor mouth, any length to 10 km | Two-line B3 (B2 belt + B1) with a 20-row belt + hardened caissons + B10 islanded microgrid with storage + 20 MW/km chambers. Gate, acoustic tracking and hardening are sealed , named only | Commercial plus about 20–50% (est.) | Value is resilience (power stays on). Belt leaves 0.38 / 0.72 / 0.87 of the wave (worst / mid / best) |
| Private (P, best) | Any scale: S0 module up to S5 regional (estate, island, port, coast) | Full two-line B3 with a 50-row pillar belt + tuned gap (#49) + B6 chambers at 30 MW/km + B10 off-grid/islanded storage at 2N + B5 inflatable add-on + pressure-only B8 + #47 apron, #48 piles, #52 sensors | Commercial plus about 40–90% (est.: denser belt, more chambers, 2N storage and controls) | Belt leaves 0.20 / 0.51 / 0.73 of the wave; with the tuned gap the wall crest is 0.74 / 0.58 / 0.41 of wall-only. Best site, 5 km: about $81M/yr from energy |

- Production: precast caissons in dry docks or floating docks, floated out. Pillars are precast or slip-formed, with CFRP (MS-14) as a corrosion option.
- Example protection value: $5B of exposed assets, a 1-in-200-year event, 30% damage, and a 40% cut gives about $3M/yr of avoided loss per town. So the case rests on lives and time saved, as at Kamaishi.

## Options ("And remember options"; always Commercial, then Military, then Private, per)

The knobs are all done: each one is simmed in worst / mid / best and covered by tests (see the knob table above). words: "C then M then P always...."

### Builds and variants (with the version each fits)
| Build | What it is (the pieces) | Commercial | Military | Private | Misuse flag |
|---|---|---|---|---|---|
| B1 Hex caisson wall (#305/#1, #145, #163/#167) | Emergent wall that bounces the wave back | Port / bay mouth | Harbor mouth | Short wall for an asset | Low |
| B2 Pillar rows/columns belt  | Permeable drag belt with chosen heights and shapes | Seaward first line | Same | Pillar patch | Low |
| B3 Two-line, B2 + B1 (sealed #45) | **Best protection** | Option (base is B1 single line) | Standard | Standard, at any scale | Low |
| B4 Near-surface reef (0.9 of depth, 1 km wide) | Submerged, so no view or boat block above the water | Where ship traffic must pass over it (draft limits) | Rare | Rare | Low |
| B5 Inflatable crest/pillars (#262) | Raised only for distant tsunamis | Add-on | Add-on | Add-on | Low |
| B6 Retrofit an existing breakwater with wave chambers (sealed #40/#41) | **Cheapest way into power** | Best entry | Base power | Marina | Low |
| B7 Ship gate with vessel interlock (Syldrun #107/#302) | Closes the harbor opening | Optional | Common | No | **MEDIUM:** a closable harbor gate can be used to blockade or deny access |
| B8 Sensor net (pressure sensors to Syldrun, sealed #46) | Warning and timing | Pressure-only | **HIGH if acoustic:** hydrophone arrays can track vessels and submarines (surveillance) | Pressure-only | Civilian-only option: pressure sensors only, no acoustic tracking, public data feed |
| B9 Wave steering/lens (S12) | Sends the wave sideways | Not viable | **FLAG:** sending energy toward others (not viable at scale anyway) | Not viable | Keep out. Any redirect must aim at open sea only (sealed #44) |
| B10 Islanded microgrid + storage (#3, #264/#286) | Power stays on after the event | Grid export to cities | Base resilience | Off-grid resort or plant | Low |

**Civilian-only option (the preference):**
- Use B1 + B2 + B6 + B10, with pressure-only sensors.
- No closable gate. Openings stay passive and staggered (B1 offset double row).
- No acoustic vessel tracking.
- Use the open-safety data feed only.
- Licence terms can bar weapon or surveillance add-ons (counsel to confirm wording). Still 100% the.

### Sizes, smallest to largest (cost range = wall + wave plant, best case, up to wall + wave plant + pillar belt, worst case; energy at worst / mid / best sites)
| Size | Length | Cost | Daily wave energy | Commercial (C, base) | Military (M, middle) | Private (P, best) |
|---|---|---|---|---|---|---|
| S0 one module | 1 hex caisson, ~30 m | $3.7–16M | 0.1 / 0.7 / 2.7 GWh/yr | Pilot (single line) | Test unit (hardened) | Top-spec module at a plant intake or pier |
| S1 point asset | 0.2 km | $25–104M | 1 / 5 / 18 GWh/yr | Small terminal | Pier | Resort, plant or marina, full two-line + belt |
| S2 small harbor | 1 km | $0.12–0.52B | 5 / 25 / 90 GWh/yr | Fishing port | Small base | Estate, island harbor or private port, full spec |
| S3 port / bay mouth | 5 km | $0.6–2.6B | 25 / 124 / 450 GWh/yr | **Sweet spot** (single line + chambers) | Naval harbor (two-line, 20-row belt) | Private port or island, full spec |
| S4 large bay | 10 km | $1.2–5.2B | 50 / 248 / 899 GWh/yr | City bay | Fleet base | Island or bay owner, full spec |
| S5 regional multi-bay | 50 km | $6–26B | 250 / 1,240 / 4,495 GWh/yr | National program (base spec) | Regional, if any (sealed items named only) | Private regional program, full spec |

- Bigger means more energy for cities (point), but cost grows at the same rate. Each km still pays back only at sites with 25–30 kW/m or more (S4).
- Kamaishi check: about $800M/km at 63 m deep. Deeper water raises cost steeply (S6).

### Shapes
- **Pillars (S10):** square or flat face is best, hex is next, round is last. Height 0.8–1.0 of the depth beats 0.5. Spacing 1.5–2 × the diameter. Shallower water (10 m) beats 20 m.
- **Wall in plan:**
  - straight (cheapest);
  - V / chevron angled to send the bounce-back to open sea (sealed #44, needs_sim);
  - offset double row, which leaves a passive ship passage without a gate (the civilian-only choice);
  - arc around one asset (Private).
- **Wall cross-section:**
  - vertical caisson (least volume);
  - trapezoid rubble mound (cheapest per m³, more volume);
  - recurved return-flow face (public, EMID-type);
  - submerged reef (B4).
- **Crest height:** at least 2 × the nearshore amplitude × 1.3. That is about 2 m (best), 4.9 m (mid) or 20 m (worst) at 20 m deep.

### Placements (best first)
1. Bay mouth, 15–63 m deep (proven at Kamaishi).
2. Nearshore pillar belt, 10–20 m deep.
3. Mid-shelf, 40 m deep, only to buy time.

Not viable: shelf (200 m) or deep water.

### Best combos
| Rank | Commercial (C, base) | Military (M, middle) | Private (P, best) |
|---|---|---|---|
| 1 | S3 bay mouth: B1 single line + B6 wave chambers + B10 grid export + pressure-only B8. Civilian-only fits fully | S2–S4 harbor: B3 two-line (20-row belt) + B10 islanded power. The gate, acoustic sensing and hardening are sealed , named only. A civilian-only variant drops them | Any size S0–S5: B3 two-line with a 50-row belt + tuned gap + B6 at 30 MW/km + B10 2N storage + B5 add-on + pressure-only B8 |
| 2 | Retrofit an existing breakwater: B6 + a short B2 belt | B6 retrofit + B10 (lowest misuse) | B1 arc around one asset + full belt, for a point asset |
| 3 | B4 reef where ships pass over it | B5 inflatable add-on for distant events | S0 top-spec module pilot first, then scale up |


## All-US supply and international
- **US:** cement, aggregate, armor stone and steel are domestic. Marine construction must use Jones Act (US-built) vessels, and that fleet is limited, so expect schedule risk.
  - Wells/impulse turbines are mostly made in the EU, and US power take-off makers are small.
  - LFP batteries are mostly imported. Sodium-ion (MS-17) is an option.
  - US subsea HV cable plants are few, with long lead times.
  - Permits: USACE Section 10/404, CZMA, NEPA, ESA/MMPA, and BOEM beyond 3 nm.
- **International:** the biggest markets are Japan, Indonesia, Chile, India and Pacific islands, with funding from the World Bank and ADB.
  - UNCLOS: territorial sea is 12 nm.
  - Liability if the reflected wave hits a neighbor's coast.
  - Export controls are likely EAR99 (no superconducting magnets used). counsel to confirm.

## Prior art (free public sources)
- Kamaishi deep tsunami breakwater (63 m, 2009). PARI results via Springer.
- EMID NL1039528 (2013): "return and annihilation" tsunami breakwaters. This is the **bounce-back / anti-phase** idea.
- EMID NL1040193 (2014): breakwater as wave energy converter, tsunami + daily power. This is the **dual use** idea.
- US 8,251,612: seabed-anchored inflatable barrier raised on a warning signal.
- arXiv 1607.02913: expandable rubber pillars as an Eaton-lens tsunami wall. This covers **pillars + inflate + steering**.
- Guenneau et al., PRL 101, 134501 (2008): pillar-array water-wave cloak.
- Bragg breakwater literature (ASCE JWPCOE 141(3)). Long-wave submerged-block solutions (Chang & Liou 2006; ASCE EM 139(2)).
- WO2020220634A1 (floating OWC breakwater), CN106640497A (overtopping breakwater generator), AU2021102244A4, Boros 1983 dynamic breakwater WEC (OSTI 6140582). Mutriku OWC plant data.

**Novelty outlook: low for the general idea.** Bounce-back, pillars, inflatables and dual-use power are all public. Possible narrow angles are combinations of the pieces:
- road- or float-transportable hex sections joined into a caisson line;
- Syldrun token-gated, ask-first emergency control with a vessel interlock;
- the reversible take-off that switches between generating and damping.

Advice: do not file this on its own now. At most it is a short add-on to PPA-19, if counsel sees value. No claims were drafted.

## Failures and open items
- FAIL: ionizing, bond breaking, reverse polarity (diamagnetic or electric), MHD magnetic push, active anti-phase, coast-scale lens/cloak, Bragg at tsunami scale, deep or shelf placement, tsunami-energy business, power over "wave" links in seawater.
- needs_sim:
  - worst-case nonlinear bore on the pillar belt and wall (CFD + flume);
  - scour and overtopping;
  - share of upward spray dissipation;
  - where the reflected energy lands (neighbor coasts);
  - acoustic power links;
  - CFRP pillar cost;
  - combined two-line effect.
- Ask-first conflict: local tsunamis give 10–30 min. Waiting for a human yes may be too slow. Sealed choice #43 is offered, and the decision is the.
- optional design choices #40–#46 were added (see the  sealed file).

## project decision (the)
Restore acoustic sensors (ship/sub/marine-animal tracking) and harbor gate into Commercial tier as safety features (vessel and marine-animal safety, detecting unknown subs). Civilian-only variant kept as an option. Flag for counsel: export-control/ITAR-EAR review for tracking sensors.

## Picks: #40-#46 all the; #43 emergency rule ON.
