# 045 Prism-face spacer

## Versions retained

- Nov 18, optional-generated candidate from the new-materials sweep: a thin low-index film behind a prism face so a heat path can sit behind the face without losing the reflection.
- Nov 30, the version: a spacer that protects the prism from interfering light from any outside source.

## Latest complete design

A spacer on or just off the reflecting face of a prism or pillar in the light paths (prism memory, prism routing, light lanes). It keeps outside light, contact and fills off that face. An edge seal keeps dust, liquid, gel and paste out, and an outer light shield blocks other light sources. Tiers as filed: C is a plain spacer frame holding a small gap with an opaque outer shield; M is a spacer layer with a sealed edge and the materials and cooling behind it, so heat can be taken from behind the face; P puts spacer, seal and shield on every prism and pillar face, checked by the sensors and the control layer. Lesser tiers stay options. The crystal-stack edge optics may also carry it (T/33.txt:225).

## What is in the filed text

- Filing of 12/01/2026 (64/209,410), T/32.txt:55-68: Background citing six prism spacer and stray-light references.
- Filing of 12/01/2026 (64/209,410), T/32.txt:112-144: Prism-face spacer 6810 to 6815 and its C, M and P modes.
- Filing of 12/01/2026 (64/209,410), T/32.txt:1600-1615: Parts list.
- Filing of 12/01/2026 (64/209,410), T/32.txt:1620-1630: Optional implementations, including the MgF2 example.
- Filing of 12/01/2026 (64/210,233), T/33.txt:205-225: Edge optics of the crystal stack, which may carry the spacer.
- Filing of 12/12/2026 (64/218,617), T/36.txt:4495-4527: Bill of materials and assembly sequence in the standalone catch-up filing.
- Filing of 12/19/2026 (64/224,716), T/40.txt:4015-4042: Bill of materials and assembly order in the Dec 17 follow-on.
- Filing of 12/21/2026 (64/225,561), T/48.txt:1351-1353: Named among the protected cores.


## Missing or altered

- The filed MgF2 example contradicts the calculation it came from. T/32.txt:1624-1627 says a 0.5 micrometre MgF2 layer on a silica face keeps total internal reflection at 45 degrees. The source model (09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-pool-2026-11-18/newmedia.py:84-93) uses index 1.444 for silica and 1.38 for MgF2, and requires the spacer index to be below the prism index times 0.707. None of the 15 candidates it kept is on silica; MgF2 was kept only on silicon and lithium niobate (results/newmedia.json, NM-B241 to NM-B255). The wrong wording entered in final_rerun.py:32 and doc_pool.py:116.
- That optional section was filed with the drafting note "to accept or reject" (T/32.txt:1623-1624). No answer on record was found on those options, and a question card had been listed.
- The candidate was generated's sweep from the prism and materials requests. the contribution is the light-interference purpose. The edge seal, outer shield and the three modes were written.
- The trade-secret hold was replaced minutes later by the description for filing.
- The Dec 17 follow-on cites FIG. 1 for parts 6810 to 6815 (T/40.txt:4015-4038), but FIG. 1 of that filing is a system overview and none of its drawings shows those numerals. The same table has truncated cells and a misplaced label for 6815.
- The standalone catch-up filing (T/36.txt:4495-4527) lists the parts but has no drawing of them and gives only the C build.
- No dimension, gap size or shield material is stated outside the optional section, and the abstract of T/32 (T/32.txt:1632-1640) does not mention the spacer. T/32 has no claims.
- The Dec 10 private results label TS-M02 as a secret heating and cooling medium composition (04-trade-secrets/trade-secrets-private/PRIVATE-MAX-DEC10/PRIVATE-RESULTS.md:122), which does not match what TS-M02 is.

## Assumed values (not measured)

- Given value: None given.
- Assumed value: The 0.5 micrometre MgF2 layer, the 45-degree face, the behind-index limit of about 1.025, and the 15 candidate film and prism pairs.

## Parts, assembly and drawings

Parts list T/32.txt:1600-1615 and T/36.txt:4503-4519. Assembly T/32.txt:103-108, T/36.txt:4521-4527 and T/40.txt:4039-4042. Drawing FIG. 1.

## Scope note

Read all 6 rows tagged to this entry in the source map, searched all rows for spacer, prism, interference and new mats, and checked ALL-tagged design changes. Quoted 11 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 321), (row 722), (row 766), (row 948), (row 1220). The rest of T/32 is a list of further chain versions that belong to their own inventions.

## Test inputs

- Intended purpose: Keep a prism or pillar face reflecting and free of interfering light while heat can be taken from behind it.
- Metric that matters: Reflection kept at the face, stray light reaching the beam, and thermal resistance through the spacer, at stated wavelength and angle.
- Strongest real-world alternative: A standard air-gapped prism mount and a low-index optical coating.
- Versions to test separately: C gap frame with shield; M spacer layer with seal and cooling behind; P on every face with sensing; each candidate prism and film pair from the Nov 18 sweep.
- Combinations from the full day-one set: The prism light paths, the angle changes, the new materials, and the crystal-stack edge optics (T/33.txt:225). Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-pool-2026-11-18/newmedia.py; 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-pool-2026-11-18/results/newmedia.json; 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/45.py
