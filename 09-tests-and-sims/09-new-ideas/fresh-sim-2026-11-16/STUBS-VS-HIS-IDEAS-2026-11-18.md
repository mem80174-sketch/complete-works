# Stubs against the ideas, 18 Nov 2026 

PRIVATE. Written for the project. The words (2:32 PM, verbatim): .

What this is: each of the 19 open items in was run against every idea of the in the log (items 1 to 22, and every earlier idea in `SOFTWARE-DESIGN-BRIEF-2026-11-18.md` Section 8F and `CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md`), worst, middle and best, using the saved tests and the new tests in `work-allinv-2026-11-18/stubs_test.py`. **No design was invented and no gap was filled.** A status of SOLVED needs the words to give the answer itself; running the ideas and getting numbers does not count as the answer. Prices, export and money stay the. My own ideas are only in `SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md`.

**Result (updated  with  rules and  answer): 0 of 19 solved by the ideas alone, 15 partly, 4 still open (items 10, 12, 18, 19).** Stubs 1 and 2 moved from open to partly when the owner answered at 2:41 PM (Section 7); their remaining open pieces, and the overflow part of stub 4, each have a simpler question and a picture with question marks for the part (Section 3, folder `visuals-open-2026-11-18/`).

## 1. Item by item

| # | Open item | Status | The ideas that bear on it (verbatim source) | What the test shows (worst / middle / best, (A) = my assumption) | What is still the |
|---|---|---|---|---|---|
| 1 | The per-instruction command list and the order of the IDs | PARTLY (moved from STILL OPEN at 2:41 PM) | (2:41 PM): ; 12:48 PM: "?" | The words name the classes on the list: all math, data moves, compares. Each class was run through the methods (Section 7). Individual commands are not listed, and it is not stated whether converts and overflow handling are on the list. | The individual commands and their numbering; whether convert and overflow handling are on the list |
| 2 | What each listed item becomes on the chip | PARTLY (moved from STILL OPEN at 2:41 PM) |: "their instruction will turn into my answers";: ; 12:12 PM:  | Math and data moves become the answers by the methods (add, multiply, divide, move: solved by the ideas; compare, convert: partly; overflow handling and divide by zero: open). See Section 7 for worst, middle and best. | What a convert out of range, an overflow, a divide by zero or a not-a-number becomes; which answer a compare gives when the exact answer and the vendor's rounded one differ (3:19 PM): load and store go to the memory plus a direct cloud server, then add, subtract, multiply, divide or conversion to the codes; tested in Section 16. Still the: commands that are none of these, whose cloud, which code when. |
| 3 | Same answers number for number when a vendor changes its list | PARTLY | 12:16 PM: ;: ;: "..." | The arithmetic (their total plus the whole difference) matches the vendor 100.00% / 100.00% / 100.00%, against 6.0% / 5.7% / 7.1% for rounding on their side only. A vendor changing its list is not in any of the ideas, so it was not testable. | What happens to the list and the numbers when a vendor changes its own list |
| 4 | Division, overflow policy, conversion between formats | PARTLY (answer, Section 11; the overflow and non-number parts now answered, three gaps left) | (above); 1:03 PM: ; | Rounding (the part division produces) is answered by. The whole difference needs up to 49 / 29 / 16 bits (worst / middle / best): it overflows 32 bits in 99.9% / 0.0% / 0.0% of adds and 64 bits in 0.0% in every case; multiply-add differences need 24 / 40 / 26 bits (32-bit overflow 0.00% / 0.23% / 0.00%). Rounding the whole result once at the boundary (the zero-and-restamp family) matched the vendor's step-by-step rounding only 4.7% / 5.7% / 6.8%. | What to do on overflow; how division and format conversion are to behave: too big splits into equal parts, by 0 or 1 works, not-a-number uses the codes, too small grows to optimal size (Section 11). Still the: how many equal parts the chip may use, what 'optimal size' is, what a divide by zero gives. |
| 5 | Shielding on the wire | PARTLY | 12:06 PM: ; 12:12 PM: ; 12:18 PM: the DMZ;:  | All the offered pieces were run together (the 'and or' reading: every option allowed): shielded moving volleys plus the key mesh cut what a tap can read to 7.8e-6 of the signal in all three cases, with the match unchanged (99.9983% / 100% / 100% at 20,000 instructions). The owner offered the pieces with 'perhaps' and 'and or', so which pieces are used and how each works is not fixed by the words. | Which of the options are used together, and the exact cipher, shuffle and feint |
| 6 | OS-B: what the coder sees | PARTLY | (above): ; 10:30 AM answer 4: " | The words say coders do not see the internals. They do not say what the coder does see. (No numeric test applies.) | What the coder sees |
| 7 | OS-C: which jobs go to the brain | PARTLY |:  | Plus against times (random jobs, strength and duration 1 to 10 (A), top 40% / 20% / 5% sent): the two rules send the same jobs 91.8% / 97.0% / 94.3% of the time, and disagree on the rest. | Plus or times (the 'plus or times' is the choice); how strength and duration are known beforehand |
| 8 | OS-D: tier locks and the unlock mechanism (grant, check, servers down) | PARTLY |: ; "?"; the older ideas: overlapping rotating keys, HoldGate (a grant held until changed), spare servers with reroute and the lowest hybrid as the fallback | With the HoldGate and a spare server (server uptime 99% / 99.9% / 99.99% (A)): a user already unlocked keeps access through an outage in all cases; a new unlock succeeds 99.00% / 99.90% / 99.99% with one server and 99.9900% / 99.9999% / 99.999999% with two. Nothing tests cheating: none of the ideas says how a cheat is stopped. | How a grant is checked and made hard to fake; the offline rule |
| 9 | OS-E: what runs where at each tier; hybrid split of CUDA and pure | PARTLY |: ; TwinPath (common jobs on a short local path, rare heavy jobs on the long path) | TwinPath makes the average lookup 0.80 / 0.68 / 0.50 of the time (short path of 16, Zipf workload (A)). Nothing says which parts run where at each tier. | What runs where at each tier; how a hybrid splits |
| 10 | Prices | STILL OPEN | 10:30 AM answer 6 (forms: all three, "as many options as we can"); ""; "increasing prices"; "the first middle is free" | No ideas of the give any figure; no test applies (money is the). | Every price |
| 11 | Key-mesh family and the 3-key reading | PARTLY |: "... the teeth close mesh connect";: "Also try multi key"; (x and y axes); games, mazes, Dos (to); puzzle pieces; organic designs, periodic table, molecules | All of the families tie on match: 99.9983% worst at 20,000 instructions, 100% middle and best. They differ in forgery work and speed (guess bits, worst case, middle latency): puzzle 104 bits, 3.9 ns; Dos 116, 4.6; chess 137, 4.1; maze 368, 7.0; checkers 183, 5.1; XY both axes 1,290, 10.1. Any 2 of 3 keys is the winner's reading in the tests. The words do not choose one. | Which family closes; whether 'any 2 of 3' is what intended |
| 12 | Short-path size for TwinPath | SOLVED-BY-the-IDEAS for the size (3:08 PM, Section 13); timer length still the | TwinPath (the, 17 Nov): common jobs on a short path, rare ones on the long path | The idea has no size. Sweeping the size on my frequency assumption (A), the share of lookups kept close rises steadily with no flat spot: for the middle case 16 commands cover 45.2%, 64 cover 63.4%, 256 cover 81.8% (worst 27.9% / 69.3%, best 71.0% / 94.0% for 16 / 256). The answer depends on the workload, which is unknown. | How many commands stay on the short path:  removes the size number: every command gets a shadow on the short side (hit rate 90.2% / 91.5% / 96.0% worst / middle / best at 20,000 kinds, 99.5% at 1,000 kinds, against 5.9% / 31.8% / 66.5% for the old fixed 16). Gap: how long a shadow stays (the 'if need be'). |
| 13 | Exact loop topology of the veins | PARTLY | 12:32 PM : ""; tree and leaf-vein loops (earlier) | Veins with 8 branches won every route test (route-only match 98.6% / 100% / 100% at 1,024 to 4,096 endpoints; veins with 4 branches 94.3% to 97.5% worst). The loops are in the model as a primary link or a loop link per hop. The exact wiring of the loops is not in any of the words. | The exact wiring of the loops |
| 14 | Exact tile rules for the domino and mahjong checks | PARTLY |:  | Using the real published rules of those games as board checks, single-slot damage is caught (check coverage worst case): grid parity 99.99999999%, domino end-match 99.9999988%, mahjong set-completion 99.9999971%, go liberties 99.9999989%; 100% middle and best. 'Extend them anyway fit' leaves the extensions to the owner. | Whether the real rules are what required, and any extensions |
| 15 | Placeholder pattern and real erase mechanism for the relay | PARTLY |:  | The relay (wipe to placeholder, takeover erasing while taking over): match 96.8% worst, 100.00% middle, 100.00% best; plaintext window 5.0 / 1.0 / 0.1 ns. The words give '0s and 1s' as the placeholder and takeover-by-overwrite as the erase; the exact pattern and the physical erase are not in them. | The exact 0-and-1 pattern; the physical erase on the hardware |
| 16 | Which suites sit in which middle test kit (S4 to S7) | PARTLY | 10:30 AM answer: " entry is free to get them going"; "" | The words fix the progression and that the first middle is free. No idea of the says what is in each kit. | What goes in each kit |
| 17 | What the tool does beyond the front end | PARTLY | 10:30 AM answers 7 and 8: "; 9:40 AM: "guide and or tool for free" (brief note about tool pricing is in the stubs file) | The words give who the tool is for and put the translator at the top tiers. They do not list what the tool does. | What the tool does |
| 18 | The pure (floor-up) version | PARTLY (moved from STILL OPEN at 3:15 PM, Section 15) | 12:06 PM: ; the chips (optical memory line, CPU package, original six) | The inventions were all run (all-inventions pass); none says what the pure software version consists of. | What the pure version is: layer priority 5 6 4 1 2 3 (runtime/driver, hardware floor, compiler, apps, libraries, language) and ; tested in Section 15. Still the: what is in each layer of the pure version, extra layers, whether the lowest layer may jump the queue. (3:20 PM): layers act as a filtering device, tested in Section 17; what each layer checks is still the. |
| 19 | The platform name | STILL OPEN | 10:30 AM answer 11: "Can be answered later. Keep reminder." | None (retained it as a reminder). | The name |

## 2. Notes on the tests
- Run from the saved translator results (`work-match-2026-11-18/`, 4.3b to 4.3l of the core report) and the new `stubs_test.py` (plus-or-times, unlock availability, short-path size). Every (A) figure is my assumption; the ideas are the only things run.
- The relay and wall rows use the full-space model (20,000 instructions); the translator winner is unchanged by items 14, 16, 18 and 22.
- Nothing here edits the claims or files; no claim was added.

## 3. Still-open items asked again, simply (hint-free), with a picture

- **Item 1:** Which commands are on your chip's list, and in what order do they get numbers?  Picture: `visuals-open-2026-11-18/open-01-command-list.png`
- **Item 2:** Besides load, store, add, subtract, multiply, divide and code conversion, what does your chip do with a compare, a jump, a wait for the other side, or a number-format change?  Picture: `visuals-open-2026-11-18/open-02-what-each-becomes.png`
- **Item 4b (open part of item 4):** What should your chip do when splitting a too-big result needs more equal parts than it has, how big is the optimal size for a too-small value, and what is the answer to a divide by zero?  Picture: `visuals-open-2026-11-18/open-04-overflow-exceptions.png`
- **Item 10:** What should each tier cost?  Picture: `visuals-open-2026-11-18/open-10-prices.png`
- **Item 12b (open part of item 12; the size itself was answered at):** If the short side runs short of room, how long should a command stay there before it goes back, and how long before one on the long side comes to the short side?  Picture: `visuals-open-2026-11-18/open-12b-shadow-timer.png`
- **Item 18:** In your pure version, what is inside each layer from the hardware floor up (your order is set), what other layers do you want, and should the lowest layer ever go ahead after a long wait?  Picture: `visuals-open-2026-11-18/open-18-pure-version.png`
- **Item 19:** What do you want the platform to be called?  Picture: `visuals-open-2026-11-18/open-19-platform-name.png`

The pictures show only the problem: the part is a question mark; the other boxes are labels from the words. No suggestion is in any of them. Items marked PARTLY keep only the 'still the' column of Section 1 as their open question.

## 4. Recombination of all the ideas against the 19 stubs 

 (2:38 PM, verbatim): . Item 23 is a separate message, (2:37 PM), logged in the brief. Method: the ideas were grouped (G1 to G13 below), and every group, singly and in every combination of two or more, was checked against each stub for whether its words or its tests answer the stub. A cross means the group bears on the stub (it has words or numbers about it), not that it answers it. The numbers behind the crosses are in Section 1 and in 4.3b to 4.3l of the core report (the translator search covers about 4.3 quadrillion combinations; the stub checks are exact reads of the words, so recombining groups adds a cross only where one group's words feed another's).

- **G1:** DMZ and two-sided matching 
- **G2:** Carriers, colour light, reverses, tree, roots, veins, helices, magnets (to)
- **G3:** Exact codes and numbers: primes, odds and evens, alphabet, tally, Roman, dots, Braille, no-rounding, 
- **G4:** Keys and meshes: two keys, multi-key, x and y axes, games, mazes, Dos, puzzle pieces, organic designs, ratios, weights
- **G5:** Timing: volleys, prism bounce, long and short paths, secret timing (to)
- **G6:** Ink principles and vanishing ink
- **G7:** Brain signalling and storage (item 18) and prism routing (item 16)
- **G8:** One-way relay, DMZ bypass, thin wall, shooting through (items 19 to 22)
- **G9:** Tier and sales plan: free and paid, guide, tool, kits, translator for the top tiers
- **G10:** TwinPath, HoldGate, spare lanes, overlapping keys, activity signal, tamper monitor (earlier ideas)
- **G11:** The chips: optical memory line, CPU package, core, qubits, original six
- **G12:** Hybrids with all CUDA and all pure, the unlock, the app switching over 
- **G13:** Shielding offers: cipher encasing, shuffle, swap, feints, locked rooms 

| Stub | Groups that bear on it | Any group answers it outright? |
|---|---|---|
| 1 | G12 G11 | no |
| 2 | G12 G3 G11 | no |
| 3 | G1 G3 G12 | no |
| 4 | G3 | no |
| 5 | G13 G1 G5 G8 G4 | no |
| 6 | G13 G9 G12 | no |
| 7 | G12 G10 G7 | no |
| 8 | G12 G10 G4 G9 | no |
| 9 | G12 G10 G9 G11 | no |
| 10 | G9 | no |
| 11 | G4 G1 | no |
| 12 | G10 G5 | no |
| 13 | G2 G10 G7 | no |
| 14 | G4 G2 | no |
| 15 | G8 G1 | no |
| 16 | G9 | no |
| 17 | G9 G12 | no |
| 18 | G11 G12 | no |
| 19 | none | no |

Recombining everything changes no status: no stub gets answered by the words alone, because the missing parts (the command list, what a command becomes on the chip, prices, the short-path size, the pure version, the name) are facts only on record. The recombination does confirm that the groups that bear on a stub never contradict each other.

## 5. Is it a new CUDA? Layer by layer (superseded by Section 14)

CUDA is the whole software stack that lets people program one maker's chips. This table lists the layers of such a stack and what the design covers. Covered means the words or tests set it out; partly means a plan or a part exists; open means nothing of the sets it out yet.

| CUDA-equivalent layer | Covered by the design? | What exists (the words and tests) | Still open |
|---|---|---|---|
| Language and programming interface (what coders write and call) | Open | The 'free guide' and 'special parts without knowing the internals' (10:30 AM) say coders work on current software and learn the parts as add-ons; the hybrid carries all of CUDA and all of the pure version . | The language, the calls, the programming model of the pure version (stubs 6, 18) |
| Compiler and translator (turning other chips' code into the) | Partly | The translator flow: start on CUDA, the pure side in parallel while encrypted, DMZ matching, the exact arithmetic , the server-held list of the vendor's commands (12:16 PM). Tested in the model: match 99.9983% worst, 100% middle and best at 20,000 instructions. | The command list, what each command becomes on the chip, vendor-list updates, division, overflow, conversion (stubs 1 to 4) |
| Runtime and scheduler (placing and running jobs) | Partly | Jobs sent to the brain , backdoor links to big jobs, boxes that go idle and return ; TwinPath short and long paths; HoldGate; spare lanes; reroute. | Plus or times, how strength and duration are known beforehand, what runs where per tier, the short-path size (stubs 7, 9, 12) |
| Libraries (ready-made maths and building blocks) | Open | Test kits that match the middle tiers (10:30 AM). No library content is named in the words. | What the kits and any libraries contain (stub 16) |
| Driver and hardware interface | Partly | The chips are designed and modelled: optical memory line and CPU package, core, feeds and runtimes (all-inventions pass). No interface between software and these chips is set out. | The interface between the software and the chips; what a command becomes (stubs 2, 18) |
| Tools and debugger (profilers, test and debug aids) | Open | A tool for mid-level companies and products (10:30 AM); test kits. Nothing says what it measures or shows. | What the tool does (stub 17) |
| Security and access (protection, licensing, tier locks) | Partly, the strongest layer | Shielding offers (cipher encasing, shuffle, swap, feints, locked rooms), the DMZ, shielded moving volleys, key meshes in many families, the thin wall and shoot-through, tier gating with unlocks from main servers, tamper monitor. Tested: a tap reads 7.8e-6 of the signal, match unchanged; unlock holds through outages. | Which pieces are used together, the cipher, the unlock check and the cheat rule (stubs 5, 8, 11) |

Tally: 0 layers fully covered, 4 partly (compiler/translator, runtime/scheduler, driver, security), 3 open (language/API, libraries, tools/debugger).

## 6. The top-level rules for the whole stack (2:39 PM)

The words (verbatim): "". Read as three rules for every combination: **R1** never take others' data, keep only yours (the other side never sees plaintext during the match, and nothing of theirs is left behind: relay residue zero); **R2** always protect all data (a tap reads at most 0.1% of the signal, my threshold (A), and no plaintext exists inside a wall); **R3** always run perfectly (the side exact and the match perfect in all three cases: strict 100%, or practically at least 99.99%). They are acceptance tests, not mechanisms. They are NOT the per-instruction command list (stubs 1 and 2): the word 'commands' here means rules for the stack, so stubs 1 and 2 stay open.

Every combination at 20,000 instructions against the three rules (worst case match; 'tap' = share of the signal one tap reads):

| Combination | Match worst case | Tap reads | R1 | R2 | R3 practical (99.99%) | R3 strict (100%) |
|---|---|---:|---|---|---|---|
| DIRECT (no DMZ: no key mesh, open wire) | 99.9983% | 1.0e+00 | FAIL | FAIL | pass | FAIL |
| shield only (no key mesh, shielded moving volleys) | 99.9983% | 7.8e-06 | FAIL | pass | pass | FAIL |
| key mesh only (open wire) | 99.9983% | 1.0e+00 | pass | FAIL | pass | FAIL |
| FULL DMZ (key mesh + shielded moving volleys) | 99.9983% | 7.8e-06 | pass | pass | pass | FAIL |
| FULL DMZ + wall: (a) bypass: separate lanes, never touch | 98.1006% | 7.8e-06 | pass | pass | FAIL | FAIL |
| FULL DMZ + wall: (b) shoot through: same space, opposite directions | 92.1127% | 7.8e-06 | pass | pass | FAIL | FAIL |
| FULL DMZ + wall: (c) item 22: different speeds and lengths, lines+dots+Braille shortest form (order i) | 93.3834% | 7.8e-06 | pass | pass | FAIL | FAIL |
| FULL DMZ + wall: (c) item 22: different speeds and lengths, lines+dots+Braille shortest form / order: encrypt on collision, then decrypt as they pass | 93.3834% | 7.8e-06 | pass | FAIL | FAIL | FAIL |
| FULL DMZ + wall: (c) item 22: different speeds and lengths, lines+dots+Braille shortest form / order: swap places first, then encrypt on collision (reverse order) | 93.3834% | 7.8e-06 | pass | FAIL | FAIL | FAIL |
| FULL DMZ + wall: (c) item 22: different speeds and lengths, lines+dots+Braille shortest form / order: decrypt on collision, then re-encrypt as they pass (reverse order) | 93.3834% | 7.8e-06 | pass | FAIL | FAIL | FAIL |
| FULL DMZ + the one-way relay , no wall | 99.9820% | 7.8e-06 | FAIL | pass | FAIL | FAIL |
| the relay + bypass wall | 97.5634% | 7.8e-06 | FAIL | pass | FAIL | FAIL |
| FULL DMZ winner + lateral inhibition + mirrored halves (item 18) | 99.9998% | 7.8e-06 | pass | pass | pass | FAIL |

Reading: only combinations with BOTH the key mesh and the shielded volleys pass R1 and R2 together (direct, shield only and mesh only each fail one); of those, the full DMZ winner and the winner with lateral inhibition and mirrored halves also pass R3 practically. Every thin-wall variant (items 21 and 22) fails R3 in the worst case (92% to 98%), and the one-way relay  fails R1 in the worst case because a residue of 3.2e-5 bits per word is left behind (zero only in the best case). Nothing passes R3 strictly: even the winner is 99.9983% in the worst case at 20,000 instructions (100% in the middle and best cases). So design rule 'always run perfectly' is met in the middle and best cases and missed by 0.0017% in the worst case; the 0.0017% is what the retries do not catch.

**Which stubs the rules solve.** They solve the requirement part of stubs 3 (R3: same numbers every time), 5 (R2: protect all data on the wire), 6 (R1: the coder never gets another side's data), 8 (R1 and R2: the lock exists to keep each side's data its own) and 15 (R1: nothing left behind after the relay). They do not give a mechanism for any of them, they leave stubs 1, 2, 4, 7, 9, 10, 12, 13, 14, 16, 17, 18 and 19 untouched, and they do not choose among the tying key families (stub 11): every family that passes the key mesh passes R1 and R2 equally. Statuses in Section 1 therefore do not change: 0 solved, 13 partly (five of them now have their requirement set by), 6 open.

## 7. The answer to the command-list stub (2:41 PM) mapped onto the methods only

The words (verbatim): "". Each class of vendor operation was run through the existing methods only: the exact whole-difference arithmetic with the vendor's total , veins routing, HoldGate, TwinPath, the exact codes, the timing (latch deskew), the relay and the delegation to the brain. No method was added. Operands (A): best = values 1 to 2; middle = exponents within 20; worst = exponents within 300 and many near-cancelling pairs; 20,000 operations per class (`ops_check.py`).

| Vendor op class | Status | The words | Worst / middle / best | What the methods do not cover |
|---|---|---|---|---|
| Math: add, subtract, multiply | SOLVED-BY-the-IDEAS | "do all math... using my methods";  | the total plus the whole difference matches the vendor 100.0 / 100.0 / 100.0%; the whole difference fits one extra double (add 100.0 / 100.0 / 100.0%, multiply 100.0 / 100.0 / 100.0%) | nothing for these three |
| Math: divide | PARTLY | same words; the 'take the difference back in whole' applied to division as the exact remainder | quotient from the vendor plus the whole remainder: fits one double 100.0 / 100.0 / 100.0% | divide by zero and not-a-number inputs (OPEN) |
| Data move (load, store, copy, between endpoints) | SOLVED-BY-the-IDEAS | ; the tree, roots, veins and loops, HoldGate, TwinPath, long and short paths, latch deskew | best routing found: veins with 8 branches, HoldGate and TwinPath on, route-only match 98.6% / 100% / 100% at 1,024 to 4,096 endpoints, route latency 1.62 / 0.088 / 0.004 ns; whole chain 99.9983% / 100% / 100% (20,000 instructions) | how data is laid out and grouped in memory is not in the words |
| Compare | PARTLY | "same for compare"; the whole difference gives the exact sign of the difference | the vendor's rounded answer differs from the exact answer on 33.2 / 33.5 / 33.6% of near-tie compares (a third of my test pairs are rounding-ties, and every tie differs). The words say the answer is the; whether the app gets the exact answer or the vendor's rounded one (stub 3, R3) is not said | which answer a compare returns when they differ |
| Convert (double to single, integer to double) | PARTLY |, (restamp) | the vendor does the rounding; the whole difference fits one double 100.0 / 100.0 / 100.0% (single) and is a whole integer 100.0 / 100.0 / 100.0% (integer to double); restamping once at the boundary matched the vendor only 4.7 / 5.7 / 6.8% | what a convert gives when the value is out of range: 54.0 / 0.0 / 0.0% of my operands overflow or underflow a single (worst case: wide range) (OPEN) |
| Overflow handling and exceptions (too big for the format, divide by zero, not-a-number) | OPEN | none | the whole difference needs up to 49 / 29 / 16 bits (32 bits overflow 99.9 / 0.0 / 0.0% of adds, 64 bits 0% in every case), so the word holds it; the vendor's own overflow and exception results are not in any of the methods | what the answer is when the vendor result overflows, divides by zero or is not a number |
| Which ops run where (heavy math to the brain) | PARTLY | "strength of task plus or times duration"; backdoor links to big jobs | plus and times agree on the same jobs 91.8 / 97.0 / 94.3% (stub 7) | plus or times; how strength and duration are known |

Constraints from applied: every class above runs inside the winning combination (full DMZ), the only one that passes R1, R2 and practical R3 in Section 6; the thin wall and the relay are not used. Result: **2 op classes solved by the ideas (math add, subtract, multiply; data move), 4 partly (divide, compare, convert, brain routing), 1 open (overflow handling and exceptions, with divide by zero and the out-of-range convert inside it).** Stub 4 (division, overflow, conversion) stays partly: divide and convert-by-rounding are now answered by the methods; overflow and exceptions are not.

## 8. The runtime rules  tested against the scheduler, shielding, security and tools stubs

The words, verbatim: (2:43 PM) "." ('orioer' read as 'priority'); (2:44 PM) "."; (2:46 PM) "Self diagnostic and fixes". They are combined with the brain delegation; the (item 23) says , so the box has 3 brains. Every parameter is (A), mine. `runtime_check.py`.

**8a. Reason and weigh, sort in priority order, save and back up .** Box of 8 workers and 3 brains (each 4 times faster, the heaviest 20% of jobs go to a brain), jobs with strength and duration 1 to 10, load 95% / 80% / 50% of capacity (worst / middle / best), save and back-up cost 10% / 3% / 1% of a job. Mean job time (waiting plus work, time units) and the time for the heaviest 20% of jobs:

| Setup | Worst: mean / heavy | Middle: mean / heavy | Best: mean / heavy |
|---|---|---|---|
| unsorted, no backup (baseline) | 9.78 / 11.53 | 3.71 / 4.16 | 3.80 / 2.62 |
| sorted heavy first by strength plus duration, no backup | 13.49 / 4.51 | 4.02 / 3.89 | 3.76 / 2.58 |
| sorted light first by strength plus duration, no backup | 5.03 / 11.84 | 3.66 / 4.75 | 3.81 / 2.56 |
| sorted heavy first by strength times duration, no backup | 7.06 / 4.58 | 3.92 / 3.77 | 3.77 / 2.62 |
| sorted light first by strength times duration, no backup | 4.64 / 9.73 | 3.63 / 4.78 | 3.79 / 2.55 |
| best sort, background backup | 5.92 / 15.39 | 3.64 / 4.63 | 3.85 / 2.61 |
| best sort, backup inline (stalls the job) | 37.08 / 158.63 | 3.77 / 5.11 | 3.79 / 2.60 |

Plain reading: sorting only matters when the box is nearly full (worst case): light jobs first cuts the mean time by about half (9.8 to 4.6 to 5.0) but makes the heavy jobs wait more; heavy jobs first does the opposite (heavy 11.5 down to 4.5). Which of these 'priority order' means is not in the words, so it is open. In the middle and best cases sorting changes nothing beyond the noise of one run (a few percent). Backup: inline backup (the job stalls while it saves) makes the worst case unstable (mean 37 against 5), while background backup (copy when a server is free) costs about 28% in the worst case and under 2% in the middle and best cases (noise-level): so '' is met only with background backup and only up to about 90% load; at 95% load speed is sacrificed. In the brain storage the save layouts cost: one copy 0 ns extra (3.02 ns middle), mirrored halves 0 ns and twice the area, spread over pieces +0.1 ns (+3.3%) and 1.5 times the energy.

**8b. Always learn, update and self improve .** The short path (TwinPath) learning which jobs are common by counting (16 slots, 1,000 job kinds, Zipf (A)): hit rate after 1,000 / 5,000 / 20,000 lookups, against knowing the commonest in advance: worst: 25.2% / 28.3% / 28.6% against 27.9% | mid: 42.4% / 44.5% / 43.6% against 45.2% | best: 67.3% / 73.0% / 73.1% against 71.0%. It reaches the best hit rate within about 5,000 lookups, so learning costs nothing in the end and starts about 3 points low. How an update is checked before it is trusted is not in the words.

**8c. Look for outside interference and cut off so it never corrupts .** Interference events 1e-3 / 1e-5 / 1e-7 per word, 60% / 40% / 20% of them corrupting the word (A); a monitor sees 90% / 99% / 99.9% of them before the word (the tamper monitor or activity signal); detection by the domino chain, mahjong set-completion, grid parity or go-liberty checks (coverages from the saved tests); on detection the link is cut off and the word is resent. Corruption delivered per word (domino check) and speed cost, with no detection, checks alone, and monitor plus checks:

| Case | No detection: corrupt per word | Checks only (domino): corrupt per word / speed cost / words resent | Monitor plus domino: corrupt per word / speed cost |
|---|---:|---|---|
| worst | 6.0e-04 | 7.4e-12 / 0.75% / 0.0600% | 7.4e-13 / 0.78% |
| mid | 4.0e-06 | 4.9e-14 / 1.38% / 0.0004% | 4.9e-16 / 1.38% |
| best | 2.0e-08 | 2.5e-16 / 3.44% / 0.0000% | 2.5e-19 / 3.44% |

Plain reading: with a check and a cutoff, corruption falls by about 7 to 8 orders of magnitude (6e-4 to 7e-12 per word in the worst case), never to exactly zero, because a check catches everything except the damage that happens to look valid (its coverage is 99.99999988% for the domino chain). The speed cost is dominated by the check time (0.7% worst, 1.4% middle, 3.4% best of a word time, because words are shorter in the better cases), not by the resending. A monitor ahead of the check cuts what slips through by another factor of 10 to 1,000. The 'never corrupts' is met to about one word in 1e11 in the worst case, not literally never.

**8d. Self diagnostic and fixes .** Periodic self test with the domino, mahjong, grid-parity or go-liberty checks; a fault found is fixed with the spare lanes (5% or 10% of 2,048 lanes; lane failure 4% / 1% / 0.1% (A); self-test takes 2% / 0.5% / 0.1% of the time (A)); what cannot be fixed is cut off , not delivered. Domino check with 5% spares:

| Case | Fault detected | Fixed by a spare | Left cut off | Corrupt delivered per fault | Speed cost |
|---|---:|---:|---:|---:|---:|
| worst | 99.999999% | 98.7865% | 1.2135% | 1.2e-08 | 2.69% |
| mid | 99.999999% | 100.0000% | 0.0000% | 1.2e-08 | 1.87% |
| best | 99.999999% | 100.0000% | 0.0000% | 1.2e-08 | 3.54% |

Plain reading: detection is at least 99.9999971% for every check named (coverage 99.9999971% to 99.999999999% depending on the check); fixing by spares works 98.8% of the time in the worst case and 100% in the middle and best cases; the rest is cut off, so it costs capacity, not correctness. The speed cost is about 2% to 4%, mostly the self test. With 10% spares the worst case fixes about 100%. The words do not say what a fix is beyond 'fixes'; spares and loop reroute are the earlier ideas used here.

**8e. Status against the words.**

| Stub | Rule of the | Status | Cited words | Still the |
|---|---|---|---|---|
| 7 OS-C jobs to the brain | reason, weigh, priority order, brain delegation | PARTLY | ; "strength of task plus or times duration" | what 'priority' means (light first, heavy first); how strength and duration are weighed; the number of brains |
| 9 OS-E what runs where | same, plus save and backup | PARTLY |  | what runs where per tier; the speed limit is met only with background backup below about 90% load |
| 8 OS-D unlock and updates | update, self improve, learn | PARTLY | "Always update and self improve. Always learn." | how an update is trusted; the unlock check |
| 6 OS-B what the coder sees | always polite | PARTLY | "Always be polite." | what the coder is shown; politeness is a tone rule, nothing to test |
| 5 Shielding on the wire | interference look-out and cutoff | PARTLY | "." | which shield pieces; corruption falls to about 1e-11 per word, not zero |
| 17 Tools beyond the front end (diagnostics) | self diagnostic and fixes | PARTLY | "Self diagnostic and fixes" | what the tool shows and what a fix is |

No stub moves to SOLVED; counts stay at 0 solved, 15 partly, 4 open (the open ones are 10, 12, 18, 19).

## 9. Failsafes for everything (2:47 PM) tested against all 19 stubs

The words (verbatim): "" ('thingd' read as 'things'). Built only from the pieces: the latch (deskew), the domino check, retries (the return fire), the interference monitor and cutoff , and self diagnostic with spares . Wrong value = a wrong word delivered as if right. Cut off = detected bad after the retries are used and not delivered (it costs capacity, not correctness). Interference as in 8c. `failsafe_check.py`. Every parameter is (A).

| Failsafe stack | Wrong value per word, worst / middle / best | Cut off per word, worst / middle / best | Speed cost, worst / middle / best |
|---|---|---|---|
| no failsafe (no latch, no check) | 9.4e-01 / 6.2e-01 / 1.5e-02 | 0.0e+00 / 0.0e+00 / 0.0e+00 | 0.00% / 0.00% / 0.00% |
| latch only | 6.0e-04 / 4.0e-06 / 2.0e-08 | 0.0e+00 / 0.0e+00 / 0.0e+00 | 1.09% / 1.09% / 1.09% |
| no latch + check + 2 retries | 3.3e-08 / 1.5e-08 / 1.9e-10 | 8.4e-01 / 2.3e-01 / 3.7e-06 | 268.17% / 124.42% / 5.01% |
| latch + check, cut off on detection (0 retries) | 7.4e-12 / 4.9e-14 / 2.5e-16 | 6.0e-04 / 4.0e-06 / 2.0e-08 | 1.84% / 2.47% / 4.53% |
| latch + check + 1 retries | 7.4e-12 / 4.9e-14 / 2.5e-16 | 3.6e-07 / 1.6e-11 / 4.0e-16 | 1.84% / 2.47% / 4.53% |
| latch + check + 2 retries | 7.4e-12 / 4.9e-14 / 2.5e-16 | 2.2e-10 / 6.4e-17 / 8.0e-24 | 1.84% / 2.47% / 4.53% |
| latch + check + 3 retries | 7.4e-12 / 4.9e-14 / 2.5e-16 | 1.3e-13 / 2.6e-22 / 1.6e-31 | 1.84% / 2.47% / 4.53% |
| latch + check + 2 retries + monitor + self diagnostic with spares | 7.4e-13 / 4.9e-16 / 2.5e-19 | 2.2e-13 / 6.4e-23 / 8.0e-33 | 3.78% / 2.97% / 4.63% |

Plain reading: without the latch and checks the link delivers wrong words 94% / 62% / 1.6% of the time. The latch alone brings that to 6e-4 / 4e-6 / 2e-8 for 1.1% of speed. Adding the check and a cutoff brings it to 7e-12 / 5e-14 / 2e-16 for 1.8% / 2.5% / 4.5%. Retries change nothing about the wrong-value rate (the check's coverage sets it); they only turn cut-off words into delivered correct words (cut off 6e-4 with no retry, 2e-10 with two, 1e-13 with three in the worst case). The check without the latch is not usable (84% of words cut off in the worst case, speed cost 268%). Monitor plus self diagnostic cuts the wrong-value rate ten times more for about 2 points of speed. The 'always correct' is met to about one wrong word in 1e12 in the worst case, one in 1e14 in the middle case and one in 1e16 in the best, never literally zero.

**Against all 19 stubs** (what the failsafe rule adds; status is unchanged unless stated):

| # | Open item | Failsafe test | Status |
|---|---|---|---|
| 1 | Command list | Wrong-value rule applies to every listed command; none is named | PARTLY |
| 2 | What a command becomes | Math and data moves arrive correct (Section 7) with the failsafe stack above; out-of-range results must not be delivered wrong, what they give instead is not the | PARTLY |
| 3 | Same numbers when a vendor changes its list | A changed list is the failsafe case: a mismatch must cut off, not deliver; mismatch detection is the check (coverage 99.9999988%); the update itself is not in the words | PARTLY |
| 4 | Division, overflow, conversion | PARTLY (answer, Section 11; the overflow and non-number parts now answered, three gaps left) | PARTLY (overflow answer OPEN): too big splits into equal parts, by 0 or 1 works, not-a-number uses the codes, too small grows to optimal size (Section 11). Still the: how many equal parts the chip may use, what 'optimal size' is, what a divide by zero gives. |
| 5 | Shielding | Interference look-out and cutoff (Section 8c) is the failsafe; wrong value 7e-12 per word worst case | PARTLY |
| 6 | OS-B what the coder sees | A coder is shown a cut-off or a fix, not a wrong value; wording open | PARTLY |
| 7 | OS-C jobs to the brain | A job that fails is redone on another box (spares, reroute); 3 brains, as in | PARTLY |
| 8 | OS-D unlock | Servers down: a held grant keeps access (100%), a spare server lifts new unlocks to 99.99% / 99.9999% / 99.999999% (Section 1, row 8) | PARTLY |
| 9 | OS-E what runs where | Backup in the background only below about 90% load (Section 8a) | PARTLY |
| 10 | Prices | not applicable | OPEN |
| 11 | Key-mesh family | A failed mesh closes nothing and cuts off; all tying families behave the same | PARTLY |
| 12 | Short-path size | SOLVED-BY-the-IDEAS for the size (3:08 PM, Section 13); timer length still the | OPEN:  removes the size number: every command gets a shadow on the short side (hit rate 90.2% / 91.5% / 96.0% worst / middle / best at 20,000 kinds, 99.5% at 1,000 kinds, against 5.9% / 31.8% / 66.5% for the old fixed 16). Gap: how long a shadow stays (the 'if need be'). |
| 13 | Loop topology of veins | The loop link is the reroute failsafe: veins with 8 branches route 98.6% / 100% / 100% route-only; wiring still the | PARTLY |
| 14 | Tile rules | The domino and mahjong checks are the detectors (coverage 99.9999971% to 99.99999999%) | PARTLY |
| 15 | Relay placeholder and erase | A residue left behind is a wrong-value risk (3.2e-5 bits per word worst case); cut off if the erase is not confirmed; the erase is the hardware | PARTLY |
| 16 | Kits | not applicable | PARTLY |
| 17 | Tool (diagnostics) | Self diagnostic and fixes detect 99.9999988% and fix 98.8% / 100% / 100% with 5% spares (Section 8d) | PARTLY |
| 18 | Pure version | not applicable | OPEN |
| 19 | Platform name | not applicable | OPEN |

Counts unchanged: 0 solved, 15 partly, 4 open (10, 12, 18, 19), plus the overflow answer inside stub 4.

## 10. Item 23 : shadow copies and the delegation layouts, tested

The words (2:37 PM, verbatim): "". `item23_check.py`. Every parameter is (A), mine.

**10a. Shadow copies of both CUDAs, all encrypted, each side holding the other's instructions.** Four versions, each run with the current winner, the latch, check and retries, and compared with the rules (R1a never read others' data; R1b keep only yours, so nothing of theirs is held) and (never cheat, steal or lie). The copy rides the same DMZ link, which doubles the link load (45% / 35% / 20% of the link in use normally (A)).

| Version | Match worst / mid / best | Wrong value per word, worst | Latency ns w / m / b | Energy pJ w / m / b | Other side's bits held at rest per word (worst) | Plaintext window ns (w / m / b) | R1a | R1b | |
|---|---|---:|---|---|---:|---|---|---|---|
| S0: no copies, sealed matching only (the current winner) | 99.9983% / 100% / 100% | 7.4e-12 | 14.9 / 3.02 / 0.93 | 20.3 / 12.2 / 6.2 | 0 | 0.0 / 0.0 / 0.0 | pass | pass | pass |
| S1: each side holds the other's instructions only as ciphertext it cannot open; used inside the sealed zone | 99.9983% / 100% / 100% | 1.7e-21 | 41.2 / 5.95 / 1.21 | 30.2 / 19.6 / 12.4 | 32 | 0.0 / 0.0 / 0.0 | pass | FAIL | depends on consent |
| S2: copies opened only inside the sealed zone to run, then wiped (wipe) | 99.9983% / 100% / 100% | 1.7e-21 | 41.2 / 5.95 / 1.21 | 30.2 / 19.6 / 12.4 | 3.2e-05 | 5.0 / 1.0 / 0.1 | FAIL | FAIL | depends on consent |
| S3: each side keeps the other's instructions in the clear and runs them locally | 99.9983% / 100% / 100% | 1.7e-21 | 41.2 / 5.95 / 1.21 | 30.2 / 19.6 / 12.4 | 32 | whole time / whole time / whole time | FAIL | FAIL | depends on consent |

**Conflicts, plainly.** (1) says "never take others data, only keep yours"; holding a copy of the other side's instructions, even encrypted, is keeping others' data. Version S1 (ciphertext only, nobody can open it) passes the 'never read' half and fails the 'keep only yours' half. S2 (copy opened in the sealed zone, then wiped) fails both in all three cases, because the wipe leaves a plaintext window (5 ns worst, 1 ns middle, 0.1 ns best) and, in the worst and middle cases, a residue (3.2e-5 and 3.2e-11 bits per word). S3 (copies kept in the clear and run locally) fails outright. Only S0, no copies, passes every part of. (2) 'never cheat, steal or lie': whether holding the other side's instructions is stealing depends on whether its owner agrees. Nothing in the words says so; every version with a copy waits on that. (3) The gain from the copies is small: the wrong-value rate falls from 7e-12 to 1.7e-21 per word in the worst case (a second check by comparing the two copies), but the doubled link costs +26 ns in the worst case (14.9 to 41.2), +2.9 ns in the middle case and +0.28 ns in the best, and 50% to 100% more energy. The 'so things can still run' is met by S0 as well: the winner already runs with nothing kept.

**10b. Delegation layouts, direction, idle units and high-priority jobs.** 3 big brains (each 4 times a unit) and 24 smaller units; high-priority jobs (10% of jobs, (A)) always stay with the brains; the heaviest 20% go to the brains when they are not backed up; load 95% / 80% / 50% of capacity; 6,000 jobs, 3 seeds averaged. Layouts: pooled (the 3-brain model already run, every unit reachable from every brain); boxes (3 disjoint boxes, 8 units and one brain each); Venn (3 overlapping circles: 12 single-circle units, 9 in the pair overlaps, 3 in the triple overlap); sphere (an inner core of 6 units reached by all three brains, outer shells of 6 units each reached through the core, one extra link). Directions: down (a brain pushes to the unit with the shortest queue), pull (idle units take from the brains, the 'filter back when idle'), up (small units send jobs up to the brains when they are backed up, or heavy). Times are mean job times in time units; exposure is the share of jobs run on a server that more than one brain can reach; energy is work plus hop cost per job (relative).

| Layout | Direction | Mean job time w / m / b | High-priority time w / m / b | Utilization w / m / b | Match worst | Exposure | Energy per job |
|---|---|---|---|---|---|---:|---:|
| pool (the model already run) | down | 8.9 / 6.2 / 4.8 | 9.3 / 4.3 / 1.8 | 93% / 79% / 50% | 99.9983% | 100% | 5.66 |
| pool (the model already run) | pull | 6.5 / 4.8 / 4.8 | 3.0 / 1.7 / 1.5 | 94% / 79% / 50% | 99.9983% | 100% | 5.66 |
| pool (the model already run) | up | 14.6 / 8.7 / 5.6 | 16.4 / 6.5 / 1.8 | 92% / 79% / 50% | 99.9989% | 100% | 5.55 |
| boxes (3 disjoint, one brain each) | down | 11.1 / 6.9 / 5.1 | 8.4 / 6.1 / 2.9 | 92% / 79% / 50% | 99.9983% | 0% | 5.66 |
| boxes (3 disjoint, one brain each) | pull | 10.4 / 5.9 / 4.9 | 5.8 / 2.7 / 1.9 | 92% / 79% / 50% | 99.9983% | 0% | 5.66 |
| boxes (3 disjoint, one brain each) | up | 17.0 / 9.3 / 6.0 | 22.8 / 7.8 / 3.0 | 90% / 79% / 50% | 99.9989% | 0% | 5.55 |
| Venn (3 overlapping circles) | down | 8.9 / 6.4 / 5.0 | 8.9 / 4.7 / 2.2 | 94% / 79% / 50% | 99.9983% | 38% | 5.66 |
| Venn (3 overlapping circles) | pull | 7.2 / 5.1 / 4.8 | 3.6 / 2.1 / 1.7 | 94% / 79% / 50% | 99.9983% | 38% | 5.66 |
| Venn (3 overlapping circles) | up | 20.9 / 9.9 / 6.0 | 31.6 / 8.7 / 2.2 | 89% / 79% / 50% | 99.9988% | 35% | 5.55 |
| sphere (inner core reached by all, outer shells by one brain through the core) | down | 9.0 / 6.2 / 4.9 | 9.3 / 4.3 / 1.8 | 93% / 79% / 50% | 99.9978% | 18% | 5.75 |
| sphere (inner core reached by all, outer shells by one brain through the core) | pull | 6.6 / 4.9 / 4.8 | 3.0 / 1.7 / 1.5 | 94% / 79% / 50% | 99.9978% | 19% | 5.75 |
| sphere (inner core reached by all, outer shells by one brain through the core) | up | 14.6 / 8.7 / 5.6 | 16.4 / 6.5 / 1.8 | 92% / 79% / 50% | 99.9987% | 17% | 5.58 |

Plain reading: letting idle units pull (the 'filter back when idle') is the fastest direction in every layout and every case (worst 6.5 against 8.9 for pushing down and 14.6 for sending up, pooled), and it keeps high-priority jobs at the brains quickest (3.0 against 9.4 and 16.4). Sending small units' jobs up to the brains is the slowest everywhere and overloads the brains. By layout, pooled is fastest but every job can be seen by every brain (exposure 100%); boxes have no shared servers (exposure 0%), which is what asks, but cost 60% more mean time in the worst case (10.4 against 6.5), 23% in the middle case and 3% in the best; Venn costs 11%, 5% and 1% in time and leaves 38% to 43% of jobs on shared units; the sphere is as fast as pooled (its core is reachable by all) with 18% to 21% exposure, but the extra link in its outer shells lowers the worst-case match from 99.9983% to 99.9978%. Utilization is the same across layouts (93% worst, 79% middle, 50% best) except for boxes (92%) and sending up (89% to 92%). Energy differs by under 2% (the sphere's extra hop). The priority rule works as the owner says: high-priority jobs stay with the brains and finish in about half the mean time or less under pull.

**10c. Does it change the winner or close a stub?** The link winner (full DMZ, nothing kept) is unchanged: the shadow-copy versions that keep the other side's instructions cost speed and break or strain the. For the scheduler, no layout wins every column: pooled with pull is fastest, boxes are the only layout with no shared server, the sphere is as fast as pooled with partial exposure; which to take depends on whether the 'never take others' data' also covers units seeing other brains' jobs, which the words do not say. **No stub is closed.** Stub 7 (jobs to the brain) and stub 9 (what runs where) stay PARTLY, with more of the flow now stated (3 brains, sphere or Venn or boxes, smaller units filter back when idle, high priority at central and side brains) and tested; still the: the layout (the owner offered four), plus or times, and how strength and duration are known. Stub 12 (short-path size) is not touched by item 23. Stubs 1 to 4: shadow copies would give each side the other's instruction list (stub 1, stub 3 vendor-list updates), but that is exactly what forbids keeping, so they stay PARTLY with the conflict recorded; stubs 2 and 4 are not touched.


## 11. The answer to overflow and exceptions (3:00 PM) tested

 (verbatim): . Run in `work-allinv-2026-11-18/overflow_check.py` (20,000 random values per case, exponent ranges and part limits are my stand-ins (A)).

**11a. Too big: split into equal parts.**

| | worst | middle | best |
|---|---|---|---|
| Median number of equal parts needed | 521,626 | 5 | 2 |
| Every part fits the format | 100.0% | 100.0% | 100.0% |
| Integer value splits into exactly equal parts (rest is the remainder the owner keeps whole under) | 0.0% | 24.2% | 50.1% |
| Remainder fits the format | 100.0% | 100.0% | 100.0% |
| Difference (the whole difference) fits one double | 100.0% | 100.0% | 100.0% |

Reading: splitting always fits, so nothing is lost; the cost is the number of parts (about 2 in the best case, 5 in the middle, over half a million in the worst case, where the model's values are far beyond the format). Equal parts are exact only when the count divides the value (0% / 24% / 50%); the rest is the whole difference the owner already keeps , so nothing is rounded away. The words give no limit on how many parts the chip may use.

**11b. Operations by 0 or 1, and not a number.**
- x+0, x-0, x*1, x/1, x*0, 0/x, x-x: exact in 100% of 20,000 tries, all three cases. x/0, 0/0 and inf*0 have no number answer, so they fall under the next sentence (not a number).
- Not a number: eight cases to name (quiet NaN, signalling NaN, +infinity, -infinity, divide by zero, too big, too small, invalid). Codes already tested at 20,000-name scale: primes, odds and evens, 1s/0s, alphabet, Roman numerals and Braille cover it (worst-case 15 to 36 slots, error 2.9e-08 to 7.0e-08); tally lines and dots do not cover 20,000 names at the slot cap (naming 8 cases is far fewer; not measured separately).
- Carriers (8 labels): colour / frequency (colours) 95.2% / 99.0% / 99.9%; sound / vibration 95.9% / 99.0% / 99.9%; flashes (time slots) 94.8% / 98.8% / 99.9%; bounce / echo bins 94.8% / 98.8% / 99.9%; 1s and 0s code 96.0% / 99.0% / 99.9%; magnetic tag 0.0% / 98.7% / 99.9%; helix turns 94.8% / 98.8% / 99.9% (worst / middle / best; the magnetic tag is 0% in the worst case because its worst-case time is too long, the bounce bins cannot hold 8 labels in the worst case).
- Checked all, as requested: every code and carrier that covers the case works; the shortest are 1s/0s and odds/evens (15 slots). noted 'use one of my ideas'; which one is the choice, the test shows seven families that do not fail.

**11c. Too small: increase to optimal size.**

| | worst | middle | best |
|---|---|---|---|
| Vendor format flushes to zero | 25.5% | 13.8% | 0.0% |
| Vendor mean relative error | 2.6e-01 | 1.4e-01 | 2.3e-03 |
| The scaled-up value, max relative error | 1.1e-16 | 1.1e-16 | 1.1e-16 |
| Scaled value rebuilt in vendor format equals vendor's answer | 99.94% | 99.77% | 99.58% |
| Largest scale shift needed (bits) | 1,500 | 1,100 | 1,074 |

Reading: growing a tiny value before it is lost removes the flush to zero (the error stays at double rounding, 1.1e-16). Re-rounding to the vendor's format matches the vendor's own answer in 99.58% to 99.94% of cases; the rest is double rounding and is covered by the whole difference . 'Optimal size' is not defined in the words; the test used a power-of-two shift.

**11d. Status.** Stub 4 stays PARTLY: too big (split), by 0 or 1, not a number (the codes) and too small (grow) are all answered by the words and pass; three things are still the and are a hint-free question with a picture (`open-04-overflow-exceptions.png`): how many equal parts the chip may use before it stops, what size 'optimal' is, and what a divide by zero gives (read here as 'not a number', which is my reading of the two sentences, not the statement).

## 12. Item 23 rerun with encrypted-on-entry layouts and shadows (3:04 PM)

 (verbatim): "?" Option A: kept, shadows sealed and never opened. Option B: 'only keep yours' dropped, everything hidden and encrypted, shadows opened only inside the sealed unit. Run in `item23_rerun.py` (encryption on entry adds job time 0.04 / 0.02 / 0.01 per hop, B adds the same again to open; (A) stand-ins).

| | Option A (sealed, never opened) worst / mid / best | Option B (rule dropped, opened only in the sealed unit) worst / mid / best |
|---|---|---|
| Match | 99.9983% / 100.0000% / 100.0000% | 99.9983% / 100.0000% / 100.0000% |
| Link latency (ns) | 41.20 / 5.95 / 1.21 | 41.20 / 5.95 / 1.21 |
| Wrong-word rate | 1.7e-21 / 1.1e-23 / 5.7e-26 | 1.7e-21 / 1.1e-23 / 5.7e-26 |
| Plaintext window inside the sealed unit (ns) | 0.0 / 0.0 / 0.0 | 5.0 / 1.0 / 0.1 |
| Plaintext seen by the other side | 0.0 / 0.0 / 0.0 | 0.0 / 0.0 / 0.0 |
| Forgery work, recommended mesh (bits) | 390 / 390 / 390 | 390 / 390 / 390 |
| Availability when the other side is down | 99.00% / 99.90% / 99.99% | 100.00% / 100.00% / 100.00% |

Best layout under encryption on entry (job mean time, pull): worst: sphere 6.62 (A), sphere 6.66 (B); mid: sphere 4.93 (A), sphere 4.95 (B); best: boxes 4.91 (A), boxes 4.92 (B). Without encryption, boxes were the only no-sharing layout but 57% slower in the worst case (10.40 against 6.52); encrypted on entry, pooled and sphere keep their speed and nothing readable is shared. Pooled is fastest by under 1%; the sphere holds ciphertext on 19% to 21% of shared units against 100% for pooled, so the sphere is the pick if ciphertext at rest counts.

**Which option is best:** Option A. Same match, latency and wrong-word rate; no plaintext window at all; and no rule of the is broken at read level. B is better only on availability (it keeps running from the shadow when the other side is down: 100% against 99% / 99.9% / 99.99%) and costs a plaintext window inside the sealed unit (5 / 1 / 0.1 ns). One conflict stays plain: under the literal reading of 'only keep yours', holding the other side's sealed copy still counts as keeping it; it passes only if the rule means readable data. That reading is the to confirm (hint-free: does 'only keep yours' include a sealed copy nobody can open?). (never cheat steal or lie) depends on both sides agreeing to the copies. **The winner (full DMZ link) does not change;** the layout choice changes from boxes (needed before) to the sphere or pooled with pull. No stub is closed; stub 7 moves forward (layout settled by the words 'best possible'; plus-or-times still open).

## 13. The answer to the short-path size (3:08 PM) tested

 (verbatim): "." The link is modelled as a sealed, encrypted, key-locked internal link only the side can use (an open backdoor is run only as a control, because it breaks and). Run in `twin_shadow.py`: 200,000 lookups, Zipf popularity over 1,000 and 20,000 commands, drift of popularity per case; lookup time short 0.3, long 1.0, link move 0.2 plus 0.05 for the sealed link (all (A)).

| 20,000 commands | worst hit / time / peak memory | middle | best |
|---|---|---|---|
| static top-16 (old TwinPath, stand-in size) | 5.9% / 0.96 / 0 kbit, tap 0.0e+00 | 31.8% / 0.78 / 0 kbit, tap 0.0e+00 | 66.5% / 0.53 / 0 kbit, tap 0.0e+00 |
| static top-256 | 16.9% / 0.88 / 0 kbit, tap 0.0e+00 | 51.1% / 0.64 / 0 kbit, tap 0.0e+00 | 87.9% / 0.38 / 0 kbit, tap 0.0e+00 |
| infinite shadows, no timers | 90.2% / 0.39 / 1,257 kbit, tap 7.8e-06 | 91.5% / 0.38 / 1,083 kbit, tap 7.8e-06 | 96.0% / 0.34 / 517 kbit, tap 7.8e-06 |
| infinite shadows, expire after 1,000 lookups | 31.2% / 0.95 / 118 kbit, tap 7.8e-06 | 54.5% / 0.73 / 82 kbit, tap 7.8e-06 | 82.3% / 0.47 / 36 kbit, tap 7.8e-06 |
| infinite shadows, expire after 10,000 lookups | 61.8% / 0.66 / 453 kbit, tap 7.8e-06 | 75.6% / 0.53 / 296 kbit, tap 7.8e-06 | 91.2% / 0.38 / 111 kbit, tap 7.8e-06 |
| infinite, return-after-timer 10 lookups (no expiry) | 80.9% / 0.46 / 1,476 kbit, tap 7.8e-06 | 85.3% / 0.42 / 998 kbit, tap 7.8e-06 | 94.1% / 0.35 / 309 kbit, tap 7.8e-06 |
| infinite, return-after-timer 100 + expire 10,000 | 53.4% / 0.68 / 291 kbit, tap 7.8e-06 | 70.8% / 0.54 / 187 kbit, tap 7.8e-06 | 89.8% / 0.38 / 66 kbit, tap 7.8e-06 |
| capped 1,024 shadows, expire 10,000 (control) | 34.7% / 0.92 / 82 kbit, tap 7.8e-06 | 61.8% / 0.66 / 82 kbit, tap 7.8e-06 | 90.4% / 0.39 / 82 kbit, tap 7.8e-06 |
| infinite shadows, no timers, OPEN backdoor link (control, breaks /) | 90.2% / 0.39 / 1,256 kbit, tap 1.0e+00 | 91.5% / 0.38 / 1,089 kbit, tap 1.0e+00 | 96.0% / 0.34 / 517 kbit, tap 1.0e+00 |

With 1,000 commands the unbounded shadows hit 99.5% / 99.5% / 99.5% at 64 kbit peak.

Reading: unbounded shadows win on speed and hit rate in every case (lookup time 0.39 / 0.38 / 0.34 against 0.96 / 0.78 / 0.54 for the fixed 16 of the old TwinPath); the only misses are the first use of each command and the drift. They cost memory (about 1.26 / 1.08 / 0.52 Mbit peak at 20,000 commands: 64 bits an entry is my stand-in) and the sealed link adds 0.25 per first use. Timers only save memory and cost hits (expire after 10,000 lookups: memory down 64% (worst) and 73% (middle), hit rate down by 28 and 16 points); a timer is worth having only if memory is short. 'Instant' is read as short-path speed (0.3 of the long path), not zero. The linking channel keeps exposure at the tap share of 7.8e-6 per move when sealed; the open backdoor control reads 100% and is not allowed under the rules.

**Status: SOLVED-BY-the-IDEAS for the size** (the answer is 'all of them', no number needed). Still the, only if memory is short: the timer length and whether the long side's items come over after a delay (my reading of 'return to the short side'). Hint-free question and picture: `open-12b-shadow-timer.png`. The winner does not change; the TwinPath default of 16 in `swstack/translator/routing.py` is replaced by the shadow table.

## 14. Everything settled applied across the software stack 

 (verbatim): "Apply all this to everything software please". (verbatim): "And all combos". Method (`all_applied.py`): every settled answer and rule of today (to) applied together, then crossed: shadow option (A, B) x layout (pooled, boxes, Venn, sphere) x direction (pull, push down, send up) x key mesh (fastest, recommended, most guess work) x short-path policy (fixed 16, infinite, infinite with expiry, capped with expiry) x link (sealed, open backdoor) x case (worst, middle, best) = 1,152 setups (384 per case).

- 1152 setups run; 576 pass every rule (read-level,  practical perfect-run bar of under 1e-9 wrong words); all 576 of the 576 sealed-link setups pass, **0 of 576 open-backdoor setups pass**. These rule checks are conditions that hold by construction for every sealed setup (and fail for every open link), so they filter rather than rank; the ranking below is the informative part.
- Wrong-word rate with the full stack (latch, check, retries, monitor, self diagnostic, shadow compare): 1.7e-21 / 1.1e-23 / 5.7e-26 per word; failsafe stack alone 7.4e-13 / 4.9e-16 / 2.5e-19; speed cost of the failsafe stack 3.8% / 3.0% / 4.6%.

**Best setup (all rules, worst-case first, forgery work of at least 300 bits):** Option A (sealed shadows never opened), pooled or sphere layout with idle units pulling from the 3 brains, jobs encrypted on entry, recommended key mesh (3 keys, any 2, parallel), unbounded short-path shadows over a sealed key-locked link, the full-DMZ translator (veins8, HoldGate, TwinPath as shadows,  arithmetic, latch-deskew), the failsafe stack, the interference cutoff and self-diagnosis.

| | worst | middle | best |
|---|---|---|---|
| Match | 99.9983% | 100.0000% | 100.0000% |
| Link latency (ns) | 45.32 | 7.04 | 1.43 |
| Short-path lookup time (long path = 1) | 0.39 | 0.38 | 0.34 |
| Short-path hit rate | 90.2% | 91.5% | 96.0% |
| Shadow memory (kbit peak) | 1,257 | 1,083 | 517 |
| Job mean time | 6.56 | 4.86 | 4.77 |
| High-priority job time | 3.06 | 1.76 | 1.53 |
| Forgery work (bits) | 390 | 390 | 390 |
| Availability if the other side is down | 99.00% | 99.90% | 99.99% |

Link latency is higher than the old 14.9 / 3.0 / 0.93 ns winner because the shadows ride the link (41 / 6 / 1.2 ns) and the recommended mesh costs more than the fastest (45 vs 41 ns worst case); the fastest mesh is 72 bits of forgery work against 390 for the recommended mesh and 1,290 for the most-guess-work mesh (67.8 ns worst). The trade is the; the table lets the owner pick any.

### 14a. Every stub with all answers applied

| # | Stub | Status now | What settles it (the words) | Still the |
|---|---|---|---|---|
| 1 | Command list and IDs | PARTLY | class answer; numbering by primes or odds and evens | Which commands exist (the chip's list) |
| 2 | What a command becomes | PARTLY | load/store to memory plus sealed cloud, then arithmetic or code (Section 16); 'their instruction will turn into my answers'; overflow answer; | Commands that are not load, store, arithmetic or conversion (compare, jump, wait); whose cloud; which code when. Compare: vendor and the exact answer differ in 33% of compares |
| 3 | Vendor list changes | PARTLY | / sealed shadows carry the other side's list encrypted; failsafe cutoff on mismatch | How an update is trusted |
| 4 | Division, overflow, conversion | PARTLY | (Section 11) | Number of parts allowed; 'optimal size'; divide by zero answer |
| 5 | Shielding | PARTLY | cutoff, everything encrypted; tap 7.8e-6 | Which shield pieces on the real wire |
| 6 | OS-B what the coder sees | PARTLY | filtering and locked rooms; polite; shown a cutoff or fix | What the coder sees |
| 7 | OS-C jobs to the brain | PARTLY | 3 brains; best layout (pooled or sphere, pull, encrypted on entry); priority | Plus or times; how strength and duration are known |
| 8 | OS-D unlock | PARTLY | unlock from main servers; update and learn | The unlock check; update trust |
| 9 | OS-E what runs where | PARTLY | hybrids carry all CUDA and pure; backup under 90% load | What runs where per tier |
| 10 | Prices | STILL OPEN | none | Everything (stays the) |
| 11 | Key-mesh family | PARTLY | /; ranked by forgery work and speed | Which family and reading of 3 keys |
| 12 | Short-path size | SOLVED-BY-the-IDEAS (size) |  | Timer length, only if memory is short |
| 13 | Veins loop topology | PARTLY | | Exact wiring |
| 14 | Domino and mahjong tile rules | PARTLY | | Exact tile rules |
| 15 | Relay placeholder and erase | PARTLY | (not used in the best setup: fails in the worst case) | Placeholder pattern, real erase |
| 16 | Test kits | PARTLY | 10:30 AM answers | Which suite in which kit |
| 17 | Tool beyond front end | PARTLY | self diagnostic and fixes (detect 99.9999988%, fix 98.8% / 100% / 100%) | What the tool shows |
| 18 | Pure version | PARTLY (was open) | layer priority 5 6 4 1 2 3 (Section 15); layers as filters (Section 17) | What is in each layer; whether the lowest layer may jump the queue; extra layers |
| 19 | Platform name | STILL OPEN | none | The name |

Counts: **1 solved (12), 16 partly, 2 open (10, 19)**; it was 0 solved, 15 partly, 4 open before today's answers.

**Update 18 Nov:** item-level counts are unchanged (1 solved, 16 partly, 2 open), because item 4 still has open pieces. Inside item 4: the split-limit card (card 1) is closed on the reading literal LCD (LCM) with the padding as vendor-side rounding, the pad extent staying marked TODO(project); the optimal-size card (card 2) is CLOSED (grow to the slot/format bit width, confirmed). Item 4 now has these open pieces: the divide-by-zero pick (the baseline is 0, other values tested as comparisons), what compare returns on non-numbers, the code naming a non-number, the pad extent, and `convert_format`.

**Update 18 Nov:** card 3 (divide by zero = the non-number code) is CLOSED. Card 4 (compare on non-numbers) is closed on the reading round-and-return / pass on as the code / pass on to apps, picked per operand kind (flagged reading; the 'unordered' result is a fourth compare outcome). Card 6 is a hybrid of fixed and tailored layer-check orders; what each layer checks stays open. Item-level counts unchanged (1 solved, 16 partly, 2 open): item 4's remaining open pieces are the pad extent and `convert_format` only.

**Update 18 Nov:** card 1 is fully CLOSED: the pad goes only to the next whole slot, spread over the parts for short values and on one side for huge values (flagged reading, hybrid by case). The pad-extent question is no longer open. Item-level counts stay 1 solved, 16 partly, 2 open; item 4 now has `convert_format` as its remaining open piece. (adaptive main-brain count: built, tested; 3 stays the default, see brief 8F.)

**Update 18 Nov:** the timer-length open item (shadow expiry, temp-cloud timer, temp-shadow-brain life) is CLOSED: the timers are decided at run time by the main brain or all 3 brains (hybrid per case, `swstack/timers.py`). Item-level counts stay 1 solved, 16 partly, 2 open; item 12 (short-path size) no longer has an open timer piece.

### 14b. CUDA coverage table, updated

| CUDA-equivalent layer | Covered by the design? | What changed today | Still open |
|---|---|---|---|
| Language and programming interface | Open | polite and helpful rules  are tone only | The language, calls and model of the pure version (stubs 6, 18) |
| Compiler and translator | Partly, now the best-covered | command classes , overflow and not-a-number answer , short-path shadows , encrypted shadows ; match 99.9983% worst, 100% middle and best | The command list and what each command becomes (stubs 1, 2); vendor list update trust (3) |
| Runtime and scheduler | Partly | priority sort, backup under 2% below 90% load, 3 brains, best layout (sphere or pooled, pull, encrypted on entry), idle reroute , learning, self-update  | Plus or times; what runs where per tier (7, 9) |
| Libraries | Open | nothing | Contents of kits and libraries (16) |
| Driver and hardware interface | Partly | not touched | The interface to the chips (2, 18) |
| Tools and debugger | Partly (was Open) | self diagnostic and fixes with the domino and mahjong checks: detect 99.9999988%, fix 98.8% / 100% / 100%  | What the tool shows to a coder (17) |
| Security and access | Partly, the strongest layer |, sealed shadows, interference cutoff, sealed link, key meshes to 1,290 bits | Real wire shielding, unlock check (5, 8) |

Tally: 0 layers fully covered, 5 partly (compiler/translator, runtime/scheduler, driver, tools/debugger, security), 2 open (language/API, libraries). Whether this is a new CUDA: the translator, security and runtime layers now have a tested design from the words; the language, libraries and the chip interface (the parts a programmer touches) are not set out, so it is not yet a complete CUDA alternative.

## 15. The layer priority for the pure version (3:15 PM)

 (verbatim): . The numbers are the parent's example of the public CUDA stack: 1 apps, 2 libraries, 3 language, 4 compiler, 5 runtime/driver, 6 hardware floor. So the order, most important first: **runtime/driver, hardware floor, compiler, apps, libraries, language**, with extra layers allowed if beneficial (a quick-dump layer is the example). Run in `layers_check.py`: 60,000 jobs per case over 8 units, job mix and times are stand-ins (A) (apps 35%, libraries 15%, language 5%, compiler 20%, runtime/driver 15%, hardware floor 10%); load 85% / 80% / 50% worst / middle / best; a state save every 30 / 40 / 80 jobs costing 4.0 / 2.0 / 0.5 time units inline; the quick-dump layer takes saves at 4x / 8x / 10x speed into a buffer of 3 / 6 / 12 that drains on its own lane (stand-in). Same job stream for every policy.

Mean wait (time units) by layer, worst / middle / best:

| Policy | Layer: runtime/driver | hardware floor | compiler | apps | libraries | language (max wait) | all jobs | save stall |
|---|---|---|---|---|---|---|---|---|
| the order 5 6 4 1 2 3, no dump layer | 0.14 / 0.08 / 0.01 | 0.18 / 0.11 / 0.01 | 0.26 / 0.14 / 0.01 | 0.93 / 0.40 / 0.02 | 8.90 / 1.56 / 0.02 | 38.17 / 2.89 / 0.03 (267 / 55 / 3) | 3.68 / 0.57 / 0.01 | 11.9% / 4.8% / 0.6% |
| the order 5 6 4 1 2 3, with quick-dump | 0.09 / 0.07 / 0.01 | 0.12 / 0.09 / 0.01 | 0.16 / 0.12 / 0.01 | 0.46 / 0.30 / 0.02 | 2.05 / 1.01 / 0.02 | 4.08 / 1.77 / 0.03 (60 / 47 / 3) | 0.73 / 0.38 / 0.01 | 0.0% / 0.0% / 0.0% |
| first come first served, no dump layer | 2.75 / 0.51 / 0.01 | 2.82 / 0.52 / 0.01 | 2.74 / 0.53 / 0.01 | 2.77 / 0.52 / 0.02 | 2.79 / 0.50 / 0.01 | 2.70 / 0.47 / 0.02 (12 / 6 / 1) | 2.76 / 0.51 / 0.01 | 11.9% / 4.8% / 0.6% |
| first come first served, with quick-dump | 0.64 / 0.35 / 0.01 | 0.65 / 0.37 / 0.01 | 0.63 / 0.36 / 0.01 | 0.65 / 0.36 / 0.01 | 0.66 / 0.35 / 0.01 | 0.63 / 0.33 / 0.01 (7 / 5 / 1) | 0.65 / 0.36 / 0.01 | 0.0% / 0.0% / 0.0% |
| top-down as shown 1 2 3 4 5 6, no dump layer | 7.29 / 1.54 / 0.02 | 32.50 / 3.04 / 0.03 | 1.47 / 0.59 / 0.02 | 0.21 / 0.12 / 0.01 | 0.51 / 0.23 / 0.01 | 0.73 / 0.30 / 0.01 (17 / 12 / 2) | 4.78 / 0.75 / 0.02 | 11.9% / 4.8% / 0.6% |
| top-down as shown 1 2 3 4 5 6, with quick-dump | 1.94 / 1.05 / 0.02 | 4.13 / 1.96 / 0.03 | 0.70 / 0.43 / 0.02 | 0.13 / 0.10 / 0.01 | 0.29 / 0.18 / 0.01 | 0.42 / 0.23 / 0.01 (14 / 11 / 2) | 0.95 / 0.51 / 0.02 | 0.0% / 0.0% / 0.0% |
| reverse (3 2 1 4 6 5), no dump layer | 20.30 / 2.35 / 0.03 | 4.51 / 1.38 / 0.02 | 1.40 / 0.56 / 0.02 | 0.36 / 0.18 / 0.01 | 0.17 / 0.09 / 0.01 | 0.13 / 0.08 / 0.01 (1 / 1 / 1) | 3.95 / 0.69 / 0.02 | 11.9% / 4.8% / 0.6% |
| reverse (3 2 1 4 6 5), with quick-dump | 3.13 / 1.47 / 0.03 | 1.49 / 0.96 / 0.02 | 0.66 / 0.41 / 0.02 | 0.22 / 0.14 / 0.01 | 0.11 / 0.08 / 0.01 | 0.09 / 0.06 / 0.01 (1 / 1 / 1) | 0.85 / 0.47 / 0.02 | 0.0% / 0.0% / 0.0% |
| bottom-up 6 5 4 3 2 1, no dump layer | 0.17 / 0.09 / 0.01 | 0.14 / 0.08 / 0.01 | 0.26 / 0.14 / 0.01 | 5.45 / 0.93 / 0.02 | 0.52 / 0.24 / 0.01 | 0.38 / 0.18 / 0.01 (5 / 3 / 1) | 2.10 / 0.42 / 0.01 | 11.9% / 4.8% / 0.6% |
| bottom-up 6 5 4 3 2 1, with quick-dump | 0.11 / 0.08 / 0.01 | 0.09 / 0.07 / 0.01 | 0.16 / 0.11 / 0.01 | 1.15 / 0.63 / 0.02 | 0.29 / 0.18 / 0.01 | 0.21 / 0.14 / 0.01 (3 / 3 / 1) | 0.51 / 0.29 / 0.01 | 0.0% / 0.0% / 0.0% |

Reading: the order does what requested for the top layers: in the worst case runtime/driver waits 0.14 and the hardware floor 0.18, against about 2.7 for first come first served (about 95% less). The price is paid by the bottom: language waits 38.2 on average and 267 at most in the worst case (2.9 / 55 in the middle case; no effect in the best case where the load is low), and the mean wait over all jobs rises from 2.76 to 3.68 (+33%) because the longer apps jobs go before the short language jobs. Bottom-up 6 5 4 3 2 1 gives the same protection to the top two layers with a lower all-job wait (2.10); it differs from the only by putting language and libraries above apps, which is an optional alternative (not a recommendation).

**Quick-dump layer (the 'if beneficial'):** yes in the worst and middle cases: save stalls fall from 11.9% / 4.8% / 0.6% of unit time to 0.0% / 0.0% / 0.0%, the all-job wait falls from 3.68 / 0.57 / 0.01 to 0.73 / 0.38 / 0.01, and the language layer's worst wait falls from 267 to 60 (worst case). In the best case it changes nothing (saves are rare and cheap). It matches . Stand-in lane size and speed are mine (A); how the dump layer is built is the.

**Status of stub 18 (the pure version): PARTLY (was STILL OPEN).** The words now give a layer stack with an importance order and openness to extra layers. They do not say what is inside any layer, what the hardware floor is made of (the chips are tested elsewhere but not mapped to this layer), what the extra layers are, or whether the lowest layer may jump the queue after a long wait (the order alone starves it under heavy load). Hint-free an open question: when the language layer has waited a long time, should it ever go ahead of the layers above it? Another: besides the six layers, what else is in the stack? The CUDA coverage table (14b) is unchanged in counts; the six layers map onto it as runtime/driver and hardware floor to 'driver and hardware interface', compiler to 'compiler and translator', apps and libraries and language to the three open top layers.

## 16. The answer to what a command becomes: load/store with a cloud server, then arithmetic or codes (3:19 PM)

 (verbatim): . Run in `mem_check.py` with the real code in `10-software-code/swstack` (4,000 words or pairs per test; flip rates, access times, loss rates are stand-ins (A)). Readings: 'add 2' = add two numbers; 'multiple numbers' = several small numbers packed in one word as prime powers (my reading); the cloud copy is encrypted on the sealed key-locked link and holds only the owner's own data.

| Part | worst | middle | best |
|---|---|---|---|
| Word (4 bytes) to binary slots and back, exact after 2 retries (gave up and cut off) | 99.875% (0.125%), 34 slots | 100.000% (0.000%), 32 slots | 100.000% (0.000%), 32 slots |
| Word (4 bytes) to oddeven slots and back, exact after 2 retries (gave up and cut off) | 99.850% (0.150%), 34 slots | 100.000% (0.000%), 32 slots | 100.000% (0.000%), 32 slots |
| Word (4 bytes) to braille slots and back, exact after 2 retries (gave up and cut off) | 99.850% (0.150%), 46 slots | 100.000% (0.000%), 42 slots | 100.000% (0.000%), 42 slots |
| Word (4 bytes) to alphabet slots and back, exact after 2 retries (gave up and cut off) | 99.900% (0.100%), 41 slots | 100.000% (0.000%), 38 slots | 100.000% (0.000%), 38 slots |
| Word (4 bytes) to roman slots and back, exact after 2 retries (gave up and cut off) | 99.550% (0.450%), 64 slots | 100.000% (0.000%), 58 slots | 100.000% (0.000%), 57 slots |
| Word (4 bytes) to prime slots and back, exact after 2 retries (gave up and cut off) | 99.875% (0.125%), 41 slots | 100.000% (0.000%), 38 slots | 100.000% (0.000%), 38 slots |
| 4 small numbers packed as prime powers and unpacked | 100.0% (word up to 116 bits) | same | same |
| add: design rule matches the vendor float32 bit for bit / the exact value rebuilds | 100.0% / 100.0% | same | same |
| subtract: design rule matches the vendor float32 bit for bit / the exact value rebuilds | 100.0% / 100.0% | same | same |
| multiply: design rule matches the vendor float32 bit for bit / the exact value rebuilds | 100.0% / 100.0% | same | same |
| divide: design rule matches the vendor float32 bit for bit / the exact value rebuilds | 100.0% / 100.0% | same | same |
| Sealed cloud link round trip / damaged copy accepted | 100.0% / 0.0% (500 tries) | same | same |

Memory paths, latency (ns) load / store, survival of a stored word, and exposure (share readable by a tapper per cloud move):

| Path | worst | middle | best |
|---|---|---|---|
| local only (the memory) | 20 / 20; survive 0.999900000; exposure 0.0e+00 | 5 / 5; survive 0.999999000; exposure 0.0e+00 | 1 / 1; survive 0.999999990; exposure 0.0e+00 |
| cloud only (direct, sealed) | 50,000,020 / 50,000,020; survive 0.999000000; exposure 7.8e-06 | 10,000,005 / 10,000,005; survive 0.999990000; exposure 7.8e-06 | 1,000,001 / 1,000,001; survive 0.999999900; exposure 7.8e-06 |
| store both (local now, cloud in background), load local, cloud as fallback | 5,020 / 20; survive 0.999999900; exposure 7.8e-06 | 15 / 5; survive 1.000000000; exposure 7.8e-06 | 1 / 1; survive 1.000000000; exposure 7.8e-06 |
| store both (wait for cloud), load cloud (control) | 50,000,020 / 50,000,020; survive 0.999999900; exposure 7.8e-06 | 10,000,005 / 10,000,005; survive 1.000000000; exposure 7.8e-06 | 1,000,001 / 1,000,001; survive 1.000000000; exposure 7.8e-06 |
| cloud direct, open link (control, breaks /) | 50,000,020 / 50,000,020; survive 0.999000000; exposure 1.0e+00 | 10,000,005 / 10,000,005; survive 0.999990000; exposure 1.0e+00 | 1,000,001 / 1,000,001; survive 0.999999900; exposure 1.0e+00 |

Reading: arithmetic after load matches the vendor bit for bit in every tested pair and keeps the exact value, and all of the codes carry a stored word back exactly (the worst-case give-up of 0.1% to 0.45% is a cut-off and resend, not a wrong value: no wrong word seen in 4,000). The cloud is 1 to 2.5 million times slower than local memory (50 ms / 10 ms / 1 ms against 20 / 5 / 1 ns), so a direct cloud round trip on every load is not usable for speed; the best path under the words is 'store to both, load local, cloud as fallback': store time stays local (20 / 5 / 1 ns), the average load is 5,020 / 15 / 1.01 ns (the fallback is used 1e-4 / 1e-6 / 1e-8 of the time) and a word survives with 0.9999999 / 0.99999999999 / 0.999999999999999. Exposure on the sealed link is the tap share 7.8e-6 per move; the cloud server holds only ciphertext it cannot open (tested), so nothing of anyone else's is taken (at read level); an open link would read 100% and fails.

**Status of stub 2: PARTLY (unchanged label, much more answered).** The words now say what load, store, add, subtract, multiply, divide and conversion become; all pass. Not covered: every other command (compare, jump, wait, format conversion, special ones), whose cloud server it is (the, or shared; sharing would bring in), and which code converts when (listed them with 'or'). Hint-free question and picture: `open-02-what-each-becomes.png` (remaining commands only).

## 17. Layers as a filtering device (3:20 PM), under the pure-version stub 18

 (verbatim): " 😀". Each layer checks, sorts or blocks before passing on. Run in `layers_filter.py` (analytic; bad-input mix per case, filter time per layer and the miss correlation between layers are stand-ins (A): bad inputs 2% / 0.5% / 0.05% malformed, 3% / 0.3% / 0.02% corrupted, 0.5% / 0.1% / 0.01% each foreign and forged; filter time 0.01 to 0.05 of one job's service). Tested inputs: sealed-link forged copies accepted 0 of 500 (miss bound 0.6%), code-decode catch of malformed words 90% to 93%, the check coverage 99.9999988%, false-block and retry figures from the failsafe tests.

| Set-up (the order 5 6 4 1 2 3; monitor on; failsafe retries on) | bad input caught worst / middle / best | filter time per input (job = 1.0) | bad reaching service (worst) |
|---|---|---|---|
| wire only (hardware floor); same check in every layer | 96.5667% / 94.8800% / 94.3111% | 0.010 / 0.010 / 0.010 | 2.1e-03 |
| six layers; same check in every layer | 96.5667% / 94.8800% / 94.3111% | 0.171 / 0.178 / 0.180 | 2.1e-03 |
| six layers + quick-dump layer; same check in every layer | 96.5667% / 94.8800% / 94.3111% | 0.190 / 0.198 / 0.200 | 2.1e-03 |
| wire only (hardware floor); a different one of the checks or codes per layer | 96.5667% / 94.8800% / 94.3111% | 0.010 / 0.010 / 0.010 | 2.1e-03 |
| six layers; a different one of the checks or codes per layer | 99.9992% / 99.9988% / 99.9986% | 0.170 / 0.178 / 0.180 | 5.0e-07 |
| six layers + quick-dump layer; a different one of the checks or codes per layer | 99.9998% / 99.9998% / 99.9997% | 0.189 / 0.198 / 0.200 | 9.4e-08 |

Reading: (1) the same check repeated in every layer adds nothing (a word that slips past one slips past all); layers help only when each uses a different one of the checks or codes, and that is where the catch rises from about 94% to 96% (the wire alone) to 99.9986% to 99.9992% with six layers, and 99.9997% to 99.9998% with the quick-dump layer filtering saves (bad saves fall from 3e-2 / 3e-3 / 2e-4 to 3.6e-10 / 3.6e-11 / 2.4e-12 per word). (2) The layers' order barely changes anything: filter time worst case 0.1704 for the order against 0.1717 top-down and 0.1699 bottom-up (under 2% apart); catch is identical. (3) The interference monitor changes no catch rate here (corruption is already caught at 100% by the different checks); it matters at the wire (Section 8c). (4) The price is filter time of about 17% to 18% of a job (throughput about 15% lower), with the retries keeping good words lost at 1.3e-9 / 6.7e-16 / 0 against 3.6e-3 / 2.4e-5 / 1.2e-7 without them. (5) The weakest type is malformed input (99.9975% with six different checks); foreign and forged are 99.99999%.

**Status: stub 18 stays PARTLY.** The idea (layers filter) combines cleanly with the layer order, the quick-dump layer, the interference cutoff and the failsafes and raises the catch a great deal, but only when different layers check different things, and which checks go in which layer is not in the words. Hint-free question: what should each layer look for and block? (I did not assign checks to layers; the model gave every layer a different one of the checks.) The mechanics are in `swstack/layers.py` (`LayerFilter`, `FilterChain`) with no default check.

**Update 18 Nov:** closes the mesh KEY COUNT (1 to 6 keys chosen per case; Commercial 2 / 2 / 1, Military and Private 4 / 3 / 3 with a floor of 3); item 11 stays PARTLY because the tooth family and the reading of 'any 2 of 3' are still the. closes the non-number code (dots wins the worst and middle cases, prime the best, from all 129 single codes and combos); item 4 stays PARTLY with `convert_format` as its only remaining open piece. **Final counts: 1 solved (12), 16 partly, 2 open (10 prices, 19 platform name).** Software tests: 136 pass; full re-tune from an empty cache, last-pass gain 0.0% in every group, rerun identical.

**Update 18 Nov (relayed;, verbatim): 18 of 19 items are now closed at the software level, 0 partly, 1 open (item 10, prices).** The earlier counts above ("partly", "still open") are superseded; the item-by-item closure table with the verbatim words is in `10-software-code/STUBS-AWAITING-project.md`, and the brief (Section 8F) holds each quote. What changed per item:

| Item | Now | The words | Test (modeled, worst / middle / best) |
|---|---|---|---|
| 1, 2, 3 command list, handlers, vendor update | closed |, | classes by use order; unknown instruction passed on as apps; list update moves 0 IDs and keeps answers identical (tests) |
| 4 conversion | closed |, | all kinds rebuild exactly (20,000 fuzz calls, 0 wrong) |
| 5 shield | closed |, | roundtrip exact; single-bit damage stays single-bit; worst-case give-ups per 1,000: 4.2 without shield, 5.7 with a 16-bit indicator (12.0 with 32 bits, rejected); CPU on kit S7 +27% / +21% / +26% |
| 6, 7, 8, 9 coder view, job router, unlock, hybrid split | closed | | wrong key opens nothing; forged, edited, expired, revoked, other-user token refused; server down refused; auto router follows whichever of plus/times ranks real work |
| 11 mesh | closed |, | adaptive 1 to 6 keys; any 2 of 3 default |
| 13, 14, 15 veins, tiles, relay | closed (software) | the veins, domino/mahjong and ideas | silicon forms are hardware |
| 16, 17 kits, tool | closed | the delegation (8C) and the 9:48 AM definitions | kits one step deeper per tier |
| 18 pure version | closed |, (relayed) | every layer runs all six checks: filter work 5.8x / 6.0x / 6.0x of one check per layer; modeled escape of a fault 1% / 0.25% / 0.01% falls to about 0 |
| 19 name | closed | "1 Gleiryn" | software name only (now Syldrun), outside patent text |

** (6:01 PM, verbatim):** "." Persisted learning is built and measured on throwaway stores (not the 4 later runs): vein hops -19.0% / -24.6% (worst, after 1 / 2 runs), -20.5% / -27.3% (middle), -19.9% / -23.5% (best); long-path lookups -35% / -45%, -50% / -66%, -71% / -84%; CPU -1.4% / -2.4%, -3.0% / -9.0%, -10.1% / -11.3%; failed first attempts 11 to 7 in the worst case.
