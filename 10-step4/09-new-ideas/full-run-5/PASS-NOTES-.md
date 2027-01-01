# pass notes (run record; NOT the max; not a summary for the owner)

Log re-read: 1,194,808 bytes, mode 600, prefix SHA256 starts 0f00754606db25e0; last entry (no new entry since the combine, so the combine already includes every entry through the latest; no answer about how the engines move has appeared in the log).

Done this pass (new files only):
- step4/walks_.py -> WALKS-.json: the analysis-chosen inputs of 15 serving sims, plus the family-kernel load input, were walked (shares and probabilities across 0..1; open inputs from their physical start, doubling until the output stopped moving; joint grid or a fixed-seed sample of 5,000 points).
- step4/gap_ledger_.py -> GAP-LEDGER-.json/.md and QUESTIONS-HINT-FREE-.md. Inputs are now classed SWEEP only where every input of the sim was walked to a bound or until the output stopped moving: space shutdown (both), thin target, cooling reuse, vessel fit share, ship powering (length 1 m up to the 200 m top size; speed walked across the displacement range; the wetted-area guess dropped because the metric is per m2), family-kernel loads (walked until safety factor 1).
- Optional-chosen inputs on items that are not held: 76 -> 34.

Not replaced (the walk keeps going with no stop in the model, so no value can come from it): gyro power (rotor rim speed: the stop is the rotor material limit, and the rotor material is not in the words), prism-eye heat, ice cold store, inline cleaner, Syldrun regen, HBM stack thermal, hunger in-situ, debt path, redundancy (#74, #78: counts with no numeric output). Each needs an item-specific bound (material, temperature limit, size), which is item-model work.

Still not done (run work, not cards): 486 option lines that are not in a ranked loop, and 101 with fewer than 2 of the options. Each is a separate free-text idea (coatings, pinholes, prisms, shapes, ...) that needs its own physical model before it can be ranked. Ranking them with an automated score would be a made-up ranking, so it was not done. 58 needs_sim / model-not-built lines; 55 items still on generic family kernels only; 6 FAIL physics verdicts kept visible, no fix invented; 9 engine lines at the edge of the open range (walk reported; fill still climbs; 37 is not locked); wall stays a SWEEP with nothing locked.

Ceiling test on GAP-LEDGER-: 0 of 59 not-held items pass; 8 held items still run and stay held.
