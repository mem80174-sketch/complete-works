# Hybrid battery and capacitor store

## What was tested
A high-energy store paired with a fast store sized to the pulse. High-energy side: EVE LF105 lithium iron phosphate energy cell (170 Wh/kg, 1C continuous, 3C maximum, 3500 cycles) and Samsung 50E energy cell (256 Wh/kg, 2C, 500 cycles). Fast side: Maxwell 100 F and 3000 F supercapacitors, JM Energy ULTIMO 3300 F and CAP-XX 220 F lithium-ion capacitors. Sizes are continuous cell counts, so there is no minimum bank. The converter is a commercial bidirectional unit (INFY POWER 62.5 kW, 97 percent, 0.48 kg/kW).

Baselines: the best single battery among the two energy cells, an A123 26650 power cell (20C continuous, 48C for 10 s) and a Toshiba SCiB lithium titanate cell (20000 cycles). Both sides get the same sizing freedom.

Duty cycles: the filed walk (1 kW average for one hour, peak ratio 1 to 100, pulses 0.1 to 600 s) and eleven host profiles for the hosts named in the filing and the messages. Host profile shapes are assumed.

Check: a time-stepped circuit simulation matches the analytic passive battery loss within 0.1 percent and the converter case capacitor loss within about 15 percent, with the capacitor staying inside its voltage window.

## Results by version
**One converter on the fast store.** Mixed. On the filed walk the pair is lighter than the energy battery alone in 16 of 35 pulsed cases, all at peak ratio 10 or more with pulses of 60 s or less. Against the best single battery, the A123 power cell, it is lighter in none. At ratio 10 and 1 s the pair weighs 16.7 kg against 17.6 kg for the energy cell and 15.6 kg for the power cell, with 18 percent loss against 14 percent for the energy cell. With a light 0.1 kg/kW converter it wins 4 of 35. On the named hosts it is 7 to 50 percent heavier than the lightest battery, three times heavier on the small latch case, and ties on mass only for the Hexformer swell case, where its losses are 25 percent against 8 percent. It does cool the battery: on the vehicle profile the battery rise falls from 5.6 K to 1.0 K and life rises from 395 to 480 cycles. Total losses rise, from 11 to 16 percent there, because the converter handles every pulse twice.

**Two converters.** Loses to one converter. The second converter adds mass and about 3 points of loss on every host.

**Passive parallel.** Mixed. It helps only on short pulses or with a resistive energy cell. On the latch ride-through it cuts the battery peak 75 percent and the energy-cell pack from 1.76 to 0.67 kg, but the power cell alone is 0.31 kg. On the steel furnace it is 4 percent lighter than the energy cell alone. On pulses of several seconds with a low-resistance lithium iron phosphate cell the capacitor takes almost none of the peak.

**Mode selector.** Mixed. It beats running the pair all the time, though the installed pair remains heavier than the best single battery. On a mixed day for a 10 kW store the selector keeps the battery alone for steady and moderate load and switches to the pair only for the ratio 10 pulses. Average loss is 292 W against 346 W with the pair always on. Fast-store-led mode can carry the 10 kW average for about 49 s.

**Split-cell high-energy side.** Beats the split cells alone, loses to a lithium iron phosphate pack on cost. For 100 kW average over 4 h at ratio 3, the fast store cuts cell area from 154 to 51 m2, mass from 3740 to 3110 kg and cost from $728k to $280k. At a future $841 per kW it is $260k against $124k. A lithium iron phosphate pack for the same job costs about $41k and weighs 3980 kg.

**Large stationary store.** Loses on lifetime cost. On a 500 kW pulsed plant cycled six times a day, 15 year cost is $680k for lithium titanate, $790k for lithium iron phosphate and $1.08M for the pair. Losses are 0.8 percent for lithium iron phosphate and 2.5 percent for the pair. On a 1 MW four hour grid store it is $519k against $700k. Even at one tenth the supercapacitor price the pair stays dearer ($941k). A rarely moved container store is $52k against $88k.

**Blended one-cell store (lithium-ion capacitor alone).** Loses for hour-long duty. The spider work unit needs 729 kg of lithium-ion capacitors against 40 kg of battery.

## Break-even
The pair beats the power cell on mass at ratio 10 and 1 s only if the converter is near 0.1 kg/kW or the capacitor packaging falls to 1.2 times cell mass. With weak cooling of 0.5 W/K per kg the pair wins at ratio 5 and 1 s, 12.4 kg against 13.0 kg. On stationary cost no tested price reaches break-even, because the converter losses and hardware exceed the battery wear saved.

## Combinations
- Hard regenerative braking: an energy-sized battery accepts 63 percent of a strong return pulse; the pair keeps 97 percent through the converter. On the slow elevator bin lift the battery alone returns 5.70 kWh a day against 5.53 for the pair.
- Super-battery aluminum-sulfur stage as the high-energy side: depends on unmeasured pack figures. Across 150 to 400 Wh/kg and 1 to 10C the pair was heavier on the vehicle profile.
- Fuel mix buffer beside a steady fuel cell: a lithium-ion capacitor is lightest at ratio 2 (50 kg against 62 kg for the power cell); the power cell wins at 3 and 5.
- Salt cooling 5 K lower raises battery life about 22 percent. Width-switched channels assumed 30 percent better cooling add about 14 percent. Both help the single battery about as much as the pair.
- Control layer look-ahead: pre-charging before a known pulse cuts mass from 169 to 144 kg against a store held mid-window.
- Hex layers pack 15 percent more round cells per area than a square grid.
- Capped pocket buffer of 0.2 percent of pack energy is too small for these pulses; 0.7 to 1.4 percent is needed.
- Keyed sensor admission: a 10 ms check leaves 10 percent of a 0.1 s pulse unshaved.
- GEM power body: 8.0 kg for the pair against 6.3 kg. Rocket feed pump start: 209 kg against 98 kg.
- HyperIDs and the crystal unit act as the controller. Their draw is a small fixed load, 0.5 percent at an assumed 5 W on 1 kW.

Best combination found: partial shaving. At ratio 10 and 1 s, letting the fast store take 75 percent of the swing gives 13.5 kg against 15.6 kg for the power cell, at 20 percent loss. On the steel furnace, 25 percent shaving gives 4255 kg against 4401 kg. On the pulsed plant, 25 percent shaving with salt cooling comes to $771k, below lithium iron phosphate alone at $790k but above lithium titanate at $680k. No combination beat the cheapest single battery on lifetime cost.

## Further partners
These cooling figures are sensitivity cases, not measured gains. On the steel furnace duty the life of the energy cell in the pair rises from 247 cycles to 303 if the liquid cooling fin block adds 50 percent cooling, 284 if chaos cooling paths add 30 percent, 273 if self-refilling lanes add 20 percent and 261 if a tiny BA seed spreader adds 10 percent. Warming the pod 10 K with engine heat shortens it to 170. Across fourteen more host profiles the pair is about even on mass for gyro spin-up (31.9 against 31.1 kg) and the ceramic-hex local mesh (1.53 against 1.55 kg), both with higher loss, and heavier everywhere else: engine start 39 against 14 kg, liftoff boost 573 against 252 kg, interconnect decoupling 1.6 against 0.7 kg, nozzle skirt actuator 58 against 24 kg. On the coal refinery buffer lifetime cost is $1.23M against $1.02M. For the floating console soft-land, a few seconds of energy, a supercapacitor alone is lightest at 17 g against 57 g for the power cell and 92 g for the pair. Battery waste heat on the vehicle duty is about 1.6 kW, but the cells sit near 31 C, at the low edge of the 28 to 41 C needed to start regenerating lithium chloride.

## Limits
Host profiles, cooling, packaging of the battery, some prices and the lithium-ion capacitor current limits are assumed. Calendar aging is capped at 15 years. Fractional cell counts are used, so very small loads need rounding to whole cells. Converter standby loss and balancing are left out.

## Combination count
43 combinations modeled and 84 owed, listed in COMBOS-OWED.csv. Private partners are in the private folder.
