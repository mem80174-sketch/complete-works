# COVERAGE AUDIT (the words record -> model knob or sim)

Messages read: 1279 (Part A of WORDS-MASTER.txt). Keyword triage; one message can match several classes.

| Idea class | Messages | Status | Where covered | First message ids |
|---|---|---|---|---|
| shapes | 22 | VSMS | SHP-1..6 | #0045, #0316, #0469, #0473, #0654, #0655 |
| optical-lanes | 25 | AI-combine | mem/omtune/m knobs; families photon2, link2 | #0306, #0311, #0314, #0316, #0329, #0415 |
| hbm-memory | 16 | AI-combine | mem tiers | #0306, #0311, #0327, #0328, #0392, #0415 |
| base-ceramic | 9 | AI-combine | base knob | #0314, #0327, #0394, #0476, #0480, #0487 |
| tower-heat-spread | 12 | AI-combine | tower variants W1-W3, M6 | #0337, #0394, #0396, #0467, #0469, #0474 |
| coolant-fluids | 26 | group2 | M1-coolant | #0062, #0297, #0308, #0329, #0345, #0387 |
| heat-store-battery | 4 | group2 | M2-heatstore, PPA-1 | #0275, #0276, #0715, #0740 |
| insulation-cover | 23 | group2 | M3-cover | #0122, #0297, #0469, #0472, #0476, #0519 |
| radiator-surface | 10 | group2 | M4-surface, PPA-5 | #0080, #0674, #0715, #0732, #0803, #0933 |
| structure-hull | 30 | group2 | M5, PPA-2, PPA-3 | #0025, #0042, #0045, #0082, #0157, #0207 |
| superconductor | 2 | group2 | M7 | #1127, #1203 |
| freezer-chiller | 1 | AI-combine | fz knob | #1164 |
| paste-newmedia | 14 | AI-combine | tim knob (TS-M01, TS-M08, hispaste) | #0214, #0470, #0539, #0679, #0715, #0732 |
| quantum | 16 | family | qp/ql/qubit knobs, quantum families | #0852, #0858, #0859, #0882, #0885, #0906 |
| brains-core | 49 | AI-combine | brains / core knobs | #0060, #0134, #0302, #0352, #0467, #0476 |
| lock-keys | 88 | lock | lock stack | #0017, #0023, #0025, #0045, #0054, #0061 |
| games-boards | 44 | lock | game-board layer | #0016, #0061, #0087, #0089, #0163, #0187 |
| vacuum | 1 | VSMS | VAC-1..3 | #0673 |
| sound-vibration | 12 | VSMS | SND-1..4 | #0002, #0157, #0208, #0476, #0517, #0671 |
| magnets | 8 | VSMS | MAG-1..4 | #0734, #0735, #0737, #0738, #0742, #0958 |
| gravity | 2 | VSMS | MAG-5 | #0808, #1182 |
| gunpowder-explosions | 3 | VSMS | MAG-4 (energy numbers only, safety flagged) | #0732, #0733, #0738 |
| superfluids-ionization | 4 | earlier-screen | exotic.py screen; no combine knob | #0803, #0924, #0925, #0926 |
| reverse-loop-pump | 10 | earlier-screen | solved-by-test items; no combine knob | #0733, #0738, #0739, #0741, #0742, #0808 |
| animal-natural | 4 | group2 | material library (M1-M7 libraries) | #0470, #0735, #0898, #0911 |
| place-climate | 9 | AI-combine | worst/mid/best cases and place families | #0062, #0673, #0675, #0678, #0715, #0810 |
| original-six | 24 | group2 | PPA-1..6 | #0005, #0015, #0023, #0025, #0036, #0040 |
| nuclear | 10 | nuclear | separate secure files | #0441, #0449, #0476, #0510, #0759, #0760 |
| software-syldrun | 65 | software | Syldrun lane A | #0001, #0004, #0005, #0013, #0014, #0015 |
| tiers-selling | 96 | no-sim | tier lists (not a physics sim) | #0061, #0063, #0085, #0108, #0120, #0155 |
| legal-admin | 196 | no-sim | legal / admin | #0025, #0032, #0080, #0085, #0087, #0107 |
| bible-apps | 30 | no-sim | apps | #0001, #0002, #0003, #0013, #0027, #0029 |
| organic-molecule-shapes | 3 | no-model | SHP-6 covers only the golden-angle spiral; nautilus (log spiral), molecule and periodic-table layouts not simulated | #0808, #0926, #1015 |
| pulsing | 3 | earlier-screen | improve list / diagnostics only; no duty-cycle knob in the combine | #0415, #0417, #0420 |
| chip-arithmetic-splits | 11 | no-model | software ideas (chip splits, divide by 0, flip bits): no sim | #0098, #0318, #0474, #0715, #0858, #0917 |
| eyeglass-test | 1 | no-model | the 'eye glass test thing' (#0955 asks if it was included): not found in any model | #0955 |
| dmz-mesh-software | 8 | software | software lane (10-software-code: dmz, mesh) | #0893, #0969, #0993, #1025, #1026, #1032 |
| vehicles-places | 9 | group2 | PPA place families and workload set | #0023, #0045, #0051, #0085, #0154, #0770 |
| stronger-lighter | 1 | group2 | M5 / PPA-2 material search | #0095 |
| method-instructions | 296 | no-sim | method instructions (handled by the combine / tier loops / legal rules) | #0001, #0002, #0005, #0015, #0022, #0034 |
| restamp-software | 1 | software | swstack (restamp fixtures) | #0990 |
| supply-chain-variants | 7 | no-sim | market/supply research (MARKET-SUPPLY); country variants are not a physics knob | #0081, #0562, #0600, #0692, #0697, #0715 |
| missed-common-materials | 2 | group2 | material libraries (M1-M7 and PPA lists) | #0897, #0899 |
| gen-tiers | 3 | AI-combine | Gen-1 / Gen-2 tiers | #0465, #0749, #0921 |
| derating-handicap | 1 | earlier-screen | DERATING-2026-11-18.md; tier-cap rechecks (final_audit) | #0913 |

## Gaps: classes without a model in the combine or items (status VSMS or earlier-screen)

| Class | Messages | Status | Where | Message ids |
|---|---|---|---|---|
| shapes | 22 | VSMS | SHP-1..6 | #0045, #0316, #0469, #0473, #0654, #0655, #0691, #0700, #0782, #0803, #0807, #0808, #0883, #0892, #0910, #0911, #0918, #0974, #0983, #1018, #1024, #1039 |
| vacuum | 1 | VSMS | VAC-1..3 | #0673 |
| sound-vibration | 12 | VSMS | SND-1..4 | #0002, #0157, #0208, #0476, #0517, #0671, #0732, #0738, #0807, #0970, #0972, #1182 |
| magnets | 8 | VSMS | MAG-1..4 | #0734, #0735, #0737, #0738, #0742, #0958, #0974, #1182 |
| gravity | 2 | VSMS | MAG-5 | #0808, #1182 |
| gunpowder-explosions | 3 | VSMS | MAG-4 (energy numbers only, safety flagged) | #0732, #0733, #0738 |
| superfluids-ionization | 4 | earlier-screen | exotic.py screen; no combine knob | #0803, #0924, #0925, #0926 |
| reverse-loop-pump | 10 | earlier-screen | solved-by-test items; no combine knob | #0733, #0738, #0739, #0741, #0742, #0808, #0810, #0867, #0892, #0973 |
| organic-molecule-shapes | 3 | no-model | SHP-6 covers only the golden-angle spiral; nautilus (log spiral), molecule and periodic-table layouts not simulated | #0808, #0926, #1015 |
| pulsing | 3 | earlier-screen | improve list / diagnostics only; no duty-cycle knob in the combine | #0415, #0417, #0420 |
| chip-arithmetic-splits | 11 | no-model | software ideas (chip splits, divide by 0, flip bits): no sim | #0098, #0318, #0474, #0715, #0858, #0917, #0933, #1051, #1059, #1073, #1106 |
| eyeglass-test | 1 | no-model | the 'eye glass test thing' (#0955 asks if it was included): not found in any model | #0955 |
| derating-handicap | 1 | earlier-screen | DERATING-2026-11-18.md; tier-cap rechecks (final_audit) | #0913 |

## Idea-like messages that matched no class (49): please review

| Message | Text (first 160 chars) |
|---|---|
| #0035 |  |
| #0043 |  |
| #0046 |  |
| #0077 | ? |
| #0083 | Love you, make us and Elon proud 🤗💛 |
| #0086 | . |
| #0135 |  |
| #0153 |  |
| #0198 | ? |
| #0268 | Do we have enough to invent more |
| #0330 | ? |
| #0349 |  |
| #0377 | ? |
| #0383 |  |
| #0384 |  |
| #0403 | Yes please make.it correct |
| #0471 |  possibl |
| #0497 |  🙏 😀 |
| #0537 |  |
| #0601 |  🙏 |
| #0615 |  🙏 |
| #0625 | ? |
| #0632 |  |
| #0694 |  |
| #0696 |  |
| #0701 |  |
| #0707 |  😊 |
| #0711 | . |
| #0824 | Perfect, yes use your judgment 😊 |
| #0849 |  🙂 |
| #0854 | . |
| #0868 |  💛 |
| #0879 | . |
| #0881 |  🙏 |
| #0888 |  |
| #0907 |  clau |
| #0980 |  |
| #0999 |  |
| #1041 |  |
| #1091 |  |
| #1128 |  marke |
| #1129 | You mentioned questions, what could there be? |
| #1149 |  |
| #1186 | ? |
| #1210 | . |
| #1230 | ? |
| #1234 | ? |
| #1241 | ? |
| #1278 | ??? |
