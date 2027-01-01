# RESULTS —: cup + ricochet-path hybrid (HCUPRIC2) re-run PROPERLY against the filed light-only path (Nov 28, 2026, 9:46-)
Owner: the project (sole inventor). Free screen only, NOT a paid FTO. Nothing filed, sent, paid, ordered or contacted. All numbers are worst / mid / best; ASSUMED inputs are labelled; every one needs a bench test. No over-unity: ricochet only moves or loses energy (e^2 per bounce kept), light only loses.

## What happened
1., words were logged verbatim first (-> 9,656 lines; backup `WORDS-MASTER.txt.bak-20261128-095053-pre--` taken before the append). 2. Checksums verified at start (54/54 protected + 132/132 packets, identical to the previous end log) and BACKUP-START tgz taken. 3. New knobs: HCUPRIC2 (hybrid re-run), HFSLIGHT1 (the filed light-only path with one big / many small / fewer-larger all kept), HCLEARTHRU1 ("clear so light energy can pass thru", fed into the hybrid). 4. Six new sims (+1 sealed-runner) registered, 7 new tests. 5. Full combine (every item vs every other, both ways) re-run. 6. DEEP free named prior-art screen. 7. "send the 8" = SC--1..8 were sent in chat by the parent; they stay sealed, none picked.
Order followed: log -> backup -> verify -> add new -> combine -> sims/tests -> needs_sim = 0 -> prior-art screen -> filing-readiness notes only.

## IMPORTANT: which filing is the ""
The parent identified it as PPA-FS-A (64/205,038). The record shows two things, and the hybrid models BOTH light sides:
- **PPA-FS-A as filed** = optical memory hold-until-change + value-dependent unequal-delay paths in a computing package (prism optical stack, free-space column up the stack). Its filed text does not describe shooting light through a carrier path.
- **the words fit #261 better:**    then  (11:44 PM) "... make a light cable" = #261 HSTRIPATH1, filed as **PPA-16 (64/205,358) section 8.3 and claim 6** (light cable of prisms/lasers/diodes, coupling chambers) and **claim 7 (cable carries both light and discrete energy carriers, in the same cable or in parallel cables)**. That came right AFTER cup stacking (-), as the owner remembers, and it is the  (no store, no feed). FS-A's prism optic is its ancestor (the "optic cable" the owner forgot the name of).
- **PPA-FS-C (64/205,061)** also holds: S07 no-cable links "free-space light or lasers" and S09 / claims 45-48 stacked-cup packing with half-pipe walls or ceiling and ricochet; claim 45-48 are literally the cup + guide + ricochet.
So: the light side is the same free-space physics in all three (FS-A column, FS-C S07, PPA-16 cable); only the hop length differs (FS-A package scale ~5 mm, #261 cable hops ~1-10 m). Please confirm with the owner which the owner means; every mode is kept either way.

## Run facts
| | This run (full loop) |
|---|---|
| Items | 2,218 |
| Pairs scored (both ways) | 4,917,306 |
| Skipped | 0 |
| New/edited knobs | 329 (3 the + 6 sealed choices + earlier) |
| Rows (inventions master) | 327/327 |
| needs_sim | 0 |
| Top-10 concentration | 0.219 (limit ~0.40) |
- Messages audited: 2,663 (last). Mean coverage 0.982. Flagged 38 (same 38 as before; - are all covered).
- Low-ranked pairs cycled back in: 237,372.
- Sims: 575 registered (+7 new, all with worst/mid/best). Ran OK 574, errors []. Tests: 176/176 pass (169 earlier + 7 new in class) (169 earlier + 7 new in class).
- Checksums: START 54/54 protected + 132/132 packets (scratch/verify-start-.log). END: 54/54 protected + 132/132 packets OK, byte-identical to the start log (scratch/verify-end-.log),.
- Scores in the combine are tag-affinity POINTERS; the sims and the screen carry the findings.

## The re-run (HCUPRIC2): how it was modelled
The split ("", "") is modelled four ways, all kept as modes:
1. **Light side (hcupric2_light_side_)**: Gaussian free-space beams, optimal waist w0 = sqrt(lam L / pi), channels on a pitch k*w(L), lane rates from the prism concept section 8.4 (25.6 / 51.2 / 102.4 Gb/s), pointing jitter ASSUMED. Three kept modes: ONE big beam, MANY small, FEWER larger.
2. **Area split (hcupric2_split_blend_)**: one W x H duct (carrier diameters D), a light strip (side layout S or ceiling layout C) + a guide rail, exact lattice count of carriers vs a pure cup duct (x) and diffraction grid of beams vs a pure light duct (y). Baseline = alternating the path between light-only hops and cup sections: x + y = 1.000.
3. **Rail hold (hcupric2_rail_hold_)**: exact statics of a carrier in cups with a rail ledge; ricochet as damper only.
4. **Through-clear-carriers (hcupric2_clear_through_)**: idea; the light goes straight THROUGH the cup stack (clear carriers), giving up no lane area.

## Light side numbers (the filed free-space path; worst / mid / best = D 10 / 20 / 50 mm, hop 10 / 3 / 1 m, jitter 1 / 0.5 / 0.1 mrad; all ASSUMED)
| Case | Modes (channels, coupling after pointing loss, effective Tb/s) | Best mode |
|---|---|---|
| worst | MANY smalls: 9 ch, coupling 0.00, 0 Tb/s; FEWER larger x2 waist: 4 ch, coupling 0.01, 0.001 Tb/s; FEWER larger x4 waist: 1 ch, coupling 0.28, 0.007 Tb/s; ONE big beam: 1 ch, coupling 0.37, 0.009 Tb/s | ONE big beam (fills the lane) |
| mid | MANY smalls: 225 ch, coupling 0.47, 5.39 Tb/s; FEWER larger x2 waist: 100 ch, coupling 0.70, 3.58 Tb/s; FEWER larger x4 waist: 25 ch, coupling 0.91, 1.16 Tb/s; ONE big beam: 1 ch, coupling 1.00, 0.051 Tb/s | MANY smalls (diffraction-optimal waist) |
| best | MANY smalls: 6400 ch, coupling 0.99, 649 Tb/s; FEWER larger x2 waist: 3025 ch, coupling 1.00, 308 Tb/s; FEWER larger x4 waist: 784 ch, coupling 1.00, 80.2 Tb/s; ONE big beam: 1 ch, coupling 1.00, 0.102 Tb/s | MANY smalls (diffraction-optimal waist) |
- **One big or lots of smalls?** Many smalls win on count (channels ~ area / (lam L)) but are the most exposed to pointing jitter; one big beam is the most jitter-tolerant and always a single lane. Mid case break-even: fewer-larger (x2 waist) beats many-smalls once jitter passes about 0.7 mrad at a 3 m hop. Shortening the hop (relay/coupling can every 1 m instead of 3 m) takes the mid many-smalls case from 5.4 to 26.9 Tb/s on paper. Diffraction is not the practical cap (a laser, modulator and detector per lane are), so the channel counts are ceilings, not deliverables.
- Package scale (FS-A column, L = 5 mm ASSUMED): ~22 channels per mm2 by the same law.
- Light that ricochets off a mirror-lined lane only loses: R = 0.99 keeps 0.951 after 5 bounces. The straight shot has none.

## Cup + guide rail hold (the "holding them in place the whole way")
- Plain cups (exact statics): 3-cup tips at **0.354 g** toward an edge (0.707 g toward a vertex); 4-cup at **0.707 g** toward an edge (1.0 g toward a vertex).
- A rail ledge at 0.29 / 0.50 / 0.74 of the carrier radius above the carrier base holds to **1.00 / 1.73 / 3.73 g** (tan of the contact angle 45 / 60 / 75 deg; exact for a rigid frictionless sphere). Worst / mid / best headline: 0.354 / 1.732 / 3.732 g (no rail / 60 deg / 75 deg).
- **New, honest limit:** the rail helps ONLY the layers it reaches. A rail that reaches only the lower half of a stack leaves the upper carriers at the cup-only 0.354 g. Whole-stack hold needs the rail at the top carrier's contact height: 5 layers 3.328 D (1 g at 2.975 D), 8 layers 5.45 D. That is effectively a half-pipe wall or ceiling duct, exactly the FS-C wording. Whole-stack hold is then limited by wall strength, not geometry (bench test).
- Vertical: plain cup lifts out at 1 g upward; a ceiling stops lift-out up to its strength (bench).
- Ricochet: keeps e^2 = [0.25, 0.64, 0.902] of kinetic energy per bounce (e = 0.5 / 0.8 / 0.95); needs [2, 6, 23] bounces to damp lateral energy to 10 %. It settles carriers; it never adds energy and is kept as a holding/guiding trick only.

## Split / blend capacity (area split vs the length/time split baseline)
Real splits only (both sides keep >= 20 % of their pure capacity); x = carriers vs pure cup duct, y = light channels vs pure light duct:
| Duct | Rail | Pure cup per D of length | Pure light channels | Best split | x | y | x+y |
|---|---|---|---|---|---|---|---|
| 4x4 | rail 0.20 D | 18 | 225 | C ceiling strip b=2.0D | 0.389 | 0.467 | 0.856 |
| 6x6 | rail 0.10 D | 44 | 529 | C ceiling strip b=2.0D | 0.636 | 0.304 | 0.941 |
| 10x10 | rail 0.05 D | 124 | 1444 | C ceiling strip b=4.0D | 0.613 | 0.395 | 1.008 |

- The lattice count matches windows within 5 % (4x4: 18 vs 17.4; 10x10: 124 vs 118.6), so about 5 % is the counting tolerance: **x+y <= ~1.05 means no capacity gain**. The ceiling layout (C) beats the side strip (S) in every size (6x6: 0.941 vs 0.854).
- **Verdict on the area split: no hidden capacity multiplier.** Using one tube for both jobs costs a little capacity (rail + whole-carrier rounding). What it buys is both jobs at once (a light lane that never stops while carriers move, no second cable; already disclosed in the PPA-16 claim 7) plus the rail hold.

## Through-clear-carriers (idea) — the one on-paper exception
Light shot through the carrier stack gives up no lane area (carriers stay at full flow, x = 1) but crosses 2 surfaces per carrier. Survival (worst / mid / best = uncoated 4 % / 0.5 % / 0.2 % per surface, ASSUMED coatings): after 150 carriers (3 m hop) 5.0e-06 / 0.222 / 0.548; x+y = [1.0, 1.0711, 1.1755]. With SHORT hops (coupling cans every 10 / 20 carriers = 0.2 / 0.4 m): x+y = [1.179, 1.3664, 1.3891] / [1.0718, 1.3006, 1.3391]. Touching spheres are a paraxially stable lens waveguide (ball f = 0.75 D, d/f = 1.33 < 4); real balls have large aberration (bench). Through-channels are one grid per carrier file (72 vs 225 free-lane channels in a 4x4 duct at 3 m). Needs clear-shell, clear-fill (or windowed) carriers; any opaque carrier blocks the beam. Sanity check: published sphere-chain work gives about 0.27 dB per sphere reflection loss at n = 1.58 (Astratov group, APL 2012), consistent with the uncoated number here.

## Does it beat FS-A alone, plain cup stacking, or is it only a combination?
- **vs plain cup stacking (FS-C S09, claims 45-48):** hold gain +1.38 g (mid) up to +3.38 g (best) but ONLY where a rail/half-pipe/ceiling reaches each layer; gives up carriers for a light lane (about 36 % at the best 6x6 split); adds a never-stopping light lane.
- **vs light-only alone (FS-A column / FS-C S07 / #261 cable):** adds matter-carrying and a store-less buffer of loaded carriers; gives up ~70 % of the light channels at the best 6x6 split; light is exposed to carrier vibration (use fewer-larger beams or the through mode with a damped rail).
- **Capacity:** the area split is COMBINATION-ONLY (x+y 0.86 / 0.94 / 1.01 vs 1.000, inside tolerance). The through-clear-carrier mode is the only route to a capacity gain on paper (+7 % at 150 carriers with 0.5 % AR; about +30 % to +39 % with 10-20 carrier hops and AR), and it is bench-dependent.
- **Throughput status:** RELATIVE throughput is now CLOSED (no capacity multiplier from the area split; ricochet adds nothing). ABSOLUTE throughput stays OPEN: carrier speed v, capsule energy content, capsule size D, real beam alignment and per-lane electronics are not known and are not invented here.

## Standalone vs combination-only (free screen; see PRIOR-ART-CLAIM-SCREEN-.md)
- Already in the filings: cup + half-pipe/ceiling + ricochet (FS-C S09, claims 45-48); light cable + capsules in the same or parallel cables (PPA-16 claims 6-7); free-space light links (FS-C S07). So the hybrid as such is NOT a new keeper; it is covered by the provisionals' disclosure.
- **Candidate standalone keeper (LOW confidence; paid search needed):** a rail-guided duct where the light shoots THROUGH a stack of clear, AR-coated stacked-cup carriers (through-clear-carrier mode), with hops sized to the transmission budget. Nearest named art: US 5,950,543 (Oster, ET3: laser in side alignment tubes along an evacuated capsule tube; capsules are not in the beam), US 3,101,472 (Goubau lens beam waveguide: chain of lenses relays a beam), Astratov et al. APL 2012 (chains of dielectric spheres as periodically focusing waveguides, non-patent). Carriers that are themselves the relay lenses of a data/energy beam while also carrying payload was not found.
- Everything else (beam size vs jitter trade, many/one/fewer beams, rail height rule, ricochet damping) is public optics/statics or combination-only: modes.

## Sealed
- 6 new optional design choices SC--1..6 (sealed/ only). Still-sealed total 29 (SC--1..8 sent but not picked, 15 older, 6 new). No new named-only secret/nuclear/military items.

## Interpretation flags
- "": FS-A vs #261 / PPA-16 (see above); needs the confirmation.
- "split" read as an area/length/function split; "holding them in place the whole way" read as a continuous guide along the length AND up the height.
- "clear so light energy can pass thru" is applied here as clear carriers; intended it for the solid short paths, so this is an extension (kept as a mode HCLEARTHRU1, the words, new use).

## Open to improve
Bench tests: rail hold with real cups (dynamics, friction, wall strength), beam pointing jitter next to ricochet vibration, AR-coated clear carrier transmission and aberration, lane electronics, dust/scatter in a long hop; paid FTO on the through-clear-carrier keeper candidate; real carrier speed and size to turn relative into absolute throughput; and the confirmation of FS-A vs #261.
