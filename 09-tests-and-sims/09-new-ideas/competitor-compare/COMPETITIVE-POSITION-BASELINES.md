# Where the owner stands - added PUBLIC baselines (Dec 4, 2026)

New file beside the earlier where-he-stands files; nothing earlier was changed. PUBLIC values only, each with its source. No filing, no packet.

## 1. NVIDIA HGX A100 8-GPU (historical data-centre baseline)

Source post: Cavemtech on X,. Checked against NVIDIA's HGX A100 datasheets and A100 datasheet.

| Item | Post | NVIDIA | Check |
|---|---|---|---|
| GPUs | 8x A100 (55,296 CUDA cores) | 8x A100 SXM; 6,912 CUDA cores each | 8 x 6,912 = 55,296, matches |
| Memory | 640 GB HBM2e | "Up to 640 GB" (A100 80GB datasheet, Nov 2020) | The May 2020 launch board was 40 GB per GPU (320 GB). 640 GB is the 80 GB-per-GPU version from Nov 2020 |
| Memory bandwidth | 16.3 TB/s | 2,039 GB/s per A100 80GB SXM | 8 x 2.039 = 16.3 TB/s, matches the 80 GB version |
| NVSwitch | 4.8 TB/s | "Total aggregate bandwidth 4.8 TB/s"; 600 GB/s GPU-to-GPU | matches |
| AI compute | 5 PF | 5 PF FP16 *with sparsity* (2.5 PF dense) | matches as a sparse figure |
| Heat | - | 400 W TDP per A100 80GB SXM (up to 500 W custom) | about 3.2 kW of GPU heat per board |

Today's NVIDIA HGX page lists HGX Rubin NVL8 at 2 TB HBM4, 130 TB/s memory bandwidth and 24 TB/s NVLink Switch. Against the A100 board that is 3.1x the memory, 8.0x the memory bandwidth and 5x the switch bandwidth.

Use for the items: a fixed historical point for the rack and crystal rack comparisons. About 3.2 kW of GPU heat per 8-GPU board is the same class as the 3.6 kW face load used in the hyper-unit heat comparison.

## 2. AMD: Qwen4 35B A3B on Ryzen AI Max+ and Radeon AI PRO R9700 (PC-tier baseline)

Sources: the AMD post on X  and AMD's blog "Run Qwen4 35B A3B on AMD Ryzen AI Max Agentic PCs and Radeon GPUs" (Dec 4, 2026).

**Model.** A 35B multimodal mixture-of-experts model plus 21B parameters of n-gram embeddings. It activates 3B parameters per token and has a native 1M-token context. Usable context depends on the memory left after the model is loaded.

**Measured token rates (AMD preliminary, hrx-loom 0.3.0, Q4_K_M, multi-token prediction 3):**
- Ryzen AI Max+ PRO 395, with Radeon 8060S graphics and VGM set to 32 GB: 92 tokens/s on Linux. On Windows, up to 79 tokens/s on a Ryzen AI Max.
- One Radeon AI PRO R9700 with 32 GB VRAM, in a Threadripper PRO 9965WX workstation with 64 GB of RAM: 191 tokens/s.

**Memory (PUBLIC, from AMD product pages).**
- R9700: 32 GB GDDR6, 256-bit, 640 GB/s peak.
- Ryzen AI Max+ 395: 256-bit LPDDR5X-8000, up to 128 GB shared. That gives 256 GB/s theoretical, worked out from the interface; AMD does not publish it as a figure.

The blog gives no total memory footprint for the model.

**Why the R9700 is about twice as fast.** Token generation is limited by memory bandwidth. Reading about 3B active weights at roughly 4.85 bits each (PUBLIC Q4_K_M average) is about 1.82 GB per token without multi-token prediction. That sets plain-decode ceilings of about 141 tokens/s (256 GB/s) and 352 tokens/s (640 GB/s). AMD's measured rates are 65% and 54% of those ceilings. The bandwidth ratio is 2.5:1 and the measured ratio is 2.1:1.

**Use for the crystal PC and crystal monitor all-in-one.** On local models of this kind, the speed of a crystal PC or monitor all-in-one follows its memory bandwidth to the weights:
- It matches the Ryzen AI Max+ tier at about 256 GB/s.
- It matches the R9700 tier at about 640 GB/s.

The short light and radio links (filed RACKLINK, PPA-16 section 8.16) raise link bandwidth between parts. They do not by themselves raise DRAM or HBM bandwidth. The crystal PC memory bandwidth is open (the input); no number is assumed here.
