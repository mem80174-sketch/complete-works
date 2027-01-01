# Full max step 4 (GO) — open results, 20 Nov 2026, PT

Mode 600. **Models / pointers, not proof, not lab measurements.** Nothing was filed, sent, paid, or published. Claims drafts v9–v11 were not edited (md5s verified before and after).
Priority: Accuracy > Efficiency > Usage > Speed. Every sim reported here has worst / middle / best cases.

## 0. Scope confirmation (as run)

- **Everything both ways:** one main combine of the inventions and knobs (H1–H7, HS1/HS2, HD1A–HD1M, HC2–HC5, HD7, HAB, HPL1, plus already-modeled inventions including Syldrun in section D of the all-the-things model). Way A = the stack only (public card levers not auto-applied as the answers). Way B = the same the stack plus public/engineering levers as a labelled PUBLIC comparison. optional design options S1–S5 are not applied (historical comparison only).
- **Nuclear both ways:** separate private conceptual run (heat / power / cooling / materials only). Government-sensitive / weapons-relevant items flagged for counsel and not modeled.
- **Secrets and nuclear in the results:** included, with open-file redaction (TS-M01–TS-M10, [REDACTED media A/B], material codes). Unredacted material stays only in `04-trade-secrets/trade-secrets-private` and `06-nuclear/nuclear-private`.
- **Live additions included from the start of this run (the run had not passed simulation execution when they arrived):** HD1M ; Part 1 optics sub-sim (– window; exact wording not on file and not invented); Part 2 second-home-test sub-sim and restated light instructions .
- **,:** not on not invented; marked UNCHECKED/ABSENT in the audit.

## 1. Bandwidth both ways (existing energy model, recomputed)

Unquantified the knobs are in the combine and **add no invented TB/s** (confirmed: the H1–H7 stack equals the full the list numerically). HD1M is one of those flags.

| Stack | worst TB/s | mid TB/s | best TB/s | mid limiter | mid past 2.8? |
|---|---|---|---|---|---|
| baseline (no levers) | 0.403 | 1.712 | 4.997 | link power | no |
| the only (quantified H1–H7 best subset; unquant included, no invented numbers) | 0.445 | 1.973 | 9.994 | link power | no |
| the+public (PUBLIC comparison way) | 1.274 | 5.0 | 19.988 | store feed | yes |
| public only (comparison) | 1.151 | 4.014 | 9.994 | store feed | yes |

Exhaustive on/off of quantified H1–H7 only (128 combinations, reduced grid): **0** clear mid 2.8. Unquantified knobs cannot change that in this model because they have no assigned numeric effect.
Minimum mid-clearing sets (quantified + public levers, reduced grid): smallest size 4, 6 such sets (first 20 listed in the JSON). Mid doubling (5.6) count: 0.

Plain read: the quantified stack alone still does not clear mid 2.8 in this model (mid stays under the public HBM4 2.8 peak). Clearing mid still needs public-direction levers in the comparison way (including wide-and-slow no-SerDes in prior mid-clearing sets). That is a comparison, not an auto-adoption of those public levers as the D-card answers. HD1M / HAB / HPL1 / HD1A–L and the other unquantified knobs are included and still need a proper architecture sim before any new number. Model only — not proof.

## 2. All the things, including Syldrun, in the one main combine

Existing all-the-things model was re-run into this results folder (prism home test, P2 thermal stack, pocket burst, and AI / other applications including Syldrun containment in section D). Tests: 9/9. Historical ALL-the-THINGS-MAX markdown was not overwritten. Details in `ck/allthings_.json`.
Syldrun is in this main combine (section D: AI safety / containment), not a separate combine.

## 3. Software prism / optics sub-sims (Part 1 + Part 2) — INCLUDED

Full writeup and restated light instructions: `OPTICS-HOME-SIMS--2026-11-20.md`. Tests: 12/12.

**Part 1** (– window; exact wording not on file, not invented): ray + wave model of refraction, dispersion into colours, and TIR, with configurable home class-2 / white-LED sources and memory-model (not home) laser plus gas/other emitter. Used as a modeled check of the optical memory ideas and the first home test. HD1M magnifying glass is modeled as a concentrator that does **not** add total energy. Plasma was not added as a source, because those two messages’ exact words are not on file.

**Part 2** (verbatim on file): 45-90-45 TIR + controlled release when a water drop or TS-M01 paste contacts the slanted face, including frustrated-TIR if a residual air gap remains.

| Case | BK7 + class-2 red, air R / mode | water-drop T / mode | TS-M01 paste T / mode | water-prism vs water R |
|---|---|---|---|---|
| worst (assumed contact gap 2.0 µm) | R=1.0 TIR | T=0.0 still_held | T=0.0 still_held | R=0.2567 released |
| mid (assumed contact gap 0.2 µm) | R=1.0 TIR | T=0.2246 released | T=0.2271 released | R=0.2567 released |
| best (assumed contact gap 0.0 µm) | R=1.0 TIR | T=0.9887 released | T=0.9997 released | R=0.0 released |

Plain read: air behind the slanted face holds the bounce. Intimate contact with water or TS-M01 paste releases it (best). A leftover air gap (worst, 2 µm in the model) can keep the bounce from releasing — so if a home try 'does not work,' poor contact is a modeled reason. A water-filled prism cannot do this bounce-against-water demo. Modeled, not lab.

### Light instructions (asked for these again)

HOME LIGHT INSTRUCTIONS (restated for ; same safety rules as the earlier home-test writeup).
Modeled demo of the idea — not a lab measurement, not a data-rate test.

1. Use class-2 laser pointers only (typically under 1 mW). Safe colours already in the model: red about 650 nm, and/or green about 532 nm. A phone white LED shining through a narrow slit is the colour-spread source. Do not use class 3 or stronger lasers at home. Memory-model lasers and gas/other emitter are for the software model only — not home instructions.

2. Never point any beam at eyes, faces, skin at close range, pets, windows toward a street, vehicles, or aircraft. Watch reflections off the prism, glass, and screens. If anyone might walk into the beam, do not run it.

3. SECOND HOME TEST (the one  asked to software-sim): a 45-90-45 right-angle prism (glass or acrylic). Send a class-2 pointer into one of the legs so the beam hits the long slanted face from the inside at about 45 degrees.
   - Air behind that slanted face: the beam should bounce (total internal reflection). You should see the bounce, not a bright beam leaving that face.
   - Then put a drop of water on the outside of that same slanted face (household water is enough to try it). The bounce should weaken and the beam should escape into or through the drop — that is the controlled release. The TS-M01 paste can be used the same way in the model; water is the easier first try.
   - A leftover air gap (poor contact, dirty face, or a bubble) can keep the bounce going; the model treats that as frustrated TIR / a leaky gap, worst case.

4. FIRST HOME TEST (colour split): a 60-degree prism (or the same prism used on a colour-spread path), phone white LED through a narrow slit, a screen about 2 m away. Red + green class-2 pointers also show two colours, but white + slit shows a spread. This shows dispersion, not data rates.

5. A water-filled thin-wall box used as a prism cannot show this TIR bounce against water (the critical angle is near 88 degrees). Use a glass or acrylic 45-90-45 for the bounce-and-release test.

6. Optional: a magnifying glass (/ HD1M) can focus the already-existing beam to a smaller spot. It does not add energy. Keep the focused spot off eyes and skin.

7. If you think you may already have something that works: try the second test first with a class-2 pointer and a drop of water on a 45-90-45 prism, following the rules above. The software results are a modeled check of that same setup, not a substitute for what you see, and not proof of a data-rate.

8. This shows the ideas. It is not a bandwidth measurement and not a lab certification.

## 4. Nuclear both ways (conceptual, private) — included, redacted here

Private results:.
Open note only: conceptual heat / power / cooling / materials; public/generic vs with-the enablers; no core / fuel / enrichment / device / weapons modeling. Flags for counsel are in the private file. New knobs such as HD1M / HAB / HPL1 are conceptual add-ins only on that track and invent no nuclear numbers.

## 5. Trade secrets — included, redacted here

Open results use TS-M01–TS-M10 and [REDACTED media A/B] only. The second home test uses TS-M01 paste as in the earlier open allthings model (index is a prior-model assumption, not a new measurement). Unredacted catalog and any private result notes stay in `04-trade-secrets/trade-secrets-private` (see also `-step4-private/` if present). Making/growth methods are not written in this open file.

## 6. Verbatim inclusion audit

Units checked: **1751**. Inventions-master rows checked: **77**. Live t-ids parsed: **433**.
Absent / not invented / UNCHECKED:,.
Status counts (programmatic; lexical maps are not a proof that a sim does what noted; recent GO / HD1M / home-test messages were mapped by hand):

| Status | Count |
|---|---|
| QUESTION OR CHAT ONLY | 799 |
| MAPPED WEAK / NEEDS HAND | 752 |
| MAPPED | 186 |
| ALREADY CORRECT | 7 |
| NO SIM NEEDED | 4 |
| ADDED | 2 |
| INSTRUCTION / GO | 1 |

Master item 77 (HD1M) and the second home test are in the main combine. Full verbatim matrix is private (mode 600) at `audit/INCLUSION-MATRIX--FULL-PRIVATE.csv`. Open redacted matrix (no verbatim column): `INCLUSION-MATRIX--OPEN-REDACTED.csv`.

## 7. Guardrails

- Claims md5s: v9 66a68b41822707b683d1d50b45e4b952, v10 1db53e092f737cdc07fc9c4b201daad5, v11 bf97ece11552815f8a1fc79c07d5f85e (unchanged).
- Files 600 / folders 700, umask 077. Historical MAX files were not overwritten.
- No invented TB/s for unquantified knobs. No perpetual-motion claims. Focusing / TIR release concentrate or redirect existing energy.
- Nothing filed, sent, or paid.

## Addendum — HDF1 (20 Nov 2026)

Verbatim: "Include diffraction I'm step4 too"

the knob **HDF1** is in the default combine (`needs_sim=True`; no invented TB/s). Core mid-2.8 raw-peak solving score (judgment only): **1**. Diffraction spreads or splits light by wavelength via interference, not refraction; it does not add total energy and does not crush mid 2.8 as raw peak.

Folded into optics Part 1 as an alternative colour-split (first-order grating equation). In this model, a DVD-style 0.74 µm public-example pitch at normal incidence gives a first-order spread of about 838 mm at 2 m (resolved vs 7 mm modeled blur) in worst, mid, and best; that is a modelled idea-demo, not a lab measurement or a data-rate. See `OPTICS-HOME-SIMS--2026-11-20.md` and `HDF1-SOLVING-SCORE-2026-11-20.md`. Inclusion audit re-run: 1752 units, 78 master rows; and item 78 covered. – were not on file and were not invented.

