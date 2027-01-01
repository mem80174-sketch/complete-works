# Console Native-4K Heavy Ray Tracing Check - RESULTS (Saturday, Dec 19, 2026)

Run time:..
Scope: true native 4K (3840x2160), heavy ray tracing, zero upscaling, compared with the Dec 14, 2026 baseline.
Status: internal engineering model only. Nothing filed, signed, paid, sent, uploaded or published. First-order models, not bench data.
Script: run_console_4k_rt_check.py. Data: results.json.

## 0. Baseline source and replication
- Source found outside : SPECS_COMPARE.txt (Dec 14, 2026, ADDENDUM 2, docket MYSTERIUM-HX6-001). No copy with these numbers exists.
- Replication check PASSED: graphics power 258.0651659965617 / 302.0505745189666 / 322.60281749611005 W; native 4K raster 65.241933974763 / 73.00176310610816 / 74.62130601874642 fps; native 4K RT 34.903483627898 / 39.70767734841284 / 40.58859151665664 fps; all exact.
- Baseline law [DERIVED, ASSUMED law]: clock ratio c = (P_cap / P_board)^(1/3); fps_cap = fps_pub x c; applied only where P_cap >= 0.80 x P_board. No uplift above stock.
- Chosen GPUs [DERIVED]: worst RTX 5070 Ti (capped), normal RTX 5080 (capped), best RTX 5080 (capped).
- Correction to the gap wording: 471.57145351090867 W is the power an RTX 5090 needs for 60 fps native 4K RT [DERIVED]. 148.96863601479862 W is that figure minus the BEST-case standalone budget (322.60281749611005 W). The chosen RTX 5070 Ti / RTX 5080 cannot reach 60 fps native RT even at stock power (36.7 / 42.1 fps [PUBLISHED]), so for those cards the gap is not closable by watts alone; it needs a bigger GPU, a second GPU, or efficiency gains.

## 1. Inputs used for the upgrades
| Input | Value worst / normal / best | Tag | Source |
|---|---|---|---|
| Syldrun + 4-mode memory feed utilization | 0.6876 / 0.81648 / 0.930825 vs baseline 0.52, so memory-portion gain 1.3223076923076922 / 1.570153846153846 / 1.7900480769230767 | MODELED | SIM-HYB-17 (Step 4 Syldrun CUDA add-on, Dec 17) |
| Syldrun kernel throughput vs legacy path | 1.1392 / 1.4985 / 1.9482 | MODELED | SIM-HYB-18A, used only as an upper-bound sensitivity (may overlap the utilization gain) |
| SIM-HYB-19 work/W | 1.636576153846154 / 2.145594012474012 / 2.6262562499999995 | MODELED | NOT used as an fps multiplier: it includes data-center PUE (1.58 / 1.20, 1.11, 1.05), which does not apply to a console |
| SIM-HYB-03 | 1.378667 / 3.072 / 5.496667 x 15 W handheld | MODELED | Not a console graphics-watt figure; only its 3%-6% potting penalty is reused |
| Potting + key-erase thermal penalty | 6% / 4% / 3% | MODELED | SIM-HYB-03 |
| Tier 3 PN-3 liquid block | Liquid block changes where heat enters the loop; exhaust-air limit still sets sustained watts. Upper bound 200 mm axial, dense radiator core, clogged: 464.9 W | MODELED | Dec 12 console max-ceiling loop output, section 5.4; tier definition in console provisional outline (Tier 3 Pro/Booster, sustained 300-350 W-class boost loads) |
| Liquid pump draw | 6 / 4 / 2 W | ASSUMED | not specified in files |
| OCuLink PCIe 4.0 x4 usable | 63.015 Gbps; uncompressed 4K120 8-bit return 23.888 Gbps (37.9%) | DERIVED | HX6-002 / HX6-002A filed text; Dec 12 loop 5 |
| Multi-GPU scaling efficiency of the added GPU | 0.70 / 0.80 / 0.90 | ASSUMED | covers link, driver and frame-sync tax |
| External PC GPU | RTX 5070 Ti / RTX 5080 / RTX 5090 at stock | ASSUMED | PC side not specified |
| Memory / BVH-traversal-bound share of heavy-RT frame time (f) | 0.30 / 0.50 / 0.70 sweep, central 0.50 | ASSUMED | not in files |

Amdahl split: speedup = 1 / ((1 - f) + f / S_mem). Only the memory-bound share gets the Syldrun/HBM gain; the RT-core/shader share does not.

## 2. Headline table (central f = 0.50; Tier 3 primary = no sustained-watt gain; cubic law)
Graphics W = console graphics power actually used. Tandem rows add an external GPU outside the console.

| Stage | Graphics W worst / normal / best | Native 4K heavy RT fps worst / normal / best | Clears 60? | Clears 120? |
|---|---|---|---|---|
| Baseline (Dec 14 standalone) | 258.0652 / 302.0506 / 322.6028 | 34.9035 / 39.7077 / 40.5886 | No / No / No | No / No / No |
| Stage A: + Syldrun + HBM/4-mode memory feed | 258.0652 / 302.0506 / 322.6028 | 39.7477 / 48.5163 / 52.0819 | No / No / No | No / No / No |
| Stage B: + Tier 3 liquid block, retail software | 236.9413 / 286.1286 / 310.9847 | 33.9239 / 38.9973 / 40.0954 | No / No / No | No / No / No |
| Standalone full stack (A + B) | 236.9413 / 286.1286 / 310.9847 | 38.6321 / 47.6484 / 51.4490 | No / No / No | No / No / No |
| Docked/tandem full stack (A + B + C) | console 236.9413 / 286.1286 / 310.9847 + external GPU (stock 300 / 360 / 575 W, ASSUMED) | 64.3221 / 81.3284 / 109.1390 | YES / YES / YES | No / No / No |

## 3. Ranges and sensitivities (native 4K heavy RT fps, worst / normal / best)
- Stage A, f = 0.30 to 0.70: 37.6571-42.0840 / 44.5621-53.2406 / 46.7830-58.7346. Upper bound if Syldrun dispatch gain (SIM-HYB-18A) is added on top: 38.8181-45.6438 / 47.9849-66.4554 / 51.6378-81.0598 (only the optimistic corner passes 60).
- Stage B upper bound (464.9 W air path), retail software: 35.5779 / 40.4664 / 41.3778. With Stage A, central f: 40.5157 / 49.4433 / 53.0946.
- Stage C on the baseline retail console: 60.5935 / 73.3877 / 98.2786 (external RTX 5070 Ti / 5080 / 5090).
- Standalone full stack, f = 0.30 to 0.70: 36.6003-40.9029 / 43.7649-52.2881 / 46.2145-58.0209. None reach 60.
- Docked/tandem full stack, f = 0.30 to 0.70: 62.2903-66.5929 / 77.4449-85.9681 / 103.9045-115.7109. All clear 60, none clear 120.
- Docked/tandem, upper liquid bound, central f: 66.2057 / 83.1233 / 110.7846.
- Optimistic: external GPU also gets the Stage A gain, central f: 67.8876 / 88.7998 / 125.4749 (best case passes 120 only here).
- Indicative only, RTX 5090 swapped into the standalone console: cap is 0.41-0.59 of its 575 W board power, below the 0.80 validity floor. Cubic law + Stage A central: 54.3198 / 62.0634 / 67.0139. Pessimistic linear law (fps proportional to power) + Stage A: 30.0797 / 38.9731 / 44.4849, which is worse than the baseline GPU. Not reliable either way.
- Pessimistic linear law, baseline: 31.5700 / 35.3231 / 37.7266; Stage A central: 35.9515 / 43.1591 / 48.4095.

## 4. Plain-English verdict
- No standalone upgrade closes the native-4K heavy ray-tracing gap to 60 fps. The standalone full stack lands at about 38.6 / 47.6 / 51.4 fps.
- The OCuLink PC tandem booster is the one piece that closes 60 fps, because it adds a second GPU that has its own cooling and power outside the console. Docked full stack: about 64.3 / 81.3 / 109.1 fps. Even the baseline retail console plus tandem reaches about 60.6 / 73.4 / 98.3 fps.
- 120 fps native heavy RT is not reached in any central case (best docked about 109 fps). It appears only in the optimistic best case where the external GPU also gets the Syldrun gain.
- HBM / 4-mode memory feed + Syldrun: real help, about +14% / +22% / +28% fps at central f (speedup 1.1388 / 1.2218 / 1.2832). To reach 60 alone at f = 0.50 the memory portion would need 6.12x / 3.09x / 2.83x, against the modeled 1.32x / 1.57x / 1.79x. HBM and Syldrun cannot be separated with the saved numbers; SIM-HYB-17 models them together.
- Tier 3 liquid block: the Dec 12 model says it lowers die temperature but does not raise sustained watts, because the exhaust air still sets the limit. After pump and potting deductions the modeled graphics budget goes slightly DOWN (about -21 / -16 / -12 W), costing about 0.5-1 fps. Best case it is neutral to slightly positive (upper bound about +0.7 fps).
- Caveat on tandem: the filed description is a two-way link where the console can lend GPU power to a weaker PC. The gain above assumes the PC has a GPU at least as strong as the one modeled, and assumes games/drivers can split heavy ray-tracing frames across two GPUs over an external link. Both are unproven.

## 5. Still needs real silicon / bench testing
1. Measured share of heavy-RT frame time that is memory/BVH bound on the target GPU (f).
2. Real Syldrun + 4-mode utilization on a graphics/RT workload (SIM-HYB-17 was modeled for compute feed).
3. Real multi-GPU scaling of heavy RT over OCuLink PCIe 4.0 x4, including frame-sync latency.
4. Liquid block + radiator pressure drop, pump power, and sustained watts with potting.
5. Whether a 5090-class board fits and how it behaves far below its board power.

## 6. Checks passed
- Baseline replicated exactly (graphics W, raster fps, RT fps, 471.57145351090867 W, 148.96863601479862 W).
- Amdahl speedups bounded by the memory-portion gain; penalties non-negative; efficiencies sub-unity; f sweep monotonic; tandem >= standalone.
- Primary Tier 3 budget below baseline budget.
