# — FULL all-against-all super-combine, latches in every form

**Inventor:** the project (sole). **Run:** Fri Nov 27, 2026, ~11:28–. **Nothing filed, sent, paid, ordered or published.**

The words (verbatim): "..."

Tiers: C = least, M = middle, P = best. Numbers are worst / mid / best. **ASSUMED** means an assumption that needs a bench test. Every mode stays selectable.

## What the latch idea is (from the record)

Found it. The latch the owner remembers as "really good" is the **bistable latch family already in filed PPA-17 (64/206,028)**:

- **claim 75:** zero-hold-energy bistable latch moved by recaptured heat / light / flow / contact;
- **claim 78:** latch turns a polarizer on the **processor core** light path (the "CPU core" part);
- **claim 80:** latch releases the pocket buffer / local store;
- **claims 85–89:** latch valves;
- **claim 151:** the **unified cell** carrying a core lane, a chamber store and a latch in one tile (INV279). This is the "inside the superlink single superunit with chambers" part.

Every logged form was pulled in and run against all 2,146 items:

| Form (all the) | Keys | Source |
|---|---|---|
| (a) metal/material latch-levers that flex or touch | INV270, HLATFLEX, HLATBIMET, HLATMULTI, HLATLINE, HLATMAG, HLATREED, HLATPOL, HLATSPARK, HLATLEVER, HLATRATCH | / |
| (b) GPU HoldGate latch placements: receiving end / both ends / receiving end + hub tile (preferred); both versions in the cheapest tier | HLATHGRX1, HLATHGBOTH1, HLATHGHUB1, HLATHGTIER1, CC-HG | 2026-11-16 card answers ("Latch do all 3"; "[card@1721]") |
| (c) pulse/gate laser + top storage latch in the optical tower | HLATPULSE1, INV009, INV010, HPINLAS1, H3 | IDEA-PRISM-OPTICAL-STACK; |
| (d) hold-until-change latch + traffic-light amber band | HLATAMBER1, HPICKSC3, HTRAFFIC1 | pick 3 + |
| CPU core / superunit-chamber / all-forms | HLATCORE1, HLATSUPCH1, HLATALL1, INV279 | |

## Latch findings (sims + free claim screen)

| Form | Sim result (worst / mid / best) | Where it fits | Call (free screen, not a paid FTO) |
|---|---|---|---|
| (a) material latch | One flip = **1,000,000 / 900,000 / 500,000 core clock cycles** (bistable MEMS ~0.1–1 ms, US 6,303,885 B1; Corning US 6,473,545). Zero hold energy. No energy gain from levers. | CPU core: **light-lane / polarizer configuration only**, never per-bit. Superunit: **chamber vents, valves, pocket release**. | **Anticipated** alone: bistable MEMS optical switches US 6,303,885 B1, Xerox US 6,947,624, US 8,203,775 B1; bimetal bistable vent Polestar US 12,562,429 B2; SMA vent Samsung SDI US 8,084,152; Therm-O-Disc US 6,342,826. Already in the **filed** PPA-17 cl. 75–89. |
| (b) HoldGate placements | All three save the same capture energy (**50 / 80 / 95%**, toggle rate ASSUMED). Only **receiving end + hub tile** feeds power/cooling: guardband cut **0 / 3 / 6%** , with **N+1 latches vs 2N** for both ends. | **Winner: receiving end + hub tile**, matching the preference. Both-ends is kept for two-way lanes and fault isolation. Receiving-end-only is kept as the cheapest version. | **Anticipated** as hold-until-change gating: TI US 6,822,478 (data-driven clock gating, XOR of D vs Q); Renesas US 7,443,218; US 9,876,488 B2; US 7,631,209. **Combination-only:** a hub tile that also sends the activity signal to power and cooling. |
| (c) pulse laser + top latch | Firing on every single change **loses** at 10 Gb/s (−450 / −120 / +45%) because a 1 ns turn-on (Demir EcoLaser, Northwestern 2014) dominates. With the latch holding values for **bursts of 64**, saving is **42 / 77 / 94%**. Bursts add latency (bench). | Optical tower / prism stack. Always-on is kept as a mode for busy lanes. | **Anticipated** pieces: Sandia optical data latch US 7,787,719 B1; laser-off-when-idle US 9,270,373; burst-mode laser PHY US 2015/0023660 A1; pulsed laser with latch US 8,532,495. **Combination-only:** storage latch grouping changes into bursts. The PPA-FS-A filing (64/205,038) covers hold-until-change optical memory. |
| (d) hold-until-change + amber | Amber gives **5 / 10 / 50 s** of lead for cooling (needs ≥1 s, so it works). It **cannot** help the voltage regulator: hub lead 1–20 ns vs VR loop 20–100 ns (fits only in the best case). | Cooling, pumps, vents, chamber staging. Not VR. | **Anticipated:** IBM US 8,909,383 (proactive cooling from workload); US 2025/0272596 A1 (pre-emptive cooling before throttling); 3-level alarms CN118244126A. **Combination-only:** HoldGate hub activity → amber → bistable chamber vents / pocket release. |

**Which placement / pairing won:**

- **CPU core (#36/#214):**
  - **Electronic HoldGate at the receiving end + hub tile** for per-bit hold.
  - The **material/bistable latch only flips the polarizer / light-lane configuration** (PPA-17 cl. 78).
  - Two-way pair scores: HLATCORE1 × CC-SWITCHES **98.6th percentile**; CC-HG × CC-PRISMPAIR **98.9th**; INV010 (pulse laser + top latch) × CC-HG **99.8th**; INV009 × CC-HG **96.6th**.
- **Superlink single super unit with chambers:**
  - **Bistable / bimetal chamber vents + pocket-release latch inside the unified cell (INV279), pre-staged by the hub-tile signal through the amber band.**
  - Pair scores: HLATSUPCH1 × HPICKSC1 (dual-use chamber) **94.6th**; × INV279 **85.5th**; HLATHGHUB1 × INV279 **79th**; INV270 × INV214 **91.8th**.
  - This is the strongest latch pairing in the run.
- **Optical tower:** the top storage latch + burst-pulsed laser (bursts of 64).

**Honest headline:**

- **No new stand-alone keeper.** Each latch form alone is anticipated by the named art above, and the base latch claims are **already filed** in PPA-17.
- The best **combination-only** candidate for counsel: *receiving-end HoldGate + hub tile whose activity signal, through a hold / amber / go stage, drives zero-hold-energy bistable vents and pocket release inside the chambered unified cell*. It is closest to IBM US 8,909,383 plus Polestar US 12,562,429 B2 plus TI US 6,822,478. Each piece is known; the gap is the combination and its PPA-17 hooks (cl. 80, 89, 151).

## Full-run facts

- **Combine:**
  - 2,146 items, all against all, both ways: 4,603,170 directed pairs, all scored, 0 skipped. Matrix kept.
  - 257 run knobs; 0 missing.
  - 327/327 rows in the combine; 2,652 messages audited; coverage of – 1.0; mean 0.982.
- **Sealed items:**
  - Sealed and private items **all participate** (126 sealed / private / choice keys, 0 with zero partners).
  - That includes SEAL-SECRETSALL, SEAL-TS-*, SEAL-NUC-FUEL and SEAL-MIL-* (plus 5 newly named military pointers) and all 21 still-sealed choices.
  - They are named only; their partners are listed only in sealed/.
- **Fixes found and made in this full run (stated honestly):**
  - **Sealed pointer knobs never scored:** 7 sealed pointer knobs (SEAL-SECRETSALL, SEAL-TS-GPU-FMT, SEAL-TS-TOWER-PROC, SEAL-TS-TRAP-MAT, SEAL-MIL-GPU-, SEAL-MIL-QUBIT-, SEAL-NUC-FUEL) scored 0 against everything in –, because their text had no tag words. They now carry pointer-only tag words, with no mechanisms.
  - **Zero-tag items:** 151 items matched no tag at all. 88 technical ones got honest tag words with meaning unchanged (tagfix_.py). 44 policy / business / rule / unknown-pointer rows were left at 0 on purpose (listed in SKIPPED).
  - **False over-unity flags:** the scorer's no-over-unity guard was wrongly penalising **18 of the rows** whose text *denies* over-unity ("it does not add free energy"). Its exception list now accepts those denials. Only INV289 stays flagged; it names gravity-bending / time-travel topics. No over-unity is claimed anywhere.
- **Sims:** 542 registered (541 callable; 1 data table). 6 new and kept: latch_speed_fit_, latch_placement_, latch_pulse_tower_, latch_amber_, latch_everywhere_, sealed_choices_.
- **needs_sim = 0. Tests 145/145 pass.** Checksums 54/54 + 132/132 at START and END.

## Top new combinations (two-way, the pieces only)

1. **HLATSUPCH1 (latches in the superunit chambers) × HPICKSC1 (dual-use chamber)**: 94.6th percentile. Bistable vents seal a cell group on runaway; H2 side stays vented.
2. **HLATSUPCH1 × HNFSHORT1 (short-range battery / fuel cell)**: 3.81, among the top of all new pairs.
3. **INV010 (pulse laser + top latch) × CC-HG (HoldGate in the core)**: 99.8th percentile.
4. **HLATCORE1 × CC-SWITCHES (core wall switches / fuse box)**: 98.6th percentile.
5. **HLINKINTER1 (interlock mode) × HNFSHORT1 / PICK232**: 3.82–3.83.
6. **HPICKSC4 / HPACKRACK1 (one pack per super unit) × PICK236 / PICK95 / PICK97**: 3.82–3.88. This is mostly a **tag artifact** (battery / module / rack words meeting security / mobility rows). It is kept, but not read as physics.

## Open (bench / counsel)

- **Bench tests:**
  - material-latch flip time and cycle life in the materials;
  - toggle rates on real GPU / CPU traces;
  - laser turn-on in the tower, and burst latency;
  - amber band with real rise rates;
  - bimetal vent threshold in the chamber.
- **Counsel (counsel, Dec 7):**
  - whether the hub → amber → chamber-vent combination is worth a dependent claim under PPA-17 cl. 80 / 89 / 151 before its non-provisional deadline;
  - confirm whether "I'll take the 5 now" picks SC--1..5. These are **kept sealed until the owner confirms**; they were run as named choice knobs, so they are ready either way.
- A paid FTO is still needed. This was a free screen.
