# Public Corrections Drafts (Review Only, Nothing Published)

Date: December 31, 2026 (America/Los_Angeles)
Status: DRAFT ONLY. Nothing has been posted on X, pushed to GitHub, edited on [site-redacted], or updated on Zenodo. Every item below waits for the approval.

---

## 1. X (social-[REDACTED]) Proposed Follow-Up / Clarification Posts

### 1A. GPU Compatibility / CUDA Claims (December 30, 2026 posts)
- Issue found in live audit: Posts stating that the CUDA lock is broken should name the measured workload and result rather than stating the lock is already broken in full production.
- Proposed follow-up post (ready to copy):

```
Quick clarification on my earlier GPU compatibility and number-format posts: my measured CPU benchmark showed 6.8% fewer bits than OCP MXINT8 on outlier-heavy AI workloads, and custom silicon is needed to run the hardware path at full speed. Software-only emulation on a CPU runs slower, and real NVIDIA/AMD GPU kernel benchmarks are still pending hardware testing. Details under NDA: [email-redacted]
```

### 1B. Rocket Payload vs Starship Claims (December 30 and 31, 2026 posts)
- Issue found in live audit: Posts saying the rocket beats Starship should state that this is a physics design study against Starship Block 3's published payload, and note the reentry seal assumption.
- Proposed follow-up post (ready to copy):

```
Clarifying my earlier rocket posts: in my engineering design study, the reusable version with pods, dual-bell skirt, push-and-twist rings, and Catcher V2 models 104.4 to 106.6 t to LEO, 162.2 to 164.4 t to Mars, and 106.1 to 108.9 t to the Moon versus Starship Block 3's published 100 t, 154.5 t, and 100.4 t targets. That depends on the skirt and ring seals surviving reentry, which still requires physical hot-fire and plasma testing.
```

### 1C. Portfolio Filing Count (Post 2137944814096113900, Dec 29, 2026)
- Audit check: The post states "61 U.S. patent-pending provisional filings", which matches the 61 provisional filings on record. No correction is needed on X; optionally add the same verified count to [site-redacted] so both surfaces match.

---

## 2. Website: [site-redacted]

### 2A. Broken Navigation Links (About and Portfolio returning HTTP 404)
- Issue found in live audit: Both `/about` and `/portfolio` return page not found (404).
- Option 1 (simplest): Remove the About and Portfolio links from the top navigation bar if the site is meant to stay a single-page introduction.
- Option 2 (keep both pages): Create the two pages with the clean draft copy below.

Draft text for `/about`:

```
About the project

the project is an independent U.S. hardware inventor based in California. The owner invents and licenses hardware and systems across computing, thermal management, energy, industrial refining, marine vessels, and aerospace. The owner does not compete with licensees' factories, so U.S. builders keep the manufacturing upside.

All technical disclosures and engineering briefs are shared strictly under a simple 1-page mutual NDA.

Contact: [email-redacted]
```

Draft text for `/portfolio`:

```
Patent-Pending Portfolio Overview

the project holds 61 U.S. patent-pending provisional filings spanning:
- Data-center cooling, thermal management, modular compute, AI compute, and hardware security
- Displays, interactive monitors, and visual-perception systems
- Clean energy, waste-heat reuse, modular grid transformers, and hybrid storage
- Industrial furnaces, mineral and crude-oil refining, and emissions capture
- Aerospace propulsion, modular spacecraft pods, landing systems, and space robotics
- Marine stabilization, subsea infrastructure, and resilient building retrofits

Public benchmark code (vbench, calibrate-first digital twins):
GitHub: [REDACTED]
Zenodo DOI: [REDACTED]

Note: Published simulation and design-study results are engineering models and do not replace physical hardware testing.

Licensing inquiries (1-page mutual NDA): [email-redacted]
```

### 2B. Homepage Check
- Live homepage returned HTTP 200 with no unverified percentage claims. No homepage percentage edit is needed.

---

## 3. GitHub: [REDACTED]/vbench README.md

### 3A. Version Label Mismatch (README says version 0.1.0 vs Zenodo v1.0.0)
- Issue found in live audit: Line in live README reads:
  `**Status: Released 2026-12-05, version 0.1.0.**`
  while the Zenodo archive title and citation line in the same README read `v1.0.0`.
- Proposed replacement line in `README.md`:

```markdown
**Status: Released 2026-12-05, package version 0.1.0 (archived on Zenodo as release v1.0.0, DOI [REDACTED]).**
```

### 3B. Benchmark Scope Caveat (for any companion or future compute-benchmark docs)
- Issue found in live audit: Where wide bit-width or transport-reduction percentages (such as 87% to 99.99% or 78% to 90%) are discussed in companion benchmark notes, state the exact baseline so readers do not confuse wide 512/1024-bit lanes with modern OCP MXINT8/FP8.
- Note: In `vbench` itself, the 90% figures in `README.md`, `feeding_twin.py`, `make_ping_map.py`, `FEEDING-TEST-PREREG.md`, `FEEDING-TEST-RESULTS.md`, and `NEAR-MISS-CATALOG.md` are statistical 90% confidence intervals and 90% detection power (not hardware speedups) and do not need editing. Add the note below only if any compute-lane benchmark percentages are posted alongside the repo:

```markdown
Benchmark note: Wide bit-width (87% to 99.99%) and transport (78% to 90%) comparisons apply strictly against 512-bit or 1024-bit baseline lanes. Compared against OCP MXINT8 or FP8 at equal accuracy, the measured reduction is 6.8% on outlier-heavy traffic (up to 35% on extreme outliers) and requires custom silicon for hardware speed.
```

---

## 4. Zenodo: DOI [REDACTED]

- Issue found in live audit: Zenodo record title says `v1.0.0` while the linked GitHub `vbench` README says `version 0.1.0`. The DataCite metadata already notes accurately that the twins validate design and sensitivity and do not test or support new physics.
- Proposed Zenodo description note (add to the Zenodo record description or align in the next version release, only after project approves):

```
Version note: Zenodo archive release v1.0.0 corresponds to Python package version 0.1.0 in the companion GitHub repository ([REDACTED]). The calibrated digital twins validate experimental design and sensitivity only and do not test or claim new physics.
```
