# SEALED: optional implementations used in the software bench. NOT the. Numbered choices to pick or reject.

Private. Not filed. project-tooling is not an inventor. These are the exact choices made so the tests could run. The words set the goal only. They become the only if selection open them in the words.

The words used:
-: "packing more number into a single space...."
-: "..."

## Catch-net (Test 1), exact implementation
- OPT-B-1: Baseline format (KIVI-style, PUBLIC): asymmetric uniform quantization. K is per-channel, with min/max taken over a group of 32 tokens. V is per-token, with min/max taken over groups of 32 channels. Scale and zero are stored in FP16. The newest (T mod 32) tokens stay in FP16 (residual).
- OPT-B-2: Catch-net selection: inside each block (32 tokens × 64 channels, per batch row and KV head), each value gets a z-score against its own quantization group (K: its channel over the 32 tokens; V: its 32-channel token group). The top fraction (1%, 2% or 4%) by |z| is "caught".
- OPT-B-3: Caught values are stored exactly in FP16 and are excluded when the group's min/max is computed, so the range for the rest shrinks.
- OPT-B-4: Bit accounting: payload bits, plus 1 bit per value for the FP16 scale+zero per 32 values, plus caught fraction × (16-bit value + 16-bit index). The paper model used a 32-bit index (about 0.48 bit at 1%); here 1% costs 0.32 bit.
- OPT-B-5: Applied to K and V equally. Padding is excluded from all statistics.

## Learned recall (Test 2), exact implementation
- OPT-B-6: Eviction baseline (H2O-style, PUBLIC): 4 sink tokens + 32 recent tokens + heavy hitters by cumulative attention, permanent eviction, total budget C = 128 or 256 of 1024. Eviction is per token, shared across all layers and heads (a simplification). The scores come from the full model's attention.
- OPT-B-7: "Needed" = an evicted token that is inside the full model's top-C attention set (head- and layer-averaged) at that step.
- OPT-B-8: Recall buffer of R = 32 slots, chosen d = 1 or d = 4 steps before it is used (wake-ahead).
- OPT-B-9: The learned recall = a gradient-boosted classifier (sklearn HistGradientBoosting, 200 iterations, seed 0) trained on wikitext-2 train windows (6 windows of 1,024 tokens, seed 0), tested on 8 held-out test windows.
  - "marks-only" features: cumulative score, marks (number of times the token was in the top-C while active), steps since last marked, age, steps since eviction, position, and 4 token-type flags (newline, punctuation, digit, capital).
  - "marks + history" adds the attention on evicted keys from steps d, d+1, the max over the last 5 steps and the mean over the last 17.
- OPT-B-10: Public comparison recall: static (top cumulative score), and query-aware lag-d (exact attention d steps earlier, InfiniGen/Quest-like).
