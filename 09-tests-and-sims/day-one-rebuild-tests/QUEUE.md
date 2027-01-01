# Test queue . project said continue now.
Done: t01-review (13, 22). t03 (102-104) first pass. t02 (1-7) needs review.
Order puts inventions with confirmed filing gaps and the shared energy tech first.
t04 (done): 16 GEM, 34 three-tier interconnect
t05 (partial, flawed, not shared): 21 split cells, 111 hybrid battery and capacitor store, 116 super-battery
t06 (done, rough): 126 fuel and power mixes, 112 interlocking layers, 23 tiny BA seed
t07 (flawed, not shared): 121 oil refinery
t08a (thin, not shared): 14 and 15 HyperIDs, with GEM and interconnect combinations
t05-review (stopped, slow sweep; replaced by t05-review2): redo 111 and fix 021 per t05/PARENT-REVIEW.md
t05-review2 (done, shared): 111 and 021
t05b (done, shared): 116 super-battery
t08a-review (done, shared): deeper HyperID test per t08a/PARENT-REVIEW.md
t07-review (done, shared): redo 121 per t07/PARENT-REVIEW.md
t04-combos (done, shared): owed combinations for 16 and 34
t12 (done, shared): full math, lane and hub system 27-34, 49-53 with all words, prior tests, best combos
all-things-2: add post-Dec 17 knobs, prior tests and best combos index
t08 (done, shared): 39 hex game console, 41 floating console
t09 (done, shared): 128 interactive holo, 40 all-in-one display
t10 (done, shared): 43 probe stack
t11 (done, shared): 87 water reserve, 71 Wellspring
t02-review (done a-c, shared): 1-7 in groups of three
t03-review (a done 102, shared; next 103 then 104): 102-104
Then the rest of the computing family, then TEST-PLAN batches 6-11 and remaining dossiers.
all-things (done, shared): shared map of every invention and its links, plus COMBOS-OWED for t01-t06. Run owed combinations before calling any batch finished.
# Usage 91% Dec 29. Keep at most two runs at once. Fallback routine resume-invention-rebuild-after-usage-reset.
# Usage 93.9% at 1:28 PM. One run at a time. Warned project.
# Paused 2:49 PM Dec 29 at 98.2% usage. Resume with t03-review-b (103 My engine, give it full time), then 104, all-things-2, t02-review-a combined redo, t06 rework, owed combos, rest.
# 3:27 PM Dec 29: project said the results are wrong and left things out, and said goodbye until the owner needs the list of everything. On resume, do not restart tests or send results unprompted; the owner expects to ask for the list.
# Dec 30, 2026, 6:39-: project compared the Hexformer with Tesla's Powercore and asked which is better or worse.
Pending, promised for when work picks back up Thursday, Dec 31: head-to-head test of the complete latest Hexformer (dossiers/120-hexformer.md) against Tesla Powercore.
- Include all of the words, earlier Hexformer tests, later redesigns and fixes, and best combinations, per STANDING-SCOPE.md. Keep the 6-pod and 9-pod versions and Tiers C, M and P distinct.
- Count all costs on both sides and allow either design to lose.
- Previously discussed public Powercore details: announced Nov 17, 2026; 7.4 MW continuous at 34.5 kV; combines transformer, inverter and breaker; converts to 800 V DC for data centers; about 98.9% peak efficiency; operating 2027. Verify before testing. Sources: https://electrek.co/2026/11/17/tesla-powercore-solid-state-transformer-heron-link/ and https://www.pv-magazine-usa.com/2026/11/17/exclusive-tesla-unveils-powercore-medium-voltage-power-electronics-platform-at-re-2026/
- Preserve the existing pause notes above. This entry only records the pending comparison.
# Dec 30, 2026, 4:21-: After discussing validation against real measurements, project said: "Yea something once done then mysteriously forgotten".
Optional promised that when work picks back up Thursday, Dec 31, tests will return to the Nov 16, 2026 rules: start every job from one frozen snapshot of the latest numbers and decisions; each file has one owner; check each step a second way before the next step builds on it; cross-check results before sending; recompute every number by a second method before sending; log the decisions before work uses them.
Where real published measurements exist, record each test's predictions before comparing them with those measurements, then report every match and every miss. Do not tune the recorded predictions after seeing the comparison.
This applies to future tests, including the pending Hexformer versus Tesla Powercore comparison, alongside all of STANDING-SCOPE.md.
Preserve the existing pause and notification notes above. This entry records a requirement for when work resumes and does not restart tests.
# 9:26 PM Dec 30: project said 'You better be working right tomorrow'. Resume at the Dec 31 reset as planned (overrides the 3:27 PM hold). Apply the Nov 16 rule: frozen snapshot, predictions locked before comparing to published measurements, second-way check; all words, prior tests, best combos, post-Dec 17 knobs. Add Hexformer vs Tesla Powercore head-to-head.
# 10:47 PM Dec 30: project asked if the published work is messed up too. Add public-work audit under the checkable-results rule: vbench repo (universal song toolkit, 22 songs, code, guides, near-miss catalog, commit 664ee54) + Zenodo [REDACTED], website text, public X posts. Report what holds and what needs correcting; corrections go public only with the yes.

- (Added , project -) Rocket: run the 113 owed hybrid-feed combinations in t03-review-a/COMBOS-OWED.csv; add restart, chill-down, battery cycle life and lenslet cost; test the full rocket plus Mars/Moon missions (drop pods, landing legs, cargo/payload capacity) against Starship with the materials labeled as unmeasured where they drive the result.
-  Rocket/missions test must be built from every rocket, engine, Mars, Moon, pod, cargo and landing item in ../WORDS-COMPLETE.jsonl and the filed texts, not from one prior test folder. project: "."
- (project) the owner says these were left out or cut short and must be tested whole from all the words: holoscreen (full design incl. static-field screen, charged dust shell, safety field, grounded center rod); AI real vision incl. the MRI-to-video capability described; all-in-one crystal as the whole rack (HBM, GPU cores, CPU, everything); HyperIDs doing the same whole rack; GEM; the making methods and solutions. List any capability claims I made earlier and check each against the files.
- (project -) PRIORITY before Jan 13 Sean consult: per-filing list (all 61, by names the owner knows) of what is in each filed text, what is wrong (parts, drawings, numbers that did not hold) and what is missing vs the words, checked against work/txt/NN.txt. Keep usage lean: do this list before heavy sims.
- (project "I had more words and inventions") FIRST STEP: WORDS-COMPLETE.jsonl stops at and is missing. Append every message onward plus from the transcript (with images/attachments noted), then rescan for any invention or idea not in REGISTER.csv and add it before any test.
- (project  "") LATER BIG SIMS, from t03-review-b/LEFT-OUT.csv: (1) 3D conjugate heat transfer CFD + transient side-load sim of dual-bell switch and tripod split nozzle plume interaction (My engine 103); (2) full 6-DOF supersonic retro-propulsion plume-shock CFD for Mars drop pods (107/110) plus multi-tanker launch cadence cost model. Hardware-only items kept separately: hot-fire coupons of new materials, bench tests of 29 material combos (102), Mach 25 arc-jet seal tests of lampshade skirt and push-and-twist ring, Mars soil auger pull tests.
- (project  "the pods do more than land") t03-review-b scored pods only as cargo landers. Redo pods (107) with every job from the words: sealed multi-room sections with mission load-out (kitchen, living, play, robots, medical;); escape pods that shoot out and deploy ; leg-pad pods that join into the Catcher  with Starlink + self-driving guidance to land close ; fuel-hold pods incl. storing propellant as gas and converting in orbit ; battery pod at bottom warmed by engine heat, cargo middle, fuel top, jettison empties with 180 flip and back ; arms tossing pods . Compare each to the real alternative (Starship whole-ship landing, Dragon/Orion abort, ISS modules, drop tanks, refilling). Run right after t13.
- (project  "And more left out" re pods/whole ship) Do the same exhaustive gap audit for rocket, engine, pods, ship, Catcher, missions (audit/ROCKET-GAPS-2026-12-31.csv/.md) across REGISTER, dossiers 102-110 and related, filings 49/53/61 and others, all words; then test every missed item and rerun the whole ship with everything in. Run right after t13b.
