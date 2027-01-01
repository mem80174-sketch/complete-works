# SEALED — OPTIONAL IMPLEMENTATIONS (optional suggestions,  full run)

PRIVATE. optional-engineering options only. Not the inventions unless the owner accepts one by number. Nothing here is adopted, filed, sent or used in a headline. Tue Dec 1 2026 (PT).

1. Q57 hybrid split: query-aware keeps R−m recall slots and learned recall fills m slots from query-aware's misses; m tested at 8/16/24 of 32, plus a rank-fusion (RRF, k=20) variant. These exact split values and the RRF constant are the optional choices.
2. Q57 gap model: gradient-boosted regressor on attention mass of evicted tokens outside query-aware's top-32 (GAP_mass) and a classifier on top-16 membership among those (GAP_top16); same 14 features as. optional choice of targets.
3. Next bench step (free, CPU): retrain the GSM8K predictors on more TRAIN generations (40 → 200+) before judging the hybrid; the offline gains were tiny and may be data-limited.
4. Next bench step (paid, needs the OK): 7B-class model and 16k–32k-token contexts on a rented GPU, where recall errors cost more; budget not approved.
5. #378 path B on an add-in card (PCIe/CXL AIC, 75 W slot plus auxiliary power) instead of EDSFF: the only stick-like form whose power class is within ~2× of the smallest modeled parts.
6. #378 path A: put the bridge/PHY plus a small on-stick buffer from the store; keep DDR5 protocol to the host. Needs a 20–70× power cut (derived) — likely a C-tier capacity part only.
7. #379 chip/rack heat: thermoelectric skin only on large, steady, hot outlets (top of a top-vented full stack), not on small devices, where the fixed overhead wins.
8. #379 engine/exhaust heat: compare thermoelectric vs a small organic Rankine loop at the same outlet; Rankine is usually better above a few kW (public), TE simpler below.
9. re-score: give each family a per-item energy-per-work figure (needs_sim) so "under the best" items can be re-ranked with the closable-gap rule exactly, instead of the class-level rule used this run.
10. Tag-dictionary fix for the 52 zero-tag catalog ids (carried from  option): would change combine ranks, so left for the pick.
