# PPA-17 — source trace and checks (PRIVATE — do not upload)

. Nothing filed or paid.

## Trace (item → the record → spec section → FIG → claims)

| Item | The record | Spec | FIG | Claims |
|---|---|---|---|---|
| Core A colour-decode hybrid | the PICK | 8.1–8.6 | 1–6 | 1–6, 14–17 |
| Multiple timed sources, overlap blockers | core run – | 8.7 | 7–8 | 7–8, 18 |
| Clock gears → equal-length spokes | #33 | 8.8 | 9 | 9 |
| FS-A FIG. 1–56 package details (text) | FS-A 64/205,038 | 8.9 | 10–11 | 11 |
| Hypervisor, virtual cores, hybrid | #138, #139, #140 | 8.10 | 12 | 12, 50 |
| Leave-on with backfill vs gate-off | #125 | 8.11 | 13 | 13, 49 |
| Machine-checked rules (Lean) | / | 8.12 | 14 | 19, 48 |
| Converter Z catalytic honeycomb body | the PICK | 9.1–9.5 | 15–20 | 21–26 |
| Converter pair / prism pair | #92, #96 | 9.6 | 21 | 30–35 |
| Volleys | #194 | 9.7 | 22 | 27 |
| Light gathering at joints | #202 | 9.8 | 23 | 29 |
| Larger / more efficient converter | #208 | 9.9 | 24 | 28 |
| Reduced analog front (partials) | #212, #215, #222 | 9.9 | 24 | — (described only) |
| Thermoelectric waste-heat cascade | the OK | 10.1 | 25 | 36 |
| Melt/boil/refreeze cooling | the OK | 10.2 | 26 | 38, 44 |
| Radiative cooling and refreeze | the OK | 10.3 | 27 | 37 |
| Laser power over the cable | the OK | 10.4 | 28 | 39 |
| Prism-split solar (prior-art flag) | brief | 10.5 | 29 | 40 |
| Regen braking | the OK | 10.6 | 30 | 41 |
| Fuel cells / electrolysis / catalytic body | the OK | 10.7 | 31 | 42 |
| Superconductors only where they pay | earlier record | 10.8 | 32 | 43 |
| 20 control-layer energy loops | | 10.9 | 33 | 45–47 |
| Recapture limit; no closed-loop gain | | 10.10 | 34 | 26, 36, 45, 48 |
| Materials (all mats, gas and fluids) | | 11 | 35 | — |
| Own power unit + plug-in source | #267, /, merged | 10.11 | 37–38 | 51–57 |
| Variations | — | 12 | 36 | — |

## Checks (src/check.py, run)

- All four upload/reference PDFs are clean for: Syldrun, nuclear terms, internal scores (1.875, 2.8), message ids, file paths, optional/choice wording, sealed method names, and the co-inventor name.
- Frozen claims md5: v9 66a68b41822707b683d1d50b45e4b952, v10 1db53e092f737cdc07fc9c4b201daad5, v11 bf97ece11552815f8a1fc79c07d5f85e (all unchanged).
- PPA-16 upload PDF SHA-256 values are unchanged.
- Every FIG. 1–38 is referenced in the spec. FIG. 56 also appears, but only as the FS-A "FIG. 1–56" citation.
- The abstract is 139 words (150 or fewer).
- File names contain only letters, digits, dots, hyphens and underscores.
- No invented numbers. Public values are labelled; device values are OPEN.
- 78 numbered paragraphs (after the  merge).
-: boron arsenide (a thermal material, not nuclear) restored in section 11 (2 places) and whitelisted in check.py. Upload PDFs rebuilt; page counts unchanged (26 + 36).
-: own power unit merged (10.11, FIG. 37–38, claims 51–57). Rebuilt: 28 pp + 38 sheets = 66. Checks clean.

## trace
- 10.11 additions: #56, #55, #52, #61–63, #54, #26, #86, #72, sweep item 5 (sodium-ion); #261 branches.
- 10.12: (flint and akin, light and heat triggers, power, measuring, converting, reuse); ("like a sparkplug and igniter").
- Checks: ALL OK. Claim md5s v9/v10/v11 match; PPA-16 SHAs unchanged; no unsafe names; FIG. 1–40 referenced; abstract 150 words; Lean SparkOwnPower 9 theorems clean.
- 10.13 batteries: ("Include every type of batteries... "); levers from #262/#263, #72, #13, #52, #61–63, #22, #26, core A, sweep items 2–4, 7. Checks after the rebuild: ALL OK; FIG. 1–41; 74 claims; Lean (11 theorems) clean.
- 10.14 latches: ("latches or levers... flap or touch... less parts... move themselves... with the flint") and ("different mat combos... lined with useful things of mine... polarization n reverse n diodes"). Ties: #9, #22, #61–63, sweep item 4. Checks after the rebuild: ALL OK; FIG. 1–43; 84 claims; Latch.lean 14 theorems clean.
- 10.15 zones: (vacuums of both types, multi-point suction, ionized air, bursts and sustained travel, control layer with Lean calculators, reuse of excess). Ties: #264/#265, #267, #269, #270, #268, converter Z, media B (sealed). Checks after the rebuild: ALL OK; FIG. 1–45; 94 claims; Vacuum.lean 18 theorems clean.
- 10.16 foams: ("Foaming... clear or not or combos... foaming hand soap concepts... principles n make ups n mats"). Checks after the rebuild: ALL OK; FIG. 1–46; 102 claims; Vacuum.lean 20 theorems clean.
- 10.17: (vortexes and tornados; pockets half sphere, empty/filled/sealed/solid, near racks, batteries), (fee OK if over), (secrets, space, rockets, heat shields, nuclear — sealed). Checks after the rebuild: ALL OK; FIG. 1–48; 114 claims; Vortex.lean 24 theorems clean; drawings black and white only.
- 10.18:. Sources: sweep items 1, 2, 3, 4, 7 and 10;; –; core A. Checks after the rebuild: ALL OK; FIG. 1–50; 124 claims; MatAcc.lean 27 theorems clean.
- 10.19: (bait method in the control layer against known and unknown attacks; baits placed all over; expose true nature faster). Ties: #42, #54, #65, #73, #128, #131, #132, #134, #137, core A, #61–63. Checks after the rebuild: ALL OK; FIG. 1–52; 132 claims; Bait.lean 30 theorems clean; no internal names.
- 10.20: (door and window pressure, hot and cool flow, pushes, pulls, sinks and rises). Ties: #270, #271, #272, #273. Checks after the rebuild: ALL OK; FIG. 1–53; 138 claims; Bait.lean 32 theorems clean.
- 10.21: (noses, hairs, filters, conduits, measuring, many places and materials, control layer for CUDA and safety). Ties: #12, #132, #270–#276. Checks: ALL OK; FIG. 1–54; 144 claims; 102 sheets; Lean 33 theorems clean; upload contains no Syldrun, nuclear or CUDA.
- 10.22: / (waves that pass through, store/convert/carry energy, key locations, outside data-centre or reactor feeds (reactor sealed), short gaps around chambers). Ties: #267, #268, #12 converter Z, #276/#277. Claim 147 reference fixed to be self-contained. Checks: ALL OK; FIG. 1–55; 150 claims; 104 sheets; Lean 35 clean; upload has no Syldrun, nuclear, reactor or CUDA.
- 10.23: (bigger or smaller, as one or as many, folded back in the correct places, sizes and shapes) and (in order, nothing missed). Ties: #267–#278. Order kept: content, sims, Lean 37, priors, checks, FIG. 56, claims 151–155.
- Completeness check against the log, –: own power 10.x / claims 51+; spark 61+; batteries 69+; latches and diodes 75+; vacuum and ionized air 85+; foams 95+; pockets and space 103+; vortex 108+; materials and accelerator 115/120+; bait 125+; ventilation 133+; nose and control-layer roll-up 139–144; wave power 145+; unified cell 151+. All present. and were not relayed.
- Final checks: ALL OK; FIG. 1–56; 155 claims; 107 sheets; abstract 150 words; v9/v10/v11 MD5s OK; PPA-16 unchanged; upload has no Syldrun, nuclear, reactor or CUDA.
- 10.24: (forced compression, ionizing, electrons/neutrons/positrons, polarity normal and reversed, all things). Order kept: content, sims (K1–K9), Lean 39 clean, priors, checks, FIG. 57, claims 156–160. Final: ALL OK; FIG. 1–57; 160 claims; 109 sheets; upload has no Syldrun, nuclear, reactor, CUDA, positron or neutron.
- 10.25: (breathable materials, like skin sweats). Sims S1–S7; Lean 40.
- 10.26: (apply everything to making methods, manufacturing and secrets) and ("combine not claims"). Combined content only, no claims; Lean 41. Final checks: ALL OK; FIG. 1–59; 165 claims; 113 sheets; abstract 150; v9/v10/v11 MD5s OK; PPA-16 unchanged; upload has no Syldrun, nuclear, reactor, CUDA, positron or neutron.
-: secret making combined with everything (sealed, named only). Full-log completeness check: 09-new-ideas/bait-step4-/FULL-LOG-COMPLETENESS-.md. Gap #0971 is closed in 10.21; is carried in 10.26. Checks: ALL OK; 113 sheets; 165 claims; upload clean.
- leak scan: private-notes/LEAK-SCAN-.md, no leaks.
- 10.27: (waves for messages, communications, wireless, telecom, building-to-outside links, hotspots, calls, satellites; spare energy reused). Order kept: combine, sims C1–C7, Lean 43 clean, priors, checks, FIG. 60, claims 166–170. Checks: ALL OK; FIG. 1–60; 170 claims; 115 sheets; abstract 150; upload leak scan 0.
- 10.28: (eyes of all kinds, in sensing and making). Order kept: combine, sims E1–E8, Lean 44 clean, priors, checks, FIG. 61, claims 171–175. Checks: ALL OK; FIG. 1–61; 175 claims; 117 sheets; abstract 150; upload leak scan 0.
