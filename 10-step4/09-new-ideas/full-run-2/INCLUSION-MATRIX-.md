# INCLUSION-MATRIX — full run
. Source: WORDS-MASTER.txt (backed up pre-) via the shared loader, plus INVENTIONS-MASTER.md. Full per-message matrix (idea, verbatim words, earliest id and date, rows/knobs/queue where included, coverage, status, PUBLIC flag, wording fixes): **INCLUSION-MATRIX-.csv** (3903 rows).

- Messages checked: 3903 (day one #0001 ->). Status counts: {"IDEA/INSTRUCTION — covered by words-coverage (no row/knob cites this id)": 2556, "QUESTION ONLY": 401, "CHAT ONLY": 206, "IDEA/INSTRUCTION — included": 714, "CARD ANSWER — included": 26}.
- Mean words coverage 0.979; low-coverage flags 53.
- Master rows: 386 checked, 386 in the combine (sealed / trade-secret rows named only).

## Wording fixes (old wording vs the words vs fix)
-: old: shared loader read "[YYYY-MM-DD tNNNNu] text" lines as CARD/TAG@date (no t-id), so rows/queue citing these ids looked unmapped | the: "verbatim lines in the words master (unchanged)" | fix: step4_loader.py regex added (backup.bak-*-pre-); entries now keyed by their t-id
-: old: row #385 paraphrased the conditions (Risks discussed... per the standing rule) without words | the: "." | fix: row #385 now quotes verbatim and names the four gate knobs (backup.bak-*-pre--385fix); every #385 sim/test carries the gates
-: old: none (new row #386) | the:  | fix: row #386 knobs model both parts named: filling in (HSANDLN-FILL1) and larger + thinner lanes (HSANDLN-SHAPER1, HSANDLN-COOL1); time approximate 
-: old: shared loader merged "[tNNNNu], project: text" lines into the previous entry | the: "verbatim lines in the words master (unchanged)" | fix: loader fix 2 (backup.bak-*-pre--fix2); each is now its own entry
-: old: context says logged as the idea, but no master row or combine knob (miss) | the: "?" | fix: knob HMOBIUS1 (+ PUBLIC PMOBIUS1) added to the main combine with its own sim (sim__mobius_compose_); master row NOT added (parent to decide, would be #387)
-: old: no row/knob cited | the:  | fix: mapped to existing #161 magnetic / diamagnetic levitation (knob HLEVBI1, no duplicate row)
-: old: n/a | the: "." | fix: build templates BT-1/BT-2 checked OUT of the combine: 0 catalog items reference them

## Known gaps (not invented)
- 64 t-ids after are not in the words master:,. The verbatim text has to come from the chat.
