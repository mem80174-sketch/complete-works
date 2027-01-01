# RESULTS- — small flying spider drones + "how it is built" audit (Fri Nov 27 2026, PST)

Sources (verbatim in WORDS-MASTER.txt): **** and **** ("All"). 100% the project. Numbers are worst / **mid** / best from registered sims; baselines are public ranges. Nothing filed, sent or paid. PPA-19 draft NOT changed in this run.

## Part 1 — Small flying spider drones (key HSPYDRONE1)

**Already the, credited (not duplicated):** fan-stick air tech in drones for climbers (HFANSTICK1); superlink maps surroundings (HSUPLINKMAP1); picks #58 clear canopy, #59 flameless distributed-electric drone, #97 climber swarm, #98 hive, #117 rescue sensing; #317 craft/skins; #324 carrier rack cassette; aerial monitoring rows. **New in:** the small flying spider drone class that assists the climbers and does survey, traffic/accident look-around, GPS mapping and search.

| Test | Worst / mid / best | Compared with |
|---|---|---|
| Flight per charge, Li-ion (min, cruise) | 15.0 / **27.0** / 51.0 (hover 13.0 / 21.0 / 33.0) | sodium-ion 9.0 / 18.0 / 33.0; Li-S 23.0 / 48.0 / 93.0 |
| Survey (km² per flight-hour, one drone) | 0.62 / **1.49** / 3.35 | per sortie 0.16 / 0.67 / 2.85 km²; RTK ~1–3 cm vs GPS ~2–5 m |
| Search, 10 km² to 90% find (h) | 7.5 / **2.4** / 0.7 | crewed helicopter 5.0 / 2.8 / 1.6 h; ground teams 98.0 / 37.0 / 14.0 h |
| Traffic/accident, minutes to eyes on scene | 13.1 / **5.6** / 2.2 | ground unit 25 / 15 / 8 min |
| Superlink relay reach (km) | 2.0 / **9.0** / 32.0 | link up 0.81 / 0.86 / 0.92 |
| Climber time saved | 0.06 / **0.12** / 0.2 | dead-end climbs avoided |
| With the 9 spillover picks: storm-area map (flight-h) | 13.4 / **1.7** / 0.1 | ground teams 8.3 / 1.2 / 0.2 days |

**Honest limits:** flights are short (minutes, not hours); long watches need perching or a tether (choices #191/#194, not picked). In the worst case a helicopter finds faster; drones win on cost, night/thermal, and under canopy when used with ground teams. Beyond-line-of-sight flying needs FAA approval (Part 107 waiver or the BVLOS rule); 400 ft cap. No oil: Li-ion today, sodium-ion, Li-S; recharged on the hive/carrier.

**C / M / P:** **C:** off-the-shelf-class 2-3 kg quad in the spider shell; Li-ion; camera + GPS; recharge on the hive; visual-line-of-sight jobs (survey, site look-around, climber look-ahead). **M:** C + thermal + RTK GNSS + superlink/#290 relay; swarm of 6-10 from the carrier rack cassette; sodium-ion/Li-ion swap on the hive; SAR + traffic with BVLOS approval. **P:** M + Li-S packs, flameless distributed-electric frame (PICK59), clear canopy/see-through skin (PICK58/#317 civilian), the #285 eye-like sensors, perch/tether options if picked (#191/#194); military uses named only (S-P).

**Open choices (sealed file, not picked):** #191–#195. **Military / targeting / people-surveillance uses:** named only (sealed S-P1).

**Combine:** 1,700 items; 2,888,300 pairs; skipped 0; picks 183; 5 open choices; messages 2,483. The tag scorer is a pointer, not physics. **needs_sim = 0.**

** "All":** the 9 spillover combos are now the picks HSPILL1–HSPILL9 (source, on picks #180–#190), in the master notes, combine knobs and sims; the old report carries an ERRATA note. Drone combos with them: spider_drone_spill_combos_346 (above).

**PPA-19 fit:** yes. About 1.5–2 spec pages + 1 drawing sheet + 3–5 claims → about 52–53 of 95 sheets (now 49). Not added; needs the go.

## Part 2 — "How it is built" audit (audit only; nothing written)

Test per row: parts list, where each part goes (numbered parts on drawings), what each part does, how it is made/assembled. Full table: BUILD-BREAKDOWN-AUDIT-.md.

| Score | Rows |
|---|---|
| FULL | 3 |
| PARTIAL | 185 |
| MISSING (family-level claim only) | 59 |
| MISSING (not in any filing) | 51 |
| N/A | 26 |

N/A = 15 trade-secret, 3 sealed, 8 name/tier/rule rows. **Enablement risk:** LOW 3, MEDIUM 108, HIGH 136, not disclosed 51.

**Biggest gaps:**

1. PPA-FS-A..G (filed Nov 23): the drawing sheets carry numbered parts (e.g. FS-A FIG. 5: 20, 30, 32, 100, 132–136), but the filed text never says what those numbers are; descriptions are about 600–2,500 words and mostly say what things do. About 167 rows lean on this family.
2. PPA-15 (security/control): 16k words but almost no numbered parts — functional wording.
3. 51 rows are in no filing (e.g. magnetic shields/SMES, freezer, C4 timing dimensions, prism coatings, pendulum, pocket chargers, new fiber medium, #300, and the deferred #317, #321–#323).
4. Even the strongest packets (PPA-2/3, 16, 17) have numbered parts and material classes but no parts list (BOM) and few assembly/making steps.

**Fill plan (estimate; not started — ask first):**

| Where | Rows | Spec pages | New sheets |
|---|---|---|---|
| filed (add in non-provisional ~Nov 2027, or a new provisional sooner) | 239 | ~111 | ~50 |
| not in any filing (new provisional) | 51 | ~45 | ~22 |
| PPA-19 draft (fix now, after the go) | 8 | ~3 | ~2 |

Order: (1) mine NP-1..NP-7 and CLAIMS-DRAFT v9–v11 for build detail already written (1 session); (2) FS-A..G numeral key + parts/where/does/made sheets, FS-A first (#7 top profit); (3) PPA-15, then PPA-1..6/14/16–18; (4) a new provisional for the 51 unfiled rows; (5) PPA-19 gaps (3 pp) + drones (2 pp) in the draft. Total about 160 spec pages + ~75 sheets, roughly 10–14 working sessions (rough). **Timing:** detail added later does not get the Nov 2026 dates; a short "build-detail" provisional filed sooner locks an earlier date than the non-provisionals (~Nov 2027). Counsel should confirm.

**Heuristic limits:** automatic text matching over the PDFs plus catalog/trace mapping; image-only drawing text not read (spot-checked by hand). Counts can move a few rows.

