# RESULTS —: FULL EVERYTHING-SINCE-DAY-ONE run (Sat Nov 28, 2026, started)
Owner: the project (sole inventor). Free screen only, NOT a paid FTO or legal opinion. Nothing filed, sent, paid, ordered, unsealed or contacted. Every number is worst / mid / best; inputs marked ASSUMED are assumptions; every physics result needs a bench test. No over-unity: ricochet and looping only move or lose energy (round-trip eta^2, e^2 per bounce); light only loses.

## 1. What happened (order followed)
1. The verbatim.. logged FIRST: -> 9,682 lines, with backup `WORDS-MASTER.txt.bak-20261128-101914-pre--`.
2. Checksums verified at START (54/54 protected + 132/132 packets, identical to the previous end log) and BACKUP-START tgz taken.
3. The picks registered: all 8 SC--1..8 (PICK--1..8, with extras) and all 6 SC--1..6 (PICK--1..6; see caveat 3 in section 9). 25 new the knobs for - extras, plus 8 new sealed choices SC--1..8.
4. 19 new sims in the shared library, all with worst / mid / best; 17 new tests; 193/193 pass.
5. FULL combine rerun from day one: 2,265 items, 5,127,960 ordered pairs both ways, 0 skipped, 0 missing; needs_sim = 0; every PICK key served.
6. Free deep prior-art screen with named patents and links (`PRIOR-ART-CLAIM-SCREEN-.md`).
7. counsel list updated (3 keepers as ONE bundle; free CLA LRIS; no paid search).

## 2. Headline answers
**Half-pipe / closed tunnel / almost-closed rail: does it hold the whole stack and enable sky-fill? YES, with thresholds.**
- Hold of the whole stack: 0.354 g (ledge reaching only the lower layers) / 1.73 g (wall to the top carrier at a 60 deg contact) / 3.73 g (75 deg), beyond which the wall strength, not geometry, limits (bench).
- THRESHOLD: the wall must reach the TOP carrier. Wall top needed for the whole stack: 3 layers 1.91 D, 5 layers 3.33 D, 8 layers 5.45 D, 12 layers 8.28 D (D = carrier diameter); for >= 1 g at 5 layers 2.98 D. Each extra layer adds 0.71 D.
- Forms: a half-pipe (open top) holds sideways, not lift-out; a flat ceiling duct or closed round tunnel also stops lift-out; an almost-closed slotted tunnel keeps >= 90 % of the hold when slots are <= 0.44 D wide (never >= 0.95 D). A round tunnel holds 66 % of the carriers of a square duct of the same width (6 D: 29 vs 44 per D of length).
- SKY-FILL (carriers per D of length vs the plain 4+1 stack, 4 D wide, 18 per D): 1.56x (6 D duct, weak shell crush ratio 20) / 2.56x (10 D, ratio 100) / 3.72x (14 D, ratio 500), because the empty headroom is used. Throughput gain needs the lanes/doors to feed and drain every layer.
- HEAT is the other limit: max heat per carrier for dT <= 40 K = 0.035 W (closed round wall, still air) / 0.068 W (30 % slotted wall, finned) / 0.195 W (half-pipe, forced air). Venting through 30 % slots lifts the outside film coefficient only about 30 % (5.0 -> 6.5 W/m2K); the OUTSIDE film (fins, forced air) decides. 1,450 carriers per metre in a closed round tunnel at 6 D. Heat per carrier is unknown and NOT invented: these are the thresholds the real carrier must meet.

**Big + small beam / pulse-burst-constant light trick + coatings, dimples, prism: does it move the OPEN absolute throughput toward CLOSED? PARTLY: the light side is now a bounded band, the carrier side is still OPEN.**
- Big + small helps ONLY through pointing: a big pilot beam steers the small beams, lifting the mid case 5.39 -> 9.74 Tb/s (x1.81, coupling 0.47 -> 0.92) after giving 8 % of the area to the pilot. With no loop (gain 1) it is just lost area; the worst case stays the old best mode (0.009 Tb/s). Best case 649 Tb/s (D 50 mm, hop 1 m, jitter 0.1 mrad, loop gain 10; all ASSUMED).
- Constant vs burst vs short pulse does NOT raise throughput (lanes are bandwidth-limited, 51.2 Gb/s per lane electronics vs a 71,710 Gb/s photon budget at mid); burst cuts laser-on energy per delivered bit to 0.33x of constant at 30 % traffic; a short RZ pulse costs capacity (12.8 Gb/s). All three kept as modes.
- Prism WDM x11 wavelengths at mid; the pure diffraction x dispersion ceiling is 0 / 107 / 23,700 Tb/s and is NOT deliverable; one laser, modulator and detector per beam-wavelength caps the DEVICE-limited figure at 0.009 / 43.3 / 973 Tb/s (100 / 1,000 / 10,000 devices ASSUMED).
- Reflect coatings and prisms are for BENDS, not for the straight shot (a straight beam never touches the wall). Three elbows keep 0.857 (mirror, R 0.95) / 0.970 (R 0.99) / 0.988 (AR prism 0.2 %) vs 0.78 for an UNCOATED prism: AR + prism is the lossless elbow. A tunnel wall beside light lanes should be ABSORBING black; mirror lining only on elbows.
- Dimples filled with a clear gel are MICROLENSES: a 1.0 mm wide, 0.1 mm deep pit has f = 13.0 / 4.33 / 2.6 mm (fill index 1.50 / 1.70 / 1.90 in a 1.40 substrate). Filled with PCM the same pits buffer 5.4-9.0 kJ/m2 of wall (a transient buffer only). Dimples on the carriers cut drag x0.53 only inside a Reynolds window (20 mm carrier in air: 30-225 m/s); below that nothing, above that a smooth sphere is better (dimples x2.5 worse); in a closed tunnel with a train of carriers the air piston effect dominates, so venting or a partial vacuum matters more.
- ABSOLUTE throughput verdict: LIGHT SIDE bounded (9.7 Tb/s mid before WDM, vs 5.39 last run; device-limited 43 Tb/s mid). CARRIER SIDE still OPEN: 900 carriers per metre (4 D x 4 D duct) x speed v = 900 / 4,500 / 18,000 carriers/s at v = 1 / 5 / 20 m/s (ASSUMED), payload per carrier unknown and NOT invented. Combined absolute throughput stays OPEN, now reduced to two unknowns (carrier speed, payload per carrier) plus one bench alignment test. RELATIVE throughput stays CLOSED (no capacity multiplier from the area split; ricochet adds nothing).

**Is ricochet necessary? NO where the aim budget is met.** Hop landing with NO wall and NO ricochet: 0.066 (3 m hop, 20 mrad) / 0.954 (1 m, 5 mrad) / 1.00 (0.3 m, 1 mrad). Even in the worst case only 38 % of carriers miss the wall entirely, so the wall redirects the other 62 % and the estimate rises to about 0.22, but at ~1 bounce per hop it cannot settle anything (settling needs 2-23 bounces = 6 / 18 / 69 m of guided length at e = 0.5 / 0.8 / 0.95). So ricochet = containment and last-resort catcher, never energy. Hop speed for a 1 m arc at 45 deg: 3.1 m/s (0.45 s); keeping the cup hit needs speed within +/- 0.5 % at 1 m. Both modes (catcher, off) kept.

## 3. Verdict on the 3 keeper candidates (all three go to counsel as ONE bundle)
| Candidate | Verdict | Confidence | Nearest named art |
|---|---|---|---|
| 1 Through-clear carrier | UNCHANGED. Liquid/gel-filled bodies FAIL on fill absorption (matched organic fill leaves 5e-4 over 20 carriers at 1.55 um; a perfluorinated fill leaves 0.76 at 0.85 um); survivors: solid clear ball 0.923, thin gas shell 0.852 over 20 carriers at 0.2 % AR. Short-hop clear-body mode only | LOW | US 5,950,543; US 3,101,472; Astratov APL 2012 |
| 2 Sausage-neck chain | UNCHANGED as standalone; STRONGER as an engineering mode (smooth taper x5.3 vs sudden neck x21 pressure penalty at beta 0.65; diverse-shape latches + 2-of-3 vote 0.34 % fail-to-seal vs 5.0 % single, 0.72 % two same-shape) | LOW | US 11,882,678 B2; US 11,812,587; US 2025/0311172 A1; US 2026/0092749 A1 |
| 3 Cup-guide hybrid | STRONGER as a mode (whole-stack hold once the wall reaches the top; closed/ceiling/slotted forms; sky-fill 2.56x); ricochet shown NOT necessary where aim is met | LOW as a standalone claim (already in the FS-C S09 claims 45-48 and PPA-16 claims 6-7) | the FS-C / PPA-16; US 3,937,147; US 6,374,746 B1; US 5,566,620; US 9,325,220 B2 |
No candidate was promoted. NEW standalone-keeper candidates: none that survive the screen (the big-pilot beam, hex baffle, Faraday window, filled-dimple microlens, ORing/ring bus and DBB latches all have public named art; see the screen). One item is still OPEN in the art search: hop/jump of capsules caught by a half-pipe (nothing found; for counsel).

## 4. extras, each with a result (all options kept)
| Extra | Result (worst / mid / best) |
|---|---|
| Latch shapes / interlocks | single latch fails to seal 4.8 % / (diverse + vote) 0.345 % / 0.014 % (q varied); an interlocked pair with a SHARED actuator is WORSE than independent (common cause x1.5); best low-K shapes: full-bore ball or bistable snap-gate; flap/check valves worst |
| Two-way power / looping | loss 1.46 % (Si diode) / 0.208 % (two-way ideal diode) / 0.104 % (one-way ideal diode) at 10 A; ring bus P(some pack cut off) 0.0103 / 0.0027 / 0.00011 vs chain 0.149 / 0.077 / 0.016 (p = 2 / 1 / 0.2 %, N = 8); circulating current 6.25 / 1.0 / 0.063 W for dV 0.5 / 0.2 / 0.05 V; donor transfer returns eta^2 = 0.81 / 0.90 / 0.96 (never more). Keep ONE-WAY at fault-prone docks, TWO-WAY on the loop bus |
| Best baffle shapes | hexagon honeycomb (leak 5.4e-2 / 1.3e-2 / 2.9e-3 before the diode). CORRECTION below: crossed polarizers alone block both ways; use a Faraday optical diode window: leak out x1e-3 / 1e-4 / 1e-6 (30 / 40 / 60 dB) |
| Jumping / hopping + how necessary ricochet is | see section 2 |
| PCM options open + materials caveat on ALL things | weight 1.000 (UNMADE = public fallback only) / 1.125 (PILOT) / 1.25 (MADE, gain ASSUMED). 6 material-dependent options each keep a public fallback (table in section 7); no headline depends on an unmade material |
| Super-fine breathable holes | water entry pressure 0.49 kPa (200 um) / 4.9 kPa (20 um) / 49 kPa (2 um) vs ~10 kPa for 1 m of water: holes <= ~20 um make breathable edges also splash-proof, gas still flows; 20 % perforated strip bends 1.75x easier, keeps 80 % of conduction; the 2 um end needs ultrafast laser or membrane methods (bench) |
| Non-solid fills | spread heat: gallium alloy 16 W/mK (conducts and attacks aluminium, sealed cells only) > thermal paste/gel 2-3; store heat: sodium-acetate trihydrate or paraffin PCM (~10x liquids); insulate: gas-filled aerogel, silica aerogel (0.018 vs air 0.026); clear for light: fluorinated liquid, air, helium, vacuum, clear silicone gel, aerogel; hybrid: 10 % graphite flake lifts a clear silicone gel 0.20 -> 0.27 W/mK (x1.33 dilute bound; percolating networks several W/mK, bench) |

## 5. Correction (ERRATA) and wording fixes
- **Crossed-polarizer baffle (SC--4 / PICK--4):** crossed polarizers alone are two-way blockers, so they cannot be "light in, not out". Use a Faraday optical-diode (isolator) window, which also fits the diodes-everywhere rule, or accept a closed window. Fixed in sims and in the sealed file.
- **Stale wording:** any "not picked" wording for SC--1..8 in earlier files is superseded: selected all 8.
- **Interpretation flags:** (a) "sky-fill" = headroom stacking inside a taller enclosure; (b) "closed circle tunnel" = round duct, lattice-counted; (c) "hoping" = hopping.

## 6. FULL-DAY-ONE recheck (all items, all pairs, both ways)
- Items: 2,265 unique nodes, built from the 327 master rows, 13 section-2 materials, 43 MS items, the 752 registered knobs, 261 picks, 103 public nodes and the the new-knob rows (1,090, of which 47 new this run); some of these overlap, so the parts do not add up to the total. Pairs: 5,127,960 ordered pairs both ways (4,114,166 asymmetric), scored 5,127,960, SKIPPED 0, missing 0. Secrets, nuclear and military items included as NAMED-ONLY pointers (142 sealed items participate).
- Words: 2,669 messages (day one through) audited; mean coverage 0.981; 39 flagged = the same 38 older chat/non-invention rows + (a chat sentence about the free lawyer: its content is captured by HFREELAWYER1, the flag is only unmatched words "sadly/afford").
- Passed-over / low-ranked: 167,112 old pairs had been low; 61,442 revived by the new knobs (+155 vs last run), 105,670 still low; 244,390 low-ranked pairs cycled back in (237,372 last run). Zero-score rows 45 (same intentional set). Tag-affinity scores are only pointers.
- **Did the recheck surface a previously passed-over item that now wins? Not by the tag scorer (0 old items with a low base row and a high new row; the revived pairs go through generic hub nodes and are noise). By the physics sims, YES one role change:** the "one big beam" was ranked low last run (a single lane, no throughput) and now WINS as the pilot for a pointing loop (x1.81 mid, only with the loop). Also a demotion: ricochet drops from "needed" to "containment only where aim is met". Previously passed-over uncoated clear carriers beyond ~10 per hop stay DEAD (0.78 uncoated prism elbow; uncoated dead after ~10 carriers).
- No-fits kept honestly: area split is not a capacity gain; liquid fills do not rescue the through-clear carrier; crossed polarizers alone are not a one-way baffle; a straight beam does not need mirror coatings; dimples do not help below ~30 m/s.

## 7. Materials-availability caveat (applies to ALL things, filings, secrets, nuclear pointers)
Weight 1.000 UNMADE / 1.125 PILOT / 1.25 MADE (gain ASSUMED). Weight stays on real, made things.
| Option | Public fallback (always carried) | The new-material version (unmade, untested) |
|---|---|---|
| PCM sleeve / hex-core PCM (SC--6) | paraffin or public salt-hydrate PCM in metal foam | the TS-M06-class PCM |
| Hex-comb getter / hard skin (SC--1, -8) | sputtered public NEG, CVD graphite skin | the new-material skins |
| MLI / aerogel jackets | public MLI foils or silica aerogel | the aerogel-with-fibre cover |
| Breathable flex edges (SC--7) | laser-cut holes in public polymer or foil | the new-media membranes |
| Clear through-carrier fills | fluorinated liquid, clear gel, aerogel | the clear new media |
| Light-lane coatings / dimple fills | public AR, moth-eye, clear gel | the coating media |

## 8. Tests and counts
- Registry: 594 sims (+19). Ran OK 593 (the rest are underscore helpers). Errors []. needs_sim = 0; unserved new keys 0; picks unserved 0; skipped 0; missing 0.
- Tests 193/193 pass (176 earlier + 17 new in class). Two assertions were fixed this run (rounded LEP ratio tolerance; worst-case device-limited vs ceiling).
- Checksums: START 54/54 + 132/132 (see scratch/verify-start-.log); END in scratch/verify-end-.log.

## 9. Open items and flags for the parent
1. BENCH tests: wall strength and friction of the half-pipe, alignment loop bandwidth vs carrier vibration, slot venting, heat per carrier, fill absorption at 1.55 / 0.85 um, latch common-cause, fine-hole water entry, dimple Reynolds window.
2. Not known and NOT invented: carrier speed v and payload per carrier (absolute throughput), any $ / FLOPS / Wh.
3. SC- picks: the parent brief says selected all 6, but has no explicit pick message for them; registered as "picked per parent brief". Please confirm with the owner.
4. (4) remark "which I may just unseal": recorded as a note only (HUNSEALNOTE1). NOTHING unsealed; needs the explicit instruction.
5. Hop / jump of capsules caught by a half-pipe: no named art found, for counsel to search free.
6. Paid prior-art search NOT lined up; the whole bundle goes to the free CLA LRIS lawyer (counsel, Dec 7).
