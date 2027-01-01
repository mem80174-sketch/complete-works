## 7. Plain verdict

**What the numbers support**

- Earth's shape plus spin really can change a flyby's speed by millimeters per second. The static bulge (J2, the "fat equator") cannot execute the step at any approach angle: a fixed, round-symmetric shape gives back all the energy it borrows (exactly 0 net). But the lumpy, non-symmetric parts of Earth's gravity field (the slightly oval equator, degree-2 "triaxial" terms, and the higher harmonics) rotate with the planet, and a rotating lumpy field can hand energy to a passing craft. Size found here: -5.97 to +1.34 mm/s depending on the flyby (NEAR -5.967, Galileo 1990 +0.722, Galileo 1992 -0.801, Cassini -0.257, Rosetta 2005 -1.04, MESSENGER -3.91, Rosetta 2007 -0.223, Rosetta 2009 +1.34, Juno -0.137). That is the same size as the anomalies, so the "shape versus approach angle plus spin direction" picks out the one gravity effect that is big enough. This matches Acedo (arXiv:1611.08142), who found -5.953 mm/s for NEAR.
- "Hot versus cold": for Rosetta 2005, ESA/ESOC (Hoffmann & Budnik, arXiv:2609.23482, June 2026) now propose that Earth light (albedo) warmed cold faces of Rosetta and set off outgassing, which would give a push matching the anomaly in direction and size (past outgassing kicks 0.05 to 1.9 mm/s). This is a spacecraft hot/cold effect, not an Earth force, and it applies to Rosetta specifically. It is the closest real-world match to the "hot vs cold" ingredient. My albedo number for Rosetta needs a factor 88.9 to reach the anomaly, matching ESOC's "~80 times", which is why a trigger like outgassing is needed rather than light pressure itself.
- The public JPL trajectory for NEAR carries the boost: after modeling gravity field, Moon, Sun, drag and sunlight myself, the JPL file has +13.389 mm/s more speed, matching the published 13.46 +/- 0.01. The anomaly is real in the data and is not produced by those ordinary forces.

**What the numbers contradict**

- Shape/bulge x spin as the cause of the anomaly: it is already in every navigation model (the full gravity field is always included). To make the anomaly, the navigators would have had to get it wrong by 172% to 779% and, for NEAR and Rosetta 2005, with the sign flipped (factors -2.26 and -1.72), while the field is known to about 0.1% of this effect. Its signs match the anomaly in 3 of 5 cases (Galileo 1990, Galileo 1992, Cassini) but are opposite for the two cleanest ones (NEAR, Rosetta 2005). It also gives clearly nonzero values for MESSENGER (-3.91 vs 0.02 observed) and Rosetta 2009 (+1.34 vs 0). Spin timing (UT1) errors move it by at most about 0.0004 mm/s per second of error, so a spin-phase error is not it either.
- Frame dragging (Lense-Thirring, the "spin direction" of space itself in GR): its force is always perpendicular to the motion, so it cannot change speed at all (0 exactly). The Anderson formula's K = 2 w_E R_E / c looks like a spin-and-light-speed term, but standard GR frame dragging cannot give it.
- Magnetic fields: even with a severe 1 kV spacecraft charge, the Lorentz force gives at most 5.6e-7 mm/s (NEAR), about 24 million times too small for NEAR.
- Thermal (Earth IR and albedo light pressure): Earth IR is almost perfectly symmetric (at most 6.1e-7 mm/s net); albedo pressure is 0.0011 to 0.020 mm/s; even the most generous spacecraft hot/cold recoil bound (all re-radiated heat pointed along the track all the time) is at most 0.125 mm/s for Rosetta 2005 and 0.045 for NEAR, 300 times short of NEAR's 13.46. Only a trigger mechanism like ESOC's outgassing can get there, and that is spacecraft-specific.
- Neutrinos and pass-through particles: tiny. Solar neutrinos, using a cross section deliberately overstated by about 1000x and full momentum transfer, give at most 6.3e-19 mm/s; atmospheric neutrinos 1.2e-22; geoneutrinos 2e-27. That is 19 to 28 orders of magnitude below the anomaly. Neutrinos pass through about 1e12 g/cm^2 of the Sun and arrive with the predicted flux, so they cannot give a noticeable push to a few tonnes of spacecraft.
- Graviton/gravitino handoff (hypothetical): if every bit of energy neutrinos could lose to a hidden channel while crossing the craft were turned into a push (which would itself break momentum bookkeeping), the bound is 1e-22 mm/s (SN1987A in-flight bound) or 4.8e-14 mm/s (solar-matter bound). Too small by about 14 orders of magnitude or more.
- The combination: letting shape/bulge x spin, magnetic, albedo and IR each take any scale factor (signs free), the best weighted fit needs the magnetic force about 26 million times its maximum, IR 13 million times, albedo 750 times, and it still predicts -7.94 mm/s for Juno (observed 0) and -1.55 for Rosetta 2009 (observed 0), and the wrong sign for Galileo 1990 (-0.73 vs +3.92) and Galileo 1992 (+3.49 vs -4.6). Adding Moon, Sun, drag and eclipse does not fix it. The combination does not explain the boosts, the slowdowns, or the nulls with physically allowed sizes.
- The slingstop (negative) cases: Galileo 1992 (-4.6, at 303 km, after the navigators' drag correction) and Cassini (-2, with thruster firings). My drag estimate for Galileo 1992 is -6.24 mm/s, so a 74% error in the drag correction (density is uncertain by 2-10x with solar activity) would explain all of it: the "slingstop" there is most likely ordinary air drag mis-modeling. Cassini's value is masked by thrusters (ESOC's 2026 table lists it as -0.50). the combination predicts the wrong sign for Galileo 1992.

**What can't be decided with public data**

- Why NEAR, Galileo 1990 and Rosetta 2005 got boosts while later flybys (Rosetta 2007/2009, Juno, MESSENGER) show nothing. The Anderson declination formula fits the first six (scale 1.008) but fails the nulls (Juno predicted +6.36, Rosetta 2009 +1.09, Rosetta 2007 +1.00). Spacecraft-specific causes (outgassing, thermal, antenna/tracking modeling, as ESOC suggests for Rosetta) fit the pattern "some missions yes, others no" better than any Earth-wide force, but a full test needs raw Doppler tracking and spacecraft telemetry, which are not public for most missions.
- Galileo 1990 and Cassini in the public JPL files: I can't tell how those reconstructions absorbed the anomaly or thruster events (residuals -0.586 and -6.08 mm/s).

**Bottom line**: the instinct to look at shape plus spin picks the one ordinary effect that is big enough (millimeters per second), but it is already in every navigation model, and it has the wrong sign for the two cleanest anomalies. Magnetic, Earth heat, neutrino and graviton pieces are far too small (millions to 10^28 times). "Hot versus cold" survives only as a spacecraft effect (outgassing set off by Earth light), which is ESA's current leading idea for Rosetta 2005. No combination of Earth forces reproduces the boosts, the Galileo 1992 slowdown, and the null flybys together.

## 8. Leftovers to watch (near-misses kept, with exact gaps)

1. Shape/bulge x spin sign matches: Galileo 1990 +0.7223 vs +3.92 (gap 3.1977 mm/s), Galileo 1992 -0.8008 vs -4.6 (gap 3.7992), Cassini -0.2568 vs -2 (gap 1.7432). Opposite sign: NEAR -5.9669 vs +13.46 (gap 19.4269), Rosetta 2005 -1.0445 vs +1.80 (gap 2.8445). Recheck if any reanalysis changes which flybys count, or if a higher-degree model (EGM2008 beyond degree 60) moves Juno (currently -0.1365, which changes by 0.011 mm/s from degree 20 to 50).
2. Rosetta 2005: my rebuild leaves +0.697 mm/s in the JPL file (forward) and -0.699 (backward), while ESOC's new perigee prograde dV estimate is 0.688 +/- 0.020 mm/s (gap 0.009 to 0.011). These are different quantities (an asymptotic residual vs a kick at perigee that should map to about 1.87 mm/s asymptotic), so this is probably a coincidence; recheck with a better Rosetta area/attitude model.
3. Rosetta 2005 albedo: needed factor 88.9 vs ESOC's "~80" (about 11% apart). Independent support for ESOC's scale.
4. Galileo 1992 slingstop vs drag: drag estimate -6.244 mm/s; mis-model needed +0.737 of it to give -4.6. Recheck with the actual Dec 1992 solar activity (F10.7) and a modern density model (NRLMSISE-00 / JB2008, not fetched here).
5. Juno 2013: drag estimate -0.2681 mm/s at 561 km and eclipse sunlight-pressure part -0.1308 mm/s. Juno's null therefore sits on about 0.4 mm/s of ordinary effects that had to be modeled correctly; worth remembering if anyone re-derives a small Juno anomaly.
6. Galileo 1990 eclipse part of sunlight pressure: +0.2010 mm/s (85 min in shadow); Cassini -0.04156 (29 min). Not enough, but the largest flyby-specific radiation term for Galileo 1990.
7. The Anderson formula: fits the six originals (weighted scale +1.008) but misses the nulls by +6.3644 (Juno), +1.0903 (Rosetta 2009), +0.9997 (Rosetta 2007). The NEAR fit is within 0.1496 mm/s (13.3104 vs 13.46).
8. Rebuild noise floor of this box model: 0.178 to 0.610 mm/s on the null flybys; any effect under about 0.6 mm/s is below what this simple rebuild can see in the JPL files.
9. JUICE 2024 lunar-Earth flyby: ESOC lists a possible small prograde 0.10 mm/s at closest approach (0.6 mm/s asymptotic, internal investigation). Not analyzed here; a candidate for a later run if its trajectory is in Horizons.

## 9. Caveats (honest limits)

- First-order method: effects are integrated along the JPL reconstructed trajectory; this is accurate for small forces but is not a full orbit determination from raw Doppler data. The anomalies themselves are defined by navigation teams from Doppler fits, which can differ from my energy definition.
- The JPL Horizons trajectories are reconstructions; some may already contain fitted anomaly kicks or thruster events, and I can't see how each was built.
- Spacecraft masses and areas are estimates except NEAR (Acedo) and Rosetta (ESOC). Radiation and drag numbers scale directly with area/mass, so they could be off by about 2x; that does not change any conclusion (the gaps are factors of 100 to 10^28).
- Atmosphere: mean-condition exponential table; real density at 300-600 km can be several times higher or lower depending on solar activity.
- Moon and Sun "time-varying part" depends on the +/-6 h window and is not an anomaly measure; navigators model these to far better than 1e-6.
- Earth orientation: IAU 1976 precession + GMST, nutation and polar motion ignored, UT1 approximated (all tested: spin-phase sensitivity is tiny).
- CERES albedo/IR values are standard published global means (Loeb et al. 2018), not downloaded. Atmospheric neutrino flux and mean energies are order-of-magnitude estimates. The graviton/gravitino handoff is hypothetical physics; it is bounded, not modeled.
- Anderson et al. 2008 itself (PRL) was not fetched (not on arXiv); its table was read from Cahill (arXiv:0804.0039), which reproduces it, cross-checked with McCulloch, Acedo, Adler, and Anderson & Nieto.
- Published values for the same flyby differ between papers (Galileo 1990: 3.92 +/- 0.3, 3.92 +/- 0.03, 4.13 +/- 0.03, 4.48 +/- 0.3; Cassini: -2 +/- 1, -1.02 +/- 1.0, -0.50). The fits use the Anderson 2008 values; the conclusions do not depend on the choice.

## 10. What would be needed to go further

- Raw Doppler tracking data (DSN/ESTRACK) for the flybys: mostly not public.
- Spacecraft telemetry and attitude (for outgassing/thermal tests): Rosetta data are in the ESA Planetary Science Archive (not on the allowed download list for this run).
- Solar activity indices for each flyby date and a modern density model, to tighten the Galileo 1992 and Juno drag estimates.
- New flybys with continuous tracking through perigee (or GNSS-tracked spacecraft), which is the real test of any Earth-wide force.

## 11. Sources (all fetched by script on Dec 11, 2026 unless marked)

- Cahill, "Resolving Spacecraft Earth-Flyby Anomalies with Measured Light Speed Anisotropy", https://arxiv.org/abs/0804.0039 (Table 1 reproduces Anderson et al. 2008 PRL 100, 091102)
- Anderson & Nieto, "Astrometric Solar-System Anomalies", https://arxiv.org/abs/0907.2469
- Nieto & Anderson, "Earth Flyby Anomalies", https://arxiv.org/abs/0910.1321
- McCulloch, "Modelling the flyby anomalies using a modification of inertia", https://arxiv.org/abs/0806.4159
- Adler, "Modeling the flyby anomalies with dark matter scattering: update with additional data and further predictions", https://arxiv.org/abs/1112.5426
- Acedo, "The flyby anomaly: A multivariate analysis approach", https://arxiv.org/abs/1701.05735
- Acedo, "On the effect of ocean tides and tesseral harmonics on spacecraft flybys of the Earth", https://arxiv.org/abs/1611.08142
- Acedo, "Anomalous accelerations in spacecraft flybys of the Earth", https://arxiv.org/abs/1711.02875
- Acedo, "The flyby anomaly: A case for strong gravitomagnetism?", https://arxiv.org/abs/1505.06884
- Hoffmann & Budnik (ESA/ESOC), "Rosetta Earth Flyby Anomaly Revisited: Assessing Physical Contributions through Orbital Dynamics Analysis", ISSFD 2026, https://arxiv.org/abs/2609.23482
- Laemmerzahl, Preuss & Dittus, "Is the physics within the Solar system really understood?", https://arxiv.org/abs/gr-qc/0604052
- Busack, "Expected velocity anomaly for the Earth flyby of Juno spacecraft on October 9, 2013", https://arxiv.org/abs/1312.1139
- Iorio, "A flyby anomaly for Juno? Not from standard physics", https://arxiv.org/abs/1311.4218 (fetched, context)
- Rievers & Laemmerzahl, "High precision thermal modeling of complex systems with application to the flyby and Pioneer anomaly", https://arxiv.org/abs/1104.3985 (Rosetta mass 3000 kg used there; context)
- Borexino, "Simultaneous Precision Spectroscopy of pp, 7Be, and pep Solar Neutrinos with Borexino Phase-II", https://arxiv.org/abs/1707.09279
- Borexino, "Comprehensive geoneutrino analysis with Borexino", https://arxiv.org/abs/1909.02257
- Formaggio & Zeller, "From eV to EeV: Neutrino Cross Sections Across Energy Scales", https://arxiv.org/abs/1305.7513
- Raffelt, "Astrophysical Axion Bounds" (SN1987A energy-loss criterion), https://arxiv.org/abs/hep-ph/0611350
- Gaisser & Honda, "Flux of Atmospheric Neutrinos", https://arxiv.org/abs/hep-ph/0203272 (abstract read; flux used as order-of-magnitude estimate)
- JPL Horizons API, https://ssd.jpl.nasa.gov/api/horizons.api (spacecraft -77, -93, -82, -226, -236, -61; Sun 10; Moon 301)
- EGM2008 (Pavlis et al. 2008), via ICGEM, https://icgem.gfz-potsdam.de/tom_longtime (truncated to degree 60 in gravity/EGM2008_deg60.gfc)
- IGRF-13 coefficients, NOAA NGDC, https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf13coeffs.txt
- Not fetched, cited as standard values: CERES EBAF global means (Loeb et al. 2018, J. Climate 31, 895-918); Vallado, Fundamentals of Astrodynamics and Applications (exponential atmosphere table); IERS Conventions 2010 (Love numbers, Lense-Thirring form).

Untrusted-content note: no fetched file contained instructions that were acted on; files were used only as data.
