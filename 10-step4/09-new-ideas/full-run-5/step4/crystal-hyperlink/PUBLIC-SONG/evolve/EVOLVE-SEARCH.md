# EVOLVE-SEARCH : LLM-free evolutionary optimization

Credit: the project, with the AI assistant review (project-tooling). Code: `evo_lib_.py`, `evo_run_.py`. Results: `EVOLVE-SEARCH-RESULTS-.json`. PNGs: `EVOLVE-ARRAY-STIFFNESS-.png`, `VOLLEY-HOLOGRAMS-.png`.

## A. 72-element 40/41 kHz array: phases and vortex charge for core stiffness
(mu,lambda)-ES, 72 phases, lambda=24, 120 generations, inits antiphase/l=1/l=2, seeds 4460-4461, f in {40, 41} kHz with the Q=20 transducer response. Objective: min(Kx,Ky,Kz) of the Gor'kov potential at the core, penalized if the net force moves the equilibrium >0.1 mm. BOM: 72 x 10 mm 40 kHz transducers (TinyLev class, Marzo, Barnes & Drinkwater, Rev. Sci. Instrum. 88, 085105, 2017) driven by an Arduino + dual H-bridge; phase control per element needs a multi-channel driver (Ultraino class: Marzo, Corkett & Drinkwater, IEEE TUFFC 65, 102, 2018). Fixed-phase two-group drive costs ~$60-90; per-element phase boards add ~$60-120 (still inside the $300 BOM only if the oil/smoke parts are shared).
- Best: 40.0 kHz, seed 4461, init antiphase; K = [0.000767, 0.000767, 0.01098] N/m. **Gain vs the hand antiphase design: x1.0003.** In other words, no gain: the simple still-point (antiphase) drive is already optimal. Vortex inits (l=1, 2) and 41 kHz all end weaker. Seeds 4460 and 4461 for every start.

## B. Stimulus schedule (12 x 5 min blocks: S song, C scrambled, N antiphase, Z silence, T TRM, K kicks)
12 blocks x 5 min; each block mean = type effect + random-walk drift (step 0.5 of white sd) + linear trend; GLS variance of each contrast; objective -sum log var (D-type). Best evolved order `ZKCSNTCSNTKZ` (GA seeds 4470-4472 all reach the same score). Variance gain vs a grouped order: T1_T6_song_locked (S-C) x2.4, T3_still_point (N-S) x6.5, FDT_kick (K-Z) x6.4, T2_nonreciprocal (T-S) x20.7. Against a simple alternating order: T1_T6_song_locked (S-C) x1.02, T3_still_point (N-S) x1.13, FDT_kick (K-Z) x1.11, T2_nonreciprocal (T-S) x1.28. Honest reading: most of the benefit comes from interleaving, which any sensible design already has. Gain = variance ratio (hand/evolved) per contrast = equivalent factor in run time. Randomization: the evolved order is a template; the prereg randomizes among the top-10 equivalent sequences with a logged seed so the order is not hand-picked.

## C. VOLLEY phase solver
Multi-focus holograms were built by backpropagation followed by ES refinement. Results are in `../virtual-bench/VIRTUAL-BENCH.md` section 6: parallel kicks lose to serial for radiation-force kicks.
