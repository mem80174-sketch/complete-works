# MANIFOLD MODELS FOR THE HYBRID AND ALL STANDARD FIN MODES — pick 4

Prepared Sat Nov 28, 2026 (Pacific time). Model only; nothing filed, bought or sent. Replaces the ASSUMED 0 / 10 / 20 % manifold overhead of.

## 1. What was modelled

Each fin block gets an **inlet header and an outlet header**, each the full fin height H, width wm, running along the block width W. Design choices searched per mode: header width wm in 5, 10, 20, 40, 80 mm (5 mm is the narrowest practical full-height slot, ASSUMED); arrangement **U** (inlet and outlet on one side) or **Z** (opposite sides). Losses: port entry and exit K = 1.0 each, header friction (uniform-withdrawal factor 0.5 laminar, 0.36 turbulent), momentum return and regain K = 1.0 each. **All K values are ASSUMED** and are what bench test B11 measures. The fin sees the pump head minus the header loss (fixed-point solve). Cross-block flow spread comes from the pressure spread along the header (5 channel samples). Footprint grows by 2 wm, so heat per footprint falls by L / (L + 2 wm). Compared with the earlier "ideal" value (whole pump head across the fin, no header).

## 2. Standard modes (720 modes: 3 fluids x Al/Cu x C/M/P x 4 fin heights x 10 shapes, block 0.1 m x 0.1 m)

| Tier (pump head) | Header loss, share of pump head (min / mean / max) | q with header / ideal q, header loss and spread only (min / mean / max) | same, also counting the header footprint (min / mean / max) |
|---|---|---|---|
| C (2 kPa) | 2 / 13 / 35 % | 0.790 / 0.870 / 0.904 | 0.658 / 0.789 / 0.822 |
| M (10 kPa) | 1 / 16 / 38 % | 0.801 / 0.877 / 0.906 | 0.668 / 0.795 / 0.824 |
| P (50 kPa) | 1 / 20 / 44 % | 0.709 / 0.858 / 0.908 | 0.591 / 0.766 / 0.826 |

Best header chosen per mode: width 5 mm in 646 modes, 10 mm in 74, 20 mm in 0, 40+ mm in 0; U in 597, Z in 123. The optimum sits at the **5 mm floor** for most modes, so the result is limited by the narrowest slot that can be made (ASSUMED), not by physics; a thinner header would do better, a thicker fin block (taller H) needs more.

Worst-channel flow / mean-channel flow across all 720 modes: lowest 0.964. Cross-block spread is not the limit; header loss and header footprint are.

![hist](manifold/chart-ratio-hist.png)

### Wider blocks lose more (width sensitivity, Al, 100 mm, default shape per fluid)

| Fluid | Tier | Block W m | q with header / ideal | header share of head |
|---|---|---|---|---|
| dielectric | C | 0.05 | 0.899 | 3 % |
| dielectric | C | 0.30 | 0.765 | 18 % |
| dielectric | M | 0.05 | 0.898 | 11 % |
| dielectric | M | 0.30 | 0.748 | 35 % |
| dielectric | P | 0.05 | 0.886 | 31 % |
| dielectric | P | 0.30 | 0.669 | 38 % |
| oil | C | 0.05 | 0.894 | 5 % |
| oil | C | 0.30 | 0.771 | 16 % |
| oil | M | 0.05 | 0.901 | 3 % |
| oil | M | 0.30 | 0.788 | 17 % |
| oil | P | 0.05 | 0.901 | 4 % |
| oil | P | 0.30 | 0.785 | 25 % |
| water | C | 0.05 | 0.898 | 2 % |
| water | C | 0.30 | 0.757 | 17 % |
| water | M | 0.05 | 0.897 | 10 % |
| water | M | 0.30 | 0.732 | 33 % |
| water | P | 0.05 | 0.895 | 29 % |
| water | P | 0.30 | 0.669 | 36 % |

## 3. The hybrid (plain thin fins + one perforated supply-return wall)

Hybrid modes with header (24 per tier): ratio to its own ideal value = **0.554 / 0.704 / 0.894** (tier C), **0.569 / 0.698 / 0.872** (M), **0.583 / 0.708 / 0.868** (P) (min / mean / max). The hybrid loses more than plain fins to the header because its wall flow needs a supply channel too.

**Does the hybrid still beat the best plain fin once both carry the same header?** Ratio hybrid / best plain fin of any shape, Al, with header model:

| Fin height | Fluid | 0.5 kPa | 1 kPa | 2 kPa | 3 kPa | 5 kPa | 10 kPa | 20 kPa | 50 kPa |
|---|---|---|---|---|---|---|---|---|---|
| 60 mm | oil | 1.00 | 1.03 | 0.95 | 0.93 | 0.87 | 0.87 | 0.82 | 0.74 |
| 60 mm | dielectric | 1.13 | 1.11 | 0.98 | 0.92 | 0.82 | 0.70 | 0.68 | 0.57 |
| 60 mm | water | 1.14 | 1.12 | 0.94 | 0.84 | 0.76 | 0.67 | 0.61 | 0.56 |
| 100 mm | oil | 0.91 | 0.92 | 0.89 | 0.85 | 0.86 | 0.84 | 0.79 | 0.72 |
| 100 mm | dielectric | 1.07 | 0.97 | 0.88 | 0.83 | 0.76 | 0.67 | 0.65 | 0.54 |
| 100 mm | water | 1.11 | 0.98 | 0.84 | 0.72 | 0.67 | 0.61 | 0.57 | 0.54 |

![hybrid](manifold/chart-hybrid-vs-head.png)

**Conclusion (honest).** With the computed header the hybrid is **no better than the best plain fin at 2 kPa** (0.84 to 0.89 at 100 mm). It gains only at very low heads: water 1.11 at 0.5 kPa (100 mm); gain cases: {'oil (mineral-oil class) H 60 mm': 1000, 'dielectric (fluorinated class) H 60 mm': 1000, 'water H 60 mm': 1000, 'dielectric (fluorinated class) H 100 mm': 500, 'water H 100 mm': 500}. So it stays an **option mode** (the "keep all options"), flagged "no benefit at 2 kPa and above". The earlier gain at 2 kPa came from the ASSUMED 0 / 10 / 20 % overhead and is dropped.

## 4. Limits

Header K values ASSUMED; the 5 mm width floor ASSUMED; no inlet-pipe or manifold-to-pipe loss beyond the port K; laminar and turbulent friction by simple blend; spread uses a linear pressure drop along the header. Bench test **B11** (12 header variants and the hybrid at 4 heads) replaces these. The model is a ranking and direction tool, not a measured result.
