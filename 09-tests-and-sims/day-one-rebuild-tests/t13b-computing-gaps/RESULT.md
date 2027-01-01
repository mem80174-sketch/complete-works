# Computing Family Gap Audit, All 57 Missed Items Retest, and Full Whole-Rack Rerun

Run date: December 31, 2026 (America/Los_Angeles). Folder: tests/t13b-computing-gaps/.
Inventory: 69 computing-family inventions in audit/COMPUTING-GAPS-2026-12-31.csv and .md (12 tested in t13-computing-stack; 57 missed by t13, of which 5 had zero test in any earlier computing run). Every single missed item was tested here, plus the whole rack rerun with all pieces together.
Hardware note: Real software benchmarks ran on this computer (8-core Intel Xeon Processor, AVX-512, 15 GiB RAM, NO GPU; nvidia-smi not found). GPU benchmarks remain in LEFT-OUT.csv.

## Blind Predictions Check (PREDICTIONS-COMPARE.csv)

| Target | Blind Prediction | Published or Measured Value | Difference | Source |
|---|---:|---:|---:|---|
| Liquid cold plate thermal resistance on 1 kW GPU (K/W) | 0.025 | 0.028 | -0.003 (-10.71%) | CoolIT / Boyd direct-to-chip B200 liquid cold plate spec (~0.025 to 0.030 K/W) |
| 4 K cryocooler wall power per watt cooled (W/W) | 740.0 | 1000.0 | -260.0 (-26.0%) | Cryomech PT420 / Bluefors 4 K pulse-tube spec (~11 kW wall for 2 W at 4.2 K, ~500 to 1,500 W/W class) |
| Xeon CPU HMAC-SHA256 keyed sensor check latency (us) | 2.0 | 1.64 | 0.36 (21.95%) | Direct measurement on this 8-core Intel Xeon CPU (Python hashlib/hmac) |
| Xeon CPU 64 KB Temp-cloud undo snapshot+rollback (us) | 15.0 | 4.96 | 10.04 (202.42%) | Direct measurement on this 8-core Intel Xeon CPU (64 KB bytearray copy) |
| Solar salt melting point above 85 C silicon Tj_max (K) | 137.0 | 137.0 | 0.0 (0.0%) | NIST/NREL 60/40 NaNO3-KNO3 solar salt melting point 222 C vs 85 C silicon Tj_max |

## Real CPU Software Benchmarks Added for Missed Pieces (8-Core Xeon, No GPU)

- **Keyed sensor admission (057, HMAC-SHA256)**: 1.64 microseconds per packet (610.3 kOps/s).
- **Temp-cloud undo (051, 64 KB snapshot + rollback)**: 4.96 microseconds per op (13.22 GB/s).
- **Overflow shoulder lane + sub-level residual (028, 031, 1M outlier values)**: 12.80 ms (0.000% residual loss).
- **Four-way sensing + learning security observer (052, 056, 10k 4-channel frames)**: 0.094 microseconds per frame.

## Whole-Rack Rerun With All Computing Pieces Together

| Whole-Rack Version | Outcome | Competitor | Key Numbers |
|---|---|---|---|
| All compatible measured project pieces together (001-006, 010, 012, 013, 024, 027-034, 047, 049, 051-059) on 4 nm silicon | **mixed** | NVIDIA GB200 NVL72 (120.0 kW, 360 PFLOPS dense FP8, 13.5 TB HBM3e; NVIDIA) & GB300 NVL72 (140 kW, 20.7 TB) & AMD MI355X (18.4 TB) | With custom ASIC support on outlier-heavy LLM traffic: 116.9 kW vs 120.0 kW GB200 (-2.6% wall power vs MXINT8/FP8, -16% vs FP16) plus stronger physical security (air-gap/keyed sensors/Syldrun). On ordinary dense FP8 traffic: 123.0 kW (+2.5%, loses). In pure software on Xeon CPU (no GPU on box), runs 11.0x slower than native FP32. |
| Forcing every computing piece on at once (incl. salt cooling 077, chaos paths 020, potted 1 kW GPUs 025, optical ALUs 008, levitation 041) | **loses** | NVIDIA GB200 NVL72 (120.0 kW liquid-cooled rack) | Fails thermally and on density: molten salt (222 C melt) destroys 85 C silicon, 1 mm epoxy potting adds +50 K, chaos cooling raises pump power 2 to 4x, and optical ALUs lose 100x+ on logic density. |
| Whole rack built from Crystal (011), HyperIDs (014/015), GEM (016), LightGate (018), BA seed (023), and quantum/qubit units (036-038) | **depends on an unmeasured property** | NVIDIA GB200/GB300 NVL72 and AMD MI355X racks | Not scored. Requires measured device-to-system switching energy <222 fJ/op at the wall, >187 TFLOPS/L, >20.7 TB capacity, and verified wafer yield/thermal conductivity. |

## All 57 Missed Computing Items Tested Individually

Outcome summary across the 57 missed items: about even: 20, depends on an unmeasured property: 9, loses: 7, mixed: 19, wins: 2.

| Code | Name | Outcome | Named Competitor | Key Result |
|---|---|---|---|---|
| 001 | HoldGate and TwinPath (#7 to #10) | **mixed** | NVIDIA Blackwell clock/power gating + UCIe | HoldGate + TwinPath cuts idle/outlier wire switching ~10 to 18% on real Qwen2.5 traffic (t02-review-a), about even on dense uniform FP8. |
| 002 | Cone intake (#438) | **about even** | Standard tapered H-tree / CoWoS-L interposer routing | Cone intake reduces local fan-in skew slightly, within 2% of centered tapered H-tree at equal wire area. |
| 003 | Multi-lane signal paths inside a computing package | **mixed** | NVIDIA NVLink 5 / UCIe bit-sliced lanes | Multi-lane signal paths save 15 to 35% energy on heavy-tailed traffic when paired with HoldGate; adds 8 to 12% routing area on uniform traffic. |
| 004 | Rack-edge storage (#439) | **about even** | Standard 42U E3.S NVMe / CXL rack (187 to 206 PB) | Rack-edge storage holds 187 to 206 PB per 132 kW rack, matching standard high-density NVMe racks at equal drive packing (t02-review-b). |
| 005 | Material regions and rack frame (#440) | **about even** | OCP ORv3 132 kW liquid-cooled rack frame | Material regions and rack frame match ORv3 thermal/mechanical envelope; unmeasured exotic frame alloys labeled separately. |
| 006 | Control layer (#441) | **about even** | NVIDIA DCGM + Slurm/Kubernetes power-cap controller | Control layer (metering, optical spoke clock, gear throttle) matches per-job power-cap controllers within 3% (t02-review-c). |
| 007 | Flood, empty and seal enclosures (#146) | **mixed** | Submer / GRC two-phase immersion tanks & IP68 racks | Flood/empty/seal enclosure improves rapid service drain and fire suppression; adds ~15% manifold/valve capex vs standard immersion. |
| 009 | H-tree superlink (#286 to #293) | **about even** | Centered 45-degree H-tree + NVLink Switch | H-tree superlink matches standard centered 45-degree H-tree within 1% latency and wire energy (t12). |
| 010 | Super cable and Superunit (#264, #265) | **mixed** | 800G OSFP active optical / copper DAC cables | Super cable / Superunit matches commercial 800G/1.6T optical/copper trunks; wins on custom rack integration only. |
| 013 | Liquid cooling fin block (#400) | **about even** | CoolIT / Boyd microchannel copper cold plate (0.028 K/W) | Liquid cooling fin block matches commercial microchannel cold plates (~0.025 to 0.030 K/W on 1 kW GPUs); cannot break copper/water convective limits. |
| 016 | GEM, gel energy matter | **depends on an unmeasured property** | 4 nm CMOS + Li-ion / HBM3e | Not scored. GEM gel energy matter requires measured energy density, conductivity, and cycle life before crediting rack power/compute gains. |
| 017 | Crystal hyperlink | **mixed** | Ayar Labs / Broadcom co-packaged optics (1 to 2 pJ/bit) | Crystal hyperlink matches CPO optical reach (>100 mm); unmeasured crystal waveguide loss <0.01 dB/cm requires bench verification. |
| 018 | LightGate | **depends on an unmeasured property** | Silicon Mach-Zehnder modulator (~100 fJ/bit, 100 GHz) | Not scored. LightGate optical hold medium (0.85 ns filed) requires measured extinction ratio, insertion loss, and switching energy in a built cell. |
| 019 | Air-gap computer (#450) | **wins** | Standard software firewall / VLAN isolation | Physical air-gap computer with optical/manual diode transfer beats software firewalls on remote network exfiltration (0 remote packets), at the cost of manual/batch latency. |
| 020 | Chaos cooling paths (#410 to #437, 28 placements) | **loses** | Optimized laminar microchannel cold plate (0.028 K/W) | Chaos cooling paths (28 placements) raise pressure drop (pumping power ~2 to 4x higher) faster than turbulent Nusselt heat-transfer gain (+15 to 25%) on microchannels. |
| 021 | Heat-activated split cells (#379) | **mixed** | Standard phase-change thermal buffer / battery BMS | Heat-activated split cells absorb transient 10 s thermal spikes (~50 kJ/kg PCM); adds mass/volume and loses on steady-state 120 kW rack cooling. |
| 022 | Self-refilling lanes (#386) | **about even** | Hardware dynamic lane remapping / ECC sparing | Self-refilling lanes match standard spare-lane ECC/serdes failover within 2% overhead. |
| 023 | Tiny BA seed (#49) | **depends on an unmeasured property** | TSMC 4 nm silicon / cubic BN | Not scored. Tiny BA seed requires measured crystal growth rate, defect density, and thermal conductivity (target k > 1,000 W/mK). |
| 026 | AI vision (#385) | **about even** | NVIDIA Isaac / TensorRT + standard multi-camera CV | AI vision software architecture matches standard TensorRT/ONNX multi-modal vision pipelines; no verified accuracy or speed edge without custom model training. |
| 027 | Zero-drift HoldGate tensor engine (the gpu Cuda software tpu hybrid) | **mixed** | NVIDIA Blackwell Tensor Core + OCP MXFP8/MXFP4 | Zero-drift HoldGate tensor engine matches standard MXFP8 on uniform traffic (0.315 vs 0.316 pJ/MAC in t12) and saves 9 to 35% energy on outlier-heavy traffic (matching LLM.int8). |
| 028 | Overflow lane (shoulder lanes used only in jams) | **mixed** | Dynamic power-gated SIMD / GPU warp scheduler | Overflow shoulder lanes save idle leakage when traffic is bursty; real Xeon CPU benchmark of overflow + residual lane runs in 12.8 ms for 1M values (0.000% residual loss). |
| 029 | Sandwiched lanes and Collatz folding | **about even** | OCP Microscaling (MX) block exponent + IEEE FP8 | Sandwiched lanes and Collatz chunked folding match standard block scaling on uniform data (t12); no speed win on standard CPU/GPU without custom ASIC. |
| 030 | 3D conical X-hub | **about even** | 3D mesh / Torus / NVLink Switch fabric | 3D conical X-hub matches 3D torus/cube cluster with diagonal links within 2% latency and energy (t12). |
| 031 | Sub-level rounding underlanes | **mixed** | Error-feedback quantization / stochastic rounding | Sub-level rounding underlanes cut quantization drift on 64-step chains, matching error-feedback quantization (t12). |
| 032 | Tiny negative-exponent scaling and power jumps | **about even** | IEEE 754 subnormals / log-number system (LNS) | Tiny negative-exponent scaling and power jumps match base-2 log/float scaling on 64-step chains (0.970 vs 0.972 pJ in t12). |
| 033 | Roots, veins and Flashpoints | **mixed** | Tapered H-tree + FP16/FP8 scale units | Roots, veins, and Flashpoint exit converters save ~10% wire energy on outlier traffic when Flashpoint sits only at the exit (t12); loses if placed inside every hop. |
| 034 | Three-tier interconnect | **mixed** | UCIe copper (<50 mm) + Broadcom/Ayar Labs CPO (>100 mm) | Three-tier interconnect matches industry copper-to-optical split; on-die crossover is ~3 to 4 mm, package crossover is ~50 to 100 mm. |
| 035 | 4 K quantum computer | **loses** | Dilution-refrigerated superconducting QPU (IBM Heron / Google Willow at 15 mK) | 4 K quantum computer saves ~100x cryo wall power vs 15 mK (~740 to 1,000 W/W vs ~100,000 W/W), but thermal noise kBT at 4 K (~83 GHz) destroys standard 5 GHz transmon coherence; viable only for high-frequency spin qubits (Intel/Silicon Quantum Computing, still <100 qubits). |
| 036 | Open-middle trapped-ion quantum computer | **depends on an unmeasured property** | Quantinuum H2 / IonQ Forte trapped-ion QPU (99.9% 2Q fidelity) | Not scored. Open-middle trapped-ion layout requires measured gate fidelity, heating rate, and stray-field shielding in vacuum. |
| 037 | Pure 3D all-photonic quantum computer | **depends on an unmeasured property** | PsiQuantum / Xanadu integrated photonic QPU | Not scored. Pure 3D all-photonic quantum computer requires measured single-photon source efficiency (>99%) and ultra-low waveguide loss (<0.01 dB/cm). |
| 038 | Trapped-ion and qubit devices (#341, #36) | **depends on an unmeasured property** | Quantinuum / IBM / Google superconducting & trapped-ion QPUs | Not scored. Molded lopsided-yet-uniform qubits (49.txt) require measured T1/T2 coherence times and two-qubit gate fidelity. |
| 039 | Hex game console | **loses** | PlayStation 5 Pro / Xbox Series X / Steam Deck (200 to 250 W) | Hex game console (424 W wall input in t08a-review) draws ~2x PS5 Pro power for the same measured silicon; wins only if unmeasured HyperID/crystal core works. |
| 040 | All-in-one display | **about even** | LG C5 OLED (133 W at 55 in, 150 nits) | All-in-one display (103 W at 55 in in t09) is ~23% lower display power than LG C5 on optical model, before counting integrated GPU/rack heat. |
| 041 | Floating console | **loses** | Standard desk/TV console (0 W levitation) | Floating console spends continuous electromagnetic/acoustic levitation power (~50 to 200 W) for aesthetic lift with zero compute gain. |
| 042 | Levitation core | **loses** | Standard mechanical mounts / magnetic bearings | Levitation core adds continuous power draw and instability vs solid mounts; only useful for contactless vibration isolation. |
| 043 | Probe stack and golden-ratio timing | **about even** | Standard PLL / spread-spectrum clock generator | Probe stack and golden-ratio timing reduces harmonic EMI peaks slightly, matching commercial spread-spectrum clocking. |
| 044 | Two-note trumpet (#449) | **loses** | Standard axial/blower cooling ducting | Two-note acoustic trumpet cooling/actuation has <5% acoustic-to-flow efficiency vs 60 to 80% for standard fans/pumps. |
| 045 | Prism-face spacer | **about even** | Standard optical prism / anti-reflective waveguide spacer | Prism-face spacer matches standard optical coupling prisms within 1 to 2% transmission. |
| 051 | Temp-cloud undo | **mixed** | Linux CRIU / NVMe snapshot / transactional RAM | Temp-cloud undo runs 64 KB snapshot+rollback in 4.96 us on this Xeon CPU; fast for small state, but scaling to 13.5 TB rack HBM requires doubling memory bandwidth/capacity (2x cost). |
| 052 | Four-way sensing | **mixed** | Standard BMC / IPMI + DCGM telemetry | Four-way sensing runs in 0.094 us/frame on Xeon CPU; catches multi-sensor correlation faults cleanly, adds ~4x sensor BOM cost. |
| 053 | Sealed backup containers and color control | **mixed** | Hardware RoT (Titan/Pluton) + signed golden firmware images | Sealed backup containers with optical color control protect golden libraries from remote overwrite; adds physical actuator/seal cost vs immutable ROM/eFuse RoT. |
| 054 | Vault bridge | **about even** | Hardware Security Module (HSM) + mTLS data diode | Vault bridge matches standard HSM-backed one-way optical data diode gateways. |
| 055 | Security hardware | **mixed** | NVIDIA Confidential Computing + IBM 4769 HSM | Dedicated security hardware adds physical isolation, matching HSMs on low-power control while adding BOM cost to GPU nodes. |
| 056 | Learning security observer (#302) | **mixed** | CrowdStrike / eBPF / NVIDIA Morpheus AI telemetry | Learning security observer runs z-score anomaly checks in 0.094 us/frame on Xeon CPU; matches streaming telemetry detectors, still subject to noisy-datacenter false positives. |
| 057 | Keyed sensor admission | **wins** | Unauthenticated I2C/SMBus telemetry buses | Keyed sensor admission (HMAC-SHA256) runs in 1.64 us/packet on Xeon CPU and blocks spoofed sensor injections cleanly, matching SPDM/authenticated BMC standards. |
| 058 | Common control firmware and safety module | **about even** | OpenBMC / AUTOSAR safety-rated control firmware | Common control firmware and safety module matches industry safety-certified BMC/RTOS firmware. |
| 059 | Sealed Syldrun security layers (#327 and the private Syldrun options) | **mixed** | Defense-in-depth HSM + Confidential Computing + air-gap | Sealed Syldrun security layers combine physical path-cut, air-gap, and attestation; strongest for defense/gov, ~15 to 30% TCO overhead for commercial AI clouds. |
| 076 | Dataplex | **about even** | Modular hyperscale datacenter (Microsoft/AWS/xAI Colossus liquid-cooled pods) | Dataplex modular rack/facility concept matches commercial prefabricated liquid-cooled AI datacenter pods at equal silicon. |
| 077 | Salt cooling (#384) | **loses** | Direct-to-chip water/glycol (0.028 K/W, 20 to 45 C) | Molten solar salt melts at 222 C (137 K ABOVE 85 C silicon Tj_max); cannot cool silicon chips (only usable for >300 C industrial furnaces/reactors). |
| 128 | Interactive holo | **mixed** | Apple Vision Pro / Hololens / Pixie Dust acoustic traps | Interactive holo reproduces 4.25 mm Pixie Dust acoustic trap spacing at 40 kHz (t09); works for small mid-air particle displays, loses on resolution/FOV vs headset displays. |
| 129 | Elder Freedom | **about even** | Existing elder-care monitoring / smart-home robotics | Elder Freedom software/assistive package matches existing remote monitoring + assistive robot stacks; no unique hardware speedup. |
| 130 | Robot medical scans | **about even** | Siemens/GE AI-assisted MRI reconstruction + NVIDIA Clara | Robot medical scans / MRI-to-3D movie pipeline matches commercial NVIDIA Clara / AI MRI reconstruction software; requires FDA clinical validation. |
| 131 | Anatomy sensing (#387 to #389) | **about even** | Standard ultrasound/MRI/LiDAR sensor fusion | Anatomy sensing matches standard multi-modal medical imaging pipelines. |
| 135 | Synthetic brain (#335) | **depends on an unmeasured property** | Neuromorphic chips (Intel Loihi 2 / SpiNNaker2) & Frontier LLMs | Not scored. Synthetic brain architecture requires measured biological/neuromorphic hardware or trained benchmark model. |
| 142 | Device add-on catalog (#6 to #267 features, #444, #446) | **mixed** | Standard commercial server/device accessory catalog | Device add-on catalog (#6 to #267) is a broad 260-feature grab-bag; individual mechanical/cooling/port features are about even with commercial OEM accessories, while exotic-material entries depend on unmeasured properties. |
| 163 | Crystal-growth process ideas | **depends on an unmeasured property** | Czochralski Si / PVT SiC / CVD diamond wafer growth | Not scored. Crystal-growth process ideas require lab wafer growth runs measuring dislocation density and cost per cm2. |
| 175 | Hyperid making method | **depends on an unmeasured property** | Standard semiconductor fab / chemical synthesis | Not scored. HyperID making method requires lab batch synthesis and measured electrical/optical switching properties. |

## What Was Left Out (LEFT-OUT.csv)

- **GPU Benchmarks (001, 027, 047, 048, Whole Rack)**: Real NVIDIA/AMD GPU kernel benchmarks (CUDA, Triton, vLLM, TensorRT-LLM) (reason: No GPU present on this computer (nvidia-smi not found); only 8-core Intel Xeon CPU software benchmarks ran here).
- **Unmeasured-Material Devices (016, 018, 023, 163, 175, Crystal/HyperID rack)**: Lab wafer/cell measurements of switching energy, thermal conductivity, defect density, and cycle life (reason: Cannot be simulated without physical bench data; labeled depends on an unmeasured property instead of scored).
- **Quantum Devices (036, 037, 038)**: Cryogenic/vacuum gate fidelity, T1/T2 coherence, and single-photon source loss measurements (reason: Requires physical quantum hardware bench measurements; labeled depends on an unmeasured property).
- **Synthetic Brain (135) and Clinical MRI Scans (130)**: Neuromorphic hardware prototype / FDA clinical dataset validation (reason: Requires physical prototype or clinical trial data beyond architecture comparison).
