# COVERAGE AUDIT (the words record -> model knob or sim) re-run 9:3x PM PT Nov 19 2026 for on the FULL master

Parsed: Part A 1279, Part B 521, appended t-messages 41 (ids, W2 card answer,). The earlier audit read Part A only; this one reads all three.

| Idea class | A | B | C | Status | Where covered |
|---|---|---|---|---|---|
| shapes | 22 | 19 | 1 | VSMS | SHP-1..6 |
| optical-lanes | 25 | 142 | 0 | AI-combine | mem/omtune/m knobs; families photon2, link2 |
| hbm-memory | 16 | 12 | 0 | AI-combine | mem tiers |
| base-ceramic | 9 | 9 | 0 | AI-combine | base knob |
| tower-heat-spread | 12 | 8 | 0 | AI-combine | tower variants W1-W3, M6 |
| coolant-fluids | 26 | 23 | 0 | group2 | M1-coolant |
| heat-store-battery | 4 | 2 | 0 | group2 | M2-heatstore, PPA-1 |
| insulation-cover | 23 | 15 | 1 | group2 | M3-cover |
| radiator-surface | 10 | 7 | 0 | group2 | M4-surface, PPA-5 |
| structure-hull | 30 | 15 | 2 | group2 | M5, PPA-2, PPA-3 |
| superconductor | 2 | 3 | 0 | group2 | M7 |
| freezer-chiller | 1 | 1 | 0 | AI-combine | fz knob |
| paste-newmedia | 14 | 11 | 0 | AI-combine | tim knob (TS-M01, TS-M08, hispaste) |
| quantum | 16 | 23 | 0 | family | qp/ql/qubit knobs, quantum families |
| brains-core | 49 | 52 | 4 | AI-combine | brains / core knobs |
| lock-keys | 88 | 46 | 2 | lock | lock stack |
| games-boards | 44 | 22 | 3 | lock | game-board layer |
| vacuum | 1 | 1 | 0 | VSMS | VAC-1..3 |
| sound-vibration | 12 | 8 | 0 | VSMS | SND-1..4 |
| magnets | 8 | 7 | 0 | VSMS | MAG-1..4 |
| gravity | 2 | 2 | 0 | VSMS | MAG-5 |
| gunpowder-explosions | 3 | 3 | 0 | VSMS | MAG-4 (energy numbers only, safety flagged) |
| superfluids-ionization | 4 | 4 | 0 | earlier-screen | exotic.py screen; no combine knob |
| reverse-loop-pump | 10 | 11 | 1 | earlier-screen | solved-by-test items; no combine knob |
| animal-natural | 4 | 4 | 0 | group2 | material library (M1-M7 libraries) |
| place-climate | 9 | 7 | 0 | AI-combine | worst/mid/best cases and place families |
| original-six | 24 | 5 | 0 | group2 | PPA-1..6 |
| nuclear | 10 | 8 | 0 | nuclear | separate secure files |
| software-syldrun | 65 | 41 | 3 | software | Syldrun lane A |
| tiers-selling | 96 | 62 | 0 | no-sim | tier lists (not a physics sim) |
| legal-admin | 196 | 103 | 4 | no-sim | legal / admin |
| bible-apps | 30 | 5 | 1 | no-sim | apps |
| organic-molecule-shapes | 3 | 3 | 0 | V2 | NAT-1..3 (nautilus channel, heat-powered circulation, molecule / periodic-table layouts) |
| pulsing | 3 | 1 | 0 | V2 | PUL-1 (pluggable path DP/DHP), PUL-2 (chip burst model) |
| chip-arithmetic-splits | 11 | 9 | 0 | software | swstack (overflow.py, rounding.py, memory.py; tests) + V2 CHIP-1..3 exerciser |
| eyeglass-test | 2 | 1 | 0 | V2 | EYE-1 (phoropter search, pluggable) and EYE-2 (lens stack) |
| dmz-mesh-software | 8 | 9 | 0 | software | software lane (10-software-code: dmz, mesh) |
| vehicles-places | 9 | 6 | 0 | group2 | PPA place families and workload set |
| stronger-lighter | 1 | 0 | 0 | group2 | M5 / PPA-2 material search |
| method-instructions | 296 | 169 | 8 | no-sim | method instructions (handled by the combine / tier loops / legal rules) |
| restamp-software | 1 | 1 | 0 | software | swstack (restamp fixtures) |
| supply-chain-variants | 7 | 2 | 0 | no-sim | market/supply research (MARKET-SUPPLY); country variants are not a physics knob |
| missed-common-materials | 2 | 2 | 0 | group2 | material libraries (M1-M7 and PPA lists) |
| gen-tiers | 3 | 2 | 0 | AI-combine | Gen-1 / Gen-2 tiers |
| derating-handicap | 1 | 1 | 0 | earlier-screen | DERATING-2026-11-18.md; tier-cap rechecks (final_audit) |

## Classes without a full model (gaps by status VSMS / earlier-screen)

| Class | Messages | Status | Where |
|---|---|---|---|
| shapes | 42 | VSMS | SHP-1..6 |
| vacuum | 2 | VSMS | VAC-1..3 |
| sound-vibration | 20 | VSMS | SND-1..4 |
| magnets | 15 | VSMS | MAG-1..4 |
| gravity | 4 | VSMS | MAG-5 |
| gunpowder-explosions | 6 | VSMS | MAG-4 (energy numbers only, safety flagged) |
| superfluids-ionization | 8 | earlier-screen | exotic.py screen; no combine knob |
| reverse-loop-pump | 22 | earlier-screen | solved-by-test items; no combine knob |
| organic-molecule-shapes | 6 | V2 | NAT-1..3 (nautilus channel, heat-powered circulation, molecule / periodic-table layouts) |
| pulsing | 4 | V2 | PUL-1 (pluggable path DP/DHP), PUL-2 (chip burst model) |
| eyeglass-test | 3 | V2 | EYE-1 (phoropter search, pluggable) and EYE-2 (lens stack) |
| derating-handicap | 2 | earlier-screen | DERATING-2026-11-18.md; tier-cap rechecks (final_audit) |

## Idea-like messages that matched no class (73)

| Src | Id | Text |
|---|---|---|
| A | 0035 |  |
| A | 0043 |  |
| A | 0046 |  |
| A | 0077 | ? |
| A | 0083 | Love you, make us and Elon proud 🤗💛 |
| A | 0086 | . |
| A | 0135 |  |
| A | 0153 |  |
| A | 0198 | ? |
| A | 0268 | Do we have enough to invent more |
| A | 0330 | ? |
| A | 0349 |  |
| A | 0377 | ? |
| A | 0383 |  |
| A | 0384 |  |
| A | 0403 | Yes please make.it correct |
| A | 0471 |  possibl |
| A | 0497 |  🙏 😀 |
| A | 0537 |  |
| A | 0601 |  🙏 |
| A | 0615 |  🙏 |
| A | 0625 | ? |
| A | 0632 |  |
| A | 0694 |  |
| A | 0696 |  |
| A | 0701 |  |
| A | 0707 |  😊 |
| A | 0711 | . |
| A | 0824 | Perfect, yes use your judgment 😊 |
| A | 0849 |  🙂 |
| A | 0854 | . |
| A | 0868 |  💛 |
| A | 0879 | . |
| A | 0881 |  🙏 |
| A | 0888 |  |
| A | 0907 |  clau |
| A | 0980 |  |
| A | 0999 |  |
| A | 1041 |  |
| A | 1091 |  |
| A | 1128 |  marke |
| A | 1129 | You mentioned questions, what could there be? |
| A | 1149 |  |
| A | 1186 | ? |
| A | 1210 | . |
| A | 1230 | ? |
| A | 1234 | ? |
| A | 1241 | ? |
| A | 1278 | ??? |
| B | 0001 |     <search-snippet:2147e498aec0; search |
| B | 0013 | .    <search-snip |
| B | 0036 | Is that a good idea?    <search-snippet:2147e498aec0; search-snippet:9869b227c86b; search-snippet:project-WORDS; search-snippet:a32310a34733; search-snippet:a4b4 |
| B | 0037 | ?    <search-snippet:2147e498aec0; search-snippet:9869b227c86b; search-snippet:project-WORDS; search-snippet:a32310a3 |
| B | 0066 |     <tid-quote in files (NAMING-CHECK. |
| B | 0072 | [card@1609]    <memory journal> |
| B | 0144 | .    <search-snippet: |
| B | 0249 |     <tid-quote in files (134ad88440e63252993203a749b0956483caf5de7dbbaea21494c071f7e14f40.txt,7b82bdd185960cf633a9787623d9 |
| B | 0264 | Also try multi 🔑    <memory journal; tid-quote in files (05d461a3c174992942b4112e161c509e473e82f0d2a285579162b5e9d9ebfb7b.txt,73df737bc85f70fab5f52b52132af648aa |
| B | 0343 |     <tid-quote in files (05d461a3c174992942b4112e161c509e473e82f0d2a285579162b5e9d9ebfb7b.txt,SEALE |
| B | 0386 | AI use (the words,  + ; CONFIRMED): the invention, as already described, applies to AI/SI training and inference workloads [the light-man |
| B | 0390 | ?    <memory journal; tid-quote in files (ppa_race.py)> |
| B | 0398 | ?    <tid-quote in files (539e9d33ac4e90b46293b8206d994f2173a5d29f0444765f6b8233ec0572526d.txt, |
| B | 0400 | Yea just an idea    <tid-quote in files (539e9d33ac4e90b46293b8206d994f2173a5d29f0444765f6b8233ec0572526d.txt,7db739cfde471cc63bfa31387ba06415b7200cc7dedb1e61c0 |
| B | 0404 | ?    <tid-quote in files (539e9d33ac4e90b46293b8206d994f2173a5d29f0444765f6b8233ec0572526d.txt,7db739 |
| B | 0498 | ?    <tid-quote in files (539e9d33ac4e90b46293b8206d994f2173a5d29f0444765f6b8233ec |
| B | 0503 |  possibl |
| B | 0505 | ?    <transcript:e398c9ea947921e44a1b1372308b4ea78c51b |
| C | | To any run to anything lol |
| C | | |
| C | | ? |
| C | | |
| C |  |   |
| C | | Include random number generators |
