# Test brief
Base:. Read STANDING-SCOPE.md, and the assigned dossiers. umask 077. Write only inside your assigned tests/<batch>/ folder. Stop and report after about 35 minutes at a finished test.

Goal: honest, whole-system engineering tests of the latest complete design, on the purpose the owner intended. Earlier tests failed because outputs were typed in, baselines were weak, costs were skipped, or only a fragment was tested.

For each invention:
1. Read the dossier, the key messages, and the full draft or filed design. Look at earlier models only to learn what went wrong; do not reuse their outputs.
2. Define the whole system and the metric that matches the purpose. Test each distinct kept version separately.
3. Baseline: the strongest standard alternative industry actually uses, sized for the same job and given the same optimization effort. Cite public sources for baseline figures. Web searches may use only generic public terms, never the design details.
4. Model with real physics or real computation (conservation laws, established correlations, discrete-event or circuit simulation, executed code). No typed-in gains or multipliers. Validate the model on a known case first and include sanity checks (energy and mass balance, limits).
5. Count all costs on both sides: energy, mass, area, overhead, capital and operating cost where relevant.
6. Inputs table: value, range, source, and whether the, filed, public, or assumed. Sweep assumed inputs. Report the break-even value for the key unknown.
7. Combinations: screen the full day-one set (all dossiers in dossiers/ and private/, including engine 102-104, battery 111/116, fuel 126, reuse and healing, Syldrun control layer) for pieces that physically bear on this system. Model the ones that apply, with their costs. Record which were screened in and why others don't apply, by group. Keep trade-secret detail in a private subfolder.
8. Where a property is unmeasured (new materials, gels), do not invent it. Compute what value it would need to win and say that a bench measurement is required. If no honest model is possible, say so and specify the physical test.
9. Outcome per version in plain words: beats, loses, mixed (where each wins), or depends on an unmeasured property. No single label for a whole invention from a partial test. State what the model leaves out.
10. Save runnable code, inputs, raw outputs, and RESULT.md. Rerun from scratch before finishing.

Writing: plain language, invention names, no PPA codes, no em/en dashes, none of "ok", "not ok", "cleared", "file-ready", "covered", "nothing is missing", "at the ceiling". Nothing filed, sent, paid or published. Never copy credentials.
Report: per version the outcome, key numbers, baseline, break-even, and limits, plus file paths.

Lessons from the pilot (tests/t01):
- Do not handicap the design with limits assumed (minimum sizes, flow layout, pump class) while the baseline is free of them. Report the as-filed case, and also the case where both sides get the same manufacturing limits and layout freedom.
- Where published correlations exist for a feature (offset-strip, louvered, wavy fins, etc.), use them within their valid range instead of only a break-even.
- Test the combined latest design as one system, in addition to separate versions. Include the larger system it sits in when that is where the benefit lies.
- For unmeasured features, give the break-even and say whether published data for similar features reaches it.
- Civilian nuclear and non-weapon defense items are in scope per STANDING-SCOPE.md; screen them on relevance like anything else.
- When assigned a group, build one shared model for the group and report each invention inside it.
- Also write tests/<batch>/SUMMARY.csv: n,name,version,outcome,key_result,baseline,break_even,limits,path
- Do not label a result "beats" when it only matches standard practice or beats a strawman (e.g. a single row of racks). Use "matches standard practice" or compare against the real standard.
- Compare like with like (same system boundary, same maturity of parts on both sides).
- Quality over count. At most three inventions per run.

Lessons from t01-review and t03:
- If a difference is smaller than the model's own validation error or sensitivity spread, call it "about even" rather than beats or loses.
- Lead with the fairest reading of the design. If the description allows two readings, report both and do not headline the worse one.
- If a published correlation's range forces a coarse geometry, say the data doesn't reach that case instead of reporting a large loss.
- Usage is limited. Save each finished version to disk as you go so an interruption loses little. Finish within about 25 minutes.
- Keep trade-secret items (check the vault index) out of non-private RESULT.md and SUMMARY.csv.
- Size each design to the actual load before comparing mass, and cite a real product for any specific power or strength that decides the outcome. Keep each script run under about a minute.
- HyperIDs (dossiers 014, 015): project reminded on. GEM carries the HyperID substance. Consider HyperIDs explicitly in every combination screen and say how they were used. Keep the making method (175) private.

All things rule (project,  "All things remember"). This overrides the looser wording in step 7:
- The t04 and t06 screens used one pasted reason for most items and dropped partners named (LightGate, 4 K quantum computer, security hooks). Never do that.
- Screen both directions: what each of the other inventions adds to this system, and where this system is used inside the other inventions.
- Always include every partner in the dossier's "Works with" line, every other dossier that names this invention, every pairing in the messages, and the standing levers (Syldrun control layer, recapture and reuse loops, engine, battery, fuel, HyperIDs, GEM, crystal, the materials).
- Include items inside catalog dossiers, the candidates in NEW-CANDIDATES.md, and the knobs in the Step 4 registry. Use tests/all-things/ once it exists.
- Model the combinations that can change the result. An item marked in must appear in the model or be listed as "not modeled yet". Listing it as context or "same on both sides" does not count as tested.
- Anything relevant but skipped for time goes to tests/<batch>/COMBOS-OWED.csv (invention, partner, direction, why relevant, source). Never mark it out.
- Each exclusion needs a reason specific to that item or to a small group that truly shares it.
- Report how many combinations were modeled and how many are owed.
- From t08a: do not push every named partner onto COMBOS-OWED. Actually model the closest named partners (at least the ones most likely to change the result) before finishing. Test the mechanism project the owner described, not only the analysis-drafted stand-in.
- Shared map is ready: read tests/all-things/README.md. Run `python3 tests/all-things/lookup.py <n> --all` for partners and mapped catalog items, knobs and materials, and `python3 tests/all-things/lookup.py --check <your batch dir>` before finishing. Fix failures or explain each one in RESULT.md. When a partner you test was owed by an earlier batch (tests/all-things/COMBOS-OWED.csv), model that pairing in your run and list it in tests/<batch>/COMBOS-DONE.csv.
- Wrap every script in 'timeout 120'. Use high-effort runs from now on; medium runs kept needing redos.

Full inclusion rule (project,). The t04-combos run reduced the math system to one negative-exponent format.
- All words: before modeling, read EVERY row in MESSAGE-MAP.csv tagged to the invention and its sibling inventions, plus the surrounding messages in that session and earlier messages on the same ideas back to day one, including card answers and proposals accepted. Do not rely on the dossier's quotes. Write WORDS-USED.csv (id, idea, where modeled or why not).
- All tests: find every earlier test and Step 4 run for the system (dossier "Earlier models" plus a search of). List each in PRIOR-TESTS.csv and rerun the same questions with honest physics.
- Best combos: take the winning and top-ranked combinations from those earlier runs and retest them as candidates. Do not reuse old scores.
- The shared registry in STEP4-SIM-LIBRARY stopped Dec 17. Later knobs live in the individual run folders (for example bundle-10 and bundle-11). Include them.
- Test ideas the owner built together as one system, and search for the best combination and settings. Report the best combination found.
- Never give the baseline the features for free. If a feature is genuinely standard practice, cite where.
- From t12: don't set a baseline identical to the design without a citation, and don't fold distinct combos into one generic switch and count them as retested.
