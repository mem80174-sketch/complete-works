# Build Guide: Trade Secrets, Materials, and Making Methods

## 1. What It Is

This family covers 30 materials-synthesis and manufacturing-process dossiers: boron-arsenide (BAs) crystal growth chambers, boron-seeded BAs, better boron purification, diamond-replacement films, coated-channel recipes, new semiconductors, new superconductors, low-cost conductors, New Media Families 1 to 10, Media A and Media B, making cascade, layered making, trap-and-hold making, stretch-bond mat, multi-chamber making, four making-step picks, Mobius maps, Hyperid making method, and contract-factory strategy. All 30 dossiers are released publicly in `07-materials-and-making-methods/dossiers/` and `04-trade-secrets/`.

## 2. Materials

| Process Track | Commercial / Lab Coupon Tier | Middle / Pilot Line Tier | Best / Exploratory Synthesis Tier |
| --- | --- | --- | --- |
| BAs & boron growth (#164, #165, #167) | High-purity amorphous/crystalline boron (>=99.99%), arsenic (>=99.9999%), iodine transport agent, fused quartz ampoules | SiC-lined multi-zone chemical vapor transport (CVT) ampoules + seed crystal holders | Isotope-enriched 11B boron + ultra-pure arsenic in precision thermal-gradient CVT chambers (wafer-scale yield: to be set by testing) |
| Diamond-replacement & coated-channel films (#168, #169) | Plasma-enhanced CVD (PECVD) SiC, AlN, or DLC (diamond-like carbon) precursor gases | Microwave plasma CVD (MPCVD) nanocrystalline diamond / BN films + conformal ALD channel liners | Multi-layer graded thermal-interface films combining AlN/BN/diamond-like layers (interfacial thermal resistance: to be set by testing) |
| Multi-stage making (#158-#162, #166) | Modular glovebox + benchtop vacuum oven + precision laminator | Clustered vacuum load-lock chambers (PVD/CVD/ALD/etch without breaking vacuum) | Full inline statistical-process-control (SPC) Making Cascade with trap-and-hold fixtures and stretch-bond mats |
| Exploratory media, conductors & superconductors (#146-#157, #170-#172) | Standard reagent-grade oxides, borides, nitrides, and polymer binders for coupon screening | High-purity stoichiometric precursors synthesized under inert argon/nitrogen | Novel doped compounds and layered media families (electrical, thermal, and critical-temperature values: to be set by testing) |

## 3. Parts List (BOM)

| Subsystem | Key Parts | Source Reference |
| --- | --- | --- |
| BAs Growth Chamber (#164, #165) | Multi-zone tube furnace (0.1 C PID stability), sealed quartz/SiC ampoule, boron seed holder, iodine/halide transport dosing manifold, arsenic scrubber exhaust | `07-materials-and-making-methods/dossiers/164-bas-growth-chamber-306.md`, `165-boron-seeded-bas-307.md` |
| Multi-Chamber Making & Cascade (#158, #159, #160, #166) | Central vacuum transfer robot, load-lock airlock, 3 to 6 process chambers (deposition, anneal, etch, coat), mass-flow controller (MFC) gas panel, trap-and-hold wafer/substrate clamps, stretch-bond elastomeric transfer mat (#161) | `07-materials-and-making-methods/dossiers/158-...` through `166-...` |
| Metrology & Coupon Screening Rig | Time-domain thermoreflectance (TDTR) or laser-flash thermal analyzer, 4-point electrical probe, X-ray diffraction (XRD), Raman spectrometer, SEM/EDX | `03-unfiled/improved-designs/10-trade-secrets-materials-and-making/IMPROVED-DESIGN.md` |

## 4. How Each Part Is Made

- **BAs crystal growth (CVT):** Load stoichiometric high-purity boron and arsenic with a controlled iodine transport charge into a baked, evacuated quartz or SiC ampoule. Place a boron-seeded substrate at the cooler growth zone. Hold a calibrated thermal gradient across the multi-zone furnace for days to weeks until BAs crystals nucleate and grow on the seed (exact time/temperature recipe optimization: to be set by testing).
- **Diamond-replacement & coated-channel films:** Clean channels with plasma etch; deposit conformal AlN/BN/DLC or SiC liner via ALD/PECVD at controlled pressure and substrate bias to avoid pinholes inside high-aspect-ratio cooling micro-channels.
- **Layered & trap-and-hold making:** Clamp delicate thin films onto a stretch-bond elastomeric mat (#161), transfer between load-locked vacuum chambers without air exposure, deposit alternating functional layers (#159), and release without thermal-expansion cracking.
- **Hyperid making method (#175):** Cast dielectric optical/thermal gel around pre-aligned micro-nodes inside a vacuum degassing fixture so zero micro-bubbles remain in optical paths.

## 5. Step-by-Step Assembly

1. **Lab screening line setup:** Install argon glovebox, multi-zone CVT tube furnace, MFC gas panel, and toxic-gas abatement scrubber. Leak-check all VCR gas fittings with helium mass spectrometer.
2. **Coupon synthesis:** Run BAs, coated-channel, and diamond-replacement coupon batches first (Tier 1 gate). Label every coupon with precursor lot, temperature profile, and chamber pressure.
3. **Metrology gate:** Characterize thermal conductivity (TDTR/laser flash), crystal phase (XRD/Raman), adhesion, and resistivity before scaling any recipe.
4. **Pilot cluster integration:** Connect passing recipes into a multi-chamber load-lock cluster (#166) with inline optical/ellipsometry SPC monitoring.

## 6. How to Test It and What "Working" Looks Like

- **BAs coupons:** XRD confirms pure cubic zinc-blende BAs phase without B6As impurity; TDTR measures bulk thermal conductivity (target >1,000 W/mK; actual batch values: to be set by testing).
- **Coated-channel & diamond-replacement films:** Cross-section SEM confirms pinhole-free conformal coverage in micro-channels; thermal cycling (-40 C to +150 C, 1,000 cycles) shows zero delamination.
- **Exploratory media & conductors (#146-#157, #170-#172):** All 22 tested rows in `TESTED.csv` require laboratory measurement of uncharacterized material properties before scoring; working means repeatable coupon-to-coupon measurements across at least 3 independent synthesis runs.

## 7. Options, Choices, and Tiers

- **Tier 1 (Cheapest / Immediate Coupon Gate):** Prioritize BAs Growth Chamber (#164), Boron-Seeded BAs (#165), Diamond-Replacement Films (#168), and Coated-Channel Recipes (#169) at lab coupon scale using contract university/foundry metrology.
- **Tier 2 (Middle / Multi-Chamber Pilot Line):** Integrate Multi-Chamber Making (#166), Layered Making (#159), Trap-and-Hold (#160), Stretch-Bond Mat (#161), and Contract-Factory Strategy (#173) for repeatable pilot runs.
- **Tier 3 (Best / Exploratory Media & Quantum Track):** Screen New Media Families 1 to 10 (#146-#155), Media A/B (#156-#157), New Semiconductors (#170), New Superconductor (#171), Low-Cost Conductors (#172), Mobius Maps (#174), and Hyperid Making (#175).

## 8. Safety Notes

- **Arsenic & halide hazards (CRITICAL):** Elemental arsenic, arsine, and boron-halide gases are acutely toxic and carcinogenic. Perform all ampoule loading inside negative-pressure gloveboxes with continuous toxic-gas monitors, dedicated HEPA/carbon scrubbers, and OSHA 1910.1018 compliance.
- **Sealed ampoule overpressure:** Place quartz CVT ampoules inside secondary stainless containment tubes in case of ampoule rupture at high vapor pressure.
- **Vacuum & plasma equipment:** Interlock RF/microwave plasma supplies and high-voltage power supplies on all CVD chambers.

## 9. Source Files in This Repo

- `07-materials-and-making-methods/dossiers/146-new-media-family-1-30.md` through `175-hyperid-making-method.md`
- `07-materials-and-making-methods/dossiers/IMPROVED-DESIGN.md`
- `03-unfiled/improved-designs/10-trade-secrets-materials-and-making/IMPROVED-DESIGN.md`
- `04-trade-secrets/00-TRADE-SECRET-VS-PATENT-INDEX.md`
- `04-trade-secrets/vault-01-permanent-in-house/` and `04-trade-secrets/vault-02-reverse-engineerable/`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`
