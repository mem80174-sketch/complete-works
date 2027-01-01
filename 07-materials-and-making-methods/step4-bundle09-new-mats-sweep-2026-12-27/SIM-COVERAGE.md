# SIM-COVERAGE - Step 4 Bundle 09 new-mats sweep

| Item | Sim / test | Cases | Status |
|---|---|---|---|
| Every material x host cell | verdict() rule matrix, 520 cells | worst/middle/best reflected as X / C / H | done |
| Areal mass Tier C vs A36 | models.areal_mass | carried B09 | done (same-thickness caveat) |
| Orbital Tier P mass penalty | models.orbital_tierP_mass | 0.25, 1, 20, 100 m2 | done |
| Radiator rejection | Stefan-Boltzmann | 300/350/400 K; eps 0.6/0.8/0.9 | done (eps assumed, mesh emissivity unmeasured) |
| PCM storage | latent heat per 100 kg | published ranges | done |
| Marine skin buoyancy | mass saved per m2 | same thickness | done (pressure equivalence not established) |
| Trim-cell mix | linear mixture density | 0-100% water | done |
| Oil temperature fit | envelope comparison | B08 temps vs B09 tiers | done |
| Plasma N3 | none quantified | - | needs_sim (kept, not dropped) |
| Private crossings | qualitative only | - | needs_sim (no private recipe data used) |
