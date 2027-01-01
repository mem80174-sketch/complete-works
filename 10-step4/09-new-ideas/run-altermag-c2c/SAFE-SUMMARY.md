# SAFE SUMMARY (plain)

Private. Not filed, sent, or published. Everything here is model-only and needs bench tests.

- **What you already combined:** you combined the base/interposer the HBM and GPU sit on (#11), the SUPERUNIT (#265), the RACKLINK (#266), the H-tree superlink (#286), the straight-through rack connection (#249) and container-as-rack (#153). These are at the board, rack and package level, and most of them are in your filed specs.
- **Partly combined:** your own GPU is still staged work, and the "single unit on the rack" was simmed but not designed.
- **Not combined:** HBM, GPU, CPU and cores merged into one die or one 3D stack. Qubits stay in their own rack.
- **Altermagnetism helps most:** Syldrun's tamper-resistant records, field-robust sensors, a hybrid hold layer in your stores, and a power-off idle mode.
- **It doesn't help:** motors, maglev, shields, power harvesting, or chip-to-chip links today.
- **Chip-to-chip:** the big new lever is keeping messages inside one package. The model gives about 1.04x / 1.17x / 1.50x decode speed. That has to be one package or one 3D stack, not one die (a single die costs 1.9–33x more per good unit and can't hold DRAM). It needs strong cooling: 3,500–12,500 W/m²K.
- **New materials:** CrSb leads (survives hot chips). MnTe only works on the cold side (it loses order above about 34 °C). Mn5Si3 is cryo only. KV2Se2O needs a check. RuO2 is contested.
- **Sensitive tracks:** trade secrets, nuclear (small-unit only) and military were run sealed, conceptual and defensive only.
