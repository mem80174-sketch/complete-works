# RESULTS-: cube rooms + diodes on every item, and the CUDA "crush" check

**PRIVATE. the project. for counsel only. NOT A FILING. NOT SENT.**
Written (America/Los_Angeles). Every number is a model result (worst / mid / best). Nothing here has been bench tested. Public work is marked PUBLIC; the items carry their message id. the optional own settings are only in `sealed/OPTIONAL-IMPLEMENTATIONS-.md`. CUDA work stays ON HOLD for real-world tests; this is paper prep only.

## 1. Short answer
- **Cube + diodes:** 40 helps, 4 mixed, 16 neutral, 8 hurts across 25 items. The big, clean win is **light**: every place light moves (crystal unit prisms, converters, reverse prism, K4/W2 light path, RACKLINK optical joints, fiber joints, H-tree optical splits, prism memory) gets a capsule/cube room with a mirror shell, a light funnel and a **PIN catch diode**. That catches **52 / 74 / 83%** of stray light and cuts leak into the next room to **−20 / −31 / −42 dB** (clear walls: about −3 dB). Energy back is tiny (**0.03 / 0.22 / 0.92%** of link energy). The value is clean signals, not power.
- **Diodes, careful:** a **blocking diode on a 0.65 V core rail hurts badly**. A Schottky drops **69 / 54 / 46%** of the rail; even an ideal-diode (MOSFET) switch drops **7.7 / 4.6 / 3.1%**. At the **48 V / 12 V feed** an ideal-diode costs only **0.10 / 0.06 / 0.04%** (48 V) or **0.42 / 0.25 / 0.17%** (12 V), and it blocks back-feed and fault current. So: PIN catch diodes wherever there is light; blocking diodes at feeds, never in series on core rails or low-swing signal wires. An electrical blocking diode does not stop light.
- **Physical Rubik turns:** they **hurt** inside sealed units (crystal unit, GPU, CPU, HBM). They help only at rack and tray level (pads/wrap, superunit), where a 10–100 ms turn is fine for hour-scale rotation or service.
- **Hex rooms:** about **10.4%** fewer hops than cube rooms. That helps on-die meshes (GPU and CPU network-on-chip) and the superunit, worth **+5.4 / +4.4 / +3.5%** decode where chip-to-chip delay limits speed (from W1 on record). It is **neutral for RACKLINK**, because the filed hypercube already averages **4.51** hops against **5.38** for hex rooms.
- **CUDA vs the best public setup:** on anchored, published accuracy numbers the CUDA is **LEVEL** in all three modes, not clearly ahead (§3). A clear lead needs three bench-confirmed assumptions: (1) learned recall, (2) catch-net at 2-bit, (3) the link speed. With those it leads by **+14–17% speed** and **+4–13% memory**.
- **Correction to RESULTS-:** that report said the divert mode gave about 40% more memory saved than the best public stack. That no longer holds. Once KVTuner's K4V2 packing (PUBLIC, ICML 2025) and ArkVale-style recall over a public NVLink-C2C (GH200) link are counted, the public stack reaches the same memory. In the same way, the earlier "3-bit catch-net" target is matched by public K4V2 at the same average bits, because the catch-net index costs about 0.5 bit. The catch-net only pulls ahead if it works **below** 3 bits average (KV2).
- **Cards:** none. Mode D (A/B/C selectable, default per tier) is already the answer (W11-1), and the variants are kept as tiers.
- **Newly filing-worthy:** nothing new is clear. Learned recall is close to PUBLIC InfiniGen (OSDI 2024) and ShadowKV. Catch-net at 2-bit is close to PUBLIC KVQuant dense-and-sparse. Rooms with PIN catch points are already in the crystal-unit / cube work (filed as PN-8E1). Counsel can judge whether the full combination is worth a claim review **after** the bench.

## 2. Part 1: cube stuff + diodes on every item
Variants: tailored rooms; switched doors; slow physical Rubik turns; capsule / hex-capsule shapes; mirror shell; light funnel; PIN catch diodes; blocking diodes. Every variant stays as a tiered option. "Top tier" for an item means it helps there.

| Item | Cube / diode variant | Verdict | Numbers (worst / mid / best, model-only) |
|---|---|---|---|
| Crystal unit (sealed hex-capsule stack) | rooms+mirror+funnel at prism edges | **HELPS** | stray light caught 52 / 74 / 83%; neighbour leak -20 / -31 / -42 dB (vs about -3 dB with clear walls); energy back 0.03 / 0.22 / 0.92% of link energy |
|  | PIN catch diodes | **HELPS** | PIN catch diodes at stray-light points absorb and register the stray (same capture as the room funnel); an electrical blocking diode does not stop light |
|  | shape | **neutral** | already hex-capsule with hollow core; no double credit |
|  | physical Rubik moves | **HURTS** | moving parts inside a sealed, bonded unit add wear, particles and seal risk (no figure) |
|  | switched doors | **neutral** | already electrically switched |
|  | blocking diodes | **mixed** | blocking diode on the 0.65 V core rail: Schottky loses 69 / 54 / 46% (HURTS); ideal-diode 7.7 / 4.6 / 3.1%; ideal-diode blocking at the feed: 48 V 0.10 / 0.06 / 0.04%, 12 V 0.42 / 0.25 / 0.17% loss; blocks back-feed and fault current |
| GPU tiers C/M/P (max GPU block) | rooms (KV / cache, virtual) | **neutral** | +3.5% KV memory at k=16, same as continuous compaction (not additive) |
|  | hex door mesh on die (NoC) | **HELPS** | 10.4% fewer hops; speed effect needs_sim |
|  | physical Rubik moves | **HURTS** | moving parts inside a sealed, bonded unit add wear, particles and seal risk (no figure) |
|  | blocking diodes | **mixed** | blocking diode on the 0.65 V core rail: Schottky loses 69 / 54 / 46% (HURTS); ideal-diode 7.7 / 4.6 / 3.1% |
| HBM / memory towers | KV rooms + compaction (W11) | **HELPS** | see Part 2 (level with best public on paper) |
|  | tunnel layer | **neutral** | already counted  |
|  | shape | **neutral** | cooling already from the tunnel layer |
|  | physical moves | **HURTS** | moving parts inside a sealed, bonded unit add wear, particles and seal risk (no figure) |
| Prism optical memory / HBM stack (#7) | rooms+mirror+funnel | **HELPS** | stray light caught 52 / 74 / 83%; neighbour leak -20 / -31 / -42 dB (vs about -3 dB with clear walls); energy back 0.03 / 0.22 / 0.92% of link energy |
|  | PIN catch diodes | **HELPS** | PIN catch diodes at stray-light points absorb and register the stray (same capture as the room funnel); an electrical blocking diode does not stop light |
|  | capsule rooms | **HELPS** | capsule is best light-trap shape (mid capture 74% vs cube 66%) |
| CPU core (#36 / #214) | hex door mesh (NoC) | **HELPS** | 10.4% fewer hops; speed needs_sim |
|  | shape (if edge-cooled module) | **HELPS** | hex/hex-capsule with 15% hollow core: 63% shorter cooling reach than a solid square (registered) |
|  | blocking diodes | **mixed** | blocking diode on the 0.65 V core rail: Schottky loses 69 / 54 / 46% (HURTS); ideal-diode 7.7 / 4.6 / 3.1% |
|  | physical moves | **HURTS** | moving parts inside a sealed, bonded unit add wear, particles and seal risk (no figure) |
| Cores + spare cores (PICK265) | switched doors to spares | **neutral** | electrical rerouting already does it (1 spare in 19 -> 97-99.97% yield) |
|  | physical Rubik swap of spares | **HURTS** | physical Rubik turns take 10-100 ms (assumed): too slow for per-token or per-layer work; OK only for second-scale module or route changes; moving parts inside a sealed, bonded unit add wear, particles and seal risk (no figure) |
| Converters: bit/prism converter pair (#92/#96/#216) | rooms+mirror+funnel | **HELPS** | stray light caught 52 / 74 / 83%; neighbour leak -20 / -31 / -42 dB (vs about -3 dB with clear walls); energy back 0.03 / 0.22 / 0.92% of link energy |
|  | PIN monitor diodes | **HELPS** | colour lock without heaters (already counted in prism 8-11%); extra: stray registered |
|  | blocking diodes on DC side | **HELPS** | ideal-diode blocking at the feed: 48 V 0.10 / 0.06 / 0.04%, 12 V 0.42 / 0.25 / 0.17% loss; blocks back-feed and fault current |
| Reverse prism / prism pair (#19 / #190 /) | rooms+mirror+funnel | **HELPS** | stray light caught 52 / 74 / 83%; neighbour leak -20 / -31 / -42 dB (vs about -3 dB with clear walls); energy back 0.03 / 0.22 / 0.92% of link energy |
|  | PIN catch diodes | **HELPS** | PIN catch diodes at stray-light points absorb and register the stray (same capture as the room funnel); an electrical blocking diode does not stop light |
|  | corner-only retro mirrors | **HURTS** | send light back out the entry (2% caught) |
| Rack pads / wrap  | physical Rubik moves (module rotate / swap) | **HELPS** | physical Rubik turns take 10-100 ms (assumed): too slow for per-token or per-layer work; OK only for second-scale module or route changes; serviceability and hot-spot rotation at hour scale (no figure) |
|  | shape (pads) | **neutral** | pads are thin; reach already short |
|  | ideal-diode blocking at pad power | **HELPS** | ideal-diode blocking at the feed: 48 V 0.10 / 0.06 / 0.04%, 12 V 0.42 / 0.25 / 0.17% loss; blocks back-feed and fault current |
| Superunit (#265) | hex rooms mesh | **HELPS** | hex rooms: 10.4% fewer hops than cube rooms (512 cells); where chip-to-chip delay binds, decode +5.4 / 4.4 / 3.5% |
|  | physical moves (tray-level) | **HELPS** | physical Rubik turns take 10-100 ms (assumed): too slow for per-token or per-layer work; OK only for second-scale module or route changes |
|  | rooms+mirror at optical joints | **HELPS** | stray light caught 52 / 74 / 83%; neighbour leak -20 / -31 / -42 dB (vs about -3 dB with clear walls); energy back 0.03 / 0.22 / 0.92% of link energy |
| RACKLINK (#266) / chip-to-chip | hex rooms mesh | **neutral** | the filed hypercube links average 4.51 hops vs hex rooms 5.38: hypercube already better, so hex rooms are neutral there; hex rooms: 10.4% fewer hops than cube rooms (512 cells); where chip-to-chip delay binds, decode +5.4 / 4.4 / 3.5% applies only against a cube-room mesh |
|  | rooms+mirror+funnel at optical joints | **HELPS** | stray light caught 52 / 74 / 83%; neighbour leak -20 / -31 / -42 dB (vs about -3 dB with clear walls); energy back 0.03 / 0.22 / 0.92% of link energy |
|  | PIN catch diodes | **HELPS** | PIN catch diodes at stray-light points absorb and register the stray (same capture as the room funnel); an electrical blocking diode does not stop light |
|  | faster link for KV divert | **HELPS** | ceiling +11 / +6 / +1% decode over NVLink-C2C, see Part 2 |
| H-tree superlink (#286) | hex rooms | **neutral** | equal-length tree, not a mesh; lattice doors do not apply |
|  | catch rooms at optical branch splits | **HELPS** | stray light caught 52 / 74 / 83%; neighbour leak -20 / -31 / -42 dB (vs about -3 dB with clear walls); energy back 0.03 / 0.22 / 0.92% of link energy |
|  | ideal-diode at branch feeds | **HELPS** | ideal-diode blocking at the feed: 48 V 0.10 / 0.06 / 0.04%, 12 V 0.42 / 0.25 / 0.17% loss; blocks back-feed and fault current |
| K4 super path / W2 light path (PN-8A) | rooms+mirror+funnel at joints | **HELPS** | stray light caught 52 / 74 / 83%; neighbour leak -20 / -31 / -42 dB (vs about -3 dB with clear walls); energy back 0.03 / 0.22 / 0.92% of link energy |
|  | PIN catch diodes | **HELPS** | PIN catch diodes at stray-light points absorb and register the stray (same capture as the room funnel); an electrical blocking diode does not stop light |
|  | as KV divert link | **HELPS** | link ceiling +11 / +6 / +1% over C2C; no measured K4 bandwidth |
| Syldrun (software) | rooms as isolation compartments with switched doors | **HELPS** | containment/security (ties to #87 rooms, S-gaps); needs_sim, no figure |
|  | learning which room / when to compact | **HELPS** | compaction-interval learner 64.5% -> 97.5% correct in 6 passes  |
|  | learned recall for KV divert | **HELPS** | the biggest new lever in Part 2 (assumption the bench must confirm) |
| CUDA KV (W11) | tailored rooms | **neutral** | +3.5% (same as k=16) |
|  | switched doors = compaction | **HELPS** | doors (token moves) do the freeing; slides alone free nothing |
|  | physical moves | **HURTS** | physical Rubik turns take 10-100 ms (assumed): too slow for per-token or per-layer work; OK only for second-scale module or route changes |
| HoldGates (#9 / #188) in rooms | catch gates per room | **HELPS** | hold-then-release at clog points; light version = PIN catch (no new figure) |
| Altermagnet layer  | AM hold of room / door states | **neutral** | idle power 0.25 / 3.60 / 14.25% saved (registered; same mechanism, not added again) |
|  | as KV divert tier on-package | **HELPS** | bounded by the link ceiling (+11 / +6 / +1%) |
| Gel / water cube  | as clear core of a light room | **HURTS** | water absorbs strongly at 1.3-1.55 um (public spectra): bad for IR rooms; OK for visible/blue only |
|  | as burst buffer | **neutral** | unchanged (5-46 s) |
| Cooling plates / ducts / surfaces (/) | room shapes | **neutral** | slot tunnels and louvered/wavy + dimples/pimples already the winners |
|  | mirror shells | **neutral** | no thermal role |
| Power delivery (4-side feed, base converters) | blocking diodes | **mixed** | ideal-diode blocking at the feed: 48 V 0.10 / 0.06 / 0.04%, 12 V 0.42 / 0.25 / 0.17% loss; blocks back-feed and fault current; blocking diode on the 0.65 V core rail: Schottky loses 69 / 54 / 46% (HURTS); ideal-diode 7.7 / 4.6 / 3.1% |
|  | rooms | **neutral** | no light |
| Energy door / store / feed doors (#147 / #149) | room doors (more, bigger) | **HELPS** | 10.4% fewer hops with 8-door rooms |
|  | ideal-diode blocking | **HELPS** | ideal-diode blocking at the feed: 48 V 0.10 / 0.06 / 0.04%, 12 V 0.42 / 0.25 / 0.17% loss; blocks back-feed and fault current |
| Fiber / new cables / lens refocus (#193 / #201 / #202 / #206) | mirror rooms at joints and refocus points | **HELPS** | stray light caught 52 / 74 / 83%; neighbour leak -20 / -31 / -42 dB (vs about -3 dB with clear walls); energy back 0.03 / 0.22 / 0.92% of link energy |
|  | PIN catch diodes | **HELPS** | PIN catch diodes at stray-light points absorb and register the stray (same capture as the room funnel); an electrical blocking diode does not stop light |
| Nested conversion core (#238) | capsule room around inner core | **HELPS** | capsule best for light trapping (needs_sim on conversion gain) |
| HELIOMESH beams (#323 family) | catch rooms at receivers | **HELPS** | stray light caught 52 / 74 / 83%; neighbour leak -20 / -31 / -42 dB (vs about -3 dB with clear walls); energy back 0.03 / 0.22 / 0.92% of link energy (receiver side only; free-space capture needs_sim) |
| Batteries / stores (#269) | ideal-diode blocking | **HELPS** | ideal-diode blocking at the feed: 48 V 0.10 / 0.06 / 0.04%, 12 V 0.42 / 0.25 / 0.17% loss; blocks back-feed and fault current (public practice) |
|  | rooms | **neutral** | no light |

**Loop to max (per item):** every variant that helps (or is mixed but has a safe form, such as the ideal-diode at the feed) goes into that item's top tier. A second pass added nothing on every item, so the loop is at a fixed point. Two-way checks between variants: shape credit is not counted twice (the crystal unit is already a hex-capsule); AM hold of door states is the mechanism and is not added again; rooms in the KV cache equal k=16 compaction and are not added on top.

**No over-unity:** the light energy recovered (≤0.92% of link energy) is a recapture of light already spent. Nothing creates energy.

## 3. Part 2: can the CUDA crush the best public setup before the bench?
**Best PUBLIC setup modelled:** TriAttention (pre-RoPE scoring + compaction) + KIVI/KVQuant/KVTuner packing (including K8V4 and K4V2) + ArkVale/ShadowKV recall from a host tier over **NVLink-C2C 900 GB/s** (PUBLIC GH200) or PCIe5 + SGLang token pages. The public side also got the same loop to max. Reference: TriAttention alone is 10.7× memory at 563.5 tok/s (PUBLIC).

| Mode (the D, selectable) | Best PUBLIC | The, anchored (published accuracy only) | Standing | The, conditional (needs bench) |
|---|---|---|---|---|
| **A** no loss | 35.1× mem, 547 / 581 / 611 tok/s | 35.1×, 550 / 584 / 614 (HW compaction engine) | **LEVEL** (+0.5% speed) | 36.5×, 677 tok/s (learned recall + the link): +4% mem, **+16.5% speed** |
| **B** ~1 pt loss | 42.8×, 760 tok/s (K4V2) | 43.7×, 761 (HW engine lets k=64 at no cost) | **LEVEL** (+2% mem) | KV2 + catch-net: 49.2×, 771 (+15% mem, +1.4% speed) |
| **C** max memory ~1 pt | 59.8×, 606 / 639 / 667 | 59.8×, 608 / 641 / 669 | **LEVEL** | 62.9×, 729 (learned recall + the link): +5% mem, **+14% speed**; or KV2 + catch + divert C2C: 67.4×, 650 / 678 / 702 (+13% mem, +6% speed) |

Accuracy (AIME25 proxy, PUBLIC anchors): A 40.3 / 40.6 / 40.8 (TriAttention budget 3072 is 40.8); B and C 39.4 / 39.8 / 40.2.

**What each lever is worth (isolated, mid case):**

| Lever (the id) | A | C | Bench must confirm |
|---|---|---|---|
| Learned recall: Syldrun + marking bits / wake-ahead (#107) | +12.6% speed, +4% mem | +11% speed, +5% mem | recall hit rate 0.6 / 0.8 / 0.95 (ASSUMED) vs public 0.25 / 0.5 / 0.9; must also beat PUBLIC InfiniGen/ShadowKV |
| The link for divert (#117 over K4 / RACKLINK instead of PCIe) | +7% speed | +6% speed | a measured link faster than 900 GB/s; ceiling +11 / +6 / +1% decode |
| Catch-net at 2-bit  | — | +13% mem | 2-bit with catch-net within ~1 pt (PUBLIC KVQuant claims near this; not anchored here) |
| HW compaction engine in crystal unit | +0.3–0.5% speed | +0.3% | engine cost; contention 30% (sealed setting) |
| #147 condense-and-repeat (continuous compaction) | in all winners (k=16) | same | already matched by public order-preserving compaction at k=16 |
| K vs V separate packing | in all winners | same | PUBLIC (KVTuner); not the edge |
| Tailored rooms | +0 (one-size wins) | +0 | same as k=16 |
| 3-bit catch-net | dominated by K4V2 | — | needs ≥83% loss recovery and still only ties |
| #108 cul-de-sacs | = SGLang page 1 (PUBLIC) | — | — |
| HREUSE1 | overlaps prefix caching (PUBLIC) | — | — |
| Tunnel HBM, altermagnet hold | 0 vs standard GPU on this metric | — | AM hold saves idle power only |
| W2 light-path store-free feed | no number (needs_sim) | — | bounded by link ceiling for the KV part |
| Prefetch (wake-ahead) | inside learned recall | — | — |

**Honest standing:** on paper today the owner is **level** with the best public setup and ahead of TriAttention alone. "Clearly ahead" is **not supported until the bench**. The most likely route to a clear lead is **learned recall** (largest single lever), then **the link**, then **2-bit catch-net**. All three are bench questions, not paper ones.

**Recheck W1–W10 for anything now beatable on paper:**
- **W1** chip-to-chip: hex rooms give nothing over the hypercube; the KV divert gains at most +11% from a faster link. No change on paper.
- **W2** memory waits: the K4 store-free path  still has no number (needs_sim); the KV part is bounded by the link ceiling.
- **W7** on-die wire energy: answer (diodes on wires). Model: a series diode on a 0.65 V low-swing wire costs 46–69% (Schottky) or 3–8% (ideal-diode) of the swing. So on-die it **hurts**. PIN catch diodes for light and ideal-diodes at feeds **help**. Needs bench.
- **W9** energy door leftover: PIN catch recapture adds 0.03–0.92% of link energy. Real but tiny.
- **W3, W4, W5, W6, W8, W10:** not touched by cube, diode or KV levers. Unchanged, no new number.

## 4. Assumptions the bench must confirm
1. Learned recall hit rate ≥0.8 (the A/C leads vanish at the public 0.5). At R1024 the worst case fails accuracy (36.2), so keep R2048.
2. 2-bit + catch-net accuracy within ~1 pt on long reasoning (AIME-type) tasks.
3. Measured K4 / RACKLINK bandwidth above 900 GB/s, and its latency.
4. HW compaction engine cost and HBM contention.
5. The decode model (two-point fit) and the accuracy line between the two TriAttention points; no extrapolation below budget 2048.
6. Room capture figures (integrating-cavity model), mirror reflectance, PIN response, and Rubik turn time 10–100 ms.
7. Diode drops are typical public datasheet ranges, not measured parts.

## 5. Files
- step4/sims_cube_all_.py → SIM-CUBE-ALL-.json (5/5 tests)
- step4/sims_crush_.py → SIM-CRUSH-.json (4/4 tests, plus an isolation block)
- Audit: INCLUSION-MATRIX.md, NO-MISSES.md, SIM-COVERAGE.md, SKIPPED-AND-LOW-RANKED.md, SAFE-SUMMARY.md
- Sealed: sealed/OPTIONAL-IMPLEMENTATIONS-.md (not the)
- PUBLIC sources: TriAttention; KIVI (2-bit); KVQuant (dense-and-sparse); KVTuner (arXiv 2502.04420); Liu et al. 2025 KV penalties; MiniKV; ArkVale (NeurIPS 2024); ShadowKV; InfiniGen (OSDI 2024); SGLang; NVIDIA GH200 NVLink-C2C 900 GB/s; PCIe 5.0 x16 64 GB/s.

## Honesty
Model-only. No invented figures: every number comes from the sims above, the record, or the cited public work, and assumptions are labelled ASSUMED. Nothing filed, sent or paid.
