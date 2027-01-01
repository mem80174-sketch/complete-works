# SOLVING CARDS — lanes, gates, waves, point-cooling, stacks, and the device family (–)

Written: | America/Los_Angeles

Hint-free numbered cards for project to solve. Nothing here is auto-adopted. Nothing is acted on until a decision is made. optional-engineering options, if any, stay only in a sealed file.

Models / pointers, not proof. No invented numbers. Nothing filed / sent / paid. Inventorship 100% the project. Trade secrets are not in this file.

Sources: `COMBINED---2026-11-21.md`, the unique headlines from the last SMART-COMPLETE (worst 1.067, mid 5.000, best 20.993), and the focused JSON sweeps from this batch.

How to use a card: pick a letter, or write your own solution in the blank. The card states measured facts and asks a decision. It does not hand you a finished invention.

## How to read HEAT-TEST-GATED

- **YES** — a measured jump appears in the model *if* a real-world cooling / heat test supports a higher heat or power envelope than the conservative numbers used for that case.
- **PARTIAL** — cooling can move the number, but not all the way to the target named on the card. Another limiter remains.
- **CONDITIONAL** — the jump appears only if a clearly labeled extra assumption is also true (called out on the card).
- **NO** — cooling passing would not, by itself, change this item.

Yardstick used in the facts: 2.8 TB/s is the public Micron HBM4 peak, one direction. It is a comparison gate, not a physics law.

## Facts already measured (not a card)

Published unique headlines (SMALL): **worst 1.067** (does not clear 2.8), **mid 5.000**, **best 20.993**.

After this whole batch (lanes, gates, waves, point-cooling, stacks): **no lever, by itself, lifts unique-worst past 2.8 without hitting the aggregate or volumetric heat wall, or the store-feed wall.** A generous cooling envelope on unique-worst still stops at about **1.198**. Mid already clears 2.8; best is already far above.

---

## CARD L1 — Reversed lanes vs conventional 

**HEAT-TEST-GATED: NO.**

Facts: on the unique winners, the reversed family (fast pre-gate, rate ≥ 64, wider post) is worse, not better (unique-worst 0.716 vs 1.067; mid 3.415 vs 5.000; best 14.075 vs 20.993), because the fast pre-gate pays SerDes energy. Conventional P8 at rate 32 stays better. Sweeping count × width can raise *feed* (unique-worst feed 1.198 → 1.875 at banks ×2) but unique-worst *ach* stays 1.067, still link-power limited, still under 2.8.

Choose one (or write your own):

- **A.** Keep the conventional wide-and-slow pre-gate (P8 @ 32) as the working lane family, and treat the reversed family as measured-worse on these headlines.
- **B.** Write your own later lab or layout test for a reversed geometry before assigning it a bandwidth number.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## CARD G1 — Gate shape and size 

**HEAT-TEST-GATED: NO** (this is a packing / geometry result already inside the model).

Facts: the best already-modeled shape + die on unique-worst is the pillar, single centre round (to ~1/3 depth), die 16, ach **1.146**, still under 2.8, still link-power limited, feed still 1.198. On unique-best, the same family at die 20 can reach the **21.238** feed wall. Mid stays 5.000 (energy cap). These are not adopted into the published unique SMALL headlines (those used many-small-square, die 14).

Choose one (or write your own):

- **A.** Keep the published unique SMALL headlines as-is, and treat 1.146 / 21.238 as a geometry sensitivity, not a new adopted headline.
- **B.** Write your own later layout pass around the single-centre-round / die-size family, knowing unique-worst still would not clear 2.8 on this model.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## CARD G2 — Many gates of different sizes 

**HEAT-TEST-GATED: NO** for same-package gates. Independent modules are scale-out, not a per-stack 2.8 clear.

Facts: N = 2 / 4 / 8 gates on the **same package** (shared power cap) do not raise ach when the limiter is already link power or store feed (unique-worst stays 1.067). N **independent** modules give N × 1.067 as a system total (N=4 is 4.268), but each module is still 1.067 and does not itself clear 2.8.

Choose one (or write your own):

- **A.** Treat many same-package gates as already-searched, with no unique-worst lift, and treat independent modules as system scale-out only.
- **B.** Write your own later plan for independent modules as a system (not a single-stack) target.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## CARD W1 — Wave / viscosity flow 

**HEAT-TEST-GATED: PARTIAL.**

Facts: pulsatile / oscillatory flow can enhance convection (real, bounded). Pumping costs power that becomes heat. It does not cut energy-per-bit. Exact net gain stays needs_sim. Even a generous labeled heat envelope (if this looked like the mid or best pcap / T — not a measured number, not adopted) takes unique-worst **1.067 → 1.198**, still under 2.8 (store-feed). This is not a second, stacked gain on top of the already-logged wave idea.

Choose one (or write your own):

- **A.** Keep this as a logged needs_sim cooling enhancement, knowing the modeled ceiling on unique-worst is about 1.198.
- **B.** Write your own later lab test (oscillation amplitude, frequency, net HTC after pumping) before assigning a bandwidth number.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## CARD P1 — Intense cooling at the gate, plus max feed, plus boosts on both sides 

**HEAT-TEST-GATED: PARTIAL** for the cooling-at-the-gate part. **NO** as a sustained "fast sides compensate" claim.

Facts: cooling at the heat source is the right place and can raise *sustained* throughput, bounded. H4 is already on in the unique-worst winner; any further point-cooling number stays needs_sim. A generous best-envelope cooling pointer still stops at **1.198**. Adding a labeled 2× banks and 2× post width ("feed as much as possible") can take unique-worst to **1.875**, still under 2.8. Mid stays 5.000 because the store energy cap still binds. In steady state, a series path is limited by its slowest stage: faster sides do not raise sustained throughput above the gate — only bursts, buffering, and latency (HPL1 unique-worst burst is 1.118, still under 2.8).

Choose one (or write your own):

- **A.** Keep point-cooling at the gate as the right *place* to test, knowing unique-worst still meets the store-feed wall at about 1.198 (or 1.875 only with a labeled extra feed-area assumption), and treat dual-side boosts as burst / latency only.
- **B.** Write your own later lab test of local cooling at the gate, and a separate test of burst / buffering on the sides, before combining them into a bandwidth claim.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## CARD S1 — Parallel stacks: small lanes within / above / under the large 

**HEAT-TEST-GATED: PARTIAL** (cooling-scales ceiling 1.198). A 2.8 clear at N=4 is **CONDITIONAL** on scaling the entire heat *and* store budget with the stack — which vertical packing makes harder, not easier.

Facts: stacking can raise channels per footprint (a real density / routing win) but concentrates heat vertically. On unique-worst, more stacked lanes on the **same** heat budget leave ach at **1.067** and do not clear 2.8. If cooling scales but feed does not, the ceiling is still **1.198**. If pcap, banks, and mem_cap are all multiplied by N (labeled, not proof): N=2 is 2.134 (still under 2.8); N=4 is 4.268 — that is N copies of the budget, not a free 3D-lane density win. Mid and best, with no extra budget, stay 5.000 and 20.993.

Choose one (or write your own):

- **A.** Keep stacked / nested lanes logged as a density and routing idea, and do not treat them as a unique-worst 2.8 fix on a shared heat budget.
- **B.** Write your own later lab or layout test of stack depth, nest crosstalk, and volumetric heat, before assigning a bandwidth number.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## CARD F1 — Unique-worst 2.8, without just more cooling (chip / core / optical path)

**HEAT-TEST-GATED: PARTIAL** for any further cooling (ceiling still about 1.198). The remaining wall is **not** only heat.

Facts: after every honest cooling envelope in this batch, unique-worst still meets **store-feed / feed_raw ≈ 1.198**, under 2.8. Geometry can give a small non-thermal lift (1.067 → 1.146 in the already-modeled shape/die table) and still not clear 2.8. Residual link-efficiency knobs already in the model (right-places coating, a larger FSR) are small and still under 2.8. "The best chips in the world work" is true at the mid and best envelopes (5.000 and 20.993 already clear 2.8); the conservative worst-case envelope, plus the store-feed path, is what is still short.

Choose one (or write your own):

- **A.** Work the remaining unique-worst limiter (the store-feed path) with ideas already in your inventions master, and write your own approach, rather than adding more cooling to the same feed wall.
- **B.** Start with a real-world cooling test anyway, knowing the modeled jump on this combo stops at about 1.198, and then work the feed path.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## CARD F2 — Mid 5.000 toward 5.6, without just more cooling 

**HEAT-TEST-GATED: CONDITIONAL.** More cooling does not lift mid 5.000 while the store energy-per-bit cap binds. A lift toward 5.6 appears only under a labeled extra store-budget assumption, or a further energy-per-bit cut.

Facts: P13 (store energy ×0.5) is already on in the unique-mid winner. Mid system ach stays 5.000 under point-cooling, wave-cooling, gate-shape, lane-sweep, and same-pcap stacks. feed_raw is 5.620 — if the energy cap moved, the model can show 5.620 (not proof). Link can already sit at 5.147 (HPL1 peak 5.577), unused until feed moves.

Choose one (or write your own):

- **A.** Work a further store energy-per-bit or store-budget idea already in your inventions master, and write your own approach.
- **B.** Write your own later test of whether the mid store budget is itself heat-limited, knowing that is a labeled assumption, not a current result.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## CARD F3 — Unique-best headroom, without just more cooling 

**HEAT-TEST-GATED: NO** as a requirement to stay above 2.8 (already 20.993). Residual moves are small.

Facts: unique-best is already far above 2.8. The leftover wall is store-feed at **21.238**. Right-places coating or the better shape/die family can reach that feed wall. HPL1 burst also hits 21.238. 2× post banks can raise feed to 23.810, unused while link power still binds at 20.993. More cooling of an already-best envelope does not, by itself, raise the published 20.993.

Choose one (or write your own):

- **A.** Leave unique-best at the published 20.993, and treat 21.238 as the already-modeled feed wall.
- **B.** Write your own later efficiency or packing pass aimed at that 21.238 wall, not at more cooling.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## CARD F4 — GPU, board, and rack: per-stack vs system 

**HEAT-TEST-GATED: NO** as a way to call scale-out a single-stack 2.8 clear.

Facts: mid and best already clear 2.8 on a single stack under those envelopes. Unique-worst does not. N independent modules (or N independently cooled and fed stacks) raise *system* throughput as N × per-stack, including N=4 × 1.067 = 4.268, but each stack is still 1.067. Same-package copies share one power cap and do not give that multiplier.

Choose one (or write your own):

- **A.** Keep per-stack and system-scale-out numbers separate, and do not treat a rack or board total as a single-stack 2.8 clear.
- **B.** Write your own later system target (how many modules, what is being counted) before comparing to 2.8.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## CARD F5 — Optical HBM / prism memory family, without just more cooling 

**HEAT-TEST-GATED: PARTIAL** for any cooling of the link or the store. Residual non-thermal room is in feed, packing, and already-searched efficiency, not a second color count.

Facts: colors / prisms are already searched as WDM (more colors do not win the unique-worst headline). Right-places coating is a small real efficiency lift (unique-worst 1.067 → 1.084). Converter pairs do not cut total energy. 3D lane stacks help density and routing but worsen volumetric heat unless cooling scales — and even then unique-worst hits store-feed at 1.198. The non-thermal walls that remain are the store-feed path (worst) and the store energy cap (mid).

Choose one (or write your own):

- **A.** Work the remaining store-feed / store-energy path on this family with ideas already in your inventions master, and write your own approach.
- **B.** Write your own later lab list (store feed, packing, insertion loss) that is not "add more cooling."
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

Cards produced only. None acted on.
