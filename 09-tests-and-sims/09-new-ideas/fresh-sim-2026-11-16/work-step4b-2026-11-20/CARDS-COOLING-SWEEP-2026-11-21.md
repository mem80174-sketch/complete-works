# SOLVING CARDS — all-states cooling sweep and system-wide network (–)

Written: | America/Los_Angeles

Hint-free numbered cards for project to solve. Nothing here is auto-adopted. Nothing is acted on until a decision is made. optional-engineering options, if any, stay only in a sealed file.

Models / pointers, not proof. No invented numbers. Nothing filed / sent / paid. Inventorship 100% the project. Trade-secret material specifics are not in this file. Nothing was cut because it is hard to build; hard items are tiered.

Sources: `COMBINED---2026-11-21.md` and the unique headlines (worst 1.067, mid 5.000, best 20.993).

How to use a card: pick a letter, or write your own solution in the blank.

## How to read HEAT-TEST-GATED

- **YES** — a measured jump appears if a real-world cooling / heat test supports a higher heat or power envelope than the conservative numbers for that case.
- **PARTIAL** — cooling can move the number, but not all the way to the target named on the card. Another limiter remains.
- **CONDITIONAL** — the jump appears only if a clearly labeled extra assumption is also true.
- **NO** — cooling passing would not, by itself, change this item.

Yardstick: 2.8 TB/s is the public Micron HBM4 peak, one direction. It is a comparison gate, not a physics law.

## Facts already measured (not a card)

No all-states or system-wide cooling combo in this sweep clears unique-worst 2.8. A generous cooling envelope can take unique-worst **1.067 → 1.198**, or **1.258** if already-modeled extra vein access paths also move feed. Mid and best already clear 2.8. Turning every cooling-related knob on at once hurts mid and best.

---

## CARD K1 — The unique-worst 2.8 target, after the full cooling sweep

**HEAT-TEST-GATED: PARTIAL.** Cooling can move unique-worst toward 1.198 (or 1.258 with extra access paths). It does not clear 2.8. The remaining wall is store-feed, not “more cooling of the same feed wall.”

Facts: air, liquid, solid, metal, gel, PCM, supers, veins, point-cooling, heat-stretch, waves, and a system-wide network were all included. Public methods were included and marked PUBLIC. None of those combos took unique-worst past 2.8 in this model. Mid stays 5.000 under cooling-only moves (already over 2.8). Best stays 20.993 (already far over).

Choose one (or write your own):

- **A.** Accept this cooling ceiling for unique-worst, and work the remaining store-feed path with ideas already in your inventions master, writing your own approach.
- **B.** Start with a real-world cooling test anyway, knowing the modeled jump still meets store-feed at about 1.198 (or 1.258 with extra access paths), and then work the feed path.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## CARD K2 — Veins: keep as the system-wide distribution method, or wait on a lab number

**HEAT-TEST-GATED: PARTIAL** as coolant channels (HTC stays needs_sim). **NO** as a claim that veins numerically win ev() or clear 2.8.

Facts: you asked the search to decide whether veins are best. As a numeric cooling champion, they do not win in ev(). As already-modeled access paths they can raise unique-worst’s remaining feed wall 1.198 → 1.258 (still under 2.8) and can *hurt* mid (5.000 → 4.717) unless the store budget also grows. As coolant channels they are a strong way to run cooling through the whole system, but the extra heat-transfer number is still needs_sim. Micro-veins through every sub-piece are a higher manufacturing tier; they were not cut.

Choose one (or write your own):

- **A.** Keep vein / tree channels as the preferred way to *distribute* cooling system-wide, without treating them as a unique-worst 2.8 fix or as a proven numeric winner over a well-built liquid loop.
- **B.** Write your own later lab or layout test of vein coolant channels (uniformity, pressure drop, clogs, leak risk) before assigning a bandwidth number.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## CARD K3 — System-wide cooling through every component 

**HEAT-TEST-GATED: PARTIAL.** More even, more complete cooling is the right architecture. Total heat still has to leave the system. Unique-worst still meets store-feed.

Facts: a network that runs through chip/core, GPU, board, racks, optical HBM, prism memory, gate, lanes, and stores can cool more sub-pieces. Pumping power becomes extra heat. Leak paths and plumbing complexity are real. Board and rack manifolds are closer to buildable now; through-everything, including optical interiors, is a higher tier. Public rack/facility loops stay labeled PUBLIC. The idea was not cut because it is hard.

Choose one (or write your own):

- **A.** Keep the system-wide network in the set, split by manufacturing tier (board/rack now-or-moderate; through-everything as a higher tier), knowing it does not by itself clear unique-worst 2.8.
- **B.** Write your own later build plan (which components are looped first, leak and pump limits) before claiming a system-wide cooling number.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## CARD K4 — Manufacturing tiers: nothing dropped

**HEAT-TEST-GATED: NO** (this is a keep-and-tier rule, not a heat result).

Facts: every option in the sweep was kept. Air, public liquids, and public spreaders are buildable now. Point-cooling, PCM encasement, heat-stretch, pulsatile flow, package-scale veins, and board/rack manifolds are moderate or mixed. Micro-veins through every sub-piece, through-optics cooling, and supers (superfluids / supercritical and similar) are hard-future / higher tier. You asked that anything not yet buildable simply go to a higher tier, not be sacrificed.

Choose one (or write your own):

- **A.** Keep this tiering as the working rule: nothing is dropped for being hard to build; hard items sit in a higher tier.
- **B.** Write your own later cut of which tier you want to build first, without deleting the higher-tier items from the catalog.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## CARD K5 — Mid 5.000 toward 5.6 is not a cooling result

**HEAT-TEST-GATED: CONDITIONAL.** More cooling does not lift mid 5.000 while the store energy cap binds. 5.620 appears only under a labeled store-budget assumption, not as a cooling proof.

Facts: best-envelope cooling leaves mid at 5.000. Extra vein access paths alone can drop mid to 4.717. A labeled assumption that the mid store budget scales with a best heat envelope can show 5.620 (or 6.463 with those extra paths). That assumption is not adopted.

Choose one (or write your own):

- **A.** Treat mid 5.6 as a store-budget / energy-per-bit question, not as something more cooling will finish on its own.
- **B.** Write your own later test of whether the mid store budget is itself heat-limited, knowing that is a labeled assumption.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

Cards produced only. None acted on.
