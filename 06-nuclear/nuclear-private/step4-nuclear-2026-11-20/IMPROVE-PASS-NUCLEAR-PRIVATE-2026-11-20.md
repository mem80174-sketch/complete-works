# PRIVATE: improvement pass, NUCLEAR (conceptual only), 20 Nov 2026 PT

**PRIVATE. Stays only in 06-nuclear/nuclear-private.** Conceptual: heat, power, cooling, materials, shapes, structure. No core, fuel, enrichment, weapons, shield design, safety/protection systems, or plant control. Public PCM only (the private media stay in the trade-secret folder). Model, not proof.

## A. Non-safety site compute / balance-of-plant cabinet ride-through (the heat-store idea, PUBLIC paraffin)

- worst: 5000 W cabinet, 100 kg PCM, 70% usable -> ~46.7 min before the PCM is spent (PCM melt point must sit below the cabinet limit).
- mid: 3000 W cabinet, 100 kg PCM, 80% usable -> ~88.9 min before the PCM is spent (PCM melt point must sit below the cabinet limit).
- best: 2000 W cabinet, 100 kg PCM, 90% usable -> ~150.0 min before the PCM is spent (PCM melt point must sit below the cabinet limit).

Plain read: tens of minutes to ~2.5 h of thermal ride-through for non-safety cabinets. Safety-related cabinets / blackout coping: FLAGGED, not modelled.

## B. N2 ice / thermal store cover (1000 m3)

- worst: standing loss PIR 199.6 kWh/day -> VIP-class 90.7 kWh/day; saves 108.9 kWh/day = 12.6% of the daily cycled energy.
- mid: standing loss PIR 166.3 kWh/day -> VIP-class 75.6 kWh/day; saves 90.7 kWh/day = 3.9% of the daily cycled energy.
- best: standing loss PIR 133.1 kWh/day -> VIP-class 60.5 kWh/day; saves 72.6 kWh/day = 2.4% of the daily cycled energy.

Plain read: a real but modest gain (about 2-13% of the daily cycled energy), largest in the worst case where little is cycled.

## C. Other updates, honestly
- Maxed chip cooling stack: applies to site compute unchanged (full-catalog result); not a nuclear-specific gain. At plant scale heat removal is coolant-loop limited; spreader k is not a lever.
- Warm-coolant compute (full-catalog option C6) would shrink the compute chilled-water load the N1 absorption-cooling line serves, so the two partly cancel. Not placed here: cross-catalog FLAG X5 for project.
- Pockets burst / bandwidth levers: no conceptual nuclear gain (N3 fibre sensing is not bandwidth-limited).
- Prism home test: no nuclear link.
- N5 shielding: still no help from pockets, cooling or covers.

## Flagged for the lawyer: not modelled, no grade

| ID | Topic | Status |
|---|---|---|
| NUCLEAR-FLAG-safety | the 1/4/7 kill / duress codes applied to plant control or protection systems; any safety-related cabinet or station-blackout coping use of the ride-through | FLAGGED FOR LAWYER (and regulator), not modelled, no grade |
| NUCLEAR-FLAG-fuel | isotope-enriched boron feedstock (P1) or boron absorber / control materials in a nuclear setting; isotope separation is export-controlled | FLAGGED FOR LAWYER, not modelled, no grade |
| NUCLEAR-FLAG-cyber | today's optical-link / bandwidth levers inside plant control or security networks (regulated cyber / physical protection) | FLAGGED FOR LAWYER, not modelled, no grade |
| NUCLEAR-FLAG-materials-in-field | boron- and arsenic-containing parts (BAs, c-BN) inside a neutron field (absorption, activation) | FLAGGED FOR LAWYER / specialist, not modelled, no grade |

New sealed cards in this folder: none (the ride-through uses the heat-store idea; the warm-coolant option is the full-catalog card C6, flagged X5 rather than duplicated).

Tests 3/3 pass.
