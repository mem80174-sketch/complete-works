# Spidey builders: size family, leg extensions, climbers and the motherload hive (–)

PRIVATE. (America/Los_Angeles). Sole inventor the project, 100% the. Nothing filed, sent or paid. No claims, no drawings yet (claims last). Sims are first-order public physics, not proof; unknowns are marked **physical test needed**. Military pieces are SEALED and named only. Nuclear is named only.

Tiers are listed C, M, P and graded **C least, M middle, P best** ; the owner can make exceptions.

## The words (verbatim, logged first with a backup)


## 1. Added first (the pieces pulled in)

- Folded into **#305** (no duplicate row): the builder size family, leg extensions, climbers and the hive. New knobs: HSPYBIG1, HSPYLEGEXT1, HSPYSMALL1, HSPYBOTH1, HSPYALLSIZE1, HSPYHIVE1, HSPYRESUP1, plus sealed pointer SEAL-SG.
- **The pieces pulled in:** #305 hex spider + F4 multi-section option (wheeled sections, fold-out legs/outriggers, ~112 t over 6 sections; walker legs #28 still declined); #1 SPLITBAY split/levelling; #148 split/rejoin; #153 container-as-rack; #258 stacked cups; #262 inflate + snake; #292 through-pass health check; #264 cable; #269 batteries; #302 ask-first; HSYLCTL1; #318 space version; #319 new fuel and picks #73–#84; #320 hurricane row and picks #85–#94; #316 tsunami; redundancy/reroute; the fuel study (HENOPT1); the smallest-to-largest scaling rule; picks #1–#27, #29–#33, #40–#94.
- The scaling rule (micro→mega, smallest to largest) is the backbone of the size family.

## 2. Step-4 combine (both ways, ALL the stuff)

- **Items:** 1,381 (320 master rows, 13 §2 materials, 43 register pointers, 752 knobs, 87 picks, HSYLCTL1, private pointers, 44 PUBLIC).
- **Pairs:** 1,905,780 both ways; skipped **0**; 1,418,390 differ from their reverse.
- **Old pairs** changed by half a link or more: 26,492; revived 21,101; still low 286,523; physics-flagged 26,049; cycled back to the queue 19,061.
- **Verbatim inclusion audit:** 2,410 entries, day one (#0001) through; mean coverage 0.979; 43 flagged (same chat/link lines as earlier runs; no invention gaps). Rows in combine: 320/320. – each 1.0.
- **Nuclear private run (conceptual, counts only):** 292,772 pairs both ways, skipped 0.

## 3. Tests and sims

- **New sims built and kept (STEP4-SIM-LIBRARY, `*_88`):** 6 (leg extensions, large builder, small climbers, size family, motherload hive, military sealed). Registered library sims now **158**, all re-run with 0 errors; the library test suite passes. Everything new was simmed before finishing (/).

## 4. Worth-it verdicts with numbers

### (a) Large builder with extending legs — worth it, with limits

- Vertical build reach from extended legs: **18.4–30.4 m** (mid 24.4 m); it places 14.0–28.0 t at height (load falls as reach grows).
- **Versus a tower crane** (100s of m reach) and **self-climbing formwork** (unlimited height): spidey loses on raw height but wins on **setup speed** and **all-terrain access** (no prepared flat base, drives itself in). Above ~30.4 m it must climb/jump its own structure (self-climbing mode, choice #96).
- Must stop work and crouch in gusts above ~40 m/s. **Verdict: worth it** as a fast, go-anywhere builder up to a few tens of metres, then hand off to climb-mode or a crane. Structural + wind-tunnel **physical test needed**.

### (b) Small climbing builders — worth it as a swarm

- Deposition **0.3–120 kg/h each** (micro→small); a fixed-frame 3D-printing gantry lays ~50–500 kg/h. Climbers **win where there is no frame**: repairs, curved or tall existing structures, overhangs; they **lose** on flat bulk printing.
- Adhesion margin 1.4–2.5 (vacuum / gecko / micro-spine pads) **PASS**, but **FAIL** on dusty, wet or crumbling surfaces (auto-abort, choice #97). **Verdict: worth it** as a swarm that finishes and inspects what the big builders rough out. Climb-and-print bench **physical test needed**.

### (c) Full size family micro→mega — worth it

- Six classes span five orders of magnitude of task size: micro (0.0005 t payload, fine detail, inspection, crack-fill); mini (0.03 t payload, finishing, wiring, climbing repairs); small (1.2 t payload, rooms, panels, welding); medium (19.2 t payload, one-section heavy lift/place); large (112.0 t payload, hex-ring superstructure lift); mega (230.0 t payload, supermax frame + extending-leg build).
- A mixed fleet finishes a tower an estimated ~1.5–2× faster than any single class (model). Smalls ride on the bigs to site. **Verdict: worth it**; honest fleet speed-up needs a real schedule/ops sim (**physical test needed**).

### (d) Motherload core hive with resupply — worth it for big remote jobs

- A sectioned hive that drives in (#1/#153/#305 split) and is fed holds **97.4–99.9% uptime** (resupply 50/20/5 km away) versus ~60–70% for a single machine that must leave to refuel. Onboard store 387–774 MWh (6.5–25.8 days autonomy).
- It carries and recharges the small climbers so the swarm never goes cold. **Verdict: worth it** mainly for big, remote supermax jobs; cost per m of height needs a real project estimate (**physical test needed**).

## 5. Leg-extension result for every size ("if good" — kept only where the sim shows a benefit)

Rule: keep where the tip-over margin stays ≥1.3 at a conservative ~1.5× extension with wide auto-outriggers. **Kept 4/6.**

| Size | Base reach m | Extended reach m (1.5×) | Tip-over margin (1.5×) | Keep? | Why |
|---|---|---|---|---|---|
| micro | 0.11 | 0.17 | 1.2 | drop | margin 1.2 at 1.5x is top-heavy; use the limbs as climbing/build arms (reach) rather than  |
| mini | 0.55 | 0.83 | 1.4 | **KEEP** | reach 0.6->0.8 m, tip load 67% of base, tip-over margin 1.4 with wide outriggers |
| small | 1.65 | 2.48 | 1.36 | **KEEP** | reach 1.7->2.5 m, tip load 67% of base, tip-over margin 1.4 with wide outriggers |
| medium | 2.75 | 4.12 | 0.98 | drop | margin 1.0 at 1.5x is top-heavy; use the limbs as climbing/build arms (reach) rather than  |
| large | 6.6 | 9.9 | 1.77 | **KEEP** | reach 6.6->9.9 m, tip load 67% of base, tip-over margin 1.8 with wide outriggers |
| mega | 13.2 | 19.8 | 1.96 | **KEEP** | reach 13.2->19.8 m, tip load 67% of base, tip-over margin 2.0 with wide outriggers |

- **KEEP:** mini, small (their limbs double as build arms, so extra reach helps), and **large and mega** (wide base + ballast make extension stable — the main payoff for supermax height).
- **DROP:** **micro** (too top-heavy; use limbs as grip/build arms) and a **lone medium road section** (narrow 4 m base is top-heavy until it joins a hex ring, which then counts as the large class).

## 6. Best combos in C, M, P order (C least → P best)

- **C (least):** one medium road-section builder + a few mini climbers; diesel hybrid; resupply by truck; no leg extension on the lone section (join first). Good for a single ordinary building on firm ground.
- **M (middle):** a large 6-section hex-ring builder with kept leg extensions + a mini/small climber swarm + a motherload hive with swap-section resupply (pick #31); flameless/dense-fuel mix routed by the #82 fuel router. ~97–99% uptime. Military deltas sealed (S-G, named only).
- **P (best):** the mega 12-section builder with extending legs and self-climbing jump mode, the full micro→mega family on one Syldrun schedule, a solar/e-fuel island-fed hive (#79/#33), spare sections and full redundancy, at any size. Highest reach, highest uptime, lowest cost per m of height.

## 7. Military (sealed, named only)

- **SEALED LINE S-G** (new): S-G1 rapid field fortification by the mega builder, S-G2 hardened extending-leg mega-builder, S-G3 climbing swarm for inspection/breaching, S-G4 hive as a self-supplying forward base. Named only; no designs. Kept out of filings unless decision open ("All secrets"; release policy). Counsel (counsel, Dec 7) on ITAR/EAR and 35 USC 181.

## 8. Physical tests needed (no invented numbers)

Leg-extension tip-over and structural tests with outriggers; large-builder wind-tunnel; climber adhesion on real dusty/wet/crumbling surfaces and climb+print bench; fleet schedule/ops sim for the size-family speed-up; hive uptime and cost-per-m from a real project; resupply cadence trials.

## 9. New sealed choices #95–#101 (optional ideas, NOT picked; the to accept or decline)

- **#95** Telescoping leg-extension kit with auto-deploying wide outriggers that lock before any extend, kept only on mini/small/large/mega sizes (tip-over margin >=1.3 at ~1.5x); micro and a lone road section use their limbs as build arms instead.
- **#96** Self-climbing "jump" mode for the large/mega builder (climbs its own finished structure like self-climbing formwork) so build height is not capped by leg reach (~20-30 m).
- **#97** Micro/mini climber swarm with vacuum + gecko + micro-spine pads and Syldrun adhesion-health check (#292), auto-abort on a dusty/wet/crumbling surface.
- **#98** Motherload core hive: a sectioned mother unit that drives in (#1/#153/#305 split), docks and recharges the small climbers, and dispatches them by role (never lets the swarm go cold).
- **#99** Rolling resupply train: swap fuel/energy sections (pick #31) and material sections on a cadence so the hive keeps ~97-99.9% uptime vs ~60-70% for a machine that must leave to refuel.
- **#100** Size-matched tool/material pass-down: bigs lift and place, smalls finish and inspect, dust-size units crack-fill, all on one Syldrun schedule (honest fleet speed-up needs a real ops sim).
- **#101** Hive solar/e-fuel island tie-in (#79/#33) so a remote supermax site makes its own fuel and the hive is fed locally.

## 10. Checks

- Backups and checksums at the start and end (PPA-17, PPA-18 and filing packet SHA256 all OK; protected tree 124/124; claims v9–v11 unchanged). Filed packets untouched. Files 600, folders 700, umask 077.
- Waited for the hurricane run's snapshot before any shared-file edit (its SNAPSHOT exists); choice numbering continues after the hurricane run's highest (#94).
- Inclusion matrix, sim coverage, skipped list, no-misses audit, combine data in `step4/`, snapshot tarball in this folder.
- Nothing filed, sent, paid or published. PPA-19 stays on hold until it is full.

- Label fix (run): this run's military line was first called "S-E", which collided with the fuel line S-E1–S-E6. It is now **S-G** (S-G1–S-G4); knob SEAL-SG. Note: in the original combine the duplicate key SEAL-SE was dropped by dedup, so the builders' sealed knob is re-added as SEAL-SG in the combine. Backups: *.bak-*-pre-SG.
