# GATE — FULL RUN (pre-run all-good checklist)

Thursday, December 3, 2026, written (America/Los_Angeles). The combine and loops did NOT start before this file was complete. Output folder: step4/combine-/ (new, empty at start). The results stay as recorded, not overwritten.

## The words acted on (parent logged them NOT written here)


## 1. Checksums — OK
- protected.sha + 7 live packet SHA256SUMS.txt: 184 OK, only the 2 known FILING-PACKET-INDEX.md/.pdf exceptions; sorted raw byte-identical to the start raw (scratch//checksums-start-raw.txt).
- Backups (all before edits): backups/*-pre-* (master x2, newk_, newk_ x2, sims_, sims_, ships_, REGISTRY). SHA files: scratch//BACKUPS-SHA256.txt, SHA-SIMS.txt; scratch//SHA-AFTER--ENGINE.txt.
- Live REGISTRY.json = b6706c13394... (= 2933e545... + 6 appended; first 4053 entries byte-equal). Frozen LOOPSTART copy recorded in scratch//REG_START_PATH.txt. Run copy combine-/REGISTRY--RUN.json.
- Sent PDFs, ppa-385 / ppa-386 drafts NOT touched.

## 2. ENGINE word switch — IN
- Master #398 now opens with CURRENT WORD: ENGINE (/); earlier "Engine or Nozzle or bell or whatever" kept as earlier wording, not options. #395 and #397 carry the - adds.
- newk_ HENG-NAME-OR-WHATEVER1 text switched to ENGINE; new knob HENG-WORD-ENGINE-T4151U1; sims_ / sims_ name strings switched (earlier wording kept). 12 holes AND 6 large / 2 mid / 6 small kept. Nothing locked.

## 3. Own-master decisions — IN (OWN-MASTER-MAP-.md)
- Own rows #401 PPA-20D, #402 PN-4, #403 PN-6, #404 PN-7, #405 PN-5 set (pointer only). PPA-20A/B/C and PN-8A/8BC/8D/8E1/8E2 = add-ons (already numbered rows). Master = 405 rows.

## 4. Real-physics fixes — IN (sims_.py; isolated results RESULTS--REALPHYS-ISOLATED.json; every case CASES--LIFTOFF-MASSRATIO.json)
- EXAMPLE T/W 1.2/1.5/2 and MR 3 -> needs_liftoff_massratio_derived_ (derived mass ratio upper bound, ideal dv, gravity-loss formula, liftoff thrust per engine for T/W = 1 with the 12 holes).
- EXAMPLE flow-boost 0/5/10% -> needs_shaft_flowboost_derived_ (battery slope per 0.1 battery/propellant mass).
- Generic load/stress FAILs: INV021 -> shell buckling ratio; INV037 / INV-037 -> square-cube self-weight; HDF1 -> grating equation (load kernel did not apply). HPL1: no load/rate in the words -> FAIL kept, needs_sim (not invented).
- Ordering bookkeeping (loops_.py): labelled triples (three different quantities) no longer checked as worst/mid/best; LIB-pin_fin and LIB-creature_hybrid_modules re-slotted min/median/max with original slots kept.
- Old EXAMPLE results stay recorded. Knobs HSTD-REAL-PHYSICS-NO-EXAMPLE-T4149U1, HSCOPE-PATENT-FRAME-ENGINE-T4149U1. 5 sims + 1 test appended to live REGISTRY.

## 5. Run order
register (done) -> combine -> place -> pubplace -> q20gaps -> loops (improve, sims/tests worst/mid/best, max ceiling) -> Star Wars flag after the loop -> after BOTH loops max: separate physics rankings. Nothing locked.

## 6. Plain statement: first attempt aborted (about 3:36-)
The first pipeline start finished, but the 5 new real-physics sims were registered without an executed flag, so the loop routed them to the "older registered" branch and did NOT execute them (2 FAIL tests + 1 NOT RUN said so). That output is NOT used: moved to step4/combine--ABORTED-1-notexecuted/ and scratch//aborted-1/. Fix: the 6 appended live-registry entries got executed flags (sims executed=True from the isolated run, test executed=False); live REGISTRY.json now 94101640d35f... (first 4053 entries unchanged). New LOOPSTART freeze, new run copy, and the pipeline restarted into the emptied step4/combine-/.
