# PASS NOTES - step-4 pass (new files only; nothing earlier overwritten or deleted)

## Restarts and decisions
- One instance of each job at a time; no running process was killed by this pass after the 3:28 PM rule; append-only checkpoints (mode 600) everywhere; jobs already in a checkpoint are skipped.
- OOM causes earlier in the pass: each combine needs ~12 GB; combines were run one at a time, never beside a second combine.
- Pass-2 checker fix: the first pass-2 check (PASS2-pass1c.json: 204 unchanged, 98 moved, 3 base error _TO) mis-matched inputs. Site order differs between processes, and two literals can share a line and value. Fixed with one-to-one candidate matching (pass2_.py) and re-run as pass2_redo_.py at 600 s per call: 87 groups, 101 sims: 100 unchanged, 1 moved (PASS2-pass1credo.json; 2,462 s of job time; 18:08-18:54 PT).
- The one moved sim (gpu_p_hard_) was moved only because 3 of its 139 recorded inputs (the literal 3 in list-length expressions on lines 130 / 133 of sims_improve_.py) were not re-located by this process. pass2_redo2_.py tried same-value inputs within 3 lines; those are loop bounds (range(3)) and fail with IndexError. Recorded as not reproduced; the other 136 inputs reproduce. P did not move on any reproduced input.
- First finalize (SERVING-REBUILD-.json, 18:56 PT): 284 route b, 21 not done. Final finalize (SERVING-REBUILD--tl2.json, 20:29 PT): 286 route b, 19 not done (the two rocket sims now route b; pass 2 unchanged, 445 s and 511 s). 20 are walks that ended at the 20 s per-call limit (18 share one script, sims_.py; 2 rocket-requirement sims), 1 is the sim above.
  - sims_.py line 85 is the number of features in a toy learner. P stayed the same from 8 to 65,536 (13 doublings). The next step (131,072) needs two 4,000 x 131,072 float64 matrices, about 8.4 GB, beside the combines: a machine-memory end. Not re-run, to avoid starving other jobs on the shared box.
  - needs_liftoff_massratio_derived_ and needs_vehicle_requirements_: re-walked at 300 s per call (tag tl2, NP=2, one instance).
    - 19:02-20:08 PT; 10 jobs; job times 361-1,154 s.
    - Every walk direction now ends at P unchanged for 10 steps, an integer floor or a model-domain end. None ends at the time limit.
    - Pass 2 for tl2: the forkserver pool in pass2_.py failed to bind its socket (20:10 PT). It was re-run in process (pass2_inproc_.py, 600 s per call, CKPT-pass2-tl2.jsonl).
- Per-job times: pass 1 = 449 jobs, 14,974 s of job time (largest 1,217 s, liftoff mass-ratio); pass-2 redo 2,462 s; redo2 72 s; combines fin3-fin7 about 2 min each plus redaction.

## Combine runs and sealing
- fin3: msgs 4772 (through the 6:13 PM entries). Leak found: held and trade-secret pointer IDs were scored in the open files. The open fin3 directory still holds those unredacted files (earlier output of this pass; not deleted - flag for the parent).
- fin4: priv extended with INV294, the HELD items (INV379, 322, 323, 365, 369, 375, 385, 405) and the trade-secret pointer rows (INV030, INV296-299, INV306-315); redaction moved 463 sealed pairings into sealed--fin4/.
- fin5 (msgs 4776, through 6:35 PM), fin6 (4783, through 6:44 PM), fin7 (4792, through 7:09 PM): the same priv list and redaction; open files hold the sealed IDs only as 'named only' rows in TIERS. Sealed cross files and sealed candidate notes are in sealed--fin5/-fin6/-fin7 (600 / 700).
- fin8 (msgs 4818, through) and fin9 (msgs 4821, through): the same priv list and redaction; knobs newk__opts5.py.
  - Both ran under an address-space cap (prlimit 6.8 GB): the box had ~7 GB available, and the cap keeps a combine from pushing other users' processes into OOM.
  - fin8's first two starts failed before any work (/usr/bin/time missing; output folder not made); logs combine--fin8-run.log and -fin8b-run.log. The run that counts is -fin8c-run.log.
  - fin8 was missing the cascade, gravity and hidden-sector knobs, which were added after it started; fin9 has them (2, 5 and 2 files).
  - fin9 is the current combine.
- Combine scores are keyword pointers, not physics.

## Crystal-hyperlink and branch modules (crystal-hyperlink-/)
Current versions, with the superseded versions kept on disk:
- SUN; CROSS4 (supersedes CROSS v1 and CROSS2: wrong pair formula; cross3 was killed, too slow, no output); ORB; ORB-FIT (pass 2 is a JSON round-trip only); INVERTED2 (supersedes INVERTED v1: zero-force holds counted); SCALES2 (supersedes SCALES v1: building orb ignored the 10 m room width); CROSS5 and FLOAT (pass 2 is a JSON round-trip only).
- HYPER; HYPER2: its verdict text says 'NO cooler' while its best rows (larger spreading face) are cooler - kept visible; ACTIVE2 gives the equal-area answer (supersedes ACTIVE v1: breathing gain compared unlike quantities).
- SUPERLINK2 (supersedes v1: summary gave 1.5 dB for an uncoated Si shell, computed 3.2 dB); PASCAL; CAGE2 (supersedes v1: heat rows used an opaque solid shell); WRAPVID3 (supersedes WRAPVID / WRAPVID2 source text: the moment is 1:13-1:19, phone at about 1:20; WRAPVID2 corrected the wrap power gain to 1.7-12.7x).
- SMARTSUB; VISC; SITE2 (supersedes SITE v1: radiator areas not from its rows); METEOR; FRAME2 (supersedes FRAME v1: engine cycle counts not from its rows); OPTIONS-CHAINS; WASTE; WASTE-HUB.
- Field dress (protective only): PROTECTIVE-FIELD-DRESS (base), -PIECES (per piece), -ROLES (roles and environments), LOCKUP-TRIGGER, SOFT-TO-HARD, PASSIVE-WARNING, XLINK-SOFTHARD.
  - The plate areal densities and several piece baselines are market-typical approximate values (marked ~), not single sourced figures.
  - The pass 2 of PIECES is a JSON round-trip only (static table).
  - LOCKUP-TRIGGER walks every sensor at every range against every threat. Its long-range fragment and blast rows (e.g. 1,500 m/s fragments at 600 m) are not physical, because fragments and blast fronts slow within metres. Only the near-field rows count for those threats; its honest list says so.
  - XLINK-SOFTHARD: the id for log line 9483 is (the file says 'see log').
- LAVA; HELIX-STACK (v1: twist axis on a hole centre, where a round hole never shrinks; kept as a finding) and HELIX-STACK2 (axis offset).
  - Its raster is 50 px per pitch, so open fractions below ~0.001 are at resolution.
  - Its 'effective channel scale' is an equal-area average, not a single hole size.
  - Its ledger label in the file reads 'working name'; the reply makes it Hyperid (HYPERIDS-LEDGER-.json is current).
- HYPERID-NEWSTATE (sealed nuclear / antimatter / plasma routes named only in sealed--fin7/SEALED-HYPERID-NEWSTATE-.json).
- WRING: 511 combos; "conservation_ok" is a budget bound (output max = input + best stored), not a simulation. The three magnetic types are read from log line 10512 and its note on line 10686 (altermagnetism). Muon-catalyzed fusion and nuclear-scale routes are in sealed--fin7/SEALED-WRING-.json only.
- CASCADE: exhaustive DP over all orders (10 stages incl. gravity). Its last stage is usually heat (jiggle), where every form converts at ~1.0; that end is efficient on paper but not useful work. Its simple domino model (energy ~ size^4, 1.5x per stage) gives ~2.8e8 for 13 stages vs Whitehead 1983 ~2e9 - order-of-magnitude model, kept visible. Sealed: SEALED-CASCADE-.json.
- GRAVITY: flyby dv is the velocity change in the planet frame (the heliocentric gain is at most this).
- HYPERID-VORTEX: words read in full (log line 13878). 'Meta mats hex lock weave' has no earlier definition in master table (the-OPEN). The sweep's rotation and g columns are physical only for the Hz-range rows; the MHz rows' rotation and g values are formal conversions. Gas-centrifuge and enrichment detail is in sealed--fin7/SEALED-VORTEX-.json only.
- HYPERIDS-LEDGER: Hyperids (product family) and the Hyperid method. Brand names are for the ledger only, not for titles.
- Sealed: SEALED-FIELDDRESS-.json and SEALED-FIELDDRESS2-.json are in sealed--fin7/ (named-only candidates: field dress, lock-up, passive-warning specifics, soft-to-hard, lava, helix and Hyperids mixes with the reserved or held items).
- The pass 2 of these modules is a deterministic re-run of every walk (same result), except where marked JSON round-trip.

## Other notes
- was not searched for screens, frames or meteorite words; only the filed specs, the master table and run files were. For it was searched for stretch, molecule and trap words, as asked, with line 512 excluded; 8 lines were quoted verbatim in XLINK-SOFTHARD; sealed line S-A and its continuation were not quoted. The only earlier frame mention found is a run file, not a message: full-run-/step4/build_.py line 85.
- Flag: the reserved liquid-metal paste (trade secret) appears as an open coupler row in the earlier file CRYSTAL-HYPERLINK-.json; not edited (earlier file).
- PUBLIC record correction: the PhysicsExpvf post text is Pascal's law; its video is a capacitive-touchscreen explainer.
- Field-dress earlier-item search: no body-armour or field item in the master table or filed spec texts. Nearest: PN-8E2.txt line 1153 (item 6157, hermit-crab whole-shell swap, armored shell, tier M; a machine shell); PPA-20A.txt lines 1150 and 1227 and PPA-17.txt line 480 (wearable package settings).

## Not-done sims after the final finalize (19)
- 18 sims in sims_.py. Per-sim check: SERVING-REBUILD--tl2-PSTOP-CHECK.json (additive; the finalize output is unchanged).
  - 14 met the P-stop rule on their own: the result was unchanged for 13 doublings (8 -> 65,536) of line 85. The walker stops a group only when every member has 10 unchanged steps, and 3 members have no computed result at their recorded inputs (empty signature), so the group ran on to the time limit.
  - 3 have an empty signature: no computed result exists to walk.
  - 1 (sim_q385_deepfake_learning_curve_) last changed at 32,768, so it is not at P. The next step (131,072) needs about 8.4 GB, beyond the ~7 GB available on this shared box: a machine-memory end.
- 1: gpu_p_hard_. Pass-2 checker artifact (3 list-length literals not re-located); P did not move on the 136 reproduced inputs.

## Later branches (8:24-)
- HYPERID-VORTEX4 supersedes VORTEX2 and VORTEX3. v2: AM pulses had double area, the stochastic-resonance relax row divided by zero, and conductivity was stored as a ratio. v3 fixed the first two; v4 fixed the conductivity, which put copper / diamond beads in the kept list.
  - M1 Bloch, M2 stochastic resonance, M3 sine-flow mixing and M4 Mathieu are seeded dimensionless models. Frequencies set only the wall time and the resonance field.
  - Weak baffles and the hex-weave mesh did not beat the no-solids mixing control in 8 periods, so they were not kept.
- CATCH-PLACEMENT: its pass-2 field is a self-compare, not a re-run.
- OVERSENSE: a synthetic seeded run with 1 h at 200 Hz and 14 witness channels. Trigger counts include split pulses (several triggers per injection). No-injection false alarms were 0 per h with recorded drives and 2 per h with an unrecorded jumble drive.
- Combines: fin10 (msgs 4826, through) and fin11 (msgs 4827, through). (over-sense) arrived after fin11 and is in its module only.
  - The gap ledger therefore keeps 'combine not through the latest entry' on most items. That reason trails each new message while still sending.
- Gap ledger and audit: GAP-LEDGER-.json /.md and QUESTIONS-HINT-FREE-.md were written at 20:32 against fin10. GAP-LEDGER--fin11.json /.md and QUESTIONS-HINT-FREE--fin11.md were written at 20:35 against fin11, and they are current.
  - Its writes are now exclusive-create.
  - Two earlier edits had commented out a needed line (_CLAST); this was fixed at 20:32.
- NO-MISSES says 'Newly added rows 0': no master-table row was added (the master table is not edited by this pass). Tonight's new branches are new unfiled items in the gap ledger without row numbers.
