# GATE — FULL RUN (pre-run check; "all sims and fixes first")

Thursday, December 3, 2026, written (America/Los_Angeles). The loops did NOT start before this file was complete.

## The words that control this run (verbatim)


## 1. Checksums (same method as) — OK
- protected.sha + 7 live packet SHA256SUMS.txt: raw output, sorted, byte-identical to the END raw (184 OK; only the 2 known FILING-PACKET-INDEX.md/.pdf exceptions). Raw: scratch//checksums-start-raw.txt.
- Filed 178/178 OK. ppa-385/386 drafts 108/108 OK. Sent / PDFs 4/4 OK.
- Sent-and-masters (14): 13 OK differs only because it grows. Its first 1,029,398 bytes (the  size) still hash to e9323b81b279... (the  value).
- Inventions master sha c3d0b35b5d3f... rows 1-394, unchanged. newk_ 810815af..., newk_ c203a630..., newk_ 31ca52f2... all as expected; NEWK 164 the unique, PUB 60 unique.
- Known post- file: Q20-TABLE-.pdf/.md got a header at 01:28 PT (backup.bak-20261203-012805-pre-header has the CHECKSUMS-END sha dd04a537...); now b7735255... = the noon fingerprint. Own documented write, not unexplained.
- Live REGISTRY.json b496774c191b... (Dec 3 01:20:48 PT) backed up to backups/REGISTRY.json.bak-20261203-134318-pre--LOOPSTART (same sha). Pending, newk, remaining-sims, combine, loop results, STATUS read-only copy backed up (*-pre-).

## 2. Still needed found by the deep search (day one through , inventions master), now ADDED (new files only)
| what | the words | added as |
|---|---|---|
| how good the engines are | "Lmk how good my engines are" | HENG-HOWGOOD-T4092U1 + needs_engines_howgood_ (reads the Nov 20 / engine models; candidates, not a rating) |
| best design of the combos/hybrids |  | HENG-BESTCOMBO-T4092U1 + needs_engines_bestcombo_ (combine partners = keyword pointers + engine modes; not locked) |
| scale from the stuff |  | HSCALE-HISSTUFF-T4092U1 + needs_scale_hisstuff_ (photo ratios, the numbers, 3 PUBLIC heights; absolute sizes needs_sim) |
| real rocket and the engines | "the target is real rocket n my engines" | HREALROCKET-HISENG-T4092U1 + needs_realrocket_hiseng_ (rule check) |
| all prior inventions in run |  | check: rows 394/394 + live NEWK 164 + 9 new knobs in the combine |
| shaft count from 2 up, length at public heights | quoted above | HENG-HEXSHAFT-N2UP-T4122U1, HENG-HEXSHAFT-LEN-PUBHEIGHT-T4122U1 + needs_hexshaft_count_n2up_len_: counts 2..24 (24 = highest count the existing shaft model holds; no higher stop invented); length = scaled comparison cases at 124 m/407 ft, 52 m/171 ft, 72 m/236 ft, none picked; shaft-to-vehicle fraction not in the words = needs_sim |
| option A compartments compress | quoted above; earlier: "?"; "..."; ; "Forced compression via ionizing or whatever... allowing more through n faster" | HENG-SHAFT-COMPART-T4123U1 + needs_shaft_compart_compress_ (isentropic nozzle + compression work + liquid bulk modulus + hydrostatic head; EXAMPLE ratios NOT the). Compartment count, walls, ratio, mechanism: the words give nothing = needs_sim. hexagon flood compartments = ship water track, cited only, not merged |
| option B speed up flow | quoted above; earlier: stronger-but-shorter fuel/battery at liftoff; ;  | HENG-SHAFT-FLOWBOOST-T4123U1 + needs_shaft_flowboost_ (v_new/v = sqrt(1+added/jet power); EXAMPLE shares NOT the; battery specs, efficiency, ionization for magnetic push = needs_sim; E_out <= E_in) |
| A, B, plain, A+B on both designs | + | needs_shaft_modes_all_ |
| second engine design (beside the first) | quoted above | HENG-SPLIT-TRIPOD-T4124U1 + needs_engine_split_tripod_: splits 3..20 (20 = highest count the existing packing model holds); Bartz/isentropic first-order; leg tilt "facing down mostly" kept as the words, EXAMPLE tilts only; power/heat = CANDIDATE. Right work = the sketch engine/nozzle/bell (+ closer photos ////; "This is the Engine or Nozzle or bell or whatever. Not all Same Size." read per one type one size; all same sized), same perspective as the photo, NOT the public engine picture, NOT BT-2 |
| during-loop adds |  | rule for the loop; any mid-loop add goes in new files and the CHANGELOG |
| 18 PUBLIC posts (//) | already in live PUB (newk_) | sim_pub18_public_refs_ + 18 item tests: PUBLIC, not the; public math reproduced (drum Bessel ratios, 34.3 Hz room mode, Basel, Landauer); no t.co opened; '15 orders', F-1 18.5 ft/five-engine/7.5 million lb/55,000 hp and desal 3-4 kWh/m3 not used as the; knot not merged onto the helix; NVIDIA/KV/Dell/$4,359/fake handshake/GPU masterclass NOT added |
| - other messages | security / email / share / fingerprint / usage / chat | instructions only, NOT invention knobs (listed in the inclusion matrix) |

## 3. Fixes from leftovers
| fix | old | new |
|---|---|---|
| shared loader stops at ('=== tNNNNu ===' entries - missing; also a stray " said:" entry) | step4_loader.load = 4044 entries | NEW loader_.py wraps it (library file NOT changed): 4076 entries |
| test_item_HCUDAGAP1 NOT RUN | only bench_reused sims named | + bench_recorded_hcudagap1_ (recorded bench numbers re-read, not re-run) |
| test_item_HWHOLESYL-ON / -OFF NOT RUN | only bench_reused sims named | + bench_recorded_hwholesyl_on/off_ (recorded bench re-read) |
| test_item_HALSR1 NOT RUN | only needs_sim backfill named | + sim_backfill__organizers_ (public search math, EXAMPLE N; needs_sim kept) |
| backfills cooling straps, capsule fade | needs_sim only | + Carnot-ceiling pointer / rule check (needs_sim kept) |
| backfill laser compare | needs_sim | stays needs_sim: the words give no laser powers/sizes (needs a bench) |
| private-word filter covered - only | | extended through t41xx in run_combine_ |
| PUBLIC knob tests could not see placement (PUB- prefix) | | placement check accepts the PUB- prefix |

## 4. Still needs_sim (stays in the run, not skipped; not invented)
- Q20: the 249 generic rows re-searched through (combine-/Q20-GAPS-249-RESEARCH-.json). 50 rows had numbers with units in their row text/cited words, but on reading the context 49 of them are optional/public result numbers in the master notes, not the inputs. One row has the number: #366  (the uncertain recollection, kept as the range 1200-1260 km, not locked). The other 248: the words give nothing quantitative = needs_sim.
- Shaft absolute length, diameter, spacing, material; engine diameter; engine-to-vehicle ratio; hole spacing: the words give nothing = needs_sim.
- Compartment count/walls/ratio/mechanism; battery specs; conversion efficiencies; magnetic flow push: the words give nothing = needs_sim.
- Split leg tilt, path diameter, internals: the words give nothing ("facing down mostly" kept) = needs_sim.
- 14 private items: named only, sealed, not run in open files. 6 long benches: reused (recorded), not re-run. C/M/P buyers: recording only, no outreach. Claim 66 still WAITING.

## 5. Standing rules kept
12 holes AND 6 large / 2 mid / 6 small both kept; 6+2+6=14 is NOT the; small 3 or best, mid 4 or best, large 3-9 or best (not 8-9). Starship heights PUBLIC (124/52/72 m), none picked; V4 ~70 m not used. Shaft N=1-24 old sweep NOT the. Engines, combos, hybrids = CANDIDATES. Lesser/matching kept. C then M then P. HSYLCTL1 in every combine. Over-unity forbidden. hub_fair_scores used. BT-1/BT-2, public engine picture out. Nothing filed, sent, posted or contacted.

## Registry
Run copy: step4/combine-/REGISTRY--RUN.json (freeze backup + 16 new sims + 27 new tests + 4 test fixes; sha caeb1c52a292...). live_registry_written = False. Live REGISTRY.json still b496774c191b....

GATE RESULT: every still-needed item and fix is in, or listed above as needs_sim because the words give nothing. Nothing needed inventing to proceed. The run may begin.

## 6. Mid-loop adds , appended after the loop. Sections 1-5 above are unchanged.
The words : ""

| add | why | file | result |
|---|---|---|---|
| PUBLIC prior-art overlap placement for the 18 PUBLIC posts | Loop attempt 1 left their 18 tests PARTIAL ("no tier placement"). PUBLIC items do not go in the tiers, so each one got an overlap list instead (keyword pointers, not the) | step4/pubplace_.py -> step4/combine-/PUBLIC-OVERLAP-PLACEMENT-.json; loops_.py loads it (PUBPLACE) | 18/18 PUBLIC tests PASS; PARTIAL 110 -> 92 (the remaining 92 are the same ordering notes as) |
| loops_.py line fix | Attempt 2 crashed with NameError TI because my patch joined two lines | loops_.py | Attempt 3 is the result; attempt 1 is kept as LOOP-RESULTS--ATTEMPT1.json |

The live REGISTRY.json was not written (still b496774c...).
