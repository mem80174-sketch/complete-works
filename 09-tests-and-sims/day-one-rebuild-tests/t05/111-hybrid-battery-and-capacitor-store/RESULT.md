# Hybrid battery and capacitor store

## What was tested
A 48 V bus, 1 kW average load for one hour, peak-to-average ratio 3 or 10, pulses of 1, 10 or 60 s. Circuit simulation of the battery and supercapacitor. Versions: passive parallel, one converter on the capacitor, two converters. Baselines: a high-power lithium iron phosphate cell (the filed A123 26650 data) alone, and a 15 Ah lithium iron phosphate energy cell alone. Each option was sized to the smallest mass that finishes the hour, stays under 60 C and stays within cell current limits. Search was coarse because of time. Pack mass is 1.3 times cell mass. Supercapacitor: 3000 F, 2.7 V, 0.51 kg.

Two bugs were found and fixed before these results: the passive circuit picked the wrong voltage root, and the converter control did not refill the capacitor between pulses.

## Results by version
**Battery alone.** The energy cell alone is lightest at ratio 3: 12.9 kg, against 17.8 kg for the power cell. At ratio 10 the power cell is 17.8 kg and the energy cell 19.3 kg.

**Passive parallel.** Loses on mass. 28.8 kg at ratio 3, and 28.8 to 34.7 kg at ratio 10. The capacitor helps battery heat a little: battery heat 4.0 Wh against 5.8 Wh at ratio 3 with 1 s pulses.

**One converter.** Loses on mass. 29.8 kg at ratio 3. At ratio 10 no size up to 16 capacitor strings worked; 48 strings worked at about 535 kg.

**Two converters.** Loses on mass. 30.3 kg at ratio 3 with 1 s pulses, 41.3 kg with 60 s pulses, and about 535 kg at ratio 10.

**Stationary 100 kW store, ratio 5, 10 s pulses.** Power cell alone 1138 kg, passive parallel 1149 kg. The converter version found no size in the coarse search. the remark that hybrid stores suit giant stationary stores is not supported on mass; losses were about the same.

**Regeneration pulse.** Power cell alone 11.9 kg, one converter 23.9 kg.

**Split-cell high-energy side.** Depends on host heat. It inherits the split-cell result: round trip 56 to 89 percent depending on host, below a lithium iron phosphate battery, and it needs exhaust above 400 C.

**Heat and life.** At 1 kW average the packs are sized by energy, so cell temperature rise stayed under 1 C for the power cell and about 1 to 5 C for the energy cell. The life gain from lower battery heat is under 5 percent here. The filed update's large temperature rises were for single cells under 120 A pulses, not for an energy-sized pack.

## Break-even
The hybrid would need the capacitor bank to weigh less than the battery mass it saves. Here the energy-sized battery already meets the peaks, so there is no mass to save. A hybrid could win where the battery is power-limited, for example very short pulses on energy cells with low current limits, which this coarse run did not isolate.

## Limits
Coarse size grid, one duty shape, assumed converter mass and efficiency, no cost model, no aging model beyond temperature. Lithium-ion capacitors were not modeled separately.
