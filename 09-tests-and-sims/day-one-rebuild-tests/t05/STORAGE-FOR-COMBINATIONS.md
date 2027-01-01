# Storage figures for later combination tests

Shared model: common/storage_model.py. Inputs: common/inputs.json. Validation: common/validation.json.

## Baselines
| Item | Value | Source |
|---|---|---|
| Lithium iron phosphate battery round trip | 92 percent (88 to 95) | public |
| Lithium iron phosphate pack | about 160 Wh/kg | public |
| Pack price | 100 to 150 USD/kWh | public review |
| Organic Rankine on exhaust, heat to stored electricity | 21 percent (gas engine 480 C) to 28 percent (furnace 900 C), including 92 percent battery | modeled, 50 percent second-law efficiency |
| Thermoelectric on exhaust | 8 to 13 percent of exhaust heat | modeled, ZT 1.0 |

## Heat-activated split cells (iron and iron oxide, sealed)
| Case | Electric round trip | Heat to stay hot |
|---|---|---|
| Cell at 750 C, 0.1 A/cm2 | 88 percent | |
| Cell at 550 C proton | 82 percent | |
| Cell at 450 C proton | 60 percent | |
| 100 kWh store, 750 C, host always on | 86 percent | 40 kWh per 12 h cycle |
| 100 kWh store, 450 C, host always on | 59 percent | 14 kWh per cycle |
| Furnace host 900 C, always on | 89 percent oxide zone | supplied by exhaust |
| Gas engine generator 480 C | 56 percent | supplied by exhaust |
| Car, 2 h a day | 59 to 63 percent | heater for idle hours |
| Chip or rack heat, electric heater | 52 percent | 0.96 kW for 100 kWh |

Reverse charging: host heat pays 5 percent of electric input at 450 C, 17 percent at 550 C, 27 percent at 750 C.
Hold after host stops, 100 kWh: 25 to 36 h with no salt store, 37 to 45 h with 100 kg.
Cells do not conduct below 400 C. Use split cells only where exhaust is above 400 C and the host runs most of the day.

## Hybrid battery and capacitor store (48 V, 1 kW average, 1 h)
| Option | Ratio 3, 1 s pulses | Ratio 10, 1 s pulses |
|---|---|---|
| Energy LFP cell alone | 12.9 kg | 19.3 kg |
| Power LFP cell alone | 17.8 kg | 17.8 kg |
| Passive parallel | 28.8 kg | 28.8 kg |
| One converter | 29.8 kg | about 535 kg |
| Two converters | 30.3 kg | about 535 kg |

For combination tests, use the energy lithium iron phosphate pack alone as the default store unless the load is power-limited.

## Super-battery
Not tested in this batch. Left for later.
