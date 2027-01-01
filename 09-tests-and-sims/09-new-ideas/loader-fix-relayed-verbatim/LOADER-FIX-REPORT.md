# Loader fix — '(relayed verbatim)' entries 
Repro (scratch/REPRO-BEFORE.txt): load returned 2,501 entries; – all MISSING; their text (e.g. the SPLITBAY URL) sat inside (33,620 chars). Cause: header regexes required "(verbatim" right after the date; "[tNNNNu]... (relayed verbatim):" and "[-card]... (card answer, verbatim):" matched nothing, so lines were appended to the previous entry.
Change (step4_loader.py, backup step4_loader.py.bak-*-pre-relayed-fix): one added alternative in _load_raw: r'^\[(t\d+u(?:-card)?)\] (.*?)\s*\((?:relayed verbatim|card answer, verbatim)[^)]*\):?(.*)$'.
After (scratch/AFTER.txt): 2,518 entries; 17 new ids (-card, –); 0 ids lost; only text changed (33,620 -> 327 chars, now just its own words).
Per-message check (step4/INCLUSION-PER-MESSAGE-LOADERFIX.json): 2,518 messages; – coverage 0.905–1.0, none flagged; uncovered words are URL fragments, project-tooling's pasted text or chat words.
New sims/aliases: hunger_insitu_325 (the #325 in-place + politics-removed switch); aliases // -> hm_architectures_301 (+ hm_sun_proximity_301, hm_chain_vs_direct_301 for msgs 10-13); /- -> wt_v1_recheck_98; -> debt_path_216. Chat-only (no sim):,.
Registry 378 sims, 0 errors; 41 tests OK (T37 added). needs_sim 0 for all picks/choices (#28 declined) and all idea messages –.
Not touched: row #327 (Syldrun baits, –, another agent's work) has no registry sim yet.
