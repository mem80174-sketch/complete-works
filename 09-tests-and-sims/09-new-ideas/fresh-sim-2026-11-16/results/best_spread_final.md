*Best per row of two valid runs evaluated by the same base-v6 model: RNG-fixed (square towers) and merged (tower-shape knob).
Rule: higher rack × VR NVL72 per kW where the row has a rack; otherwise higher package TB/s. Why: the gpu-level climb picks wide hollow towers that the base's
endpoint limit can't feed in some Value cells (Gen-2 Value T3: 944 → 327 TB/s), so the shape knob is used only where it wins at the base level (CORRECTIONS row 13).*

| Gen | Version | Cell | Build (base/TwinPath/latch/light/links/signal) | Package TB/s (derated) | Package kW | Rack TB/s per kW: model / with vents (A) | × VR NVL72 per kW with vents | Min yield (A) | Cost per TB/s index (A) | Months to first unit (A) | First unit | Cut-down C / rugged M TB/s | Run used |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gen-1 | Cheapest/fastest | Value|T1 Edge | B0opt/lane+tile/rx/shelf/package_only/L1 | 15.6 | 0.56 | — / — | — | 96.5 % | 118.0 | 18 | — | 9.9 / 12.7 | RNG-fixed |
| Gen-1 | Cheapest/fastest | Value|T2 Workstation | B0opt/lane+tile/rx/shelf/package_only/L1 | 49.2 | 1.90 | — / — | — | 94.6 % | 115.5 | 18 | — | 35.8 / 42.2 | RNG-fixed |
| Gen-1 | Cheapest/fastest | Value|T3 Datacentre | B0opt/lane+tile/rx/shelf/package_only/L1 | 295.0 | 7.89 | 19.5 / 19.7 | 3.2 | 90.0 % | 73.6 | 18 | 2028-05 | 143.1 / 211.1 | RNG-fixed |
| Gen-1 | Cheapest/fastest | Value|T4 Hyperscale | B0opt/lane+tile/rx/shelf/package_only/L1 | 375.5 | 10.26 | — / — | — | 86.0 % | 90.7 | 18 | — | 198.7 / 278.6 | merged (shape knob) |
| Gen-1 | Cheapest/fastest | Middle|T4 Hyperscale | B0opt/lane+tile/rx/shelf/package_only/L1 | 1,005.7 | 24.96 | — / — | — | 87.8 % | 33.2 | 18 | — | 546.3 / 742.4 | RNG-fixed |
| Gen-1 | Cheapest/fastest | Best|T4 Hyperscale | B0opt/lane+tile/rx/shelf/package_only/L1 | 3,642.6 | 87.06 | 21.8 / 22.0 | 3.6 | 86.0 % | 9.5 | 18 | 2028-05 | 1,961.2 / 2,714.4 | merged (shape knob) |
| Gen-1 | In-between | Value|T1 Edge | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 15.6 | 0.56 | — / — | — | 96.1 % | 120.8 | 21 | — | 9.9 / 12.7 | RNG-fixed |
| Gen-1 | In-between | Value|T2 Workstation | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 49.2 | 1.90 | — / — | — | 94.1 % | 116.8 | 21 | — | 35.8 / 42.2 | RNG-fixed |
| Gen-1 | In-between | Value|T3 Datacentre | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 295.0 | 7.90 | — / — | — | 89.5 % | 75.6 | 21 | — | 143.1 / 211.1 | RNG-fixed |
| Gen-1 | In-between | Value|T4 Hyperscale | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 375.5 | 10.26 | — / — | — | 85.6 % | 93.1 | 21 | — | 198.7 / 278.6 | merged (shape knob) |
| Gen-1 | In-between | Middle|T4 Hyperscale | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 1,005.7 | 24.96 | — / — | — | 87.3 % | 34.0 | 21 | — | 546.3 / 742.4 | RNG-fixed |
| Gen-1 | In-between | Best|T4 Hyperscale | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 3,642.6 | 87.06 | — / — | — | 85.6 % | 9.8 | 21 | — | 1,961.2 / 2,714.4 | merged (shape knob) |
| Gen-1 | Best-in-slot | Value|T1 Edge | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 15.6 | 0.56 | — / — | — | 78.4 % | 106.8 | 30 | — | 9.9 / 12.7 | RNG-fixed |
| Gen-1 | Best-in-slot | Value|T2 Workstation | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 49.2 | 1.90 | — / — | — | 76.9 % | 102.3 | 30 | — | 35.8 / 42.2 | RNG-fixed |
| Gen-1 | Best-in-slot | Value|T3 Datacentre | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 295.0 | 7.90 | 24.7 / 25.0 | 4.1 | 73.1 % | 65.7 | 30 | 2029-05 | 143.1 / 211.1 | RNG-fixed |
| Gen-1 | Best-in-slot | Value|T4 Hyperscale | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 442.5 | 11.89 | — / — | — | 67.1 % | 72.4 | 30 | — | 250.3 / 337.8 | RNG-fixed |
| Gen-1 | Best-in-slot | Middle|T4 Hyperscale | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 1,005.7 | 24.96 | — / — | — | 71.3 % | 29.5 | 30 | — | 546.3 / 742.4 | RNG-fixed |
| Gen-1 | Best-in-slot | Best|T4 Hyperscale | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 5,077.7 | 119.89 | 30.5 / 30.9 | 5.0 | 65.1 % | 6.7 | 30 | 2029-05 | 2,997.4 / 3,952.9 | merged (shape knob) |
| Gen-2 | Cheapest/fastest | Value|T1 Edge | B0opt/lane+tile/rx/shelf/package_only/L1 | 40.9 | 0.59 | — / — | — | 96.5 % | 45.0 | 18 | — | 29.1 / 34.7 | RNG-fixed |
| Gen-2 | Cheapest/fastest | Value|T2 Workstation | B0opt/lane+tile/rx/shelf/package_only/L1 | 153.5 | 1.98 | — / — | — | 94.6 % | 37.0 | 18 | — | 109.2 / 130.4 | RNG-fixed |
| Gen-2 | Cheapest/fastest | Value|T3 Datacentre | B0opt/lane+tile/rx/shelf/package_only/L1 | 944.2 | 7.88 | 29.1 / 29.4 | 4.8 | 90.0 % | 23.2 | 18 | 2028-05 | 407.6 / 658.2 | RNG-fixed |
| Gen-2 | Cheapest/fastest | Value|T4 Hyperscale | B0opt/lane+tile/rx/shelf/package_only/L1 | 1,823.7 | 11.85 | — / — | — | 87.8 % | 18.4 | 18 | — | 1,048.9 / 1,414.2 | RNG-fixed |
| Gen-2 | Cheapest/fastest | Middle|T4 Hyperscale | B0opt/lane+tile/rx/shelf/package_only/L1 | 3,013.9 | 24.97 | — / — | — | 87.8 % | 11.2 | 18 | — | 1,246.5 / 2,032.3 | RNG-fixed |
| Gen-2 | Cheapest/fastest | Best|T4 Hyperscale | B0opt/lane+tile/rx/shelf/package_only/L1 | 8,887.2 | 76.11 | 53.4 / 53.9 | 8.7 | 87.8 % | 3.9 | 18 | 2028-05 | 3,545.5 / 5,992.3 | RNG-fixed |
| Gen-2 | In-between | Value|T1 Edge | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 40.9 | 0.59 | — / — | — | 96.1 % | 46.1 | 21 | — | 29.1 / 34.7 | RNG-fixed |
| Gen-2 | In-between | Value|T2 Workstation | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 153.5 | 1.98 | — / — | — | 94.1 % | 37.4 | 21 | — | 109.2 / 130.4 | RNG-fixed |
| Gen-2 | In-between | Value|T3 Datacentre | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 944.2 | 7.88 | — / — | — | 89.5 % | 23.8 | 21 | — | 407.6 / 658.2 | RNG-fixed |
| Gen-2 | In-between | Value|T4 Hyperscale | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 1,823.7 | 11.86 | — / — | — | 87.3 % | 18.9 | 21 | — | 1,048.9 / 1,414.2 | RNG-fixed |
| Gen-2 | In-between | Middle|T4 Hyperscale | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 3,013.9 | 24.97 | — / — | — | 87.3 % | 11.5 | 21 | — | 1,246.5 / 2,032.3 | RNG-fixed |
| Gen-2 | In-between | Best|T4 Hyperscale | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 9,125.6 | 78.75 | — / — | — | 87.3 % | 3.9 | 21 | — | 3,617.4 / 6,141.3 | merged (shape knob) |
| Gen-2 | Best-in-slot | Value|T1 Edge | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 53.6 | 0.57 | — / — | — | 78.4 % | 31.1 | 30 | — | 43.7 / 48.5 | RNG-fixed |
| Gen-2 | Best-in-slot | Value|T2 Workstation | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 169.8 | 1.99 | — / — | — | 76.9 % | 29.6 | 30 | — | 143.1 / 156.2 | RNG-fixed |
| Gen-2 | Best-in-slot | Value|T3 Datacentre | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 1,233.6 | 7.98 | 81.5 / 82.6 | 13.4 | 72.0 % | 16.2 | 30 | 2029-05 | 699.3 / 949.8 | RNG-fixed |
| Gen-2 | Best-in-slot | Value|T4 Hyperscale | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 1,850.5 | 11.97 | — / — | — | 71.3 % | 16.1 | 30 | — | 1,064.8 / 1,435.3 | RNG-fixed |
| Gen-2 | Best-in-slot | Middle|T4 Hyperscale | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 4,134.5 | 24.97 | — / — | — | 66.8 % | 7.9 | 30 | — | 2,089.4 / 3,013.4 | RNG-fixed |
| Gen-2 | Best-in-slot | Best|T4 Hyperscale | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 14,597.7 | 86.55 | 102.1 / 103.5 | 16.8 | 63.8 % | 2.4 | 30 | 2029-05 | 7,312.4 / 10,617.5 | merged (shape knob) |
