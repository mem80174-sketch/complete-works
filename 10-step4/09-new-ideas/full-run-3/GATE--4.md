# GATE — FULL RUN (pre-run all-good checklist; -)

Thursday, December 3, 2026, written (America/Los_Angeles). Combine and loops did NOT start before this file was complete. New clean output folder: step4/combine-/. stays recorded (rejected by the owner at as not the real thing; not reused).

## 1. All the words — loader fixed and verified BEFORE the run
- Old loader (loader_) returned 4,112 entries and DROPPED the words in other formats: Part B '#NNNN [date] [tNNNNu] [pos -]' entries (about 240 ids, -), inline 'project tNNNNu: "..."' quotes, and other bracket headers ('[,  ...]', '[ ...]', '[2026-11-30 ... ]', ' | ...]', '', '').
- New loader step4/loader_.py (read-only wrapper; old loaders unchanged): 4,340 entries = 1,279 Part A main-chat messages + 3,021 distinct tNNNNu ids + 28 cards (+ others), through.
- Distinct tNNNNu ids anywhere in the log: 3,046. Loaded as entries: 3,021. The 25 not loaded have NO words of the in the log (notes only): / (relay note), -, -, // (not relayed), (worded from compendium, exact text not relayed), - (screenshot batches), //////// (pasted third-party posts, not the), / (account/chat). Audit: scratch//WORDS-LOAD-AUDIT-PRERUN.json. Loop test test__all_words_loaded re-checks it.
- Earlier wording kept; nothing dropped because a later message changed a name or size. private words still withheld in memory only (log unchanged).

## 2. fixes — IN
- Shell-only mass ratio  marked SUPERSEDED, kept recorded; NOT the vehicle.
- New sims_.py needs_vehicle_requirements_: what the ENGINE must meet on the FRAME (min exhaust velocity / Isp, engine+filler budget at the PUBLIC best ve, liftoff thrust per engine for T/W = 1 with the 12 holes). The engine thrust / mass / Isp / internals NOT invented (needs_sim). PUBLIC filler labelled: propellant class, LOX, O/F, payload 0/100/150 t reference, LEO 9.3/9.7 km/s, avionics/plumbing/TPS/legs inside the budget.
- Loop no longer hides physics FAILs: an item test carries its sims' physics verdicts (FAIL / PARTIAL shown).
- No EXAMPLE T/W or flow-boost anywhere in the new models.
- Knobs HSTD-FULL-RUN-ALL-WORDS-T4158U1, HSTD-PUBLIC-FILLER-FRAME-ENGINE-T4158U1, HSTD-NO-HIDDEN-FAILS-T4157U1; master #397 standing add (no legal or clearance wording). Row #401 text reworded so the build-template check is not tripped by its own words (the build-template folder is NOT ingested; the  flag "True" was that text match).
- Live REGISTRY 4a8d8940... (= 94101640 + 2 appended). Run copy combine-/REGISTRY--RUN.json.

## 3. Checksums
- protected.sha + 7 live packet SHA256SUMS: identical to the end raw (184 OK, 2 known FILING-PACKET-INDEX exceptions). scratch//checksums-start-raw.txt. Backups scratch//BACKUPS-SHA256.txt, LOOPSTART-SHA256.txt.
- Sent PDFs, ppa-385/386 drafts, build-templates NOT touched. NOT written.

## 4. Run order
combine -> place -> pubplace -> q20gaps -> loops (improve, sims/tests, max ceiling) -> Star Wars flag after the loop -> separate physics rankings -> C / M / P tiers best to worst , as many tiers as the results support. Nothing locked.

## 5. Dated corrections (earlier text above left as written)
- The first start loaded words only through and was stopped during its loops; set aside unused in step4/combine--ASIDE-1-words-through-/ and scratch//aside-1/ (not deleted).
- -: LOCKED = the C / M / P method (C = Commercial = floor / worst, M = Military = middle, P = Private = ceiling / best; worst to best; as many tiers inside each as the record supports) and each item's tier placement once ranked; and the decision to patent only the frame and the engines. NOT locked to one: heights, diameters, walls, hole layouts (12 holes AND 6 large / 2 mid / 6 small), outlines, first and second engine designs. Every option is kept and ranked into the tiers. "Nothing locked" in section 4 is superseded for the method and placements only.
-: the vehicle model no longer computes any budget at a PUBLIC propellant-class exhaust velocity (that would treat public ve as the engine Isp). It reports requirements only; the engine thrust / mass / Isp / internals stay needs_sim. The registry description of needs_vehicle_requirements_ (appended earlier) still names that budget; it was not rewritten (append-only); the model output is what runs.
- Words: the loader is re-audited right before the restart (through the last logged t-id) and the loop test compares the combine count to that audit.
