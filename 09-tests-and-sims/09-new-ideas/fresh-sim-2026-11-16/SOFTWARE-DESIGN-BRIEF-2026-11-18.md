# Software platform design brief — the "new CUDA"

**Private. the project invention. Not filed, not sent, not published.** Prepared Pacific Time (PT). Not legal advice. Counsel judges inventorship.

[Chat quote omitted]

## 0. Source integrity (read first)

| Source | the message | How it is recorded here |
|---|---|---|
| | Software-habit answer | **Verbatim** (Section 2) |
| | Answers 1–4 (chat id) | **Verbatim** (Section 3), keeping the spelling. |
| | Pricing plan (chat id) | **Verbatim** (Section 4), keeping the spelling. |
| | Reaffirmed the free first middle tier | **Verbatim** (Section 4A) |
| | Answers to the 12 open problems (chat id) | **Verbatim** (Section 8A), keeping the spelling and numbering. |
| | Answers to follow-ups A and B (chat id) | **Verbatim** (Section 8E), keeping the spelling and numbering. |
| | Testing idea (chat id) | **Verbatim** (Section 8F) |
| | Answers to software problems 1, 3, 4, 5 (chat id) | **Verbatim** (Section 8F), keeping the spelling. |
| | Answer toward problem 2, the translator (chat id) | **Verbatim** (Section 8F), keeping the spelling. |
| | Answer toward problem 2, the translator | **Verbatim** (Section 8F), keeping the spelling. |
| | Answer toward problem 2, the translator (chat id) | **Verbatim** (Section 8F), keeping the spelling. |
| | Answer toward problem 2, the translator | **Verbatim** (Section 8F). |
| | Question toward problem 2, item 2 (chat id) | **Verbatim** (Section 8F). |
| | Answer toward problem 2, the matcher (chat id) | **Verbatim** (Section 8F), keeping the spelling. |
| | Direction: the reverses (chat id) | **Verbatim** (Section 8F). |
| | Idea: routing versions, logged as a rework of the earlier ideas (chat id) | **Verbatim** (Section 8F). |
| | The note that the 12:32 PM item is not new (chat id) | **Verbatim** (Section 8F), with the emoji. |
| | Direction: rerun and try every combination (chat id) | **Verbatim** (Section 8F). |
| | Question: is the best matcher the (chat id) | **Verbatim** (Section 8F). |
| | Follow-up: always try to beat it (chat id) | **Verbatim** (Section 8F). |
| | Idea: numbered IDs in a fixed order (chat id) | **Verbatim** (Section 8F), with the spelling. |
| | The message on exact codes | **Verbatim** (Section 8F). |
| | The message on exact codes | **Verbatim** (Section 8F). |
| | The message on exact codes | **Verbatim** (Section 8F). |
| | The message on exact codes | **Verbatim** (Section 8F). |
| | The message on rounding and timing | **Verbatim** (Section 8F). |
| | The message on rounding and timing | **Verbatim** (Section 8F). |
| | The message on rounding and timing | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F; replaced the summary). |
| Nov 18, (time not received; between 1:35 and 1:45 PM) | The message  | **Verbatim** (Section 8F). |
| Nov 18, (time not received; between 1:35 and 1:45 PM) | The message  | **Verbatim** (Section 8F). |
| Nov 18, (time not received; between 1:35 and 1:45 PM) | The message  | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F, logged late). |
| | The message | **Verbatim** (Section 8F, logged late). |
| | The message | **Verbatim** (Section 8F, logged late). |
| | The message | **Verbatim** (Section 8F, logged late). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message: priority change | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | The messages | **Verbatim** (Section 8F). |
| | The message | **Verbatim** (Section 8F). |
| | Confirmed the piece order (chat id) | **Verbatim:** "I answered this already" |
| Nov 18, after 9:54 AM | Name question (chat id) | **Verbatim:** "?" |

Rule applied: the ideas stay the; optional ideas are not folded in; optional design choices show up only as numbered choices (none are used here).

## 1. What the platform is (the decisions only)

- It is the new, better "CUDA" (software that lets the chips and hardware run work), plus a way for people on today's software to get to it. (9:18 AM and 9:40 AM)
- It must work with current software and with the new CUDA. (9:40 AM)
- It is released as several packages in a ladder, not one product. (9:40 AM, 9:48 AM)
- There are four software pieces: a **guide**, **test kits**, a **tool** and a **translator**. (9:40 AM and 9:48 AM, as recorded)
- Name: **TBD.** Names looked at and set aside by the owner: Elon, Barra, Tronix, Saifa. The owner does not need a name before filing (see Section 7).

## 2. Decision log — (verbatim)

The answer to "what would keep developers' habits while the owner reinvents the rest":

[Chat quote omitted]

What this fixes (the words, restated plainly):
1. Keep users' habits, or specific parts or cores, that they already know.
2. Improve or reinvent the rest.
3. Offer a "Segway" option so a user can go to the full new version.
4. Free is fine for the owner, if the world situation is safe for it. If not, "free but US only."

## 3. Decision log — (answers 1–4, chat id, verbatim)

The exact words, including the numbering (the owner answered 4, 3, 2, 1 in that order) and spelling:

[Chat quote omitted]

What this fixes (the words, restated plainly; the quote above controls):
- **The answer 4:** a free piece that works with current software and the new, better CUDA, so users can work on both. It has to be better, so it entices people to use the and learn the parts they don't know. Either it keeps pieces as described, or it is so similar yet better that learning it is "."
- **The answer 3:** a tier system. "). Higher tiers kept as trade secrets or just secrets. Tiers correspond to the GPU, CPU and HBM memory tiers and related system-architecture tiers. "." Go "from floor to ceiling max" so : NDAs, contracts, "the usual."
- **The answer 2:** selection open the ones reflecting secrets and tiers. The owner would ," is not sure which goes where, and says the analysis may put them in the correct order, "if not lmk." (Made specific by the 9:48 AM answer, Section 4.)
- **The answer 1:** the integrated starter one, so users get familiar with the new CUDA and feel at ease switching. Multiple software packages reflecting tiers:  max." The hybrids reflect middle tiers of the inventions (not the best components, materials or designs, and not the worst), ."

## 4. Decision log — (pricing plan, chat id, verbatim)

The exact words, including the spelling:

[Chat quote omitted]

What this fixes (the words, restated plainly; the quote above controls):
- **Guide:** free for the bottom three tiers.
- **Test kits:** match the middle-tier progression. **.
- **Middle:** about 4 tiers ("this step say 4"). noted the count can be adjusted.
- **Top tiers:** "most is paid accordingly."
- The owner also asked whether the name can be anything or should be like CUDA and stand for something (Section 7).

## 4A. Decision log — (reaffirmation, verbatim)

[Chat quote omitted]

This repeats what the owner already said at 9:48 AM (""). The source of the rule is the **9:48 AM** answer; 10:00 AM reaffirms it. Result: the first middle tier (the test-kit entry) is free, and paid pricing starts at the second middle tier.

## 5. Order of the four pieces (derived from the words, confirmed, refined at 10:30 AM)

Derived from the 9:48 AM answer, confirmed at 9:57 AM ("I answered this already"), and refined by the 10:30 AM answers 7 and 8 (Section 8A):

| Order | Piece | Who it is for (the 10:30 AM words) | Where it sits | Price (the words) |
|---|---|---|---|---|
| 1 | **Guide** | "for beginners" | Bottom three tiers | Free |
| 2 | **Test kits** | "for PC 'elites' and so on" | Middle tiers (at least 4) | First middle tier free (9:48 AM "entry is free"; reaffirmed 10:00 AM); paid from the second middle tier, rising, reasonable or slightly discounted; prices "based on markets" |
| 3 | **Tool** ("tool first", 10:30 AM answer 8) | "for mid level companies and products" | Upper middle, into the first top tier (sorting the owner delegated, Section 6) | Paid |
| 4 | **" | Top tiers | Paid |

Swap option (the 10:30 AM answer 8): preferred customers who bought prior models can get ."

## 6. How the software maps onto the existing hardware structure

The existing hardware structure (from the tier work): **Commercial / Military / Private** (C/M/P, worst to best, released C then M then P); cost/speed tiers **cheapest/fastest, in-between, best-in-slot** (with the Nov 18 axes ease of manufacturing, time to build, and cost); selling generations **Gen-1 to Gen-4** (Gen-2.5 mid-cycle); sourcing regions **US / US + allies / global**.

| Hardware structure | What selected for software | Source |
|---|---|---|
| Bottom tiers (lowest three) | Guide free. Starter hybrid so users get familiar with the new CUDA. Works with current software. | 9:40, 9:48 |
| Middle tiers (about 4, adjustable) | Test kits: **first middle tier free**, paid from the second middle tier at rising reasonable prices. Middle hybrids built from mid-tier parts. | 9:40, 9:48 (reaffirmed 10:00) |
| Mid-high to max tiers | Full new CUDA. Tool and translator. Mostly paid. | 9:40, 9:48 |
| **Commercial** line | Low/Commercial tiers free. | 9:40 |
| **Military** line (generic only) | Secret. Under NDAs and contracts. | 9:40 |
| **Private** line | Secret. Under NDAs and contracts. | 9:40 |
| Matched hardware | The GPU, CPU and HBM, and all invention tiers from floor to ceiling, including space. | 9:40 |
| **US / US + allies / global** | Free if the world situation is safe, otherwise "free but US only" (9:18). Settled tier by tier in Section 6C (10:46). | 9:18, 10:46 |
| **Generations (Gen-1…Gen-4)** | Match the chip gens, with :30 (answer 9), Section 6B |

The exact tier count, the band boundaries and the generation match were delegated to a sorting in Sections 6A and 6B (the 10:30 AM answers 4 and 9). The outside-US rules are in Section 6C (the 10:46 AM answer).

### 6A. Tier map (a sorting project delegated, not an invention)


Hardware counts it follows (latest reports, redo of Nov 18, 2026): 5 chip size rungs (T1 Edge, T2 Workstation, T3 Datacentre, Value T4, Best T4); 3 cost/speed levels (cheapest, in-between, best-in-slot); 3 lines (Commercial, Military generic, Private); 5 selling generations (Gen-1, Gen-2, Gen-2.5, Gen-3, Gen-4). Sorting rule: software tiers rise in the same order as the saved chip cells (low to high by the saved paper ratio against today's datasheet), then the Military and Private lines on top. Result: **10 software tiers = 3 bottom (min 2), 4 middle (min 4), 3 top (min 3).**

| Software tier | Band | Follows chip tier | Line | Package | Pieces | Price | Where |
|---|---|---|---|---|---|---|---|
| S1 | Bottom | T1 Edge, cheapest | Commercial | Starter hybrid + free pure version | Guide | Free | Worldwide |
| S2 | Bottom | T2 Workstation (no saved cell; held by size rung) | Commercial | Starter hybrid + free pure version | Guide | Free | Worldwide |
| S3 | Bottom | T3 Datacentre, cheapest | Commercial | Starter hybrid + free pure version | Guide | Free | Worldwide |
| S4 | Middle 1 | Value T4, cheapest | Commercial | Middle hybrid 1 | Test kit | **Free** ("to help the jump") | US: free. Outside the US: free only if that does not jeopardize things, judged per product and country; otherwise S4 is the first paid tier abroad |
| S5 | Middle 2 | Best T4, cheapest | Commercial | Middle hybrid 2 | Test kit | Paid, market-based | Outside the US: yes, paid |
| S6 | Middle 3 | T3 Datacentre, best-in-slot | Commercial | Middle hybrid 3 | Test kit | Paid, rising | Outside the US: yes, paid |
| S7 | Middle 4 | Value T4, best-in-slot | Commercial | Middle hybrid 4 | Test kit, **tool** | Paid, rising | **US only by default.** Allies or others only under special NDAs and contracts, if the US government OKs it, the lawyer agrees, and outside unknowns allow |
| S8 | Top 1 | Best T4, best-in-slot | Commercial | Full new CUDA | Tool, translator | Paid | **US only by default.** "Maybe" for allies or others under special NDAs and contracts, with the same approvals as S7 |
| S9 | Top 2 | Military (generic) line | Military | Full new CUDA | Translator (and tool) | Paid, contract | **US only** (stays US only) |
| S10 | Top 3 | Private line | Private | Full new CUDA | Translator (and tool) | Paid, contract | **US only** (stays US only) |

Notes on the map:
- The answer 2: familiar parts, habits and ," continue in the free tiers, and phase out toward "purely mine" going up. The full new CUDA is S8 and above ("mid high to max").
- The answer 2 and 3: a **pure version from the floor up** exists too, so even free tiers can switch; the " (S4), "by learning the hybrids then free pure."
- **Flexibility clause (the 10:46 AM words):** "." The outside-US column above is the default; project can change it or tailor custom packages, product by product and country by country.
- Every tier is sold or rented in the forms selected in answer 6: all three, "as many options as we can."
- Where the Gen-1 and Gen-2 saved cells exist, the sorting follows them. Tier counts and places can move if the owner changes the chip tiers; design rule is that the chip tier numbers dictate the software tier amounts.

### 6B. Generations (the answer 9: match the chip gens)

| Chip generation | Software version label | What it covers | Status of the chip side |
|---|---|---|---|
| Gen-1 | v1 | The ladder S1 to S8 where Gen-1 cells are saved (6 cells), plus S9 and S10 | First-ship, modeled |
| Gen-2 | v2 | The ladder, 7 saved cells | Main commercial generation, modeled |
| Gen-2.5 | v2.5 | The same ladder | Mid-cycle projection |
| Gen-3 | v3 | The same ladder, label only | Projection, not proven |
| Gen-4 | v4 | The same ladder, label only | Projection, not proven |

Each software version follows its chip generation one for one; the software tier amounts follow the chip tier numbers for that generation. Gens without saved tier cells carry the same 10-tier ladder as a placeholder until their chip cells exist. Software for Gen-3 and Gen-4 is a label only until the chips behind them are proven.

### 6C. Outside the US (the 10:30 AM answers 1 and 10, settled by the 10:46 AM answer to follow-up A)

Where these differ, the 10:46 AM answer (Section 8E) is the latest and controls.

- **S1 to S3:** free outside the US, always.
- **S4 (free first middle tier):** free outside the US only if that does not jeopardize things, judged per product and per country (""). Otherwise S4 is the first paid tier abroad. In the US it stays free.
- **S5 and S6:** paid, and available outside the US (read from "Us only would be s7-10").
- **S7 to S10:** US only by default.
- **S7, and maybe S8:** can go to allies or others under special NDAs and contracts, only if the US government OKs it, the lawyer agrees, and outside unknowns allow.
- **S9 and S10 (Military generic and Private):** stay US only.
- **Flexible:** required to be able to change this or tailor custom packages.
- The earlier line in answer 10 ("") is replaced by the above for outside-US access.
- The fallback from answer 1 ("") is applied through the per-product, per-country test in the 10:46 AM answer.
- Every non-US route needs counsel's export classification first (Section 9).

## 7. Name

- Status: **TBD.** Checked and set aside by the owner: **Elon, Barra, Tronix, Saifa.**
- design rule: a name that would rule out overseas use cannot be used.
- **Reminder kept open (the 10:30 AM answer 11: "Can be answered later. Keep reminder."):** choose the name later. requested whether it can be anything or should stand for something like CUDA.
- selected no name is needed before filing. The provisional uses the plain description "the software platform." A full trademark search comes later, with counsel.

## 8. The answers to the 12 open problems, (chat id)

### 8A. The message, verbatim (the spelling and numbering)

[Chat quote omitted]

**The quote controls.** The restatements below it are plain-words summaries only; if a restatement and the quote ever differ, the quote wins. Items 1 to 10 and 12 are **answered**; item 11 is **kept as a reminder** at the request. Items 4, 9 and 12 are answered by delegation ("you would have to sort", "you decide"); those choices are recorded as sortings or recommendations, not as the inventions.

### 8B. The 12 problems, each with the answer restated

(Each problem is kept as asked: goal, limits, what to beat.)

1. **When free means "free for everyone."**
   Goal: a rule you can state for when the free pieces go worldwide and when they go US-only.
   Limits: must be safe and legal; you said free is fine "."
   Beat: a free release that has to be pulled back later.

    **Status and plain restatement of the answer:** Answered. Bottom free tiers are free worldwide. The free starting middle tier is free in the US only, and outside the US pays, which gives the US and its people an advantage. If that is not worth it, all the free ones go worldwide.

2. **Which habits, parts or cores stay.**
   Goal: list what users keep from the software they know, and what is reinvented.
   Limits: users keep their habits; the rest is yours to improve or reinvent.
   Beat: the cost and pain a developer faces today when switching.

    **Status and plain restatement of the answer:** Answered. The most familiar parts, habits and cores stay as long as they do not compromise performance, and this continues in the free tiers. It phases toward purely the going up the ladder. The rest is reinvented. A pure version from the floor up is also offered, so even free tiers can switch, which should lead more of them to pay for higher tiers.

    **Updated 10:46 AM (follow-ups A and B):** the US-only part of the free starting middle tier is now judged per product and country; see Section 6C.

3. **The "Segway" step.**
   Goal: describe how a user goes from the starter or middle hybrid to the full new CUDA.
   Limits: the full new CUDA stays at mid-high to max tiers.
   Beat: a switch that forces users to start over.

    **Status and plain restatement of the answer:** Answered. The Segway step is greatest from the free first middle tier onward: learning the hybrids and then the free pure version eases the transition.

4. **Total tier count and the dividing lines.**
   Goal: set how many tiers there are in total and where bottom three, middle (about 4) and top begin and end.
   Limits: the count is adjustable; must line up with your GPU/CPU/HBM and invention tiers, floor to ceiling, including space.
   Beat: a ladder with gaps or overlaps between tiers.

    **Status and plain restatement of the answer:** Answered, and delegated to the analysis to sort. The minimums are  and at least 3 top. The tiers must reflect the hardware. See the map in Section 6A (10 tiers: 3 bottom, 4 middle, 3 top).

5. **Test-kit prices.**
   Goal: pick the price at the second middle tier (where paid starts) and how fast prices rise across the remaining middle tiers.
   Limits: first middle tier is free (9:48 AM, reaffirmed 10:00 AM); prices reasonable or slightly discounted; must make money sense; you have no income and no money may be spent to set this up.
   Beat: what comparable test or developer kits cost today (public figures).

    **Status and plain restatement of the answer:** Answered. Prices are based on the markets, and the increases are the same. The owner can always alter them lower or higher.

6. **Top-tier terms.**
   Goal: choose buy, rent, custom, or another form for the paid tiers, and what a buyer pays for.
   Limits: mostly paid; secret tiers under NDAs and contracts; trade secrets licensed separately.
   Beat: licenses a buyer would walk away from.

    **Status and plain restatement of the answer:** Answered. All three choices are offered, as many options as possible.

7. **What each of the four pieces does.**
   Goal: write your own one-line definition of guide, test kit, tool and translator.
   Limits: all four must work with current software and your new CUDA.
   Beat: the closest thing available free today.

    **Status and plain restatement of the answer:** Answered. Guide: beginners. Test kits: PC "elites" and so on. Tool: mid-level companies and products. Translator: . **Order of tool and translator inside the top tier.**
   Goal: say which comes first, or that they ship together.
   Limits: both sit in the top, mostly paid.
   Beat: an order that makes buyers wait for a piece they need.

    **Status and plain restatement of the answer:** Answered. Tool first, then translator. The owner is willing to give preferred customers who bought prior models .

9. **Generations.**
   Goal: say which generation each package matches.
   Limits: Gen-1 to Gen-4 (Gen-2.5 mid-cycle) are already on file; Gen-3 and Gen-4 are projections, not proven.
   Beat: promising software for a generation that is not ready.

    **Status and plain restatement of the answer:** Answered, and delegated to sort. The software matches the chip generations, . See Section 6B.

10. **Secret tiers: who may get them and how.**
    Goal: decide who qualifies for Military (generic) and Private tiers and under what contract.
    Limits: Military stays generic; NDAs and contracts; export rules apply (Section 9); nothing is sent or shown before filing and counsel.
    Beat: a deal that exposes a trade secret or breaks an export rule.

    **Status and plain restatement of the answer:** Answered. Military: US only. Private: US only. Outside the US, depending on how many chip tiers there are, only the lowest one or two tiers go to them. See Section 6C.

    **Updated 10:46 AM (follow-up A):** the 10:46 AM answer replaces the "lowest one or two tiers abroad" part; S7 to S10 are US only by default, with S7 and maybe S8 open to allies or others under special NDAs and contracts. Military and Private stay US only. See Section 6C.

11. **Choose the name later.**
    Goal: pick the name when you are ready (you asked whether it can be anything or should stand for something like CUDA).
    Limits: cannot rule out overseas use; no name needed before filing.
    Beat: Elon, Barra, Tronix and Saifa (set aside).

    **Status and plain restatement of the answer:** **Not answered, by the choice: "Can be answered later. Keep reminder."** The reminder stays open (Section 7).

12. **What goes in the patent versus stays a trade secret for the software.**
    Goal: your call on the split, then counsel's final cut.
    Limits: file before any offer, sale or disclosure; trade secrets stay under NDA.
    Beat: a split that weakens a claim or gives away a secret.

    **Status and plain restatement of the answer:** Answered by delegation: "." the optional recommendation is in Section 8C. It is a recommendation for counsel review, and the final choice stays the and counsel's.

### 8C. Recommendation on item 12 — patent versus trade secret for the software

**OPTIONAL RECOMMENDATION, for counsel review. Not the decision, not legal advice, and no new technical feature.** Inventorship and the legal choices stay the and counsel's. Based on the tiers (Section 6A) and what the chips allow:

1. **Patent side (provisional, using the plain description "the software platform"):** only what project already described at the level of what it does: it works with current software and the new CUDA; the free-to-paid ladder of hybrids tied to the chip tiers; and the four pieces with their roles (guide, test kits, tool, translator).
2. **Trade-secret side (NDA, contracts):** everything that sits behind the top tiers (S8 to S10, including the Military generic and Private lines), the tier-specific tuning and settings, and the exact matching of each software tier to its chip tier.
3. **Free tiers show their contents.** Anything put in a free tier (S1 to S4) is seen by its users, so only things the owner is content to disclose should go in, and filing comes before any free release, demo or outside discussion.
4. **Counsel questions:** whether software claims are patent-eligible and how copyright on the code fits (see the copyright folder); how the trade-secret split lines up with the export classification (Section 9).

### 8D. Follow-up open problems — both ANSWERED at 10:46 AM

**Follow-up A. One rule for outside the US.** *ANSWERED* (Section 8E). Goal: a single, clear statement of which software tiers anyone outside the US can get, and whether they pay. Limits: your answer 1 and answer 10; export rules apply. Beat: a rule that reads two ways for the same tier.
Plain restatement: outside the US, S1 to S3 are free. S4 is free abroad too if that is not a big deal (does not jeopardize things); otherwise S4 is the first paid tier abroad. S5 and S6 are paid and available abroad. S7 to S10 are US only. Special NDAs and contracts can let allies or others have S7 and maybe S8, if the US government OKs it, the lawyer agrees, and outside unknowns allow. required it flexible so the owner can change it or tailor custom packages.

**Follow-up B. What "worth it" means for the US-only free middle tier.** *ANSWERED* (Section 8E). Goal: a test you can state for when the free starting middle tier stays US only and when all the free ones go worldwide. Limits: your answer 1; it must stay safe and legal; no money is spent to measure it. Beat: the US advantage you want from keeping it US only.
Plain restatement: the test is  (S4) go free outside the US does not jeopardize things, it is fine. Otherwise they pay.

### 8E. The answers to follow-ups A and B, (chat id), verbatim

[Chat quote omitted]

**The quote controls.** the owner numbered the reply "2." (follow-up B) first and "1." (follow-up A) second, and the owner began with "": the whole brief was reread against the words before this update. Both follow-ups are **answered**. No new follow-up problems are needed.

## 8F. The later software answers, Nov 18, 2026 (verbatim, the spelling and emoji)

** (chat id), a testing idea:**

[Chat quote omitted]

** (chat id), answers to software problems 1, 3, 4 and 5:**

[Chat quote omitted]

** (chat id), the answer toward problem 2 (the translator):**

[Chat quote omitted]

**, the answer toward problem 2 (the translator):**

[Chat quote omitted]

** (chat id), the answer toward problem 2 (the translator):**

[Chat quote omitted]

**Status line :** OS-A (translator) is **PARTLY**. The server-held list of the vendors' things and the sealed two-sided matching zone are the words and are logged here. Still open (hint-free): (1) what each listed item becomes on the chip; (2) how to show the answers come out exactly the same, number for number, including when vendors change their lists.

**, the question toward problem 2 (the translator), on how things match inside the sealed zone:**

[Chat quote omitted]

**Status line :** this covers the signal or carrier used for matching inside the sealed zone, which fits the optical chip. Open items 1 and 2 of OS-A are unchanged.

** (chat id), the question toward problem 2, item 2 (showing the answers match):**

[Chat quote omitted]

**Status line :** this is a possible checking approach for OS-A open item 2 (showing the answers match), using echo or spectrum comparison. Still open: what exactly gets compared, and how a one-digit difference is caught. Item 1 is unchanged.

** (chat id), the answer toward problem 2 (how things match):**

[Chat quote omitted]

**Status line :** this is a test request on the matcher (colour or any mix of the ideas as the key inside the sealed zone). Tested, worst, middle and best; results are in CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md, Section 4.3b. OS-A open items 1 and 2 stay open.

** (chat id), the direction on the test:**

[Chat quote omitted]

**Status line :** the reverses of every carrier were tested and compared with the forward versions; results in the core report, Section 4.3b.

** (chat id), the idea (routing versions):**

[Chat quote omitted]

** (chat id), the note on the 12:32 PM item:**

[Chat quote omitted]

**Status line :** the 12:32 PM item is logged as a REWORK of the earlier ideas, not a new idea. Original dates: 17 Nov 2026, 10:38 AM (leaf veins: "."); 17 Nov, 12:10 AM (nature and shell shapes, ""); 17 Nov, 1:25 AM, 1:29 AM and 1:32 AM (magnets and magnetic fields); 18 Nov, 7:35 AM (trees, roots and helices from all life); 18 Nov, 8:07 AM ("."). The 12:32 PM message is the first use of the word "inverted". Tested with the other versions; results in the core report, Section 4.3b.

** (chat id), the direction (second pass):**

[Chat quote omitted]

**Status line :** done as a full enumeration of every combination of the carriers (forward and reverse), the routing ideas and the modifiers, ranked worst, middle and best; method and results in the core report, Section 4.3b. A matching key identifies which instruction is meant; whether answers come out number-for-number the same is still open (OS-A item 2).

** (chat id), the question on the best matcher found in the test:**

[Chat quote omitted]

**Status line :** yes. The best matcher (a steered tag on veins-style 8-way branching paths, with HoldGate and TwinPath) comes only from the ideas, found by ranking only the ideas at the 12:33 PM request . OS-F is CLOSED as the selection from the ideas; component sources and dates are in the core report, Section 4 (line). OS-A items 1 and 2 stay open.

** (chat id), the follow-up:**

[Chat quote omitted]

**Status line :** OS-F stays CLOSED as the current best (the design, selected from the ideas). Beating it is the ongoing goal: an ongoing improvement target, not a gap or an open problem. OS-A items 1 and 2 stay open.

** (chat id), the idea on how instructions go in and match:**

[Chat quote omitted]

**Status line :** OS-A items 1 and 2 are PARTLY addressed. Numbered IDs (primes, or odds and evens) in a fixed order can identify each instruction and fix the operation order, and a fixed order is a known way to make results the same on every run. Still open (hint-free): which basic commands are on the chip's list, and whether the equations also fix the rounding and precision. A quick worst, middle and best test is in the core report, Section 4.3c.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: skip rounding, and use equations with primes, odds and evens (and 1s/0s and the alphabet) that leave no rounding, for both open parts of OS-A. Tested (single-code test); results are in the core report, Section 4.3d. OS-A items 1 and 2 stay PARTLY addressed and open as stated there.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as more exact codes to test: tally lines ("tiny lines"), Roman numerals and dots. Tested with the others in Section 4.3d of the core report.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** Braille added to the exact-code test; tested with the others in Section 4.3d of the core report.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** done. All the exact codes were recombined with each other and with the prior best matcher (a steered tag on veins 8-way paths with HoldGate and TwinPath), every combination, worst, middle and best, ranked; method and results are in the core report, Section 4.3d.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: the side stays whole (exact) and any rounding happens only on the vendor side, using odd/even or up/down rounding rules. Tested; results are in the core report, Section 4.3e. The rounding item of OS-A stays open as stated there.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: set all values to 0 (a reset to a zero baseline) and restamp them, as an approach to the rounding, conversion and overflow items. Tested worst, middle and best; results are in the core report, Section 4.3e. Items stay open as stated there.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: values split into bits sent over the long and short paths with assigned delays so they arrive in the right order at speed. This repeats the earlier long path and short path ideas (12 Nov 2026, 6:47 PM, 6:53 PM, 7:27 PM and 8:07 PM; 16 Nov 2026, 5:25 PM) applied to values. Tested worst, middle and best; results are in the core report, Section 4.3e. Items stay open as stated there.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: two keys enter the sealed zone, each tooth sits in a locked box with its own code, the lock opens when the key enters, and the two keys' teeth then mesh. Tested worst, middle and best; results are in the core report, Section 4.3f.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: more than two keys (the side, vendor side, a check key and more), all-must-mesh or a majority must mesh. Tested worst, middle and best in Section 4.3f of the core report.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: full combination the translator results so far into the best end-to-end setup. Done worst, middle and best; ranking in Section 4.3k of the core report.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: the vendor side gets the rounded total and the side keeps the exact difference as a whole number, so exact = rounded + difference. Tested worst, middle and best (match to vendor-style, the side exact, storage cost of the difference, overflow); results are in Section 4.3h of the core report and the setup is in the ranking.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: both sides exchange data in bursts (volleys) while shielded (encrypted) and constantly moving (path, position, colour and key shift every volley). Tested worst, middle and best for delivery, observer exposure, latency and cost; results in Section 4.3g of the core report. Moving-target defence and frequency hopping are known art; the combination may still be the; counsel judges.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: add prism-like bouncing and long/short split paths to the volleys to compensate timing, and confirm that all the timing ideas, secret ones included, are in the final pass. Done; the timing ideas used are listed by name and date in Section 4.3g of the core report. Secret details are not written in this brief.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: use all the ideas, trade secrets included, in the final pass; keep secret details only in the sealed or internal files and name them only here. Done: nothing secret is described in this brief or in the core report; names and dates only.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: confirm the clock and gear ideas and every other timing or mechanism idea are in; add keys with an x-axis and a y-axis (a two-axis key grid meshing on both axes) and try every combination with the other keys, timing and matchers. Done worst, middle and best: Section 4.3i of the core report (the clock and gear confirmation is there, with dates).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: the physical principles of vanishing or invisible ink (a pattern that stays hidden until heat, light, a chemical or a voltage reveals it, and that fades or is erased) and of moving it with metals, electrons, charge or magnetic fields (electrochromic, electrophoretic, photochromic, thermochromic and magnetic-ink ideas), applied to data and keys in the sealed zone. Tested worst, middle and best and included in the combinations: Section 4.3j of the core report, with the earlier magnet and metal words and their dates.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: the final pass draws on all the inventions and the newer ideas such as qubits, each marked as helping the translator or not. Done in Section 4.3k of the core report (marking from the tests; no new runtime for the other inventions).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: improve every part of the translator setup as far as possible using the ideas. Done in Section 4.3k of the core report (return fire, spare routes, the early gate, the latch); what could not be improved is stated there.

** (chat id), the message:**

[Chat quote omitted]

**Status line:** read as: runtimes only for the translator setup for now; runtimes for all inventions come later only if the translator succeeds and cannot be improved. Followed: no runtime was started for any other invention. message was not received verbatim by this agent; the scope is taken from.

** (chat id), the message:**

[Chat quote omitted]

**Status line:** read as: item 13: self-erasing data or keys in the sealed zone; tested with in Section 4.3j.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: every combination of every stage is enumerated per stage and counted exactly; the method is in Section 4.3l.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: every idea group since day one is in the final pass; the groups are listed in Section 4.3l.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: nautilus whole, split pair and sliced taps, periodic-table cell code and key grid, and molecule node code and shape key are in Section 4.3l.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: the assigned-weights code and weight-ordered routing are in Section 4.3l.

** (chat id and), the message:**

[Chat quote omitted]

**Status line:** read as: corrected the first word to "Golden": golden ratio and pi as path spacing, spiral layout, key shapes and code spacing are in Section 4.3l.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: the final pass combines all the items and every past idea, worst, middle and best, and ranks the best overall (Section 4.3l).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: item 17: game boards and rules as structures for keys, routing, matching and placement; Section 4.3l.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: item 17 extended: mazes (routes only the right key can solve) and Dos-style games. Ambiguity noted: read first as the number and colour matching card game Dos; classic DOS-era games (Minesweeper, Tetris, Pac-Man-style mazes, dungeon key-and-door games) were also considered and only the Minesweeper-style neighbour-count check was run (Section 4.3l).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: all 17 items and every past idea tried together, worst, middle and best, and ranked (Section 4.3l).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: item 19: every top combination run with the DMZ and directly (no DMZ), side by side on speed, match rate and exposure (Section 4.3l).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: item 20: one-way relay (vendor, DMZ wipe to placeholder, the takeover erasing the previous CUDA, on to the app), with and without the DMZ (Section 4.3l).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: report first, stating whether a solution was reached; the all-inventions improvement pass is launched separately and was NOT started in this pass (Section 4.3l).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: item 21: a thin but very secure wall both sides' full codes pass through, are encrypted once they cross  side, so all processing can be applied while each stays encrypted on the opposite side and neither can take or see the other. The words were not received verbatim by this agent; the sentence is the parent's journal summary and is marked as a summary, not a quote.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: item 21 corrected: the two sides' codes must bypass each other while crossing the thin wall (the earlier words 'bypassing each other'), unless they can shoot through each other. Tested both ways (bypass: separate lanes that never touch; shoot through: same space, opposite directions) in Section 4.3l, Result 7.

**(time not received; between 1:35 and 1:45 PM) PT (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: item 14: puzzle-piece keys and structures (pieces join only where the edge shapes match, the whole picture is the check). Tested in the key-family stage, all combinations (Section 4.3l, Result 8). Logged late: it was missed in the first report.

**(time not received; between 1:35 and 1:45 PM) PT (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: item 16: reflect the light by prism angles so it only reaches the correct places, sensors or signals; a passive router tested in all combinations (Section 4.3l, Result 8).

**(time not received; between 1:35 and 1:45 PM) PT (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: item 18: brain signalling (sparse spikes, population vote, lateral inhibition) and storage that survives when the shape is opened, halved or in pieces; tested in all combinations (Section 4.3l, Result 8).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: the 1:22 PM and 2:02 PM asks again: max out all the inventions while the coding and software are finished. 'Double instructions' has no earlier source in the log and is read as the twice-given ask. The all-inventions pass (ALL-INVENTIONS-PASS-2026-11-18.md) is the answer.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: item 22: shoot-through at different speeds and lengths, codes written as a mix of lines, dots and Braille in the shortest form, encrypted by the collision, then swapped or decrypted as they pass (and the reverse orders), staying encoded; tested in all combinations against item 21 and the DMZ winner (Section 4.3l, Result 9).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: re-test every one of the ideas and combinations against the 19 open software items (STUBS-AWAITING-project.md), mark each solved, partly or still open, ask any still-open item again more simply and with a visual, then max all inventions (STUBS-VS-the-IDEAS-2026-11-18.md; ALL-INVENTIONS-PASS-2026-11-18.md).

** (chat id), the message:**

[Chat quote omitted]

**Status line:** read as: item 23 (the words give the 3 brains): both sides' instructions pass encrypted, or shadow copies of both CUDA are passed along so each has the other's instructions; 3 big brains at the top delegate jobs (sphere, Venn diagram or boxes layout) to smaller ones that filter back when idle;. Logged late (it had not reached the testing agent). Tested in STUBS-VS-the-IDEAS-2026-11-18.md Section 10: shadow copies (four versions, checked against and, with conflicts recorded) and the sphere, Venn, boxes and pooled layouts, pushing down, pulling when idle and sending up.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: runtime rule: reroute idle capacity and spare energy appropriately. Logged late; not yet tested (log fix only).

** (chat id), the message:**

[Chat quote omitted]

**Status line:** read as: policy rule, with rules: never cheat, steal or lie. Logged late; a policy requirement, nothing to simulate.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: runtime and policy rule: be as helpful and useful as possible, always learn and self improve (as in). Logged late; learning was tested in STUBS-VS-the-IDEAS-2026-11-18.md Section 8b.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: recombine all of the ideas against the 19 open software stubs and say, if possible, whether invented a new CUDA: STUBS-VS-the-IDEAS-2026-11-18.md Sections 4 and 5 (this is a separate message from item 23, which is).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: the top-level command rules for the whole stack: R1 never take others' data and keep only the; R2 always protect all data; R3 always run perfectly. Applied as acceptance tests to every combination (STUBS-VS-the-IDEAS-2026-11-18.md Section 6). Not read as the per-instruction command list (stubs 1 and 2 stay open).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: the answer to the command-list stub: all math, data moves and compares become the answers by the methods. Mapped class by class in STUBS-VS-the-IDEAS-2026-11-18.md Section 7 (stubs 1 and 2 moved from open to partly).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: the runtime and scheduler rules ('orioer' read as 'priority'); tested with the brain delegation, TwinPath learning and save layouts (STUBS-VS-the-IDEAS-2026-11-18.md Section 8a, 8b). The 3 brains come from the words (item 23).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: runtime rule: look out for outside interference and cut off; tested against the shielding stub and the security layer (Section 8c).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: runtime rule: self diagnostic and fixes, combined with the domino and mahjong checks and the cutoff; tested against the tools and diagnostics stub (Section 8d).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: runtime rule ('thingd' read as 'things'): correct values with failsafes everywhere; the checks, retries, latch and self diagnostics combined, tested against all 19 stubs (Section 9).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: answer to the overflow and exceptions stub (open item 4); tested in STUBS-VS-the-IDEAS Section 11 (stub 4 stays PARTLY, three gaps left).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: options A (kept, sealed shadows) and B ('only keep yours' dropped, all encrypted) for item 23; tested in Section 12 (A is best; winner unchanged).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: apply every settled answer and rule to every software layer and stub (Section 14; code updated).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: run it in all combinations (Section 14: 1,152 setups).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: answer to the short-path size stub (open item 12); the connection is modelled as a sealed, encrypted, key-locked internal link (no open backdoor, to keep  and); tested in Section 13 (SOLVED for the size; timer length still the).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: answer to the pure-version stub (open item 18): the layer priority (parent's example stack: 1 apps, 2 libraries, 3 language, 4 compiler, 5 runtime/driver, 6 hardware floor), so runtime/driver, hardware floor, compiler, apps, libraries, language, plus extra layers if beneficial (quick dumps); tested in STUBS-VS-the-IDEAS Section 15 (stub 18 moved to PARTLY).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: answer to stub 2 (what each instruction becomes): load/store to the memory plus a direct cloud server (sealed, encrypted), then add/subtract/multiply/divide or conversion to the codes; tested in STUBS-VS-the-IDEAS Section 16 (stub 2 stays PARTLY, other command classes open).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: addition to the pure-version stub 18: each layer filters, sorts or blocks before passing on; tested in Section 17 (stub 18 stays PARTLY; what each layer checks is open).

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: the split-limit card uses the lowest common denominator of the value width and the slot width. Tested in two readings (literal LCD = LCM of the widths; a flagged reading as the largest chunk that divides both = GCD). Both fit and round-trip; they agree when the slot divides the value (64 into 16 = 4 parts; 1,000,000 into 16 = 62,500 parts) and diverge otherwise. Card 1 stays PARTLY: which reading of LCD is still open.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: a too-small value grows to the correct bit size. Tested as the destination slot/format width (a reading). Values fitted and round-tripped exactly in worst/middle/best. Card 2 stays PARTLY: what width is the "correct bit size" is still open if it is not the slot width.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: baseline x ÷ 0 = 0, and requested to test other values. Baseline and comparisons were tested (0/1 and non-number codes; today's infinity, NaN, and a trap). All figures modeled. Card 3 stays open: requested to test, and the pick among the values is still the.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: wait is triggered by the priority ordering of commands . Tested against a plain barrier: no deadlock on the priority path; a missing barrier member deadlocks the barrier only.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: a three-way compare (<, =, >) jumps to the line-code spot delegated by the pulling brain in the item-23 layout (sphere/pooled with pull, 3 brains). Finite numbers matched the vendor compare 100% in the model. Card 4 is PARTLY: wait and the three-way jump are coded; what compare returns for NaN or the non-number codes is still open.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: three isolated clouds — personal per user, buyer at the correct tier or free, third-party for companies and military following the tiers and C/M/P lines — with store-to-both, load-local, cloud-fallback, and the sealed link. Tested: no cross-tenant leaks in the model, tier gates held, no false allows. Card 5 is closed for the three types named.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: the layer filters work up and down, checking speed, accuracy, encryption, safety, privacy, and hack-break-proof. Those named checks were tested in both directions. Card 6 stays PARTLY: which of the 6 layers plus the quick-dump layer checks which of these (or all of them) is not assigned in the words.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: a fourth brain that only observes and learns in the background, with no write or delegate rights, alongside the 3 working brains. Tested: write/delegate/pull/jump attempts were refused; it is not in the pull set.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: the observer feeds only new learned items, one way, only to the main working brain or brains. Tested: feeds to memory, clouds, or a queue were refused; modeled learning-time cuts vs no observer are in the check results.

** (chat id), the message:**

[Chat quote omitted]

**Status line:** read as: card 1 uses the literal LCD (LCM) split, and the padding is vendor-side rounding in the same way as rule: the vendor side receives the padded parts and the side keeps the whole difference (the pad bits), so the exact value comes back. Tested worst, middle and best with real bit patterns: every case fits, round-trips exactly. Overhead (pad bits as a share of the value width): best 0%; middle 200% to 300% (literal LCM); worst up to 1,500% (literal LCM; 1,000,001 bits into 16-bit slots sends 16,000,016 bits). Flagged: how far the pad extends (to the common multiple of the two widths, or only to the next whole slot, 15 bits at most) is a reading; both were run and both are exact. Card 1 is closed on the reading; the pad extent stays marked TODO(project). Results: `work-allinv-2026-11-18/card1__check.json`.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: finish the software, with optimal amounts for every software tunable, before any invention, compound or fluid improvement; the invention work is paused at a clean save point. The head-to-head run is the request for later and is not started.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: card 2 is confirmed: a too-small value grows to the correct bit size, which is the destination slot/format bit width (what was tested). Card 2 is closed; its TODO(project) is removed.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: divide by zero returns the non-number code (idea), the option that tested best (0% silent-wrong, lowest spread). Card 3 is closed; its TODO(project) is removed and the code is the default in the software.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: card 6 is a hybrid: one fixed layer-check order stays for the task types where it tests better, and the other task types get an order tailored to their fault mix, picked by the numbers. Tested per task type, worst, middle and best: fixed order for load, store, wait and jump; tailored for add, subtract, multiply, divide, convert and compare. All keep 100% catch both ways. Fault mixes and unit costs are stand-ins; what each layer checks stays open (TODO(project)). Results: `work-allinv-2026-11-18/card6_hybrid_order_check.json`.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as (a reading, flagged): when compare meets NaN or one of the non-number codes, the value is converted to its correct rounded value (the vendor-side rounding of) and that is compared and returned.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: three options for compare on a non-number: (a) round and return, (b) pass on as the code, (c) pass on to the apps. All three tested worst, middle and best on speed, power and accuracy against the vendor float32 compare. Picked per operand kind by the numbers: (a) for NaN, the NaN codes, infinities, and out-of-range values (the rounded value is the vendor's answer, including 'unordered' for NaN); (b) for the range codes (too big / too small), which carry no sign or size to round. Hybrid result: correct 99.985% / 100.0% / 100.0%, silent-wrong 0.015% / 0% / 0% (worst / middle / best), against 80.8% / 88.0% / 90.9% correct for rounding alone, 99.9% / 100% for passing on as the code alone (slower), and 90.2% / 97.2% / 99.5% for the apps (slowest, most power). Resolve odds, hop times and power units are stand-ins. Card 4 is closed on this reading; the 'unordered' outcome is a fourth compare result (flagged). Results: `work-allinv-2026-11-18/card4_nonnumber_check.json`.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: a fourth cloud kind, temporary clouds opened on demand by a personal, buyer or third-party owner, that expire or are wiped after use. Same isolation, sealing and tier rules (the owner's own tier, region and C/M/P line are checked on every access; only the owner can open it; the key is dropped at the wipe). Tested worst, middle and best: 0 leaks in 3,120 probes and reuse attempts, 0 entries left after expiry or wipe, tier and region rules still deny; one temp cycle adds 8.0 / 4.0 / 1.3 latency units over a personal-cloud store and load (stand-ins). Timer lengths are not set (TODO(project)). Results: `work-allinv-2026-11-18/card5_temp_clouds_check.json`.

** (chat id), the message:**

[Chat quote omitted]

**Status line:** read as: test 1 vs 2 vs 3 or more main brains at equal total capacity; where one main wins, the others become read-only sub-observers, each limited to one area, feeding the main observer one way. Tested worst, middle and best, with brain failure counted. Winner by expected time: 3 mains (worst case), 2 (middle), 1 (best); the saved 3 is the worst-case winner, so 3 stays as the build value (the worst case rules). One main wins only when brains rarely fail and load is light. Sub-observers (the 'one main wins' conversion, tested in all three cases anyway): learning steps cut 50.8% / 76.9% / 57.6%, main observer load cut 42.9% / 73.5% / 51.5%, live path unchanged (identical outputs with and without), 20 of 20 write or pull attempts refused, 0 counts outside their area. Closed as a design; the count choice per case is the numbers above. Results: `work-allinv-2026-11-18/brains___check.json`.

** (chat id), the message:**

[Chat quote omitted]

**Status line :** read as: temporary shadow brains, spun up on demand (queue backed up) and gone after a time or a number of uses, sealed and encrypted like the shadows; owner-only, no cloud, feed or spawn rights; expiry clears the ciphertext and drops the key. Tested worst, middle and best at load peaks: mean time gain +185% / +58% / +13%, high-priority time gain +295% / +151% / +59%; 0 leaks in 1,400 probes in the worst case (1,200 refused as designed), 0 entries left after expiry in all three cases. Timer lengths (life per sensitivity) are not set (TODO(project)); the amounts in the optimal-amounts report are sensitivity cases only. Results: same file.

** (chat id), the message:**

[Chat quote omitted]

**Status line:** read as: the main brain count follows the load and the brain-failure rate (3 mains when heavy or brains fail, 2 in the middle, 1 when light and steady); the brains that are not main become read-only sub-observers (one area each, one-way feed to the main observer) and go back to main when the load returns. Built as `BrainPool.set_mains` and `AdaptiveBrains` (up is immediate and safe; down waits a dwell and a margin so it does not flap). Tested on a load that changes phase by phase with brain failure, against a fixed 3, worst / middle / best: with thresholds tuned (up 0.85, down 0.40, dwell 400 jobs) the gain over fixed 3 is -2.7% / -6.1% / +3.6% with a switching pause of 2 job-times per change, 3.4 / 8.7 / 3.7 switches per 6,000 jobs; with no pause the same controller gains +0.7% / +2.4% / +6.2%. Break-even switching pause: about 0.4 / 0.5 / 5 job-times. Reading: switching pays only in the light-load (best) case or if a switch costs under about half a job-time; in the worst and middle cases a fixed 3 is better, so 3 stays the default and the switch is used where the load is known to be light (an assumption of load shape and failure; the earlier equal-capacity count test and this one use different failure models, so the best fixed count is model-dependent). Live path identical at 1, 2 and 3 mains. Results: `work-allinv-2026-11-18/adaptive__check.json`, `adaptive_tuned.json`.

** (chat id), the message:**

[Chat quote omitted]

**Status line:** read as: the pad goes only to the next whole slot (never the common multiple), and it is put either (a) spread over the parts or (b) all on one part (one side); the numbers pick per case. Tested worst / middle / best against the vendor-rounding model: all modes fit and round-trip exactly. Against the common-multiple pad, the next-slot pad sends 12x fewer bits at the worst case (3.0M against 36.0M) and splits 12x faster for the same rounding cost. Between the two: spread absorbs the vendor's rounding in every part when the value is short (0.0 difference bits against 0.2 to 3.0 for one side, middle and worst case) and one side is cheaper to split and rebuild when the value is huge (spread gains under 0.1% of the bits sent, at 1.6x the time). Hybrid built (`choose_pad_mode`, default): spread for short values, one side for huge values. Card 1 is CLOSED on this reading (flagged); the pad-extent TODO(project) is removed. Results: `work-allinv-2026-11-18/card1__check.json`.

** (chat id), the message:**

[Chat quote omitted]

**Status line:** read as: the expiry timers for shadows, temp clouds and temporary shadow brains are not fixed numbers; each is set when it is made, (a) by the main brain alone or (b) by all 3 brains, who agree or outvote (two that agree outvote the third; if no two agree the middle value wins). Built as `swstack/timers.py` (`TimerDecider`, modes main / vote / hybrid / auto) and hooked into `ShadowTwinPath.learn`, `CloudBank.open_temp` and `BrainPool.spawn_shadow`; every timer is clamped (never open-ended); a failed or junk brain is ignored and, with no valid answer, the shortest timer is used. Tested worst / middle / best on the three timer kinds with noisy brains (a brain is wrong or compromised 10% / 3% / 0.5% of the time), against one fixed timer. Total loss (lower is better; late-expiry exposure weighted most): worst: fixed 0.122, main 0.082, vote 0.066, hybrid 0.069, auto 0.064; middle: fixed 0.034, main 0.022, vote 0.025, hybrid 0.019, auto 0.021; best: fixed 0.022, main 0.0064, vote 0.018, hybrid 0.007, auto 0.0068. The better one by case: the vote of all 3 in the worst case (shadow timers left 3x too long for sensitive data: 35% with one fixed timer, 12.6% main brain alone, 8.7% by vote), a mix (main for low-sensitivity items, vote for sensitive ones) in the middle case, the main brain alone in the best case (a vote costs 3.0 to 3.7 decisions against 1.0 for no gain). Built as the per-case hybrid `auto`: it measures how often a brain is outvoted (an audit vote every 20th decision while in main mode) and moves between main, mix and vote. 0 entries left after expiry in all three cases. The TODO(project) on timer lengths is REMOVED (the length is decided at run time). The sensitivity levels, the brains' estimators and the safety bounds are stand-ins. Results: `work-allinv-2026-11-18/timers__check.json`.

** (chat id), the message:**

[Chat quote omitted]

**Status line:** read as: the number of mesh keys is chosen per case by the numbers (1 to 6), replacing the fixed 3. Built as `MeshKeyPolicy`, `mesh_tradeoff`, `mesh_score` in `translator/dmz.py`; a session with n keys passes when t keys mesh (t = 1, 2, 2, 3, 3, 4 for n = 1 to 6; the 2 of 2 and 2 of 3 unchanged), where a group of t keys passes when every key closes with another key of the group. Model (A): each key is lost or compromised with chance 1e-2 / 1e-3 / 1e-4. Picks (worst / middle / best): Commercial 2 / 2 / 1 (+30.1% / +13.6% / +16.3% over a fixed 3); Military 4 / 3 / 3 and Private 4 / 3 / 3 (+243.0% / 0 / 0 and +67.3% / 0 / 0). Military and Private keep the floor of 3 because no smaller count was no worse on both compromise and denial in any case. Trade-off at the worst case: 2 keys compromise 1.0e-4 against 3.0e-4 for 3, but deny 1.99% of good sessions against 0.03% and tolerate no failed key; 4 keys compromise 4.0e-6 and deny 0.059%; 1 key has no mesh, only its own code lock. The 'any 2 of 3' reading stays the 3-key rule. Results: `work-final-2026-11-18/mesh__check.json`.

** (chat id), the message:**

[Chat quote omitted]

**Status line:** read as: the not-a-number word (divide by zero and the other non-number kinds) is picked by testing every code of the, alone and in combinations. Built as `translator/nonnum.py` (the 8 codes plus colour; combos send one word per code in parallel lanes and need all lanes to agree). 129 candidates tested at a slot-flip chance of 1e-2 / 1e-3 / 1e-4 (A). Winner: dots in the worst and middle cases, prime in the best case; build value dots (worst-case rule): silent-wrong 1.5e-7 / 1.5e-11 / 1.4e-15 against 3.0e-2 / 3.0e-3 / 3.0e-4 for odd/even, binary or colour. Card 3 code choice is CLOSED; the TODO(project) stand-in is removed. Results: `work-final-2026-11-18/nonnum__check.json`.

** (chat ids), the messages:**

[Chat quote omitted]

[Chat quote omitted]

**Status line :** read as: state when the software is complete, then run the extra refinement pass (software only, no claims or patent changes). The refinement pass is not started yet.

**Software name (the pick, verbatim "1 Gleiryn"):** Gleiryn, since renamed **Syldrun** by "Syldrun num 1" (software name only; first-pass trademark check only; it is NOT used in any patent or claims text).

** (chat id), the message, relayed by the parent in its own words (the exact wording was not supplied, so it is NOT quoted):** the past words already answer the three "partly" items; close them in code and the stubs file, keep refining, log each with the verbatim words; recheck every other partly or open stub against the record; only prices (market based) stay open. The three items and the words that close them (verbatim from the record unless marked relayed):

[Chat quote omitted; message IDs:]

[Chat quote omitted; message IDs: , , ,]

[Chat quote omitted; message IDs: , ,]

[Chat quote omitted; message IDs: , ,]

**Status line :** read as: (1) `convert_format` is built: too big splits into equal parts, too small grows to the bit size, in range goes through the correct rounder with the side keeping the whole difference, a non-number uses the code (dots), every kind rebuilds exactly. (2) The mesh key count is adaptive (1 to 6 by case); the tooth family and the reading of "any 2 of 3" are settled by testing (complement default, 3 keys = any 2 meshing, ranked per profile by `mesh_tradeoff`). (3) Every one of the six layers (the order 5 6 4 1 2 3) runs all six checks, in the order tailored to the task type or the one fixed order where that tested better, and a failed check bounces the item back at once. Measured cost of reading (3): about 6 times the filter work of one check per layer in exchange for the modeled escape of a fault falling from 1.0% to about 0 (stand-in detectors, (A)). Other stubs the words answer (list in `STUBS-AWAITING-project.md`): command list and handlers, vendor-list update, shielding , coder view, job router (""), tier unlock and split , pure backend, kits (the delegation), tool, tile and relay rules at the software level. Only prices stay open.

** (chat id), the message (verbatim, relayed by the parent):**

[Chat quote omitted]

**Status line :** read as: the observer and sub-observer learning is saved between runs and loaded at the start of the next; the 4 extra learning runs come later, after the race, checks and tests (not run yet, and the real learned-state file does not exist yet). Built as `swstack/learning.py` (checksummed, optionally keyed, atomic, one previous copy; a corrupt or edited file is refused and the run starts fresh) with the one-way observer-to-brains feed driving a pre-warm of the short path. Modeled gain after 1 / 2 earlier runs (throwaway stores): vein hops (power proxy) -19.0% / -24.6% worst, -20.5% / -27.3% middle, -19.9% / -23.5% best; long-path lookups -35% / -45% worst; CPU seconds -1.4% / -2.4% worst, -3% / -9% middle, -10% / -11% best (carry-over cost included, noisy); no lookup lost. Ready for the 4 runs: `python3 -m swstack.learning --store PATH --runs 4 --case worst` (repeat per case).

### 8G. The five problems presented (plain words), status after these answers

Plain restatement (not new content): the hybrids carry both the whole of CUDA and the whole of the pure version and split them by tier; an unlock turns on the other tiers; apps open on CUDA and get switched to the CUDA over time; the unlocked parts are protected by mixing up sections, cipher-style encasing and locked rooms on the side; big jobs go through backdoor links to "the brain" and come back to their separate boxes; unlocks run from the main servers ("maybe"); for translation the owner starts on CUDA, lines the pure version up in parallel while encrypted, shields the normal CUDA, shuffles and swaps, may add feigned steps, then decrypts what is needed and runs.

| # | Problem (simplified) | Status | What is the (words) | What is still open (hint-free) |
|---|---|---|---|---|
| 1 | Apps just work | SOLVED-BY-the-WORDS (plan level) | ""; test idea 11:45 AM "" | none at plan level; the test result is not run |
| 2 | Translating other chips' code correctly | PARTLY | 12:12 PM flow: start on CUDA, pure in parallel while encrypted, shield, shuffle and swap, feigned steps, decrypt what is needed, run; 12:16 PM: the pure-side servers hold a list of , so it knows how to encrypt and transfer; 12:18 PM: a DMZ locked and blocked from both sides where things enter encrypted and match; 12:20 PM: "?"; 12:22 PM: "?" (a possible checking approach for open item 2); 12:25 to 12:33 PM: colour light whose frequency is the matcher, the reverses, routing versions (a rework of the earlier tree, vein, helix and magnet ideas) and a rerun over every combination (tested, see the core report 4.3b); 12:48 PM: numbered IDs (primes or odds and evens) in a fixed order (see the core report 4.3c); 12:50 to 12:52 PM: no-rounding equations, primes, odds/evens, 1s/0s, alphabet, tally lines, Roman numerals, dots, Braille, recombined (see the core report 4.3d) | OS-A below: (1) what each listed item becomes on the chip; (2) how to show results are exactly the same, including after vendor changes |
| 3 | Coders use the special parts without knowing the internals | PARTLY | "", "cryptologic codes to encase them", "" (offered with "perhaps" and "and or"); 12:12 PM shielding and shuffle | OS-B below: which of these, and what coders do see |
| 4 | Splitting a big job | PARTLY | "strength of task plus or times duration"; "backdoor links to big job"; "" | OS-C below: plus or times (the open choice), how strength and duration are known beforehand |
| 5 | Tier locking against cheaters | PARTLY | "an unlock that enables the other tiers"; "?" | OS-D below: what a cheater can still do, and what happens when the servers cannot be reached |

The other items (name, prices, tier map, outside-US rules) are unchanged.

### 8H. Check of all the past ideas against these answers (the pieces only)

| The piece (date, source) | How it extends these answers |
|---|---|
| Overlapping rotating keys, lock and key principles, Swiss and grandfather clocks (18 Nov 1:46 AM and , KEYS-LOCKS-CLOCKS) | An unlock key that rotates, with each key overlapping the next, fits "an unlock that enables the other tiers" and server-run unlocks. |
| Layered, staggered access levels, master-key style (Q45, 18 Nov : "yes layered, staggered, no multi layers, all the options") | The tier unlock ladder S1 to S10 as staggered levels. |
| Gates and shutters: "Open gate 1 step early" (17 Nov); shutters at various speeds (17 Nov) | Get the unlock ready one step before it is needed; open a section only while it is needed, then close it ("decrypt what's needed and run"). |
| HoldGate latch (12 Nov): holds until a change | A granted unlock held until it is changed or revoked. |
| TwinPath (12 Nov): the more used value gets the shorter path | Common small jobs stay on the short local path, rare heavy jobs take the long path to the brain; the same shape as "strength and duration" sending big jobs away. Two paths side by side also matches CUDA and pure in parallel. |
| Activity signal and rack signal (16 Nov) | A box reporting busy or idle to the brain. |
| Rooms and towers; tamper monitor (CONCEPT 11.6) | the hardware as the "locked room only my side can access"; a tamper alarm on the path. |
| Tree and root manifolds and leaf-vein loops (7:35 AM and 17 Nov , BIOMIMETIC-LIBRARIES) | Boxes as leaves, the brain as the trunk; a loop gives a second route (99% of leaves still served at 5% failures, against 55% for a plain tree). |
| Spare lanes, reroute, a failed part sold as a lower tier (A6, 17 Nov) | A spare server and a reroute; when the unlock cannot be reached, run the lowest hybrid instead of nothing. |
| Tiers and US-only (S1 to S10, 10:46 AM) | Only S4 and above need an unlock; S7 to S10 unlocks run from US servers; S1 to S3 are free worldwide. |
| Software plan, free pure version from the floor up (10:30 AM answer 2) | The pure version is the target the parallel run lines up with. |

**Variants made only from the pieces:** V-S5 unlock keys that overlap as they rotate (keys, locks and clocks plus the early gate). V-S6 two servers with a reroute, and the lowest hybrid as the fallback (spare lanes, A6). V-S7 heavy jobs on the long path to the brain, common jobs on the short local path (TwinPath plus the 12:06 PM rule). V-S8 a section opened only while it is needed and closed again (shutter and latch). V-S9 the lowest hybrid plugged into existing things as the test bench (the 11:45 AM idea) for problems 1 and 2.

### 8I. Open problems that remain (goal, limits, what to beat; no hints)

- **OS-A (problem 2) Exactly correct translation. Status: PARTLY.** Goal: code written for other chips and for CUDA is converted to run on your hardware with exactly the same results as the original. Open part 1: what each listed item becomes on your chip. Open part 2: how to show the answers come out exactly the same, number for number, including when the vendors change their lists. The 12:50 to 12:52 PM exact-code tests are in the core report, Section 4.3d; they do not close these two parts. The 12:25 to 12:33 PM tests of the matcher are in the core report, Section 4.3b; they do not change these two open parts. Limits: your protection flow stays (encrypted, shuffled, feigned steps, the sealed matching zone); performance is not compromised (10:30 AM answer 2); current software keeps working; no vendor code is copied (counsel checks that line). Beat: the translation mistakes developers hit today with the closest free thing.
- **OS-B (problem 3) What the coder sees.** Goal: say which parts coders can use, what they see of them and what stays hidden. Limits: coders still get your speed; nothing secret shows in a free tier; counsel judges what is claimable. Beat: today's cost and pain of switching.
- **OS-C (problem 4) Choosing the jobs that go to the brain.** Goal: a rule, plus or times (your choice), with a way to know strength and duration before a job runs. Limits: boxes stay separate; results come back to their own box. Beat: the waiting time with every job kept local.
- **OS-D (problem 5) Locks that cheaters cannot get around.** Goal: tier locks that hold when someone copies, replays or bypasses. Limits: the servers can be down and some sites are offline; export rules; counsel first. Beat: a lock that blocks honest users or can be bypassed.

Simulation results for these (scheduler, brain routing overhead, unlock latency and offline risk, decoy and decrypt overhead), the public-facts note and optional design notes are in CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md (Section 4A to 4C); they are not the and are not part of this log.

## 9. Export-control note for the secret tiers (generic, not legal advice)

- Software and technical data for the Military and Private tiers may be export-controlled even when only shared under an NDA. An NDA does not replace an export classification.
- "Free but US only" is a business choice; it also has to be checked against export rules for each tier (and a free public posting is treated differently under the civilian EAR and under ITAR for defense data).
- Military stays generic: no weapons, platform or classified details in any file, and no government-provided information.
- Before any foreign filing, a foreign-filing licence is needed (35 U.S.C. §184); do not send the secret tiers abroad or to foreign nationals until counsel says it is fine.
- If a secrecy order ever arrives, follow it exactly and call a patent attorney.
- **Outside-US rule (the 10:46 AM answer, replacing the 10:30 AM "lowest one or two" line):** S1 to S3 free abroad; S4 free abroad only if that does not jeopardize things (per product and country), otherwise the first paid tier abroad; S5 and S6 paid abroad; S7 to S10 US only by default; S7 and maybe S8 for allies or others only under special NDAs and contracts with US government approval, the lawyer, and outside unknowns; Military and Private (S9, S10) stay US only. Each abroad route, including free S1 to S4 and any S7 or S8 deal with an ally, still needs an export classification and, where required, a licence before anything is sent, posted or rented; the government's OK noted is part of that check. Because the software tiers follow chip tiers, a high chip tier can make even a lower software tier controlled, so classification comes tier by tier and country by country. Remote access and rental to restricted destinations can be controlled even when no file is handed over. Software sent to non-US users, including the free worldwide tiers, is also checked for the destination and the user. Military stays generic.
- Counsel items: classification of each secret tier, and who may receive it. See also `07-export-control/itar-ear-note.md`.

## 10. Status and next steps

- Nothing filed, paid for, sent or published. Drawings and claims are not refreshed for software yet; that waits for the yes.
- No simulation was run for this brief, so no worst/middle/best numbers apply yet. If a software sim is run later, it gets all three cases.
- Free first middle tier: from the 9:48 AM answer, reaffirmed at 10:00 AM.
- Answered 10:30 AM: items 1 to 10 and 12 (4, 9 and 12 by delegation). Kept as a reminder: item 11 (the name). Answered 10:46 AM: follow-ups A and B. Pending: the review of the tier map (Section 6A) and the recommendation (Section 8C); the naming reminder.
- Backups: `backups/PRE-software-brief-snapshot-*`, `PRE-verbatim-brief-snapshot-*` and `POST-software-brief-snapshot-*` (each with a checksum).
- Added 12:12 PM 18 Nov: the 11:45 AM, 12:06 PM and 12:12 PM answers are logged verbatim in Section 8F; status of the five problems in 8G; the-pieces check and variants in 8H; open problems OS-A to OS-D in 8I. Nothing filed, paid for, sent or published; claims untouched.
- Added 12:19 PM 18 Nov: the 12:16 PM and 12:18 PM answers logged verbatim in Section 8F; OS-A (translator) is PARTLY with two open parts. Nothing filed, paid for, sent or published; claims untouched.
- Added 12:21 PM 18 Nov: the 12:20 PM matching-signal question logged verbatim in Section 8F; OS-A items 1 and 2 unchanged.
- Added 12:23 PM 18 Nov: the 12:22 PM question logged verbatim in Section 8F; OS-A item 1 unchanged, item 2 has a possible checking approach named, still open.
- Added 12:42 PM 18 Nov: the 12:25, 12:28, 12:32, 12:33  and 12:33  messages are logged verbatim in Section 8F with status lines; the 12:32 PM item is logged as a rework of the earlier ideas with their original dates. OS-A items 1 and 2 unchanged. Results are in the core report, Section 4.3b.
- Added 12:46 PM 18 Nov: the 12:45 PM question  logged verbatim in Section 8F; OS-F closed as the selection from the ideas; OS-A items 1 and 2 unchanged.
- Added 12:48 PM 18 Nov: the 12:45 PM follow-up  logged verbatim in Section 8F; OS-F stays closed as the current best, and beating it is the ongoing improvement target, not a gap.
- Added 12:52 PM 18 Nov: the 12:48 PM idea (numbered IDs in a fixed order) logged verbatim in Section 8F; OS-A items 1 and 2 PARTLY addressed, still open as stated; test results are in the core report, Section 4.3c.
- Added 12:56 PM 18 Nov:, (12:50 to 12:51 PM) and (12:52 PM) messages logged verbatim in Section 8F with status lines; results of the exact-code test and of the recombination are in the core report, Section 4.3d. OS-A items 1 and 2 stay open as stated there.
- Added 1:12 PM 18 Nov: (1:03 PM), (1:04 PM) and (1:05 PM) messages logged verbatim in Section 8F with status lines; test results are in the core report, Section 4.3e. OS-A stays PARTLY addressed; rounding, conversion and overflow stay open as stated there.
- Added 18 Nov: (verbatim since) and (verbatim) logged in Section 8F; item 21 (thin wall) tested with codes bypassing each other and shooting through each other, core report Section 4.3l, Result 7.
- Added 18 Nov:, to, to, and messages logged verbatim in Section 8F with status lines (items 14 to 20); results of the all-combinations pass, games and mazes, the DMZ-versus-direct comparison and the one-way relay are in the core report, Section 4.3l.
- Added 18 Nov: to, and messages logged verbatim in Section 8F with status lines (was not received verbatim). Results are in the core report, Sections 4.3f to 4.3k: two-key and multi-key meshing, shielded moving volleys, prism bounce and long/short timing compensation with all the timing ideas (named, secret ones named only), rounding totaled to their side with the side keeping the whole difference, and the final combined ranking with every invention marked helped or not. Scope: translator only; no runtime was started for other inventions. OS-A stays PARTLY addressed. Nothing filed, paid for, sent or published; claims untouched.
- Added 18 Nov:, and messages logged verbatim in Section 8F with status lines; modeled tests in `10-software-code/` and `work-allinv-2026-11-18/cards_1069_1079_check.py`. Nothing filed, paid for, sent or published; claims untouched.

- Added 18 Nov: logged verbatim and the parent's relay of logged (wording not supplied) in Section 8F with status lines; stubs closed from the words (`STUBS-AWAITING-project.md`); persisted observer learning built (`swstack/learning.py`). Nothing filed, paid for, sent or published; claims untouched.
