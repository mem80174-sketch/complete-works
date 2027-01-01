# Simulation & Test Coverage Table - Step 4 Quantum Round 2 

- **REGISTRY.json Totals:** 4,085 sims, 14 test suites, 17 registered sim scripts (backed up before update).
- **Master Rows Mapped:** 450 / 450 (0 unmapped).

| Knob ID | Dedicated Sim Function | Verification / Test Assertions | Gaps Found & Added |
|---|---|---|---|
| Q-R2-BOUNCE-RECAP-1 | sim_step4_quantum_round2_.py::run_upgrade_1 | 200,000-ray 3D Snell TIR MC; strict conservation eta_c + eta_herald < 1.0 across worst/middle/best | Added exact Zone 1/2/3 bounce coordinates (2.27-5.00, 5.00-12.38, >12.38 um) and side-herald tap accounting |
| Q-R2-PARITY-ROUTER-1 | sim_step4_quantum_round2_.py::run_upgrade_2 | 200,000-arrival bursty Markov MC; 32-point loop geometry sweep (R=20-300 um, Le=0.5-5 mm) | Added Setup A (0/2 vs odds), Setup B (0/1 vs evens), and 3-lane rounding-first filler/lowest-first router |
| Q-R2-4K-SPECIES-MAG-1 | sim_step4_quantum_round2_.py::run_upgrade_3 | Orbach phonon T1/T2 across 0.1/1.7/4.0/10.0 K; T/Y/3-star/6-star junctions; 150 m Dome cluster | Added dual-species SnV- + Si T-Center hybrid, 3-axis clock-transition bias, and Dome solar/cryo rack capacity |
| Q-R2-TRIPOD-SHOTTY-1 | sim_step4_quantum_round2_.py::run_upgrade_4 | 250,000-round MC QEC across d=5,7,9; 6 decoder architectures; 15-to-1 T-gate factory | Added 6-barrel (3x2) and 9-barrel (3x3) tripod Para-Shotty + next-cycle miss-light energy recycle + 68 ns Tier-2 |
| Q-R2-FADING-WAVE-1 | sim_step4_quantum_round2_.py::run_upgrade_4 | Spectral filter-function integral (4,000 log-spaced frequencies) with fixed 45% non-coherence gate floor | Added timed fading-dot envelope + short-burst destructive wave-interference & phase-matched bounce-back |
