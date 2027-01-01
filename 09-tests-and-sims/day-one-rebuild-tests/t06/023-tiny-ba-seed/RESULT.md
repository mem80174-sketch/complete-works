# 023 Tiny BA seed

Purpose tested: lower hot-spot temperature and feed a heat-to-electric converter more evenly.
Load: one 100 W hot spot of 100 mm2, coolant at 300 K.
Baseline: copper or diamond spreader of the same shape, with a commercial thermoelectric module where a converter is used.
Model: axisymmetric finite-volume conduction. Code: seed_model.py, test_seed.py, test_seed_extra.py. Outputs: results.json, results_extra.json, validation.json.

## Validation
One-dimensional slab: exact. Spreading resistance of a disc source on a thick block: within 0.02 percent of the analytic average at fine grid. Heat balance error below 1e-9 W. Boron arsenide conductivity 900 to 1,300 W/mK is published for small crystals; 1,100 used as mid.

## Results at 100 W
Seed straight to a cold plate held at coolant temperature, 1 mm thick:

| Spreader radius | Copper | Boron arsenide mid | Diamond |
|---|---|---|---|
| 6 mm | 0.0495 K/W, 31.8 C | 0.0330 K/W, 30.2 C | 0.0291 K/W, 29.8 C |
| 20 mm | 0.0490 K/W, 31.8 C | 0.0310 K/W, 29.9 C | 0.0255 K/W, 29.4 C |

With a copper cold plate and liquid cooling at 20,000 W/m2K, at 15 mm radius: copper 0.196 K/W, boron arsenide 0.151, diamond 0.133. At 100 W that is about 20 C, 15 C and 13 C rise. With an air sink at 500 W/m2K and 30 mm radius: copper 0.896, boron arsenide 0.826.

Seed with thermoelectric converter underneath, same spreader radius:

| Radius | Peak, copper | Peak, boron arsenide | Power, all materials |
|---|---|---|---|
| 10 mm | 999 C | 988 C | 19.0 W |
| 20 mm | 307 C | 281 C | 9.25 W |
| 30 mm | 189 C | 154 C | 4.98 W |

At the same radius the converter power is the same for copper, boron arsenide and diamond, because all the heat crosses the same converter area. The seed lowers and evens the peak temperature. If the peak is limited, the better spreader can use a smaller converter area, which runs hotter and makes more power:

| Peak limit | Copper | Boron arsenide | Diamond |
|---|---|---|---|
| 125 C | not reached within 80 mm radius (126 C at 80 mm), 0.82 W | 3.71 W at 35.7 mm | 4.11 W at 33.6 mm |
| 200 C | 5.50 W at 28.3 mm | 6.76 W at 24.8 mm | 7.00 W at 24.3 mm |

## Per version
- Seed with converter: mixed. It beats copper on peak temperature. On converter power it matches copper at the same size, and beats copper when the peak temperature is limited, for example 6.76 W against 5.50 W at a 200 C limit. Diamond is slightly better than boron arsenide. Output is a few watts from 100 W, not a large power source.
- Seed feeding a sink directly: beats copper on temperature. On a strong cold plate the gain is about 2 C at 100 W; with a liquid-cooled cold plate about 4.6 C at 15 mm radius. Diamond is better still.
- Vaulted draft with tree-vein feed: mixed. A branching feed has 0.72, 0.53, 0.39 and 0.29 of the laminar flow resistance of equal-volume parallel straight channels for 2, 4, 8 and 16 outlets. That lowers pumping, but the length rule is assumed and manifolds of parallel channels were not optimized.
- Optional micro-pillar layer: depends on an unmeasured property. A 0.1 mm layer raises resistance from 0.031 to 0.060 K/W for boron arsenide if its conductivity is 20 W/mK, and to 0.21 at 1 W/mK. It must conduct well to avoid losing the spreading gain.
- Combined latest design: same as seed with converter plus the optional layer.

## Break-even
Boron arsenide beats copper whenever its conductivity is above 400 W/mK, which published crystals meet. It matches diamond only if its conductivity reaches about 1,800 W/mK. Converter power above copper needs a peak temperature limit and enough crystal size. Grown boron arsenide crystals are millimetre-sized, so discs of 25 to 57 mm radius need a bench check of available size.

## Limits
Cold-side temperature fixed or given by a uniform coefficient. Thermoelectric figure of merit 1.0, swept 0.5 to 1.5, which changes power but not the ranking at equal size. No contact ageing, cost of crystals, or thermionic converter. Private growing methods were not used.
