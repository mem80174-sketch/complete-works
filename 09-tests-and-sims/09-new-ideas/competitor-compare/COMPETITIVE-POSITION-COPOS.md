# Where the owner stands: addendum 6 (new file; the earlier where-he-stands files are not changed)

## Post 5: TSMC CoPoS (chip-on-panel-on-substrate)

**What the post says (PUBLIC, social claim):**
- TSMC CoPoS reaches more than 75% panel use, against 50 to 65% for round-wafer CoWoS.
- Pilot line in 2026, volume in the second half of 2028.
- NVIDIA is expected to be the first customer.

**What the primary reports say (PUBLIC):**
- TSMC's panel-level packaging plan was first reported publicly by TrendForce and MoneyDJ on 2025-06-11. TrendForce published a press release on it on 2026-06-17.
- The reported panel is 310 x 310 mm.
- The reported schedule:
  - pilot line in 2026;
  - pilot production in 2027;
  - volume in the second half of 2028.
- NVIDIA's next generation is named as the expected first user. This is press wording, not a TSMC announcement.
- Fan-out panel-level packaging was already in volume before this for power-management and RF parts, on panels up to about 620 x 750 mm (PUBLIC industry reports). Panel-level packaging as an idea is therefore older than the CoPoS reports.

**The filed text (PPA-20A, filed 11/30/2026):**
- T4 tier: 150 x 180 mm package on a glass panel (row 24).
- Panel sheet: 300 x 400 mm (row 28).

**Outline against outline (sizes only, not claims):**

| | Size | Area | Compared with the 310 x 310 mm CoPoS panel |
|---|---|---|---|
| The panel sheet | 300 x 400 mm | 120,000 mm² | 1.25x the CoPoS panel area (96,100 mm²) |
| The T4 package | 150 x 180 mm | 27,000 mm² | 0.28x the CoPoS panel area |

- A CoPoS panel is a carrier that holds several packages. The T4 is one package. Compare the panel sheet with the CoPoS panel, not the T4.

**Dates:**
- Every CoPoS report above is earlier than the PPA-20A filing.
- Panel packaging as a field is PUBLIC prior art. Whether the glass-panel tier differs from CoPoS depends on the specific construction (glass core, crystal tiers, the joins). That question is not answered here.

**Gaps (open):**
- TSMC has published no panel spec sheet; the use figures come from press reports.
- CoPoS substrate material (glass or organic) is reported differently by different sources.

## Post 6: linked RTX PRO 5500 vs H200, and DGX Spark vs RTX PRO 6000 (PUBLIC, social claim)

- Link-to-memory bandwidth ratios worked out in the crystal run:
  - RTX PRO 5500: 0.0916, from the post's claim;
  - H200: 0.1875;
  - RTX PRO 6000: 0.0714.
- Inside one crystal, the memory path is memory-class (ratio about 1), so this bottleneck is not present there.
- Between crystals, the link rate is still open (it is not set).
- Separate per-part crystals bring the card-to-card boundary back unless the memory is joined face to face.

## Post 7: EM radiation explainer (PUBLIC)

The light, prism, trap and monitor models in the crystal run use:
- Fresnel s and p reflection, including Brewster's angle (glass to air 34.59°);
- 1/r² falloff from a point or orb source;
- Gaussian beam Rayleigh range;
- Malus's cos² law for polarization.

No model treats light as a scalar where polarization changes the result.
