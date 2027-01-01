# Where the owner stands: addendum for the Intel 9x-reticle post (Carrio, Dec 4, 2026)

This is a new file beside COMPETITIVE-POSITION.md. That file is not changed.

## 5. Post 4: Carrio on Intel Foundry 9x-reticle packages (posted)

**What the post says.** Intel Foundry has qualified HBM from Samsung, SK hynix and Micron. It has entered volume production on a 9x-reticle AI chip package, about 2x today's industry standard. This is a social-post claim.

**Checked against the press (all Dec 4, 2026, from Intel's online packaging roundtable):**
- Chosun English, MoneyToday and Neoteo report:
  - HBM from all three makers has been validated.
  - The package is 120 × 120 mm, with 20+ EMIB-T bridges.
  - The first customer has finished tape-out.
  - Initial production has begun. The full volume ramp is planned for 2027.
  - Industry packages today are about 4–5x reticle, about 80 × 80 mm, with 10–12 bridges.
  - TSMC makes 5.5x CoWoS in volume. Its 9x version is in development (TrendForce, via Chosun).
- The post says "volume production". The press says "initial production", with volume in 2027.
- No Intel press release was found. INTELWIRE also notes that Intel has not issued one.
- Intel says it is the only company producing 9x packages. Chip Dispatch notes this is Intel's own claim and has not been independently checked.

**Comparing like with like.** A reticle is 26 × 33 mm, which is 858 mm². A package outline and a silicon or interposer area are different measures, so each figure below is compared only with a figure of the same kind.

| Measure | Public | The filed text |
|---|---|---|
| Package outline | Intel 9x package: 120 × 120 mm = 14,400 mm². Industry: about 80 × 80 mm = 6,400 mm². | PPA-20A (64/209,196) table row 22: T3 example outline 120 × 150 mm = 18,000 mm² (1.25× Intel's outline). Row 24: T4 example outline 150 × 180 mm = 27,000 mm² (1.875×), on a glass panel. Row 28: panel example sheet 300 × 400 mm. |
| Reticle multiple (silicon-class measure) | Intel calls its package 9x. Industry is 4–5x. TSMC CoWoS is 5.5x in production. | PN-9A (64/210,233) section 6.15: a 9.5-reticle crystal of about 8,151 mm² and a 14-reticle crystal of about 12,012 mm². These are silicon areas (858 mm² × 9.5 and × 14), about 1.06× and 1.56× Intel's 9x label. |
| HBM suppliers | All three validated (press). | PN-9A and PN-9B (64/210,235) describe HBM / memory stacks. They name no supplier and give no validation result. |

**Notes:**
- Intel's 14,400 mm² outline is about 16.8 reticle areas of outline. Intel calls it "9x", so the 9x refers to the silicon or interposer measure, not the outline.
- The example outlines are larger than Intel's outline. But they are examples in a filed table, not built or production packages.

**Gaps, stated as facts:**
- In what Intel showed, and not in the filed text:
  - initial production at 9x;
  - HBM validation from three named suppliers;
  - yield and reliability statements;
  - EMIB-T bridges with TSVs.
- In the filed text, and not in what Intel showed:
  - the crystal body (hex / hex-capsule, hollow core, memory-cooling layer, gelled water buffer, edge prism optics);
  - the glass-panel T4 tier;
  - the 14-reticle crystal tier.

**Date facts.** The post and the roundtable are from Dec 4, 2026. That is after all 34 of the filings (11/23–12/01/2026). Rules 1–6 in section 5 of COMPETITIVE-POSITION.md apply unchanged.

**In the run.** This post is used as a PUBLIC baseline and competitor comparison point only. It is used for the package tiers (PPA-20A T3/T4, panel 28), for PN-9A/9B HBM, and for the unfiled Crystal hyperlink item. No value is used beyond what the post and the press state.
