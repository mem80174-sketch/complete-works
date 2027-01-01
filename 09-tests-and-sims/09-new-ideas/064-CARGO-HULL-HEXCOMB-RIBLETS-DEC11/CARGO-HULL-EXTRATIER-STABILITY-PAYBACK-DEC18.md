# Cargo hull: extra-tier stability, air-draft ceiling, and build-cost payback (Dec 18, 2026)

Answers the Dec 18 question ("?") and (".").

Paper model only. Nothing was built, tank-tested, filed, signed, sent, posted or paid. No filed USPTO original, receipt, or private lawyer claims file was changed. Inputs come from the Dec 18 cost and re-optimization run (cost-reopt-dec18/results_cost_reopt_dec18.json).

Tags: [PUBLISHED] outside source or standard, [DERIVED] closed form, [MODELED] this model, [ASSUMED] input picked here.

Script: CARGO-HULL-EXTRATIER-STABILITY-PAYBACK-DEC18.py (deterministic, re-run gives identical results_extratier_dec18.json).

## 1. Short answer

**Stability, not bridge or crane height, sets the extra-tier ceiling on every hull in this model.** At the light-draft worst case, every hull with up to +3 extra deck tiers stays under the Panama Canal limit (57.91 m), the Bayonne Bridge (65.5 m), the Suez Canal (68 m), and the assumed port-crane reach.

| Ship | Hull | Fully loaded extra deck tiers allowed (GM >= 0.5 m and wind heel within limit) | Total tiers at that point (hold + deck) | Max extra tiers usable with active ballast / deck-weight control | Best usable containers, TEU | Governing air-draft limit |
|---|---|---|---|---|---|---|
| 100 m coastal feeder | Stretched (smallest stretch) (101 m) | +0 | 5 (2 + 3) | +3 | 583.8 | Port crane |
| 100 m coastal feeder | Enlarged (best fuel per TEU-nm) (135 m) | +1 | 8 (4 + 4) | +3 | 1,551.7 | Port crane |
| 200 m Panamax-class cargo ship | Stretched (smallest stretch) (204 m) | +1 | 13 (6 + 7) | +2 | 3,995.2 | Panama Canal (Bridge of the Americas) |
| 200 m Panamax-class cargo ship | Enlarged (best fuel per TEU-nm) (266 m) | +0 | 13 (7 + 6) | +1 | 5,016.5 | Panama Canal (Bridge of the Americas) |
| 300 m ocean container ship | Stretched (smallest stretch) (303 m) | +1 | 19 (9 + 10) | +3 | 11,389.7 | Panama Canal (Bridge of the Americas) |
| 300 m ocean container ship | Enlarged (best fuel per TEU-nm) (366 m) | +3 | 22 (10 + 12) | +3 | 17,616.8 | Panama Canal (Bridge of the Americas) |

Reading the table: the stretched feeder (101 m) cannot carry any fully loaded extra deck tier; its narrow 16 m beam leaves too little stability. The enlarged 266 m Panamax already carries its extra tier from the Dec 18 re-optimization, and one more tier is only usable if the top deck boxes are kept light or partly swapped for low ballast. The enlarged 366 m ship can take all +3 extra deck tiers fully loaded in this model.

## 2. Method and inputs

- Hydrostatics [DERIVED/PUBLISHED approximations]: waterplane coefficient Cw = (1 + 2 Cb) / 3 [ASSUMED approximation]; KB = T (5/6 - Cb / (3 Cw)) (Morrish); BM = Cw B^2 / (12 Cb T); KM = KB + BM.
- Loading [ASSUMED]: lightship KG = 0.70 D (feeder), 0.66 D (Panamax), 0.64 D (300 m); fuel and stores 10% of deadweight at 0.45 D; hold cargo 14 t/TEU, deck cargo 10 t/TEU average; hold filled first; remaining displacement carried as low ballast (KG about 1 m); +0.10 m free-surface allowance.
- Tier counts [ASSUMED typical]: feeder 2 hold + 3 deck, Panamax 6 + 6, 300 m 9 + 9 at baseline depth; hold tiers grow when hull depth grows. Per-tier TEU is scaled so the +0 tier count reproduces the Dec 18 TEU of each hull.
- Criteria: IMO IS Code 2008 intact GM >= 0.15 m [PUBLISHED]; container-ship operating target GM 0.5 to 1.5 m [ASSUMED typical]; steady wind heel from 504 Pa wind pressure [PUBLISHED] limited to 16 deg or 80% of the deck-edge immersion angle, whichever is less [PUBLISHED weather-criterion limits].
- Air draft [DERIVED] = (D - draft) + max(deck tiers x 2.591 m + 0.6 m hatch, 8 m fixed deckhouse). Light-draft worst case uses 60% of design draft [ASSUMED].
- Air-draft limits [PUBLISHED]: Panama Canal (Bridge of the Americas) 57.91 m, one limit for both lock sets; Bayonne Bridge 215 ft = 65.5 m; Suez Canal 68 m (SCA Rules of Navigation Art. 52). Port crane reach above water: feeder 38 m, Panamax 45 m, large ship-to-shore crane 52 m [ASSUMED typical].
- Active control: where a fully loaded extra tier fails, the model swaps high deck cargo weight for low ballast at fixed displacement until GM and wind heel pass, and counts the containers given up.

## 3.1 100 m coastal feeder

### Stretched (smallest stretch): L 101 m, B 16.00 m, T 6.50 m, D 8.50 m, Cb 0.72, displacement 7,752 t, lightship 1,162 t

| Extra deck tiers | Hold + deck tiers | KB, m | BM, m | KM, m | KG, m | GM, m | GM check | Steady wind heel, deg | Deck-edge angle, deg | Ballast aboard, t | Ballast capacity, t | Air draft design / light draft, m | TEU fully loaded | Swap deck cargo to ballast, t (TEU) | TEU usable | Usable? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0 | 2 + 3 | 3.50 | 3.71 | 7.21 | 6.63 | 0.58 | in 0.5-1.5 m band | 5.6 | 14.0 | 894 | 2,326 | 10.4 / 13.0 | 500.2 | 0 (0.0) | 500.2 | yes |
| +1 | 2 + 4 | 3.50 | 3.71 | 7.21 | 8.45 | -1.24 | fails 0.15 m | n/a (GM <= 0) | 14.0 | 44 | 2,326 | 13.0 / 15.6 | 600.3 | 1,024 (102.4) | no | no |
| +2 | 2 + 5 | 3.50 | 3.71 | 7.21 | 9.67 | -2.47 | fails 0.15 m | n/a (GM <= 0) | 14.0 | 0 | 2,326 | 15.6 / 18.2 | 700.3 | 1,624 (162.4) | 537.9 | yes |
| +3 | 2 + 6 | 3.50 | 3.71 | 7.21 | 10.88 | -3.67 | fails 0.15 m | n/a (GM <= 0) | 14.0 | 0 | 2,326 | 18.1 / 20.7 | 800.3 | 2,166 (216.6) | 583.8 | yes |

Air-draft clearance at the light-draft worst case, highest extra tier modeled (+3): 20.7 m vs Panama 57.91 m, Bayonne 65.5 m, Suez 68 m, port crane 38 m: passes all.

### Enlarged (best fuel per TEU-nm): L 135 m, B 23.00 m, T 8.00 m, D 12.60 m, Cb 0.70, displacement 17,823 t, lightship 2,256 t

| Extra deck tiers | Hold + deck tiers | KB, m | BM, m | KM, m | KG, m | GM, m | GM check | Steady wind heel, deg | Deck-edge angle, deg | Ballast aboard, t | Ballast capacity, t | Air draft design / light draft, m | TEU fully loaded | Swap deck cargo to ballast, t (TEU) | TEU usable | Usable? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0 | 4 + 3 | 4.33 | 6.30 | 10.63 | 8.34 | 2.29 | above 1.5 m (stiff roll) | 1.3 | 21.8 | 1,250 | 5,347 | 13.0 / 16.2 | 1,204.2 | 0 (0.0) | 1,204.2 | yes |
| +1 | 4 + 4 | 4.33 | 6.30 | 10.63 | 9.89 | 0.75 | in 0.5-1.5 m band | 5.3 | 21.8 | 0 | 5,347 | 15.6 / 18.8 | 1,376.2 | 0 (0.0) | 1,376.2 | yes |
| +2 | 4 + 5 | 4.33 | 6.30 | 10.63 | 10.93 | -0.30 | fails 0.15 m | n/a (GM <= 0) | 21.8 | 0 | 5,347 | 18.2 / 21.4 | 1,548.2 | 767 (76.7) | 1,471.5 | yes |
| +3 | 4 + 6 | 4.33 | 6.30 | 10.63 | 12.01 | -1.38 | fails 0.15 m | n/a (GM <= 0) | 21.8 | 0 | 5,347 | 20.7 / 23.9 | 1,720.3 | 1,686 (168.6) | 1,551.7 | yes |

Air-draft clearance at the light-draft worst case, highest extra tier modeled (+3): 23.9 m vs Panama 57.91 m, Bayonne 65.5 m, Suez 68 m, port crane 38 m: passes all.

## 3.2 200 m Panamax-class cargo ship

### Stretched (smallest stretch): L 204 m, B 32.20 m, T 12.00 m, D 17.00 m, Cb 0.74, displacement 59,789 t, lightship 8,160 t

| Extra deck tiers | Hold + deck tiers | KB, m | BM, m | KM, m | KG, m | GM, m | GM check | Steady wind heel, deg | Deck-edge angle, deg | Ballast aboard, t | Ballast capacity, t | Air draft design / light draft, m | TEU fully loaded | Swap deck cargo to ballast, t (TEU) | TEU usable | Usable? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0 | 6 + 6 | 6.42 | 8.04 | 14.46 | 11.63 | 2.83 | above 1.5 m (stiff roll) | 1.2 | 17.3 | 9,667 | 17,937 | 21.1 / 25.9 | 3,504.7 | 0 (0.0) | 3,504.7 | yes |
| +1 | 6 + 7 | 6.42 | 8.04 | 14.46 | 12.95 | 1.51 | above 1.5 m (stiff roll) | 2.7 | 17.3 | 7,185 | 17,937 | 23.7 / 28.5 | 3,796.7 | 0 (0.0) | 3,796.7 | yes |
| +2 | 6 + 8 | 6.42 | 8.04 | 14.46 | 14.38 | 0.08 | fails 0.15 m | 90.0 | 17.3 | 4,702 | 17,937 | 26.3 / 31.1 | 4,088.8 | 936 (93.6) | 3,995.2 | yes |
| +3 | 6 + 9 | 6.42 | 8.04 | 14.46 | 15.92 | -1.45 | fails 0.15 m | n/a (GM <= 0) | 17.3 | 2,220 | 17,937 | 28.9 / 33.7 | 4,380.9 | 4,174 (417.4) | 3,963.5 | yes |

Air-draft clearance at the light-draft worst case, highest extra tier modeled (+3): 33.7 m vs Panama 57.91 m, Bayonne 65.5 m, Suez 68 m, port crane 45 m: passes all.

### Enlarged (best fuel per TEU-nm): L 266 m, B 32.31 m, T 12.04 m, D 19.64 m, Cb 0.74, displacement 78,488 t, lightship 11,235 t

| Extra deck tiers | Hold + deck tiers | KB, m | BM, m | KM, m | KG, m | GM, m | GM check | Steady wind heel, deg | Deck-edge angle, deg | Ballast aboard, t | Ballast capacity, t | Air draft design / light draft, m | TEU fully loaded | Swap deck cargo to ballast, t (TEU) | TEU usable | Usable? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0 | 7 + 6 | 6.44 | 8.07 | 14.51 | 13.25 | 1.27 | in 0.5-1.5 m band | 3.2 | 25.2 | 9,224 | 23,546 | 23.7 / 28.6 | 4,815.5 | 0 (0.0) | 4,815.5 | yes |
| +1 | 7 + 7 | 6.44 | 8.07 | 14.51 | 14.62 | -0.10 | fails 0.15 m | n/a (GM <= 0) | 25.2 | 6,075 | 23,546 | 26.3 / 31.2 | 5,185.9 | 1,694 (169.4) | 5,016.5 | yes |
| +2 | 7 + 8 | 6.44 | 8.07 | 14.51 | 16.09 | -1.58 | fails 0.15 m | n/a (GM <= 0) | 25.2 | 2,927 | 23,546 | 28.9 / 33.7 | 5,556.4 | 5,570 (557.0) | 4,999.4 | yes |
| +3 | 7 + 9 | 6.44 | 8.07 | 14.51 | 17.63 | -3.11 | fails 0.15 m | n/a (GM <= 0) | 25.2 | 0 | 23,546 | 31.5 / 36.3 | 5,926.8 | 9,267 (926.7) | 5,000.1 | yes |

Air-draft clearance at the light-draft worst case, highest extra tier modeled (+3): 36.3 m vs Panama 57.91 m, Bayonne 65.5 m, Suez 68 m, port crane 45 m: passes all.

## 3.3 300 m ocean container ship

### Stretched (smallest stretch): L 303 m, B 43.00 m, T 14.50 m, D 24.50 m, Cb 0.67, displacement 129,741 t, lightship 18,180 t

| Extra deck tiers | Hold + deck tiers | KB, m | BM, m | KM, m | KG, m | GM, m | GM check | Steady wind heel, deg | Deck-edge angle, deg | Ballast aboard, t | Ballast capacity, t | Air draft design / light draft, m | TEU fully loaded | Swap deck cargo to ballast, t (TEU) | TEU usable | Usable? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0 | 9 + 9 | 7.93 | 12.37 | 20.30 | 16.91 | 3.39 | above 1.5 m (stiff roll) | 1.6 | 24.9 | 8,487 | 38,922 | 33.9 / 39.7 | 10,100.0 | 0 (0.0) | 10,100.0 | yes |
| +1 | 9 + 10 | 7.93 | 12.37 | 20.30 | 18.46 | 1.84 | above 1.5 m (stiff roll) | 3.4 | 24.9 | 3,718 | 38,922 | 36.5 / 42.3 | 10,661.1 | 0 (0.0) | 10,661.1 | yes |
| +2 | 9 + 11 | 7.93 | 12.37 | 20.30 | 19.97 | 0.34 | below 0.5 m target | 21.2 | 24.9 | 0 | 38,922 | 39.1 / 44.9 | 11,222.2 | 557 (55.7) | 11,166.5 | yes |
| +3 | 9 + 12 | 7.93 | 12.37 | 20.30 | 20.99 | -0.69 | fails 0.15 m | n/a (GM <= 0) | 24.9 | 0 | 38,922 | 41.7 / 47.5 | 11,783.3 | 3,937 (393.7) | 11,389.7 | yes |

Air-draft clearance at the light-draft worst case, highest extra tier modeled (+3): 47.5 m vs Panama 57.91 m, Bayonne 65.5 m, Suez 68 m, port crane 52 m: passes all.

### Enlarged (best fuel per TEU-nm): L 366 m, B 49.00 m, T 15.20 m, D 27.80 m, Cb 0.67, displacement 187,206 t, lightship 24,986 t

| Extra deck tiers | Hold + deck tiers | KB, m | BM, m | KM, m | KG, m | GM, m | GM check | Steady wind heel, deg | Deck-edge angle, deg | Ballast aboard, t | Ballast capacity, t | Air draft design / light draft, m | TEU fully loaded | Swap deck cargo to ballast, t (TEU) | TEU usable | Usable? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +0 | 10 + 9 | 8.31 | 15.32 | 23.64 | 17.89 | 5.75 | above 1.5 m (stiff roll) | 0.9 | 27.2 | 9,683 | 56,162 | 36.5 / 42.6 | 15,214.5 | 0 (0.0) | 15,214.5 | yes |
| +1 | 10 + 10 | 8.31 | 15.32 | 23.64 | 19.51 | 4.13 | above 1.5 m (stiff roll) | 1.4 | 27.2 | 2,877 | 56,162 | 39.1 / 45.2 | 16,015.3 | 0 (0.0) | 16,015.3 | yes |
| +2 | 10 + 11 | 8.31 | 15.32 | 23.64 | 20.82 | 2.82 | above 1.5 m (stiff roll) | 2.3 | 27.2 | 0 | 56,162 | 41.7 / 47.8 | 16,816.0 | 0 (0.0) | 16,816.0 | yes |
| +3 | 10 + 12 | 8.31 | 15.32 | 23.64 | 21.86 | 1.78 | above 1.5 m (stiff roll) | 4.1 | 27.2 | 0 | 56,162 | 44.3 / 50.4 | 17,616.8 | 0 (0.0) | 17,616.8 | yes |

Air-draft clearance at the light-draft worst case, highest extra tier modeled (+3): 50.4 m vs Panama 57.91 m, Bayonne 65.5 m, Suez 68 m, port crane 52 m: passes all.

## 4. Build cost, payback and 20-year NPV

Incremental shipyard cost over the baseline conventional ship [ASSUMED unit costs]:

- Stretched hulls: extra lightship steel at USD 3,000 / 4,000 / 5,500 per tonne installed (low / normal / high).
- Enlarged hulls: newbuild price scaled by (displacement ratio) ^ 0.45 / 0.55 / 0.65. Reference newbuild prices: feeder USD 22 million [ASSUMED, scaled down from a 2,500 TEU feeder order at USD 43.1-47.5 million per ship disclosed Dec 17, 2026]; Panamax USD 63.3 million (Dec 14, 2026 assessment); 300 m class USD 120 million [ASSUMED interpolation between about USD 115 million for 8,700 TEU and USD 150 million for 13,000 TEU].
- Hexcomb decks, hatch covers and bulkheads: premium USD 150 / 250 / 400 per m2 over 30% of the wetted-surface-equivalent area; none credited on the 300 m class, where the Dec 11 sweep found no equal-stiffness hexcomb panel.
- Riblet film: USD 25 / 40 / 60 per m2 of wetted surface.
- Wave/fouling sensor set, retractable waterline collar, and stability/ballast/air-draft controller: feeder USD 0.25 / 0.40 / 0.65 million; Panamax USD 0.50 / 0.80 / 1.30 million; 300 m USD 0.80 / 1.20 / 2.00 million.
- Lashing bridges for each extra deck tier: USD 0.15 / 0.40 / 0.80 million per tier.

Annual benefit = Dec 18 fuel-cost change vs baseline + gross freight contribution of added containers (85% load, laden voyages per year as Dec 11) + freight from usable extra-tier containers. Worst = lowest of the 9 fuel/freight combinations with high capex; best = highest combination with low capex. NPV at 8% over 20 years [ASSUMED]. Revenue is gross freight contribution, not profit after port, cargo-handling, crew or canal costs.

### 100 m coastal feeder, Stretched (smallest stretch)

| Cost item | Low | Normal | High |
|---|---|---|---|
| Extra hull steel / enlargement | $34,500 | $46,000 | $63,250 |
| Hexcomb decks, hatches, bulkheads | $102,581 | $170,968 | $273,548 |
| Riblet film | $56,989 | $91,183 | $136,774 |
| Sensors, collar, stability controller | $250,000 | $400,000 | $650,000 |
| **Total (+0 extra tiers)** | **$444,070** | **$708,151** | **$1,123,573** |

| Extra deck tiers | Usable container gain vs +0, TEU | Annual benefit worst / normal / best | Capex worst / normal / best | Simple payback, years, worst / normal / best | 20-yr NPV worst / normal / best |
|---|---|---|---|---|---|
| +0 | 0.0 | $194,931 / $245,920 / $313,281 | $1,123,573 / $708,151 / $444,070 | 5.76 / 2.88 / 1.42 | $790,288 / $1,706,327 / $2,631,765 |
| +1 (not usable) | 0.0 | $194,931 / $245,920 / $313,281 | $1,273,573 / $858,151 / $594,070 | 6.53 / 3.49 / 1.90 | $640,288 / $1,556,327 / $2,481,765 |
| +2 | 37.7 | $835,495 / $1,527,048 / $2,555,255 | $1,423,573 / $1,008,151 / $744,070 | 1.70 / 0.66 / 0.29 | $6,779,442 / $13,984,635 / $24,343,804 |
| +3 | 83.6 | $1,615,576 / $3,087,210 / $5,285,539 | $1,573,573 / $1,158,151 / $894,070 | 0.97 / 0.38 / 0.17 | $14,288,392 / $29,152,536 / $51,000,131 |

### 100 m coastal feeder, Enlarged (best fuel per TEU-nm)

| Cost item | Low | Normal | High |
|---|---|---|---|
| Extra hull steel / enlargement | $10,551,866 | $13,513,029 | $16,743,562 |
| Hexcomb decks, hatches, bulkheads | $180,428 | $300,712 | $481,140 |
| Riblet film | $100,237 | $160,380 | $240,570 |
| Sensors, collar, stability controller | $250,000 | $400,000 | $650,000 |
| **Total (+0 extra tiers)** | **$11,082,531** | **$14,374,122** | **$18,115,272** |

| Extra deck tiers | Usable container gain vs +0, TEU | Annual benefit worst / normal / best | Capex worst / normal / best | Simple payback, years, worst / normal / best | 20-yr NPV worst / normal / best |
|---|---|---|---|---|---|
| +0 | 0.0 | $8,118,433 / $23,530,712 / $48,778,534 | $18,115,272 / $14,374,122 / $11,082,531 | 2.23 / 0.61 / 0.23 | $61,592,702 / $216,653,879 / $467,832,310 |
| +1 | 172.0 | $11,042,888 / $29,379,621 / $59,014,124 | $18,265,272 / $14,524,122 / $11,232,531 | 1.65 / 0.49 / 0.19 | $90,155,426 / $273,929,326 / $568,176,841 |
| +2 | 267.3 | $12,662,657 / $32,619,161 / $64,683,319 | $18,415,272 / $14,674,122 / $11,382,531 | 1.45 / 0.45 / 0.18 | $105,908,566 / $305,585,607 / $623,687,832 |
| +3 | 347.5 | $14,025,678 / $35,345,201 / $69,453,889 | $18,565,272 / $14,824,122 / $11,532,531 | 1.32 / 0.42 / 0.17 | $119,140,898 / $332,200,270 / $670,375,993 |

### 200 m Panamax-class cargo ship, Stretched (smallest stretch)

| Cost item | Low | Normal | High |
|---|---|---|---|
| Extra hull steel / enlargement | $480,000 | $640,000 | $880,000 |
| Hexcomb decks, hatches, bulkheads | $406,013 | $676,688 | $1,082,701 |
| Riblet film | $225,563 | $360,900 | $541,351 |
| Sensors, collar, stability controller | $500,000 | $800,000 | $1,300,000 |
| **Total (+0 extra tiers)** | **$1,611,576** | **$2,477,589** | **$3,804,052** |

| Extra deck tiers | Usable container gain vs +0, TEU | Annual benefit worst / normal / best | Capex worst / normal / best | Simple payback, years, worst / normal / best | 20-yr NPV worst / normal / best |
|---|---|---|---|---|---|
| +0 | 0.0 | $1,152,010 / $1,528,776 / $2,043,512 | $3,804,052 / $2,477,589 / $1,611,576 | 3.30 / 1.62 / 0.79 | $7,506,547 / $12,532,159 / $18,451,923 |
| +1 | 292.1 | $11,081,969 / $16,423,716 / $24,882,420 | $4,204,052 / $2,877,589 / $2,011,576 | 0.38 / 0.18 / 0.08 | $104,600,358 / $158,372,874 / $242,287,687 |
| +2 | 490.5 | $17,828,295 / $26,543,204 / $40,398,968 | $4,604,052 / $3,277,589 / $2,411,576 | 0.26 / 0.12 / 0.06 | $170,436,773 / $257,327,497 / $394,231,442 |
| +3 | 458.8 | $16,751,609 / $24,928,176 / $37,922,591 | $5,004,052 / $3,677,589 / $2,811,576 | 0.30 / 0.15 / 0.07 | $159,465,718 / $241,070,914 / $369,518,014 |

### 200 m Panamax-class cargo ship, Enlarged (best fuel per TEU-nm)

| Cost item | Low | Normal | High |
|---|---|---|---|
| Extra hull steel / enlargement | $9,781,667 | $12,152,940 | $14,601,153 |
| Hexcomb decks, hatches, bulkheads | $531,197 | $885,329 | $1,416,527 |
| Riblet film | $295,110 | $472,176 | $708,263 |
| Sensors, collar, stability controller | $500,000 | $800,000 | $1,300,000 |
| **Total (+0 extra tiers)** | **$11,107,974** | **$14,310,444** | **$18,025,943** |

| Extra deck tiers | Usable container gain vs +0, TEU | Annual benefit worst / normal / best | Capex worst / normal / best | Simple payback, years, worst / normal / best | 20-yr NPV worst / normal / best |
|---|---|---|---|---|---|
| +0 | 0.0 | $32,302,816 / $67,997,394 / $122,159,934 | $18,025,943 / $14,310,444 / $11,107,974 | 0.56 / 0.21 / 0.09 | $299,127,863 / $653,297,989 / $1,188,276,265 |
| +1 | 201.0 | $39,137,386 / $78,249,249 / $137,879,446 | $18,425,943 / $14,710,444 / $11,507,974 | 0.47 / 0.19 / 0.08 | $365,830,681 / $753,552,217 / $1,342,212,748 |
| +2 | 183.9 | $38,553,776 / $77,373,834 / $136,537,143 | $18,825,943 / $15,110,444 / $11,907,974 | 0.49 / 0.20 / 0.09 | $359,700,715 / $744,557,267 / $1,328,633,825 |
| +3 | 184.6 | $38,579,837 / $77,412,925 / $136,597,083 | $19,225,943 / $15,510,444 / $12,307,974 | 0.50 / 0.20 / 0.09 | $359,556,583 / $744,541,069 / $1,328,822,322 |

### 300 m ocean container ship, Stretched (smallest stretch)

| Cost item | Low | Normal | High |
|---|---|---|---|
| Extra hull steel / enlargement | $540,000 | $720,000 | $990,000 |
| Hexcomb decks, hatches, bulkheads | $0 | $0 | $0 |
| Riblet film | $404,960 | $647,935 | $971,903 |
| Sensors, collar, stability controller | $800,000 | $1,200,000 | $2,000,000 |
| **Total (+0 extra tiers)** | **$1,744,960** | **$2,567,935** | **$3,961,903** |

| Extra deck tiers | Usable container gain vs +0, TEU | Annual benefit worst / normal / best | Capex worst / normal / best | Simple payback, years, worst / normal / best | 20-yr NPV worst / normal / best |
|---|---|---|---|---|---|
| +0 | 0.0 | $3,677,613 / $7,205,189 / $12,322,011 | $3,961,903 / $2,567,935 / $1,744,960 | 1.08 / 0.36 / 0.14 | $32,145,447 / $68,173,674 / $119,234,366 |
| +1 | 561.1 | $16,867,035 / $33,584,033 / $56,162,745 | $4,761,903 / $3,367,935 / $2,544,960 | 0.28 / 0.10 / 0.05 | $160,841,134 / $326,365,047 / $548,869,148 |
| +2 | 1,066.5 | $28,747,263 / $57,344,489 / $95,651,809 | $5,561,903 / $4,167,935 / $3,344,960 | 0.19 / 0.07 / 0.03 | $276,682,967 / $558,848,713 / $935,778,604 |
| +3 | 1,289.7 | $33,992,274 / $67,834,510 / $113,085,864 | $6,361,903 / $4,967,935 / $4,144,960 | 0.19 / 0.07 / 0.04 | $327,379,253 / $661,041,285 / $1,106,148,728 |

### 300 m ocean container ship, Enlarged (best fuel per TEU-nm)

| Cost item | Low | Normal | High |
|---|---|---|---|
| Extra hull steel / enlargement | $24,114,363 | $30,099,662 | $36,333,540 |
| Hexcomb decks, hatches, bulkheads | $0 | $0 | $0 |
| Riblet film | $536,830 | $858,929 | $1,288,393 |
| Sensors, collar, stability controller | $800,000 | $1,200,000 | $2,000,000 |
| **Total (+0 extra tiers)** | **$25,451,193** | **$32,158,591** | **$39,621,933** |

| Extra deck tiers | Usable container gain vs +0, TEU | Annual benefit worst / normal / best | Capex worst / normal / best | Simple payback, years, worst / normal / best | 20-yr NPV worst / normal / best |
|---|---|---|---|---|---|
| +0 | 0.0 | $84,556,540 / $242,706,107 / $476,271,043 | $39,621,933 / $32,158,591 / $25,451,193 | 0.47 / 0.13 / 0.05 | $790,566,640 / $2,350,765,741 / $4,650,648,116 |
| +1 | 800.8 | $103,379,212 / $280,351,451 / $538,836,315 | $40,421,933 / $32,958,591 / $26,251,193 | 0.39 / 0.12 / 0.05 | $974,570,409 / $2,719,573,280 / $5,264,123,175 |
| +2 | 1,601.5 | $122,201,884 / $317,996,795 / $601,401,586 | $41,221,933 / $33,758,591 / $27,051,193 | 0.34 / 0.11 / 0.04 | $1,158,574,179 / $3,088,380,818 / $5,877,598,233 |
| +3 | 2,402.3 | $141,024,556 / $355,642,139 / $663,966,858 | $42,021,933 / $34,558,591 / $27,851,193 | 0.30 / 0.10 / 0.04 | $1,342,577,948 / $3,457,188,357 / $6,491,073,292 |

## 5. Limits and honest caveats

1. Paper model with approximate hydrostatics and assumed loading, KG and tier counts. A class-approved stability booklet, inclining experiment, and loading computer check are needed before any tier claim.
2. GM above 1.5 m means a stiff, quick roll that is hard on lashings and crew; it is not a safety failure but needs lashing checks.
3. Stack weight (about 192 t per stack), lashing loads, hatch-cover strength, and hull-girder bending with higher stacks are not checked here.
4. Extra-tier revenue assumes the added slots are sold at the same freight and load factor.
5. Enlarged-hull paybacks are dominated by gross freight from many more containers; port, crane, berth and canal limits beyond air draft, and operating costs, are not deducted.

Deterministic script, fixed constants, no randomness.
