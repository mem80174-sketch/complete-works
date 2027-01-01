CONFIDENTIAL - TRADE SECRET OF the project

# NARROWING SIMS - PLAIN-LANGUAGE SUMMARY FOR project - PRIVATE DEC10

PRIVATE. Sole inventor the project. Never into any packet, safe summary or public file. No claim text. Not legal advice; counsel confirms. Nothing filed, signed, paid, sent or posted. Written (America/Los_Angeles), asked in. Labels: [PUBLISHED] source figure as printed, [DERIVED] math on published figures, [MODELED] generic model output, [ASSUMED] placeholder input. No over-unity. Defensive protection only: zero weapon, blast or nuclear-yield numbers. No property of any of the unbuilt recipes is used or invented; the materials enter only as swept unknowns, and outputs are target windows. Code: sims/narrowing_sims.py; every number below is in sims/NARROWING_SIMS.json.

Files: DEFENSIVE-MILITARY-NARROWING.md, MEDIA-MATERIALS-TARGET-WINDOWS.md, OPEN-CHECKS-CLOSED.md, sims/narrowing_sims.py, sims/NARROWING_SIMS.json, LEAK-CHECK.txt, CHECKSUMS.txt.

## What narrowed the design space most (top 6)
1. **Bond line beats crystal for BA on hot spots [MODELED].** On a 1 mm2 hot spot, copper -> BAs 1300 cuts resistance 64.5281% with a 1e-7 m2K/W bond but only 8.479% with a grease-class 1e-5 bond. Target: attach at or below 3e-7 m2K/W. Score the BA making/seeding work together with the attach method.
2. **Syldrun: independence beats count [MODELED].** On the weakest class (supply chain / firmware / side channel), 5 extra layers go from 0.00556183 residual (independent) to 0.0550056 with only 10% shared weak point (beta model; 0.02098 in the softer copula model). 5 layers sharing 30% do worse than 3 truly independent ones. Give each new layer its own trust root.
3. **Graded-Z: order matters more than recipe [MODELED].** Same mass, same materials: low-Z outermost lets out 9.837331x less brems from 1 MeV electrons than high-Z outermost. High-Z in the middle cuts 100 keV photons about 10x vs aluminum. Heavy-ion LET above 103 cannot be shielded; that stays in the part design.
4. **Armor weight lives in the strike face [MODELED, Florence].** Best split is about 0.64 to 0.78 of areal density in ceramic. Minimum stack for RF1 M80: B4C 34 to 42 kg/m2, SiC 38 to 50, Al2O3 44 to 58 depending on backing strength. Doubling backing strength saves 4 to 8 kg/m2.
5. **Gel interlayer target: spread first, soak second [MODELED relative].** If a baseline sits at 44.0 mm, a 10% wider spread alone brings it to 31.8638 mm, better than 30% energy soak alone (30.8 mm). That tells the lab what to measure first on the gel.
6. **BA plate mass [MODELED].** A 0.74 mm BAs 1300 plate matches a 3 mm copper plate's temperature at 4.85414 g vs 33.7784 g (85.6297% lighter); at 100 W it runs 13.6526 K cooler than copper at equal 2 mm thickness. Gap: published BAs crystals are about 4 x 2 x 1 mm.

## Other target windows (lab samples must hit these)
- Coolant (TS-M series, Media A): rho*cp at or above 4.17e6 J/m3K with k at or above about 5 W/m/K beats both water and Galinstan in one fluid. Galinstan cuts wall-film dT 8.207938x vs water but costs 44.676337x pump power [MODELED].
- Heat store (Media B): mass set by latent heat (21.1765 kg/kWh at 150 kJ/kg -> 6.92308 kg/kWh at 500); k only matters for fast discharge or thick layers (1.04167 W/m/K for 15 min at 500 kJ/kg, 5 mm layer) [MODELED].
- Conductor (#314): beat copper on resistivity x density (1.50528e-4 ohm kg/m2) for weight hosts. Silver is 1.10804x heavier than copper at equal resistance [DERIVED].
- Superconductor (#313): cryo cliff is below 77 K (39 K costs 2.310793x the power of 77 K; 10 K costs 10.013453x). At 151 K ambient, 2.934982x less cryo power than LN2-class at 15% of Carnot [DERIVED].
- Semiconductor (#312): Eg at or above 4.5 eV with mobility at or above about 260 cm2/V/s clears the GaN tier; matching diamond at 6.0 eV needs about 818 [MODELED scaling].
- Craft signature: match background instead of minimum emission; every 10 K of skin rise near 300 K roughly doubles LWIR contrast (20.9584 -> 40.6994 W/m2) [MODELED].

## Open checks
- NIJ 44 mm: verified in the primary NIJ 0101.07 PDF (44.0 mm, with a 44.0 to 50.0 mm statistical band; above 50.0 mm fails). Cover dated October 2023 (earlier note said November 2023).
- IBM insider cost: verified in the primary IBM 2025 PDF, USD 4.92 million (one body sentence has a 4.91 typo).
- Correlated Syldrun model: run (see item 2).

## What still needs real-world tests or data
- NIJ range shots on clay for every armor stack; measured gel spread and soak.
- Orbit spectrum through SHIELDOSE-2 or Geant4, then TID / SEL beam tests on built parts.
- Real ship datasheets: radar cross-section, IR suppression, sonar, MIL-STD-461 / 464, seam and aperture leakage.
- Measured k, cp, latent heat, resistivity, Tc, band gap and mobility for each of the recipes.

## Assumptions to watch
Backing eps*sigma classes, the 44.0 mm baseline anchor, deforming-radius rule, 1.5 g/cm2 stack, E/3 brems energy, die/plate/sink sizes, bond-line range, Galinstan cp 296 J/kg/K, NaK viscosity 1.3 cP, fraction of Carnot, semiconductor mobilities and eps_r, Syldrun coverage weights and detect chances. All labeled [ASSUMED] in the JSON.
