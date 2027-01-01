# Portfolio Number Audit Report (Secret-Free Summary for project)

Prepared: Friday, December 18, 2026 (America/Los_Angeles)
Status: Read-only audit complete. Zero existing packets, filed archives, receipts, paused packets, or sealed files were changed, moved, renamed, or deleted. Nothing was submitted, signed, paid, emailed, or uploaded.
Sealed protection: All sealed processes, recipes, formulations, and mechanisms remain strictly sealed. Where a later sealed simulation produced a better performance number, only the modeled result number is listed below, with no sealed detail behind it. All nuclear mechanisms and details are excluded.

---

## 1. Files Audited (Counts by Category)

- **Filed provisional applications:** 37 of 37 located and scanned (34 filed Nov 23-Dec 1, 2026; 3 filed Dec 11-14, 2026: 64/218,343, 64/218,617, 64/219,979).
- **Active unfiled packets (for filing):** 4 packets checked in full (MYSTERIUM-BUNDLE-001 at 86 sheets, MYSTERIUM-Q4K-001 at 23 sheets, MYSTERIUM-DOME-001 at 19 sheets, MYSTERIUM-SEACITY-001 at 30 sheets) -- specifications, drawings, claims drafts, checklists, and local audit files.
- **Paused provisional packets (held for counsel review):** 15 packets checked read-only (3 filed follow-ons, 6 legacy topic bundles, 6 standalone/follow-on packets). Listed separately below; untouched.
- **Nonprovisional drafts:** 7 drafts checked (NP-1 through NP-7).
- **Open simulation runs:** 8 primary Dec 10-17 run folders checked (including Quantum Round 2 , Domes , All-Against-All , STEP4-SUPER-COMBINE-2026-12-17, and REAL-RESULTS-VS-PACKETS-DEC10).
- **Sealed private runs:** 3 primary Dec 17 sealed run folders checked (including run-step4-sealed-quantum-dome- and STEP4-SEALED-HYBRIDS-2026-12-17).
- **Nuclear private folder:** 156 files checked for JSON integrity only (0 assertion or NaN errors found; zero nuclear details reported).

---

## 2. Best Modeled Results for Quantum and Dome Metrics (Worst / Middle / Best)

All performance numbers below are modeled simulation results ([MODELED]), not lab bench measurements.

| Metric | Currently in Unfiled Packets (W / M / B) | Best Modeled Result (W / M / B) | Latest Source (Generic Label & Date) | Safe to Add Number Only (No Secret)? |
|---|---|---|---|---|
| Two-photon loop survival | 95.51% / 96.84% / 97.43% | **98.21% / 99.13% / 99.60%** | Private sealed quantum/dome run  | Yes |
| Waveguide optical loss per pass | 0.0464 dB/pass (middle) | **0.052 / 0.036 / 0.024 dB/pass** | Private sealed quantum/dome run  | Yes |
| Photon extraction / collection | 83.06% / 92.11% / 96.03% | **85.92% / 93.63% / 96.77%** total usable (84.06% / 91.57% / 94.54% primary + 1.86% / 2.05% / 2.24% side herald) | Private sealed quantum/dome run  | Yes (distinguish primary vs total usable) |
| 4 K entanglement rate | 79,105.36 / 98,639.56 / 107,863.22 Hz | **80,529.26 / 101,993.31 / 113,472.11 Hz** | Private sealed quantum/dome run  | Yes |
| T2 coherence multiplier (Q-FADING-NOISE-1) | 2.0409x / 6.1285x / 18.9846x | **2.22x / 6.85x / 20.4x** | Private sealed quantum/dome run  | Yes |
| 4 K warm-stage delta-T reduction | 4.4 K baseline | **36.11% / 60.0% / 75.0%** (2.811 / 1.76 / 1.10 K) | Private sealed quantum/dome run  | Yes |
| Cryo passive vibration damping | 72.49%-76.15% (open foam) | **86.0% / 91.5% / 95.5%** | Private sealed quantum/dome run  | Yes |
| 4 K parasitic thermal leak | Not listed | **0.28 / 0.13 / 0.055 mW** | Private sealed quantum/dome run  | Yes |
| Mandatory tamper key-erase latency | Not listed | **185.0 / 92.0 / 48.0 ns** | Private sealed quantum/dome run  | Yes |
| Parity entry gate & 3-lane router | Setup A: 100% thru, -47.61% sw; Setup B: 100% thru, -11.97% sw; 3-lane: 100% thru, -81.99% sw | Same (open Round 2 is latest) | Open Quantum Round 2 run  | Already open |
| 9-Barrel (3x3) Para-Shotty QEC decoder | d=5,7: 100.00% Tier-1 hit, 3.5506 ns; d=9: 99.9996% hit, 3.5509 ns; 58% recycle | Same (open Round 2 is latest) | Open Quantum Round 2 run  | Already open |
| Hex Color-Code T-gate factory (d=5) | 352 qubits (-34.69%), 38 cycles (-30.91%), -54.88% spacetime volume | Same (open Round 2 is latest) | Open Quantum Round 2 run  | Already open |
| Inter-dome optical backbone (150 m hop) | 68.0 / 86.0 / 94.0 Gbps | **72.0 / 89.5 / 96.5 Gbps** | Private sealed quantum/dome run  | Yes |
| Dome LEO FSO link margin | +30.002 dB mid / +36.757 dB best (open) | **+14.9 / +31.4 / +34.8 dB** (different link conditions) | Private sealed quantum/dome run  | Yes (state conditions) |
| Dome thermal storage round-trip efficiency | Not listed | **78.0% / 85.0% / 91.0%** | Private sealed quantum/dome run  | Yes |

---

## 3. Real Errors Found (Must Fix in Unfiled Packets / Local Summaries)

1. **100x to 1000x RF Drive Heat Error in MYSTERIUM-BUNDLE-001 and MYSTERIUM-Q4K-001 (ERROR):**
   - Where: MYSTERIUM-BUNDLE-001 Parts Table item 1320 (lines 120, 853) and paragraph [0040] (line 190); MYSTERIUM-Q4K-001 Parts Table item 320 (line 102) and paragraph [0036] (line 172).
   - What it says now: '8.10 mW peak / 0.00810 mW pulsed' (table) and '8.10 mW continuous / 0.00810 mW pulsed RF heat at 0.1% photon-gate duty cycle' (prose).
   - Why it is wrong: In the simulation code (V_pi = 9.000 V into 50 ohms), continuous/peak RF power is 9^2 / (2 * 50) = 0.810 W = 810 mW, and 8.10 mW is ALREADY the pulsed average RF heat at 1% duty cycle (810 mW * 0.01). The spec misread 8.10 mW as peak/continuous and divided by 1000 a second time to get 0.00810 mW.
   - Fix: Replace with **810 mW peak/continuous RF drive power [DERIVED] and 8.10 mW pulsed average RF heat at 1% photon-gate duty cycle (or 0.810 mW at 0.1% duty cycle) [MODELED]**.

2. **Diamond Critical Angle Math Mismatch in MYSTERIUM-BUNDLE-001 and MYSTERIUM-Q4K-001 (ERROR):**
   - Where: MYSTERIUM-BUNDLE-001 lines 37, 97, 174, 830, 1049; MYSTERIUM-Q4K-001 lines 19, 79, 156.
   - What it says now: n = 2.417, critical angle theta_c = 24.4408 deg [PUBLISHED].
   - Why it is wrong: Exact Snell's law arcsin(1 / 2.417) equals **24.4397 deg** (as computed in the Round 2 simulation JSON), whereas 24.4408 deg corresponds to n = 2.4169.
   - Fix: Change 24.4408 deg to **24.4397 deg** (or approx. 24.44 deg) tagged [DERIVED].

3. **Hardcoded Wrong Number in Sealed Safe Summary (ERROR, sealed folder only):**
   - Where: trade-secrets-private/run-step4-sealed-quantum-dome-/SAFE-SUMMARY-SEALED-.md.
   - What it says now: '98.76% to 99.60% 2-photon survival'.
   - Actual simulation result: **98.21% worst / 99.13% middle / 99.60% best** (98.76% was accidentally hardcoded in the summary generator script).

4. **Non-Monotonic Solar Weave Result in Sealed Dome Sim 3 (MODEL QUIRK, sealed folder only):**
   - Where: trade-secrets-private/run-step4-sealed-quantum-dome-/step4/SIM-RESULTS-SEALED-QUANTUM-DOME-.json.
   - What it says: Effective average solar weave power is **140.43 kW (worst)** vs **139.82 kW (middle)** because the middle case routed a larger share through thermal storage losses than the worst case. Flagged so that number is not quoted out of context.

5. **Stale Local Audit Files in MYSTERIUM-BUNDLE-001 (INCONSISTENT):**
   - Where: MYSTERIUM-BUNDLE-001/AUDIT-REPORT-MYSTERIUM-BUNDLE-001.txt and FULL-AUDIT-MYSTERIUM-BUNDLE-001.md.
   - What they say: '71 total sheets (49p spec + 22p drawings)' and '200 numerals'.
   - Actual current PDFs: **86 total sheets (61p spec + 25p drawings, including FIG. 17A, 17B, 17C)** and **203 numerals**.

---

## 4. Exact Proposed Corrections & Additions for Unfiled Packets Intended for Filing

Applying all items below to **MYSTERIUM-BUNDLE-001** (86 sheets) keeps it comfortably under 100 sheets at the flat $65.00 micro-entity fee, with zero sealed secrets disclosed:

1. **Fix RF drive heat error (C1)** in MYSTERIUM-BUNDLE-001 (and MYSTERIUM-Q4K-001): 810 mW peak/continuous [DERIVED] / 8.10 mW pulsed at 1% duty cycle [MODELED] (replacing 8.10 mW / 0.00810 mW).
2. **Fix diamond critical angle (C2)** in MYSTERIUM-BUNDLE-001 (and MYSTERIUM-Q4K-001): 24.4397 deg [DERIVED] for n = 2.417 (replacing 24.4408 deg).
3. **Add updated two-photon survival & waveguide loss (C3)** to MYSTERIUM-BUNDLE-001 & MYSTERIUM-Q4K-001 specs and **Drawing Sheet 3 (FIG. 3)**: keep open baseline (96.84%, 0.0464 dB/pass) and add modeled low-loss envelope **0.052 / 0.036 / 0.024 dB/pass** and **98.21% / 99.13% / 99.60%** two-photon loop survival (numbers only; no sealed process). Update FIG. 3 callouts to show '96.84% OPEN / 99.13% LOW-LOSS 2-PH' and '0.0464 -> 0.036 dB/pass MID'.
4. **Add updated photon extraction range (C4)** to MYSTERIUM-BUNDLE-001 & MYSTERIUM-Q4K-001 specs and **Drawing Sheet 2 (FIG. 2)**: keep open baseline (92.11% middle) and add modeled total usable bounce-mapped extraction **85.92% / 93.63% / 96.77%** (84.06% / 91.57% / 94.54% primary + 1.86% / 2.05% / 2.24% side herald). Update FIG. 2 callout to show '92.11% OPEN / 93.63% TOTAL USABLE MID'.
5. **Add updated 4 K entanglement rate (C5)** to MYSTERIUM-BUNDLE-001 & MYSTERIUM-Q4K-001 specs: keep open baseline (98,639.56 Hz middle) and add **80,529.26 / 101,993.31 / 113,472.11 Hz** modeled envelope (numbers only).
6. **Add updated T2 coherence multiplier (C6)** to MYSTERIUM-BUNDLE-001 & MYSTERIUM-Q4K-001 specs and **Drawing Sheet 5 (FIG. 5)**: keep open baseline (6.1285x middle) and add **2.22x / 6.85x / 20.4x** modeled envelope. Update FIG. 5 callout to show '6.13x OPEN / 6.85x ENHANCED T2'.
7. **Add missing modeled cryogenic thermal/vibration and tamper zeroization envelopes (C7)** to MYSTERIUM-BUNDLE-001 & MYSTERIUM-Q4K-001 specs: warm-stage delta-T reduction **36.11% / 60.0% / 75.0%**, passive vibration damping **86.0% / 91.5% / 95.5%**, 4 K leak **0.28 / 0.13 / 0.055 mW**, mandatory tamper key-zeroization **185.0 / 92.0 / 48.0 ns** (numbers only; no sealed details).
8. **Add updated inter-dome backbone & thermal storage efficiency (C8)** to MYSTERIUM-BUNDLE-001 Part II & MYSTERIUM-DOME-001 spec and **Drawing Sheet 11 (BUNDLE) / Sheet 5 (DOME)**: keep open baseline (86.0 Gbps middle) and add **72.0 / 89.5 / 96.5 Gbps** inter-dome backbone, **78.0% / 85.0% / 91.0%** thermal storage round-trip efficiency, and **+14.9 / +31.4 / +34.8 dB** LEO FSO margin under modeled conditions. Update drawing label to '86-89.5 Gbps HOP'.
9. **Refresh stale local audit files (C9)** in MYSTERIUM-BUNDLE-001 so they reflect the actual 86+ sheet count and 203 numerals after updates.
10. **Note on standalone MYSTERIUM-SEACITY-001 (C10):** MYSTERIUM-BUNDLE-001 Part III already includes FIG. 17A (farm version), FIG. 17B (regular version without a city), and FIG. 17C (buried version with optional dome), which are absent from standalone MYSTERIUM-SEACITY-001. No action needed if filing MYSTERIUM-BUNDLE-001 as the combined packet.

---

## 5. Separate Findings for the 15 Paused Provisional Packets (Held for Counsel - Untouched)

- filed-follow-on-fixes-2026-12-17/README.md lists outdated sheet counts (91 / 98 / 98); actual PDFs on disk are **94 / 90 / 92 sheets** (with 8-sheet drawings already added to FS1519 and PN8-343).
- mysterium-syl-gpu-001-2026-12-17 shows open modeled store-feed throughput 2.20032 / 2.612736 / 2.97864 TB/s and containment 0.9997 / 0.9999616 / 0.9999964; later Dec 17 sealed modeling reached **2.304 / 2.7144 / 3.0351 TB/s** and **0.999952 / 0.99999296 / 0.9999994** containment.
- MYSTERIUM-HX6-002 is 220 sheets and was already split into MYSTERIUM-HX6-002A (88 sheets) and MYSTERIUM-HX6-002B (97 sheets).
- None of the 15 paused packets were modified.

---

## 6. Separate Findings for the 37 Filed Provisional Applications (Cannot Be Edited)

- Zero filed applications contain the new 4 K Quantum Computing metrics (PPA-18 and PPA-20A/B/C mention quantum racks/cores only in passing).
- PN-4 (64/209,213) reports link rates in **Tb/s** (terabits/s: 10.8 Tb/s, 26.86 Tb/s), distinct from newer compute-feed specs in **TB/s** (terabytes/s: 3.20 TB/s = 25.6 Tb/s) -- different unit, not an error.
- PN-8E1 (64/209,409), PN-9A (64/210,233), and JX-PPA-065-CATCHUP (64/218,617) carry earlier containment fractions (0.993 to 0.9997) that were later improved in Dec 17 modeling (0.999595 open middle / 0.99999296 sealed middle). Filed originals cannot be altered; any update belongs only in a future unfiled follow-on.
