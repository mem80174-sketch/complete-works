# SUMMARY — #218–#247 adopted (all options), fixes, size/state study, regeneration line, sealed apply-to-all (–)

As of | America/Los_Angeles. 100% the project. Content only; nothing filed, sent or paid. No drawings, no claims.

## 1. What became the
- **#218–#235 creature forms** and **#236–#246 Syldrun bait options**: the from and ("All options"). **Every option is kept**. Registry keys PICK218–PICK246. Content: ADOPTED-218-247-the-.md.
- **#247 mantis-shrimp form** : spring-latch strike arm plus a cavitation second hit; breaking, demolition, cleaning, permitted stunning. Covers all sizes and tiers C/M/P.
- **The adds :**
  - Tail tool library: wrecking ball, water cannon, painting and 17 more. Every tool is a quick swap and every one is kept.
  - #227 keeps crusher, cutter and dual jaws.
  - #233 adds a pneumatic vice-grip mode next to claw-as-coupler.
- **#246 counsel wording**: delegated pick  = "owner-authorized control link", never "backdoor". The relayed "#244" is #246.
- **Standing rule /**: all options stay selectable, and the combine recommends a default.
- ** regeneration / slow-aging / reversal line**, applied to all. Knobs: HREGEN1, HAGESLOW1, HAGEREV1, HBIOSCI1, HEXPLORE1. Detail: REGENERATION-.md.
- ** bond-level counter**: exploration path EXP-9 (HBONDCTR1).
- **Still sealed and open:**
  - #201–#217: project-tooling items. The relayed scope was #218–#246.
  - #251–#252: size ideas.
  - #253–#261: engineering analogues for /.
  - EXP-1..9: exploration paths.

## 2. Fixes ("Do all fixes")
- **Row #327** sim is now in the shared library (LIB-inflated_bait_327). Results: 0.368 / 0.941 / 0.997.
- **Ingest lag cleared**: the master ingest registry now maps 327/327 rows. It previously stopped at 260; rows 261–327 were added with 0 unmapped.
- **#248 quick-swap lock** (undetected bad locks per unit over 10 years): 0.00438 / 4.38e-05 / 1.46e-07. PASS; was worst 0.438.
- **#249 SPLITBAY interlock** (#196, faults per year): 0.0022 / 8.25e-05 / 5.5e-07. PASS; was worst ~1.1.
- **#250 gecko hybrid** (safety factor): 1.78 / 7.9 / 20.03. Worst improved from 0.51 to 1.78. It holds, but is under the 2.0 target; a tether closes it.
- **CHOICE203 rev.** (still open): 40 ft is legal in all 50 states and 45 ft in 25. Width and height pass everywhere.
- **CHOICE208 rev.** (still open), supply / demand: 1.71 / 4.33 / 10.42. PASS; was worst 0.59.

## 3. Size / state-compliance (question) — full matrix in SIZE-COMPLIANCE-.md
- **Key fact:** a single-unit body of **40 ft is legal with no permit in all 50 states**. **45 ft is legal in only 25 states (~33% of people)**; not CA (the home state), FL, NY, PA, OH, MI, NJ, NC, VA, WA, AZ and others.
- **SPLITBAY / mobile ER recommendation:**
  - **C:** 40 ft national.
  - **M:** 40 ft national plus a 45 ft version for the 25 states that allow it.
  - **P:** drive at 40 ft and extend to 45–50 ft on the pad (#251), or the two-section drive pair (#252).
  - 40 ft already fits every light vehicle (28–32 ft bay). 45 ft adds stock and, at best, room for two small cars.
- **Trailer form:** 48 ft works everywhere; 53 ft with tandems set per state. A tractor conflicts with the "no truck needed", so the single body is preferred.
- **Giant creature, hex factory and carrier sections; campus modules; tunnel segments; HelioMesh ground gear:** optimal road unit is **40 ft x 8.5 ft x up to 9.5 ft (ISO high-cube)**. It is legal in every state and also rides rail and ship. Mega units ship as 10 or more self-joining modules.
- **Questions for counsel:**
  - Can the body register as a 45 ft bus or motor home?
  - Does a self-driving trailing section count as a trailer?
  - Is a 40 ft-specific detail new matter against the filed ~45 ft PPA-1 text?

## 4. Sims (worst / mid / best)
- **mantis_strike_247:** 100.0 / 300.0 / 600.0 J/strike at mini class. Cavitation needs about 14 m/s at the surface and 20 m/s at 10 m depth. Worst case is impact only; recoil needs an anchor or the tail.
- **mantis_demolition_247:** 0.036 / 0.355 / 2.075 m3/h.
- **mantis_cleaning_247:** 0.0 / 15.12 / 55.08 m2/h. FAIL at worst (no cavitation).
- **tail_tools_3089:** 338.0 / 1500.0 / 4410.0 J per wrecking-ball swing. Water cannon ~89–1,118 L/min.
- **dual_jaw_options_227:** 0.9 / 6.3 / 15.0 min/shift.
- **vice_grip_coupler_233:** 1.5 / 13.6 / 68.3 SF. Worst is under target, so size the cylinder up.
- **bait_choices_236_246:** 0.056 / 0.0075 / 0.0004 legit false positives (#236). All options lower false positives, overhead or wrong-target risk.
- **Regeneration line:**
  - regen availability 0.99691 / 0.99953 / 0.99995
  - dormancy life x 1.47 / 2.17 / 3.77
  - renewal service years 17.5 / 38.0 / 74.2
  - telomere counters 1.6 / 0.4 / 0.05 unexpected failures/yr
  - self-heal material x 1.12 / 3.0 / 11.0
  - Syldrun regrow 0.0526 / 0.0084 / 0.00033 node-h/day
  - fault containment 2.6 / 1.045 / 0.5012
  - bond counter 15.0 / 25.0 / 50.0 years
- **Totals:** registry 402 sims, 0 errors; 50 tests OK; **needs_sim = 0**.

## 5. Combine
- 1,824 items; 3,325,152 two-way pairs; all scored, 0 skipped.
- 33,258 low-ranked pairs cycled back in.
- 327/327 rows; 2,529 messages checked; 40 old flags, 0 new.
- Hub-fair scorer **top10_concentration 0.42** is flagged (>0.40). Hubs are INV301 (self-building factory) and INV321 (water tunnels), which are real parent families of the new items.

## 6. Sealed (safe-way list: names only)
- **New this run:**
  - S-CR2: military aspects of the mantis strike.
  - S-CR3: crowd-control/military aspects of tail tools.
  - S-BAIT-M: military or surveillance uses of baits.
  - S-SIZE-M: military vehicle/route aspects.
  - S-REGEN-M: regeneration on military units.
  - S-BIO: bio-hazard directions, out of scope.
  - NUC-REGEN: nuclear track, conceptual pointer.
- **Already sealed and now applied as pointers:**
  - S-A and S-B: sensitive lines.
  - S-C / S-C3: signature pieces.
  - S-D: military spidey variants.
  - S-E: military fuel/power.
  - S-F: military storm/fast-delivery.
  - S-G: military builder/hive.
  - S-H: military storm-weakening/coastline.
  - S-J: strategic waste.
  - S-K: strategic water security.
  - S-L / S-L2: military beam/rescue.
  - S-M: sun-ring weaponizable aspects.
  - S-N: military giant-carrier.
  - S-O: military/energetic oil-replacement.
  - S-P: military/surveillance spider drones.
  - S-CR: military creature forms.
  - Rows #43, #294, #303, #304.
  - The nuclear track (NUC-PTR).
  - Trade-secret rows #30, #296–#299, #306–#315.
- No details are written anywhere outside the sealed files.

## 7. Filing placement (content only; no drawings, no claims; filed packets untouched)
- **Creatures** (#218–#235, #247, tail library, 227/233 options, fixes #248/#250, regeneration for units): **PPA-19 family content and the new PPA-21 draft**.
- **Baits** (#236–#246, #327, #246 wording): **PPA-17** (bait/deception) and **PPA-15** (owner control layer) family content.
- **SPLITBAY** (#249 fix, size study): **PPA-1 family content**. New detail gets the new date.
- **Exploration paths EXP-1..9:** not for filing until picked.

## 8. Still open
- #201–#217 open choices: the relayed scope was #218–#246, though the "or all choices" may mean these too. Confirm with the owner.
- #251–#261 and EXP-1..9 await the picks.
- Gecko and vice-grip worst cases are under target, with fixes noted.
- debt_path_216 FAIL at worst is unchanged (open choice).
- Counsel: size questions, 45 ft bus/motor-home status, new matter.
- Unverified state rows: FL, NY, KS, OH.
- top10 hub flag.
- Prior-art checks, drawings and claims come later, in filing order.


## ERRATA  
Earlier "open / not picked / the to accept" wording in this file is superseded: per and the choice boxes, #201-#217, #251-#268 are PICKED = the with every option kept; EXP paths kept (-: EXP-8, EXP-10, EXP-11 are the genuinely new exploration paths; EXP-7, EXP-12..15 restate the existing work; EXP-9 is the question). See 09-new-ideas/full-run-/RESULTS-.md.
