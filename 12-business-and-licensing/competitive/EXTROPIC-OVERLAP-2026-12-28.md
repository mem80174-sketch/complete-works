# PRIVATE - Extropic Corp. (thermodynamic computing) vs. the project filings and private ideas

Prepared: Tuesday, Dec 29, 2026 (PT). Private report for project only. Not legal advice; a registered patent attorney should confirm any prior-art or claim-scope conclusion before it is relied on.

Trigger: project asked whether Extropic (founders Guillaume Verdon and Trevor McCourt) is a threat or overlap, because "I use heat measuring as well."

## 1. Bottom line

Extropic builds probabilistic computers. Its chips use the thermal noise inside ordinary transistors to make random samples (pbits), and those samples run energy-based and diffusion-like AI models at low energy. the filed work does not do this. Across all 61 filed texts there is no probabilistic or stochastic computing, no pbit, no Ising or annealing machine, no Gibbs or Boltzmann sampling, and no random-number generator built from noise. The word "thermodynamic" in the filings always means heat limits (Carnot, second law), not thermodynamic computing.

The heat measuring is a different use of heat. In Bundle 10 (64/235,581) claim 112, heat is one of four physical telemetry channels used to catch hidden or unauthorized compute for security. In the Dec 5, 2026 note , the "jiggly hiss heat floor" is a noise floor to measure against in the private detector-bench research. Neither generates random samples or computes with noise. Using heat or thermal noise as a signal is not something either side owns.

Rating: no real overlap found. The closest items share only a broad goal (lower-energy AI hardware, or mixed hardware) or the word heat. On prior art, every Extropic publication found has a priority date from Mar 24, 2023 to Nov 5, 2024, all before the first filing on Nov 23, 2026, so they would count as prior art against the owner where subject matter overlaps. Because no overlap was found, that date advantage does not bite on anything identified here. On market, Extropic sells a different kind of chip for probabilistic and generative workloads, aimed at beating GPUs on energy. That is indirect competition for low-energy AI attention, not a substitute for the filed designs. Nothing here suggests copying by anyone.

## 2. Extropic publications found

Sources: saved Google Patents and Justia copies in 12-business-and-licensing/competitive/extropic-src, plus the Justia and WikiPatents assignee lists. 27 publications were collected. 25 list Extropic Corp. or Extropic Computing Canada Corp. as assignee. Two early ones by Guillaume Verdon-Akzam (US 2025/0217434 A1 and US 2025/0217558 A1) show an assignment to QYBER CORP dated Feb 26, 2025; they are included because they describe the same hybrid thermodynamic approach. All are published applications; no granted Extropic patent was seen in these lists.

| Publication | Title (short) | Priority | Published |
|---|---|---|---|
| US 2025/0217434 A1 | Energy-based models on hybrid thermodynamic-classical system | 2023-03-24 | 2025-07-03 |
| US 2025/0217558 A1 | Thermodynamic chip architecture of hybrid system | 2023-03-24 | 2025-07-03 |
| US 2025/0165761 A1 | Self-learning thermodynamic computing system | 2023-06-16 | 2025-05-22 |
| US 2025/0238667 A1 | Gradients from measured synapse oscillators | 2024-01-22 | 2025-07-24 |
| US 2025/0238670 A1 | Natural gradient descent on thermodynamic chip | 2024-01-22 | 2025-07-24 |
| US 2025/0238675 A1 | Weights from ancilla oscillator measurements | 2024-01-22 | 2025-07-24 |
| WO 2026/035289 A2 | Learning with parameterized quantum-thermodynamic circuits | 2024-01-22 | 2026-02-12 |
| US 2025/0284562 A1 | Gibbs sampling methods using thermodynamic computing | 2024-03-07 | 2025-09-11 |
| US 2025/0284867 A1 | Thermodynamic computing relay gadget | 2024-03-07 | 2025-09-11 |
| US 2025/0284924 A1 | Superconducting thermodynamic neuron | 2024-03-07 | 2025-09-11 |
| US 2025/0284947 A1 | Thermodynamic computing softmax gadget | 2024-03-07 | 2025-09-11 |
| US 2025/0284948 A1 | Layer normalization architecture | 2024-03-07 | 2025-09-11 |
| US 2025/0284949 A1 | Transformer based architecture | 2024-03-07 | 2025-09-11 |
| US 2025/0284959 A1 | Mean-field forwards and backwards propagation | 2024-03-07 | 2025-09-11 |
| US 2025/0284998 A1 | Mixture of experts energy based model gadget | 2024-03-07 | 2025-09-11 |
| US 2025/0284999 A1 | Selection of experts energy based model gadget | 2024-03-07 | 2025-09-11 |
| US 2025/0373202 A1 | Relay gadget for multi-well potentials | 2024-06-04 | 2025-12-04 |
| US 2025/0390640 A1 | Emulating deep neural diffusion | 2024-06-21 | 2025-12-25 |
| US 2025/0390737 A1 | Weights from gradients stored on relay oscillators | 2024-06-21 | 2025-12-25 |
| US 2025/0390751 A1 | Training by diffusion recovery likelihood | 2024-06-21 | 2025-12-25 |
| US 2026/0031794 A1 | Configuring a circuit for samples from a target distribution | 2024-07-29 | 2026-01-29 |
| US 2026/0031800 A1 | Mixing voltage distributions for random variable sampling | 2024-07-29 | 2026-01-29 |
| US 2026/0039303 A1 | Combinations of inputs with bistable states | 2024-07-31 | 2026-02-05 |
| US 2026/0044167 A1 | Transistor arrangements for sampling circuits | 2024-08-08 | 2026-02-12 |
| US 2026/0081600 A1 | Samples from random walks on a graph | 2024-09-13 | 2026-03-19 |
| US 2026/0081601 A1 | Samples based on predetermined functions | 2024-09-17 | 2026-03-19 |
| US 2026/0127244 A1 | Thermodynamic computing swish gadget | 2024-11-05 | 2026-05-07 |

Core of the claims, from the claim text where it was readable:
- Oscillator family (for example US 2025/0238667 A1, claim 1 read): a thermodynamic chip of coupled oscillators implementing an engineered Hamiltonian, plus classical computers that read measurements from synapse oscillators to train an energy-based model. Link: https://patents.google.com/patent/US20250238667A1/en
- Transistor sampling family (claims read for US 2026/0031794 A1, US 2026/0031800 A1, US 2026/0039303 A1, US 2026/0044167 A1, US 2026/0081600 A1, US 2026/0081601 A1): tunable capacitance networks, metastable (bistable) circuits whose time spent in each state sets a probability, noise circuits and mixers, and probabilistic circuit modules that map inputs to sampled outputs. Example claim 1 of US 2026/0031800 A1: a metastable circuit producing a bistable state, two noise circuits, and a mixer producing a voltage distribution. Link: https://patents.google.com/patent/US20260031800A1/en
- Claims were not read for the rest; their abstracts and descriptions were used. Those describe relay oscillators, analog softmax, layer norm, transformer, mixture-of-experts and swish gadgets, Gibbs sampling hierarchies, diffusion training, a superconducting neuron driven partly by thermal noise, and a thermodynamic plus quantum processor.

Hardware and software (saved Extropic pages and arXiv copies):
- X0 test chip and XTR-0 desktop platform (CPU, FPGA, two TSU sockets), announced Oct 29, 2025. XTR-0 units were shipped to early adopters. https://extropic.ai
- pbits: programmable analog circuits that turn transistor thermal noise into random bits; also pdit, pmode, pmog primitives.
- Z1: production-scale TSU, described as taped out, with cards, sticks and clusters planned for early access in 2027.
- DTM paper, arXiv 2510.23972 (v2 dated Dec 10, 2025): https://arxiv.org/abs/2510.23972
- Torx, a stochastic differentiable programming framework, described as hardware agnostic.
- Thermalizers, a compiler of stochastic programs onto thermodynamic hardware, arXiv 2608.01615 (v2 dated Aug 13, 2026): https://arxiv.org/abs/2608.01615

Unpublished applications: US applications usually publish 18 months after their earliest filing. The newest Extropic publication found has priority Nov 5, 2024. Applications they filed after about mid-2025, including anything on Z1, Torx or Thermalizers, may exist but not yet be public. This review cannot see them.

## 3. project candidates checked

| project item | Where | Extropic side | Rating |
|---|---|---|---|
| Bundle 10, compute engines with security hardware, 64/235,581, claim 112: four telemetry channels including "heat and thermal integration", compared with temperature-normalized baselines to detect hidden compute, spoofed hardware or tampering | 02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt line 3326; description at lines 1429 to 1440 | Thermal noise is used to make randomness, not measured as a security signal. Temperature sensors appear only as cited references in US 2026/0044167 A1 (lines 894 to 895 of the saved copy). No security or tamper content found in Extropic texts. | None. Shared word "heat" only. |
| Bundle 01, compute bundle with hybrid GPU runtime, 64/225,561: observer telemetry unit checks timing, memory-access and thermal telemetry and can quarantine | work/txt/48.txt line 1777 | Same as above | None. Shared word only. |
| Dec 5, 2026 note:  | lines 14559 to 14560 | Extropic uses thermal (Johnson) noise as the randomness source inside pbits | Shared broad goal only, and only in the loose sense that both involve thermal noise. The note is about measuring a noise floor in detector research, not computing. |
| PPA-14, software bridge migrating GPU programs, 64/205,094, and Bundle 10 translator and dispatch across GPU/TPU/XPU | work/txt/14.txt; work/txt/60.txt lines 189 and 942 | Hybrid thermodynamic-classical system where classical hardware maps and delegates sampling to the thermodynamic chip (US 2025/0217434 A1, US 2025/0217558 A1); Torx and Thermalizers compile stochastic programs to their hardware | Shared broad goal only (running work across different hardware). Different mechanism and different target hardware. |
| Parked "ionic/neuromorphic co-processor" catalog entry (PICK-SC8), listed as parked until professional search | work/txt/31.txt line 1047; work/txt/36.txt line 4258 | Neuromorphic is named by Extropic only as one of several alternative low-energy approaches | Shared broad goal only (low-energy brain-like compute). Entry is a short catalog line. |
| PPA-15, defensive containment for malicious software agents, 64/205,101: random-number generation to keep marks and decoys unpredictable | work/txt/15.txt lines 697 to 699 | pbits and noise circuits produce random samples | None. Different purpose; no noise-based generator described on the side. |
| Bundle 001, quantum computing systems, 64/224,718, and Bundle 02 trapped-ion quantum hardware, 64/225,563 | work/txt/41.txt; work/txt/49.txt | WO 2026/035289 A2 uses a thermodynamic processor with a quantum processor to prepare mixed quantum states | None found. The quantum filings describe trapped-ion and photonic qubit hardware, not thermodynamic sampling. |
| PPA-17, color-coded optical processor core, 64/206,028: analog-to-digital and digital-to-analog lanes | work/txt/17.txt lines 556 to 566 | Analog probabilistic circuits | None. The analog lanes convert signals. |

Searches run over the 61 extracted filings: probabilistic, stochastic, pbit, Ising, anneal, QUBO, neuromorphic, spiking, in-memory, analog, random, entropy, noise, Johnson, thermal noise, Gibbs, Boltzmann, energy-based, Langevin, Monte Carlo, sampling, thermodynamic, compiler, dispatch, heterogeneous, thermal telemetry, temperature sensor, TRNG, PUF. Private and unfiled material under (including trade-secrets-private) was searched for the same probabilistic and thermal-noise concepts.

## 4. What became of the Dec 5 "jiggly hiss heat floor" idea

- The words,:  (line 14560). The surrounding messages (to, lines about 14520 to 14558) are about building a detector and getting "absolute perfect nothingness to measure against." the owner repeated  at (line 14767).
- Later handling: the Dec 19 item-level map lists as an "unmatched idea/instruction", not tied to any catalog item (line 4620). The Dec 20 Sunday Step 4 run added it as its own message knob in the combine (10-step4/step4-all-sunday-0928/private/INCLUSION-MATRIX-ALL-ITEMS-PRIVATE.csv line 6481).
- Developed form: the private detector-bench notes from Dec 16, 2026 include a GOLD-HISS rig that reads the Johnson noise of a thin gold film, with a two-amplifier cross-spectrum, to look for excess noise beyond standard physics (10-step4/09-new-ideas/full-run-5/step4/crystal-hyperlink/PUBLIC-SONG/virtual-bench/VIRTUAL-BENCH.md line 177; status PENDING-BENCH in PUBLIC-SONG/LEAK-LEDGER.md line 66).
- Filed? Not found in any of the 61 filed texts. The only "hiss" in the filings is "leak hiss" as an acoustic lane event in Bundle 005 (64/224,727), work/txt/45.txt line 1438, which is unrelated. No Johnson noise measurement appears in the filings.
- Public? A one-line entry, "GOLD-HISS cross-spectrum", is in the public vbench repository on GitHub (companion/science-notes/RULED-OUT.md line 125), confirmed by fetching the public raw file. That line names the test only.
- Dropped? No record found of the owner dropping it. It stayed as private, unfiled detector-bench research, with the test name public.

## 5. Scope and limits

- Read: abstracts and descriptions for all 27 collected publications; claim 1 text for US 2025/0238667 A1, US 2025/0238670 A1, US 2026/0031794 A1, US 2026/0031800 A1, US 2026/0039303 A1, US 2026/0044167 A1, US 2026/0081600 A1 and US 2026/0081601 A1, plus partial OCR claim text for US 2025/0217434 A1, US 2025/0217558 A1 and US 2025/0284947 A1. Many saved markdown copies stop at about 100k characters, so later description and claims can be missing.
- Not read: claims of the other publications. No USPTO image PDFs were downloaded and nothing was OCR'd in this pass.
- Not visible: unpublished Extropic applications.
- the side: keyword and concept searches over extracted text, not a line-by-line reading of every filing. Modeled speedups or savings in the filings were not used.
- No complementarity is claimed, because none concrete was found.
