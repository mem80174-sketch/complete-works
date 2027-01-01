# Quantum Designs Full Inventory and Retest (035 to 038 and Molded Qubits)

Run date: December 31, 2026 (America/Los_Angeles). Folder: tests/t14-quantum-full/. Inventory: 6 distinct quantum designs and 91 quantum messages in WORDS-USED.csv, including Dec 17 molded lopsided-yet-uniform qubits and precision molds in 49.txt lines 1864 to 1865.

## Blind Predictions (PREDICTIONS-COMPARE.csv)

| Target | Blind Prediction | Published Value | Difference | Source |
|---|---:|---:|---:|---|
| 4 K thermal photon frequency kBT/h (GHz) | 83.35 | 83.35 | 0.0 (0.0%) | Exact CODATA 2018 kB*T/h at 4 K |
| 5 GHz transmon thermal photon count at 4 K (photons) | 16.17 | 16.17 | 0.0 (0.0%) | Bose-Einstein occupation 1/(exp(hf/kBT)-1) at 5 GHz, 4 K |
| Trapped-ion 2-qubit gate fidelity class (%) | 99.8 | 99.87 | -0.07 (-0.07%) | Quantinuum H2-1 (99.87% 2Q fidelity, 2024-2025) & IonQ Forte/Tempo (99.6 to 99.9%) |
| Silicon-photonic 2-photon HOM visibility class (%) | 99.5 | 99.5 | 0.0 (0.0%) | PsiQuantum Omega Nature 2025 manufacturable photonic chip (99.5% HOM, 99.98% 1Q) |
| 15 mK dilution fridge wall power per watt cooled (kW/W) | 100.0 | 100.0 | 0.0 (0.0%) | Bluefors LD/XLD dilution fridge (~15 kW wall for ~150 uW at 20 mK -> ~100,000 W/W = 100 kW/W) |

## Per-Item Results vs IonQ, Quantinuum, PsiQuantum, and IBM/Google

| Code | Name | Outcome | Named Competitor | Key Result |
|---|---|---|---|---|
| 035 | 4 K quantum computer | **loses** | IBM Heron / Google Willow (15 mK superconducting, 99.5 to 99.7% 2Q) & Intel/SQC 1 to 4 K spin qubits | 4 K saves ~100x cryo wall power vs 15 mK (~1 kW/W vs ~100 kW/W), but kBT/h = 83.3 GHz puts 16.2 thermal photons into a 5 GHz transmon, destroying coherence. Viable only for >100 GHz spin/optical qubits (still <100 qubits commercially). |
| 036 | Open-middle trapped-ion quantum computer | **depends on an unmeasured property** | Quantinuum H2-1 / Helios (56 to 98 qubits, 99.87% 2Q fidelity) & IonQ Forte/Tempo (36 #AQ, 99.6 to 99.9% 2Q) | Not scored. Open-middle optical access improves laser routing, but requires measured UHV ion heating rate (<10 quanta/s), stray-field shielding, and 2-qubit gate fidelity >=99.8% to match Quantinuum/IonQ. |
| 037 | Pure 3D all-photonic quantum computer | **depends on an unmeasured property** | PsiQuantum Omega (Nature 2025, silicon-photonic dual-rail, 99.98% 1Q, 99.5% HOM, 4 K SNSPDs) | Not scored. 3D photonic routing avoids planar crossing loss, but requires measured single-photon source efficiency >99%, waveguide loss <0.01 dB/cm, and 4 K SNSPD integration matching PsiQuantum Omega. |
| 038a | Trapped-ion and qubit devices (#341, #36) | **depends on an unmeasured property** | Quantinuum H2-1 (99.87% 2Q) & IonQ Forte/Tempo (99.6 to 99.9% 2Q) | Not scored. Device-level architectures require measured T1/T2 coherence times and two-qubit gate fidelities. |
| 038b | Molded lopsided-yet-uniform qubits and precision molds (49.txt lines 1864-1865, part 1310) | **depends on an unmeasured property** | IBM laser-annealed transmon frequency trimming & Quantinuum/IonQ atomic-identical ions (0% manufacturing spread) | Real Xeon CPU Monte Carlo (50k pairs, 3.6 ms): deterministic lopsided splitting + 10 MHz mold uniformity cuts frequency collisions from 22.5% to 0.000%. However, precision molding at nanometer superconducting-junction/quantum-dot tolerances is unmeasured physically, and trapped ions (IonQ/Quantinuum) are already atomically identical by nature. |
| Q-ALL | Whole quantum + classical hybrid rack (035-038 + NCC/SCC control) | **depends on an unmeasured property** | Quantinuum Helios + NVIDIA NVQLink / IBM Quantum System Two + NVIDIA CUDA-Q | Not scored. Classical control layer (NCC/SCC/Syldrun) runs cleanly, but whole-system quantum advantage depends entirely on unmeasured qubit gate fidelity (>=99.8%), coherence, and logical qubit count. |

## What Was Left Out (LEFT-OUT.csv)
- Physical UHV ion heating rates, single-photon source efficiencies, and nanometer mold coherence measurements (labeled depends on an unmeasured property).
