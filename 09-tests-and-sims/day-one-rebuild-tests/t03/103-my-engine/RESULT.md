# My engine

## What was tested
the drawn engine: a coolant connection at the top, a chamber under it, and a bundle of shafts that carry coolant and fuel down to the neck, where they converge and expel. The sketch does not say where burning starts, so two readings were tested. In the first the shafts are parallel burning passages that merge into one throat. In the second the shafts are cold feed passages and burning happens in a zone at the neck.

Baseline: a Raptor 3 class full-flow staged-combustion methalox engine, 250 tf at sea level, 1525 kg, 350 s vacuum and 330 s sea level. Both sides use the same combustion model, the same cooling search and the same manufacturing limits. The vehicle measure is the speed of a Super Heavy class booster at burnout, 2039 m/s for the baseline.

Model check: the model gives 330.2 s at sea level against 330 s published and a 1.36 m exit against 1.3 m. Peak throat heat flux is 121 MW/m2, inside the 120 to 170 MW/m2 range reported for high-pressure methalox. Mass and energy balances close.

## Results by version

**Hex-shaft engine, burning shafts.** Loses by a small margin. Two hex shafts is the best count: 349.8 s, 1539 kg, 2037 m/s. Seven shafts give 349.4 s, 1563 kg and 2034 m/s, and take 52 percent more heat into the coolant (100 MW against 65 MW). Nineteen shafts give 348.8 s and 1597 kg. More shafts add hot wall area without adding thrust. Hex is the best of the shapes, slightly ahead of round because hexes pack without gaps. Triangle is worst. Break-even: seven hex shafts match the baseline if the gas-side heat transfer falls about 5 percent.

**Hex-shaft engine, cold feed shafts.** Loses. With a burn zone half the normal length, combustion completeness is 94 percent and Isp falls to 330 s. At three quarters it is 346 s. With a full-length burn zone plus short feed shafts, Isp is 350 s and mass is 1569 kg.

**Compartmented shafts.** Loses. A passive compartment cannot raise the pressure of a steady flow. Active staged compression was modeled as higher chamber pressure with the pump work paid. At 400 bar the baseline reaches 352.0 s and 2046 m/s, and the seven-shaft version with compartments reaches 351.2 s and 2039 m/s. Raising pressure helps both, and the plain chamber stays ahead.

**Flow-boosted shafts.** Loses. Adding 1 percent of the propellant's chemical energy as electricity raises Isp by 1.5 s but needs 91 MW per engine. A high-power lithium titanate store for that weighs about 23 t per engine. Break-even for a 30 s boost is about 1.3 MW/kg, far beyond any battery or capacitor. Using a denser fuel instead, propane gives 8 percent more impulse per volume and 5 s less Isp than methane.

**Tripod split nozzle.** Mixed. Three legs pointing straight down give 348.6 s, 1528 kg and 2030 m/s. Heat per leg drops to 29 MW, but total heat rises to 87 MW. The engine is 34 percent shorter (1.40 m against 2.13 m), which saves about 650 kg of booster skirt. A 5 degree tilt costs another 1.4 s and 10 degrees costs 5.3 s. Splitting only the nozzle and keeping one chamber raises heat by about 6 percent and shortens the engine to 1.30 m.

**Cluster layout.** Loses on a 9 m base. With 3, 4 and 7 engines in the small, mid and large holes there are 68 engines of 121 tf. The holes fill about half the base, so each exit is limited and Isp falls to 340 s. Given the same expansion ratio as the baseline, which needs a base about 11 m across, the 68-engine cluster reaches 348.8 s and 2024 m/s, against 2027 m/s for 68 evenly placed plain engines and 2038 m/s for 33 baseline engines. About 20 percent of the engines need to gimbal at 15 degrees for a 5 percent side force.

**Frame.** Loses at one inch. A 9 m stainless tank needs about 4.5 mm. A one-inch wall weighs 434 t and cuts burnout speed from 2076 to 1722 m/s. Thicker is worse at every diameter. Used only as eight local rings, one-inch members cost 13 m/s. Height from 121 to 127 m barely matters, and diameters above 9 m gain little. Flat faceted faces need much thicker walls under tank pressure.

**Filed generic engine.** Mixed. A dual bell from 34 to 45 raises the average Isp over ascent from 349.7 to 354.0 s, but needs a 1.56 m exit that does not fit 33 engines on 9 m. An air-augmenting intake has an ideal upper bound of 1.4 times thrust when entraining air equal to the propellant flow. Real ejectors reach only a fraction of that, and the shroud mass was not modeled.

**Earlier options.**
- Rifled throat: loses. Swirl of 10 percent costs 2.8 s.
- Spinning engine: no heat benefit was found. At 60 rpm the gyroscopic load is small, but rotating seals for the propellant are a cost.
- Shedding jacket: loses at the throat, where a 5 mm ablative lasts under a second. On a nozzle extension a 10 mm, 45 kg jacket lasts about 75 s.
- Counter-agent bursts: mixed. Water at 0.5 percent of flow absorbs 15 percent of the wall heat and costs about 1.2 s if used continuously. Short bursts at hot spots cost proportionally less.
- Gas pockets: lose as thrust. Air gives at most 79 s and helium 213 s.
- Welding sheets: depends on an unmeasured property. A hot-fire coupon test is needed.

## Combinations
- Enhanced channels (chaos paths, dimples, fin block textures): with 1.5 times the heat transfer and 1.8 times the friction, the two-shaft engine reaches 350.8 s and 2043 m/s, ahead of the plain baseline. The same surfaces on the plain chamber give 2045 m/s. The published rib and dimple correlations are valid only at lower Reynolds numbers than these channels see, so this is a band, not a prediction.
- Roots and veins and riblets: a 10 percent friction cut brings the two-shaft engine level with the baseline.
- High-conductivity liner (boron arsenide): at 600 W/mK no film cooling is needed and Isp is 352.1 s. At 1300 W/mK the wall runs at 703 K. Boron arsenide has been measured near 1300 W/mK in small crystals, but a full engine liner of it has not been built.
- Ceramic barrier: a 50 micron layer cools the metal but its own surface reaches about 2300 K.
- Self-refilling lanes: at 60 percent throttle, switching channels cuts pressure drop by 14 percent.
- Control layer: a 25 K tighter margin is worth about 0.6 s.
- Heat recovery from the coolant: the coolant leaves at about 240 K and its heat already returns to the cycle, so there is little left to harvest.

## Combined latest design
Two hex shafts with modest enhanced channels and a 600 W/mK liner give 352.1 s, 1514 kg and 2052 m/s, 13 m/s above the baseline. The plain chamber with the same liner and channels gives 2053 m/s. The gain comes from the liner and channel surfaces, not from splitting the chamber into shafts.

## Sensitivity
Across twelve changes to the assumed inputs, the two-shaft engine stays 0.3 to 3.3 m/s behind the baseline. The three-leg split ranges from level to 13 m/s behind.

## Limits
One-dimensional cooling, a simple film-cooling law, no combustion instability, no injector mixing model, and a calibrated mass model. Smaller chambers can be more stable against combustion instability, which this model does not credit. Cost is a relative mass-based estimate only.
