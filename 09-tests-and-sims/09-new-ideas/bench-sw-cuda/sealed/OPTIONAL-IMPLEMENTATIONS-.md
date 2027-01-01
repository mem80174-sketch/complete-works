# SEALED: optional implementations used in the rerun. NOT the. Numbered choices to pick or reject.

Private. Not filed. project-tooling is not an inventor. The words set only the goal: ("...") and ("Rerun"). Everything below is the optional choice for how to make the test run. It becomes the only if selection open it in the words.

## Learned-recall predictor (the "right target" retrain)
- OPT-R-1: Same inputs as "marks + history", with one change: position is scaled by the current step instead of the 1,024-token window. Inputs: cumulative attention before the step, marks (times the token was in the top-C while resident), steps since last mark, age, steps since eviction, relative position, 4 token-type flags (newline, punctuation, digit, capital), and the evicted key's attention at the last step, the step before, the max over the last 5 steps and the mean over the last 17.
- OPT-R-2: Targets (all trained with gradient boosting, 150 iterations, random_state 0):
  - v0 top-set (the  target, retrained on the new inputs): will this token enter the step's top-C attention.
  - A mass: regress the attention mass the token receives at the step (recovered attention mass, the literal target).
  - B share: regress that mass as a share of all evicted mass at the step.
  - C top-R: classify whether the token is among the 32 evicted tokens with the most mass (the exact selection the buffer makes).
  - D marks-only: A's target, using only the first 10 inputs (no computation on evicted keys).
- OPT-R-3: Training rows per step: the 64 evicted tokens with the most mass plus 100 random others, with the random ones weighted up so totals stay unbiased. Every 2nd step (wikitext) or every step (GSM8K).
- OPT-R-4: Selection = the 32 evicted tokens with the highest predicted score, chosen 1 step ahead (wake-ahead d = 1), or 4 steps ahead on wikitext.
- OPT-R-5: Wikitext predictor trained on 6 train windows (seed 0), tested on 8 evenly spaced test windows (same as). GSM8K predictor trained on 40 teacher-forced greedy generations of the model itself on GSM8K TRAIN questions (8 more held out for offline validation); never the test questions.

## GSM8K online decoding
- OPT-R-6: Eviction is simulated with masks over a full cache (same compute as no eviction), shared across layers and heads, H2O-style: 4 sink + 32 recent + heavy hitters by cumulative masked attention, one-shot eviction after the prompt, then one token evicted per step. Prompt attention is full.
- OPT-R-7: Budget C = 192 resident tokens (+32 recall slots), picked from a 16-question pilot on TRAIN questions: eviction-only accuracy was 6% / 6% / 12.5% / 31% / 44% / 56% at C = 96 / 128 / 192 / 224 / 256 / 320, against about 52% with the full cache on train.
- OPT-R-8: The public query-aware method uses the previous step's exact attention over evicted keys (InfiniGen/Quest-like, with no approximation cost counted). Static uses cumulative attention.
- OPT-R-9: KV3 combo = KIVI-style 3-bit K and V (settings) applied to the cache with the same eviction.
