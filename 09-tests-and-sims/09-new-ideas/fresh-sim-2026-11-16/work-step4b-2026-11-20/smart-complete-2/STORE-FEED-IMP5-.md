# Store-feed limiter (IMP5) — honest findings after physics hooks (/)

Written | America/Los_Angeles. Model only — not proof. No invented numbers. Nothing filed. Inventorship 100% the project.

## Question
Does the worst-case store-feed limiter ever clear 2.8 TB/s (public Micron HBM4 peak, one direction) once the new first-order hooks are on — including the STORES as a loop-funding buffer (HSTORE1)?

## Grids (do not mix)
- **Default / full grid** (`best_over` over all rates, λ, geoms, dies): baseline ach **0.403 / 1.712 / 4.997** TB/s (worst / mid / best). This is the headline grid used for the engine baseline and the headlines.
- **SMALL grid** (the 72-point search used for unique-exhaustive and minsets): baseline ach **0.363 / 1.624 / 4.997**. Mid/worst SMALL is slightly lower because SMALL does not include the default-grid winning geoms (`edge x1` at 100–128 Gbaud / 4 λ / smaller dies).

## Finding (honest)
**Worst case still does not clear 2.8 TB/s, and the store-feed itself is still short of 2.8 even when the link-power limiter is ignored.**

On the SMALL grid, a full stack of the + public + sealed knobs reaches worst **ach = 0.784** TB/s, still **link-power** limited, with **feed = 1.736** and **feed_raw = 2.768**. Dropping the sometimes-costly HDF1 grating IL raises worst ach only to **0.837**, feed unchanged at **1.447–1.736**. The previous (pre-hook) reference point still holds in spirit: H3+P12+P13 worst feed = **1.875** (gap 0.925 to 2.8); adding HD1A+HD1J actually **lowers** feed to **1.736** because the extra access-path energy (`e_st` overhead on HD1J) tightens the energy-side feed cap. Stores (HSTORE1/HPWR1/HD1F/HD1G) do **not** raise worst sustained feed or ach — they are a shared energy-balance for burst/timing only, and a store can only give back what was put in minus losses. They are not a new energy source and they do not lift the heat-gated sustained cap.

To clear worst 2.8 from a baseline feed of 0.599 TB/s still requires on the order of **×4.7 raw feed** and a similar energy-side lift (the earlier ×4.674 raw / ×2.987 energy figures remain the right scale). The new hooks do not provide that in worst case.

Mid: H3+H7+P13+P8 still clears 2.8 on SMALL (ach **2.890**, feed **4.014**, still link-power limited). Mid does **not** reach 5.6 on the all-knobs SMALL point (all the+PUB+SEAL ach **3.662**; all numeric physics+PUB+SEAL ach **3.931**, then store-feed limited). Best already clears 2.8 at baseline (feed-limited at **4.997**); with H3+P12+P13, feed rises to **19.988** and ach **8.055** (link-power); all numeric+PUB+SEAL best ach **19.841** (store-feed). The unique-exhaustive already reported best_ach **20.993** on SMALL (a modest lift vs  **20.833**), model only — not proof the owner beats announced competitor peaks.

## Honesty
These are model values from `s4b_bwlevers.ev` + `s4b_his_physics.py` hooks. Worst/mid/best. Not a lab measurement. Not a filing.

## HS2 / P1 numeric follow-up (after the SMART-COMPLETE engine finished)

Written | America/Los_Angeles. The equivalence audit reported 10 mismatches in 3,785 checks. Causes: HS2 (honesty gate that blocks S2) and P1 (context-dependent; can lower mid ach, reproduced 2.284 → 1.870 with S2+S4). A follow-up of 60 random numeric backgrounds × 3 cases found:

- HS2: raised ach **0**, lowered 33, same 147
- P1: raised ach **0**, lowered 21, same 159

Conclusion: the numeric projection is optimistic versus the full combo. It does not invent a higher worst/mid/best headline. Unique-class coverage counts can over-count combos that also include HS2 or P1. Minsets, which omit those two keys, remain the right "can this numeric set clear" search. No solving card. Worst still does not clear 2.8; mid still does not reach 5.6; stores still do not raise sustained worst feed.
