# Attorney one-page summary (v3) — Stacked optical memory with value-dependent unequal paths and holding latch
**Inventor:** the project · **Conception:** 12–13 Nov 2026 (CONCEPT PDF §§3, 17, 23.15) · **Status:** not filed, confidential, inventor still finalizing · *Technical draft by project-tooling ("review"); not legal advice.*

**Core invention.** In a die stack, light carries the data. A selector sends each bit onto a short or a longer path according to its value, with the more-frequent value on the short path. A top latch holds each value until it changes and absorbs the path skew (≤0.35 UI). Light is emitted only on changes.

**v3 results (engineering estimates).**
- At the same package power as the earlier lineup, the Private Best package rises from 940 to **1,382 TB/s** (43× eight HBM4E).
- Gen-2 Middle rises from 470 to 883 TB/s.
- Uncapped, the model reaches 4,032 TB/s at 33 kW.
- 64 comb-locked colours have a crosstalk penalty of p95 ≤0.53 dB.
- The models are fully checked and sandboxed.

**Claim architecture (01-CLAIMS-v3.md).** Five groups, each with its own independent claim, built for restriction and divisionals:

| Group | Covers |
|---|---|
| A | Value-dependent path selector (core) |
| B | Latch-coordinated gating method |
| C | Cooling layer with sealed optical pillar |
| D | Optical memory tower (2,048–65,536 bits; comb colours) |
| E | Package with headroom-driven control |

The hardened variant goes in a separate general outline.

**Closest art.**
- Samsung US9449653B2; IBM US9748218B1; Microsoft US20250284075A1.
- US4497068 and US4236256A (transition-based optical links).
- US8068743B2 (selectable short and long paths, timing only).
- Werner MEMSYS 2019; Avicena WO2025207532A1.

The core combination was not found. A professional search is recommended.

**Questions for counsel.**
1. Micro-entity status once the invention is assigned to the planned LLC.
2. Provisional now, follow-up provisionals, then non-provisional + PCT at 12 months.
3. Claim-group strategy and excess-claim fees.
4. Spec-only treatment of the lineup and tier order.
5. Export control for the hardened variant.
6. Licence terms, including reimbursement of prosecution costs.

**Package.** v3 files 00–07, DRAWINGS-v3 (FIG. 1–11), sims/. The PDF has been patched (§§23.16–23.20).
