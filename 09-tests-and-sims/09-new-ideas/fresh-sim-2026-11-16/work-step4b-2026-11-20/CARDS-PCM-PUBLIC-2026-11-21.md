# SOLVING CARDS — PCM gate-encasement / melt-refreeze, and public components in the combo (–)

Written: | America/Los_Angeles

Hint-free numbered cards for project to solve. Nothing here is auto-adopted. Nothing is acted on until a decision is made. optional-engineering options, if any, stay only in a sealed file.

Models / pointers, not proof. No invented numbers. Nothing filed / sent / paid. Inventorship 100% the project. Trade-secret material specifics are not in this file.

Sources: `COMBINED---2026-11-21.md` and the unique headlines (worst 1.067, mid 5.000, best 20.993).

How to use a card: pick a letter, or write your own solution in the blank. The card states measured facts and asks a decision. It does not hand you a finished invention.

## How to read HEAT-TEST-GATED

- **YES** — a measured jump appears in the model *if* a real-world cooling / heat test supports a higher heat or power envelope than the conservative numbers used for that case.
- **PARTIAL** — cooling can move the number, but not all the way to the target named on the card. Another limiter remains.
- **CONDITIONAL** — the jump appears only if a clearly labeled extra assumption is also true (called out on the card).
- **NO** — cooling passing would not, by itself, change this item.

Yardstick: 2.8 TB/s is the public Micron HBM4 peak, one direction. It is a comparison gate, not a physics law.

## Facts already measured (not a card)

Published unique headlines (SMALL): **worst 1.067** (does not clear 2.8), **mid 5.000**, **best 20.993**. Adding the PCM and public-casing knobs does not change those sustained numbers.

---

## CARD M1 — PCM encasement as a sustained 2.8 fix 

**HEAT-TEST-GATED: NO** as a sustained / always-on 2.8 fix.

Facts: a phase-change fill is a *buffer*, not a heat sink. Under a continuous load the fill melts, saturates, and the heat still has to leave at the same average rate. With this lever on, unique-worst stays **1.067**, mid stays **5.000**, best stays **20.993**. A heat-transparent casing is a low-resistance path; it does not remove heat by itself. This does not cut energy-per-bit, so it does not use less power for the same work.

Choose one (or write your own):

- **A.** Keep this as a logged burst / duty-cycle buffer idea, and do not treat it as a sustained unique-worst 2.8 fix.
- **B.** Write your own later lab test of sustained (always-on) behavior with the buffer saturated, before assigning a sustained bandwidth number.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## CARD M2 — PCM encasement for bursts and downtime refreeze 

**HEAT-TEST-GATED: PARTIAL / CONDITIONAL.** A real fill-capacity and refreeze test is needed. Even a generous labeled burst still does not take unique-worst past 2.8.

Facts: buffering heat during a burst is real. If a burst is heat-buffered enough to look like a mid or best heat envelope (labeled, not proof; duration needs_sim), unique-worst can go **1.067 → 1.198**, then it hits the store-feed wall, still under 2.8. Mid stays 5.000 (energy cap). After the fill is melted, you are back at the sustained number. Refreeze during downtime costs energy and only helps if there is real downtime and the cooler can actually refreeze the chosen fill (melt-temperature match stays needs_sim). Duty-cycling unique-worst, even at 10% on, still peaks at **1.198** and the average falls because the stack is off part of the time.

Choose one (or write your own):

- **A.** Keep this as a logged needs_sim burst / duty-cycle buffer, knowing unique-worst still meets store-feed at about 1.198 and does not clear 2.8.
- **B.** Write your own later lab test (fill capacity, melt/refreeze temperature, downtime needed, net energy after refreeze) before assigning a burst or duty-cycle bandwidth number.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

## CARD Q1 — Public components in the combo, and what is actually “the” 

**HEAT-TEST-GATED: NO** (this is a labeling and patent-framing question, not a heat result). Including the public pieces did not change the numbers.

Facts: public / known components are now in the combo and clearly marked PUBLIC (including already-used public knobs on the unique winners, plus known PCM classes and known casings/spreaders). Turning those new public knobs on does not change 1.067 / 5.000 / 20.993. Honest framing, not legal advice: a public element standing alone is prior art and is not the. A novel, non-obvious combination, or a new use or arrangement, can be patentable, but the claim has to rest on the specific arrangement and use, not on the public parts standing alone. Public parts do not become the just because they sit next to the ideas. This is on the counsel list for counsel / the Dec 7 referral. Nothing has been sent or filed.

Choose one (or write your own):

- **A.** Keep public parts labeled PUBLIC, and ask counsel to confirm the combination-novelty framing before any claim language is drafted around them.
- **B.** Write your own note for counsel about which arrangement you want treated as the invention, keeping public parts labeled public.
- **C.** Leave this for later.
- **D.** Your own solution: ________________________________

---

Cards produced only. None acted on.
