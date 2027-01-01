# Checkpoint Dec 29, 2026

Done:
- WORDS-COMPLETE.jsonl (9718 rows) and GAPS.md
- EMAIL-repository-notes
- All rows 0-9717 read in context and tagged per message with REGISTER ids, new-candidate ids or ALL.
  - Rows 0-8647 in work/cls2/c*.json
  - Rows 8648-9717 normalized in work/cls3/c*.json
- MESSAGE-MAP.csv merged for all 9718 rows, with a note column
- Original range-tagged 8648-9717 pass preserved in work/cls3/MESSAGE-MAP.orig-8648-9717.backup.csv, work/cls2/MESSAGE-MAP.orig.csv and work/cls/
- NEW-CANDIDATES.md (N1-N6; N3 excluded). Candidate names are in work/cls2/new.json.
- REGISTER.csv (187)
- 32 dossiers, 10 excluded stubs
- STAGE1-REPORT.md, Stage-1-report.pdf, TEST-PLAN.md

Resume:
- Classification is complete. No resume row remains.
- Next: write dossiers for entries marked pending in REGISTER.csv. Private ones go in private/.
- work/merge_map.py reads work/cls2 and work/cls3 and falls back to the original rows for any 8648-9717 row missing from cls3. Do not rerun work/write_map.py.
- work/v4.py and work/v5.py view rows in context; work/s3.py and work/s5.py save chunks.
- work/inspect.py shadows the stdlib module; run Python there with -P.

## Device dossiers (Dec 29 run)
- Written with the improved format (Test inputs section, optional proposals labeled): 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26.
- Next pending entry: 35 4 K quantum computer.
- work/dv.py views tagged rows, work/fs.py searches filed text, work/dw.py writes one dossier from work/dd/NNN.json and updates REGISTER.csv. Do not rerun work/dossiers.py; it would reset REGISTER.csv.
