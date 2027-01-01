# GATE — FULL RUN (pre-run all-good checklist; / "add all still needed and all fixes first")

Thursday, December 3, 2026, written (America/Los_Angeles). The loops did NOT start before this file was complete.

## Plain statement about the earlier start
The run's first step (combine, step4/run_combine_.py) was started at and stopped before it wrote any combine output (only its registry run copy, step4/combine-/REGISTRY--RUN.json, was written). It is NOT used. This run restarts from a clean NEW folder: step4/combine-/ with *_ scripts (copies of the scripts). Nothing from combine- is read.

## The words added before this run (verbatim)


## 1. Checksums — OK
- protected.sha + 7 live packet SHA256SUMS.txt: 184 OK, only the 2 known FILING-PACKET-INDEX.md/.pdf exceptions; sorted raw byte-identical to the start raw. Raw: scratch//checksums-start-raw.txt.
- Backups: scratch//sha-before3.txt (pre-: master, live REGISTRY, sims_, newk_) and scratch//BACKUPS-SHA256.txt (LOOPSTART freeze, master, new files).
- Live REGISTRY.json now 2933e545f83c... (= d7b62457... + 3 appended entries; nothing replaced). Frozen to backups/REGISTRY.json.bak-20261203-150105-pre--LOOPSTART.
- NOT written. Sent PDFs NOT touched. ppa-385 / ppa-386 drafts NOT touched.

## 2. Added (master the full run reads, sims, knobs, live registry)
| what | added as |
|---|---|
| wall range + heights + diameters | master row #395 add text and #398 pointer (rows stay 400); knob HWALL-THICK-HEIGHTS-T4139U1 in newk_.py (loaded via newk_ chain) |
| wall sweep, photo outline, outside + inside, frame + possible engine | sim needs_inout_wall_sweep_photo_ (sims_.py; MODELS chain -> executes in the loop) |
| wall sweep, three sketch drawings | sim needs_inout_wall_sweep_sketch3_ |
| item test | test_item_HWALL-THICK-HEIGHTS-T4139U1_; loop test test___wall_heights_diameters |
| isolated results | RESULTS--WALL-ISOLATED.json |

Method (all DERIVED on paper, never the written numbers): the outline at each height; max diameter = each the diameter option (same outline radially scaled) AND the proportional diameter from the outline ratio (kept). Wall 1 in, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64 ... up to the upper end, plus derived flying caps; every step kept. Upper end = PUBLIC thin-shell limit t <= R/10 at the LARGE size (the 128 m; 124 m public reported too). Markers: flying cap (structure 10% of loaded mass, public practice), min standing wall (public knocked-down buckling, water-equivalent contents). Inside capacity subtracts the wall; zero-wall upper bound kept. Material: CFRP = the filed PPA-3 claim 7; Al 7075-T6 = public reference, not the. Public 124 / 72 / 52 m and 9 m = comparison only.

## 3. Run order
combine -> place -> pubplace -> q20gaps -> loops (improve, sims/tests worst/mid/best, max ceiling) -> after BOTH loops max: separate physics rankings . Nothing locked.
