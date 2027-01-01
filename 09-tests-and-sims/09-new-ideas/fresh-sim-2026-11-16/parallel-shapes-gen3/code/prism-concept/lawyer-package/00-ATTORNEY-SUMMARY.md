# Attorney one-page summary — Stacked optical memory with value-dependent unequal paths and holding latch
**Inventor:** the project · **Conception:** 12–13 Nov 2026 (dated notes in CONCEPT-PRISM-OPTICAL-STACK.md §3, §17, §23.15) · **Status:** not filed, not disclosed, confidential · *Prepared by project-tooling ("review") as a technical draft for attorney review; not legal advice.*

**Invention in one sentence.** In a stack of memory dies, light replaces data wires. A source at the base fires upward; a prism sends each bit onto a short path or a longer folded path depending on its value, with the more-frequent value given the short path; a top latching store holds each value until it changes and absorbs the timing difference between the paths. Laser light is emitted only when a value changes.

**Why it matters.** Computed embodiments reach 57–940 TB/s per package (1.8–29× eight HBM4E stacks). Transition-only gating cuts package power by 24–51 % (estimates; FIG. 7, 06 spec sheet).

**Closest art.** Samsung US9449653B2 (free-space vias, colour per layer); IBM US9748218B1 (optical-only data, coolant gap); Microsoft US20250284075A1 (light through coolant channels; final rejection 5 Nov 2026); EcoLaser / Broadcom (laser gating); Bell Labs US4236256A (transition receiver + flip-flop). **None read combines value-dependent unequal paths + frequent-value-short + holding/deskew latch.**

**Proposed claims (03).** Independent apparatus (1), method (18), system (20), each built on that core combination. Seventeen layered dependents: folds, flip flag, SiN/TFLN prism, colour per layer, 2,048–17,408 bits, shaft-to-edge, latch-coordinated gating, activity-driven cooling, cooling layer, sealed optical pillar through coolant, graded cooling, placement around/on top, switch die off-stack, spares. A separate general hardened/defense application (04) needs an export-control check.

**Support.** Simulations (01) show link headroom of 6–10 dB on all 18 models and path skew of 0.35 UI (latch deskew works). EM life is about 23 years at ≤1e5 A/cm². Seven figures with numerals (FIG. 1–7).

**Known weaknesses to address in the specification.**
- Define "more frequent" and "shorter".
- Latch ≤5 fF, or a TIA.
- On-top towers need ≤3 mm²K/W cooling over 14–20 W/mm² hotspots.
- TFLN only on thick dies.
- Thermal-cycling data missing.
- "PRISM" trademark clash.

**Questions for counsel.**
1. Micro-entity eligibility ($65 provisional).
2. Provisional now, then non-provisional + PCT within 12 months?
3. Whether tier ordering / lineup belongs in claims or only in the specification.
4. Professional prior-art search scope (Samsung, IBM, Werner MEMSYS 2019, WO2025207532A1).
5. Export control for the hardened variant.
6. Licensing structure: non-exclusive field-of-use plus one time-limited proof-of-concept partner.

**Package files.** 01 gap/sims · 02 prior art · 03 claims · 04 military outline · 05 embodiments/continuations · 06 manufacturing/spec sheet · 07 scorecard · DRAWINGS-KEY + drawings/ · sims/.
