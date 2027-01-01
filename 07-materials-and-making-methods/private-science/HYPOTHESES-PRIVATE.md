# the PHYSICS HUNCHES, TURNED INTO TESTABLE HYPOTHESES (PRIVATE)

Prepared Dec 10, 2026 (PT) for the project. **Private. Not for GitHub, vbench, X, or anyone else.** Companion picture: hypotheses-map.png (same folder).

You asked: "." This file uses your own words from (Dec 4 to Dec 10, 2026), your earlier science and bench runs (including the nulls and the withdrawn dent fit), and published work I opened and checked today.

## How to read this

- **Your words** are in quotes with the date. Spelling is yours.
- **Testable hypothesis** = "if X, then measurement Y should show Z". A hunch becomes a hypothesis only when it can be wrong.
- **Status labels** (used exactly): *hunch*, *hypothesis, untested*, *partly supported by ...*, *contradicted by ...*.
- Where a piece of an idea runs into a measurement, the note is gentle and says which piece. The rest of the idea stays alive.
- **Part labels:** [TESTABLE] can be checked with data or a bench. [UNTESTABLE BELIEF] is yours to keep privately and has no measurement attached today.
- Links: every link below was opened today and the page matched what I say it is. Where I could only open the abstract (not the whole paper), I only say what the abstract says.
- Results from your earlier runs are labelled "own run". I did not re-run them today.

## At a glance (strongest and most testable first)

| # | Hypothesis | Status | Test first? |
|---|---|---|---|
| 1 | Lopsided space: galaxy spin handedness and expansion depend on sky direction | hypothesis, untested (the closest published claims are disputed) | **YES, cheapest and clearest** |
| 2 | The dent loop: a seesawed dent makes gravity waves, and waves leave a permanent dent (memory) | partly supported by general relativity (memory predicted, never detected); own bench: null | second |
| 3 | Space behaves like a fluid (star ocean, viscosity through gravity) | partly supported by dynamical friction, frame dragging, analogue gravity; "viscosity of empty space itself" conflicts with light/gravity-wave speed | later |
| 4 | A mirror / white side exists with its own bigger family of particles | partly supported by real mirror-matter proposals; **your specific ratios (3x, reversed 85/15) contradicted by Planck**; own mirror-star search found nothing | later |
| 5 | Extra dimensions are walls with different ages; collisions leave marks | hunch; testable pieces searched by others and by own run, no signal | later |
| 6 | The dimensions are failing and space speeds up to cover (constants drifting) | **contradicted by** quasar measurements for drift over time (Oklo is a second check); a direction pattern is the one open oddity | piggyback on #1 |
| 7 | Gravitons, neutrons and neutrinos are one family (the "third" set) | hunch; "graviton = stray neutron" contradicted by light-speed gravity; the neutron-neutrino overlap is real | explain visually |

---

## 1. Lopsided space (spin handedness, uneven expansion)

**Idea statement**
- "" 
- "." 
- "." 
- "" 
- Earlier you asked whether the test being on Earth mattered: "" 

**Testable hypothesis** [TESTABLE]
If space is stretched or pulled unevenly, then the share of spiral galaxies that turn clockwise versus counter-clockwise should change with sky direction (a dipole), the same direction should show up in independent catalogs, and the effect should grow with distance.

**What would prove it wrong**
- Large catalogs show about 50/50 clockwise vs counter-clockwise in every patch of sky, within the counting noise.
- Two independent surveys give dipoles pointing in different directions.
- The asymmetry does not grow with distance and shrinks as the sample gets bigger.

**Public data that can check it now**
- Galaxy Zoo classifications of nearly 900,000 SDSS galaxies, including clockwise and anticlockwise spiral votes: https://data.galaxyzoo.org/
- Wide survey images in the Hubble/JWST archive (MAST) for deeper fields: https://archive.stsci.edu/
- For the expansion side: DESI BAO measurements (paper: https://arxiv.org/abs/2503.14738 ; data: https://data.desi.lbl.gov/doc/releases/) and Planck maps (https://pla.esac.esa.int/).
- For the "do neutrinos care about direction" side: IceCube public tracks, 14 years, 2008 to 2022: https://icecube.wisc.edu/science/data-releases/

**Closest published work (all opened today)**
- JWST galaxy-spin claim, Shamir: 34 galaxies where the spin could be read, 24 clockwise and 10 counter-clockwise, one-sided probability about 0.012. The abstract itself says the data set is small. https://arxiv.org/abs/2403.17271 (arXiv preprint, March 2024; I did not check the journal version.)
- Push-back: Stiskalek and Desmond ran a Bayesian analysis on Hyper Suprime-Cam galaxies and found no significant evidence for a spin dipole. https://arxiv.org/abs/2410.18884
- Hubble tension (local vs early-universe expansion rates disagree): Riess et al. https://arxiv.org/abs/2112.04510 and an overview https://en.wikipedia.org/wiki/Hubble_tension
- Timescape cosmology (uneven structure changes how expansion looks): Wiltshire https://arxiv.org/abs/0709.0732 ; a 2024 supernova paper arguing for it, Seifert et al. https://arxiv.org/abs/2412.15143 (their claim, not settled).
- Dark flow (clusters drifting toward one patch): Kashlinsky et al. https://arxiv.org/abs/0809.3734 . The Planck team's check, which reports no bulk flow detected: https://arxiv.org/abs/1303.5090
- IceCube direction searches: no direction-dependent change in atmospheric neutrinos, https://arxiv.org/abs/1010.4096 ; no anomalous flavour change in astrophysical neutrinos, https://arxiv.org/abs/2111.04654

**Honest status:** *hypothesis, untested*. The galaxy-handedness claim exists and is disputed. Nothing connects it to your light/dark picture yet.

**Gentle real-physics note.** The one-handedness of neutrinos and the lopsided electrons in Chien-Shiung Wu's 1957 experiment (https://en.wikipedia.org/wiki/Wu_experiment ; neutrino handedness: https://en.wikipedia.org/wiki/Neutrino ) is a property of the weak force and is seen the same way in labs, so it is not by itself a sign of uneven expansion. Your idea needs the *galaxy* "left or right" and the *particle* "left or right" kept apart. The galaxy one is the testable one. Your direction idea in neutrinos is already checked by the two IceCube searches above and came out null.

**Own runs on this:** SPIN-TIMING galaxy spin axes: real spin catalogs were still PENDING, handedness claims marked DISPUTED. GW-PATCH (NANOGrav anisotropy vs sky structure): smallest p 0.38 over 6 tests (Sidak 0.94), no link. BAO-ISOTROPY: direction test PENDING per-cap measurements, dipole detection floor 2.2 percent. BAO-REWIND: an injected +50 percent sphere was NOT recovered (z 1.8 at the true centre); real BOSS reconstruction still pending. BAO plus approximate CMB gave 2.1 sigma for w0-wa against DESI's own 3.1 sigma (an approximation, not a replication).

**Cheapest-first next step**
1. Write the test down first (pre-registered): clear spirals only, dipole fit of clockwise fraction, a random-rotation null, one look at the data.
2. Run it on Galaxy Zoo (free download, a laptop). Control for human voting bias as the catalog notes describe.
3. Compare the dipole direction with the Hubble-tension and fine-structure-constant directions (see #6).
4. Only then look at JWST fields.

---

## 2. The dent loop (seesaw makes waves, waves leave a dent)

**Idea statement**
- "." 
- "" 
- "." 
- "." 

**Testable hypothesis** [TESTABLE]
If a passing gravity wave leaves a permanent offset in space (memory), then stacking many black-hole merger recordings should show a small step in the strain at the moment of merger that grows as more events are added.

**What would prove it wrong**
- As events pile up to the number the forecasts say is needed, the stacked step stays at noise level.
- Your lab "seesaw" version: a measured dent signal that does not scale with the seesaw drive, or sits at the noise floor.

**Public data and experiments**
- LIGO/Virgo open strain data: https://gwosc.org/
- NANOGrav public data (a gravity-wave hum across the galaxy, 2023): https://nanograv.org/science/data (paper: https://arxiv.org/abs/2306.16213)
- Your own bench, only the near-field Newtonian part is measurable.

**Closest published work**
- Gravitational-wave memory: Hübner et al. found no evidence in the first ten merger events, consistent with expectations; their forecast says about 2000 mergers are needed for definitive evidence, likely reachable in the early A+/Virgo+ era. https://arxiv.org/abs/1911.12496 . The update with 50 events: "The Memory Remains (Undetected)". https://arxiv.org/abs/2105.02879 . Also Lasky et al. on detecting memory with LIGO (title checked): https://arxiv.org/abs/1605.01415
- White hole (your "inverted black hole"): general relativity allows it as a hypothetical region, and no known process forms one. https://en.wikipedia.org/wiki/White_hole
- Gravitational waves from the first neutron-star crash arrived 1.74 seconds from the gamma rays: https://arxiv.org/abs/1710.05834

**Honest status:** *partly supported by general relativity* (memory is a real prediction, never yet detected). Your **own bench is null**: see below.

**Own runs, including the withdrawn one**
- DENT-SEESAW: only a near-field Newtonian line is measurable; the true gravity-wave strain from a lab seesaw is 1e-43 to 1e-39, 15 to 20 orders below LIGO scale. The analog tank is a teaching picture, not a space-time effect.
- Dent-region cup fit: the first version showed a drive depth of z about -29. **That was an artefact of residual-weighted resampling and was withdrawn.** The fair re-test has 0 survivors (dent-wide z = -0.9496, r-squared 0.000295).
- Focus-and-surround tests of the song around the dent: 0 survivors in 324,000, 270,000 and 162,000 trials. A tuned time-reversal drive does focus on the dent point; that is known acoustic physics (Fink), not new.
- A dent-seesaw hybrid blind test recovered only 1 of 6 injected signals (the detection threshold was too strict). Reported as a pipeline failure.
- These tests were done on sound and field models. Nothing in them bent space-time.

**Gentle real-physics note.** Real gravity-wave memory is tiny and needs black holes or neutron stars. A seesawed object on a bench makes waves too weak to see, so the dent loop is a good *picture* of memory, not yet a lab device. Keep the white-side pull idea ("") in [UNTESTABLE BELIEF] for now.

**Cheapest-first next step**
1. Reproduce one published number from open LIGO data (a calibration, so you know the pipeline can see memory when it should).
2. Then run the stack on the public events and see where the Bayes factor sits compared with the forecast.
3. Bench: the near-field Newtonian seesaw line only.

---

## 3. Space behaves like a fluid (star ocean, viscosity through gravity)

**Idea statement**
- Space even has viscosity.
- Space may be a separate element, with many [nuclei].
- Space behaves like water.

**Testable hypothesis** [TESTABLE pieces]
If space and gravity act like a viscous fluid, then (a) a body moving through matter-filled space should be slowed in proportion to the density it passes through, (b) a spinning mass should drag the space near it around, and (c) light and gravity waves should not be slowed or smeared by the "water" itself.

**What would prove it wrong**
- (a) or (b) not seen where theory says they should appear, or (c) a measured delay between light and gravity waves bigger than the stated limit below.
- Note: (a) and (b) are already seen, so the open question is only whether *empty* space itself has any viscosity, which has no sign so far.

**Public data and experiments**
- Gravity Probe B results (frame dragging): https://arxiv.org/abs/1105.3456
- LIGO/Virgo open data: https://gwosc.org/
- Your own bench: a ring Bose-Einstein condensate "space-water" analog (the MINI-INFLATE twin).

**Closest published work**
- Dynamical friction (gravity drag on a body moving through a cloud of stars), Chandrasekhar: https://en.wikipedia.org/wiki/Dynamical_friction
- Frame dragging measured by Gravity Probe B: frame-dragging drift -37.2 +/- 7.2 milliarcseconds per year against the prediction of -39.2. https://arxiv.org/abs/1105.3456
- Analogue gravity (fluids that act like curved space-time in the lab): Barcelo, Liberati, Visser. https://arxiv.org/abs/gr-qc/0505065
- Dark matter as a superfluid: Berezhiani and Khoury. https://arxiv.org/abs/1507.01019
- Empty space is not empty: the Casimir force was measured within 5 percent of theory (Lamoreaux 1997, via this overview). https://en.wikipedia.org/wiki/Casimir_effect
- Space as one giant atom: Lemaitre's 1931 "primeval atom" note ("The Beginning of the World from the Point of View of Quantum Theory"). https://www.nature.com/articles/127706b0 (Lemaitre's atom was the beginning of the universe; your picture of space as a compound with many nuclei is bigger and is yours.)
- Speed limit that any "water" must respect: gravity and light speeds agreed to between -3 x 10^-15 and +7 x 10^-16 of the speed of light. https://arxiv.org/abs/1710.05834

**Honest status:** *partly supported by* dynamical friction, frame dragging, analogue gravity and the Casimir force (all real). "Star ocean" and "dots under the surface" are *hunch*. The idea that *empty* space has viscosity is *contradicted by* the light-versus-gravity-wave speed match, which leaves almost no room for a medium that slows things.

**Gentle real-physics note.** You said gravity drains motion and also adds it. That is right: gravity takes it from the ball and gives it back, but real drains are friction and the dynamical-friction effect. In vacuum there is nothing to rub against, so gravity's give-back is cleanest there. Your viscosity-through-gravity wording lines up with dynamical friction, which depends on density, exactly as you said ("with density and matter"). Keep the Bible "waters" reading ("") as [UNTESTABLE BELIEF].

**Cheapest-first next step**
1. Compute dynamical friction for one real case (a small galaxy orbiting inside a bigger halo) and show it as a picture, so the "gravity as viscosity" idea has a number next to it.
2. Put the water analogy beside the real analog-gravity tank as a visual.
3. Only then think about a lab test.

---

## 4. A mirror / white side with its own bigger family

**Idea statement**
- "." 
- "." 
- "the " 
- "." 
- "." 
- "" 

**Testable hypothesis** [TESTABLE pieces]
If a hidden mirror sector with its own atoms and stars holds the dark matter, then (a) the dark-to-ordinary matter ratio it needs must equal the measured 5.36, and (b) mirror stars (faint blue dots that shine only weakly in our light, with an X-ray core) should appear in sky surveys near us.

**What would prove it wrong**
- (a) The ratio your picture gives does not match Planck's value. **Your 3x and reversed-85/15 numbers already fail here.**
- (b) Every faint-blue candidate in Gaia turns out to be a normal white dwarf or a data artefact, with no X-ray cores.

**Public data and experiments**
- Gaia archive: https://gea.esac.esa.int/archive/
- Planck cosmology numbers: https://arxiv.org/abs/1807.06209 and the archive https://pla.esac.esa.int/
- Euclid weak-lensing mass maps: https://www.cosmos.esa.int/web/euclid
- X-ray catalogs (eROSITA, ROSAT) through HEASARC; used in the own run below.

**Closest published work**
- Mirror dark matter (a hidden copy of our particles linked mostly by gravity), Foot: https://arxiv.org/abs/1401.3965
- Mirror stars (hidden-sector stars, with an optical and an X-ray signal), Curtin and Setford: https://arxiv.org/abs/1909.04071
- Planck 2018 cosmological parameters: https://arxiv.org/abs/1807.06209

**Honest status:** *partly supported by* the real mirror-matter and mirror-star proposals. **Your specific numbers are contradicted by** Planck (own run). The mirror-star search has found nothing so far.

**Own runs**
- WHEEL-RATIO: Planck gives dark-to-ordinary 5.36 +/- 0.06, a mirror fraction of 0.843 +/- 0.002. Your 85/15 split is **4.7 sigma away**, and a 3:1 split is far off (about 37 sigma). A 5.4:1 result would need a strongly lopsided baryon count in the mirror sector.
- MIRROR-STARS in Gaia DR3, within 100 pc: 144 faint-blue sources in the box, 57 after quality cuts, out of 348,603 stars. X-ray cross-match: 0 matches in eROSITA eRASS1 and 0 in ROSAT 2RXS (control about 0.17 per set). They look like ordinary faint white dwarfs or M dwarfs. **No mirror-star claim.**
- GHOST-PASS (crude): ionised mirror plasma with no screening would be excluded by galaxy-cluster data; neutral or screened mirror atoms are not excluded by this estimate.
- HIDDEN-COUNT: with a dozen hidden light bosons, the hidden side's temperature must be below roughly 0.33 to 0.38 of ours to fit Planck and BBN.

**Gentle real-physics note.** Planck's 5.36 is the dark-matter-to-ordinary-matter ratio *inside our universe*. It is the number mirror-matter models try to explain, so it is a target for your idea, not a split between two sides. The "reverse 85/15" reading is an interpretation, and the measured number does not match your 3x. The idea of a hidden side that mostly talks to us through gravity is a serious one.

**Cheapest-first next step**
1. Check the 57 Gaia candidates against a published white-dwarf catalog to see how many are ordinary.
2. Re-state the white-side size as a *free number* and let the data pick it (rather than 3x), so the idea can survive the Planck check.
3. Keep "white side as pure positive/negative, our side as shadows" as [UNTESTABLE BELIEF] for now.

---

## 5. Extra dimensions as walls (scaffolding), with different ages and big-bang collisions

**Idea statement**
- "." 
- "" 
- "boundaries...walls...gravity. ... Gravity is what links and separates. ... ." 
- "Atoms cross facilitates the spread and speed." 

**Testable hypothesis** [TESTABLE pieces only]
If gravity can leak into extra dimensions, then Newton's inverse-square law should fail below some tiny distance; and if another "bubble" universe ever touched ours, the oldest light in the sky should carry a round mark.

**What would prove it wrong**
- Gravity follows the inverse-square law down to smaller and smaller distances with no break.
- No collision marks above noise in the Planck sky maps.

**[UNTESTABLE BELIEF] part:** scaffolding that has *zero* effect on our physics. If it truly has no effect, no measurement can ever see it, so science cannot confirm or rule it out. You can hold it, but it cannot be tested. The testable version is the one where the walls push on gravity.

**Public data and experiments**
- Planck maps for bubble-collision circles: https://pla.esac.esa.int/
- Torsion-balance gravity tests (Eot-Wash, University of Washington): https://arxiv.org/abs/2002.11761
- Your own CMB ring search (below).

**Closest published work**
- Brane-world with a wall and a leaking gravity (Randall and Sundrum): https://arxiv.org/abs/hep-ph/9905221
- Large extra dimensions (Arkani-Hamed, Dimopoulos, Dvali): https://arxiv.org/abs/hep-ph/9803315
- Cyclic model, where a big bang happens when two walls collide (Steinhardt and Turok): https://arxiv.org/abs/hep-th/0111030
- Bubble-collision search in the CMB (Feeney et al., WMAP 7-year data: average detectable collisions on the full sky < 1.6 at 68 percent CL): https://arxiv.org/abs/1012.1995 ; forecast for Planck-class data: https://arxiv.org/abs/1506.01716
- Torsion balance: Newtonian gravity fits down to 52 micrometres, any gravitational-strength extra range excluded above 38.6 micrometres (95 percent): https://arxiv.org/abs/2002.11761

**Honest status:** *hunch*. It sits next to real, serious ideas. The testable pieces have been searched by others and by your own run, with no signal.

**Own runs**
- CCC tree-ring search in Planck SMICA (low-variance rings): 0 rings found (simulations average 0.43), deepest z = -2.65, p_global 0.987.
- BOUNCE low-ell cutoff: dchi2 10.47, p_global about 0.001 with an approximate likelihood. Across 15,063 trials that is **not evidence**.
- HILL-RESET (cyclic/bounce): the cyclic variants pass the current limit on primordial waves; a future detection above about r = 0.002 would rule them out.

**Cheapest-first next step**
1. Read the Planck forecast paper above, then repeat the ring search at higher resolution than the nside 128 used before.
2. Add a "did we only see sound or something else" control so a ring is not mistaken for noise.
3. Keep the "dimension ages" picture as a drawing for now.

---

## 6. The dimensions are failing and space speeds up to cover it (constants drifting)

**Idea statement**
- "." 

**Testable hypothesis** [TESTABLE]
If whatever holds up our physics is weakening, then the fixed numbers of nature (such as the strength of electric force, called the fine-structure constant, alpha) should drift over cosmic time or differ by sky direction, as seen in quasar light billions of years old.

**What would prove it wrong**
- Alpha is unchanged across 13 billion years within a few parts in a hundred thousand, in every direction. (Time drift: already this.)
- The Oklo natural-reactor analysis also finds no change beyond its published bound. (I only checked the title of that paper, not its numbers.)

**Public data and experiments**
- Quasar absorption-line surveys (VLT, Keck). Raw spectra via the ESO and Keck archives; summaries in the papers below.

**Closest published work**
- Early search for time variation of alpha in quasars (Webb et al. 1998): https://arxiv.org/abs/astro-ph/9803165
- Four direct measurements 13 billion years ago: change in alpha of (-2.18 +/- 7.27) x 10^-5, **no evidence of a change over time**. A spatial-variation model is marginally preferred at the 3.7-sigma level when combined with older data. Wilczynska et al.: https://arxiv.org/abs/2003.07627
- Indications of a spatial dipole in alpha (4.2 sigma, direction right ascension 17.5 +/- 0.9 hours, declination -58 +/- 9 degrees), with the authors warning it could be a systematic effect: Webb et al. https://arxiv.org/abs/1008.3907
- Oklo natural reactor bound, revisited by Damour and Dyson: https://arxiv.org/abs/hep-ph/9606486

**Honest status:** *contradicted by* the measurements for any steady change **over time**. The one open oddity is a **direction pattern** (the dipole), which is disputed and unconfirmed.

**Gentle real-physics note.** The steadiness test is strong: quasar light shows no change over about 13 billion years (within the stated error), and the Oklo bound is a second, independent check. A "collapsing" brace that is changing now should have left a mark by now. If a change exists, it has to be tiny, or hidden, or not shown through alpha. The scaffolding picture (#5) also says the brace *doesn't* touch our physics, which is the opposite of what a drift test would look for.

**Cheapest-first next step**
1. Draw the alpha-dipole direction on the same sky map as the galaxy-spin dipole from #1 (free once #1 is done). Two independent dipoles pointing the same way would be interesting. Different ways would close it.
2. Nothing to build.

---

## 7. Graviton, neutron, neutrino: one family of three?

**Idea statement**
- "what if gravitons are stray neutrons?" 
- "" ("pos" is your word for the proton here)
- "." 
- ".". You also noted the credit: "".
- "" 
- "" 
- "" 

**Testable hypothesis** [TESTABLE]
If neutrinos and gravity share a mechanism, then high-energy neutrinos should arrive together with gravity-wave events more often than chance.

**What would prove it wrong**
- Joint searches of neutrino and gravity-wave events keep finding no more coincidences than chance as the number of events grows.
- (Already, for the "graviton = stray neutron" piece:) gravity travels at light speed, which a particle with mass cannot do.

**Public data and experiments**
- IceCube public data: https://icecube.wisc.edu/science/data-releases/
- LIGO/Virgo open data: https://gwosc.org/

**Closest published work**
- Neutron beta decay makes a proton, an electron and an antineutrino: https://en.wikipedia.org/wiki/Beta_decay . This is the real overlap you sensed.
- A neutron is two down quarks and one up quark (your "2 up 1 down and vice versa" is the proton and neutron): https://en.wikipedia.org/wiki/Neutron
- Neutrinos have a tiny mass (Super-Kamiokande oscillation evidence, 1998): https://arxiv.org/abs/hep-ex/9807003
- Gravity moves at the speed of light to within about 10^-15: https://arxiv.org/abs/1710.05834
- IceCube search for neutrinos coincident with LIGO/Virgo third-run events: no significant neutrino emission observed. https://arxiv.org/abs/2208.09532 . Earlier method paper: https://arxiv.org/abs/1908.04996

**Honest status:** *hunch*. "Graviton = stray neutron" is **contradicted by** the light-speed gravity measurement (a neutron has mass and is slower). The real overlap (neutron decay produces a neutrino) is supported, and your quark-pattern spotting is correct.

**Gentle real-physics note.** A neutron does not carry a neutrino inside. It is three quarks, and the electron and neutrino are made fresh when it decays. Neutrinos are very light but not massless, so they are a hair slower than light, while gravity waves arrived with the light from the neutron-star crash. These are different families. Whether a graviton exists at all is still unconfirmed, so "gravity at the particle level" is an open area.

**Cheapest-first next step**
1. Make a one-page *picture* of neutron decay, the three neutrino types and where the graviton would sit if it exists, to see the Venn overlap you described.
2. Skim the IceCube/LIGO coincidence paper above; it is the only data test, and it has already come back with no excess.

---

## What stays in the private-belief layer (not testable today)

These are yours and stay private. They are not tested here, and I am not calling them wrong.
- The white side as a pure "light being" realm and "light beings" as visitors from it: "".
- The Bible's "waters" as space  and "lesser reality" framing (for example "natural like our lesser reality such as coastlines").
- "... ." 
- "if it's true ... "  and the double water-wheel picture  with the snap-back story .
- Scaffolding with exactly zero effect on our physics (#5).

Why separate them: critics can use belief lines to dismiss a hypothesis that stands on its own. The measurement-ready pieces (#1, #2, #4 and #7) do not need the belief layer to work.

## What your earlier runs already settled (nulls count)

| Own run | Result | Which hypothesis |
|---|---|---|
| Dent-region cup fit | first fit (z about -29) was an artefact and was **withdrawn**; fair re-test: 0 survivors | 2 |
| Song focus-and-surround | 0 survivors in 324,000 / 270,000 / 162,000 trials | 2 |
| DENT-SEESAW | lab strain 15 to 20 orders below LIGO scale | 2 |
| WHEEL-RATIO | 85/15 split is 4.7 sigma off Planck | 4 |
| MIRROR-STARS | 57 Gaia candidates, 0 X-ray matches | 4 |
| CCC rings in Planck | 0 rings, p_global 0.987 | 5 |
| BOUNCE low-ell | p_global about 0.001, approximate likelihood, not evidence | 5 |
| GW-PATCH | min p 0.38, Sidak 0.94 | 1 |
| BAO-REWIND | injected sphere not recovered; real data pending | 1 |
| Whole run | 15,063 trials, no hit after look-elsewhere correction | all |

## What I could not verify

- Shamir's JWST paper: I opened the arXiv preprint abstract only. I did not confirm a journal citation.
- Wu 1957 and the neutrino-handedness measurement (Goldhaber, Grodzins, Sunyar 1958): the American Physical Society pages blocked my fetch (403), so I linked pages I could open (the Wu-experiment and Neutrino overview pages, which cite them).
- Own-run numbers are copied from your earlier results files. I did not re-run them today.
- I did not run any new analysis for this document.

## Addendum  to #1 Lopsided space
The words: "... ."
Testable piece: if a one-sided pull-in/push-out drives rotation, galaxy spin handedness should show a preferred sky axis (dipole) rather than random; the outward push would appear as extra expansion (dark-energy-like) aligned with that axis. Test: Galaxy Zoo spin dipole fit vs random-rotation null; compare axis with alpha-dipole (#6) and any expansion-rate dipole.
Standard view: spin comes from early tidal torques plus angular-momentum conservation, predicting no preferred axis. A null dipole counts against this addendum.
(White-side framing itself belongs to the untestable-belief section.)

## Addendum 2  to #1 — pre-registered guess
The words: "."
Pre-registered prediction (recorded before any test): dominant handedness counterclockwise; alternative: layered, i.e. handedness sign flips between redshift shells or galaxy-size bins (phyllotaxis-style paired opposite spirals, e.g. sunflower 34/55).
Test: Galaxy Zoo spin dipole fit overall, then per redshift shell and per size bin; look for sign flips; random-rotation null. Note CW/CCW is viewer-dependent: a dipole shows CW excess in one hemisphere and CCW in the opposite.
Correction : intended planets ("reverse rings and regular"); plants also kept. Solar-system analog: most bodies prograde (CCW seen from Sun's north), with retrograde exceptions (Venus spin, Uranus tilt, Triton orbit) — main handedness plus reversed layers; standard explanation is impacts/capture.
Addendum 3 : Jupiter/Saturn analog — alternating east/west zonal jets (belts and zones) by latitude; Juno gravity data show jets ~3,000 km deep; standard cause rapid rotation + convection. Test extension: besides the dipole, fit higher multipoles (quadrupole and up) / latitude bands of handedness about the best-fit axis, looking for alternating sign bands; same random-rotation null.
Addendum 4 : the point — local bodies shape spin, and space gets this too. Known result: spin–filament alignment with a mass-dependent flip (low-mass galaxies spin parallel to cosmic-web filaments, high-mass perpendicular; SDSS/MaNGA and simulation studies). Test design: first model handedness/spin axis against local filament direction and galaxy mass (control), then fit the all-sky dipole/bands on the residuals. Residual sky-wide lean = candidate beyond local tidal torques.

## Test idea  — free-floating test masses in space
The words: "... magnetic bar... metal or crystal or string... observe them... ... observe the orbiting space junk tiny bits."
Existing equivalents: LISA Pathfinder (2015-17, free-floating Au-Pt cubes, sub-femto-g residuals, public data via ESA archive); MICROSCOPE (2016-18, Ti/Pt equivalence principle ~1e-15); LAGEOS laser ranging (frame dragging, Ciufolini); GOCE/GRACE gravity mapping. Open anomaly: Earth flyby anomaly (unexplained); Pioneer anomaly resolved (thermal recoil, 2012). Space-debris bits dominated by drag and radiation pressure; magnets couple to geomagnetic field (why missions use non-magnetic masses).
Proposed check: search LISA Pathfinder residual acceleration for sidereal-day modulation / fixed sky-direction component; compare axis with galaxy-spin dipole (#1) and alpha dipole (#6). Status: idea, not run.
Follow-up : requested about larger space junk and whether the flyby kick is a boost or a jolt. Answer: smooth along-track speed gain (NEAR 1998 ~13 mm/s, Galileo 1990 ~4, Rosetta 2005 ~2; Juno none); Anderson et al. 2008 empirical fit depends on in/out declination vs Earth's equator and rotation (direction + rotation link). Better "large junk": LAGEOS/LARES laser-ranged passive spheres (public SLR data). Add to proposed check.
The explanation : flyby boost = combined Earth shape/bulge vs approach angle, spin direction, gravity, magnetic fields, hot/cold. Note: bulge/geopotential, tides, drag, SRP already modeled; leading view is residual mis-modeling of ordinary effects (e.g. Earth thermal/albedo radiation, tracking); later flybys (Juno 2013) null. Possible test: re-model one flyby toggling each effect to find which reproduces the boost.
The point : neutrinos "drag along little bits of energy... ." Flyby run should compute: solar neutrino energy flux (~2% of solar output, order tens of W/m^2 at 1 AU, derive from source), interacting fraction through a spacecraft from cross-sections, resulting deposited energy and momentum push, compared with sunlight pressure and the anomaly.
The follow-up : "." Flyby run: treat as an upper-bound toggle. Use SN1987A neutrino energies/timing (and long-baseline oscillation data) to bound any neutrino energy loss to a hidden channel (graviton/gravitino, both hypothetical), convert that bound into the maximum possible push on a spacecraft during a flyby, and compare with the anomaly. Cite sources; state plainly if it is too small.
Idea : Mendeleev-style "periodic table" for the universe: take measured values, find the pattern, predict missing entries by scaling from atoms up to space. Precedents: Gell-Mann Eightfold Way (omega-minus, 1964), H-R diagram. Proposed test: mass-vs-size chart of everything measured (particles to observable universe), mark forbidden zones (black hole limit, quantum limit) and gaps; offered as interactive 3D chart.
The pattern note : proton 2 up 1 down, neutron 2 down 1 up - a 2:1 ratio, like the octave (2:1) in throat singing / split trumpet. Real fact: quark charge magnitudes are also 2:1 (+2/3 vs -1/3); why charges are these exact fractions is unexplained in the Standard Model (anomaly cancellation constrains them; grand unified theories offer reasons). Pattern only, not evidence of a link.
The note : "lightside dark 1:2". Planck 2018: matter (ordinary+dark) ~0.315, dark energy ~0.685, ratio ~1:2.2 today; ordinary:dark matter ~1:5.4. The matter:dark-energy ratio changes with cosmic time (matter dilutes, dark energy doesn't) - the "cosmic coincidence problem" asks why it is near 1:2 now. Open puzzle; possible test: whether any 2:1-type relation holds across epochs (it doesn't in standard LCDM).
PRIVATE BELIEFS (keep out of public files): white side = 1, our (dark) side = 2 in the 1:2 ratio. The owner feels gravity/space do not thin with expansion; dark energy not following matter thinning.
Numbers: OmegaL/Omegam = 0.6847/0.3153 = 2.17 (Planck 2018); 2.5 x 2.17 = 5.43; dark:ordinary matter = 0.1200/0.02237 = 5.36 (~1% off). Coincidence only today: 5.36 constant over time, 2.17 changes with expansion. Dark energy constant per volume (w ~ -1) matches the gut; DESI 2024-25 hints of weakening dark energy (not confirmed). G constant; gravitational pull between objects drops as matter spreads.
The number : 3.23 (= 5.4 - 2.17). Unrounded Planck 2018: 5.364 - 2.1716 = 3.193 (uncertainty roughly 3.1-3.3). requested for no rounding of measured values.
The idea : measure the edges of the empty (cosmic voids) against the waning pull. Real methods: void-galaxy outflow / redshift-space distortions, void shape (Alcock-Paczynski), void size function, void lensing (Euclid, DESI). Possible future run: public SDSS/BOSS void catalogs, compare void-edge behavior near vs far (low vs high redshift) for signs of evolving dark energy. Offered; not approved yet.
The method (private): use the steady ratio as a constant/counterweight, apply the 1:2.17 to white:dark 1:2 and quarks/unknowns; asks if 3.23 is a ratio pertaining to all; wants to scale white:dark ratios. Notes: steady anchor = 5.364 (dark:ordinary matter, time-invariant); matter:dark-energy was 1:1 at z = 0.295 (~3.4 Gyr ago), so 3.193 is today-only. Threes: 1/3 charges, 3 quarks per nucleon, 3 colors, 3 generations (unexplained). Offered interactive ratio explorer.

##: near-misses as a third periodic axis
- project: the near-misses (2/3 / 2.23 = 0.29895366 vs equality z = 0.29496725 +/- 0.0146; 2.1716 / (2/3) = 3.2574 vs 3.23) might come from space thinning, dark matter, or neutrinos losing and regaining energy repeatedly.
- Grounding: neutrinos carry fusion energy, not light; real repeating behavior is flavor oscillation (3 flavors). Energy leakage is not observed in solar neutrino spectra.
- project: apply the exact ratios as extra measurements in the universe periodic chart, like Mendeleev's multiple measurements ("maybe those are needed for x"). Possible test: third axis from each object's dark-to-ordinary matter share; look for rows/bunching. Offered, not yet approved.

##: neutrino flavors, threes, balance
- project: electron neutrino affected by space/gravity; mu/tau mix evenly; threes needed for balance and beauty (plane from 3 points, 1D-2D-3D, golden ratio, Fibonacci); flavor shifting maybe tied to attometer scale, the light side (private), Higgs or gravitons, or the "mechanical" part of how space moves; neutrinos as an Energizer Bunny.
- Grounding: electron flavor's special behavior is the matter (MSW) effect from electrons, not gravity; mu-tau mixing near maximal, octant open (DUNE); golden-ratio proposals for theta12 exist, measured value lies between the two versions, unconfirmed; neutrino mass origin open (Higgs/Dirac vs Majorana); oscillation in vacuum continues until wave-packet separation over huge distances.
- project: curves from the measured ratios, once on a 3D axis, could serve as rulers for empty gaps.

##: neutrino shifts feeding unknown mass / powering expansion
- project: each electron-flavor matter interaction could feed the unknown (dark) mass; the 3-flavor shift could drive/power space's expansion (conveyor-belt fans), with space feeding back into itself; or both.
- Grounding: MSW is coherent forward scattering, no energy exchange; neutrinos are at most ~1.07% of dark matter (Planck 2018 sum m_nu < 0.12 eV; Omega_nu h^2 < 0.0012884 vs Omega_c h^2 0.1200); oscillation conserves energy; neutrino density thins while dark-energy density stays constant.
- Closest real idea: mass-varying neutrinos (Fardon, Nelson, Weiner 2004), linking neutrino mass and dark energy via a shared field. Unconfirmed.

##: neutrino 1:2 split
- project: 1:2 in neutrinos: electron flavor gets pulled, the other 2 stay stable, almost perfectly even.
- Real structure: only nu_e feels charged-current matter effect; nu_mu and nu_tau identical in matter (mu-tau symmetry, tested). Mass spectrum: two close states, one apart (NuFIT 5.0, 2020: dm2_21 = 7.42e-5 eV^2, dm2_3l = 2.517e-3 eV^2, ratio ~33.9). Origin unknown.

##: dodge, shifting as mass source, measure-and-seek
- project: matter effect is a dodge, not a pull; maybe the flavor shifting (maybe not random) spawns mass; use shifting to measure and seek. Periodic-table parallel: electron/proton charges and proton/neutron masses ":2" (meaning being clarified).
- Grounding: oscillation requires pre-existing mass, does not create it; deterministic probability pattern. Measure/seek is real: neutrino tomography (IceCube 2018 Earth mass/core density from atmospheric neutrinos).
- 3:33 PM clarification: "2:0:0.167:2" = 2 matched e/p charges, 0 neutron charge, electron mass, 2 matched n/p masses. Corrected electron term: m_e/m_p = 0.000544617021 (m_p/m_e = 1836.15267343, CODATA 2018). Masses match only nearly: m_n/m_p = 1.00137842; m_n - m_p = 1.29333236 MeV = 2.53098829 m_e; this gap drives free neutron decay n -> p + e + antineutrino (ties the charge pair, electron and neutrino together).

##: 4:1.5 body ratio
- project (heard somewhere; light/dark and body parts): 4 limbs : 1.5 (body + head); "2.2 is the dif"; try 4:1.5 and 1.5:4.
- Exact: 4/1.5 = 8/3 = 2.6666...; 1.5/4 = 3/8 = 0.375; 4 - 1.5 = 2.5. Gap from 2.17158262 = 0.49508405. Note 8/3 = 4 x (2/3) up-quark charge (thirds pattern; coincidence).
- To add as presets in Ratio Explorer when next edited.

##: LEFTOVERS TO WATCH (project: )
Recheck when new data lands (e.g., DESI next release, updated Planck/NuFIT):
- 2/3 / 2.23 = 0.29895366 vs equality z 0.29496725 +/- 0.0146 (gap 0.00398641)
- 2.1716 / (2/3) = 3.2574 vs 3.23 (gap 0.0274)
- Today's difference 3.19274460 +/- 0.098 vs 3.23 (gap 0.0373)
- Lookback ratio 3.49299 / 0.083617 = 41.77368
- 4:1.5 = 8/3 = 4 x up-quark charge; gap to 2.17158262 = 0.49508405
- Neutrino mass-gap ratio ~33.9 (NuFIT 5.0)
Precedents: Uranus residuals -> Neptune (1846); Mercury perihelion 43"/century -> GR (42.98).

## Dec 11, 2026 ratio-rig additions (leftovers to watch; full details in ratio-rig/RESULTS.md)
Rechecks of the list above: Planck-based gaps held (0.00398641; 0.02737393; 0.03725540; 0.49508405). With DESI DR2+CMB (Omega_m 0.3027 +/- 0.0036, arXiv:2503.14738) they move: z_eq gap -0.02174098 (grew), 3.2574 -> 3.45540139 gap 0.22540139 (grew), difference 3.06072630 gap 0.16927370 (grew), 8/3 gap 0.36306574 (shrank). Lookback numerator 3.49299 confirmed (3.49299294 Gyr, Planck); 0.083617 not defined, not verified. Neutrino ratio NuFIT 5.0 33.92183288 +/- 1.00536 -> NuFIT 6.0 33.55140187 +/- 0.89201 (change -0.37043101).
New near-misses (none significant after look-elsewhere correction over 59 tests):
- SPARC spirals, geometric-mean dark/ordinary at last measured radius 3.18158197 (+0.17636 -0.16709) vs 3.19274460: gap -0.01116263 (0.07 sigma); vs 3.23: gap -0.04841803. Radius- and M/L-dependent.
- Main mixture component of all 266 object ratios centered at 2.64666266 vs 8/3: gap -0.02000067 (component width 0.3447 dex).
- Gonzalez 2013 clusters (gas + stars, r500) weighted mean 5.95366 +/- 0.18978 vs Planck 5.36432722: gap +0.58933 (2.94 sigma); baryon depletion / hydrostatic bias are the known suspects.
- Object ratios near 1:1 (tested as m_n/m_p window): 11 objects vs 5.25 expected, p raw 0.0176, corrected 0.649 (mostly SLACS ellipticals inside R_e/2).
- Pairwise total masses differing by 3.23: 155 pairs vs 123.23, p raw 0.0130, corrected 0.538; with rounding jitter p 0.081.
- the 1:2 pattern in pairs: dark/ordinary pairs 399 vs 352.48 (p raw 0.0353, corrected 0.880; jitter 0.068); mass pairs 155 vs 128.05 (p raw 0.0347, corrected 0.875; jitter 0.045). 1:3 dark/ordinary pairs p raw 0.0307 (jitter 0.208).
- Overall 11 of 59 tests had raw p < 0.05 vs about 2.42 expected; random-factor controls also run high (8.3%, 16.7%, 5.0%), so mostly null misfit and catalog rounding. Recheck with unrounded catalogs (VizieR was down Dec 11).
- SLACS ellipticals: gap in dark/ordinary between 0.44927536 and 0.66666667, p raw 0.038 (about 0.21 over 6 subsets).
What-if residuals (space-surface what-ifs A and B):
- Lensed quasar Q0957+561 radio vs optical delay: 409 +/- 30 d (also 397 +/- 20 d) vs 417 +/- 3 d; chromatic fraction -0.019 +/- 0.072 (Haarsma 1999). Its 4 cm vs 6 cm delays disagreed beyond formal errors (blamed on systematics).
- Titov 2017 VLBI gamma: short vs long baselines statistically inconsistent (gamma = 1 within 0.06%).
- Any color-dependent bending that scales like plasma (frequency^-2) is not separately limited by two-frequency fits; it would appear as unexplained extra dispersion.
- New Horizons optical background unexplained part: 8.06 +/- 1.92 (2022) -> 2.99 +/- 2.03 nW m^-2 sr^-1 (Postman 2024): shrinking, consistent with zero.
- CatWISE quasar dipole amplitude more than 2x the kinematic expectation, 4.9 sigma (Secrest 2021), disputed (Abghari 2024).
- CMB aberration speed 384 +/- 78 (stat) +/- 115 (syst) km/s vs 369 km/s (Planck 2013): gap 15 km/s, consistent.
