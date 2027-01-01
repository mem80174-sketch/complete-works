# Coverage audit — (FIRST, before max cards)

Written:, America/Los_Angeles. PRIVATE. For project only. NOT A FILING.

Dual-format audit of WORDS-MASTER.txt plus INVENTIONS-MASTER.md / ROW_MAP.

- Part A (#NNNN) messages: 1279
- Bracket [tXXXXu] tags: 401
- Unique ids (union of #NNNN and any tXu mention): 1926 (min 1, max 2032)
- Latest word tag: 
- Invention rows: 154 / 154 (max 154)
- ROW_MAP: 154
- Ingest: **True** — rows 154/154 mapped; the knobs 114; materials 11; word tags 401; cards 159; new quantified ev sims 0; function-map checker live; HADAPT1/HMATRE1/HMATSTR1/HMATALL1/HIDLEON1/HPIXST1/HPERMB1/HMLIST1/HREBLD1/HTASKC1/HDEVSP1/HBEHAV1/HDREAM1/HKSTAMP1/HREGARC1/HDRINB1/HSHRID1/HHYP1/HVCORE1/HHYBCORE1/HREVTM1/HKEYLNK1/HCLNBUB1/HDETER1/HEARTHARCH1/HPLUMB1/HSTOMAX1/HTHROTL1/HFEEDDR1/HDVPOW1/HGRAVFL1/HHEXBOX1/HCONRACK1/HSPHERE1 wired needs_sim
- Standing sims all present: True
- #146-#154 family: all modeled in ROW_MAP (plumbing, store-max, throttle, feed-door, energy-door combo, gravity flow, open shape menu, container-as-rack, sphere/capsule + drain-and-open). Status needs_sim. No invented ev.
- Syldrun (HSYLCTL1): control-layer lever in every combine of this run.
- Trade secrets / nuclear: private pointers only.

## Gaps (plain)

- missing_invention_rows_1_to_154: none
- t_tags_idea_like_not_in_inventions_or_ingest: ['', '', '', '', '']
- t_tags_other_not_in_inventions_or_ingest: ['', '', '', '', '', '', '', '']
- suspected_misses_without_verbatim: ['']
- legacy_part_a_only_limitation: Legacy coverage_audit.py / msgs.load only reads Part A (#NNNN) until 'PART B — EARLIER' and therefore cannot cover [tXXXXu] messages from onward. This run uses a dual-format audit: Part A plus every [tXXXXu] block, plus unique-id union of #NNNN and any tXu mention.

## Standing never-issued / misses

- Never issued 1-1949 count: 82
- Never issued after 1949: [1950, 1951, 1973, 1978, 1981, 1982, 1987, 1992, 1993, 1994, 1995, 1996, 2012, 2013, 2015, 2018, 2019, 2022, 2023, 2024, 2025, 2026, 2028, 2031]
- Suspected misses without verbatim: [2012] (only; not cleared)
- present: True
- never issued (not a miss): True
- present: True

## Standing sims

[
  {
    "id": "VSMS",
    "paths": "['09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/combine/vsms.py', '09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/combine/vsms_plugin.py', '09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/combine/vsms_items.py']",
    "status": "registered",
    "files_present": true
  },
  {
    "id": "nature-shape",
    "paths": "['09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/s4b_stacked_shapes.py']",
    "status": "registered",
    "files_present": true
  },
  {
    "id": "pulsing",
    "paths": "['09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/s4_pulse.py']",
    "status": "registered",
    "files_present": true
  },
  {
    "id": "chip-split-divide-flip-bits",
    "paths": "['09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/s4b_bwlevers.py']",
    "status": "registered_needs_sim",
    "note": "chip-arithmetic-splits / #1051 family already in the/public knobs; dedicated numeric raise remains needs_sim",
    "files_present": true
  },
  {
    "id": "eye-glass-phoropter",
    "paths": "['09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/combine/sealed2_phoropter.py']",
    "status": "registered",
    "files_present": true
  }
]

Coverage audit overall: **FAIL**
