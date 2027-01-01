# RESULTS-: cube rooms + diodes on every item, and the CUDA "crush" check

**PRIVATE. the project. for counsel only. NOT A FILING. NOT SENT.**
Written (America/Los_Angeles). Every number is a model result (worst / mid / best). Nothing here has been bench tested. Public work is marked PUBLIC; the items carry their message id. the optional own settings are only in `sealed/OPTIONAL-IMPLEMENTATIONS-.md`. CUDA work stays ON HOLD for real-world tests; this is paper prep only.

## 1. Short answer
- **Cube + diodes:** {{TALLY}}. The big, clean win is **light**: every place light moves (crystal unit prisms, converters, reverse prism, K4/W2 light path, RACKLINK optical joints, fiber joints, H-tree optical splits, prism memory) gets a capsule/cube room with a mirror shell, a light funnel and a **PIN catch diode**. That catches **52 / 74 / 83%** of stray light and cuts leak into the next room to **−20 / −31 / −42 dB** (clear walls: about −3 dB). Energy back is tiny (**0.03 / 0.22 / 0.92%** of link energy). The value is clean signals, not power.
- **Diodes, careful:** a **blocking diode on a 0.65 V core rail hurts badly**. A Schottky drops **69 / 54 / 46%** of the rail; even an ideal-diode (MOSFET) switch drops **7.7 / 4.6 / 3.1%**. At the **48 V / 12 V feed** an ideal-diode costs only **0.10 / 0.06 / 0.04%** (48 V) or **0.42 / 0.25 / 0.17%** (12 V), and it blocks back-feed and fault current. So: PIN catch diodes wherever there is light; blocking diodes at feeds, never in series on core rails or low-swing signal wires. An electrical blocking diode does not stop light.
- **Physical Rubik turns:** they **hurt** inside sealed units (crystal unit, GPU, CPU, HBM). They help only at rack and tray level (pads/wrap, superunit), where a 10–100 ms turn is fine for hour-scale rotation or service.
- **Hex rooms:** about **10.4%** fewer hops than cube rooms. That helps on-die meshes (GPU and CPU network-on-chip) and the superunit, worth **+5.4 / +4.4 / +3.5%** decode where chip-to-chip delay limits speed (from W1 on record). It is **neutral for RACKLINK**, because the filed hypercube already averages **4.51** hops against **5.38** for hex rooms.
- **CUDA vs the best public setup:** on anchored, published accuracy numbers the CUDA is **LEVEL** in all three modes, not clearly ahead (§3). A clear lead needs three bench-confirmed assumptions: (1) learned recall, (2) catch-net at 2-bit, (3) the link speed. With those it leads by **+14–17% speed** and **+4–13% memory**.
- **Correction to RESULTS-:** that report said the divert mode gave about 40% more memory saved than the best public stack. That no longer holds. Once KVTuner's K4V2 packing (PUBLIC, ICML 2025) and ArkVale-style recall over a public NVLink-C2C (GH200) link are counted, the public stack reaches the same memory. In the same way, the earlier "3-bit catch-net" target is matched by public K4V2 at the same average bits, because the catch-net index costs about 0.5 bit. The catch-net only pulls ahead if it works **below** 3 bits average (KV2).
- **Cards:** none. Mode D (A/B/C selectable, default per tier) is already the answer (W11-1), and the variants are kept as tiers.
- **Newly filing-worthy:** nothing new is clear. Learned recall is close to PUBLIC InfiniGen (OSDI 2024) and ShadowKV. Catch-net at 2-bit is close to PUBLIC KVQuant dense-and-sparse. Rooms with PIN catch points are already in the crystal-unit / cube work (filed as PN-8E1). Counsel can judge whether the full combination is worth a claim review **after** the bench.

## 2. Part 1: cube stuff + diodes on every item
Variants: tailored rooms; switched doors; slow physical Rubik turns; capsule / hex-capsule shapes; mirror shell; light funnel; PIN catch diodes; blocking diodes. Every variant stays as a tiered option. "Top tier" for an item means it helps there.

{{TABLE}}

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
