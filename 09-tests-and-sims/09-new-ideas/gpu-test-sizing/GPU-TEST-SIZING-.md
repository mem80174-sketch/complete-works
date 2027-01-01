# GPU test sizing: Syldrun learned recall (the "CUDA" item) on bigger models

**PRIVATE. the project, sole inventor. NOT A FILING. Nothing rented, signed up for, paid or contacted.**
Written Tuesday, December 1, 2026 (PT). Answers "Yes" to sizing the paid GPU test.

Labels: **QUOTE** = public source (linked). **MEASURED** = on this box. **DERIVED** = arithmetic on quotes/measurements. **ASSUMED** = my judgment, flagged. Every dollar figure is DERIVED from the hours below; nothing is a vendor quote for this job.

## 1. Answer first

| Tier | GPU hours (billed, incl. contingency) | Cost, Runpod Secure H100 PCIe $2.89/h | Same hours on Community H100 PCIe $1.99/h | Storage (1 month) | **Total, Secure** |
|---|---|---|---|---|---|
| **Minimal** | 13.4 h base, **17.4 h** with 30% | $50.16 | $34.54 | $4.20 | **about $54** |
| **Recommended** | 33.9 h base, **44.1 h** with 30% | $127.48 | $87.78 | $8.40 | **about $136** |
| **Full** | 80.0 h base, **108.0 h** with 35% | $312.00 | $214.84 | $17.50 | **about $330** |
| Optional add-on: 70B-class, 2x H200 | 18.5 h base, **25.9 h** with 40% (x2 GPUs) | $273.76 at $5.29/GPU-h | n/a | $21.00 | about $295 |

Egress/ingress: **$0**. Runpod pods have no data in/out fees ([docs.runpod.io/pods/pricing](https://docs.runpod.io/pods/pricing)). The add-on is not in the three tiers.

**Gate before the bulk spend:** Stage 0 is a short pilot that measures the real tokens per second. I re-quote from that number before any big stage, and you can stop there having spent roughly $15 (Minimal) to $38 (Full): Stage 0 hours at the Secure rate, with contingency.

## 2. What exists today (MEASURED, this box)

- Bench: Qwen2.5-0.5B-Instruct on CPU. Learned recall level with public query-aware on GSM8K (81 vs 80 of 200); gap-trained 82 vs 80 (noise); wikitext-2 perplexity within +0.09 of query-aware (RESULTS-.md, RESULTS-.md).
- GSM8K: 200 questions, 55,121 generated tokens, 1,075.6 s per config on CPU, so about 19.5 ms per token all-in. That is the harness-speed anchor.
- The harness is research code: per-step Python/numpy features plus a gradient-boosting predictor, driven by the model's attention, with the cache simulated by masks. **It runs on GPU only after a port, and the long-context path needs a GPU-resident rewrite** (eager attention matrices at 32K do not fit; the per-step feature work scales with context length). That engineering is not GPU hours and is not priced here.

## 3. Throughput inputs

| Input | Value | Basis |
|---|---|---|
| 8B decode, Hugging Face `generate`, batch 1, H100 SXM, 2k context | 18.47 ms/token (54 tok/s) | QUOTE: [ayushgarg70/llm-decode-profiling](https://github.com/ayushgarg70/llm-decode-profiling); same source: vLLM 6.37 ms, batching to 6,530 tok/s at batch 128 |
| vLLM Llama-3.1-8B on one H100, offline | about 5,777 tok/s (FP8, MLPerf) to 11,200 tok/s (BF16) | QUOTE: [Red Hat MLPerf v5.1](https://www.redhat.com/en/blog/efficient-and-reproducible-llm-inference-red-hat-mlperf-inference-v51-results), [Hands-On Labs wk4](https://hungchun0201.github.io/agentic-ai-survey/ai-infra-basics/hands-on/week-04.html). Not used: our harness is not vLLM. Shows the speed-up if rewritten (not counted). |
| Harness overhead per token | 19.5 ms | MEASURED upper bound (above) |
| Per-process speed used | 18.47 + 19.5 = about 38 ms/token (26 tok/s) | DERIVED |
| Concurrent processes sharing one GPU | 3 effective | ASSUMED; launching 4 and losing 25% |
| **Aggregate decode used** | **75 tok/s per GPU** | DERIVED, rounded down |
| Prefill used (HF eager, chunked) | 5,000 tok/s | ASSUMED: about 25% of a roofline of 16 GFLOP/token / (756 TFLOPS x 0.4) = about 18.9K tok/s. H100 PCIe 756 TFLOPS dense BF16: [AI Compute Tracker](https://aicomputetracker.com/hardware/h100-pcie/). Quadratic attention term added (x1.07 at 4K, x1.13 at 8K, x1.27 at 16K, x1.54 at 32K, DERIVED). |
| GSM8K output length | 300 tokens/question | ASSUMED: measured 276 on the 0.5B model, +10% |
| RULER output / LongBench output | 64 / 100 tokens | ASSUMED |
| KV cache per token, Llama-3.1-8B | 128 KiB (32 layers x 8 KV heads x 128 x 2 x 2 bytes) | DERIVED from its config.json (read from a public mirror). 32K context = 4 GiB, 128K = 16 GiB per sequence. |
| KV per token, Qwen2.5-7B / 72B | 56 KiB / 320 KiB | DERIVED from their configs (Hugging Face) |

## 4. Stages and hours

Each stage lists the setup, the GPU hours (before contingency), and the basis. Script and raw output: `size_model.py`, `size_model_output.json` (same folder).

| Stage | Minimal | Recommended | Full |
|---|---|---|---|
| **S0** Shakeout: port harness, smoke tests, measure real tok/s (ASSUMED debug time) | 4.0 h | 6.0 h | 10.0 h (two model families) |
| **S1** Train predictors on the big model's own attention traces (teacher-forced GSM8K-train generations plus 16K-token traces; GBM fit on the pod CPU) | 0.5 h | 0.9 h | 1.7 h |
| **S2** wikitext-2 perplexity (windows x 1,024 tok x policies x settings) | 16 x 6 x 2 = 0.7 h | 24 x 8 x 4 = 2.9 h | 40 x 12 x 4 = 7.3 h |
| **S3** GSM8K, full test set **n = 1,319**, Llama-3.1-8B-Instruct | 4 configs = 5.9 h | 8 configs = 11.7 h | 12 configs = 17.6 h |
| **S3b** GSM8K, Qwen2.5-7B-Instruct (second family) | none | none | 8 configs = 11.7 h |
| **S4** Long context, RULER-style (generated: 500 per task per length is the published design; I use fewer) | 4 tasks x 50 x {8K, 32K} x 3 configs = 2.3 h | 6 x 100 x {8K, 16K, 32K} x 4 = 12.4 h | 8 x 100 x {4K, 8K, 16K, 32K} x 4 = 18.1 h |
| **S5** LongBench, all 4,750 items (21 tasks, avg 6,711 words English) | none | none | x 3 configs = 13.6 h |
| **Base total** | **13.4 h** | **33.9 h** | **80.0 h** |
| Contingency (ASSUMED: unmeasured harness speed, re-runs, idle pod time) | +30% | +30% | +35% |

Configs: "without Syldrun" = full cache, eviction-only, static recall, PUBLIC query-aware. "With Syldrun" = learned recall, hybrid, gap-trained, each also with 3-bit K/V (KV3) where listed. Both sides are in every tier, as requested (/).

Sources for the benchmarks: [LongBench, 4,750 instances](https://arxiv.org/abs/2308.14508); [RULER, 13 tasks, 500 examples per task per length](https://arxiv.org/abs/2404.06654).

## 5. What the numbers can and cannot prove (statistics)

GSM8K has 1,319 test questions, so one model's accuracy has a standard error of about 1.4 points at 57% ([quote](https://pith.science/paper/2309.09117)). Comparing two methods on the same questions uses a paired test (McNemar) where only questions they disagree on count ([method](https://sabrresearch.com/cookbooks/power-analysis-for-benchmark-design); formula: n = (1.96 sqrt(d) + 0.84 sqrt(d - delta^2))^2 / delta^2, DERIVED).

Disagreement rate d is ASSUMED 3% to 6%, from our bench (two methods differed on 1 and 6 of 200 questions, 0.5% to 3%). Smallest gap detectable at 80% power, alpha 0.05 (DERIVED):

| Questions | d = 3% | d = 6% | d = 10% |
|---|---|---|---|
| 200 (today's bench) | 3.4 pts | 4.8 pts | 6.2 pts |
| **1,319** (one model) | 1.3 pts | 1.9 pts | 2.4 pts |
| 2,638 (two models pooled) | 0.95 pts | 1.3 pts | 1.7 pts |

So: **the "82 vs 80" question cannot be settled by any tier.** A true 1-point edge needs about 2,350 to 4,700 paired questions. The tiers can show (a) learned recall is **not worse than** full cache or query-aware by more than about 1.3 to 2 points on a real 8B model, and (b) if the true edge is 2 points or more, whether it shows. That is the honest claim: "matches the best public method on an 8B model, with no accuracy loss shown", plus a lead only where long-context retrieval shows a gap larger than the noise.

## 6. What each tier proves

- **Minimal (about $54):** The method works on a real 8B model, not just a 0.5B toy. Full GSM8K, 4 configs; first long-context look (8K and 32K, 4 tasks, 50 items each, so wide error bars per cell). Proves: no collapse at scale; parity within about 2 points on math. Does not prove: a win, any model-family generality, 64K+ context.
- **Recommended (about $136):** Adds all hybrid/gap/KV3 versions, 4 perplexity settings, and a 3-length long-context grid with 100 items per task. Proves: parity or better versus public query-aware at 8B with a proper sample; the 3-bit-plus-recall combination at 8B; whether the long-context advantage appears at 8K/16K/32K. This is the tier I recommend as the credible demo-to-buyer package.
- **Full (about $330):** Adds a second model family (Qwen2.5-7B) so results are not one-model luck, 12 configs, full LongBench, and the biggest RULER grid. Proves: repeatable across two families and two long-context suites. 64K and 128K are not included (Qwen2.5-7B's published window is 32K, so only Llama can go longer; a 64K slice would add roughly the S4 cost per extra length, not priced).
- **70B add-on (about $295, 2x H200 at $5.29/GPU-h):** GSM8K 500-question subset x 3 configs and a small 8K/32K grid on a 70B-class model, to answer "does it hold at the buyer's scale". 500 questions is too few to detect a small gap; it is a feasibility check. Per-token cost ASSUMED 100 ms (vLLM TP=2 batch-1 is 29.9 ms on 2x H100, [quote](https://hungchun0201.github.io/agentic-ai-survey/ai-infra-basics/hands-on/week-13.html), times about 2.9 for the Hugging Face vs vLLM ratio plus overhead). Weights are 140 GB in BF16, so storage is larger.

## 7. Prices used (verified Dec 1, 2026, [runpod.io/pricing](https://www.runpod.io/pricing), updated Nov 26, 2026)

H100 PCIe 80 GB: Secure $2.89/h, Community $1.99/h. H100 SXM: Secure $4.39/h, Community $2.69/h. H200 141 GB: Secure $5.29/h, Community from $3.59/h. A100 PCIe 80 GB $2.09/h; L40S 48 GB $1.09/h (cheaper options for Stage 0 debugging only; not used in totals). Storage: network volume $0.07/GB/month under 1 TB; volume disk $0.10 running / $0.20 stopped. Storage sizes used (ASSUMED): 60 / 120 / 250 GB (weights 15 to 16 GB each plus traces and outputs); the 70B add-on 300 GB. Billing is per second. Pods need at least one hour of credit to deploy, and the default account spend limit is $80/h (docs).

Community Cloud is cheaper but has no dedicated-host guarantee; the Secure column is the planning figure. Other providers were not priced.

## 8. Practical notes

- Llama-3.1 models need Meta's license accepted on Hugging Face and a read token (free). Qwen2.5-7B did not need one for its config. Nothing has been signed up for or accepted.
- Stage the spend: S0 first (cap about $15 to $38 by tier), re-quote, then S1 to S3, then S4/S5. Stop at any gate.
- If the harness is rewritten as batched GPU code, the decode stages could be many times faster (the quoted vLLM-class batching reaches 6,530 tok/s vs 54 tok/s for one HF stream, so up to about 100x in the best case; real gain would be less). I did not count that, because it is engineering work I have not done.
- Anything for a filing or outreach stays held; results from this test would be labeled as measurements on named models only.

## 9. Not done / limits

No GPU was rented or priced beyond reading public pages. All throughput for **our** harness on a GPU is an estimate until S0. The 3-process concurrency, 5K tok/s prefill, 300-token answers, and contingency percentages are my assumptions, labeled above.
