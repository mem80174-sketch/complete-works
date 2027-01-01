# Computing Family Gap Audit (December 31, 2026)

Total computing-family inventions inventoried from REGISTER.csv, dossiers 001 to 059 and related entries, filing 60.txt, and WORDS-COMPLETE.jsonl through: **69 items**.
- Tested in tests/t13-computing-stack/: **12 items**
- Missed by tests/t13-computing-stack/: **57 items** (of which **5 items** had zero test in any earlier computing run, and **52 items** were only in standalone earlier folders or older versions, never together in the whole rack).

| Code | Invention Name | Messages | Latest Msg | In t13? | Earlier Tests | Gap Status |
|---|---|---:|---|---|---|---|
| 001 | HoldGate and TwinPath (#7 to #10) | 1065 | | no | t02-review-a | MISSED by t13; earlier test used OLDER version (pre-Dec 27 fixes) |
| 002 | Cone intake (#438) | 46 | | no | t01-review;t02-review-a;t08a-review | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 003 | Multi-lane signal paths inside a computing package | 38 | | no | t01-review;t02-review-a;t02-review-c;t04-combos;t08a-review;t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 004 | Rack-edge storage (#439) | 17 | | no | t02-review-b;t04;t04-combos;t08a-review | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 005 | Material regions and rack frame (#440) | 51 | | no | t02-review-b;t08a-review | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 006 | Control layer (#441) | 27 | | no | t01-review;t02-review-c;t08a-review;t09;t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 007 | Flood, empty and seal enclosures (#146) | 67 | | no | t02-review-c;t04-combos;t08a-review;t09 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 008 | Color-coded optical processor core (#268 to #285) | 565 | | yes | t02-review-a;t04-combos;t08a-review;t12 | tested in t13 (verify completeness) |
| 009 | H-tree superlink (#286 to #293) | 243 | | no | t01-review;t02-review-c;t08a-review | MISSED by t13; earlier test used OLDER version (pre-Dec 27 fixes) |
| 010 | Super cable and Superunit (#264, #265) | 126 | | no | t02-review-a;t02-review-b;t04-combos;t08a-review | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 011 | Crystal unit (#399, with #380 and #381) | 153 | | yes | t01-review;t02-review-c;t04;t04-combos;t08a-review;t09;t12 | tested in t13 (verify completeness) |
| 012 | Plug-in memory stick (#378, #448) | 26 | | yes | t01-review;t02-review-c;t04 | tested in t13 (verify completeness) |
| 013 | Liquid cooling fin block (#400) | 40 | | no | t01-review;t02-review-c;t04-combos;t08a-review;t09 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 014 | Gel computing (the Hyperid all-in-one) | 69 | | yes | t01-review;t02-review-c;t08a-review;t12 | tested in t13 (verify completeness) |
| 015 | HyperID standalone | 66 | | yes | t02-review-a;t02-review-c;t08a-review | tested in t13 (verify completeness) |
| 016 | GEM, gel energy matter | 66 | | no | t02-review-a;t02-review-b;t04;t04-combos;t08a-review | MISSED by t13; earlier test used OLDER version (pre-Dec 27 fixes) |
| 017 | Crystal hyperlink | 46 | | no | t02-review-c;t08a-review | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 018 | LightGate | 48 | | no | t04-combos;t08a-review;t09 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 019 | Air-gap computer (#450) | 26 | | no | t01-review;t08a-review;t09 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 020 | Chaos cooling paths (#410 to #437, 28 placements) | 49 | | no | t01-review;t02-review-a;t02-review-c;t08a-review | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 021 | Heat-activated split cells (#379) | 53 | | no | t01-review;t02-review-b;t02-review-c;t08a-review | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 022 | Self-refilling lanes (#386) | 57 | | no | t01-review;t02-review-a;t08a-review;t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 023 | Tiny BA seed (#49) | 21 | | no | t08a-review | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 024 | Four-mode computing and shared memory pool | 8 | | yes | t02-review-a;t02-review-c;t08a-review;t12 | tested in t13 (verify completeness) |
| 025 | Tamper-protected potted cores | 8 | | yes | t02-review-c;t04-combos;t08a-review | tested in t13 (verify completeness) |
| 026 | AI vision (#385) | 82 | | no | t02-review-b;t08a-review;t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 027 | Zero-drift HoldGate tensor engine (the gpu Cuda software tpu hybrid) | 155 | | no | t01-review;t08a-review;t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 028 | Overflow lane (shoulder lanes used only in jams) | 28 | card@34467 | no | t02-review-a;t04-combos;t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 029 | Sandwiched lanes and Collatz folding | 62 | card@34467 | no | t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 030 | 3D conical X-hub | 36 | card@34467 | no | t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 031 | Sub-level rounding underlanes | 16 | card@34467 | no | t02-review-c;t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 032 | Tiny negative-exponent scaling and power jumps | 33 | | no | t04-combos;t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 033 | Roots, veins and Flashpoints | 191 | card@34467 | no | t04-combos;t09;t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 034 | Three-tier interconnect | 27 | card@34467 | no | t01-review;t04;t04-combos;t08a-review;t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 035 | 4 K quantum computer | 185 | | no | t08a-review | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 036 | Open-middle trapped-ion quantum computer | 137 | | no | none | MISSED by t13 AND untested in earlier computing runs |
| 037 | Pure 3D all-photonic quantum computer | 131 | | no | none | MISSED by t13 AND untested in earlier computing runs |
| 038 | Trapped-ion and qubit devices (#341, #36) | 534 | | no | t01-review | MISSED by t13; earlier test used OLDER version (pre-Dec 27 fixes) |
| 039 | Hex game console | 423 | | no | t08a-review | MISSED by t13; earlier test used OLDER version (pre-Dec 27 fixes) |
| 040 | All-in-one display | 143 | | no | t08a-review;t09 | MISSED by t13; earlier test used OLDER version (pre-Dec 27 fixes) |
| 041 | Floating console | 20 | card@34467 | no | t09 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 042 | Levitation core | 3 | | no | t04 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 043 | Probe stack and golden-ratio timing | 90 | | no | t08a-review | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 044 | Two-note trumpet (#449) | 10 | | no | t08a-review | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 045 | Prism-face spacer | 6 | | no | t09 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 046 | Syldrun containment and Switchoff (#42, #65, #255) | 637 | card@34467 | yes | none | tested in t13 (verify completeness) |
| 047 | Cuda replacement | 578 | | yes | none | tested in t13 (verify completeness) |
| 048 | Hybrid GPU runtime | 420 | | yes | none | tested in t13 (verify completeness) |
| 049 | Security hooks and multi-CUDA fallback (SSC and NCC) | 60 | | yes | t04-combos;t08a-review;t12 | tested in t13 (verify completeness) |
| 050 | Crystal wrap and hardware path-cut | 16 | card@34467 | yes | t04-combos;t12 | tested in t13 (verify completeness) |
| 051 | Temp-cloud undo | 38 | card@34467 | no | t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 052 | Four-way sensing | 24 | | no | t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 053 | Sealed backup containers and color control | 20 | card@34467 | no | t02-review-c;t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 054 | Vault bridge | 10 | | no | none | MISSED by t13 AND untested in earlier computing runs |
| 055 | Security hardware | 13 | | no | t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 056 | Learning security observer (#302) | 29 | | no | t02-review-c | MISSED by t13; earlier test used OLDER version (pre-Dec 27 fixes) |
| 057 | Keyed sensor admission | 2 | | no | t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 058 | Common control firmware and safety module | 16 | | no | t02-review-c | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 059 | Sealed Syldrun security layers (#327 and the private Syldrun options) | 363 | | no | t02-review-c;t08a-review;t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 076 | Dataplex | 238 | | no | none | MISSED by t13 AND untested in earlier computing runs |
| 077 | Salt cooling (#384) | 33 | card@33263 | no | t01-review;t09 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 128 | Interactive holo | 57 | | no | t01-review;t02-review-c;t09;t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 129 | Elder Freedom | 8 | card@33265 | no | t02-review-b;t02-review-c;t09 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 130 | Robot medical scans | 12 | card@33264 | no | t02-review-c;t04-combos | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 131 | Anatomy sensing (#387 to #389) | 30 | | no | t02-review-a | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 135 | Synthetic brain (#335) | 2 | | no | t02-review-c;t04-combos | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 142 | Device add-on catalog (#6 to #267 features, #444, #446) | 1204 | | no | none | MISSED by t13 AND untested in earlier computing runs |
| 163 | Crystal-growth process ideas | 0 |  | no | t08a-review | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
| 175 | Hyperid making method | 19 | | no | t09;t12 | MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack) |
