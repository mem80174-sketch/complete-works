# 05 — Embodiments / variations list + continuation strategy
*Draft for attorney review, not legal advice.* Each line should get at least a paragraph in the specification, so later claims have written-description support. **(J)** = the conception; **(IO)** = implementation option added by review/project-tooling.

## Embodiments
1. **(J)** Source at the base firing upward; light replaces data TSVs; power/ground stay electrical.
2. **(J)** Angled prism 0/1 split; the more-frequent value takes the shorter path; flip assignment with a flag.
3. **(J)** Bounces on the long path, the short path, or both; fold-equalised variant (IO) for p99.9 skew ≤10 ps.
4. **(J)** Top latching storage: hold until changed, deskew. Receiverless (≤5 fF) or with TIA (IO).
5. **(J)** Colour per layer (WDM), 1–4 λ per layer (IO); AWG/flat-top filters (IO).
6. **(J)** Data width 2,048–17,408 bits; 3,000-bit base; parallel, serialized or hybrid.
7. **(J)** Hybrid shaft-to-edge route.
8. **(J)** Latch-coordinated laser gating (13 Nov); gate types SOA, EO, MEMS shutter, direct current modulation (IO).
9. **(IO)** Prism materials: SiN (passive), TFLN (EO, thick die only), Si, glass, polymer.
10. **(IO)** Wavelengths: O-band 1260–1360 nm preferred; C-band only where light avoids water.
11. **(IO)** Sources: external laser module (ELSFP-class), on-die III-V, comb.
12. **(IO)** Cooling S3 / C1 / C2 / C3; on-top intercept die 3–13 mm²K/W; laterally graded for hotspots; interlayer pin-fin cavities every N dies.
13. **(IO)** Sealed optical pillar through the coolant; AR-coated windows; index-matched fluid alternative.
14. **(IO)** Coolants: water-glycol, dielectric esters, mineral oil (non-PFAS).
15. **(IO)** Placement: standalone, beside GPU, on GPU, both (Gen-1 Best 12+12).
16. **(IO)** Switch die off-stack; external comb source.
17. **(IO)** Spare channels/dies with remapping.
18. **(IO)** Heat reuse and the materials screen (§23.17–23.18).
19. **(IO)** Lineup: Gen-1/Gen-2 × Value/Middle/Best × C/M/P (FIG. 7).
20. **(IO)** Non-memory uses: logic-to-logic stacks, chiplet-to-chiplet links, optical backplanes (broadens licensing fields).

## Filing / continuation strategy (for counsel to confirm)
1. **Now:** file a US provisional containing CONCEPT .md (full text), this package, and FIG. 1–7. Micro-entity fee is $65 if project qualifies (https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule); counsel to confirm eligibility. *Needs the OK; nothing filed.*
2. **Within 12 months:** US non-provisional plus PCT (keeps foreign rights: EP, JP, KR, TW, CN, where the memory/packaging makers are).
3. **Keep one continuation pending at all times** so claims can be redrafted to read on competitors' products once they appear (from the claim bank in CONCEPT §12.1, angles 1–32).
4. **CIP** for genuinely new matter (new materials, measured data, hardened variant). New matter only gets the CIP date, so file a new provisional for each big improvement quickly.
5. **Divisionals** are likely if the examiner issues a restriction (e.g. cooling vs optics vs gating). Plan claim sets per licensing field.
6. Track Microsoft US20250284075A1 (final rejection 5 Nov 2026) and EP4823313 for claim changes.
7. Trademark: do not adopt "PRISM" as a product mark without a search (arXiv 2603.21576 name clash).
