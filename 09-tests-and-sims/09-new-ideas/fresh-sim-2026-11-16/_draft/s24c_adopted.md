## 24c. Design choices adopted (project, 12:34 AM: "Implement what you said in the list above")

**In plain words:** the winners from the sound, vacuum, place, angle and nature-shape work are now the *preferred* design. The old choices stay as alternates or fallbacks, so nothing is dropped.

| Part | Now preferred | Kept as alternate / fallback | Number behind it | Where in the models |
|---|---|---|---|---|
| Light-turning faces (45° prism / tap) | **Silicon faces or mirror-coated faces**; 2-reflection tilt-proof turn at the base→shaft turn | LN faces only with underfill n ≤ 1.50 or face ≥ 50°; bare glass only in air / vacuum / dry gas (margin 1.4°) | Turn gain +8.3 % Gen-1 today / +1.4 % ceiling; 2-reflection turn saves 0.4–1.6 dB at 0.5–1° tilt | Design rule. The merged model already assumes no bare-glass loss (M2b) |
| Cooling pins | **Elongated oval pins along the flow, 2.5–4:1** (2.5–3:1 preferred test range) | Round pins (model baseline); 1.5–2.5:1 | 2-D: +26–39 % heat at equal pumping (A). Cooling multiplier **not raised until 3-D CFD** (M2c) | Not in the model (screened option) |
| Tower walls | Smooth (headline) | **Ribbed / scalloped / spiral walls as an optional side row** | Gen-1 today 110.6 → 119.8; Gen-2 near 6,835 → 7,334; ceiling 14,942 → 15,335 (upper bound; linear side-cooling assumption; lab item 73) | Side row only (M2a) |
| Coolant network | **Leaf-vein branched network with cross-loops** + latch-predicted valves reroute around a clog | Straight manifold; H-tree | Clog tolerance (Poiseuille, zones lumped; lab item 79) | Screened option |
| Enclosure, Earth | **Sealed dry-N₂ case** (lets coolant run below dew point in the tropics) | Vented case (§9); hex vents + fish-scale louvres for sand / rain | Louvres cost ~0.85 % of IT at 30° | Environment option |
| Enclosure, space | **Vacuum** (keeps glass TIR, no convection) + latch-driven radiator (§21) | Fixed panels + latch-predicted bypass; mechanical louvres | 1 MW rack 1,605 → 1,064 m² (−34 %); latch methods alone −17 % | §21 tables |
| Chillers | **Avoid chillers; use the coldest free sink** | Chiller only where speed per package matters more than per-kW efficiency | Chiller: ceiling 17,891 TB/s but 111.5 TB/s per kW vs 142.2 baseline | §23 |
| Coolant temperature | **Set from the site's sink** (sea / lake / fjord / dry / evaporative / radiator) | Fixed 30 °C baseline (tier tables) | Sea / lake +30 % package speed; desert −50 %; rack × VR 16.5–16.8× everywhere | §23; parallel claim 6 |
| Helpers | **Latch-timed piezo valves, ultrasonic bubble control (two-phase / space), vibration health check against the latch-predicted command** | Standard valves (F15); no ultrasonics | Piezo: rack power −0.13 to −0.15 points (two seeds) | §20 |
| Beam alignment | **Bonded single stack (rigid body)**; for separately mounted parts, **latch-error-steered piezo / MEMS micro-aligner** | Passive alignment only | 0.5 dB needs only 0.88 µm offset; 0.5 g moves 12 µm at 100 Hz | §20; parallel claim 2 |

**Not adopted (MERGE-NOTES "do not merge"):**
- golden-ratio values as headline choices (they tie or lose; they are named only inside ranges)
- egg / sphere hulls for racks (the cylinder wins; egg / sphere only for small pods)
- nautilus spiral septum numbers as gains (upper bound only)

**Who thought of what:**
- **project:** the direction to adopt these, and the underlying ideas the owner raised (sound 10:40 PM, vacuum 10:43, radiator 10:44, places 10:55, angles 11:08, nature shapes 12:10).
- **project-tooling (implementation options):** the specific values above (pin ratios, louvre angles, face materials).
