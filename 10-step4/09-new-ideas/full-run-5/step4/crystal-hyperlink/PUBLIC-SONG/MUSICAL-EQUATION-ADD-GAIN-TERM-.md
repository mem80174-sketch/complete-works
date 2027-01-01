# Musical equation addendum: explicit gain term (counter-decay)

the project, with the AI assistant review (project-tooling)

This is a **new file**. It does not overwrite `MUSICAL-EQUATION.md` or `MUSICAL-EQUATION-ADD-DRIP-COUNTER-.md`.

The frozen public equation remains

    s(t) = Σ_k σ_k A_k G_k(t) sin(2π f_k t + φ_k) + P(t) + F(t)

The plus-drip / counter-decay mix (a **new** WAV, original compose kept) adds three documented terms, then the same fade and −3 dBFS peak norm:

    s_plus(t) = s(t) + P_drip(t) + s_decay(t) + s_counter(t)

## Decay voice (not a health quantity)

P_Pb(t) is a sparse percussion of short tails (τ ≈ 0.06 s, ~900 Hz clicks). A busier train stands in for typical modern refined lead (published Pb-210 often 0.1–75 Bq/kg, sometimes higher); a much quieter train stands in for ancient Roman lead (published limits 4–7 mBq/kg, later <0.715 mBq/kg). This is a labeled contrast, not a linear Bq/kg map. Chemical toxicity is not nuclear emission. Pb-210 makes no geoneutrino-relevant IBD flux.

## Counter-decay / gain term

Radioactive decay cannot be reversed. The counter is energy storage and amplification, not un-decay.

    s_counter(t) = A_srf exp(−t/τ_srf) [sin(2π 528 t) + 0.4 sin(2π 792 t)]
                 + A_PT tanh(g t) sin(2π 396 t)

with τ_srf = 40 s (audible stand-in: Q = π f τ ≈ 6.6×10^4 at 528 Hz). Laboratory SRF cavities at Fermilab/DESY/ILC class have Q ~ 10^10–10^11 and much longer ring-down than this audible stand-in; the stand-in is labeled as such.

The tanh(g t) partner is a saturating PT-symmetric / exceptional-point style gain term: growth that cannot run away. A superconducting loop persistent current (decay times of years or more) is the DC analog of the same idea.

## Measurements (public, control-tested)

- Ring-down: decay-side tails are tens of milliseconds; the SRF stand-in is tens of seconds. Real SRF ring-down at Q ~ 10^10 is far longer still (τ = Q/(π f)).
- Gain: the PT partner is clamped by tanh; there is no runaway.
- Noise temperature: a linear phase-insensitive amplifier cannot beat the Caves 1982 quantum limit (Phys. Rev. D 26, 1817). Superconducting parametric amplifiers as used in ADMX-class axion haloscopes approach that limit; they do not go below it.
- Cooling context: superfluid He-4; T_c(Nb) = 9.2 K; NbTi ~ 9–10 K; YBCO ~ 92–93 K.

Inside/outside, overlays, and ODD-FINDER are applied to these stems with the same look-elsewhere correction as the rest of the public test. Flags are in `ODD-LIST.csv` (zero 'unexplained by model').

Audio: `PUBLIC-STEM-SRF-COUNTER-DECAY-` (decay percussion vs long-sustain SRF voice) and the plus-drip mix.

the numbers: 41, 18, 7, 9, 13. No date and no origin is recorded.
