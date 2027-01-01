# RESULTS-: CUDA W11 (KV cache pack-and-free) + Rubik's-cube light-trap rooms + shapes, merged super-combine

CONFIDENTIAL. the project, sole inventor. Private work notes. Not filed, sent, paid or published. Not a legal opinion and not a full prior-art search. First-order sims, model-only, needs bench. Ranges are worst / mid / best. Written (America/Los_Angeles).

CUDA stays **ON HOLD**. Only W11 was run, because requested for it in. W11 is now logged in `syldrun-weekly/sealed/CUDA-WEAK-SPOTS-.md`.

## 1. The words (verbatim, words master)

- ****: "?"
- ****: " 🙃"
- ****: "."
- ****: 
- ****: 

## 2. Short answer

**Does the best combo beat TriAttention? Yes, in the model.** These figures compare against NVIDIA's own TriAttention result (Qwen3-8B, AIME25, 32K-token generation): 10.7× less KV memory, 563.5 tok/s and 40.8% accuracy, matching full attention.

| The combo (mode) | KV memory vs full | vs TriAttention | Decode tok/s (worst / mid / best) | vs TriAttention | AIME25 accuracy proxy (worst / mid / best) |
|---|---|---|---|---|---|
| **No-loss, fastest** (8-bit packing, hole-fill compaction every 16 tokens, HW compaction engine) | 19.4× | **1.81×** | 664 / 664 / 664 | **1.18×** | 40.3 / 40.6 / 40.8 |
| **No-loss, most memory while still at least as fast as Tri** (8-bit, order-preserving every 16, HW engine) | 19.7× | **1.84×** | 663 | **1.18×** | 40.3 / 40.6 / 40.8 |
| **No-loss, most memory** (+ #117 divert to a packed cheaper tier, recall 4096 over a C2C link) | 26.6× | **2.49×** | 444 / 485 / 523 | 0.79 / 0.86 / 0.93× (slower) | 40.3 / 40.6 / 40.8 |
| **Within ~1 point, fastest** (4-bit packing, order every 64, HW engine) | 34.9× | **3.26×** | 739 | **1.31×** | 39.4 / 39.8 / 40.2 |
| **Within ~1 point, most memory** (4-bit + #117 divert, recall 4096 C2C, GPU budget 2048, compaction every 16, HW) | 47.8× | **4.47×** | 566 / 602 / 634 | 1.00 / 1.07 / 1.13× | 39.4 / 39.8 / 40.2 |

**Honest ranking against the best public stack.** Most of the gain comes from **public** KV quantization stacked on TriAttention. KIVI, KVQuant and the 4-bit KV result in "Quantization Hurts Reasoning?" are all public, and MiniKV already publishes quantization combined with eviction. In this model, that public stack alone reaches **19.0× / 661 tok/s at 8-bit** and **34.2× / 738 tok/s at 4-bit**. the pieces add the following on top:

- **#117 divert + recall** : **+40% memory** over the public 4-bit stack (47.8× vs 34.2×). It gives back most of the speed gain (602 vs 738 tok/s mid). The mechanism has a close public precedent: ArkVale (NeurIPS 2024) backs evicted pages up to CPU memory and recalls them. The angle is the specific combination: packed tier, Syldrun-gated recall, and the archive rooms inside the unified unit.
- **Continuous compaction** (the super path / compress-condense-repeat,  Q5 + #147): +2–4% memory.
- **HW compaction engine in the crystal unit**: 0.2% speed for hole-fill and 1.8% for order-preserving every 16 tokens (555 → 565 tok/s).
- **Tunnel-cooled HBM** : **no gain against a normal GPU**. It prevents an 11.5% speed loss (564 → 499 tok/s) that stacking HBM on the GPU without tunnels would cause.
- **Catch-net** (#342): in the model it **costs** about 9% memory at 4-bit (31.2× vs 34.2×), because the catch adds bits, and it buys no accuracy at 4-bit. It only pays at 3-bit; see §4.
- **Cube rooms (tailored)**: +3.5% memory over one-size blocks, but only the same gain continuous compaction already gives (not additive).

**Verdict:** the combination beats TriAttention alone by 1.8–4.5× on memory and up to 1.31× on speed. **Against the best public stack it wins clearly only in the divert mode (memory), and that mode needs bench proof.** "Best in the world" is not supported on paper yet. "Ahead of TriAttention, at or slightly ahead of the best public stack" is supported. The clearest path to pull further ahead is the 3-bit catch-net target in §4.

## 3. What the words already covered (search, quoted with dates)

| Item | The words (verbatim) | Id, date (PT) | Fit to W11 | Filing status (ledger) |
|---|---|---|---|---|
| #117 bounce / divert / store | "?" |, | eviction side + divert-to-tier mode | partial, PPA-FS-D 64/205,065 |
| #118 credit |  |, | count freed memory/bandwidth as a benefit | PN-8A FIG. 30 (64/209,401) |
| **#147 compress-then-fill (the compaction concept)** | "." |, | **this is pack-and-free in the words** (store context; applying it to KV paged blocks is a mapping for counsel) | check (#147 HSTOMAX1) |
| #108 cul-de-sacs / buffers | "…" |, | staging pocket for the 128 new tokens; variable blocks | per master |
| Store + cache/buffer | "… " |, | packing + store-near-cache | — |
| Cache buffer on path |  |, | staging room | — |
| Marking bits + wake ahead |  |, | **position tags for hole-fill**; prefetch for recall | — |
| Jams recycled / diverted | "." |, | evict / divert policy | — |
| Filters trap / store / release |  | #1184, | score-based keep/evict/release | — |
| Number packing + catch-net (#342) | "." | Q2, | fewer bits per K/V + outlier catch | PN-8A K7 (64/209,401) |
| K4 super path | "." | Q5 | continuous / near-memory compaction | PN-8A K4 §8.4 |
| W2 answer |  |, | same K4 path | PN-8A K4 |
| Syldrun control (#107) | "…" / "why wasn't syldrun included?" | /, Nov 21, 8:38–8:39 AM | gating: when to compact / recall | standing knob |
| Vending (#121) |  |, | per-request KV budget tiers | per master |
| Archive / library (#87) | relay (archive, library, storage rooms);  | Nov 20; | archive room = divert tier | per master |
| HoldGates at clog points (#188) |  |, | catch gates in cube rooms; hold-then-release | per master |
| H-tree (#286) | (relay, "the H connect thing") | | equal-length feed to rooms/tiers (not simmed on KV) | PPA-18 draft |
| Feed doors (#149) | "." |, | room doors / neighbour count | per master |
| Prism pair (#96) / reverse prism (#190) |  | Nov 21; Nov 22 | light in the cube rooms | PPA-17; PPA-FS-A |
| Crystal unit + PIN | / (see §1 of CRYSTAL-) | Dec 1, 1:19 / 1:26 AM | host for HW engine, tunnel HBM, PIN catch | GENERAL; PN-9A draft |
| Cube floorplan | "try you know that movie cube? …." |, | base of the cube rooms | **FILED** PN-8E1 64/209,409 |
| Tiers | #44 (17 Nov); ; backwards compatible (#357) | — | C < M < P | standing |

**Correction for the parent:** the words for the number-packing + catch-net knob are **** (Q2), not. holds the answers 1–5 ("I love options"). The tonight reply said the CUDA lacked the compaction step. The **#147 ** does state compress-to-minimum, then fill the remaining space, condense and repeat. That is the pack-and-free idea in the words, though it was written for the Card 1 store and not for KV blocks. Whether it reads on KV compaction is for counsel. Compaction itself is old public art (memory compaction, garbage collection), and TriAttention publishes both variants.

## 4. W11 sim results (details)

Model: Qwen3-8B (36 layers, 8 KV heads, head dim 128, 144 KiB/token at FP16), 32,768 generated tokens, paged blocks of 16, keep budget 3072 (and 2048), compaction every 128/64/32/16 tokens. Token importance is a correlated random score (ρ = 0 / 0.5 / 0.9). The decode-time model is a two-point linear fit to the public full-attention (222.8 tok/s) and TriAttention (563.5 tok/s) results, so it absorbs batching. The model reproduces TriAttention at 10.24× raw, scaled ×1.045 to the public 10.7×. Accuracy proxy: a straight line between the public TriAttention AIME25 points (budget 2048 → 32.9%; 3072 → 40.8% = full), never extrapolated below 2048. On top of that sit KV bit penalties from Liu et al. 2025 (8B-class: 4-bit −1.4 / −1.0 / −0.6 pts; 3-bit −12.3 / −5.9 / −2.4). 8-bit and 6-bit penalties are ASSUMED (no reasoning anchor found).

**Blocks freed (the post's point), budget 3072, end of trace:**
- Eviction with no compaction, 16-slot blocks: **20% / 31.5% / 64%** of blocks freed (random / mid / highly clustered survivors). Memory ratio 1.3 / 1.5 / 2.9×. The random case matches the arithmetic (0.9¹⁶ ≈ 18.5%). With ~90% evicted, "almost nothing" comes back.
- Any compaction (order-preserving or hole-fill, any interval): **90.6%** freed, memory ratio 10.2–10.6× raw.
- No compaction but smaller blocks (the variable blocks / cul-de-sacs): S=8 → 55%, S=4 → 73%, **S=1 → 90.6% (same as compaction)**. Token-level pages are already public (SGLang's default page size is 1). Kernel cost of tiny pages is not modelled (needs bench).
- Copy traffic: order-preserving every 128 = 20.6 token copies per decoded token (~1.3% of time). Hole-fill = 0.22 copies per token, but needs a position tag per slot, **0.78%** extra memory at FP16. Order-preserving every 16 = 110 copies per token, which is where the HW engine helps.
- Syldrun learning (6 passes, picking the compaction interval per load phase): correct pick 64.5% → 84.5% → 93.5% → 94% → 96.5% → 97.5%. It settles on every-16 in both phases, so its gain is capped by the small k-sweep spread (~3%).

**Catch-net, honest:** at 4-bit, the ~1% FP16 outlier catch adds ~0.5 bit, giving 31.2× vs 34.2×, with no accuracy gain in the model. At 3-bit without the catch: 42.8×, 760 tok/s, accuracy 28.5 / 34.9 / 38.4 (fails). With the catch (ASSUMED 0 / 50 / 80% loss recovery): 38.2×, 749 tok/s, 28.5 / 37.8 / 40.3. **Bench target for the owner:** if the catch-net recovers **≥ 83%** of the 3-bit loss, 3-bit packing lands within 1 point. Then the combo would reach about **38× memory and ~1.33× Tri speed** without divert, or more with divert. That would be a gain the public stack does not show. Public overlap: KVQuant's dense-and-sparse outlier storage.

**Two-way combine:** 15 W11 knob families, all 210 ordered pairs scored, 0 skipped (the 8 first skipped were cycled back in and run). Non-conflicting knobs commute (order A→B = B→A in all pairs). 114 pairs ranked low (accuracy below 38.8 worst-case or slower than Tri) and are kept in SKIPPED-AND-LOW-RANKED.md. Exhaustive merged space: 10,080 configurations × 3 cases.

## 5. Rubik's-cube light-trap rooms (/) and the shape sweep 

**Light trap (integrating-cavity balance, public physics).** Of the stray light from the prism split, these are the shares caught and registered on the room's PIN, and the leak into the neighbour room:

- **Winner:** capsule room, clear core + dielectric-mirror shell, light concentrator at the PIN, light-tight (baffled) channels. It catches **52 / 74 / 83%**, with neighbour leak −20 / −31 / −42 dB.
- **By material** (cube, no extra reflector):
  - Clear uncoated walls: **1% caught, 48% leaks (−3 dB)**, the worst.
  - Black: 2%, because it traps the light as heat and registers almost none.
  - Metal: 18–31%.
  - White diffuse: 18–36%.
  - Mixed clear core + reflective shell: 20–36%.
  - Mixed clear + dielectric mirror: **24–39%**.
- **By reflector placement** (clear cube):
  - None: 1%.
  - All faces: 18–31%.
  - Faces but not corners and edges: 10–13%. Corners matter.
  - **Corners only (corner-cube retro): 2%.** It sends light back out the entry port. That is the #117 "bounced back", but it is wrong for trapping.
  - Concentrator at the PIN only: 2–6%.
  - **All faces + concentrator at the PIN: 30–73%.**
- **Channels/tunnels:** open channels through a room cost ~10 points of capture (74 → 64% mid). Make them light-tight (baffled or bent).
- **Energy back:** only 0.03 / 0.22 / 0.9% of optical-link energy is recovered (photonic power converter 30–55%, laser wall-plug 10–20%). The real value is **identification/monitoring and crosstalk containment**, not power. The walls contain spatial stray light. They do not fix spectral overlap between colours (that stays a filter/prism-design job).

**Shapes, ranked per use (all losers kept as tiers):**

| Use | Ranking (best → worst) | Source |
|---|---|---|
| Light trap | capsule > hex-capsule > cube > hex = honeycomb (rounder = less wall per volume, fewer sharp edges) | this run |
| Cooling reach (edge-cooled max distance) | hex / honeycomb / hex-capsule with 15% hollow core 0.373 > cube 15% hollow 0.405 > … > capsule 2:1 15% 0.531; solid shapes 0.75–1.13 | registered bodies |
| Coolant ducts | slot tunnel 1.80 > rect 8:1 1.49 > rect 4:1 1.28 > round tube 1.09 > rect 2:1 1.04 > hex duct 1.02 (heat per pump power) | registered |
| Surfaces | water plates: louvered/wavy + dimples and pimples ("both") top; rifling only in metal tubes | registered |
| Packing / tiling | cube = hex = honeycomb 1.0 > hex-capsule 0.93 > capsule ~0.70 (ASSUMED) | + assumed |
| Doors / routing (512 rooms) | hex-prism lattice, 8 doors: mean 5.38 hops > cube lattice, 6 doors: 6.0 hops (−10%) | this run |
| Physical Rubik turning | cube only (hex/capsule cells cannot do face turns) | geometry |

**Loop to max (until nothing changes):** light-only converged in 2 rounds (capsule winner). All-uses combined (ASSUMED weights light 0.4 / cooling 0.3 / tiling 0.2 / doors 0.1) converged in 3 rounds: **hex-capsule room, 15% hollow core, clear core + dielectric-mirror shell, PIN concentrator, baffled channels** (mid capture 63%). Physical Rubik version converged in 2 rounds: **cube room** with the same inside. Out of 1,440 configurations, the bottom is clear or black capsules with no reflector. Because the owner prefers rooms tailored to their function , each room type takes its own per-use winner. The combined weights are only a tie-break for one-size-fits-all (lower tier).

**Moving parts: where they are too slow and where the virtual version works.** Rule used: a move must fit in ≤10% of the window it serves.

| Mechanism | Move time | Per-packet re-route (~10 ns) | Per-layer KV window (0.14–1.4 ms) | Per-token step (5–50 ms) | Compaction cadence (0.6–6.4 s) | Workload phase (0.5–10 s) |
|---|---|---|---|---|---|---|
| Physical cube turn (mm cells, micro-motor, ASSUMED) | 10–100 ms | no | no | no | yes | yes |
| MEMS mirror / optical circuit switch | 3–20 ms | no | no | no | yes | yes |
| Liquid-crystal steering | 10–100 ms | no | no | no | yes | yes |
| Thermo-optic switch | 10–100 µs | no | yes | yes | yes | yes |
| Electro-optic / PIN-diode / SOA switch | 1–10 ns | no (sets routes; data flows through) | yes | yes | yes | yes |
| Electronic door (page-table remap / crossbar) | 10 ns–1 µs | no | yes | yes | yes | yes |

So **physically turning or sliding cubes is too slow for anything per token or per layer.** It can only reconfigure modules and routes on second-scale events: workload phase changes, swapping a cooling or prism module, re-pointing a light path. **All data work, KV compaction included, has to use the virtual (switched) rooms:** doors = EO/PIN switches or page-table remaps, slides = whole-room remaps. A slide is zero-copy but frees a room only if the whole room is dead or moves together. After ~90% eviction almost no room is all-alive, so the **doors (moving individual tokens) do the freeing**, exactly as in compaction.

**Cube rooms as KV blocks (CUDA use):**
- Tailored rooms by function: a 4-slot sink room, a recent-token ring room the size of the compaction window (reused, never re-allocated), compacted heavy rooms, and an archive room for #117 divert.
- Every 128 tokens this is equal to one-size blocks (3,204 vs 3,200 peak slots). Every 16 tokens it is **+3.5%** (3,092). That is the same gain continuous compaction gives, so it is not additive.
- Per-head tailored budgets are TriAttention's own stated open question. Ada-KV and PyramidKV do this publicly. Accuracy needs bench, so no number is given.

## 6. Tiers (lesser versions kept)

- **C (one-size-fits-all):** TriAttention-class compaction every 128 tokens with 8-bit packing (19.0×, 661 tok/s, ≤0.5 pt). Cube rooms with opaque walls and baffled channels, electronic doors only, no moving parts.
- **M:** 4-bit packing + continuous compaction + HW engine (34.9–35.5×, 739 tok/s, ≤1.4 pt worst). Tailored rooms, mixed clear-core + reflective shell, PIN concentrators. Hex-prism rooms where no turning is needed (10% fewer hops).
- **P:** + #117 divert to the packed archive tier with Syldrun-gated recall over the unified unit's chip-to-chip link (47.8×, 566–634 tok/s), or no-loss 8-bit divert (26.6×). Tunnel-cooled HBM on the stack. Loop-max room winner per use. Rubik-turnable cube cells only for second-scale module/route changes. Registered leftovers feed monitors, IDs and #117/#118 recapture.
- Every other configuration in the 10,080 W11 + 1,440 room sweeps is kept as a ranked option (see SKIPPED-AND-LOW-RANKED.md).

## 7. Public vs the

- **PUBLIC:**
  - vLLM PagedAttention (16-slot blocks); TriAttention (pre-RoPE scoring; order-preserving and hole-filling compaction every ~128 tokens).
  - FlashAttention; H2O / SnapKV / R-KV.
  - KV quantization: KIVI (2-bit, 2.6× peak memory, 2.35–3.47× throughput), KVQuant (dense-and-sparse outliers), Liu et al. 2025 (4-bit KV near-lossless on reasoning).
  - MiniKV (quantization + eviction combined); ArkVale (recallable eviction to CPU); ShadowKV (offload); SGLang token-level pages; Ada-KV / PyramidKV (per-head budgets); LongLive 2.0 (fused NVFP4 KV dequant <2%).
  - Integrating-cavity physics, compound parabolic concentrators, corner-cube retroreflectors, MEMS optical circuit switches, EO / thermo-optic switches, photonic power converters, monitor photodiodes.
  - PCIe 5.0 x16 (~64 GB/s per direction), NVLink-C2C (900 GB/s).
- **the (attributed):**
  - #117/#118 divert/store/credit; #147 compress-condense-repeat; #342 packing + catch-net; K4 super path.
  - #108 cul-de-sacs; #188 HoldGates at clog points; marking bits and waking ahead; #107 Syldrun control; #121 vending; #87 archive/library rooms.
  - #96/#190 prism pair and reverse prism; PIN catch points ; crystal unit; tunnel-cooled HBM .
  - The cube floorplan (filed); cube light-trap rooms with prisms/HoldGates, moving cells and doors ; tailored vs one-size rooms ; shapes, clear/opaque, reflectors at the right points .
  - The specific combination of all of these with W11.
- **New tonight and not in any filing:** the W11 application (KV pack-and-free in the CUDA with divert tier, packing, continuous/HW compaction), the cube light-trap rooms, and the room shape/material/reflector sets. Overlaps to flag for the prior-art phase: ArkVale (divert + recall), MiniKV (pack + evict), TriAttention (compaction), SGLang (token pages), KVQuant (catch-like outliers), integrating spheres and CPCs (light trap).
- the optional specific settings (recall size, tier bits, group size, dielectric-mirror shell, PIN concentrator, tailored-room layout, accuracy tolerance) are kept in the sealed file `sealed/OPTIONAL-IMPLEMENTATIONS-.md` as numbered options. They are not the.

## 8. Card for the owner (one real decision; hint-free)

**Card W11-1, "What 'best' means for your CUDA's KV memory."** The on-record answers that partly apply: "" ; ; keep lesser versions . Those settle that tiers exist. They do not settle which mode is the headline or default top setting.
- A. Never lose accuracy: about 19.7× less memory, about 1.18× TriAttention speed.
- B. Allow up to about 1 point of accuracy loss: about 35× less memory, about 1.31× TriAttention speed.
- C. Most memory, using your divert tier: about 48× less memory, about equal to 1.13× TriAttention speed, up to about 1 point loss (needs bench).
- D. All three as selectable modes, with the default set per tier.
- E. Your own answer.

No other card is needed: tailored vs one-size rooms is answered by, and every option is kept.

## 9. Limits

- Model-only. The decode-speed model is a two-point fit and absorbs batching. Real kernels, batch sizes and GPUs will differ.
- The accuracy proxy sits on one benchmark (AIME25, Qwen3-8B). Quantization penalties come from five-benchmark averages on related 1.5B–14B models. Penalties are assumed to add. Public run-to-run spread is ±1–4 points, so differences under ~1 point are noise.
- Recall effectiveness (0.25 / 0.5 / 0.9), HW-engine contention (30%), the 8/6-bit penalties, catch-net recovery, stray-light share, edge losses, capsule packing and the room weights are ASSUMED. Every headline that uses them says so.
- Divert speed depends on the link. Over PCIe 5.0 the divert modes drop to 139–540 tok/s, so they need a chip-to-chip-class link. The unified unit's own link has no measured bandwidth, so the public NVLink-C2C figure was used as the upper anchor.
- The light-trap model is a lumped cavity balance, not ray tracing. Energy recovery is tiny either way.
- Not a full manual reading of all ~3,040 messages. A keyword scan of every message and every master row, plus reading of all hits, was done (see NO-MISSES.md).
- Nothing was filed, sent, paid or published. Filed packets were not touched. CUDA stays on hold apart from W11.

## 10. Files

`step4/sims_w11_.py`, `step4/combine_w11_.py`, `step4/sims_cube_.py`, `step4/test_w11_.py` (8/8 pass; inline tests 8/8 W11 + 9/9 cube). Results: `SIM-W11-.json`, `PAGED-GRID-.json` (62 paged runs), `COMBINE-W11-.json`, `SIM-CUBE-.json`, `WORDS-HITS-.json`. Audits: INCLUSION-MATRIX.md, SIM-COVERAGE.md, NO-MISSES.md, SKIPPED-AND-LOW-RANKED.md, SAFE-SUMMARY.md. Sealed: `sealed/OPTIONAL-IMPLEMENTATIONS-.md`.

Public sources: NVIDIA, "KV Cache Compression and Its Infra Problems" (June 12, 2026; research.nvidia.com/labs/eai/blogs/kv-cache-compression-and-its-infra-problems/); TriAttention (ICML 2026, github.com/WeianMao/triattention); KIVI arXiv 2402.02750; MiniKV arXiv 2411.18077; ShadowKV arXiv 2410.21465; ArkVale NeurIPS 2024; Liu et al., "Quantization Hurts Reasoning?" arXiv 2504.04823; KVQuant (NeurIPS 2024); LongLive 2.0 arXiv 2605.18739; SGLang server arguments (page_size default 1); X post @DailyDoseOfDS_ status 2127696729877442865.
