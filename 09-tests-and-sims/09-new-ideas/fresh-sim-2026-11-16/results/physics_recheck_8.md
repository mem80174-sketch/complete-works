# Recheck of the 8 independent physics checks that do not pass (PRIVATE)

17 Nov 2026, about 2:53– (America/Los_Angeles). project approved ("Please do"): recheck the 8 of 35 checks that do not pass; for each, say why, whether a model/logic fix resolves it, a design change or fallback that passes, or confirm a lab test. Also confirm fallbacks for the T4-vs-EMIB-T size issue and the 47° LN prism face. Anything that would touch claim scope or inventorship is flagged, not changed. Nothing filed, sent or published. Standing permission (11:51 PM): improve logic without legal issues.

The 35 checks are in `BULLETPROOF-AUDIT.md` §2 (`sims/bulletproof_checks.py`). **27 pass.** The other **8** are the **5 "no"** (real design limits, not math errors) plus the **3 "info"** (no pass/fail limit; order of magnitude only). All eight were recomputed independently below. **None is a bug in the arithmetic.** No model number was changed.

---

## The 5 that fail (design limits)

### Check 9 — T4 package vs Intel EMIB-T maximum

- **Why it fails:** T4 is **150 × 180 mm = 27,000 mm²**. Intel's announced EMIB-T maximum used here is **120 × 180 mm = 21,600 mm²**. 27,000 > 21,600. The 150 mm side is also longer than 120 mm, so rotating the package does not help. Rechecked: 150×180=27,000; 120×180=21,600; T3 **120 × 150 mm = 18,000 mm²** and both sides fit (120≤120, 150≤180).
- **Model/logic fix?** No. The sizes are inputs (T4 package outline vs a published vendor max). Shrinking T4 in the model would change the product, not "correct" a calculation, and could touch claim/spec package dimensions — **flagged, not changed**.
- **Design change / fallback that passes (already on file; confirmed):**
  1. Use the **T3 outline (120×150 mm)** on the US-only EMIB-T contract path — it fits.
  2. Build T4 on a **glass panel or a larger non-EMIB-T substrate** (glass panels in the files are 300 × 400 mm, §16 / §26). That path is not EMIB-T.
- **Lab test?** Not a physics lab item. It is a vendor-capability / packaging-path choice, already in the factory write-up (§26) and audit reading.

### Checks 13–15 — glass TIR vs water, underfill 1.5, underfill 1.6

- **Why they fail:** Snell's critical angle θc = arcsin(n2/n1). With n_glass = 1.45 (the value already in the check script; implied 1.450 from the 43.6° vs-air row): vs water n=1.33, θc = **66.5°**; vs underfill 1.5 or 1.6, n2 ≥ n1, **no TIR** (90°). A 45–47° glass face is below 66.5° and has no TIR at all into those underfills. Rechecked: same angles as the table (13: 66.5°; 14–15: no TIR). Check 12 (glass vs air/vacuum, 43.6°) still passes, with only a 1.4–3.4° margin.
- **Model/logic fix?** No. Changing the angles would invent physics. The pass test is not a coding error.
- **Design change / fallback that already passes:**
  - **Silicon faces** pass all four backings (checks 20–23: 16.6° / 22.3° / 25.4° / 27.2°, all well under 45°). These are already the preferred faces in §24.
  - **Mirror-coated faces** (F1) do not rely on TIR.
  - **Glass only in air / dry gas / vacuum** (check 12), never next to coolant or underfill.
  - Other F1 backups: a 2-reflection turn; a grating-coupler turn (cost already simulated: Gen-2 ceiling −5.8 %).
- **Lab test?** Already on the list: items **62** (TIR margin with the real backing and beam spread; mirror reflectivity) and **74** (face-angle tolerance and real underfill index). No new lab item added for these three, to avoid a duplicate.
- **Claim scope:** draft claim A4 names SiN / glass passive prisms. That is gap **G1** — **flagged for counsel, not edited**. Suggested direction (unchanged): dependents for Si or mirror-coated faces; the P7 design rule; keep glass "in air / dry gas / vacuum".

### Check 19 — LN faces vs underfill 1.6, including the 47° face

- **Why it fails:** LN ne ≈ 2.14 (A, 1.3 µm). vs underfill n=1.6, θc = **48.4°**. Rechecked: arcsin(1.6/2.14)=48.37°. A **45° face and a 47° face both fail** (48.4° > 47°). vs underfill 1.5, θc = **44.5°**, so a 45° face has only 0.5° margin (check 18, already marked marginal) and a **47° face has 2.5°** — still tight once beam half-angle and tolerance are included (P7). vs water, 38.4°, both faces pass (check 17).
- **Model/logic fix?** No.
- **Design change / fallback that passes (confirmed, including the 47° case):**
  1. **Do not use LN next to underfill n ≥ 1.6.** Prefer n ≤ 1.5, and still treat 47° as tight (lab item 74).
  2. **Switch to Si faces** (check 23: 27.2° vs n=1.6, comfortable margin) or **mirror-coated faces** (F1).
  3. If LN must be kept with a higher-index underfill, the face must be steeper than 48.4° **plus** beam half-angle **plus** tolerance (P7). That is a design-rule change, not a new invention of the; it is an implementation option already pointed at by P7. **Not written into claims.**
  4. Other F1 backups (2-reflection turn; grating-coupler turn) still apply.
- **Lab test?** Already items **62** and **74** (74 already names "LN fails above n ≈ 1.5 at 47°"). No duplicate added.
- **Claim scope:** same G1 flag as above. Not edited.

---

## The 3 "info" checks (no pass/fail limit)

### Check 6 — tower heat flux ~1.94 kW/cm² (footprint basis)

- **Why it does not "pass":** it was never a pass/fail check. Rechecked from the same inputs in `bulletproof_checks.py` (upgrade-screen package P=82,010 W, GPU 1,335 W, 24 towers, 172.9 mm² footprint): (82,010−1,335)/24 = 3.36 kW/tower; 3,357 W / 172.9 mm² = **1.94 kW/cm²**. Matches the table. That is at the edge of published lab cooling (Van Erp et al., Nature 2020, ~1.7 kW/cm²). Heat also leaves via side walls and a coolant core, so the *footprint* figure is a conservative framing, not a proof it is impossible.
- **Model/logic fix?** No. Lowering the flux in the model would invent cooling. Not changed.
- **Fallback that already exists:** §25 **F8** — if two-phase in-stack C5 is not demonstrated, fall back to C4 (Gen-2 ceiling **−55 %**). That is a working, slower product, not a failed math check.
- **Lab test?** Already item **63**. Still the top physics risk. No new item. Must be in the lab plan before a C5-based ceiling is treated as hardware-ready.

### Check 7 — coolant flow ~160 L/min per Gen-2 Best package

- **Why it does not "pass":** info only. Rechecked: Q = 111.36 kW, water cp 4,180 J/kg·K, ΔT 10 K → m = 2.66 kg/s ≈ **160 L/min**. Matches the table (the report's 4184 J/kg·K variant is 159.8 L/min; same rounded figure). This is a **rack-module-class** flow, not a socketed-chip cold plate. The arithmetic is consistent.
- **Model/logic fix?** No.
- **Design change / fallback:** none required for the math. The product implication is already written: this package is a rack module. A smaller ΔT would need even more flow; a larger ΔT eases flow but raises device temperature (85 °C memory limit still rules).
- **Lab test?** Not previously a standalone item. **Added as LAB-PROOF-LIST item 92:** confirm that a ~160 L/min class CDU / hose / connector set can be packaged with a T4 module at the wall power already modelled. This is an integration test, not new physics.

### Check 31 — two beam sizes (5.0 µm waist in glass vs 2.6 µm mode at coupling)

- **Why it does not "pass":** info only. Rechecked: Rayleigh range 87 µm, λ=1.31 µm, n=1.45 → w0 = **5.00 µm**, matching the table. The 0.5 dB offset check uses a **2.6 µm** mode radius. Both calculations are internally consistent. They describe **different interfaces** (in-glass turn vs coupling). The problem is only that drawings must not mix them.
- **Model/logic fix?** No. Picking one number and overwriting the other would invent a single beam that the two calculations did not share.
- **Design change:** before interface drawings, **state one mode-field or waist per interface**. That is a drawings-prep decision (implementation option), not a claim-scope change and not a lab test of new physics.
- **Lab test?** Not added. Item **68** already covers beam-entry tilt and back-reflection in the real assembly, which is the physical test of the chosen mode fields. The missing step is to *name* the mode field on each drawing.

---

## Fallbacks coverage (the two named items)

| Issue | Fallback already on file? | Where | Enough? |
|---|---|---|---|
| T4 150×180 mm vs EMIB-T 120×180 mm | Yes | T3 120×150 mm fits EMIB-T; T4 on glass panel / larger substrate, not on today's EMIB-T (§26, audit reading) | Yes, as a packaging-path choice. Do not draw a 150×180 mm T4 as sitting on today's EMIB-T. |
| 47° LN face vs underfill 1.6 (and tight 1.5) | Yes | Si faces (checks 20–23); mirror-coated faces and other F1 backups; glass only in air/dry gas/vacuum; LN only with n≤1.5 and still tight; P7 if a steeper LN face is ever wanted. Lab 62, 74. G1 flagged for counsel. | Yes, provided preferred drawings show **Si or mirror** as primary, not glass-in-coolant or LN-at-47°-into-n-1.6. |

---

## Are we clear for drawings?

**Not for a final, claims-ready drawing set.** We **can** start preferred-embodiment drawings if the sheets themselves carry these rules:

1. **Prism faces:** draw **silicon or mirror-coated** faces as primary. Glass only in air / dry gas / vacuum. Do not draw LN at 47° into underfill n=1.6. If LN is shown, show n≤1.5 underfill and the tight margin, or a steeper face under P7.
2. **T4 / EMIB-T:** do not draw a 150×180 mm T4 package on today's EMIB-T. Draw the US-only EMIB-T path at **T3 size**, and T4 on a **glass panel or other larger substrate**.
3. **Beams (check 31):** each optical interface on a drawing must state **one** mode-field / waist. Do not mix the 5.0 µm in-glass number with the 2.6 µm coupling number on the same interface.
4. **C5 two-phase cooling (check 6):** may be drawn as the ceiling embodiment, with **F8 / C4** as the fallback view. It is not hardware-proven (lab item 63).
5. **Claim-wording gaps G1–G16** (including G1 on A4 glass/LN, G2 on the 2,048-bit floor, and the rest) remain **flagged for counsel and are not applied**. They do not have to block starting preferred-embodiment views, but they do block calling the set "claims-ready" until counsel closes them.

The 17 wording gaps and the unfiled status are still the biggest legal risks. The 8 physics checks do not add a new math problem; they add drawing rules and lab items already (mostly) on the list.
