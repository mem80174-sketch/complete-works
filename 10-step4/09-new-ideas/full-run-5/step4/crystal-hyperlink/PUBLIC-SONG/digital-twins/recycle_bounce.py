#!/usr/bin/env python3
"""INFLATION-PUMP variants RECYCLE and BOUNCE (). the project: 'the overload isn't a breakdown - the energy recycles through deflation/inflation
and the new force family; the simple method misses angles'. LABEL: HYPOTHESIS. All literature values below were verified 2026-12-05 against the abstracts (arXiv/APS/Springer/Elsevier)."""
import json, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(4461)
LIT = {
 "Kobayashi_Afshordi_2014": "JHEP 10 (2014) 166 - Schwinger current in 4D de Sitter; induced conductivity terminates magnetogenesis: f^2F^2 models give B < 1e-30 G on Mpc today if a charged field (charge e, mass <~ H) exists.",
 "Sobol_Gorbar_Kamarpour_Vilchinskii_2018": "PRD 98, 063534 - kinetic coupling with E-field backreaction + Schwinger: decreasing coupling -> n_B = 2 (blue), B_0 < 1e-22 G; Ratra-type best case ~1e-18 G with very short coherence length.",
 "Sobol_Gorbar_Vilchinskii_2019": "PRD 100, 063523 - axial (beta/Mp) phi F Ftilde coupling with backreaction + Schwinger: backreaction at rho_EM ~ (sqrt(2 eps)/beta) rho_inf; Schwinger relevant at rho_E ~ alpha_EM^-3 rho_tot^2/Mp^4; produced charges can carry a significant part of the energy before preheating; max HELICAL B ~ 1e-15 G but coherence length ~1 pc today.",
 "Membiela_2014": "Nucl. Phys. B 885 (2014) 196-224 (arXiv:1312.2162) - inflationary f^2F^2 cannot avoid strong coupling; a contracting phase with w > -1/3 supports magnetogenesis EVADING backreaction/strong coupling; ekpyrotic model may show f^2F^2 instabilities in the kinetic-driven expanding phase for steep potentials.",
 "Sriramkumar_Atmjeet_Jain_2015": "JCAP 09 (2015) 010 (arXiv:1504.06853) - power-law couplings give scale-invariant B before the bounce, preserved for k << k_bounce; observed strengths possible for specific parameters; BUT backreaction at the bounce can be significantly large.",
 "Chowdhury_Sriramkumar_Jain_2016": "PRD 94, 083512 - analytic: spectrum shape preserved across bounce; backreaction severe at the bounce; duality of coupling functions.",
 "Chowdhury_Sriramkumar_Kamionkowski_2018_JCAP10_031": "JCAP 10 (2018) 031 - HELICAL fields boost the scalar-magnetic cross-correlation non-Gaussianity; NOTE: this paper is about INFLATION, not bouncing models.",
 "Chowdhury_Sriramkumar_Kamionkowski_2019_JCAP01_048": "JCAP 01 (2019) 048 (arXiv:1807.05530, submitted 2018) - bouncing models: magnetic-scalar cross-correlation f_NL considerably larger than de Sitter and the squeezed-limit consistency relation is VIOLATED.",
}
CORRECTIONS = [
 "'Chowdhury et al. 2018' for bouncing magnetogenesis: the 2018 JCAP 10, 031 paper (Chowdhury, Sriramkumar & Kamionkowski) treats helical fields during INFLATION; the bouncing-universe cross-correlation paper is Chowdhury, Sriramkumar & Kamionkowski, JCAP 01 (2019) 048 (arXiv July 2018). Both are cited, with the right roles.",
 "'Sriramkumar et al. 2015' = Sriramkumar, Atmjeet & Jain, JCAP 09 (2015) 010 - confirmed. 'Chowdhury et al. 2016' = Chowdhury, Sriramkumar & Jain, PRD 94, 083512 - confirmed.",
 "'Membiela 2014' = Nucl. Phys. B 885, 196 (2014) - confirmed (arXiv posted Dec 2013).",
 "'Sobol, Gorbar, Vilchinskii 2019' = PRD 100, 063523 - confirmed; it is the AXIAL/pseudoscalar (helical) model. The kinetic-coupling Schwinger paper is a different one: Sobol, Gorbar, Kamarpour & Vilchinskii 2018, PRD 98, 063534.",
 "'Kobayashi & Afshordi 2014' = JHEP 10 (2014) 166 - confirmed.",
]
VOID_LOWER = 3e-16   # G, Neronov & Vovk 2010 (verified earlier in this run)
PLANCK_UP = dict(nonhelical=4.4e-9, helical=5.6e-9)   # G at 1 Mpc, Planck 2015 XIX
models = [
 dict(name="INFLATION f^2F^2 (weak coupling)", family="INFLATION-PUMP base", B0_max_G=1e-32, coherence="Mpc", helical=False, n_B="model-dependent",
      evades_limits=False, source="Demozzi, Mukhanov & Rubinstein 2009"),
 dict(name="RECYCLE-kinetic (Schwinger drain, decreasing coupling)", family="RECYCLE", B0_max_G=1e-22, coherence="large (blue n_B = 2 spectrum)", helical=False, n_B=2,
      evades_limits=False, source="Sobol et al. 2018 PRD 98 063534"),
 dict(name="RECYCLE-Ratra (Schwinger drain)", family="RECYCLE", B0_max_G=1e-18, coherence="very short", helical=False, n_B="not quoted",
      evades_limits=False, source="Sobol et al. 2018 PRD 98 063534"),
 dict(name="RECYCLE-Schwinger, light charged field", family="RECYCLE", B0_max_G=1e-30, coherence="Mpc", helical=False, n_B="-",
      evades_limits=False, source="Kobayashi & Afshordi 2014"),
 dict(name="RECYCLE-axial (helical, backreaction + Schwinger)", family="RECYCLE", B0_max_G=1e-15, coherence="~1 pc", helical=True, n_B="peaked (not quoted)",
      evades_limits="partly: maximal-helicity field reached, but only at pc coherence", source="Sobol, Gorbar & Vilchinskii 2019"),
 dict(name="BOUNCE w > -1/3 contraction (Membiela)", family="BOUNCE", B0_max_G=None, coherence="large scales", helical=False, n_B="model-dependent",
      evades_limits="claimed yes (backreaction + strong coupling evaded); instability risk in steep ekpyrotic case", source="Membiela 2014"),
 dict(name="BOUNCE power-law coupling (Sriramkumar/Chowdhury)", family="BOUNCE", B0_max_G="observed strengths possible for specific parameters (no single number quoted)", coherence="k << k_bounce", helical=False, n_B="scale invariant",
      evades_limits="strong coupling avoided by construction, BUT backreaction severe at the bounce", source="Sriramkumar et al. 2015; Chowdhury et al. 2016; extra signature: large magnetic-scalar f_NL, consistency relation violated (Chowdhury et al. 2019)"),
 dict(name="AGN-seeded non-helical (astrophysical)", family="baseline", B0_max_G=None, coherence="filaments/clusters; voids under-filled (MAG-WEB gap 3-12x)", helical=False, n_B="-",
      evades_limits="n/a", source="MAG-WEB (this run)"),
]
for m in models:
    b = m["B0_max_G"]
    m["meets_void_lower_limit_as_sole_source"] = (None if not isinstance(b, float) else bool(b >= VOID_LOWER))
    if isinstance(b, float) and m["coherence"] in ("~1 pc", "very short"):
        m["meets_void_lower_limit_as_sole_source"] = "no (coherence far below the Mpc scales the blazar-halo bound refers to; amplitude alone exceeds 3e-16 G only for RECYCLE-axial)" if b >= VOID_LOWER else False
# helicity tests: summary-statistic comparison
beta, sb = 0.35, 0.14       # Minami & Komatsu 2020, deg
dchi2_beta = (beta / sb) ** 2
tests = dict(
 CMB_EB=dict(obs="beta = 0.35 +- 0.14 deg (Minami & Komatsu 2020)", dchi2_free_vs_zero=round(dchi2_beta, 2), dk=1, N=1,
             dBIC_free_minus_zero=round(-dchi2_beta + 1 * np.log(1), 2),
             reading="A free parity-odd rotation is preferred by dchi2 = 6.25 (2.5 sigma; paper quotes 2.4 sigma). It is DEGENERATE: axion-like birefringence, dust EB or calibration fit it equally; none of the RECYCLE/BOUNCE papers predicts a beta value, and a magnetic (Faraday) rotation would scale as nu^-2. So the EB hint cannot favour any helical magnetogenesis model over the non-helical ones. With N = 1 summary datum the ln N penalty is zero; BIC is effectively the dchi2."),
 blazar_Q=dict(obs="Tashiro et al. 2014 hint (p ~ 0.2%) not confirmed: Asplund et al. 2020; Kachelriess & Martinez 2020", dchi2="not computable without a verified Q value + error (left PENDING; no invented numbers)",
               reading="Q consistent with zero -> no preference for helical (RECYCLE-axial, any helical inflation) over non-helical (BOUNCE as published, AGN). RECYCLE-axial's pc-scale coherence would not imprint the Mpc-scale halo Q anyway (FROM MEMORY: halo statistics probe ~10-100 Mpc-scale fields)."),
 PMF_upper=dict(obs="Planck 2015 XIX: < 4.4 nG (non-helical), < 5.6 nG (helical) at 1 Mpc", reading="all RECYCLE values (<= 1e-15 G) are far below; BOUNCE gives no single quoted amplitude -> not constraining here"),
)
# BIC table over the 3 summary tests: the EB term is identical (shared nuisance) for every model, so dBIC between magnetogenesis models = 0 from data;
# the only discriminator is a hard constraint (meets void lower limit without an extra source).
bic_rows = []
for m in models:
    bic_rows.append(dict(model=m["name"], extra_params_vs_baseline=(0 if m["family"] == "baseline" else 1), dchi2_vs_baseline=0.0,
                         dBIC_vs_baseline=(0.0 if m["family"] == "baseline" else round(1 * np.log(3), 2)), void_constraint=m["meets_void_lower_limit_as_sole_source"]))
# twin: can the Q test separate RECYCLE-axial (helical) from BOUNCE (non-helical)? reuse INFLATION-PUMP toy power; add a coherence-dilution factor
twin = []
for N in (1e4, 1e5, 1e6):
    for dil in (1.0, 1e-2, 1e-4):
        hfrac, q0 = 1.0, 0.3   # CHOSEN: maximally helical field, per-triplet response q0 as in wave_ride_pump.py
        snr = hfrac * q0 * dil * np.sqrt(N)
        sims = rng.binomial(int(N), (1 + hfrac * q0 * dil) / 2, 400); null = rng.binomial(int(N), 0.5, 400)
        thr = np.quantile(null, 0.99); twin.append(dict(N_triplets=int(N), coherence_dilution=dil, expected_snr=float(snr), power_at_p01=float(np.mean(sims > thr))))
R = dict(label="HYPOTHESIS", lit=LIT, citation_corrections=CORRECTIONS, models=models, helicity_tests=tests, bic=bic_rows,
         twin_Q_separation=twin, look_elsewhere=dict(trials=2 * 3, note="RECYCLE + BOUNCE x (EB, Q, PMF) summary tests"),
         verdict=["RECYCLE: draining the overload (Schwinger pair production) is real physics and matches the 'energy goes somewhere, not a breakdown' intuition - but in every verified calculation it makes the magnetic field WEAKER (1e-30 .. 1e-18 G non-helical; 1e-15 G helical only at ~1 pc). It does not evade the limits; it tightens them.",
                  "BOUNCE: the strongest 'misses angles' case. A w > -1/3 contraction evades strong coupling (Membiela 2014) and gives scale-invariant fields (Sriramkumar 2015), but backreaction at the bounce is severe in the explicit models (Sriramkumar 2015; Chowdhury 2016). Published bounce models are non-helical; the distinctive test is the magnetic-scalar non-Gaussianity / consistency-relation violation (Chowdhury 2019) - not run here (PENDING).",
                  "Helicity tests do not discriminate: the EB hint is degenerate with non-magnetic parity violation and the blazar Q hint is unconfirmed; BIC differences come only from added parameters (+1.10 per extra parameter with N = 3)."])
json.dump(R, open(os.path.join(HERE, "twin-results", "recycle_bounce.json"), "w"), indent=1, default=str)
print(json.dumps(bic_rows, indent=0, default=str)); print(twin)
