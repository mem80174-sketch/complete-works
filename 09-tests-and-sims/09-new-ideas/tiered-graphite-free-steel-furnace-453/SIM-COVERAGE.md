# Simulation Coverage — Invention #453 v2

- **Script:** `step4/sim_453_v2.py` (5/5 unit tests PASSED)
- **Results JSON:** `step4/SIM-RESULTS-453-V2.json`
- **Energy Conservation Check:** Theoretical liquid steel + slag floor = **381.2 kWh/t**. All v2 net primary energy cases (**552.9 / 476.8 / 439.8 kWh/t**) are strictly above floor. Zero over-unity claims.
- **Syldrun Check (``):** **0.00 $/t and 0.00 kWh/t** from Syldrun in any commercial number.

| Subsystem / project Addition | Status | Key Quantitative Result (Worst / Mid / Best) | Honest Caveat / `needs_sim` |
|---|---|---|---|
| **Baseline AC EAF vs #453 v1 vs #453 v2** | Simulated (unit-tested) | Net elec **250.8 / 208.0 / 225.2 kWh/t**; gross **$31.25 / $72.23 / $136.29/t** | Before CapEx & refractory O&M |
| **WHR Engines (ORC+TEG, `#319`/`#398`/`#106`)** | Simulated (Carnot-bounded) | **3.4 / 7.7 / 13.3 kWh/t** electric recovery (10–20% net eff) | Needs turbine/TEG CapEx sizing |
| **Hybrid Battery+Cap Peak Shaving (`#383`)** | Simulated | Cuts EAF peak **69.3 / 68.6 / 59.0%** | Demand-charge tariff varies by utility |
| **Double-Tilted Lock-and-Pour (``)** | Simulated (radiative+convective) | Slag **127 / 327 / 734 s** inside heated `#392` shell (PASS); Cu **422 / 1,077 / 3,254 s** (PASS) | FAILS in open cold air (<15 s crust freeze) |
| **Ship-Shell Bearings (``–``)** | Simulated (150 t / 1.472 MN) | Passive diamag FAILS (**82.1 m²** @ 10 T); Hydrostatic **0.098 m²** (PASS); Active EM **2.57 m²** (PASS) | Needs hard mechanical fail-safe catcher lock |
| **Orientations Head-to-Head (``–``)** | Simulated (2nd Law + dP + hoist) | Normal **475.7** vs Flipped Passive **550.8 (FAIL)** vs **Flipped + Rocket 471.8 (PASS, 0 Cu drip, -42% dP, 0.09 kWh/t hoist)** vs Stepped-Lateral **479.1** | Hot-steel 1,150 °C skip hoist & hot blower wear need pilot trials |
| **Top-Down Inert-Gas Push-Assist (``)** | Simulated | Raw cold air FAILS; preheated inert gas (700–1,100 °C) PASSES (**1.0 / 1.8 / 3.0 kWh/t**, <2–4 °C chill) | Exact Cu film knock-off % `needs_sim` in hot trials |
| **Optimal Shape Study (``, ``, ``)** | Simulated ($V = 15\text{ m}^3$) | Sphere **29.41 m²** (1.00x); Phi Ovoid **30.54**; Phi Oblate **30.72**; Cone **31.15**; **Filleted Diamond-Cube 32.50** (1.105x, 45/54.7° pour); **Hex Bicone 33.47** sharp / **~32.2** filleted (dual-side funnel!); Cylinder **33.67**; Sharp Cube **36.49**; Torus/Mobius **44.62** | Sharp 90° corners need fillets; Mobius for busbars/HX only |
| **Chaos/Phi/Fibonacci Coils & Self-Healing Linings** | Geometry verified / `needs_sim` | Non-commensurate coil spacing + `#240` foil (-30–60% soak loss) | Exact MHD uniformity & `#151`/`#239` wear $/t `needs_sim` |
| **Syldrun (`HSYLCTL1`, 112 rows)** | `needs_sim` (non-commercial) | Score 1.788; **$0 commercial savings** | Excluded from commercial build packages per `` |
