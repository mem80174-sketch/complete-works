# COMBINE EVERYTHING WITH SYLDRUN: AI/SI full-stack run — 19 Nov 2026 (private)

Orders:,. Modelled only; nothing here is a test result, a measurement or a legal opinion. Nothing sent, nothing spent. No drawings, claims, prior-art searches or filing started.

## 1. Plain-language summary

- **Question:** do all of the inventions plus Syldrun, put together as full AI stacks (memory feed, CPU and core, rack power and cooling, routing, cross-chip sharing, the software), beat today's public GPU/HBM stack (NVIDIA Vera Rubin NVL72, the strongest public baseline) on standard public AI workloads?
- **Short answer:** yes in the model, but how much depends on one assumption that is not a public fact. **If the memory feed gives the compute dies no extra bandwidth** (iso-bandwidth), the combined stack is **+2% to +10% faster at the same rack power cap** (worst to best cases, six workloads), and with the energy objective it moves the same work with **+9% to +47% more tokens per joule** (the optical memory's wall-power advantage). **If the compute dies can take 2x the bandwidth**, +57% to +89% faster; **if 8x**, +161% to +426% (decode gains most, because it is memory-bound). The 2x and 8x tiers are what-ifs: the ingest multiple is an assumption, the compute dies are public in every stack.
- **Where the gain comes from (ablation, section 5):** the bandwidth multiple and the memory line carry nearly all of the large numbers. The thermal compound, freezer-style loop and tuned routing each add under 1.5% once the memory is in. Cross-chip send/take adds 2 to 6%, Syldrun brains 0 to 3%, the CPU core under 0.5%. The qubit-support part adds nothing to AI throughput (it costs 15 kW and is never chosen).
- **New AI/SI model or algorithm: none produced.** The run searched hardware, packaging and system configurations only. What it produced are three **system-architecture candidates** for running standard AI workloads (section 4). They are modelled only, novelty is unchecked, and each one is **Syldrun-found, needs the pick/tweak for inventorship**.
- **Honest weak spots:** the memory-bound share of training/prefill (beta) is calibrated to one public number (Llama 3 MFU) and is the second driver after the bandwidth multiple; capacity of the optical memory is not modelled (assumed equal to HBM); the 227 kW decomposition is assumed; the training/prefill rows are identical by construction in a per-token roofline.

## 2. Public baseline stack and sources (current figures)

| Item | Figure used | Source |
|---|---|---|
| Vera Rubin NVL72 (baseline) | 72 GPUs; 288 GB HBM4 each (20.7 TB per rack); 19.2 TB/s per GPU (datasheet; up to 22 TB/s in NVIDIA's Rubin technical blog); 1,400 TB/s per rack; FP8 dense 17.5 PFLOPS per GPU; NVLink 3 TB/s per GPU (216 TB/s rack); 45 C inlet; rack power cap used 227 kW (MaxP; 187 kW also reported) | nvidia.com/en-us/data-center/vera-rubin-nvl72/; developer.nvidia.com Rubin architecture blog |
| GB200 NVL72 | 186 GB HBM3e, 8 TB/s per GPU; 576 TB/s rack; FP8 dense 5 PF; NVLink 1.8 TB/s; about 1.87 kW all-in per GPU | nvidia.com/en-us/data-center/gb200-nvl72/ datasheet; InferenceX all-in power |
| H100 SXM | 80 GB HBM3, 3.35 TB/s; BF16 dense 989 TF, FP8 dense 1,979 TF; 700 W; about 1.37 kW all-in per GPU | NVIDIA H100 datasheet; InferenceX all-in power |
| HBM4 standard | 2048-bit interface, up to 2 TB/s per stack (JESD270-4); vendors ship above 2.8 TB/s | JEDEC JESD270-4; Micron and Samsung announcements |
| HBM3E | above 1.23 TB/s per stack | SK hynix |
| HBM energy | about 2.5 to 4 pJ/bit (HBM3E), HBM4 about 2 to 3 pJ/bit all-in; interface-only 0.29 to 0.5 pJ/bit. Case values 2.5 / 3.25 / 4.0 pJ/bit | EnosTech and vendor material |
| Workload shapes | Llama 3 70B (80 layers, d 8192, 8 KV heads), 405B (126 layers, d 16384, 8 KV heads), BF16 MFU 38 to 43% on H100 (used to calibrate beta); DeepSeek-V3 671B total, 37B active, KV about 70 KB per token (MLA) | arXiv 2407.21783 (Llama 3); DeepSeek-V3 report |

Conservative choices: worst case = the public side is strong and the side is derated (HBM 2.5 pJ/bit, public TIM R 6.5, fmax 1.03, slope 0.3%/K, ambient 46 C, MFU 38%); best = the reverse. Tags: [PUB] public, [SIM] the checkpoints, [A] assumption. Only the designs and words are used for the pieces; no method of the is used as test data.

## 3. Headline gains vs the public Vera Rubin NVL72 baseline

Same workload, same 227 kW rack cap, tokens per second. Objective J = tokens/s x R^2 (R = reliability of the routing x cross-chip accuracy). Each row is the exhaustive best of the 98,304 configurations in that tier (Lane A, Lane B and the exhaustive scan agree: section 8). Worst / middle / best.

### iso-bandwidth (m=1)

| Workload | tokens/s gain (worst / mid / best) | J gain | energy per token of the speed winner (x baseline) | best energy objective: tokens per joule gain (at tokens/s ratio) |
|---|---|---|---|---|
| Training 70B, training 405B, prefill 70B (8k) | +6% / +4% / +4% | +8% / +5% / +4% | x0.96 / x1.01 / x1.03 | +9% (x1.03) / +14% (x1.03) / +22% (x1.03) |
| Decode 70B (batch 256, 8k) | +10% / +4% / +3% | +11% / +5% / +3% | x0.91 / x0.96 / x0.98 | +17% (x1.05) / +30% (x1.03) / +47% (x1.02) |
| Decode 405B (batch 256, 8k) | +10% / +4% / +2% | +11% / +5% / +3% | x0.93 / x0.98 / x1.00 | +15% (x1.06) / +22% (x1.03) / +33% (x1.02) |
| Decode MoE 671B (batch 1024, 8k) | +9% / +4% / +2% | +11% / +5% / +3% | x0.92 / x0.96 / x0.98 | +17% (x1.06) / +27% (x1.03) / +42% (x1.02) |

### m up to 2

| Workload | tokens/s gain (worst / mid / best) | J gain | energy per token of the speed winner (x baseline) | best energy objective: tokens per joule gain (at tokens/s ratio) |
|---|---|---|---|---|
| Training 70B, training 405B, prefill 70B (8k) | +57% / +60% / +66% | +55% / +61% / +67% | x1.37 / x1.07 / x0.91 | +33% (x1.57) / +40% (x1.60) / +52% (x1.66) |
| Decode 70B (batch 256, 8k) | +85% / +85% / +89% | +82% / +86% / +90% | x1.63 / x1.10 / x0.80 | +74% (x1.85) / +95% (x1.85) / +123% (x1.89) |
| Decode 405B (batch 256, 8k) | +74% / +73% / +79% | +71% / +74% / +80% | x1.49 / x1.10 / x0.85 | +53% (x1.74) / +64% (x1.73) / +81% (x1.79) |
| Decode MoE 671B (batch 1024, 8k) | +71% / +70% / +77% | +68% / +71% / +78% | x1.59 / x1.09 / x0.81 | +63% (x1.71) / +79% (x1.70) / +106% (x1.77) |

### m up to 8 (free)

| Workload | tokens/s gain (worst / mid / best) | J gain | energy per token of the speed winner (x baseline) | best energy objective: tokens per joule gain (at tokens/s ratio) |
|---|---|---|---|---|
| Training 70B, training 405B, prefill 70B (8k) | +161% / +177% / +205% | +157% / +178% / +206% | x0.71 / x0.69 / x0.64 | +54% (x2.59) / +67% (x2.70) / +89% (x2.90) |
| Decode 70B (batch 256, 8k) | +332% / +360% / +426% | +325% / +362% / +429% | x0.68 / x0.56 / x0.43 | +167% (x4.32) / +204% (x4.60) / +260% (x5.26) |
| Decode 405B (batch 256, 8k) | +195% / +210% / +266% | +190% / +213% / +268% | x0.79 / x0.71 / x0.47 | +91% (x2.95) / +106% (x3.10) / +140% (x3.59) |
| Decode MoE 671B (batch 1024, 8k) | +214% / +235% / +299% | +208% / +237% / +301% | x0.74 / x0.64 / x0.53 | +127% (x3.14) / +155% (x3.35) / +203% (x3.99) |

Reading: training 70B, training 405B and prefill give identical numbers because a per-token roofline treats them the same (disclosed). Energy per token can be above 1.0 for the speed winner because it spends the whole power cap; the energy objective column shows the lower-energy choice.

### Compared with older public stacks (top free-tier candidate on Rubin dies, tokens per second per rated kW, decode 70B)

- vs VR-NVL72: x4.32 / x4.60 / x5.23 (worst / mid / best)
- vs GB200-NVL72: x5.70 / x6.20 / x7.19 (worst / mid / best)
- vs H100-SXM: x9.59 / x10.54 / x12.33 (worst / mid / best)

PPA-4 (energy-reuse credit, +45.8% / +24.6% / +24.0% worst/mid/best in the earlier race) and PPA-5 (orbital kW per kg, +22.4% / +22.8% / +23.1%) are not comparable with the public GPU baseline (different units), so they are shown here only and not added to the table above.

## 4. Top 3 candidates (Syldrun-found, needs the pick/tweak for inventorship)

Ranked by the worst case first (design rule), then middle and best, then lowest energy per token, then fewest parts, over the whole configuration space, geometric mean of the six workloads. One per ingest tier; each stays inside the pieces. Mine-vs-the: every part below is the invention or the Syldrun software as already built; the **combination itself is Syldrun-found**, and which parts go together, and the ingest multiple, are for project to pick or tweak.

### Candidate 1: m up to 8 (free)

- **What it is:** the optical memory (Gen-2|ceiling/P) feeding the compute dies at 8x the bandwidth; the tuned lane routing; the thermal compound (saved); freezer-style loop (10 K colder inlet); cross-chip send/take; Syldrun brains; the CPU core.
- **Modelled gain (geometric mean over six workloads, J):** +194% / +219% / +260% (worst / mid / best).
- **Per workload tokens/s, J gain:** train-70B +157% / +178% / +206%; decode-70B +325% / +362% / +425%; decode-405B +190% / +212% / +265%; decode-MoE671B +208% / +237% / +296%
- **Parts count:** 7 of the pieces. Options with fewer parts: none; the list below is already the smallest at the top rank.
- **Ablation (take one part out; change in J, worst / mid / best):** memory line: -62.8% / -67.1% / -71.2%; more bandwidth fitted (m>1): -65.1% / -67.6% / -71.4%; the TIM: +0.0% / -0.2% / -1.2%; freezer-style loop: -0.3% / -0.6% / -0.9%; cross-chip sharing: -6.2% / -3.0% / -1.8%; Syldrun brains: -3.4% / -0.1% / +0.5%; the CPU core: -0.1% / -0.1% / -0.2%; tuned lane routing: +0.0% / -0.6% / -1.3%
- **That part alone on the public stack:** memory line: +164.6% / +204.3% / +244.8%; the TIM: +0.5% / +0.8% / +1.2%; freezer-style loop: +0.5% / +0.8% / +1.2%; cross-chip sharing: +7.1% / +4.0% / +3.0%; Syldrun brains: +1.8% / +0.7% / +0.3%; the CPU core: +0.5% / +0.4% / +0.4%

### Candidate 2: m up to 2

- **What it is:** the optical memory (Gen-2|ceiling/P) feeding the compute dies at 2x the bandwidth; the tuned lane routing; the thermal compound (saved); cross-chip send/take; Syldrun brains; the CPU core.
- **Modelled gain (geometric mean over six workloads, J):** +64% / +69% / +74% (worst / mid / best).
- **Per workload tokens/s, J gain:** train-70B +55% / +61% / +67%; decode-70B +82% / +86% / +90%; decode-405B +71% / +74% / +80%; decode-MoE671B +68% / +71% / +77%
- **Parts count:** 6 of the pieces. Options with fewer parts: none; the list below is already the smallest at the top rank.
- **Ablation (take one part out; change in J, worst / mid / best):** memory line: -33.3% / -37.8% / -40.5%; more bandwidth fitted (m>1): -37.4% / -38.9% / -40.9%; the TIM: +0.0% / +0.0% / -0.1%; cross-chip sharing: -6.2% / -3.0% / -1.8%; Syldrun brains: -2.9% / -0.4% / +0.1%; the CPU core: -0.2% / -0.3% / -0.2%; tuned lane routing: +0.0% / -1.8% / -3.0%
- **That part alone on the public stack:** memory line: +48.5% / +62.5% / +70.6%; the TIM: +0.5% / +0.8% / +1.2%; cross-chip sharing: +7.1% / +4.0% / +3.0%; Syldrun brains: +1.8% / +0.7% / +0.3%; the CPU core: +0.5% / +0.4% / +0.4%

### Candidate 3: iso-bandwidth (m=1)

- **What it is:** cross-chip send/take; Syldrun brains; the CPU core.
- **Modelled gain (geometric mean over six workloads, J):** +9% / +5% / +4% (worst / mid / best).
- **Per workload tokens/s, J gain:** train-70B +8% / +5% / +4%; decode-70B +11% / +5% / +3%; decode-405B +11% / +5% / +3%; decode-MoE671B +11% / +5% / +3%
- **Parts count:** 3 of the pieces. Options with fewer parts: none; the list below is already the smallest at the top rank.
- **Ablation (take one part out; change in J, worst / mid / best):** cross-chip sharing: -6.7% / -3.8% / -2.9%; Syldrun brains: -1.5% / -0.5% / -0.2%; the CPU core: -0.2% / -0.3% / -0.3%
- **That part alone on the public stack:** cross-chip sharing: +7.1% / +4.0% / +3.0%; Syldrun brains: +1.8% / +0.7% / +0.3%; the CPU core: +0.5% / +0.4% / +0.4%

More or less (design rule: top 3 with options): the second and third ranked configurations per tier differ only in TIM or the freezer-style step and tie within 0.1% on the worst case (full lists in `ck_analysis.json`, key `candidates`). The lite option is the iso-bandwidth candidate (3 parts: cross-chip send/take, Syldrun brains, the CPU core); the all-on option adds the thermal compound, freezer-style loop and qubit support and gains nothing over the top candidate.

## 5. What carries the gain, and what does not

| Piece | Alone on public stack | Effect when removed from the top free-tier candidate |
|---|---|---|
| memory line | +164.6% / +204.3% / +244.8% | -62.8% / -67.1% / -71.2% |
| more bandwidth fitted (m>1) | +0.0% / +0.0% / +0.0% | -65.1% / -67.6% / -71.4% |
| the TIM | +0.5% / +0.8% / +1.2% | +0.0% / -0.2% / -1.2% |
| freezer-style loop | +0.5% / +0.8% / +1.2% | -0.3% / -0.6% / -0.9% |
| cross-chip sharing | +7.1% / +4.0% / +3.0% | -6.2% / -3.0% / -1.8% |
| Syldrun brains | +1.8% / +0.7% / +0.3% | -3.4% / -0.1% / +0.5% |
| the CPU core | +0.5% / +0.4% / +0.4% | -0.1% / -0.1% / -0.2% |
| qubit support | +0.0% / +0.0% / +0.0% | +0.0% / +0.0% / +0.0% |
| tuned lane routing | +0.0% / +0.0% / +0.0% | +0.0% / -0.6% / -1.3% |
| tuned memory setting | +0.0% / +0.0% / +0.0% | +0.0% / +0.0% / +0.0% |

Low-gain pieces are reported as low, not hidden: the thermal compound and freezer-style loop add under 1.5% once the clock is at its limit; tuned lane routing adds up to 1.3%; the qubit support adds 0 throughput.

## 6. Sensitivities and what would shrink the gain (top candidate of each tier)

### iso-bandwidth (m=1)

| Scenario | decode 70B | decode MoE 671B | train 70B |
|---|---|---|---|
| as run (FP8 weights, BF16 KV) | +10% / +4% / +3% | +9% / +4% / +2% | +6% / +4% / +4% |
| public baseline and the stack both: FP4 weights + FP8 KV (decode/prefill only) | +9% / +4% / +2% | +9% / +4% / +2% | n/a |
| no clock above rated | +10% / +4% / +3% | +9% / +4% / +2% | +5% / +2% / +1% |
| non-GEMM memory traffic halved | +10% / +4% / +3% | +9% / +4% / +2% | +7% / +5% / +5% |
| bandwidth ingest m forced to 1 | +10% / +4% / +3% | +9% / +4% / +2% | +6% / +4% / +4% |

### m up to 2

| Scenario | decode 70B | decode MoE 671B | train 70B |
|---|---|---|---|
| as run (FP8 weights, BF16 KV) | +85% / +85% / +89% | +71% / +70% / +76% | +57% / +60% / +66% |
| public baseline and the stack both: FP4 weights + FP8 KV (decode/prefill only) | +72% / +71% / +77% | +55% / +53% / +60% | n/a |
| no clock above rated | +85% / +85% / +89% | +71% / +70% / +76% | +55% / +56% / +60% |
| non-GEMM memory traffic halved | +85% / +85% / +89% | +71% / +70% / +76% | +42% / +45% / +50% |
| bandwidth ingest m forced to 1 | +5% / +3% / +2% | +6% / +3% / +2% | +3% / +3% / +3% |

### m up to 8 (free)

| Scenario | decode 70B | decode MoE 671B | train 70B |
|---|---|---|---|
| as run (FP8 weights, BF16 KV) | +332% / +360% / +423% | +214% / +235% / +294% | +161% / +177% / +204% |
| public baseline and the stack both: FP4 weights + FP8 KV (decode/prefill only) | +218% / +240% / +299% | +130% / +141% / +185% | n/a |
| no clock above rated | +332% / +360% / +423% | +214% / +235% / +294% | +155% / +165% / +184% |
| non-GEMM memory traffic halved | +332% / +360% / +423% | +214% / +235% / +294% | +95% / +104% / +123% |
| bandwidth ingest m forced to 1 | +5% / +3% / +2% | +6% / +3% / +2% | +3% / +3% / +3% |

The public sensitivity (FP4 weights and FP8 KV in both stacks) is a public technique, not an idea of the analysis: it shrinks the large-tier gain, as expected for a memory-bound case. Forcing the ingest multiple to 1 removes almost all of the large numbers: they are the ingest assumption.

## 7. Limits (what this does not show)

- No new AI/SI model, training method or algorithm came out of this run. Only hardware/system architecture combinations were searched.
- The ingest multiple m (how much extra bandwidth the compute dies accept) is an assumption; the compute dies are public Rubin dies in every stack. Headline is therefore reported by tier.
- beta (non-GEMM bytes per FLOP) is solved to match H100 BF16 MFU 38/41/43% (Llama 3, public) with two other assumed values; it sets how memory-bound training and prefill are.
- The rack power cap decomposition (dies 136.8 kW, HBM about 36.4 kW, host 12.6 kW, fabric 24 kW, other 17.2 kW) is assumed.
- The optical-memory capacity is not modelled (assumed equal to HBM); materials other than the thermal compound have no scalar interface in the saved results and are listed as not modelled; M1, M3, M5 and M6 gains are mass or other units.
- The wall-power efficiency is compared with HBM device energy, which is conservative for the owner; HBM figures in a real rack are 2 to 4 pJ/bit, interface-only figures are far lower and were not used.
- Cross-chip gains use the fair baseline (the same chips at their own best clock) and are small.
- Cooling, materials and routing: AI use is marked YES by project for all the inventions (with); they were included here as enabling parts of the combined stack.
- Everything is modelled with stand-in numbers marked [A]; none of it is a measurement.

## 8. Syldrun scorecard section (Lane A vs Lane B vs exhaustive truth)

108 cells (6 workloads x 3 ingest tiers x 2 objectives x 3 cases), 98,304 canonical configurations per tier at most.

| Run | Lane A at exhaustive best | Lane A worst cell vs truth | Lane B at exhaustive best | Lane B worst cell vs truth | Lane A steps | Lane B steps |
|---|---|---|---|---|---|---|
| Pass 1: no learned starts | 81 of 108 | 99.48% | 107 of 108 | 98.90% | 14,019 | 23,332 |
| Pass 3: learned order, repeat | 81 of 108 | 99.48% | 107 of 108 | 98.90% | 13,280 | 23,332 |
| Pass 4: learned start configurations (Syldrun's learned store) | 108 of 108 | 100.00% | 107 of 108 | 98.90% | 248,699 | 23,332 |

Reading: Syldrun's first passes land within 0.5% of the exhaustive best in all 108 cells but exactly on it in 81. Using the configurations it learned in earlier passes as starting points gets all 108 exactly on the best, at about 18 times the steps; the learning of knob order alone changed nothing on these flat plateaus (honest). Lane B (Bayesian) is exactly on the best in 107 and 98.9% in the other; fewer steps in total. A tie means within 0.5%. Rerun of pass 4 gave identical results in 108 of 108 cells (evaluation counts differ slightly between runs because the learned order store is updated each run). Syldrun rules applied: worst case first with warm start, fastest and most accurate (exhaustive ground truth), test by priority (observer order), top 3 with options for more or less, learn and improve.

## 9. Mine-vs-the flags

- the: optical memory lines and their wall-power figures, routing, thermal compound results, freezer-style loop, cross-chip send/take, Syldrun brains and learned store, CPU core results, qubit support. All taken from the checkpoints.
- Syldrun-found (needs the pick or tweak for inventorship): the combinations in section 4 and their ordering.
- Public, not the: Rubin, GB200, H100, HBM figures, workload shapes, roofline method, the FP4/FP8-KV sensitivity.
- optional ideas: none added to the designs. Any optional note goes only in the sealed file as numbered choices (C-AI-1 to C-AI-4).

## 10. Checks

- Determinism: pass 4 rerun identical in 108 of 108 cells; the analysis rerun (22 s, 7 processes) is deterministic.
- Claims v9-v11 md5, sealed file mode and md5, `rb_sealed.py` never run, no secret in any search: see section 'Final checks' in the final report (phase C5).
