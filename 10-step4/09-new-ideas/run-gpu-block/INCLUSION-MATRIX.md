CONFIDENTIAL. the project, sole inventor. Private. Not filed, not sent. Generated.

# INCLUSION-MATRIX 

| Idea | Verbatim words | Earliest id/date | Where included | Sims/tests | Status | PUBLIC flag | Wording fixes |
|---|---|---|---|---|---|---|---|
| Own whole GPU | "?" | Nov 27 2026 | Sec 2-3 (C/M/P block) | gpu_block_design_; tests peak formula, C<M<P | done (model) | concept PUBLIC-class; the combination | |
| GPU-v5 partial as lower tier |  | | Sec 2 build chain step 0 (PK0) | package_compare PK0 (reuses gpu_own_processor_) | done | the | |
| Package vs 3D vs hybrids | "?" | | Sec 1 | package_compare PK0-PK9 | done | hybrid PUBLIC (MI300/MI355); the combination | |
| All tiers, combos, hybrids |  | Nov 27 | T1-T4 x C/M/P | block_design | done | - | |
| Single unit on rack |  | Nov 27 | CPU core chiplet in package; superunit | c2c reuse | done | MI300A PUBLIC | |
| Super unit / fewer parts |  | Nov 27 | PK2/PK5/PK6 | gpu_superunit_ reuse | done | | |
| Cube / Rubik / folding block | "try you know that movie cube? … rubix cubes. And or the folding blocks." | Nov 27 | floorplan: fold 2/4 layers, cube, hypercube optical links, logical Rubik remap | gpu_block_shapes_ reuse | done | known forms; combination-only | |
| Capsule / hollow-filled / cooling channels | "cooling channels and the reuse things … hollow body maybe filled" | Nov 27 | PK7 P alternate; two-face cooling M/P | gpu_capsule_ reuse | done | ANTICIPATED form | |
| Memory towers vs HBM vs hybrid |  | Nov 27 | C HBM+towers, M hybrid, P towers main | gpu_memory_compare_ reuse | done | | |
| Short routes elec/optical/waves/radio, not microwaves | "4. Compare both and add waves, radio … not microwaves" | | interconnect | gpu_short_route_ reuse | done | | |
| Own number format + catch-net | "Love my own" / "packing more number into a single space" | / | unit formats | gpu_number_format_ reuse | done | block scale PUBLIC (MX) | |
| Graphics + compute both |  | | graphics SKU + compute-first SKU | sizing open (graphics sim) | open item 4 | | |
| Syldrun in everything |  | | HSYLCTL1 control per block | standing knob | done | name out of claims | |
| Secrets assumed (not measured) | "10, you always choose the secrets part" | | sealed files | - | done | | |
| Stacking | "Stacking is more throughput faster more efficient." | Nov 29 | M/P stacks | gpu_3d_shrink_ reuse | done (heat-capped) | | |
| Shrink cores / denser |  | Nov 27 | P layers; thinned logic (PICK268) | gpu_3d_shrink_ | done | | |
| Towers around/on top of GPU | "?" | #0467 Nov 16 | memory placement | tower_stack_ reuse | done | | |
| Section if one whole is not good | "." | Nov 21 | chiplets not monolithic (PK8 fail) | unified_die_yield | done | | |
| Chip to chip one whole thing |  | Dec 1 | c2c reuse | unified_package_latency_W1 | done | | |
| Altermagnet (CrSb) on all | "knowing that magnetism thing now" | Dec 1 | P idle-hold layer | am_nonvolatile_idle_ | done | PUBLIC material | |

Wording fixes: none needed. The earlier wording "partly designed" (RESULTS) is now superseded by this block design; see the ERRATA appended to RESULTS-.md.

## Addendum – 
| Idea | Verbatim words | Earliest id/date | Where included | Sims/tests | Status | PUBLIC flag | Wording fixes |
|---|---|---|---|---|---|---|---|
| Reverse prism in clear mat, less heat, IDs, refocus |  | Nov 22 (reverse prism); Nov 21 (prism pair); | CRYSTAL §(a) | crystal_optics_; tests copper-beats-optics in stack, tuning share <15 %, boost cost | done | WDM / prism / echelle demux PUBLIC | none |
| Crystal single unit, hex / capsule / hex-capsule, louvered / wavy / flat, prism both, pin diodes, dimples / pimples, HBM GPU CPU converters rack pads, base or wrap | " …" |; Nov 27 (single unit); Nov 21 (hex) | CRYSTAL §(b), Part 2 specs | crystal_shapes, crystal_surfaces, crystal_single_unit, shapes_ | done | parts PUBLIC; combination the | none |
| Rack feet/pads + other rack piece | "?" | / Nov 29 (K1/K2, PN-8A) | spec items 16–17 | single_unit (mechanical, needs bench) | done | — | "other rack piece" read as K2 wrap of pieces and whole; flag if intended the #265 rack board |
| Single unit, all combined |  / "this is the max gpu still … We might just have it already now" | / Dec 1 | Part 2 final answer | single_unit yield / current tests | done | — | none |
| Shapes, hollow or solid, grooved, rifled, louvered, wavy |  | Dec 1; hollow hex; rifled screw; fins | Part 2 shape study | shapes_ (6 tests) + registered fin_hybrids_ | done | textures PUBLIC; the PPA-17 dimples | none |
| Tubes / channels / tunnels | "Even tubes or channels or tunnels." | Dec 1; tubes Nov 21 | Part 2 ducts | watercube_ ducts | done | Shah & London PUBLIC | none |
| Gelled water cube / non-stick water, standalone or in parts | " …" | Dec 1; Nov 21 (gel encase); Nov 22 (non-stick fluids) | Part 2 water cube | watercube_ (5 tests) | done | hydrogel cooling and SH slip PUBLIC | none |
| Prism spacer for light interference |  | Nov 30 | spec item 11 | needs_sim (no figure) | kept | — | none |
| Color coding for identification |  | Nov 29 | §(a) IDs | crystal_optics ident | done | — | none |
| Full super combine | "Yea go full run super combine everything" | Dec 1 | combine_ | 7,190,442 pairs, 0 skipped | done | — | none |

## Addendum: crystal improve pass
- Included: L1 power (multi-side via rack pads K1, base converters #11 / the converter items, H-tree power #286, backside power, 48 V / 800 V input); L2 HBM tunnel layer + hollow core + gel (/); L3 spare units + Syldrun (HSYLCTL1) + PICK265 + pre-tested sub-stacks; L4 9.5 / 14-reticle, CoPoS, SoW-X, wafer-scale, superunit #265 / RACKLINK #266; L5 copper vertical + light beyond crossover; W2 (K4 / PN-8A) and W7 (diodes) as context; pads + wrap / rack confirmed.

## Addendum -: ladder, chain ledger, filed audit, PN-9A draft
- Ladder: 81 rungs (T1-T4 x step 0, 1C-M-P, 2C-M-P, 3C-M-P, 4C-M-P, 4+ bursts, 5P old / designed / burst, plus 6P package rungs). 25 options listed on/off. Ledger: 93 entries since (altermagnet, chip-to-chip, GPU block, improve passes, crystal, crystal improve, W2 / W7, ladder, 10 assembly steps, 16 drawings).
