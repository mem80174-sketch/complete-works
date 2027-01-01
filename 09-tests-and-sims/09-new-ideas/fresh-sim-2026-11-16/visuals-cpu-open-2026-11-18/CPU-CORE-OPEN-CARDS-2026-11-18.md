# CPU core and package: what is still open (18 Nov 2026, built after)

[Chat quote omitted; message IDs:]

**Scoreboard (27 elements): 18 SOLVED by your words, 4 PARTLY, 3 OPEN, 2 OPEN but already carded earlier (package items, not repeated here).** The 7 cards below cover the 4 PARTLY and 3 OPEN items.

**Method.** Sources read: CPU-FINDING, CPU-OPEN-PROBLEMS, CORE-QUBITS-SOFTWARE-FROM-the-IDEAS (core sections 2.1 to 2.3 and 5), QUESTIONS-RESOLVED, STUBS-VS-the-IDEAS, SOFTWARE-DESIGN-BRIEF (the verbatim quotes), 10-software-code/STUBS-AWAITING-project.md and `swstack/commands.py` (read only), the idea log and the corrections log. The chat transcript tools returned no record to this helper, so quotes are the ones already logged verbatim in those files. Sealed files were not opened (only the name SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md was seen). Claims files were not opened for editing. Only the words of project are used as answers; combinations are flagged "combo" where two or more of the pieces together answer an item, so the owner can overrule.

## 1. Every core and package element, with status

| # | Element | Status | The exact words and date (the answer) |
|---|---|---|---|
| E1 | What orders the core understands (command list) | SOLVED | 18 Nov 2:41 PM : "". 3:19 PM : "". 4:05 PM : "". 12:48 PM : IDs "". |
| E2 | Knowing what an order means (decode) | SOLVED (function level) | Same ("their instruction will turn into my answers"), 4:33 PM: . How the core's steps are laid out is card 1. |
| E3 | Running add, subtract, multiply, divide; too big, too small, by 0 or 1 | SOLVED (function level) | 3:00 PM : "." 1:15 PM : "". The circuit that does it is card 2. |
| E4 | Compare, jump | SOLVED | 4:06 PM : "". |
| E5 | Runs today's software too | SOLVED | 18 Nov 9:40 AM: "." 12:32 PM : "". |
| E6 | Own core versus keeping an existing one | SOLVED (combo) | 17 Nov 2:20 PM: "the design aims to design my own new CPU". 18 Nov 9:18 AM: "". Both paths are the. |
| E7 | Which order runs first | SOLVED | 2:43 PM : "." 4:05 PM  above. |
| E8 | Guessing ahead without leaks | SOLVED (combo, flagged) | 6:01 PM: . 17 Nov 12:32 PM: "." (jump chosen by a brain). 2:39 PM: . Observer brains learn what comes next, the gate opens early, and the safety rules are the leak test. The owner can overrule this reading. |
| E9 | Errors, failsafes, self-repair | SOLVED | 2:47 PM : "". 2:44 PM : "." 2:46 PM : "Self diagnostic and fixes". Spare lanes and reroute: 17 Nov 9:23 PM, A6 "adopt as a tier route". |
| E10 | Keeping jobs apart and secret | SOLVED | above; 1:11 PM: "..." |
| E11 | Idle power | SOLVED | 13 Nov 12:19 AM: "". 16 Nov 5:28 PM activity signal (idea log). |
| E12 | Feeding the core from memory | SOLVED | 12 Nov 6:30 PM (pos. 968): "". 12 Nov 6:47 PM: "." Towers 1, 2, 4 up to 48 (17 Nov). |
| E13 | Near-memory rules: what stays, what decides | SOLVED (combo) | 3:08 PM : "." 5:07 PM : "". The most used stay on the short side; timers send them back. |
| E14 | Near memory room on the chip | PARTLY | Rules solved (E13); the size is "infinite" in software. A chip needs real room: **card 5**. |
| E15 | Registers (what holds numbers in use) | PARTLY | 12 Nov 6:30 PM above: light stores 0s and 1s and HoldGate holds a bit until it changes. How many, how big, where: **card 3**. |
| E16 | Core clock, or no beat | OPEN | Only timing for links is the: 12 Nov 7:27 PM: "". 18 Nov 1:46 AM keys, locks and clocks words. The core beat itself is not in the words: **card 4**. |
| E17 | Steps an order goes through inside the core | OPEN | The 12:48 PM note "OoO?" is a question, not a design. Nothing describes the core's steps: **card 1**. |
| E18 | Math circuit (what physically adds) | OPEN | The result rules are the (E3). The circuit is not: **card 2**. |
| E19 | How many cores and how big | PARTLY | 17 Nov 10:50 PM: "." 18 Nov 3:09 AM: "." 17 Nov 3:21 AM: "." (I may not pick for you: **card 6**.) |
| E20 | What the 3 big and many small brains are made of and where | PARTLY | 12:32 PM : "". The structure is the. What they are made of and where they sit is not: **card 7**. |
| E21 | Links between parts of a core | SOLVED (combo) | 18 Nov 7:35 AM: "..."; 17 Nov 10:38 AM: "." Veins and loops are the routing. |
| E22 | Heat and cooling of the package | SOLVED | 11:52 AM, 12:13 PM and 10:38 AM 17 Nov (pumps, flood gates, hollow core); 16 Nov 10:55 PM: "." |
| E23 | Freed fan space | SOLVED | 17 Nov 2:47 PM: "." Uses picked 18 Nov 1:06 AM. |
| E24 | Package sizes and generations | SOLVED | E19 words (6 sizes per generation); tiers C/M/P (18 Nov 8:07 AM). |
| E25 | Where the package sits, tower count | SOLVED | 3 placements, 1, 2, 4 up to 48 towers (17 Nov). |
| E26 | Package cooling liquids, wrap and weather packs (old problems 22 to 34, Q24 to Q26, Q28 to Q31) | OPEN, already carded | Asked earlier in CPU-OPEN-PROBLEMS-2026-11-18.md; no answer yet. Not repeated here. |
| E27 | Do neighbouring lanes change together (old problem 15) | OPEN, lab measure | Needs a lab reading, not an idea. Not repeated here. |

Not asked on purpose: who makes the silicon and which process. Not needed for the idea or the provisional, and not in the words.

## 2. The 7 cards

For each: the question, why it matters, a simple example. No hints. The picture is next to it.

**Card 1. Steps from order to answer** (visual: `cpu-open-1-steps-order-to-answer.png`)
- Question: From the moment an order reaches your core to the moment the answer is ready, what happens, step by step?
- Why it matters: a core is defined by what it does with an order, in what order. The drafts have the feed but no core steps, so there is nothing for a claim on the core to describe.
- Example: the order "3 + 4" arrives. At the end, 7 is ready. What happens in between?

**Card 2. The math unit** (`cpu-open-2-math-unit.png`)
- Question: Inside your math unit, what does your chip do to two numbers to make the sum?
- Why it matters: your rules already say what the answer is (exact, whole difference kept). They do not say how the chip gets there, and this is where speed and power are won or lost.
- Example: 0101 (5) and 0011 (3) go in as 0s and 1s. 1000 (8) comes out.

**Card 3. Numbers in use right now** (`cpu-open-3-registers.png`)
- Question: What holds the numbers your core is working on right now: how many at once, how big each, and where on the core?
- Why it matters: the math unit needs its numbers close and ready. HoldGate holds a bit; the holding place for working numbers is not described.
- Example: the core works on A + B and needs C next. Where do A, B and C sit?

**Card 4. Keeping the core in step** (`cpu-open-4-core-timing.png`)
- Question: What keeps every part of your core in step with each other?
- Why it matters: parts that finish at different times corrupt answers. Your link timing is solved; the inside of the core is not.
- Example: parts A, B and C must all finish before the next step starts. What keeps them together?

**Card 5. Near memory on the chip** (`cpu-open-5-near-memory.png`)
- Question: How much room on the chip does the short side get, and how many steps sit between the core and the towers?
- Why it matters: "infinite" works in software, but a chip has limited room, heat and cost.
- Example: a chip outline with the core, the short side and the long side (towers); room is limited.

**Card 6. How many cores, how big** (`cpu-open-6-core-count-size.png`)
- Question: For one package, how many cores, and how big is each?
- Why it matters: it sets heat, cost and which tier each package belongs to. You asked for questions here because you were not sure which is better and I may not pick for you.
- Example: a package outline with room for some cores; size and heat are limited.

**Card 7. Your big and small brains** (`cpu-open-7-big-small-brains.png`)
- Question: What are your big brains and your small brains made of, and where do they sit?
- Why it matters: your structure is set (3 big at the top, many small below), but a patent describes things that exist somewhere. What they are made of and where they sit is yours to say.
- Example: 3 big brains hand jobs to 6 small ones; they sit somewhere and do the deciding.

## 3. Checks and notes

- Cards 1 to 7 contain no suggested answers. Pictures show the problem and "?" for the part. Only the settled words are shown in the blue box.
- Settled items marked "combo" (E6, E8, E13, E21) are my reading of two or more of the pieces together. The owner can overrule them. If the owner does, they become cards.
- My own ideas for these items go only in the sealed file, as numbered choices, if at all. None was written here.
- No existing file was edited. No backups were needed. Claims v9, v10 and v11 md5 checked before and after: 66a68b41822707b683d1d50b45e4b952, 1db53e092f737cdc07fc9c4b201daad5, bf97ece11552815f8a1fc79c07d5f85e.
- Generator: `make_cpu_cards.py` in this folder.
