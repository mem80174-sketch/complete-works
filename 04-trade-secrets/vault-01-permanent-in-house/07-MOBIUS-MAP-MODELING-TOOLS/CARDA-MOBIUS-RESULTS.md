# Card A — Möbius maps for the prism / light work (draft #387 test)

.. Row #387 was NOT added to the master. Nothing filed, sent, paid or contacted.

**The words :** "?"
**The answer on the card :** "." (logged verbatim backed up first)

## What was run
The same full combine as the run (all 386 rows, all knobs, mats, private pointers named only, 0 pairs skipped, shared loader, hub-fair scorer), three times:
- **BASE:** no Möbius item at all (2,603 items).
- **A, standalone:** draft #387 as its own item, knob HMOBIUS1, plus PUBLIC PMOBIUS1 (2,605 items).
- **B, modelling tool:** no standalone item; the Möbius tool is attached as a mode to the prism/light rows #7, #218, #19, #10, #9, #38, #12, #57, #77, #187, #155, #156 (2,604 items).
Folders: A/, B/, BASE/ (each has its own CARDA-DUMP.json).

## Sims and tests (worst / mid / best; real equations, paraxial only)
- Composition test: one composed 2×2 map vs element-by-element for 3 / 10 / 100 elements: relative error 1.4e-16 / 2.3e-16 / 4.5e-16 (derived). The math is exact, so the tool is sound.
- Sweep cost (derived): re-evaluating a beam through a chain of N elements costs N steps one by one, or 1 once the chain is composed: 3x / 10x / 100x fewer steps for 3 / 10 / 100 elements.
- Limits: no aberrations, dispersion or loss (needs_sim). No speed or accuracy figure is claimed for a real build.

## Comparison
| | A: standalone item | B: tool on prism rows |
|---|---|---|
| Combine score of the item itself | median: 51st percentile of all items; 2,552 non-zero partners | n/a (no item) |
| Best partners | #285 eye-like sensing, #261 stripped path, #275 bait layer, system cooling, #318 | n/a |
| Rows that list it in their own top 10 | **0** | n/a |
| Prism rows (122 found) whose top 10 changed | 118, but mostly shuffles from the added item | 117 |
| Total score lift on prism rows vs BASE | +264 (mean +2.2 per row) | +4,351 (mean +35.7 per row) |
| Rows #7 and #218 | +2 / +3 (#218 gains #231 in its top 10) | +4 / +4 |
| Rows #19 and #10 | +1.3 each, no top-10 change | **+544 each**, ten new top-10 partners (#285, system cooling, the new #386 shaper, lane rows, new fibre, size) |
| Overall top-10 concentration | 0.163 (BASE 0.162) | 0.163; no hub above 40% |

Reading: B scores better, but caution. Part of B's lift is tag overlap from the words added to those rows ("light, lens, path, model"), so it shows where the tool would plug in, not measured gain. Even so, the standalone item never ranks in anyone's top 10, while as a tool it moves #19 and #10 clearly.

## Does it stand alone?
No. It is a modelling method that works only through the prism and light items. The Möbius transformation (1855) and ABCD / q-parameter beam optics are PUBLIC (PMOBIUS1). The part is the direction to apply it to the prism chains, which is a design-method use, not a device.

## Filing worth / what counsel decides
- Separately filing-worthy: unlikely. Generic math applied to optics chains is weak patent subject matter and the public optics literature already composes ABCD matrices.
- Likely just covered: the prism rows (#7, #218) and any filed prism text, as a design method. Counsel would decide: (1) whether a design-method line is worth adding to a later prism packet; (2) whether it is better kept as an unpublished internal tool (trade secret) than disclosed.

## Result
**B (tool under the prism rows) scored better.** Draft #387 is not recommended as a separate row; keep HMOBIUS1 as a mode on #7, #218 and the prism/light rows. The decision; nothing changed in the master.
