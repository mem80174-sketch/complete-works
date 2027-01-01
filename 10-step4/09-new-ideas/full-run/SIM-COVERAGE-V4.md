# SIM-COVERAGE — 

 (America/Los_Angeles)

| test | title | the words | sources | result |
|---|---|---|---|---|
| 1 | Echo chamber (high-finesse cavity / light-knot ring) + prism color split + more lights | echo chamber / afterimage;  | Q68, REMPE1992, SQL, TSE2019, VAHL2016, LIGO, HOLO2016 | PASS |
| 2 | Enclosing geometry: shrunken all-in-one crystal cavities around the focus vs reverse; superfluid vs solid crystal | ; "or use my new superfluid | SQL, HOLO2016, COLE2013, HE4SURF | PASS |
| 3 | Electron / particle tracer probes, offset-angle streaks, software back-tracing to the source | "electrons...... bul | SLAC1969, LHC, CHEN2021, CODATA | PASS |
| 4 | Charge-flipping dot capsule as a particle-bunch probe; same / opposite charge ricochet; two-beam and three-body (cue-ball) hits | "fire a dense capsule... "; "trigger an attometer si | LHC, ATLASXS, CMS3JPSI, CHARGEX, CODATA | PASS |
| 5 | Repeat-and-darken (pencil): averaging gain and its limits |  | HOLO2016 | PASS |
| 6 | Weak-value amplification and localization as the real calculate-down tools | ; "amplifier capsule that amplifies"; fade capsule dots | HK2008, DIXON2009, MINFLUX | PASS |
| 7 | Eye tech (#285) and tongue tech as read-out / sensing channels | "."; #285 eye-like sensing; tongue "taste various things which c | TINSLEY2016, MINFLUX | PASS |
| 8 | Planck-scale reach: energy vs black-hole limit; dispersion; holographic noise; tabletop test | - Planck questions and the full stack | CODATA, LHC, FERMI2009, VAS2013, HOLO2016, GQUEST | PASS |
| 9 | The superfluid computing mat (HBM GPU + rack parts + rack + fluid/mat as one unit, power in only) as the in-mat trigger, data-acquisition and reconstruction brain | "?"; " a | CMSL1, ALLEN, DLA, BELLA, CODATA | PASS |
| 10 | The mat as active target AND tracker (measuring happens inside it) |  (two readings kept: "track" = the fluid is the tracker; "rack" = the t45 | UBOONE, LEBC, ALPIDE, HERALD | PASS |
| 11 | HYBRID SENSOR layer: the eye + tongue + nose + ear (+ touch / other sense tech) fused with the fluid-PC mat, as backup where the mat alone is not enough | ; | CMSPF, PICO2017, MULTICH, TINSLEY2016 | PASS |
| 12 | Single-cell organisms and photosynthesis machinery as living sensors / signal amplifiers in the stack (lab-tier biosafety only) |  | WCB, PSYIELD, ENGEL2007, BAYLOR1979, KUCSKO2013, MAGNETO, CRY4 | PASS |
| 13 | Named config TONGUE-IN-MAT HYBRID: the all-in-one tongue sensor built INTO the fluid-PC mat + eye / nose / ear hybrid + single-cell / photosynthesis layer, paired with the best probe of this run | ; | ALPIDE, CMSPF, PICO2017, MULTICH, WCB, PSYIELD | PASS |
| 14 | Micro / single-cell-scale microscope at the focus point as a close-up recorder; record every channel (recording in any way wins) |  | MINFLUX, STED, ERNI2009, CHEN2021, APT, LENSLESS, MINISCOPE | PASS |
| 15 | Pull-up stage: map attometer shifts up to picometer-scale readable signals (echo cavity bounces + weak values + optical lever), chained to the microscope / recorder, mat and hybrid senses | "?" | LIGO, REMPE1992, Q68, HK2008, DIXON2009, SQL, TSE2019, OPTOMECH | PASS |
| 16 | Retrace-and-plot imaging: record many tiny shifts, retrace and plot them into an image / map, including multi-angle tomography, reconstructed in the fluid-PC mat | "?" | GROSS2009, STM1982, CT, CHEN2021, SLAC1969 | PASS |
| 17 | Staged-taper cone bridge probe: a probe that gets smaller in stages (cone) so the tip is tiny while the larger body stays connected; signals (light, plasmons, electrons, phonons, any wave) run down and back up | " | FINK1986, BETZIG1992, STOCKMAN2004, ZHANG2013, STM1982, SLAC1969, CODATA | PASS |
| 18 | Fan-out / multi-beam spread at the cone tip: one beam splitting into many parallel sub-beams / probe shots spread horizontally for wider coverage per shot (sensing and imaging only) | (sensing reading only: ; the weapon framing in the message is set aside, not used) | MSEM, MBMW, MILLIPEDE, BETZIG1992, CT | PASS |

Gaps found and added during the run (live adds): Tests 9-10 (-, the mat re-scored per), 11 (hybrid), 12 (cells / photosynthesis), 13 (tongue-in-mat), 14 (microscope + record everything), 15 (pull-up), 16 (retrace-and-plot), 17 (staged-taper cone bridge), 18 (fan-out / multi-beam spread). Master rows mapped: 428 / 428. Syldrun learning passes: 12 per case, curves non-decreasing.


## V4 max-ceiling loops

| headline | sim | stopped improving because |
|---|---|---|
| shift worst | step4/max_v4.py shift loops | SQL (radiation pressure / mirror mass) |
| shift mid | step4/max_v4.py shift loops | shot noise (light power / bounces) |
| shift best | step4/max_v4.py shift loops | SQL (radiation pressure / mirror mass) |
| structure worst | hbar/q scale | probe energy available inside the mat (eV-class) and the one-atom cone apex (~100 pm) |
| structure mid | hbar/q scale | highest lab-scale accelerator energy reached (7.8 GeV, BELLA 2019) |
| structure best | hbar/q scale | highest built collider energy (LHC 13.6 TeV) |
| Planck time worst | planck_time with N(N-1)/2 pairs | signal grows with arm length squared (R=0.1 m); shot noise per instrument at 2000 W circulating, 15 dB; more instruments (pairs) only divide the time |
| Planck time mid | planck_time with N(N-1)/2 pairs | signal grows with arm length squared (R=5 m); shot noise per instrument at 2000 W circulating, 15 dB; more instruments (pairs) only divide the time |
| Planck time best | planck_time with N(N-1)/2 pairs | signal grows with arm length squared (R=39.06 m); shot noise per instrument at 239000 W circulating, 15 dB; more instruments (pairs) only divide the time |
| catch / SNR | catch channel loop | per-channel efficiencies (needs_measurement) |
