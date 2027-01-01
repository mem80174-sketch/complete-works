# Gap cross-check brief
Base. Follow the writing and privacy rules in DOSSIER-BRIEF.md. umask 077. Stop after about 30 minutes at a finished dossier.
Independently check each "Missing or altered" claim in the assigned dossiers. Search all 61 filed texts in with line breaks normalized, using synonyms and drafter wording, and check related dossiers. Confirm the cited message in WORDS-COMPLETE.jsonl says that, and whether held it or kept it sealed (private/059 and other private dossiers).
Correct wrong claims in the dossier. Append each checked claim to audit/GAP-CHECK-<X>.csv with columns: n,name,claim,message_ids,verdict,citation,importance,note
verdict: confirmed missing | altered | partly filed | filed elsewhere | held by choice | came after filing | optional design choice | misread
importance: high (core part of the design absent or altered) | medium | low
Report counts, confirmed high-importance items with citations, and where you stopped.
You can search filings with: python3 -P work/H/idx.py '<regex>' (run from the base folder). Use "optional design choice" only for ideas the analysis originated. Use "altered" when the idea was changed in filing. Put pure drafting defects (wrong cross-reference, missing parts list) under "optional design choice" with note starting "Drafting:".
