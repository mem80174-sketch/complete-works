import json, numpy as np
from flyby_model import FLYBYS, LABEL, SC
eff = json.load(open('effects.json')); fit = json.load(open('fit_results.json'))
prop = json.load(open('propagate_check_deg20.json')); spin = json.load(open('spin_phase_sensitivity.json'))
OBS = {'GLL1':(3.92,0.3),'GLL2':(-4.6,1.0),'NEAR':(13.46,0.01),'CAS':(-2.0,1.0),'ROS1':(1.80,0.03),'MES':(0.02,0.01),'ROS2':(0.0,0.1),'ROS3':(0.0,0.1),'JUNO':(0.0,None)}
H = ' | '.join(['Effect']+[LABEL[n] for n in FLYBYS]); SEP = '|'.join(['---']*(len(FLYBYS)+1))
def g(v):
    if v == 0: return '0 (exact)'
    return f'{v:+.3g}' if abs(v) >= 1e-3 else f'{v:+.2e}'
L = []
A = L.append
A('# Earth flyby anomaly rebuild: testing project\'s shape/spin/magnetic/thermal/neutrino idea')
A('')
A('PRIVATE. Prepared Dec 11, 2026 (PT) on the box. Nothing published, no one contacted. All numbers below are either quoted from a fetched source (named) or computed here (method named). Measured/published figures are given exactly as printed; computed estimates are shown to 3 significant figures.')
A('')
A('Files in this folder: `flyby_effects.png` (chart), `effects.json` (all per-effect numbers), `fit_results.json`, `propagate_check_deg20.json`, `spin_phase_sensitivity.json`, scripts `fetch_horizons.py`, `fetch_fine.py`, `find_perigee.py`, `flyby_model.py`, `run_effects.py`, `propagate_check.py`, `spin_phase_sensitivity.py`, `analyze_fit.py`, `make_chart.py`, `make_results.py`, raw data in `horizons/`, `gravity/`, fetched papers in `sources/`.')
A('')
A('## 1. The idea being tested (from HYPOTHESES-PRIVATE.md, Dec 10, 2026, 2:04-)')
A('')
A('project: the flyby speed boost (and a "slingstop" slowdown) comes from Earth\'s shape/bulge versus the approach angle, plus spin direction, gravity, magnetic fields, hot versus cold, and maybe neutrinos or other pass-through particles; follow-up: the energy might be handed off to gravitons or gravitinos. Here each piece is turned into a physical force, its effect on the spacecraft\'s asymptotic speed is computed for nine real flybys, and the sizes and signs are compared with the published anomalies.')
A('')
A('## 2. Published anomaly data (with the paper each number comes from)')
A('')
A('Anderson et al. 2008, PRL 100, 091102 is not on arXiv, so its table was taken from papers that reproduce it (each cites Anderson et al. 2008 as the source).')
A('')
A('| Flyby | dV_inf published (mm/s) | Perigee alt. published (km) | V_inf (km/s) | dec_in / dec_out published (deg) | Source(s) |')
A('|---|---|---|---|---|---|')
A('| Galileo 1990 (GLL-I) | 3.92 +/- 0.3 | 960 | 8.949 | -12.52 / -34.15 | Cahill arXiv:0804.0039 Table 1 (from Anderson 2008); alt: Acedo arXiv:1701.05735 Table 1. Other printed values: 3.92 +/- 0.03 (Anderson & Nieto arXiv:0907.2469), 4.13 +/- 0.03 (Nieto & Anderson arXiv:0910.1321), 4.48 +/- 0.3 (Adler arXiv:1112.5426 Table III), 3.92 +/- 0.08 (Laemmerzahl et al. gr-qc/0604052) |')
A('| Galileo 1992 (GLL-II) | -4.6 +/- 1.0 (after drag correction) | 303 | 8.877 | -34.26 / -4.87 | Cahill 0804.0039 Table 1; Adler 1112.5426 gives -4.60 +/- 1.0 |')
A('| NEAR 1998 | 13.46 +/- 0.01 | 539 | 6.851 | -20.76 / -71.96 | Cahill 0804.0039; Anderson & Nieto 0907.2469 "(13.46 +/- 0.01)"; gr-qc/0604052 gives 13.46 +/- 0.13 |')
A('| Cassini 1999 | -2 +/- 1 (thruster-affected) | 1175 | 16.010 | -12.92 / -4.99 (see note) | Cahill 0804.0039 (dV); McCulloch arXiv:0806.4159 Table 1 gives dec -12.9, -5; Adler gives -1.02 +/- 1.0; Hoffmann & Budnik arXiv:2609.23482 Table 1 gives -0.50 |')
A('| Rosetta 2005 | 1.80 +/- 0.03 | 1956 | 3.863 | -2.81 / -34.29 | Cahill 0804.0039; Anderson & Nieto 0907.2469 "(1.80 +/- 0.03)"; ESOC 2026: 1.82 asymptotic, perigee dV 0.67 +/- 0.02, re-estimated 0.688 +/- 0.020 (Hoffmann & Budnik 2609.23482) |')
A('| MESSENGER 2005 | 0.02 +/- 0.01 | 2347 | 4.056 | 31.44 / -31.92 | Cahill 0804.0039; Adler 1112.5426 |')
A('| Rosetta 2007 | 0.0 +/- 0.1 (null) | 5322 | 9.36 (Adler) / 5.064 (Acedo, see note) | not sourced (computed from Horizons: -10.81 / 18.59) | Adler 1112.5426 Table IV (citing Anderson & Campbell, private communication 2011); Acedo 1701.05735 |')
A('| Rosetta 2009 | 0.0 +/- 0.1 (null) | 2483 | 9.38 (Adler) / 9.393 (Acedo) | not sourced (computed from Horizons: 18.49 / 24.37) | Adler 1112.5426 Table IV; Acedo 1701.05735 |')
A('| Juno 2013 | 0 (uncertainty not sourced; ESOC table says "~0") | 559 | 10.389 (Acedo) / 10.474 (Adler) | -14.308 / 39.409 (Acedo, sign convention see note) | Acedo 1701.05735 (citing Thompson et al. 2014); Hoffmann & Budnik 2609.23482 Table 1 |')
A('')
A('Notes on sources: (a) Cassini outgoing declination is printed as -20.7 in Cahill\'s reproduction but -5 in McCulloch\'s, and the Horizons trajectory gives -5.00, so -20.7 looks like a typo in the reproduction; -4.99 is used (it is the value that reproduces Anderson\'s formula sign for Cassini). (b) Acedo prints Rosetta 2007 V_inf = 5.064 km/s, but Adler prints 9.36 and Horizons gives 9.3621, so 5.064 looks like a typo. (c) Acedo and Busack (arXiv:1312.1139) give Juno\'s incoming declination as -14.3, and Busack also gives Galileo 1990 as +12.5 (Anderson: -12.52); they use the opposite sign convention for the incoming direction. The Anderson formula uses cos(dec), so the sign does not matter. (d) Juno\'s 1-sigma is not sourced; 0.1 mm/s is assumed only to weight the fits, and is marked as an assumption.')
A('')
A('Anderson formula: dV_inf / V_inf = K (cos dec_in - cos dec_out), K = 2 w_E R_E / c = 3.099e-6 (Nieto & Anderson arXiv:0910.1321 eq. 4-5).')
A('')
A('## 3. Trajectories (JPL Horizons API)')
A('')
A('All nine trajectories were available in Horizons (merged reconstructed trajectories: galileo_merged, NEAR_merged, cassini_merge, rosetta_merged, MESSENGER_MERGED_2, Juno_merged). No hyperbola had to be built. Geocentric ICRF state vectors were pulled at 30 s steps for perigee +/-6.5 h, Sun and Moon at 5 min steps.')
A('')
A('| Flyby | Perigee (TDB, JD) | Alt. Horizons (km) | Alt. published (km) | Geocentric lat (deg) | V_perigee (km/s) | V_inf Horizons (km/s) | e | dec_in / dec_out from Horizons (deg) | Eclipse in window (min) |')
A('|---|---|---|---|---|---|---|---|---|---|')
PUBALT={'GLL1':960,'GLL2':303,'NEAR':539,'CAS':1175,'ROS1':1956,'MES':2347,'ROS2':5322,'ROS3':2483,'JUNO':559}
for n in FLYBYS:
    e=eff[n]; A(f"| {LABEL[n]} | {e['jd_perigee_tdb']:.5f} | {e['alt_km']:.1f} | {PUBALT[n]} | {e['lat_deg']:.2f} | {e['v_perigee']/1e3:.3f} | {e['vinf']/1e3:.4f} | {e['ecc']:.4f} | {e['dec_in']:.2f} / {e['dec_out']:.2f} | {e['effects']['SRP (shadow part only)']['eclipse_min']:.1f} |")
A('')
A('Horizons altitudes, V_inf and declinations agree with the published values to within about 1 km and about 1 deg (Rosetta 2005 dec_in -1.98 vs -2.81 and MESSENGER 32.25 vs 31.44 differ by under 1 deg because Horizons-based values are osculating at perigee).')
A('')
A('### 3a. Rebuild check: does my conventional force model reproduce the JPL trajectory?')
A('')
A('Starting from the Horizons state at perigee -6 h, I propagated with: point-mass Earth + EGM2008 degree/order 20 in a precessing, rotating Earth frame + Moon + Sun + sunlight pressure with eclipse + drag (estimate), then compared with Horizons at perigee +6 h (and the reverse, from +6 h back to -6 h). Point-mass alone misses by 35-292 km. The difference in osculating V_inf (Horizons minus my model) is the energy that the JPL reconstruction has and my conventional physics does not:')
A('')
A('| Flyby | Position miss at +6 h (km) | V_inf residual forward (mm/s) | V_inf residual backward (mm/s) | Published anomaly (mm/s) |')
A('|---|---|---|---|---|')
for n in FLYBYS:
    p=prop[n]; A(f"| {LABEL[n]} | {p['forward']['dr_km']:.3f} | {p['forward']['dvinf_mm_s']:+.3f} | {p['backward']['dvinf_mm_s']:+.3f} | {OBS[n][0]:+g} |")
A('')
A('Reading: for NEAR the Horizons trajectory carries +13.389 mm/s of energy that ordinary physics in my model does not produce, matching the published 13.46 +/- 0.01 mm/s to within 0.07 mm/s (about 0.5%). So the NEAR boost is visible in the public reconstruction and is not produced by gravity field, Moon, Sun, drag or sunlight. For the null flybys (MESSENGER, Rosetta 2007/2009, Juno) the residual is 0.18-0.61 mm/s, which sets the noise floor of this simple rebuild (my estimated spacecraft areas, mean atmosphere, no nutation). Galileo 1990 (-0.586) does not show its +3.92 in the Horizons file and Cassini shows -6.08; I cannot tell from the public file how each reconstruction handled the anomaly or thruster events (can\'t decide). Rosetta 2005 shows +0.697.')
A('')
A('## 4. Effect sizes, per flyby (asymptotic speed change, mm/s)')
A('')
A('Method (first-order perturbation along the Horizons trajectory, window perigee +/-6 h): for gravity, only the time-varying part of a potential can change the asymptotic energy, so dV_inf = -(1/V_inf) * integral of dU/dt at fixed position. For the rotating Earth field this is (w_E / V_inf) * integral of dU/d(longitude) dt. For non-gravitational forces dV_inf = (1/V_inf) * integral of a.v dt. Positive = speeds the craft up; negative = slows it ("slingstop").')
A('')
A('| '+H+' |'); A('|'+SEP+'|')
A('| **Published anomaly** | '+' | '.join(f"**{OBS[n][0]:+g}**" for n in FLYBYS)+' |')
ORDER = ['J2 (zonal bulge, static)','Zonals 2-50 (static)','Deg-2 tesseral (triaxial bulge x spin)','Geopotential 2-20 x spin','Geopotential 2-50 x spin','Geopotential 2-60 x spin',
 'Lense-Thirring frame dragging','GR Schwarzschild (static)','Moon third-body','Sun third-body','Solid Earth tides (k2)','Ocean tides (10 m bound, Moon-aligned)','Ocean tides (10 m, co-rotating extreme)',
 'Atmospheric drag (estimate)','SRP (shadow part only)','Earth albedo pressure','Earth IR pressure','Spacecraft thermal re-emission (hot/cold) bound','Lorentz force (10 V typical)','Lorentz force (1 kV charging bound)',
 'Solar neutrino push (overestimate)','Atmospheric neutrino push (bound)','Geoneutrino push (bound)','Graviton/gravitino handoff (SN1987A bound)','Graviton/gravitino handoff (solar-column bound)']
for k in ORDER:
    row=[]
    for n in FLYBYS:
        v=eff[n]['effects'][k]['asym']
        if k=='Lense-Thirring frame dragging': row.append('0 (no work)')
        elif k.startswith('Spacecraft thermal'): row.append(f'<= {v:.3g}')
        else: row.append(g(v))
    A(f'| {k} | '+' | '.join(row)+' |')
A('')
A('Context numbers (not asymptotic): largest swing of along-track energy inside the window, in mm/s equivalent: static J2 bulge 749-3,720 (it bends the path strongly but returns all the energy); Moon 67.4-571; Sun 66.6-285; GR Schwarzschild 0.017-0.040; Lense-Thirring integral of |a| dt 1.7e-4 to 5.0e-4 mm/s. The ocean-tide model (Moon-aligned, 10 m bound) reproduces Acedo\'s NEAR value: mine -0.00782 mm/s vs the 0.0078 mm/s magnitude (arXiv:1611.08142). The rotating geopotential reproduces Acedo\'s tesseral energy transfer for NEAR: mine -5.967 mm/s (EGM2008 to degree 50) vs the -5.953 mm/s (EGM96 to degree 360), arXiv:1611.08142 Table 1; my Rosetta 2005 albedo needs a factor 88.9 to reach 1.80 mm/s, consistent with ESOC\'s "~80 times larger" (Hoffmann & Budnik arXiv:2609.23482).')
A('')
A('### Inputs and labels for each effect')
A('')
A('- Static bulge J2, all zonals, GR Schwarzschild: exactly 0 asymptotic change (static, axially symmetric potentials conserve energy). Shown to make the point that the bulge by itself, at any approach angle, cannot give a net boost.')
A('- Triaxial bulge x spin, geopotential x spin: EGM2008 fully normalized coefficients to degree 60 from ICGEM (downloaded), Earth orientation by IAU 1976 precession + GMST, UT1 = TDB - 64 s (estimate), nutation and polar motion ignored (estimate). Degree 20, 50, 60 agree to 0.01 mm/s (converged).')
A('- Lense-Thirring: IERS-type formula with Earth spin angular momentum per mass 9.8e8 m^2/s; the force is perpendicular to the velocity in the geocentric frame, so it does no work (numerically 1e-20 mm/s, i.e. zero).')
A('- Moon, Sun: tidal (third-body) potential with Horizons ephemerides; the time-varying part over the +/-6 h window. These depend on the window length because the Moon\'s pull keeps acting far from Earth; they are fully modeled by navigators to ephemeris accuracy.')
A('- Solid tides: k2 = 0.30 (estimate, nominal Love number), elastic, aligned with Moon and Sun. Ocean tides: Acedo\'s model, 10 m tide height upper bound (arXiv:1611.08142), plus an extreme version where that bulge is frozen to the rotating Earth (estimate, deliberately too large).')
A('- Drag: estimate (Vallado exponential atmosphere table, mean solar activity; can be several times higher at solar maximum), Cd = 2.2 (estimate), atmosphere co-rotating.')
A('- Sunlight pressure: 4.56e-6 N/m^2 at 1 AU, Cr = 1.3 (estimate), cylindrical Earth shadow; only the part caused by eclipse is listed (the rest is a steady cruise force).')
A('- Earth albedo and IR: Bond albedo 0.29 and outgoing longwave 240 W/m^2 (standard CERES EBAF global means, Loeb et al. 2018, J. Climate 31, 895; values not downloaded, cited), Lambert-sphere phase law, force radial from Earth. Spacecraft hot/cold recoil: upper bound = 2/3 of the absorbed Earth light and IR pushed along-track the whole time, sign unknown (estimate).')
A('- Magnetic Lorentz force: IGRF-13 dipole (g10, g11, h11 from NOAA NGDC, downloaded) for each epoch, co-rotating plasma, spacecraft charge q = 4 pi eps0 R V with R = sqrt(area/pi); V = 10 V (typical, estimate) and 1 kV (severe charging bound, estimate).')
A('- Neutrinos (all deliberate overestimates: every interacting neutrino gives all its momentum to the craft, and the cross section is the high-energy value sigma/E = 0.677e-38 cm^2/GeV per nucleon (Formaggio & Zeller arXiv:1305.7513) pushed down to MeV energies, which overstates real MeV cross sections by about 1000x or more). Solar: Borexino pp flux (6.1 +/- 0.5 +0.3 -0.5)e10 cm^-2 s^-1 and 7Be (4.99 +/- 0.11 +0.06 -0.08)e9 (arXiv:1707.09279), mean pp energy 0.265 MeV (estimate), small 8B term (estimate); energy flux about 33.2 W/m^2. Atmospheric: about 1 cm^-2 s^-1 at about 1 GeV (estimate, order of magnitude). Geoneutrinos: about 5.3e6 cm^-2 s^-1 at the surface (Borexino arXiv:1909.02257 reference U + Th fluxes 2.8e6 + 2.5e6), 2 MeV (estimate).')
A('- Graviton/gravitino handoff (hypothetical): upper bound assuming all energy that neutrinos could lose to a hidden channel while crossing the craft is turned into a push on the craft. Bound 1 (SN1987A): the SN1987A neutrino burst arrived after 51.4 kpc with energy and timing consistent with the expected ~3e53 erg (Raffelt arXiv:hep-ph/0611350 energy-loss argument: any extra channel limited to roughly 1e19 erg/g/s), so in-flight loss is taken as at most 50% over 51.4 kpc (estimate), 3 m of craft. Bound 2 (solar matter): Borexino pp flux agrees with the solar model (5.98e10 and 6.03e10 cm^-2 s^-1, arXiv:1707.09279) to about 10%, after crossing about 1e12 g/cm^2 of solar matter (estimate), so loss per g/cm^2 is at most about 1e-13.')
A('')
A('Spacecraft mass and area used: ' + '; '.join(f"{LABEL[n]}: {SC[n][0]:g} kg, {SC[n][1]:g} m^2 ({SC[n][3]})" for n in ['GLL1','NEAR','CAS','ROS1','MES','JUNO']) + '.')
A('')
A('## 5. "Mis-model needed" (anomaly / effect size)')
A('')
A('Mission navigation teams already model the gravity field, Moon, Sun, tides, drag, sunlight pressure and (for Rosetta) albedo. For an effect to be the hidden cause, the navigators would have had to get it wrong by this factor (1 = 100% of the effect missing; negative = the effect would have to have the opposite sign). Only the six flybys with a nonzero anomaly are listed; for the null flybys any mis-modeled effect must instead stay below about 0.1 mm/s.')
A('')
MM = ['Geopotential 2-50 x spin','Deg-2 tesseral (triaxial bulge x spin)','Moon third-body','Sun third-body','Solid Earth tides (k2)','Ocean tides (10 m, co-rotating extreme)','Atmospheric drag (estimate)','SRP (shadow part only)','Earth albedo pressure','Earth IR pressure','Spacecraft thermal re-emission (hot/cold) bound','Lorentz force (1 kV charging bound)','Solar neutrino push (overestimate)','Graviton/gravitino handoff (solar-column bound)']
NN=['GLL1','GLL2','NEAR','CAS','ROS1','MES']
A('| Effect | '+' | '.join(LABEL[n] for n in NN)+' | Known accuracy of the model |'); A('|'+'|'.join(['---']*(len(NN)+2))+'|')
ACC={'Geopotential 2-50 x spin':'coefficient errors about 1e-3 of the effect (Acedo 1611.08142)','Deg-2 tesseral (triaxial bulge x spin)':'C22/S22 known to better than 1e-6 relative (EGM2008 sigmas)',
 'Moon third-body':'lunar GM and ephemeris: much better than 1e-6 relative','Sun third-body':'much better than 1e-6 relative','Solid Earth tides (k2)':'k2 known to about 1%',
 'Ocean tides (10 m, co-rotating extreme)':'bound is already far too large','Atmospheric drag (estimate)':'density uncertain by factor 2-10; drag can only slow the craft','SRP (shadow part only)':'eclipse timing well known; Cr/area to 10-20%',
 'Earth albedo pressure':'factor about 2','Earth IR pressure':'factor about 2','Spacecraft thermal re-emission (hot/cold) bound':'bound (already maximal)','Lorentz force (1 kV charging bound)':'bound (already maximal)',
 'Solar neutrino push (overestimate)':'already overestimated','Graviton/gravitino handoff (solar-column bound)':'already maximal'}
for k in MM:
    row=[]
    for n in NN:
        v=eff[n]['effects'][k]['asym']; o=OBS[n][0]
        if v==0: row.append('impossible (0)')
        else: row.append(f'{o/v:+.3g}')
    A(f'| {k} | '+' | '.join(row)+f' | {ACC[k]} |')
A('')
A('Static J2/zonal bulge, Schwarzschild and Lense-Thirring: impossible at any mis-modeling level, because they produce zero net energy change.')
A('')
A('Spin phase test (is Earth\'s rotation angle, i.e. the spin timing, mis-modeled?): the rotating-field energy transfer changes by only ' + ', '.join(f"{LABEL[n]} {spin[n]['sens_mm_s_per_deg']:+.4f}" for n in FLYBYS) + ' mm/s per degree of Earth rotation angle. One second of UT1 error is 0.0042 deg, so it moves the result by at most about 0.0004 mm/s. UT1 has been known to about a millisecond since the 1990s. Spin timing is not the cause.')
A('')
A('## 6. Fits across flybys (signs, sizes, nulls)')
A('')
y=fit['y']
A('Single-effect fits: the best single scale factor for each effect across all nine flybys (weighted by published sigma; Juno sigma assumed 0.1). chi2 of "no effect" = ' + f"{fit['fits']['Moon third-body']['weighted']['chi2_null']:.4g}" + '.')
A('')
A('| Effect | Best scale (weighted) | chi2 weighted | Best scale (unweighted) | rms residual unweighted (mm/s) |')
A('|---|---|---|---|---|')
for k,v in fit['fits'].items:
    w=v['weighted']; u=v['unweighted']
    if w['scale'] is None: A(f'| {k} | cannot (0) | {w["chi2"]:.4g} | cannot (0) | - |'); continue
    A(f"| {k} | {w['scale']:+.4g} | {w['chi2']:.4g} | {u['scale']:+.4g} | {u['rms']:.3f} |")
A('')
A('Anderson formula predictions vs observed (mm/s):')
A('')
A('| Flyby | Anderson formula, published declinations | Anderson formula, Horizons declinations | Observed |'); A('|---|---|---|---|')
for n in FLYBYS:
    ap=fit['anderson_pub'].get(n); ah=fit['anderson_horizons'][n]
    A(f"| {LABEL[n]} | {('%+.4f'%ap) if ap is not None else 'n/a'} | {ah:+.4f} | {OBS[n][0]:+g} |")
A('')
A('(Rosetta 2007 and 2009 "published declinations" column uses Acedo\'s quoted predictions 0.523 and 1.099 mm/s; Acedo quotes 6.3355 mm/s for Juno. Acedo\'s 0.523 for Rosetta 2007 used V_inf = 5.064 km/s, see note (b).)')
A('')
A('Combination fits (free scale per effect, signs free):')
A('')
for tag,v in fit['combo'].items:
    for wt in ('weighted','unweighted'):
        c=v[wt]
        A(f"- {tag} ({wt}): scales " + ', '.join(f"{k} = {x:+.4g}" for k,x in zip(c['keys'],c['coef'])) + f"; chi2 {c['chi2']:.4g} (no-effect {c['chi2_null']:.4g}); rms {c['rms']:.3f} mm/s; predicted " + ', '.join(f"{LABEL[n]} {p:+.2f}" for n,p in zip(FLYBYS,c['pred'])) + '.')
A('')
A('For comparison the one-parameter Anderson formula reaches weighted chi2 ' + f"{fit['fits']['Anderson formula (Horizons declinations)']['weighted']['chi2']:.4g}" + ' with scale ' + f"{fit['fits']['Anderson formula (Horizons declinations)']['weighted']['scale']:+.4g}" + ' (it fits the six original flybys but predicts +6.36, +1.09 and +1.00 mm/s for the null Juno, Rosetta 2009 and Rosetta 2007).')
A('')
A('![Effects chart](flyby_effects.png)'); A('')
# sections 7-11 (verdict, leftovers, caveats, needs, sources) are hand-written from these numbers in verdict_text.md
open('RESULTS.md','w').write('\n'.join(L) + '\n' + open('verdict_text.md').read)
print('ok', len(L))
