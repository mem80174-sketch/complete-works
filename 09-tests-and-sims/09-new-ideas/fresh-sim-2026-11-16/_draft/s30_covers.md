## 30. Covers and blankets: foil, space blankets, powders, volcanic, gases, water, solar (project, 12:51 AM)

**In plain words:**
- **Never put an insulating cover on anything that must shed chip heat.** In the model every 1 K hotter costs about **-1.99 % speed** (Gen-2 ceiling, best combination, 30 → 45 °C).
- **Covers help in three places:**
  - wrapping heat stores so they keep their heat
  - steering a radiator's colour and emissivity (white ceramic or black faces out, foil and blankets on the back and sun side)
  - keeping space hardware and stores warm in eclipse or arctic cold
- **Cheap volcanic powders** (perlite, pumice, ash) and **mineral wool** do the store job nearly as well as aerogel, for far less.

| Cover / blanket material | k W/m·K (typical, A) | Emissivity (A) | Where it HELPS | Where it HURTS |
|---|---|---|---|---|
| MLI space blanket (vacuum) | ~0.0001 effective | 0.03 outer | space: sunshield for radiator backs, battery / storage blankets | hurts if wrapped on chips or radiator faces |
| aluminium foil (low-ε) | — | 0.03–0.05 | Earth: wrap hot storage tanks (cuts radiant loss); space: back of panels | hurts on any surface meant to shed heat |
| black coating / paint | — | 0.90–0.95 | radiator faces (raise ε); solar absorber for heating mode in arctic start-up | hurts in sun-facing spots in the desert (absorbs sun) |
| white ceramic coat (Z-93 / AZ-93 type) | — | 0.90–0.92 IR, low solar α | space radiator (the ceramic coat); desert roof / enclosure skin | none found |
| mineral wool / fibreglass | 0.035–0.045 | — | storage tank insulation (Earth) | on chips: traps heat |
| perlite / volcanic ash / pumice powder | 0.04–0.06 | — | cheap loose-fill insulation for sand / rock / water stores; plentiful (US: NM, OR) | on chips: traps heat |
| basalt fibre / basalt powder | 0.03–0.04 (fibre) | — | high-temperature store insulation; fire-safe | on chips: traps heat |
| silica aerogel blanket | 0.013–0.02 | — | thin insulation where space is short (pods, space) | cost; on chips: traps heat |
| organic: cork / wool / cellulose / straw | 0.04–0.05 | — | low-cost store insulation (Earth, dry) | fire / moisture risk near electronics |
| still air / dry N₂ / argon gap | 0.026 / 0.026 / 0.018 | — | the dry-N₂ case; double-wall store | none (already used) |
| vacuum gap (Dewar) | ~0 | — | space; best Earth store insulation (vacuum panels) | walls must carry 101 kN/m² on Earth |
| water jacket | 0.6 (but it carries heat away) | — | heat CAPTURE around the case (reverse mode feed) | raises nothing; it is a coolant, not a cover |
| solar-assisted (collector + store) | — | — | arctic / space: add heat to stores; desert: no | adds heat you then must reject in hot sites |
| combos (MLI + Al foil + perlite, etc.) | layered | — | storage tanks and space hardware | same rule: never on surfaces that must shed chip heat |

**Store heat leak** (cube tank; outside h 10 W/m²K; typical k, A):

| Store insulation (1 MWh water tank, 60 °C in, 20 °C out) | Heat leak W | Loss per day |
|---|---|---|
| bare (h~10 W/m2K) | 22,497 | 54.0 % |
| 10 cm mineral wool | 865 | 2.1 % |
| 10 cm perlite | 1,071 | 2.6 % |
| 2 cm aerogel | 1,570 | 3.8 % |

**Second check:** 10 cm mineral wool gives U = 1/(0.1 + 0.1/0.04) = 0.38 W/m²K. On 56.2 m² with ΔT 40 K that is 865 W, about 2 % of 1 MWh per day ✓.

**By environment:**

| Environment | Use covers for | Avoid |
|---|---|---|
| Space | MLI on the backs of radiators, stores and electronics boxes; white ceramic / black faces on radiators; latch-switched ε or louvres (§21) | Any blanket on radiator faces or towers |
| Hot desert | White ceramic skins on enclosures and roofs (low solar gain); insulated stores | Black or insulating covers on hardware in the sun |
| Tropical | Sealed dry-N₂ case; insulated stores | Covers that trap moisture |
| Temperate | Insulated heat-reuse stores | — |
| Arctic | Insulate enclosures for cold start; solar-assisted store warming; heat reuse | Over-insulating running racks |
| Underwater / underground | Not needed (the sink is the cover's opposite) | Fouling-prone wraps |

**Sourcing:**
- Perlite, pumice and basalt: US (NM, OR, HI), allies and global.
- Aluminium foil and mineral wool: everywhere.
- Aerogel: US makers exist (A).
- MLI: US space suppliers.

**Claim note:** covers are known by themselves. Only "latch-signal-switched emissivity / louvres" (parallel P4) and "store insulated and charged on latch prediction" tie to the methods. Everything else goes in range language only (parallel P11).
