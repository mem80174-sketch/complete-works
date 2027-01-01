# RESULTS-: learned-recall rerun, trained on recovered attention mass

**PRIVATE. the project. for counsel only. NOT A FILING. NOT SENT.**
Written (America/Los_Angeles).

These are **REAL measurements (bench)**, not models, on this box: CPU only, Qwen2.5-0.5B-Instruct, fp32 compute. Indicative, not full-scale. Public methods are marked PUBLIC. The exact implementation choices are only in `sealed/OPTIONAL-IMPLEMENTATIONS-.md` (the optional, not the). The folder and every filed packet were left untouched.

## The words (verbatim)


## 1. Plain answer

- **Does learned recall now beat the public query-aware method on output quality? No. It is level on GSM8K, and still slightly behind on perplexity.**
- Retraining on recovered attention mass (the "right target") **closed most of the perplexity gap**, but did not overtake the public method in any of the four wikitext settings.
- On GSM8K (200 questions, seed 0): the best mass-target variant (C, top-32 membership) scored **40.5% (81/200)** against **40.0% (80/200)** for PUBLIC query-aware. They differed on only one question (sign test p = 1.0). Target A (attention mass) scored 39.5% (79/200; 1 won, 2 lost vs query-aware, p = 1.0). That is **LEVEL**.
- On wikitext-2 perplexity, PUBLIC query-aware stayed ahead in all four settings. At budget 128, one step ahead: query-aware **15.442**, the mass target A **15.534**, the old top-set target **16.311**, full cache **13.640**. The gap to query-aware shrank from +0.87 (old target in , reproduced here as 16.311) to **+0.09**.
- Every learned variant clearly beats eviction-only and PUBLIC static recall. The remaining gap to an oracle that peeks at the current step's attention is still real (oracle 14.016 at the same setting).
- Combined with KV3 (3-bit K and V): both PUBLIC query-aware + KV3 and the A + KV3 scored **43.5% (87/200)** on GSM8K. That is above the full-cache 38.5%, but the sign test vs full cache is not conclusive (p = 0.17). The two combined configs differed on 6 questions, 3 each way (p = 1.0): **LEVEL** with each other.
- Against RESULTS-: the paper's assumed gap (the effectiveness 0.6/0.8/0.95 vs public 0.25/0.5/0.9) is still not there. Both the method and public query-aware land in the high range. The conditional lead is still not confirmed. Anchored "level" stands.

## 2. Test setup

- Same model and CPU as. Predictors: gradient boosting, 150 iterations, seed 0. Five variants, all reported (never just the best): v0 = old top-set target, retrained; A = attention mass; B = mass share; C = top-32 membership; D = A's target with marks-only features (no compute on evicted keys).
- Wikitext-2: 6 train / 8 test windows of 1,024 tokens, seed 0, same offsets as. Budgets 128 and 256, lookahead 1 and 4, 32 recall slots. Eviction is H2O-style (4 sink + 32 recent + heavy hitters). The baselines (full, eviction-only, static, query-aware) **reproduced exactly** and are reused as such.
- GSM8K: 200 test questions, seed 0 (the first 64 are the same questions as ; full-cache answers on those 64 matched  FP16 exactly, 30/64). Budget C = 192 resident + 32 recall slots, chosen from a 16-question TRAIN pilot. The GSM8K predictor was trained on 40 teacher-forced greedy generations from the GSM8K TRAIN split (8 more held out for offline validation); never the test questions. Online decoding with a keep-mask over a full cache. Variants B and D were not rerun online (runtime); they are reported from wikitext and the offline GSM8K-train validation.

## 3. Wikitext-2 perplexity (bench)

**Budget C = 128 of 1,024 tokens, 32 recall slots (equal memory C+32).** Full cache 13.640; eviction only (C) 20.793; eviction with C+32 slots and no recall 19.805. Reproduction check against: full 13.640, eviction only 20.793.

| Recall policy | Lookahead | Hit rate | Lost attention mass recovered | Perplexity | Next-token acc |
|---|---|---|---|---|---|
| PUBLIC static (H2O score) | 1 | 17.1% | 14.4% | 18.975 | 42.89% |
| PUBLIC query-aware (InfiniGen/Quest-like) | 1 | 38.9% | 35.2% | 15.442 | 46.87% |
| the learned, OLD target (top-set entry), retrained | 1 | 41.0% | 34.5% | 16.311 | 45.96% |
| the learned, target A: attention mass | 1 | 40.4% | 35.5% | 15.534 | 46.79% |
| the learned, target B: mass share | 1 | 40.2% | 35.4% | 15.601 | 46.86% |
| the learned, target C: top-32 membership | 1 | 40.1% | 35.2% | 15.682 | 46.70% |
| the learned, target A, marks only (no key compute) | 1 | 34.1% | 27.5% | 18.298 | 44.11% |
| ORACLE ceiling (uses the step's own attention; not buildable) | 1 | 44.6% | 41.5% | 14.016 | 48.17% |
| PUBLIC static (H2O score) | 4 | 16.8% | 14.1% | 19.023 | 42.84% |
| PUBLIC query-aware (InfiniGen/Quest-like) | 4 | 32.3% | 27.7% | 17.447 | 44.48% |
| the learned, OLD target (top-set entry), retrained | 4 | 37.7% | 29.5% | 18.050 | 44.19% |
| the learned, target A: attention mass | 4 | 36.9% | 30.0% | 17.716 | 44.41% |
| the learned, target B: mass share | 4 | 36.6% | 29.8% | 17.749 | 44.27% |
| the learned, target C: top-32 membership | 4 | 37.1% | 29.9% | 17.796 | 44.32% |
| the learned, target A, marks only (no key compute) | 4 | 34.0% | 27.4% | 18.257 | 44.04% |
| ORACLE ceiling (uses the step's own attention; not buildable) | 4 | 44.6% | 41.5% | 14.016 | 48.17% |

**Budget C = 256 of 1,024 tokens, 32 recall slots (equal memory C+32).** Full cache 12.881; eviction only (C) 17.603; eviction with C+32 slots and no recall 16.857. Reproduction check against: full 12.881, eviction only 17.603.

| Recall policy | Lookahead | Hit rate | Lost attention mass recovered | Perplexity | Next-token acc |
|---|---|---|---|---|---|
| PUBLIC static (H2O score) | 1 | 15.9% | 15.4% | 16.417 | 45.55% |
| PUBLIC query-aware (InfiniGen/Quest-like) | 1 | 24.5% | 37.4% | 14.091 | 48.42% |
| the learned, OLD target (top-set entry), retrained | 1 | 25.4% | 35.3% | 15.214 | 47.00% |
| the learned, target A: attention mass | 1 | 24.9% | 37.8% | 14.217 | 48.24% |
| the learned, target B: mass share | 1 | 24.8% | 37.5% | 14.186 | 48.39% |
| the learned, target C: top-32 membership | 1 | 24.8% | 37.5% | 14.265 | 48.31% |
| the learned, target A, marks only (no key compute) | 1 | 23.7% | 29.1% | 16.117 | 45.78% |
| ORACLE ceiling (uses the step's own attention; not buildable) | 1 | 25.7% | 43.9% | 13.097 | 49.35% |
| PUBLIC static (H2O score) | 4 | 15.8% | 15.0% | 16.461 | 45.60% |
| PUBLIC query-aware (InfiniGen/Quest-like) | 4 | 22.2% | 29.5% | 15.496 | 46.48% |
| the learned, OLD target (top-set entry), retrained | 4 | 24.8% | 30.8% | 16.104 | 46.02% |
| the learned, target A: attention mass | 4 | 24.3% | 31.9% | 15.653 | 46.37% |
| the learned, target B: mass share | 4 | 24.1% | 31.6% | 15.684 | 46.43% |
| the learned, target C: top-32 membership | 4 | 24.3% | 31.6% | 15.955 | 46.30% |
| the learned, target A, marks only (no key compute) | 4 | 23.7% | 28.9% | 16.173 | 45.71% |
| ORACLE ceiling (uses the step's own attention; not buildable) | 4 | 25.7% | 43.9% | 13.097 | 49.35% |


## 4. GSM8K, 200 questions, seed 0 (bench)

| Config | Questions | Accuracy | ±95% | Hit rate | vs eviction-only 224 (won / lost, sign test p) | vs PUBLIC query-aware (won / lost, p) |
|---|---|---|---|---|---|---|
| Full cache (no eviction) | 200 | 38.5% (77/200) | 6.7 | — | — | — |
| Eviction only, 192 slots | 200 | 11.0% (22/200) | 4.3 | — | 7 / 13, p=0.26 | — |
| Eviction only, 224 slots (= equal memory to recall) | 200 | 14.0% (28/200) | 4.8 | — | — | — |
| + PUBLIC static recall (192+32) | 200 | 13.5% (27/200) | 4.7 | 36.4% | 3 / 4, p=1.00 | — |
| + PUBLIC query-aware recall (192+32) | 200 | 40.0% (80/200) | 6.8 | 55.9% | 55 / 3, p=0.00 | — |
| + the learned, OLD target (top-set entry), retrained (192+32) | 200 | 39.5% (79/200) | 6.8 | 56.5% | 55 / 4, p=0.00 | 2 / 3, p=1.00 |
| + the learned, target A: attention mass (192+32) | 200 | 39.5% (79/200) | 6.8 | 56.1% | 55 / 4, p=0.00 | 1 / 2, p=1.00 |
| + the learned, target C: top-32 membership (192+32) | 200 | 40.5% (81/200) | 6.8 | 56.2% | 56 / 3, p=0.00 | 1 / 0, p=1.00 |
| PUBLIC query-aware recall + KV3 (3-bit K and V) | 200 | 43.5% (87/200) | 6.9 | 55.5% | 67 / 8, p=0.00 | 26 / 19, p=0.37 |
| the learned (target A) recall + KV3 | 200 | 43.5% (87/200) | 6.9 | 55.8% | 67 / 8, p=0.00 | 26 / 19, p=0.37 |

Offline check of the GSM8K predictor, 8 held-out TRAIN sequences (not the test set):

| Policy (offline, 8 held-out GSM8K-train sequences) | Hit rate | Lost attention mass recovered |
|---|---|---|
| PUBLIC static (H2O score) | 33.0% | 31.0% |
| PUBLIC query-aware (InfiniGen/Quest-like) | 50.5% | 64.4% |
| the learned, OLD target (top-set entry), retrained | 51.1% | 62.5% |
| the learned, target A: attention mass | 50.7% | 64.5% |
| the learned, target B: mass share | 50.5% | 64.2% |
| the learned, target C: top-32 membership | 50.7% | 64.1% |
| the learned, target A, marks only (no key compute) | 44.3% | 46.6% |
| ORACLE ceiling (uses the step's own attention; not buildable) | 52.7% | 68.8% |

## 5. Standing vs the best public setup
| Setting | Best PUBLIC | The best mass-target | Standing |
|---|---|---|---|
| Wikitext ppl, C=128, d=1 | 15.442 (query-aware) | 15.534 (A) | slightly behind |
| Wikitext ppl, C=128, d=4 | 17.447 | 17.716 (A) | slightly behind |
| Wikitext ppl, C=256, d=1 | 14.091 | 14.186 (B) / 14.217 (A) | slightly behind |
| Wikitext ppl, C=256, d=4 | 15.496 | 15.653 (A) | slightly behind |
| GSM8K n=200 | 40.0% query-aware (80/200) | 40.5% (C), 39.5% (A) | **LEVEL** (p = 1.0) |
| GSM8K + KV3 | 43.5% (87/200) | 43.5% (A+KV3) | **LEVEL** (3 / 3, p = 1.0) |

## 6. Full-run queue (logged, not started)
Per, with the correction: all of these results are logged to `FULL-RUN-QUEUE-.md` as Q56. The full run is to test **both sides of the whole Syldrun** — with the entire Syldrun system, and without it — and to keep every version as a tier (all learned variants, public query-aware, static, with and without KV3, with and without Syldrun). **The full run was not started.** It waits for the go.

## 7. Limits and what went wrong

- One small model (0.5B) on a CPU. Indicative, not full-scale. Speed was not measured.
- GSM8K n = 200, one seed, greedy decoding. ±95% intervals are about ±6–7 points; the 0.5-point gaps among the recall methods are far inside the noise, and the pairwise tests confirm they almost always get the same questions right.
- Eviction is shared across layers and heads, and is driven by the model's attention. The public query-aware method is given exact previous-step attention (no approximation cost counted).
- The first wikitext pass was killed by the box running out of memory (OOM) while four large jobs shared 16 GB. It was resumed from the saved JSON; the finished numbers match the baselines exactly.
- Variants B and D have no online GSM8K numbers.
- Wall time from the first job to the last was about 3 hours 10 minutes (10:26 AM to).

## 8. Files

- step4/rcommon.py, ctl2.py, bench3_ppl.py, bench3_gsm.py, train_gsm_pred.py, run_gsm_all.py, tables_.py, docs_.py (kvq.py copied, not edited in)
- data/RESULTS--PPL.json, GSM-TEST-C192-p1..p4.json, GSM-PRED-C192.pkl, GSM-PRED-VAL-C192.json, GSM-TRAIN-GENS.json
- sealed/OPTIONAL-IMPLEMENTATIONS-.md
- Environment reused:

## Honesty
All numbers are measured in this run, or reused from where they reproduced exactly and are labelled as such. Nothing was invented. Nothing was filed, sent or paid. The full run was not started.
