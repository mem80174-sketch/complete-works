# RESULTS (+): the GPU block design, and package vs 3D stack vs hybrids

CONFIDENTIAL. the project, sole inventor. Private work notes. Not filed, not sent, not paid, not published. Not a legal opinion. Sims are first-order pointers, not proof. Every figure is model-only and needs bench. Generated (America/Los_Angeles).

## 0. The words (verbatim, logged in WORDS-MASTER.txt after a backup)
-: "?"
-: 
- Also logged: – (the "Partly gpu?" thread).

**The earlier words that decide the forks (they stand as answers on every card they fit):**
-: "?"
-: "1. One of each and combos/hybrids. …   … not microwaves … 5. All three and combos and hybrids"
-: "."
-: 
-: 
-: "."
-: "10, you always choose the secrets part …."
-: " … Even maker it small and flexible …."
-: "."
-: 
-: "."
-: 
-: "Stacking is more throughput faster more efficient."
- #0467 : "?"
- #0480 : "."
-: "."
- (Dec 1, shortly before): "?"

## 1. Plain answer: package, 3D stack, both, or hybrid?
**Both, as a hybrid, wins.** The best build stacks the compute in 3D (layers bonded straight on top of each other) and sets that stack on a flat 2.5D package base next to the memory (your towers and/or HBM). Then it adds your pieces: TwinPath/HoldGate light routes for the long trips, your towers, your #171 cooling channels between layers, cooling on both faces (two-phase where needed), and Syldrun control.

- **3D stack alone loses.** HBM-size memory will not fit on top of the logic, and the heat gets trapped. In the worst case it is over the one-face cooling limit.
- **2.5D package alone is the safe, lower tier.** It ships today (B200/Rubin class), but it leaves energy and latency on the table.
- **One single die fails.** It is over the reticle, DRAM can't share a logic die, and it costs 1.9–33x more per good unit .
- **Wafer-scale** is a P-only extreme (Cerebras WSE-3 route). It is kept, not the lead.
- **Your capsule tube** (chips around a coolant core) scored highest in the mid case. It is an anticipated form and needs bench work on seals, so it stays the P alternate.
- The plain hybrid is **public** (AMD MI300/MI355 stack compute dies on base dies, on a 2.5D interposer with HBM). **Your edge is the combination**: your optics, towers, channels, two-face cooling, capsule and Syldrun on top of the hybrid. That is combination-only, as in the / screens.

### Package comparison (power saved at the same work, low / mid / high %, vs a plain vendor GPU)
| # | Option | Saved % | Heat OK (1-face/2-face limits) | Compute per footprint (x) | Stack yield | Public / the | Verdict |
|---|---|---|---|---|---|---|---|
| PK6 | PK5 + 2-4 folded logic layers (cube/fold) + CrSb idle-hold layer | 18.1 / 31.6 / 38.1 | ok/ok/ok | 1.80 / 2.85 / 3.88 | 0.946 / 0.974 / 0.991 | combination-only | **P lead** |
| PK7 | Capsule tube hybrid : facets around a coolant core, ring/torus links | 18.1 / 31.9 / 38.1 | ok/ok/ok | 1.80 / 3.80 / 3.88 | 0.946 / 0.974 / 0.991 | ANTICIPATED form; combination-only | P alternate (bench) |
| PK5 | Hybrid 3.5D + the pieces: TwinPath/HoldGate optical global, towers, #171 interleaved channels, two-sided/two-phase cooling, Syldrun control | 18.1 / 31.1 / 37.0 | ok/ok/ok | 1.80 / 1.90 / 1.94 | 0.975 / 0.988 / 0.996 | combination-only on PUBLIC hybrid | **M lead** |
| PK9 | Wafer-scale with spare tiles + the towers (P-only extreme) | 17.4 / 30.0 / 35.6 | ok/ok/ok | 0.90 / 0.95 / 0.97 | 1.000 / 1.000 / 1.000 | PUBLIC route (Cerebras) | P-only extreme |
| PK3 | 3D stack only: memory/logic stacked, no interposer | 18.1 / 31.1 / 38.1 | OVER/ok/ok | 1.67 / 1.90 / 3.88 | 0.946 / 0.974 / 0.991 | 3D SoIC PUBLIC | FAIL alone (capacity + worst-case heat) |
| PK2 | 2.5D package: own GPU chiplets + CPU core #36 + HBM/towers on the #11 base/interposer | 15.6 / 25.8 / 29.3 | ok/ok/ok | 0.90 / 0.95 / 0.97 | 1.000 / 1.000 / 1.000 | 2.5D CoWoS-class is PUBLIC (B200/Rubin) | **C lead** |
| PK0 | GPU-v5 partial: the pieces around/inside a vendor GPU (HGPUIMPROVE1) | 15.6 / 25.8 / 29.3 | ok/ok/ok | 0.90 / 0.95 / 0.97 | 1.000 / 1.000 / 1.000 | vendor GPU public; the pieces the | build-chain step 0 / buyer option |
| PK1 | Board-level SUPERUNIT #265 (separate packages on the rack board) | 9.0 / 15.9 / 18.0 | ok/ok/ok | 0.90 / 0.95 / 0.97 | 1.000 / 1.000 / 1.000 | the filed (PPA-16) | C floor (filed #265) |
| PK4 | Hybrid 3.5D: 3D compute-on-base-die + 2.5D interposer with HBM | 3.0 / 7.1 / 10.9 | OVER/ok/ok | 1.67 / 1.90 / 1.94 | 0.975 / 0.988 / 0.996 | PUBLIC (AMD MI300/MI355) | public baseline only |
| PK8 | Monolithic single die (everything on one die) | 0.0 / 0.0 / 0.0 | ok/ok/ok | 0.90 / 0.95 / 0.97 | 1.000 / 1.000 / 1.000 | - | FAIL (low-ranked, kept listed) |

Saved % for the options = the registered GPU-v5 loop (15.6 / 25.8 / 29.3 %) plus the extra from 3D short links (public 2.5D 0.25–0.6 pJ/b vs 3D 0.015–0.05 pJ/b) and folded global wires, minus a hotter-stack leakage penalty. The leftover shares are ASSUMED ranges (F_REM 5–10 %, leak +2–10 % of static, global leftover 3–7 %). PK4 has no GPU-v5 pieces, so it shows only the bare 3D gain, and in the worst case its 2-layer stack is over a one-face cold plate. PK1 (board level) gains only from the GPU-v5 pieces and loses some to board hops (ranges sorted).

Chip-to-chip (reused): keeping chip-to-chip messages inside one package gives **1.04 / 1.17 / 1.50x** decode speed and saves **88.9 / 93.5 / 97.8 %** of inter-chip data-movement energy (data-movement share only). The hybrid tiers (M, P) get the full benefit. C gets most of it, because CPU core, GPU and memory share one 2.5D package. PK1 does not.

## 2. Build chain : partial first, then the upgraded full GPU
| Step | Tier | What it is | Status |
|---|---|---|---|
| 0 | Buyer option (lowest) | **GPU-v5 partial (HGPUIMPROVE1):** your towers, TwinPath/HoldGate optical routes, cooling and latch-driven power control **around and inside a vendor GPU**. Saves **15.6 / 25.8 / 29.3 %** GPU power at the same work (the 16 Nov loop), so it is better than the stock part it wraps. License-into-makers path. | On record since Nov 16; in PN-8E1 as numeral 4866 (filed Nov 30) |
| 1 | **C** | **Your own GPU, 2.5D package (PK2):** your own compute tiles + CPU core #36/#214 + HBM4-class memory and/or towers on your #11 base, RACKLINK #266 to the rack | Block design below; concept in PN-8E1 (HGPUOWN1, numeral 4958) |
| 2 | **M** | **Hybrid 3.5D (PK5):** 2 compute layers bonded on a base die, on the 2.5D base with towers + HBM, TwinPath/HoldGate long routes, #171 channels, two-face cooling | Block design below |
| 3 | **P** | **Hybrid + 4 folded logic layers (PK6)** in your cube layout, CrSb idle-hold layer, 2x package power on about the M footprint; **capsule tube (PK7)** as the P alternate | Block design below; needs bench |
| P-max | P only | Wafer-scale with spare tiles + towers (PK9) | Extreme, partner-only |

Every lesser step stays a selectable buyer option (C<M<P rule).

## 3. GPU block design per tier (model-only; peak = 2 x units x MAC/unit/cycle x clock)
How the numbers are set. The **units are fixed in silicon**, sized so the newest-node efficiency fills the power budget at a 2.0 GHz clock. In worse cases the chip is **power-capped**, so it runs at a lower clock rather than over budget. The budget classes are the GPU-v5 reference classes: T1 130 W, T2 600 W, T3 1,200 W (public B200-in-GB200 cap) and T4 1,800 W (GPU-v5 assumption). P runs 2x the budget on about the M footprint, which needs your power delivery and two-face cooling (bench). Efficiency base (FP8 dense, same-node public): **4.5 TF/W** (B200 HGX, official) / **5.56 TF/W** (Rubin lower bound: NVL72 227 kW / 72) / **9.72 TF/W** (Rubin if about 1.8 kW, a reported figure, not official), divided by (1 − the saving). Unit size upper bound: 10.7 mm² per 8,192-MAC unit (B200: two reticle-limited dies, 160 physical SMs, 858 mm² reticle).

| Size | Tier | Package | Budget W | Units | FP8 MAC/unit/cycle | Effective clock GHz (low/mid/high) | **Peak FP8 dense PF** | FP16 PF | FP4 PF | Logic layers | Silicon mm² (upper) | Footprint mm² | W/mm² | Cooling OK |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 edge | C | PK2 | 130 | 108 | 4096 | 0.78 / 1.10 / 2.02 | **0.69 / 0.97 / 1.79** | 0.35 / 0.49 / 0.89 | 1.39 / 1.95 / 3.57 | 1 | 579 | 579 | 0.22 | ok/ok/ok |
| T1 edge | M | PK5 | 130 | 60 | 8192 | 0.73 / 1.07 / 2.04 | **0.71 / 1.05 / 2.01** | 0.36 / 0.52 / 1.00 | 1.43 / 2.10 / 4.01 | 2 | 644 | 322 | 0.4 | ok/ok/ok |
| T1 edge | P | PK6 | 260 | 124 | 8192 | 0.70 / 1.04 / 2.01 | **1.43 / 2.11 / 4.08** | 0.71 / 1.06 / 2.04 | 2.86 / 4.23 / 8.16 | 4 | 1330 | 332 | 0.78 | ok/ok/ok |
| T2 workstation | C | PK2 | 600 | 504 | 4096 | 0.77 / 1.09 / 2.00 | **3.20 / 4.50 / 8.25** | 1.60 / 2.25 / 4.12 | 6.40 / 8.99 / 16.50 | 1 | 2703 | 2703 | 0.22 | ok/ok/ok |
| T2 workstation | M | PK5 | 600 | 284 | 8192 | 0.71 / 1.04 / 1.99 | **3.30 / 4.84 / 9.26** | 1.65 / 2.42 / 4.63 | 6.59 / 9.69 / 18.53 | 2 | 3046 | 1523 | 0.39 | ok/ok/ok |
| T2 workstation | P | PK6 | 1200 | 576 | 8192 | 0.70 / 1.03 / 2.00 | **6.59 / 9.75 / 18.83** | 3.30 / 4.88 / 9.42 | 13.19 / 19.51 / 37.67 | 4 | 6178 | 1544 | 0.78 | ok/ok/ok |
| T3 datacentre | C | PK2 | 1200 | 1008 | 4096 | 0.77 / 1.09 / 2.00 | **6.40 / 8.99 / 16.50** | 3.20 / 4.50 / 8.25 | 12.80 / 17.98 / 33.00 | 1 | 5405 | 5405 | 0.22 | ok/ok/ok |
| T3 datacentre | M | PK5 | 1200 | 564 | 8192 | 0.71 / 1.05 / 2.00 | **6.59 / 9.69 / 18.53** | 3.30 / 4.84 / 9.26 | 13.19 / 19.37 / 37.05 | 2 | 6049 | 3024 | 0.4 | ok/ok/ok |
| T3 datacentre | P | PK6 | 2400 | 1148 | 8192 | 0.70 / 1.04 / 2.00 | **13.19 / 19.51 / 37.67** | 6.59 / 9.75 / 18.83 | 26.37 / 39.01 / 75.34 | 4 | 12312 | 3078 | 0.78 | ok/ok/ok |
| T4 hyperscale | C | PK2 | 1800 | 1512 | 4096 | 0.77 / 1.09 / 2.00 | **9.60 / 13.49 / 24.75** | 4.80 / 6.74 / 12.37 | 19.19 / 26.98 / 49.49 | 1 | 8108 | 8108 | 0.22 | ok/ok/ok |
| T4 hyperscale | M | PK5 | 1800 | 848 | 8192 | 0.71 / 1.05 / 2.00 | **9.89 / 14.53 / 27.79** | 4.95 / 7.26 / 13.89 | 19.78 / 29.06 / 55.58 | 2 | 9095 | 4547 | 0.4 | ok/ok/ok |
| T4 hyperscale | P | PK6 | 3600 | 1724 | 8192 | 0.70 / 1.04 / 2.00 | **19.78 / 29.26 / 56.50** | 9.89 / 14.63 / 28.25 | 39.56 / 58.52 / 113.01 | 4 | 18490 | 4622 | 0.78 | ok/ok/ok |

**Footprint limits:** T4-C at about 8,100 mm² needs the 9.5-reticle CoWoS-L class (TSMC, 2027). T3-C/M and T4-M fit within it. P stacks 4 layers, so its footprint stays near M's.

### Per-unit and per-block contents (selectable; sealed Optional implementations OI-1..OI-6 where the choice is mine, not the)
- **Unit (tile):** matrix/tensor engine (C 4,096; M/P 8,192 FP8 MAC per cycle; FP16 at half rate, FP4 at double rate, as on B200/MI355X), vector/shader lanes, and the raster/texture block in the graphics SKU (graphics day-one **and** compute-first, both kept). Formats: all public formats plus the block-shared scale + catch-net (/; registered sim: 0.43 → 0 underflow loss in the wide-spread case).
- **On-tile SRAM:** C 512 KB, M 768 KB, P 1 MB per unit (registers + L1/shared). Public anchors: B200 256 KB L1 + 256 KB RF + 256 KB TMEM per SM; MI355X 160 KB LDS + 32 KB L1 per CU.
- **Last-level cache:** C 0.5 MB, M 1 MB, P 2 MB per unit. For example, T3: C 504.0 MB, M 564.0 MB, P 2296.0 MB. Public anchor: MI355X 1 MB/CU (256 MB Infinity Cache). In M/P it sits in the 3D-bonded base die.
- **Floorplan:** each layer is a 2D tile mesh. M folds to 2 layers, P to 4, in your **cube** form. Average hops for 4,096 tiles: 2D 42.7 → 3D cube 15.9 → hypercube-style optical long links 6.0. Rubik-style rotation is done as a logical remap (ns), not mechanically. The Cube-movie fixed-cycle link schedule is kept selectable.
- **Interconnect:** electrical wires below about 7.5–11 mm (registered crossover where optical beats copper). **TwinPath optical + HoldGate latches** above that, and for the hypercube jumps. Hybrid-bond vertical links between layers (0.015–0.05 pJ/b public). Safe waves/radio are a selectable short-route option; microwaves are parked . **CPU core #36/#214** is a chiplet in the same package (one thing on the rack, /). Your super path #261 serves as the bypass route. **RACKLINK #266 / SUPERUNIT #265 / H-tree #286** link to the rack.
- **Memory:** C = HBM4-class (public anchor Rubin 19.2 TB/s) + towers beside. M = towers + HBM hybrid. P = towers as main memory with HBM optional. Registered tower result: 14.7 / 29.5 / 83.4 % memory-path energy saved vs HBM2-class. The GPU-v5 tower TB/s figures were set at their own package caps and are **not** restated at these budgets.
- **Power/heat per block** (GPU-v5 split, at budget; e.g. T3-M 1,200 W): static 300 W, arithmetic 360 W, memory path 216 W, global/die-to-die 162 W, local 162 W. Syldrun (HSYLCTL1) times bursts, gates and cooling. HoldGate activity predicts power/cooling needs (HHGPREDICT1). The **CrSb idle-hold** layer (P) cuts average power **0.25 / 3.6 / 14.25 %** when parts sit idle. That does not raise peak.
- **Cooling:** C runs on a one-face cold plate or direct liquid (limit about 1–2 W/mm²). M/P use two-face cooling with your #171 channels between layers and two-phase where needed (2–8 W/mm² upper bound). Package skin h needed is 3,500–12,500 W/m²K .

### Versus the best public GPUs
- **Per watt (fair, same node):** your tiers reach FP8 dense **C 5.33 / 7.49 / 13.75, M 5.49 / 8.07 / 15.44, P 5.49 / 8.13 / 15.70 TF/W**. Public: MI355X 3.59, B200 HGX 4.5, Rubin at least 5.56 (bound) and about 9.72 if about 1.8 kW (reported, not official).
- **Same node, same power as Rubin:** compute-bound throughput is **C 1.19 / 1.35 / 1.41x, M 1.22 / 1.45 / 1.59x, P 1.22 / 1.46 / 1.61x** Rubin, but only if the freed watts are reinvested in more units or clock (GPU-v5 rule). Memory-bound work gains more, through the towers.
- **Absolute:** T4-P (3.6 kW) gives FP8 dense **19.78 / 29.26 / 56.50 PF** vs Rubin 17.5 PF (dense FP8, official) and MI355X 5.03 PF. T3-M (1.2 kW) gives 6.59 / 9.69 / 18.53 PF. Your lower tiers at 1.2 kW are below Rubin in absolute terms, because Rubin likely draws more power. Compare per watt, not per box.
- **Honest limit:** peak FLOPS per watt is set mostly by the process node and the MAC circuits. Your pieces win on data movement, memory, latency and cooling (15–38 % power at the same work, 1.04–1.50x decode, up to 83 % memory-path energy). They do not win on raw multiply energy. No cycle-level sim was run, so these are energy-based estimates.

## 4. Cards
**None needed.** The words already decide every fork: all tiers, one of each plus combos/hybrids (–), single unit on the rack (/), cube/Rubik/folding block , cooling channels/hollow-filled , the build chain with the partial below the full GPU , and secrets chosen by me . The tests chose the specifics: unit counts, MAC per unit, clocks, layers and package per tier. All options stay selectable.

## 5. Filing / prior art (no claim text in any public search)
- The plain hybrid (3D on 2.5D with HBM; MI300/MI355), one-package CPU+GPU+HBM (MI300A), hybrid bonding (SoIC) and wafer-scale (Cerebras) are **PUBLIC**. The combination on top is combination-only: TwinPath/HoldGate in GPU routes (HOLDS-candidate, PPA-FS-A), towers, #171 channels, two-face/capsule, cube layout, CrSb idle hold, Syldrun.
- The block-design numbers are new detail for the 12-month non-provisional on PN-8E1 (64/209,409). They go to counsel; nothing is filed now. Sensitive/military variants (rad-hard, defense) are named only in `sealed/`.

## 6. Still open / needs bench
1. A cycle-level performance sim (none run; peaks are energy-based).
2. Bench: stack heat with #171 channels and two-face cooling; P 2x package power delivery.
3. Bench: TwinPath/HoldGate links, towers, CrSb film (from).
4. Graphics SKU sizing for raster/texture blocks (graphics workload sim).
5. The official Rubin per-GPU power, when public, which fixes the Rubin per-watt anchor.
6. counsel: block-design detail for the PN-8E1 non-provisional, and the prior-art phase (MI300/MI355, SoIC, CoWoS-L, Cerebras).

## Sources (public anchors, opened this run)
- B200_HGX: NVIDIA Blackwell datasheet + Lenovo LP2226: HGX B200 FP8 dense 4.5 PF, FP16 dense 2.25 PF, 1000 W TGP, 7.7 TB/s; 148 SMs (chipsandcheese/Hot Chips 2024), 2 reticle-limited dies
- B200_GB200: NVIDIA Blackwell datasheet: B200 in GB200 FP8 dense 5 PF, up to 1200 W
- MI355X: AMD MI355X product page + ROCm MI350 docs: 256 CUs, 2.4 GHz, FP8 dense 5.03 PF, FP16 dense 2.52 PF, 1400 W TBP, 8 TB/s, 256 MB Infinity Cache, 160 KB LDS/CU, 8 XCDs vertically stacked on 2 IODs (3D hybrid on 2.5D)
- RUBIN: NVIDIA Vera Rubin NVL72 page/datasheet + NVIDIA tech blog Jul 21 2026: Rubin FP8 dense 17.5 PF, FP16 dense 4 PF, NVFP4 35 PF dense / 50 PF sparse, 224 SMs, 2 reticle-limited dies, 288 GB HBM4 at 19.2 TB/s (revised Sep 2026 from 22); NVL72 MaxP 227 kW for 72 GPUs + 36 CPUs. No official per-GPU power.
- WSE3: Cerebras WSE-3: 46,225 mm2 wafer, 900k cores, 44 GB SRAM, 125 PF sparse FP16 (~15 PF dense per The Register estimate), CS-3 23-27 kW
- UCIE: Nature Electronics 2024 (s41928-024-01126-y): UCIe-A ~0.25 pJ/b; UCIe-3D 0.03 pJ/b at 9 um, 0.015 pJ/b at 1 um. TSMC 2025 UCIe 3nm 0.6 pJ/b measured
- SOIC: TSMC SoIC: hybrid bond pitch sub-10 um, 3nm stacking in volume 2025; SoIC_H VLSI 2022: >60% die-to-die I/O power cut vs microbump
- RETICLE: Reticle 26x33 mm = 858 mm2; TSMC CoWoS-L 9.5-reticle (~8,151 mm2) in 2027 (TrendForce Apr 2025)
- MI300A: AMD MI300A: CPU + GPU + HBM in one package (public; anticipated plain one-package idea,  screen)
- Registered sims reused: gpu_own_processor_, gpu_memory_compare_, gpu_short_route_, gpu_number_format_, gpu_superunit_, gpu_3d_shrink_, gpu_block_shapes_, gpu_capsule_, unified_package_latency_W1/unified_die_yield/unified_package_heat/am_nonvolatile_idle.

Sim code: `step4/sims_.py`; results `step4/SIM-RESULTS-.json`; 8/8 tests pass. Nothing was filed, sent, paid or published. Filed packets were not touched.
