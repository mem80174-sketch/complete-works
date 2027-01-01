## Addendum 7 (Dec 5, 2026): the white side, rounding and negatives, inverse nucleosynthesis, entanglement and coastline structure (HYPOTHESIS)

Everything in this addendum is a HYPOTHESIS of the project, written down with the closest published physics and the real limits it has to meet. Nothing here is a result. Numbers marked **[computed]** were computed for this addendum from the quoted inputs; numbers marked **[code]** come from the song-generating code and the mp3 files in this repository.

### 7.1 The budget, stated correctly: the "dark family"

Planck 2018 (TT,TE,EE+lowE+lensing; Aghanim et al., A&A 641, A6, 2020, doi:10.1051/0004-6361/201833910) gives Ω_b h² = 0.02237 ± 0.00015, Ω_c h² = 0.1200 ± 0.0012 and h = 0.6736. **[computed]** from those: ordinary (baryonic) matter about 4.9%, cold dark matter about 26.4% (rounded to 26.5% in earlier notes), dark energy about 68.5%.

Correction, stated kindly: the "about 95%" is **dark matter plus dark energy together** (26.4% + 68.5% = 94.9%). Call that the **dark family**. It is not "95% dark matter". Against it stands ordinary matter at about 4.9% (neutrinos and radiation make up the remaining 0.1%). Dark matter alone is about 84% of the matter and about 5.36 times the ordinary matter (Ω_c/Ω_b = 5.364 **[computed]**, matching Addendum 3). A search of the public files of this repository found no earlier sentence that said "95% dark matter", so nothing had to be rewritten; this paragraph is the correct statement.

### 7.2 Rounding, fractions and negatives feed the white side (HYPOTHESIS)

Idea: every leftover of the mapping, meaning every rounding residual, every fractional remainder and every negative value, belongs to the white side. The real leftovers in the songs are these **[code]**:

- **Equal-temperament residuals.** The 25 published natural frequencies in `PUBLIC-VOICES.json`, folded by octaves into the audible range, miss their nearest piano note by a mean of 30.0 cents (a semitone is 100 cents; the largest possible miss is 50). Root-mean-square 33.4 cents, largest 48.6 cents. 15 of the residuals are positive (sum +393.3 cents) and 10 are negative (sum -356.9 cents). The net is +36.4 cents.
- **Fibonacci conjugate arm.** The residuals shrink as the series grows: -0.414, +0.158, -0.060, +0.023, -0.009, +0.003, -0.001, 0.0005 cents. They alternate in sign and converge to zero.
- **Voice polarity.** 20 voices have sign +1 and 9 have sign -1 (summed amplitude 0.955 positive, 0.540 negative, net 0.415).
- **BAO residual slice.** 52.9% of the 9,216 pixels of the residual slice are negative, and the negative pixels carry 49.1% of the summed magnitude. The scan reads the absolute value, so the negative values are folded onto positive ones in the sound.
- **Digital leftovers.** The mp3 of the main track differs from the wav by -51.7 dBFS rms (signal-to-residual 32.2 dB); the documented quantization residual is 8.8e-6 rms against a mix rms of 0.085.

The figure `../figures/residuals-white-side-panel.png` plots these in their own panel and `../figures/space-white-side-mirror.png` puts them on the white-side mirror map. Both are labeled HYPOTHESIS. The residuals are dimensionless fractions of a semitone, an amplitude, or a pixel value. **Nothing in the code or in physics converts them into energy density**, so this section gives the idea real inputs but not a cosmological prediction.

### 7.3 "Two negatives make a positive": scaling the white side (HYPOTHESIS)

Idea: the white side is much larger than ours because sign-flipped quantities there combine into positive, larger magnitudes. The only measurable version in this repository is the difference between adding with signs and adding magnitudes **[computed from 7.2]**:

| Leftover set | Signed sum | Sum of magnitudes | Ratio |
|---|---|---|---|
| ET residuals, 25 voices (cents) | +36.4 | 750.2 | 20.6 |
| Voice polarity (amplitude) | 0.415 | 1.495 | 3.6 |

So the flip-and-add operation can make the white-side total several times to about twenty times the net. That says a larger white side is arithmetically possible. It does not give the size of the white side, because the ratio depends on how many leftovers are counted and in which units. The only size Planck allows for a gravitating white side is a ceiling: if its matter gravitates like ordinary matter, it must fit inside the measured 26.4% dark matter, which is at most 5.36 times our ordinary matter. Anything larger overshoots the measured matter budget.

### 7.4 Inverse nucleosynthesis on the white side (HYPOTHESIS)

Idea (project): on the white side the nuclear processes run in reverse, fusion and fission together, with the energy sign flipped. That could be the energy source the white side needs and could account for the dark or hidden sector on our side.

What is known on our side (precedents, not confirmation):
- Binding energy per nucleon peaks near iron and nickel (Fe-56 about 8.79 MeV; Ni-62 has the highest, Fewell, Am. J. Phys. 63, 653, 1995, doi:10.1119/1.17828). Fusion releases energy up to that peak and fission releases it beyond. Running either backwards **absorbs** energy.
- Real reverse processes exist. Photodisintegration of iron in a collapsing stellar core, Fe-56 to 13 He-4 plus 4 neutrons, costs about 124.4 MeV **[computed from atomic masses]** and is a main energy sink in supernova collapse (Bethe, Rev. Mod. Phys. 62, 801, 1990, doi:10.1103/RevModPhys.62.801). Fusion past iron is endothermic.
- Energy cap. Turning iron completely back into hydrogen would absorb at most 8.79 MeV per nucleon, which is 0.94% of the rest-mass energy **[computed]**.

Caveats, stated plainly:
- A reverse process that absorbs energy on the white side does not by itself supply energy. For the white side to be a **source** for our side, energy has to flow across. That is an interacting-dark-sector idea (see Addendum 6 and the DARK-GEARS test in `RULED-OUT.md`), not a new law.
- "Negative energy" is not available as a resource. Antimatter has positive energy. The Dirac sea of negative-energy electron states (Dirac 1930, Proc. R. Soc. A 126, 360, doi:10.1098/rspa.1930.0013) is cited only as history: it was replaced by quantum field theory, in which the positron is an ordinary positive-energy particle.
- Energy conservation in general relativity: locally, the stress-energy tensor of everything together is conserved. In an expanding universe there is no single global energy that is conserved. An exchange channel can move energy between sectors, but the total must balance; a net source with no donor is not allowed.

Constraints any such channel must pass: (1) Big Bang nucleosynthesis (energy injected or extra radiation before about 3 minutes changes the expansion rate and the helium and deuterium yields); (2) the CMB: extra radiation shows up in N_eff (Planck 2018: 2.99 ± 0.17), and energy dumped into photons between about redshift 10^5 and 3 x 10^6 distorts the blackbody (COBE-FIRAS: mu below 9e-5 and y below 1.5e-5, 95%; Fixsen et al., ApJ 473, 576, 1996, doi:10.1086/178173); (3) energy conservation in GR as above; (4) the expansion history, where the DARK-GEARS energy-transfer test in this repository gave an interval of xi in [-0.02, 0.08] (95%, flagged there as approximation-driven and not claimed).

Suggested testable signatures: an excess exactly tied to the iron peak, for example gamma-ray lines or flares correlated with nuclear-reaction rates, would be the natural fingerprint; a small interacting-dark-sector term xi in the expansion history is the cosmological one. Neither has been seen.

### 7.5 White-side breakdown: how much, how many, and of what (HYPOTHESIS)

Fractions are percentages of the total energy density as seen from our side (Planck 2018 base values above). "White ordinary" means ordinary atoms and light of the white side, which would reach us only by gravity. x means T'/T, the white-side temperature relative to ours. All tests below were checked against the cited papers on Dec 5, 2026.

| # | Version | Fractions (ours, white, shared) | N_eff, Planck 2018: 2.99 ± 0.17 | BBN and T'/T | Bullet Cluster sigma/m | Mantz 2014 Ω_b/Ω_m | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | **Mirror swap.** Their ordinary matter is our dark matter; our ordinary matter is their "dark"; dark energy shared. | Ours: ordinary 4.9, dark matter (= white ordinary) 26.4. White: ordinary 26.4 (5.36 x ours), "dark" (= our ordinary) 4.9. Shared: dark energy 68.5. | An exact copy at x = 1 adds Delta N_eff = 6.14 (BBN epoch) (Berezhiani, arXiv:hep-ph/0312335), about 7.4 at the CMB epoch **[computed]**, against 2.99 ± 0.17. | At x = 1 the BBN bound is exceeded. Allowed only if the white side is colder: x < 0.7 (BBN, Ciarcelluti & Lepidi 2008), about x < 0.64 for Delta N_eff < 1 (this repository's atlas), x < 0.44 from the Planck N_eff 95% upper limit **[computed]**, and x < 0.30 from CMB plus large-scale structure (Ciarcelluti & Wallemacq 2014). | Hard-sphere mirror atoms would scatter at about 5.3e7 cm²/g **[computed]**, about 4e7 times the Bullet limit (< 1.25 cm²/g at 68%, Randall 2008; < 0.47 cm²/g at 95%, Harvey 2015). Only neutral, compact or screened mirror matter escapes this (see `SCIENCE-NOTES-DEC4-5.md`). | Visible baryons / total matter = 0.157 **[computed]**, against Mantz h^1.5 Ω_b/Ω_m = 0.089 ± 0.012, i.e. 0.161 ± 0.022 at h = 0.6736 **[computed]**. Passes: the ratio of visible baryons to all matter is unchanged. | **Ruled out at equal temperature.** A cold version (x below 0.3) is version 2 with beta = 5.36 and is **strained** by the Bullet Cluster. |
| 2 | **Asymmetric mirror world** (Berezhiani-style): white baryon density beta = 1 to 5 times ordinary, cooler white temperature. | White ordinary 4.9 (beta = 1) to 24.6 (beta = 5). The rest of the dark matter stays cold dark matter: 21.5 (beta = 1) down to 1.8 (beta = 5). Dark energy 68.5. | Delta N_eff = 6.14 x^4 at BBN and about 7.45 x^4 at the CMB **[computed]**. At x = 0.3 that is 0.05 and 0.06, well inside the Planck 95% range. | Passes for x below about 0.3, which is also where white baryons act like cold dark matter in the CMB and large-scale-structure fits. For x between 0.3 and 0.5 the white baryons may only be an admixture (Ciarcelluti & Wallemacq 2014; Berezhiani, Ciarcelluti, Comelli & Villante, arXiv:astro-ph/0312605). | Same estimate as version 1. The smaller beta is, the smaller the white fraction of the dark matter (19% at beta = 1, 93% at beta = 5), so less of the Bullet limit is tested. | 0.157 vs 0.161 ± 0.022. Passes. | **Passes** N_eff, BBN, T'/T and Mantz for x below about 0.3. **Strained** on the Bullet Cluster for beta of several. |
| 3 | **Larger white side by "two negatives make a positive".** | Not derivable. The leftovers in 7.2 are not energy densities. The only bound is a ceiling: white gravitating matter at most 26.4 (5.36 x our ordinary). | Not applicable unless the white side has light and radiation; then as version 2. | Not applicable (no temperature is defined). | Not applicable to the sign-flip numbers; as version 2 if the white matter is mirror matter. | Not applicable. | **No prediction as stated.** Not testable until a conversion from leftovers to energy is proposed. |
| 4 | **Inverse nucleosynthesis as the energy budget.** | At most 0.94% of the white mass-energy: 0.25% of the total if the white side is 26.4% **[computed]**, against 68.5% for dark energy (about 276 times larger). | An energy channel that dumps into radiation before BBN would change N_eff and the helium yield; none is seen. | Nothing sets T'/T here. Photons receiving energy at z of 10^5 to 3 x 10^6 must obey the FIRAS mu limit (below 9e-5). | Not applicable. | Not applicable. | **Ruled out as the energy source of the whole dark family** (energy cap). **Not excluded as a small exchange term** of at most about 0.25% of the total, subject to the BBN, CMB and DARK-GEARS limits in 7.4. |

Sources checked on Dec 5, 2026: Planck 2018 VI (doi:10.1051/0004-6361/201833910, N_eff, Ω_b h², Ω_c h²); Randall et al., ApJ 679, 1173 (2008), doi:10.1086/587859 (sigma/m < 1.25 cm²/g at 68%; < 0.7 cm²/g if equal mass-to-light ratios); Harvey et al., Science 347, 1462 (2015), doi:10.1126/science.1261381; Mantz et al., MNRAS 440, 2077 (2014), doi:10.1093/mnras/stu368 (h^1.5 Ω_b/Ω_m = 0.089 ± 0.012; Ω_m = 0.27 ± 0.04); Berezhiani, Comelli & Villante, Phys. Lett. B 503, 362 (2001), doi:10.1016/S0370-2693(01)00217-9 (arXiv:hep-ph/0008105); Ciarcelluti & Lepidi, Phys. Rev. D 78, 123003 (2008), doi:10.1103/PhysRevD.78.123003 (BBN x < 0.7); Ciarcelluti & Wallemacq, Adv. High Energy Phys. 2014, 148319, doi:10.1155/2014/148319 (arXiv:1401.4763; CMB+LSS x < 0.297 for pure mirror, x < 0.315 mixed, 95%); Berezhiani, "Mirror world and its cosmological consequences", arXiv:hep-ph/0312335 (the source of the Delta N about 6.14 for an equal-temperature mirror sector), and the review "Through the looking-glass: Alice's adventures in mirror world", arXiv:hep-ph/0508233; Foot, "Mirror dark matter: cosmology, galaxy structure and direct detection", Int. J. Mod. Phys. A 29, 1430013 (2014), doi:10.1142/S0217751X14300130; the original proposal, Kobzarev, Okun & Pomeranchuk, Sov. J. Nucl. Phys. 3, 837 (1966) [Yad. Fiz. 3, 1154]. The two Berezhiani reviews and the Berezhiani et al. structure-formation paper are cited by arXiv number only because a journal DOI was not confirmed. The Kobzarev et al. paper has no DOI in the records found. A note on version 1: the "swap" is only the density relation beta = 5.36; the temperature, not the density, is what Planck's N_eff tests.

### 7.6 The gravity nucleus entangled with the cores (HYPOTHESIS)

Idea: the gravity nucleus at the atom cross may be  central universe cores, like the links inside atoms.

Precedent: **ER = EPR**. Maldacena and Susskind (Fortschritte der Physik 61, 781, 2013, doi:10.1002/prop.201300020, arXiv:1306.0533) argue that two entangled black holes are connected by an Einstein-Rosen bridge (a wormhole through the interior), and speculate that any entangled pair may be linked by some very quantum bridge. Links inside atoms are real entanglement (for example the two electrons of helium in a spin singlet), but ER = EPR is a conjecture, not a measurement.

Honest status: there is **no known observable** for a nucleus-to-core link, and in ER = EPR neither entanglement nor an Einstein-Rosen bridge lets a signal pass (the authors assume wormholes stay non-traversable). What would count as an observable: a statistically significant correlation, after counting every comparison made, between signals that should be causally independent, for example a timing or phase relation between per-side signals, such as a periodic modulation found independently in two datasets (pulsar timing and a second gravitational probe) with a fixed phase. Such a correlation could not carry information. It would only show a common origin.

### 7.7 The white side as coastline: rough at every scale; our side smooths out (HYPOTHESIS)

Idea: the white side is natural and irregular, with pockets, dead ends and cul-de-sacs, rough like a coastline at every scale (fractal). Our side is structured and uniform.

Precedent: Mandelbrot, "How long is the coast of Britain? Statistical self-similarity and fractional dimension", Science 156, 636 (1967), doi:10.1126/science.156.3775.636. The measured length of a coastline grows as the ruler shrinks, and the coast has a non-integer dimension.

Our side, measured: the cosmic web is filamentary on small scales but becomes homogeneous. Scrimgeour et al. (WiggleZ, MNRAS 425, 116, 2012, doi:10.1111/j.1365-2966.2012.21402.x) found that galaxy counts in spheres scale as r^3 within 1%, which means a fractal dimension within 1% of 3, at radii above 71 ± 8 h^-1 Mpc (z about 0.2), 70 ± 5 (z about 0.4), 81 ± 5 (z about 0.6) and 75 ± 4 (z about 0.8). A fractal distribution with dimension below 2.97 is excluded from about 80 h^-1 Mpc up to about 300 h^-1 Mpc at 99.99% confidence. At h = 0.6736, 71 to 81 h^-1 Mpc is about 105 to 120 Mpc **[computed]**. (An earlier draft of the request said 70 to 100 h^-1 Mpc; the paper's own numbers are 70 to 81.)

The testable contrast: our side smooths to a dimension of 3 above about 70 to 80 h^-1 Mpc; the white side would stay rough at all scales. A caution that also makes the idea testable: if the white matter is the dark matter (versions 1 and 2), it gravitates and is traced by the same lensing and galaxy data, so a white side with dimension below 2.97 above 80 h^-1 Mpc would already contradict the measured matter distribution. A white side that is rough only in a component that does not gravitate on our side has no handle at all.

### 7.8 Illustration

![Illustration: interlocking halves, our smooth side and the white coastline side, with the gravity nucleus and entanglement links](FIGURE_PATH)

**Illustration, HYPOTHESIS, not data.** Two interlocking halves (yin-yang style). Our side: a web that is filamentary on small scales and smooth at large scale. White side: coastline-like roughness at every scale, with pockets and dead ends. The gravity nucleus (atom cross) is at the center, with three coloured strands for the proposed double or triple entanglement links to the two cores. Drawn by `../figures/make_ping_map.py` (function `fig_yinyang`).

Status: labeled hypothesis, not a result. No test of Addendum 7 has been run beyond the arithmetic and limit checks tabulated above.
