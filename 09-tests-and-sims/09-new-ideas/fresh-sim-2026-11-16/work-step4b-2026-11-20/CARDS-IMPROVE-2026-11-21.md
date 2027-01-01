# SOLVING CARDS — improve 2.8 / worst / mid / best, and anything else 
Written: | America/Los_Angeles

Hint-free numbered cards for project to solve. Nothing here is auto-adopted. Nothing is acted on until a decision is made. optional-engineering options, if any, are only in the sealed file, not in this one.

Models / pointers, not proof. No invented numbers. Nothing filed / sent / paid. Inventorship 100% the project. Trade secrets are not in this file.

Sources: SMART-COMPLETE unique headlines (SMALL grid) from `STEP4-SMART-COMPLETE---2026-11-21.md`, and the focused HPL1 burst sim `HPL1-BURST--2026-11-21.md`.

How to use a card: pick a letter, or write your own solution in the blank. The card states measured facts and asks a decision. It does not hand you a finished invention.

## How to read HEAT-TEST-GATED

project : the heat thing is holding results back and needs real-world tests; if the cooling passes those tests, results will probably jump ahead.

A card is marked:

- **HEAT-TEST-GATED: YES** — a measured jump appears in the model *if* a real-world cooling / heat test supports a higher heat or power envelope than the conservative numbers used for that case.
- **HEAT-TEST-GATED: PARTIAL** — cooling can move the number, but not all the way to the target named on the card. Another limiter remains.
- **HEAT-TEST-GATED: CONDITIONAL** — the jump appears only if a clearly labeled extra assumption is also true (called out on the card).
- **HEAT-TEST-GATED: NO** — cooling passing would not, by itself, change this item.

Important honesty about “the cooling”:

- The unique winning combos already include the cooling family as a *modeled* temperature drop. That drop is small on the published headlines (worst unique 1.046 without it vs 1.067 with it; mid 5.000 unchanged, already feed-limited; best 20.568 → 20.993).
- The bigger modeled jump is **not** “turn that knob on.” It is whether lab tests show the conservative heat / power envelope (especially worst-case package power and temperature) was pessimistic, and whether the optical-store power budget is also heat-limited.
- Until those tests exist, these remain models / pointers, not proof.

Yardstick used in the facts: 2.8 TB/s is the public Micron HBM4 peak, one direction. It is a comparison gate, not a physics law.

## Facts already measured (not a card)

Published unique headlines (SMALL): **worst 1.067** (does not clear 2.8), **mid 5.000**, **best 20.993**. Full-grid the+public best-subset is 23.81 (store-feed limited). Mid already clears 2.8; worst does not.

HPL1 burst / peak, on those same unique winners, honest thermal-gated sustained vs electrical volley peak (SMALL):

- Worst: sustained stays 1.067; system burst **1.118** (+0.051, +4.8%). Still under 2.8. Still under feed 1.198.
- Mid 5.000: system burst stays **5.000** (feed wall). Link peak rises 5.147 → 5.577, unused until feed moves.
- Best: system burst **21.238** (+0.245, hits feed). Link peak 22.548.
- Burst *duration* and a larger fire-at-will peak-to-average stay **needs_sim**.

---

## CARD 1 — (a) Worst case (1.067, must clear 2.8)

**HEAT-TEST-GATED: PARTIAL — cooling can raise 1.067 toward 1.198; it does not, by itself, clear 2.8.**

Facts:

- The unique-worst winner is link-power limited at 1.067, with a store-feed cap of 1.198 (feed_raw wall).
- If the worst-case power envelope is allowed to rise to the mid or best *pcap* values (thermal-only swap; other worst-case parameters stay), achieved bandwidth becomes **1.198** and the limiter becomes store feed. Still under 2.8.
- Even if the store’s energy budget is assumed to scale with that power envelope (a labeled assumption, only if that budget is itself heat-limited), feed_raw stays 1.198, so the system number stays 1.198.
- HPL1’s measured burst on this combo is 1.118 (SMALL) or 1.198 (FULL, feed wall). Still under 2.8.
- Clearing 2.8 in worst case therefore needs the remaining limiter — the store-feed path (and enough energy budget to support a higher feed) — not only a passing cooling test.

Choose one (or write your own):

- **A.** Start with a real-world cooling test, then come back to this number.
- **B.** Start with the remaining limiter (the store-feed path), using only ideas already in your inventions master, and write your own approach.
- **C.** Work both, in an order you choose.
- **D.** Leave this for later.
- **E.** Your own solution: ________________________________

---

## CARD 2 — (b) Mid case (5.000, reach 5.6)

**HEAT-TEST-GATED: CONDITIONAL on the 5.000 headline; YES for the thinner mid minset (2.890), which still would not reach 5.6.**

Facts:

- The unique-mid headline 5.000 is already store-feed limited (energy-budget cap 5.000, feed_raw 5.620). Raising only the *link* power envelope does not move 5.000.
- **If** the store power budget is also heat-limited and is scaled with pcap toward the best envelope (labeled assumption, not proof), the model gives **5.620**, which would reach 5.6. Without that assumption, 5.000 stays 5.000 until the feed path moves.
- The thinner mid minset that first cleared 2.8 (2.890, still link-power limited, feed 4.014) **is** heat-limited: raising pcap toward the best envelope jumps **2.890 → 4.014**. That is a real modeled jump if cooling passes, but it is still short of 5.6.
- HPL1 does not lift the 5.000 system number (feed already binds). On the 2.890 minset, HPL1 burst is 3.093 before any cooling change.

Choose one (or write your own):

- **A.** Make a real-world cooling test also answer whether the store’s power budget is heat-limited (the condition for 5.000 → 5.620 in the model).
- **B.** Work the store-feed path first, using only ideas already in your inventions master, and write your own approach.
- **C.** Work both, in an order you choose.
- **D.** Leave this for later.
- **E.** Your own solution: ________________________________

---

## CARD 3 — (c) Best case (published ~21.0)

**HEAT-TEST-GATED: PARTIAL — a small step to 21.238 is already available as HPL1 burst, or as sustained if heat no longer clips that electrical headroom. Bigger best-case moves are a feed-path question.**

Facts:

- Unique-best SMALL headline is 20.993, link-power limited, feed 21.238.
- HPL1 system burst on that combo is **21.238** (feed wall). If a cooling / heat test says the heat clip can come off while the PDN still delivers HPL1’s electrical headroom, honest *sustained* can also reach 21.238.
- The published full-grid the+public best-subset is already **23.81**, store-feed limited. Further best-case gains, in this model, need the feed path (or a later, still-honest sim of something not yet quantified).
- H4’s modeled temperature drop is already in this unique winner (20.568 without it vs 20.993 with it on SMALL).

Choose one (or write your own):

- **A.** Take the measured HPL1 burst (21.238) as the next increment and wait on lab heat tests before claiming it as sustained.
- **B.** Work the store-feed path for a larger best-case move, using only ideas already in your inventions master, and write your own approach.
- **C.** Work both, in an order you choose.
- **D.** Leave this for later.
- **E.** Your own solution: ________________________________

---

## CARD 4 — (d) The 2.8 HBM4 gate itself

**HEAT-TEST-GATED: NO** — this card is about which comparison gate you want to keep. Whether a *case* clears 2.8 is Cards 1 and 2. Changing the yardstick does not improve the invention.

Facts:

- 2.8 TB/s is the public Micron HBM4 peak, one direction, used as the model’s published yardstick.
- Mid unique already clears it (5.000). Best unique already clears it (20.993). Worst unique does not (1.067), and cooling alone does not make it (Card 1).
- Public announced competitor figures already recorded in the last combine writeup: Microsoft Maia 300 18 TB/s HBM4, NVIDIA Rubin 19.2 TB/s HBM4. Those are comparison facts, not a request to change your design.

Choose one (or write your own):

- **A.** Keep 2.8 as the public one-direction peak yardstick for step 4.
- **B.** Keep 2.8, and also keep a counsel-only table vs the announced 18 / 19.2 figures (no marketing use until you say so).
- **C.** Write a different comparison rule of your own.
- **D.** Leave this for later.
- **E.** Your own solution: ________________________________

---

## CARD 5 — (e) HPL1 burst: accept the first-order number, or wait on a lab duration / peak-to-average

**HEAT-TEST-GATED: YES for how long a volley can last (thermal time-constant and PDN). NO for inventing a larger peak-to-average — that stays needs_sim until you have a measured number.**

Facts:

- Measured first-order burst / peak contribution (recovered uncoordinated margin, used as a volley): **+4.8% worst / +7.0% mid / +7.2% best** on the *link*, and the system lifts in the “Facts already measured” section.
- Honest sustained does not rise with HPL1 while heat still binds.
- Burst duration was not assigned a number. A larger fire-at-will peak at a lower duty was not assigned a number. Mixed-lane artillery utilization as a separate multiplier was not assigned a number.

Choose one (or write your own):

- **A.** Use the measured first-order burst figures (4.8 / 7.0 / 7.2%, and the system numbers above) as the HPL1 burst result for now.
- **B.** Commission a real-world measurement of volley duration and peak-to-average before treating burst as more than this first-order figure.
- **C.** Write your own refinement of the volley / artillery picture, as a new idea of yours, for a later honest sim.
- **D.** Leave this for later.
- **E.** Your own solution: ________________________________

---

## CARD 6 — (e) Anything else already on the table that is not a bandwidth number

**HEAT-TEST-GATED: NO** for these items as bandwidth. They stay architecture / process (needs_sim for TB/s, no invented number).

Facts:

- Stores (energy / data buffers) are already modeled as burst / timing / peak-shave only — not a new energy source, and they do not raise sustained heat-limited TB/s.
- Syldrun Section-D items already logged and registered: ARCHIVE / LIBRARY / STORAGE ROOMS, inventorship-preservation (secure hand-off, backups / logs), cards-and-solve, view-only OBSERVERS. These are design / process safeguards, not bandwidth levers.
- The HS2 / P1 numeric follow-up from the last combine did not invent a higher headline.

Choose one (or write your own):

- **A.** Leave these as architecture / process items (no bandwidth number until a later honest sim, if you ask for one).
- **B.** Write a later containment / process test plan of your own (not a TB/s claim).
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## What this file is not

- Not a filing, not a claim, not a marketing result, not proof that cooling already works.
- Not an instruction to the analysis to act on any choice. project solves. the analysis waits.
- optional-engineering options (process / test only, no new invention) are in `OPTIONAL-DESIGN-SUGGESTIONS-.md` in this same directory, mode 600. Open that only if you want to consider them. They are not yours unless you adopt them.

Cards produced only. None acted on.
