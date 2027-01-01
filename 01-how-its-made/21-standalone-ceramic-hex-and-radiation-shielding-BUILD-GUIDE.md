# Standalone Build Guide: Fiber-Reinforced Ceramic-Hex Panels and Layered Radiation Shielding

## 1. What It Is

This structural and shielding panel system combines extruded hexagonal ceramic tubes filled or backed with closed-cell ceramic/mineral foam and fiber-reinforced face sheets, paired with a graded multi-layer radiation shield (hydrogen-rich outer moderator, borated neutron-capture middle layer, and high-Z gamma-attenuation inner layer). It serves aerospace thermal/structural skins, industrial furnaces, and civilian radiation-shielding enclosures.

## 2. Materials

| Layer | Commercial / Industrial Tier | Middle / Aerospace & Shielding Tier | Best / Full Graded-Z Composite Tier |
| --- | --- | --- | --- |
| Ceramic-hex structural core | Extruded alumina (Al2O3) or cordierite hex tubes + mineral/foam-glass fill | Sintered silicon carbide (SiC) or silicon nitride (Si3N4) hex tubes + ceramic foam core | Continuous SiC-fiber-reinforced SiC (SiC/SiC) hex core + closed-cell ceramic aerogel/foam fill (bulk density & strength: to be set by coupon testing) |
| Face sheets | Basalt-fiber / epoxy or phenolic skins | Basalt-fiber or carbon-fiber / polyimide high-temp skins | Co-fired ceramic-matrix composite (CMC) face sheets |
| Neutron moderation & capture | High-density polyethylene (HDPE) + 5% boron carbide (B4C) | 15% to 30% borated polyethylene (BPE) or borated silicone elastomer | Multi-layer high-H polymer + sintered B4C / boron-nitride neutron-capture tiles |
| Gamma attenuation | Lead-free bismuth-polymer composite sheets | Sintered tungsten-copper or tungsten-polymer composite sheets | Graded-Z stack (low-Z outer -> borated neutron layer -> high-Z tungsten/bismuth inner -> low-Z secondary-electron liner) |

## 3. Parts List (BOM)

| Subsystem (Spec 59) | Key Parts |
| --- | --- |
| Ceramic-Hex Sandwich Panel | Extruded hexagonal ceramic tube array, closed-cell ceramic/foam-glass core inserts, fiber-reinforced front and rear face sheets, high-temp ceramic/silicone bonding adhesive, perimeter edge-closeout channels |
| Layered Radiation Shield Stack | Outer hydrogen-rich moderator plate, borated neutron-capture sheet, high-Z gamma attenuation plate (bismuth/tungsten), secondary-bremsstrahlung inner liner, interlocking step-lap edge joints (eliminates straight-line radiation streaming) |
| Mounting Hardware | Titanium or 316L stainless thermal-break standoffs, compliant silicone/Nextel expansion gaskets |

## 4. How Each Part Is Made

- **Ceramic hex tubes:** Mix alumina or SiC powder with organic binder and plasticizer; extrude through a precision hexagonal multi-cell die; dry slowly to prevent warping; fire in a sintering kiln (1,500 to 1,750 C for alumina/SiC).
- **Sandwich lamination:** Fill selected hex cells with closed-cell foam-glass or ceramic foam; apply high-temp adhesive or braze/pre-ceramic polymer to fiber-reinforced face sheets; cure under vacuum bag or hot press.
- **Graded-Z shielding stack:** Compression-mold borated polyethylene and tungsten/bismuth-filled polymer plates with stepped lap edges so adjacent panels overlap with zero straight-line gaps.

## 5. Step-by-Step Assembly

1. **Panel edge prep:** Trim ceramic-hex sandwich panels with a diamond wet saw; bond perimeter closeout strips to protect open hex edges from impact and moisture.
2. **Shield stack layup:** Assemble radiation layers in strict graded-Z order (outermost low-Z hydrogen moderator -> borated neutron capture -> high-Z tungsten/bismuth -> inner low-Z liner) behind the structural ceramic-hex skin.
3. **Enclosure mounting:** Bolt panels to structural frame using thermal-break standoffs; mate stepped lap joints with compliant borated-silicone gaskets so no straight-line seam exists.

## 6. How to Test It and What "Working" Looks Like

- **Mechanical coupon test:** ASTM C393 four-point flexure and ASTM C365 flatwise compression on sintered ceramic-hex sandwich coupons (actual specific stiffness and failure load: to be set by testing).
- **Thermal shock test:** Cycle panels between ambient and target service temperature; working means zero face-sheet delamination or through-cracking.
- **Radiation attenuation test:** Expose full-thickness step-lap panel and seam joint to calibrated neutron (AmBe/Cf-252) and gamma (Cs-137/Co-60) sources at a licensed metrology lab; working means measured dose attenuation matches Monte Carlo (MCNP/Geant4) transport predictions with zero seam streaming (measured attenuation factors: to be set by testing).

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Thermal & Structural):** Alumina hex-tube + foam-glass + basalt-epoxy sandwich panels for lightweight fireproof/thermal walls.
- **Tier 2 (Middle / Civilian Radiation Enclosures):** Tier 1 + 5% to 30% borated polyethylene + lead-free bismuth-polymer gamma sheets with stepped lap seams.
- **Tier 3 (Best / Aerospace & High-Flux):** SiC/SiC CMC ceramic-hex skins + sintered B4C + tungsten-composite graded-Z stack.

## 8. Safety Notes

- **Ceramic & B4C dust:** Always wet-cut ceramics and boron carbide with HEPA dust extraction and P100 respirators; fine ceramic/SiC fibers are an inhalation hazard.
- **Radiation testing:** Perform all neutron/gamma calibration strictly inside licensed institutional facilities with proper dosimetry and regulatory oversight.

## 9. Source Files in This Repo

- `02-filed/59-fiber-reinforced-ceramic-panels-and-layered-radiation-shielding/spec-59.txt`
- `07-materials-and-making-methods/ceramic-hex-sandwich-step4-2026-12-26/`
- `07-materials-and-making-methods/step4-bundle09-new-mats-sweep-2026-12-27/`
- `03-unfiled/improved-designs/04-energy-factories-and-materials/IMPROVED-DESIGN.md`
