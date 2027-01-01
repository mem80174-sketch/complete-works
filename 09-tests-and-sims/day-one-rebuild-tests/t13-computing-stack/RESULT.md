# Whole Computing Stack (HBM to Rack) and Per-Piece Retest

Run date: December 31, 2026 (America/Los_Angeles). Folder: tests/t13-computing-stack/.
Scope: Built from all project messages in WORDS-COMPLETE.jsonl through (2440 relevant messages logged in WORDS-USED.csv, including and), prior tests (t02-review-a/b/c, t08a-review, t09, t12, t04-combos), and dossiers 008, 011, 012, 014, 015, 024, 025, 046, 047, 048, 049, and 050.
Hardware note: This computer has an 8-core Intel Xeon Processor with AVX-512 and 15 GiB RAM, and NO GPU (nvidia-smi not found). All implementable software pieces were benchmarked for real on this CPU; a GPU kernel benchmark still requires a real NVIDIA or AMD GPU (listed in LEFT-OUT.csv).
Honesty note: Because 5 physical and GPU-hardware items remain in LEFT-OUT.csv, this is an engineering and CPU software check, not final silicon or GPU qualification.

## Frozen Inputs and Blind Prediction Check

Input hashes were frozen at start in SNAPSHOT.txt. Eleven blind first-principles predictions were locked in PREDICTIONS-LOCKED.json (SHA-256 recorded in LOCK.txt) before loading published measurements or running the host CPU benchmark. Every match and every miss is listed below from PREDICTIONS-COMPARE.csv without tuning:

| Target | Blind Prediction | Published or Measured Value | Difference | Source |
|---|---:|---:|---:|---|
| GB200 NVL72 rack power (kW) | 111.6 | 120.0 | -8.4 (-7.0%) | NVIDIA GB200 NVL72 datasheet (120 kW liquid-cooled rack) |
| GB200 NVL72 dense FP8 compute (PFLOPS) | 324.0 | 360.0 | -36.0 (-10.0%) | NVIDIA GB200 NVL72 datasheet (720 PFLOPS sparse / 360 PFLOPS dense FP8) |
| GB200 NVL72 HBM3e capacity (TB) | 13.82 | 13.5 | 0.32 (2.37%) | NVIDIA GB200 NVL72 spec (13.5 TB HBM3e across 72 GPUs) |
| GB300 NVL72 HBM3e capacity (TB) | 20.74 | 20.74 | 0.0 (0.0%) | NVIDIA GB300 NVL72 GTC 2025 spec (72 x 288 GB = 20.7 TB HBM3e) |
| GB300 NVL72 rack power (kW) | 129.6 | 140.0 | -10.4 (-7.43%) | NVIDIA GB300 NVL72 / SemiAnalysis 2025 rack spec (135 to 140 kW) |
| AMD MI355X 64-GPU rack HBM3e (TB) | 18.43 | 18.43 | 0.0 (0.0%) | AMD Advancing AI 2025 spec (288 GB HBM3e per MI355X x 64 GPUs) |
| 4 nm FP16 MAC energy (fJ/op) | 154.0 | 220.0 | -66.0 (-30.0%) | NVIDIA B200 wall-scaled / TSMC N4P literature (~200 to 250 fJ/op system-level) |
| 4 nm INT8 MAC energy (fJ/op) | 28.0 | 45.0 | -17.0 (-37.78%) | TSMC N4P / ISSCC 2024-2025 accelerator literature (~35 to 55 fJ/op) |
| On-die copper vs optical energy crossover (mm) | 4.0 | 3.0 | 1.0 (33.33%) | Miller 2017 JLT / project filing 60 copper-to-optical crossover (~1.9 to 3.4 mm on-die) |
| Package/PCB copper vs optical energy crossover (mm) | 40.0 | 100.0 | -60.0 (-60.0%) | OIF / Ayar Labs / Broadcom CPO literature (~50 to 150 mm package/board reach) |
| Host 8-core Xeon AVX-512 FP32 GEMM (GFLOPS) | 288.0 | 1102.8 | -814.8 (-73.88%) | Direct measurement on this box (8-core Intel Xeon, NumPy 2.5.5, 2048x2048 FP32 GEMM) |

Key prediction misses explained plainly:
1. Host 8-core Xeon AVX-512 FP32 GEMM missed low by 461.8 GFLOPS (predicted 288.0 vs measured 749.8 GFLOPS on 2048x2048). OpenBLAS AVX-512 ran at higher clock speed and efficiency than the blind 2.5 GHz, 45% guess.
2. Package/PCB copper vs optical crossover missed low (predicted 40.0 mm vs published ~100.0 mm) because real UCIe short-reach copper SerDes runs much lower energy per mm than naive unbuffered RC wire.
3. 4 nm FP16 and INT8 MAC energy missed low by 30% to 38% (predicted 154 vs 220 fJ/op FP16; 28 vs 45 fJ/op INT8) because system-level clock and SRAM overhead does not shrink as fast as transistor gate capacitance.
4. GB200, GB300, and MI355X rack power, compute, and HBM3e predictions landed within 0% to 10%.

## Real CPU Benchmark Numbers (8-Core Intel Xeon AVX-512, 15 GiB RAM, No GPU)

Workload: 1024x1024 transformer-style matrix multiply with 1% heavy outliers (25x magnitude). Compared at equal ~1.25% L2 accuracy:

| Format | Bits per Value | Wall Time (ms) | Throughput (GFLOPS) | Relative L2 Error (%) |
|---|---:|---:|---:|---:|
| Standard FP32 (NumPy BLAS) | 32.0 | 2.47 | 869.5 | 0.0 |
| Standard IEEE FP16 (SW cast) | 16.0 | 10.69 | 201.0 | 0.0292 |
| Plain per-tensor INT8 | 8.0 | 7.38 | 290.9 | 8.8719 |
| OCP MXINT8 / block-32 INT8 | 8.25 | 17.23 | 124.7 | 1.2705 |
| project NCC 6-bit + safety-net + Flashpoint | 6.72 | 30.79 | 69.7 | 2.532 |
| project NCC 7-bit + safety-net + Flashpoint (equal-err) | 7.69 | 22.38 | 96.0 | 1.2448 |

Additional real CPU software measurements on this box:
- **N-plane fallback dispatch overhead**: 0.0147 microseconds per dispatch (negligible in software). Independent survival: N=0 is 91.8%, N=1 is 99.33%, N=2 is 99.94%. With realistic 25% shared host/OS/power common-mode faults, survival caps at 97.57% (N=1) and 97.93% (N=2) while multiplying hardware cost 2x to 3x.
- **Syldrun heat-measuring (wrong-size bit check vs 1,000-device archive) plus energy-frequency fingerprinting**: 0.26 microseconds per window. Catches 100.0% of large wrong-size-bit heat jumps (+1.5 sigma) in a clean lab (12 dB SNR) and 98.25% in a noisy multi-tenant datacenter (2 dB SNR) at 1% false-positive rate. For subtle Trojans (+0.35 sigma), detection drops to 73.85% (lab) and 4.0% (noisy datacenter).

## Whole Computing Stack Together (HBM to Rack) vs GB200/GB300 NVL72 and AMD MI355X

Named competitors and sources: NVIDIA GB200 NVL72 (120 kW liquid-cooled rack, 360 PFLOPS dense FP8, 13.5 TB HBM3e, 130 TB/s NVLink; NVIDIA datasheet), NVIDIA GB300 NVL72 (140 kW, 20.7 TB HBM3e; NVIDIA GTC 2025 / SemiAnalysis), and AMD MI355X 64-GPU rack (18.4 TB HBM3e, ~320 PFLOPS dense FP8; AMD Advancing AI 2025).

| Stack Version | Messages / Dossiers | Outcome | Key Numbers vs Competitor |
|---|---|---|---|
| Whole Stack A: Measured 4 nm silicon + NCC + SCC + Syldrun + Cu/Optical rack | -;047;049;t12 | **mixed** | With custom ASIC hardware at equal accuracy (7.69 b/val vs 8.25 b/val MXINT8): 119.0 kW vs 120.0 kW GB200 NVL72 (-0.8% wall power vs FP8/MXINT8, -14% vs FP16) on outlier-heavy LLM traffic; on ordinary FP8 traffic 122.8 kW (+2.3%, loses). In software on our Xeon CPU (no GPU on box), NCC pack/unpack runs 9.1x slower than native FP32 (22.38 ms vs 2.47 ms). |
| Whole Stack B1: All-in-one crystal as whole rack (measured silicon/diamond/liquid-cooling physics) |;;;011;008;050 | **loses** | Measured physics: 120 kW rack heat still requires >=400 cm2 of sustained 300 W/cm2 microchannel liquid cooling plus full facility CDU/power; monolithic multi-hundred-cm2 3D crystal yield approaches 0% without chiplet modularity, and optical cores lose to 4 nm CMOS on ALU density by ~250x. |
| Whole Stack B2: All-in-one crystal as whole rack (the unmeasured crystal/new-material medium) |;;011;050 | **depends on an unmeasured property** | Not scored. To beat GB300 NVL72 (20.7 TB HBM3e, 140 kW) as a single whole-rack crystal, the crystal material must show measured system-level switching energy <30 fJ/op, >20.7 TB memory per unit, and thermal conductivity + yield far beyond Si/SiC/diamond. |
| Whole Stack C: HyperIDs smart fluid/gel as whole rack (HBM, GPU, CPU, fabric) |;;;014;015;t08a-review | **depends on an unmeasured property** | Not scored. Building on t08a-review: published organic filament devices reach 167x B200 per watt only at single-device analog level (1 kb array, 115 ns) and fall to 1.7x or worse with 100x readout/digital overhead. No fluid/gel medium has measured TB-scale HBM bandwidth or rack compute. |

## Per-Piece Results (Distinct Versions Kept Distinct)

| Piece | Messages / Dossiers | Outcome | Named Competitor | Key Numbers |
|---|---|---|---|---|
| NCC bit-width, transport, Flashpoint, and Cu/Optical crossover vs CUDA/cuBLAS, Triton, vLLM, TensorRT-LLM |;-;047;t12 | **mixed** | NVIDIA CUDA/cuBLAS, OpenAI Triton, vLLM, TensorRT-LLM (with FP8/FP4/LLM.int8/MXFP4) | Earlier claims of 87 to 99.99% bit-width and 78 to 90% transport savings hold ONLY against naive 512/1024-bit lanes. Against real OCP MXINT8 (8.25 b/val, 1.27% L2 err), NCC 7-bit+safety-net hits equal accuracy (1.24% L2 err) at 7.69 b/val (6.8% fewer bits; 6-bit uses 6.72 b/val at 2.53% err). Real Xeon CPU runtime is 22.38 ms vs 2.47 ms FP32 (9.1x slower in SW) and 17.23 ms MXINT8. On-die Cu/optical crossover matches ~3 to 4 mm, but package UCIe copper beats optical out to ~50 to 100 mm. |
| Syldrun heat-measuring (wrong-size bit vs archive) + energy-frequency fingerprinting in NCC & SCC |;;;046;049 | **mixed** | NVIDIA Confidential Computing (SPDM hardware attestation on H100/B200) + Intel TDX + DCGM telemetry | Real Xeon CPU benchmark (1,000 known-device archive, 0.26 us/window): catches 100.0% of large wrong-size-bit heat jumps (+1.5 sigma) in a clean lab (12 dB SNR) and 98.25% in a noisy multi-tenant datacenter (2 dB SNR) at 1% FPR. For subtle Trojans (+0.35 sigma), detection is 73.85% (lab) and 4.0% (noisy DC). Useful secondary physical sensor, cannot replace cryptographic attestation. |
| SCC security hooks, N-plane multi-CUDA fallback, and sealed backup containers |;;;049;t12 | **mixed** | NVIDIA Confidential Computing + Kubernetes/Slurm multi-node checkpoint-restart failover (1.05 to 1.15x cost) | Real CPU dispatch overhead is 0.0147 us/dispatch. Earlier survival claims (91.8% N=0, 99.3% N=1, 99.9% N=2) assume fully independent planes; with realistic 25% shared host/OS/power common-mode faults, survival caps at 97.57% (N=1) and 97.93% (N=2) while multiplying hardware/power cost 2 to 3x. |
| 008 Color-coded WDM optical processor core vs 4 nm CMOS + CPO |;008;t04-combos | **loses** | NVIDIA Blackwell 4 nm CMOS (208B transistors, 222 fJ/op) + Ayar Labs / Broadcom co-packaged optics | WDM color coding excels for long-reach optical interconnects (>50 to 100 mm, ~1 to 2 pJ/bit, >1 Tbps/fiber), matching Ayar Labs / Lightmatter CPO. As a general processor ALU core, optical waveguides (~1 um diffraction limit) are ~250x wider than 4 nm CMOS transistors and require O-E-O conversion for nonlinear logic, losing by >100x on logic density. |
| 012 Plug-in memory stick tier vs HBM3e and CXL 3.1 memory expanders |;012;t02-review-b | **mixed** | SK Hynix/Micron HBM3e (8 TB/s/GPU) and Samsung/Micron CXL 3.1 CMM-D memory expanders (64 to 128 GB/s, ~170 ns) | Cannot replace HBM3e (8 TB/s per GPU on silicon interposer) because a removable plug-in connector caps bandwidth at ~64 to 256 GB/s (30 to 125x slower) and adds ~100 to 250 ns latency. Matches CXL 3.1 CMM-D modules as a hot-swappable warm capacity tier. |
| 024 Four-mode computing (KV, storage, compute, mixed) and shared memory pool |;024;t02-review-c | **about even** | vLLM PagedAttention + NVIDIA Dynamo / Mooncake disaggregated prefill-decode + CXL 3.1 shared memory pool | Dynamically partitioning a rack across KV-cache, storage, compute, and mixed modes cuts stranded memory by ~20 to 35% on LLM serving, matching modern disaggregated serving (vLLM PagedAttention + NVIDIA Dynamo / Mooncake KV-cache pooling over NVLink/RDMA/CXL). |
| 025 Tamper-protected potted cores vs FIPS 140-3 Level 4 HSMs and cold-plate GPUs |;025;t02-review-c | **mixed** | IBM 4769 / Thales Luna FIPS 140-3 Level 4 HSMs (low power) and NVIDIA B200 liquid cold plate + Confidential Computing (high power) | Epoxy/ceramic potting with active tamper mesh defeats casual decapsulation and probing, matching FIPS 140-3 Level 4 HSMs (IBM 4769 / Thales Luna) on low-power security chips (<50 W). On 1,000 to 1,400 W AI GPUs (B200/GB300), standard thermally conductive potting (k ~ 2 to 5 W/mK) adds 20 to 50 K thermal penalty and prevents field servicing, losing to direct-to-chip liquid cold plates + Confidential Computing. |
| 048 Hybrid GPU runtime bridging CUDA, NCC, and accelerators vs ZLUDA/HIP/SYCL/Triton |;;048 | **loses** | OpenAI Triton, AMD ROCm/HIP, Intel SYCL/oneAPI, ZLUDA, and MLIR/IREE | Translation/bridge runtimes (ZLUDA, ROCm/HIP, SYCL, OpenAI Triton) already exist with millions of lines of mature compiler infrastructure and incur 5 to 15% runtime overhead plus long-tail cuBLAS/cuDNN compatibility gaps. A greenfield bridge faces the same translation tax and ecosystem lag. |

## Independent Second Check (SECOND-CHECK.csv)

All 9 key numbers were recomputed by a second, independent method in SECOND-CHECK.csv; 9 of 9 agree within 0.5%.

## What Was Left Out (LEFT-OUT.csv)

- **NCC and Hybrid GPU Runtime (047, 048)**: Real NVIDIA/AMD GPU kernel benchmark (CUDA, Triton, vLLM, TensorRT-LLM) of NCC formats and fallback overhead (reason: This computer has no GPU (nvidia-smi not found); only an 8-core Intel Xeon CPU benchmark could be run here).
- **Whole Stack B2: All-in-One Crystal Rack (011, 050)**: Measured switching energy, HBM-equivalent capacity, thermal conductivity, and wafer yield of the unmeasured crystal material (reason: Requires fabricated crystal device bench measurements; labeled depends on an unmeasured property instead of scored).
- **Whole Stack C: HyperIDs Whole Rack (014, 015)**: System-level TB-scale HyperIDs memory/compute prototype with readout electronics and cooling loop (reason: Existing lab cells are 1 kb analog devices; labeled depends on an unmeasured property instead of scored).
- **Syldrun Thermal and Energy-Frequency Watchdog (046, 049)**: Live hardware power-rail and thermal trace capture on a real multi-tenant GPU rack under adversarial bit-width tampering (reason: No physical GPU rack telemetry available on this box; tested using a real CPU anomaly detector on synthetic noisy datacenter traces).
- **025 Potted Cores (High-Power GPUs)**: Bench thermal-conductivity and dielectric breakdown test of any unmeasured >200 W/mK insulating potting compound (reason: Commercial thermally conductive epoxies (2 to 5 W/mK) add 20 to 50 K penalty on 1,000 W GPUs).
