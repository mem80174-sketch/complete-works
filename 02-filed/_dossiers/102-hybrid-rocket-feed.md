# 102 Hybrid rocket feed

## Versions retained

- Dec 11: independent electric and other feed paths, deployable solar arms and diamond compound-eye lenses with diodes.
- Dec 20: filed version with optional valve diagnostics.

## Latest complete design

Purpose: a hybrid rocket whose more powerful electric feed works alongside the other feed without being connected to it, so either still works if the other fails, and which recharges in orbit after unloading.

Feed: as filed, a tank and manifold supply a high-power electric pump loop and a separate pressure-fed or gas-generator loop. A dual check-valve block isolates them before a shared injector and thrust chamber. An optional ion or Hall thruster is a third backup.

Recharge: after the payload is released in space, arms come out and unfold solar panels that recharge the battery.

Optics: diamond convex and concave compound lenses or eyes concentrate light to absorb more faster, with diodes. As filed, the concentrator focuses onto a photodiode and photovoltaic array.

Accepted add-on: ultrasonic flow transducers across the check valves and a comparator that flags a poorly seated valve before ignition.

Tiers: C uses the electric pump with a pressure-fed fallback, M a gas-generator fallback, P all three backups.

Works with: My engine, the rocket nozzle and reentry skirt, the spacecraft pods and the battery tech.

## What is in the filed text

- Filing of 12/21/2026 (64/225,563), T/49.txt:1911-1938: Decoupled hybrid rocket feed, solar-arm recharger, diamond compound-eye concentrator and valve diagnostics.
- Filing of 12/21/2026 (64/225,563), T/49.txt:1939-1993: Parts, assembly and earlier versions.


## Missing or altered

- A note recorded the electric one are not connected. The filing reads this as an electric pump and a chemical backup pump sharing one chamber. That reading is draft notes; the wording also allows two separate drives.
- The filing says the build chain runs from Stage 0 to Stage 3 (T/49.txt:1924-1925) without describing the stages. The Dec 11 study describes three stages in 04-trade-secrets/trade-secrets-private/HYBRID-ROCKET-SOLAR-DIAMOND-RECHARGER-DEC11/HYBRID-ROCKET-SOLAR-DIAMOND-RECHARGER-REPORT.md. 
- The Dec 11 study found diamond works better as a heat spreader under the cells than as a bare lens. The filing keeps diamond only as the lens. 
- Held it for a lawyer on Dec 11. It was released on Dec 20 with all unfiled and sealed non-secret items.
- It was not added to the Dec 27 rocket filing (T/61.txt), although a request covered include rocket stuff not yet in. It remains filed in T/49.

## Assumed values (not measured)

- Given value: None for the design. The 8% and 4% figures in are a royalty example.
- Assumed value: Thrust, propellant, masses, array sizes, battery sizes, concentration ratios, failure rates and all modeled figures.

## Parts, assembly and drawings

Filed parts: T/49.txt:1939-1953. Assembly: T/49.txt:1954-1985.

## Scope note

Read all 8 rows tagged to this entry in the source map, searched all rows for solar arm, hybrid rocket, recharge battery, compound eye and convex, and checked ALL-tagged design changes. Quoted 11 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 8093), (row 8097), card@30673 (row 8156), (row 9463).

## Test inputs

- Intended purpose: Keep a rocket fed when one feed fails and recharge it in orbit.
- Metric that matters: Mission reliability, added mass, delta-v cost, recharge time and power per kilogram of the array.
- Strongest real-world alternative: A conventional turbopump-fed upper stage with engine-out redundancy and a flat deployable solar array.
- Versions to test separately: Electric pump with pressure-fed backup; with gas-generator backup; with Hall backup; two separate drives.
- Combinations from the full day-one set: My engine hex-shaft design, the super-battery and hybrid battery and capacitor store, the spacecraft pods and HelioMesh beamed power. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 04-trade-secrets/trade-secrets-private/HYBRID-ROCKET-SOLAR-DIAMOND-RECHARGER-DEC11/sims/sim_hybrid_rocket_solar_diamond.py; 03-unfiled/unfiled-sealed-nonsecret-2026-12-20/step4/run_unfiled_nonsecret_step4.py; 04-trade-secrets/trade-secrets-private/STEP4-SEALED-HYBRIDS-2026-12-17/run_sealed_hybrids.py
