# RESULTS-: real software bench, 2-bit catch-net and learned recall

**PRIVATE. the project. for counsel only. NOT A FILING. NOT SENT.**
Written (America/Los_Angeles).

These are **REAL measurements** on this box, not models. Setup: CPU only (8 cores, no GPU); Qwen2.5-0.5B-Instruct in HF transformers (fp32 compute; the KV cache is quantized in place). This is a small model on a CPU, so the results are **indicative, not full-scale**. Public methods are marked PUBLIC; the items carry their message id. The exact implementation choices are in `sealed/OPTIONAL-IMPLEMENTATIONS-.md` (the optional, not the).

## The words (verbatim)


## 1. Plain answers
- **Is fewer bits better? Yes, down to 3 bits. No at 2 bits.**
  - 3-bit (KV3, 4.0 bits per value including scales, 4× smaller than FP16): perplexity rose only 2.9% (15.52 → 15.96), and GSM8K was 50.0% against 46.9% for FP16, a difference within noise.
  - 2-bit (KV2, 3.0 bits per value) is a cliff: perplexity +31% (20.34), and GSM8K fell to 26.6% (−20 points; 16 questions lost, 3 gained; sign test p = 0.004).
- **The catch-net  does not rescue 2-bit on this model.**
  - Perplexity: at 2-bit it won back **39% (1% caught, +0.32 bit), 45% (2%, +0.64 bit), 54% (4%, +1.28 bits)** of the lost perplexity. At 3-bit it won back **39% (1%) and 59% (2%)**.
  - GSM8K accuracy: at 2-bit it won back 15% (1%) and 38% (4%). Neither is statistically clear at n = 64.
  - The RESULTS- paper needed **about 83%** recovery at 3-bit. **Measured: 39–59%. Not met.**
  - Where it does help: per extra bit, the catch-net is a better upgrade than adding one more K bit. K3V2 + catch 1% (3.82 bits) gave perplexity 16.01. That beats PUBLIC K4V2 (4.0 bits, 16.15) and plain K3V2 (3.5 bits, 16.44). So the catch-net lies on the best memory-vs-quality curve between whole-bit settings, as a fine-grained knob.
  - On GSM8K, though, the catch-net versions scored lower than their plain twins in two of three pairs: KV3 32 → 24 correct (p = 0.10) and K4V2 30 → 27 (p = 0.51). n = 64 cannot settle this.
- **Learned recall (marking bits + wake-ahead, via Syldrun learning):**
  - The learned recall caught **more needed tokens** (hit rate) than both PUBLIC baselines in all four settings: **41.0% vs 38.9% (query-aware) vs 17.1% (static)** at budget 128, one step ahead.
  - But it won back **less attention mass and gave worse perplexity** than the PUBLIC query-aware recall in all four settings (16.36 vs 15.44 at budget 128, one step ahead).
  - Against the paper's assumption (the effectiveness 0.6/0.8/0.95 vs public 0.25/0.5/0.9), the measured effectiveness (hits as a share of the most the 32 slots could hold) is **about 0.81–0.96**, inside the assumed range. But the PUBLIC query-aware method measured **about 0.70–0.93**, not 0.5. The gap the conditional lead relied on is not there.
- **Does the edge hold?**
  - Over TriAttention-style eviction alone, yes: any recall helps.
  - Over the best public setup on recall, **no, not on this bench**.
  - On packing: the catch-net gives a small per-bit edge on perplexity only.
  - **The conditional lead (+14–17% speed, +4–13% memory) is not confirmed.** The anchored "level" standing stands.
- ** ("no way to make it better?"):** these software benches are the way to keep improving without hardware. One real finding to use now: on this model, 3-bit for both K and V (KV3) beats PUBLIC K4V2 at the same 4.0 bits on perplexity (15.96 vs 16.15). So the best split depends on the model. That supports the mode D (a selectable default per tier): pick per model.

## 2. Test 1: KV-cache packing (KIVI-style baseline vs the catch-net)
**Perplexity:**
- Data: wikitext-2 test, 16 windows of 1,024 tokens, evenly spaced (deterministic), 15,856 scored tokens.
- The context is fed in 32-token chunks. Every token scored sees a quantized cache, with the newest group kept in FP16 (KIVI residual).
- Runtime about 30 s per config.

{{T1PPL}}

**GSM8K accuracy:**
- 64 test questions, random sample with seed 0, zero-shot chat prompt, greedy decoding, up to 320 new tokens, batch of 8 with left padding (padding excluded from all statistics).
- The KV cache is quantized after the prompt and every 32 generated tokens.
- ±95% is the binomial interval. At n = 64, differences under about 10 points are not resolvable.

{{T1GSM}}

**Catch-net recovery** (share of the loss versus FP16 that it wins back, compared with the same bits without the net):

{{T1REC}}

Bits per value = payload + 1 bit for the FP16 scale and zero per 32 values + caught share × 32 bits (16-bit value + 16-bit index). These are storage-format figures, not measured process RAM. The paper model in charged 0.48 bit for 1%; this implementation costs 0.32 bit.

## 3. Test 2: eviction + recall
**Setup:**
- Each window is 1,024 tokens. The full model's attention is averaged over all 24 layers and 14 heads.
- Eviction: PUBLIC H2O-style, keeping 4 sink tokens + 32 recent tokens + heavy hitters by cumulative attention, with permanent eviction to budget C. Eviction is shared across layers and heads (a simplification). Eviction decisions use the full model's attention.
- A token is **"needed"** at a step if it was evicted but is inside that step's top-C attention.
- **Hit rate** = needed tokens that the 32-slot recall buffer already held, picked d steps earlier (wake-ahead d = 1 or 4).
- Perplexity uses the real model with a per-query keep mask (kept + recalled tokens).
- The learned recall was trained on 6 wikitext-2 train windows (seed 0; 1.20M rows at C = 128, 0.88M at C = 256) and tested on 8 held-out test windows (7,168 and 6,144 query steps). Test 2 runtime: 31 min.

{{T2}}

The most a 32-slot buffer can hold, as a share of needed tokens, is about **46%** at C = 128 (about 69 needed tokens per step) and about **26%** at C = 256 (about 121 per step), using mean counts. Effectiveness = hit rate ÷ that ceiling:

| | the marks + history | PUBLIC query-aware | PUBLIC static |
|---|---|---|---|
| C=128, d=1 | 0.88 | 0.84 | 0.37 |
| C=128, d=4 | 0.81 | 0.70 | 0.36 |
| C=256, d=1 | 0.96 | 0.93 | 0.60 |
| C=256, d=4 | 0.94 | 0.84 | 0.60 |

**Reading:**
- The learned recall ranks which tokens will be needed slightly better, and its edge **grows when it has to wake earlier** (d = 4).
- The public query-aware method still recovers more of the attention that actually matters, so perplexity favours it in all four settings.
- The predictor was trained to pick tokens that enter the top set, not to maximise recovered attention; that choice was the optional (sealed OPT-B-9).
- The marks-only version needs no computation on evicted keys (cheaper). It beats PUBLIC static recall on hit rate and perplexity everywhere. At d = 4 it beats query-aware on hit rate (34.4% vs 32.3%) but not on perplexity.

## 4. Against the RESULTS- assumptions
| Paper assumption  | Measured here (real, small model) | Holds? |
|---|---|---|
| 3-bit catch-net needs ≈83% loss recovery | 39% (1%), 59% (2%) on perplexity; plain 3-bit already lost no GSM8K accuracy (50.0% vs 46.9%) | **No** (and 3-bit plain was fine here) |
| 2-bit + catch-net within ~1 pt (would give ~49–67× memory) | 2-bit + catch: perplexity +14–19%, GSM8K −12.5 to −17 pts | **No** |
| Learned recall effectiveness 0.6/0.8/0.95 vs public 0.25/0.5/0.9 | the 0.81–0.96; public query-aware 0.70–0.93; public static 0.36–0.60 | the range yes; the public gap **no** |
| Conditional lead +14–17% speed, +4–13% memory | not supported by these measurements | **No** |
| Anchored standing: level with best public | consistent | yes |

## 5. Limits (honest)
- One small model (0.5B) on a CPU. Larger models are usually more tolerant of low bits, and the results may differ.
- GSM8K uses n = 64 with one seed (greedy). Perplexity (15,856 tokens) is the precise metric.
- Recall eviction is shared per token across layers and heads, and is driven by the full model's attention.
- Speed was not measured (fake quantization on a CPU says nothing about GPU kernels).
- Sample sizes were kept small to fit the time. Total compute was about 1 h 25 min, a little over the 1.5-hour wall-clock target because the GSM8K runs shared the CPU.
- Seeds: GSM8K question sample seed 0. Recall training windows seed 0. Classifier random_state 0. Wikitext test windows evenly spaced.

## 6. Files
- step4/kvq.py (quantizer + catch-net; test_kvq.py passes), step4/bench1_quant.py, step4/attn_ctl.py, step4/bench2_recall.py, step4/tables_.py, step4/docs_.py
- data/RESULTS-T1-PPL.json, RESULTS-T1-GSM.json + RESULTS-T1-GSM-B.json (per-question results), RESULTS-T2-RECALL.json
- logs/ (raw run logs), sealed/OPTIONAL-IMPLEMENTATIONS-.md
- Environment: venv (torch CPU, transformers, datasets, scikit-learn); model and data cache.

## Honesty
All numbers are measured in this run. Nothing was invented. Nothing was filed, sent or paid. CUDA was ON HOLD per; made it priority in. Hardware benches remain outstanding.
