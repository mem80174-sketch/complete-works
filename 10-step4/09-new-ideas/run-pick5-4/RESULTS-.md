# RESULTS —: the picks registered; all 19 decisions recorded; B1 picked and drafted (PN-6); B table; full run

Sat Nov 28, 2026 (America/Los_Angeles). **Nothing was filed, sent, paid or contacted.** Drawings stay HELD. US only. All performance numbers are model-only with ASSUMED inputs. Sealed items are named by count only.

## 0. What you said and what was done
- **:** "Ok I'll pick [B1] now...." -> B1 is now **PN-6**; the 19 decisions are recorded as your answers; parts lists accepted in general; reminders logged.
- **:**  -> picks 1, 2, 4, 5 built; pick 3 logged only; the B table answers your question.

## 1. Your question: are the Bs in files to be filed?
**Only B1 (now PN-6) is a B item filed as its own draft.** Bench tests B1-B15 are checks, not filings (PN-3 quotes four of them as "test required"). The 53 category-B items are in no draft, on purpose (sealed, for the lawyer). B2 (recovered blade fiber) is parked: do not file; not claim-open as a product. PPA-20B, PN-5B and B1a/B1b are file or mode names already in files. Table: `btable/B-ITEMS-IN-FILES-TABLE-.pdf`.

## 2. The nine drafts
![drafts](chart-drafts-.png)

Counts (claims / independent / parts): PN-3 23/5/20; PN-4 96/30/58; PN-5A 43/25/37; PN-5B 43/25/37; PN-5C 23/13/21; PN-5D 43/25/37; **PN-6 21/5/27**; PN-1 80 claims and PN-2 14 claims are protected texts (addenda only). Every rebuilt draft passes the machine check (0 problems: every claim element ties to a numbered part; every part is in a sub-assembly, a step and a drawing item; no repeated numerals). **Fee: nine x $65 = $585 micro** (the certification); $1,170 small; $2,925 undiscounted.

## 3. All 19 decisions applied
`decisions/CLAIM-SCOPE-DECISIONS-.pdf`: all 19 marked the (verbatim). Flags: **A** PN-3 thin header reads 2-6 mm in the independent claim (the list approved said under 5 mm), the 2.5-4.5 mm kept as the dependent claim; **B** the 10 PN-4 and 28 PN-5 fourth parts are optional proposals on record not individually restated (flag for counsel and inventorship; USPTO guidance of Nov 28, 2025: AI is a tool, only a person who conceives the invention is an inventor); **C** nine provisionals, $585; **D** "looked good" read as accepting each default (item 10 stays NO).

## 4. B1 / PN-6 (steam-riser-preserving retrofit)
New standalone provisional (not inside PN-4: PN-4 already has ten independent families, the field differs, +$65). 21 claims, 5 independent (B1b staged apparatus, B1a whole-building, staged method, means backup, kit), 27 parts (1400-1452), 6 sub-assemblies, 10 ordered steps, 11 drawing items (drawings HELD). Fourth distinguishing parts: swing connection with interlock, leak-up gate, pilot-riser record. E-modes and domestic-hot-water options are dependents and labelled optional design choices (no standalone water heater existed in the files; heat-pump water heater add-on is public: US 11,506,420 B2, US 12,235,019 B2).
**Honest model numbers:** radiators need about 68 / 77 / 91 C supply for best / middle / worst oversize (vapor 0.29 / 0.42 / 0.74 bar absolute); heat-pump savings range from 0 percent to about 52 percent versus gas.
**Art verdict: NEAR.** Heat-pump plus partial vacuum is public (forum post Nov 2022; US 2011/0198406 A1; US 8,702,013 B2; US 11,131,465 B2; US 2007/0000267 A1). Only the combination looks open; obviousness risk is high; professional search needed.

## 5. Deep screens (free search; not an FTO opinion)
- **PN-1 claim 22: NEAR.** US 5,145,130; US 2026/0054859 A1; US 4,929,011; US 2018/0186479 A1; US 2017/0259946 A1; US 2023/0399129 A1; US 3,659,541 (ballast system filling water barriers as a radiation shield on a ship); NASA NTRS 20100033580 and NASA TOP2-197 are NASA pages, not patents.
- **PN-2 20B-2A: CROWDED/NEAR.** US 8,151,232 B2; US 2002/0184607 A1; US 6,910,196 B2; US 6,389,581 B1; US 6,832,362 B2 (repeater placement along paths in chip design).
- Checklist: **re-run TWO DAYS before the claims are filed or finalized**, naming PN-1 claim 22 and PN-2 20B-2A (`screen/PRE-FILING-RESCREEN-CHECKLIST-.pdf`).

## 6. Tools made
- **Bench recorder** (`STEP4-SIM-LIBRARY/bench_recorder.py`, sheet `bench/BENCH-RECORDER-SHEET-.pdf`): CSV in, ratios and pass/fail, fitted factors, re-runs the fin and header sweeps; self-test recovers 0.917 (true 0.92) and 1.397 (true 1.4).
- **Claim-to-part-to-drawing map:** 386 rows; exact for PN-3/4/5A-D/6; keyword-level (pointers, not proof) for PN-1 and PN-2.
- **Cheat sheet:** one page, nine provisionals, US only, intake only, no invention details, lawyer-later questions separate.

## 7. Honest correction (ladder)
Earlier text said C < M < P holds for every mode and that a measurement never changes it. Paired per mode: C < M in 264 of 264, **M < P in 239 of 264** (lowest P/M 0.883; 237 in the recorder's flat-header baseline) because the model heat flux saturates at high head; a P pump can be throttled to M. Corrected in the PN-3 text, RESULTS and MANIFOLD of (errata with backups), the bench sheet and the test. Bench test B15 decides. `ERRATA-.md`.

## 8. Full run
2,418 items, 5,844,306 ordered pairs, 0 skipped; 2,689 messages checked (and  coverage 1.0); registry 687 sims (+12); tests **299/299**; needs_sim **0**. Checksums: see end log (54/54 and 132/132).

## 9. Open items
- The OK on the optional fourth parts and on the PN-6 design; flag A (5 vs 6 mm); counsel on inventorship.
- Export review before any foreign filing (PN-5A/B/C first).
- Micro-entity certification (the).
- Gap: C1, C6, C2+C3 and the hypocaust coupling are in no numbered draft (suggested PN-7; not built).
- Bench tests B1-B15 not run; professional search for PN-6; drawings HELD; counsel Dec 7 is intake only; grace period about Sep 29, 2027.
- Planner (R1) not built: build when filing dates exist.
