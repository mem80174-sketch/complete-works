# RESULTS —: picks 1-5; US only; prior-art screen; narrowed claims; PN-5 split; full run

Sat Nov 28, 2026 (America/Los_Angeles). **Nothing was filed, sent, paid or contacted.** Drawing production stays HELD. All performance numbers are model-only with ASSUMED inputs (pump classes C 2 / M 10 / P 50 kPa, loss coefficients). All narrowing text is optional and needs the OK. The prior-art screen is a free web search: not an FTO opinion, not a status or expiry check, and it cannot see unpublished applications.

## 0. What you decided  and what was done
- **US only for now:** every draft says so; all licence kinds and all three territory variants stay as modes (792 modes / 4,752 offerings / 14,256 variants; twins 504). Foreign filing later, through the lawyer and buyers.
- **7 names accepted** (732, 734, 792, 800, 802, 824, 828; changeable). **Parts lists accepted.**
- **48 and 60 were an issue** (one numeral, one part) and were fixed: 48A tray processor, 48B load-retention device, 48C distribution piping; 60A care space, 60B closed cooling loop, 60C tool-staging hall. Filed sheets are not edited; a key is in the PN-2 appendix.
- **Claims narrowed** after a real prior-art screen; **PN-5 split into four**; **picks 1-5 built** (below).

## 1. Full run
2,401 items, 5,762,400 ordered pairs, 0 skipped, 0 missing; 2,687 messages checked (mean coverage 0.982; 36 older flagged;  and  1.0); 512 new knobs; needs_sim **0**. Registry 675 sims (+12); tests **284/284** (270 + 14 in). Checksums 54/54 and 132/132 at start (see end log).

## 2. Prior-art screen (all drafts, claim by claim)
56 items: **NEAR 32, CROWDED 22, OPEN 2.** Named patents with links in `screen/PRIOR-ART-CLAIM-SCREEN-.pdf`. Key art: US 7,353,859 (thin manifolds 0.5-2 mm), US 5,983,997 (fin geometry from the pump curve), US 7,038,433 (ideal-diode OR-ing), US 11,190,293, US 8,355,635, US 2026/0297998, EP 4818013, US 8,872,366, US 2024/0011631, US 9,493,046, US 8,733,813, US 5,795,356, US 12,671,589. Not reached: PN-1 claim 22 and PN-2 20B-2A.

![screen](chart-screen.png)

## 3. What changed in the claims

| Draft | Change |
|---|---|
| PN-1 (protected text) | Addendum: keep the road-legal and park-and-level limits (not the broad fallback); the one-action token needs the undo store; flying units then do work. Claim 22 unscreened. |
| PN-2 (protected text) | Appendix: lead on cone / inner door / index member / catch; recycle unit at a loss node; 48/60 key. |
| PN-3 fin block | Claim 1 needs a mode table keyed by liquid class AND pump class; default shapes claim; thin header "wider than 2 mm and not wider than 6 mm" (was "under 5 mm"; manifold v3), dependent about 3 to 5 mm; hybrid limited to about 1 kPa, 5 kPa fallback as dependent; claim numbering fixed. 20 parts, 23 claims, 5 independent. |
| PN-4 improvements | Each independent claim has a 4th distinguishing part and a "wherein" limitation (10 families); six crowded families (F5, F7, F9, F14, F15, F16) became dependent features. Independent families 16 to 10. 58 parts, 96 claims, 30 independent (10 apparatus, 10 method, 10 means). |
| PN-5 twins | All 28 got a 4th part and limitation; split into A-D (below). |

Broader earlier wording is kept only as reserve wording in the notes. Every draft passes the machine check: every claim element ties to a numbered part, every part is in a sub-assembly, a step and a drawing item, no repeated numerals (0 problems).

![drafts](chart-drafts.png)

## 4. Drafts and filing-ready status (all content-ready; drawings HELD; none filed)

| Draft | Size | Est. sheets | Status |
|---|---|---|---|
| PN-1 | PPA-19 v2 (existing) + narrowing addendum (1 p) | 64 pp + 1 | ready for review; addendum claims need the OK |
| PN-2 | PPA-20 combined set | **77** (under the 100-sheet size-fee line) | assembled; narrowing appendix needs the OK |
| PN-3 | 20 parts, 23 claims, 10 drawing items | 4 pp text + 10 drawing sheets (compact print; est. under 30 at 400 words per page) | ready; claim scope per decision list |
| PN-4 | 58 parts, 96 claims, 16 drawing items | 8 pp text + 16 drawing sheets (compact print; est. under 40 at 400 words per page) | ready; 4th parts need the OK |
| PN-5A water, waste, protective works | 8 systems, 37 parts, 43 claims, 9 drawing items | 22 | ready; export review first |
| PN-5B remote power and fuel | 8 systems, 37 parts, 43 claims, 9 drawing items | 22 | ready; export review first |
| PN-5C space services | 4 systems, 21 parts, 23 claims, 5 drawing items | 13 | ready; export review first |
| PN-5D logistics, vehicles, methods | 8 systems, 37 parts, 43 claims, 9 drawing items | 22 | ready |

Fees: 8 x $65 micro = **$520** ($130 small / $325 undiscounted each; 37 CFR 1.16(d)); micro status needs the certification. Sheet counts for PN-3 to PN-5 are estimates; all are far under the 100-sheet size-fee line.

## 5. Picks 1-5
1. **Bench checklist B1-B15:** one landscape page with tick boxes, plain actions and pass rules (`bench/`). B11 (manifold) matters most.
2. **Claim-scope decision list:** 19 yes/no items with defaults, plain language (`decisions/`).
3. **PN-5 split:** four drafts, 4 x $65 = $260 instead of $65; reduces restriction risk (`split/`).
4. **Government outline (no prices):** a class, not a tier; procurement paths, 7 counsel questions, what a government buyer sees (`gov/`).
5. **Manifold v3:** finer grid (2 to 6 mm in 0.5 mm steps) and worst-channel objective over 792 modes. The best flat header is 2 to 6 mm in 80 % of modes (96 % up to 10 mm). The worst-channel pick changes the best header in 86 modes (best +2.1 % worst-channel flux, at most 0.4 % cost in mean flux); channel spread is under 1 % in the median mode; the tree never wins at the 0.10 m block; C < M < P holds. See `manifold3/MANIFOLD-V3-.pdf`.

## 6. What can still improve
- Bench tests B1-B15 (B11 first) to replace the ASSUMED coefficients; re-run the sweeps with measured values.
- Screen PN-1 claim 22 and PN-2 20B-2A; a proper search and legal-status check by counsel before any nonprovisional.
- The OK or edits on the 28 proposed fourth parts and the decision list defaults.
- Tree manifold on wider blocks was not re-run (v2 result unchanged).
- Draw the held figures and assembly drawings when "get all ready to file".
- Five new optional ideas are in `sealed/SEALED-.md` (numbered SC--1..5; not shown here; not the until picked).

## 7. Open items
The OK on claim scope (decision list) and the optional fourth parts; export review for PN-5A/B/C; micro-entity certification; bench tests B1-B15; unscreened PN-1 claim 22 and PN-2 20B-2A; drawing production HELD; counsel Dec 7 is intake only; US grace period runs to about Sep 29, 2027. Nothing is filed.


---
## ERRATA (added Sat Nov 28, 2026, run): tier ladder wording
Earlier text in this run said or implied that the tier order C < M < P holds for the model heat flux in every mode, and that a measured value never changes it. **Corrected result (paired per mode, 264 mode triples):** C is below M in 264 of 264; M is below P in 239 of 264 (lowest P/M ratio 0.883) (a second run, the recorder's own flat-header baseline, gives 237 of 264; both show the same effect). The 25 exceptions are modes where the model heat flux saturates at high head (a cap on the heat the liquid can carry), so more head adds nothing and the forced full head costs a little. A P-class pump can be throttled to the M head, so P is never worse in use and the effective ladder holds. The pump classes are ordered by head (2, 10, 50 kPa, ASSUMED), not by guaranteed heat flux. **A measurement can change this; bench test B15 decides.** The earlier per-fluid-mean statement was not wrong on average, only too strong per mode. All other numbers in this file are unchanged.
