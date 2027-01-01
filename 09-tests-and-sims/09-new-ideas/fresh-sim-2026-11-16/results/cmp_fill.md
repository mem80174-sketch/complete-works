# Commercial (C) / Military (M) / Private (P) fill (PRIVATE)

C = Commercial (lowest), M = Military, P = Private (best), per project 12 Nov 11:48–11:51 PM and 17 Nov 2:13 AM: *""*. These are **not** cut-downs. Cut-down / small-partial builds (edge card, 2-tower, small device, laptop) are a separate catalogue in report §22.6.

- **Yield (A):** same as P for that build (tiers_v6.py: Y_BASE × 0.995^tiles; tiles come from package knobs, not C/M/P width)
- **Dates:** same factory timeline as the build; first_unit calendar date only exists for T3 Value and T4 Best cells already dated in §18.1; other cells: months only (calendar date not modelled)
- **Cost / TB/s index:** estimated: the model computed package+laser+network cost on the Private configuration; this divides that same cost by C or M TB/s (3% derate already in TB/s). Slightly pessimistic for C/M because their laser/network adders would be a bit lower.
- **$ / TB/s:** estimated where P has a $ band (scaled by P_TBs/line_TBs); otherwise not modelled

| Gen | Version | Cell | Line | TB/s (derated) | kW | Yield (A) | Cost / TB/s index | $ / TB/s | Months | First unit |
|---|---|---|---|---|---|---|---|---|---|---|
| Gen-1 | Cheapest/fastest | Value|T1 Edge | C Commercial | 9.9 | 0.4 | 96.5 % | 185.9 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Value|T1 Edge | M Military | 12.7 | 0.47 | 96.5 % | 144.9 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Value|T1 Edge | P Private | 15.6 | 0.56 | 96.5 % | 118.0 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Value|T2 Workstation | C Commercial | 35.8 | 1.53 | 94.6 % | 158.8 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Value|T2 Workstation | M Military | 42.2 | 1.72 | 94.6 % | 134.7 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Value|T2 Workstation | P Private | 49.2 | 1.9 | 94.6 % | 115.5 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Value|T3 Datacentre | C Commercial | 143.1 | 4.32 | 90.0 % | 151.7 | 1018–1066 | 18 | 2028-05 |
| Gen-1 | Cheapest/fastest | Value|T3 Datacentre | M Military | 211.1 | 5.92 | 90.0 % | 102.9 | 690–722 | 18 | 2028-05 |
| Gen-1 | Cheapest/fastest | Value|T3 Datacentre | P Private | 295.0 | 7.89 | 90.0 % | 73.6 | 494–517 | 18 | 2028-05 |
| Gen-1 | Cheapest/fastest | Value|T4 Hyperscale | C Commercial | 198.7 | 6.1 | 86.0 % | 171.4 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Value|T4 Hyperscale | M Military | 278.6 | 7.98 | 86.0 % | 122.2 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Value|T4 Hyperscale | P Private | 375.5 | 10.26 | 86.0 % | 90.7 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Middle|T4 Hyperscale | C Commercial | 546.3 | 14.25 | 87.8 % | 61.1 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Middle|T4 Hyperscale | M Military | 742.4 | 18.81 | 87.8 % | 45.0 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Middle|T4 Hyperscale | P Private | 1,005.7 | 24.96 | 87.8 % | 33.2 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Best|T4 Hyperscale | C Commercial | 1,961.2 | 55.22 | 86.0 % | 17.7 | 817–856 | 18 | 2028-05 |
| Gen-1 | Cheapest/fastest | Best|T4 Hyperscale | M Military | 2,714.4 | 69.24 | 86.0 % | 12.8 | 590–619 | 18 | 2028-05 |
| Gen-1 | Cheapest/fastest | Best|T4 Hyperscale | P Private | 3,642.6 | 87.06 | 86.0 % | 9.5 | 440–461 | 18 | 2028-05 |
| Gen-1 | In-between | Value|T1 Edge | C Commercial | 9.9 | 0.4 | 96.1 % | 190.3 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T1 Edge | M Military | 12.7 | 0.47 | 96.1 % | 148.4 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T1 Edge | P Private | 15.6 | 0.56 | 96.1 % | 120.8 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T2 Workstation | C Commercial | 35.8 | 1.53 | 94.1 % | 160.6 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T2 Workstation | M Military | 42.2 | 1.72 | 94.1 % | 136.2 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T2 Workstation | P Private | 49.2 | 1.9 | 94.1 % | 116.8 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T3 Datacentre | C Commercial | 143.1 | 4.32 | 89.5 % | 155.8 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T3 Datacentre | M Military | 211.1 | 5.92 | 89.5 % | 105.6 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T3 Datacentre | P Private | 295.0 | 7.9 | 89.5 % | 75.6 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T4 Hyperscale | C Commercial | 198.7 | 6.1 | 85.6 % | 175.9 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T4 Hyperscale | M Military | 278.6 | 7.98 | 85.6 % | 125.4 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T4 Hyperscale | P Private | 375.5 | 10.26 | 85.6 % | 93.1 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Middle|T4 Hyperscale | C Commercial | 546.3 | 14.25 | 87.3 % | 62.7 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Middle|T4 Hyperscale | M Military | 742.4 | 18.81 | 87.3 % | 46.1 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Middle|T4 Hyperscale | P Private | 1,005.7 | 24.96 | 87.3 % | 34.0 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Best|T4 Hyperscale | C Commercial | 1,961.2 | 55.22 | 85.6 % | 18.1 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Best|T4 Hyperscale | M Military | 2,714.4 | 69.24 | 85.6 % | 13.1 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Best|T4 Hyperscale | P Private | 3,642.6 | 87.06 | 85.6 % | 9.8 | not modelled | 21 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T1 Edge | C Commercial | 9.9 | 0.4 | 78.4 % | 168.3 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T1 Edge | M Military | 12.7 | 0.47 | 78.4 % | 131.2 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T1 Edge | P Private | 15.6 | 0.56 | 78.4 % | 106.8 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T2 Workstation | C Commercial | 35.8 | 1.53 | 76.9 % | 140.6 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T2 Workstation | M Military | 42.2 | 1.72 | 76.9 % | 119.2 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T2 Workstation | P Private | 49.2 | 1.9 | 76.9 % | 102.3 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T3 Datacentre | C Commercial | 143.1 | 4.32 | 73.1 % | 135.4 | 825–864 | 30 | 2029-05 |
| Gen-1 | Best-in-slot | Value|T3 Datacentre | M Military | 211.1 | 5.92 | 73.1 % | 91.8 | 559–586 | 30 | 2029-05 |
| Gen-1 | Best-in-slot | Value|T3 Datacentre | P Private | 295.0 | 7.9 | 73.1 % | 65.7 | 400–419 | 30 | 2029-05 |
| Gen-1 | Best-in-slot | Value|T4 Hyperscale | C Commercial | 250.3 | 7.35 | 67.1 % | 127.9 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T4 Hyperscale | M Military | 337.8 | 9.42 | 67.1 % | 94.8 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T4 Hyperscale | P Private | 442.5 | 11.89 | 67.1 % | 72.4 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Middle|T4 Hyperscale | C Commercial | 546.3 | 14.25 | 71.3 % | 54.4 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Middle|T4 Hyperscale | M Military | 742.4 | 18.81 | 71.3 % | 40.0 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Middle|T4 Hyperscale | P Private | 1,005.7 | 24.96 | 71.3 % | 29.5 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Best|T4 Hyperscale | C Commercial | 2,997.4 | 82.65 | 65.1 % | 11.3 | 534–557 | 30 | 2029-05 |
| Gen-1 | Best-in-slot | Best|T4 Hyperscale | M Military | 3,952.9 | 98.83 | 65.1 % | 8.6 | 405–423 | 30 | 2029-05 |
| Gen-1 | Best-in-slot | Best|T4 Hyperscale | P Private | 5,077.7 | 119.89 | 65.1 % | 6.7 | 315–329 | 30 | 2029-05 |
| Gen-2 | Cheapest/fastest | Value|T1 Edge | C Commercial | 29.1 | 0.52 | 96.5 % | 63.3 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Value|T1 Edge | M Military | 34.7 | 0.56 | 96.5 % | 53.1 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Value|T1 Edge | P Private | 40.9 | 0.59 | 96.5 % | 45.0 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Value|T2 Workstation | C Commercial | 109.2 | 1.78 | 94.6 % | 52.0 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Value|T2 Workstation | M Military | 130.4 | 1.9 | 94.6 % | 43.6 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Value|T2 Workstation | P Private | 153.5 | 1.98 | 94.6 % | 37.0 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Value|T3 Datacentre | C Commercial | 407.6 | 4.9 | 90.0 % | 53.8 | 764–802 | 18 | 2028-05 |
| Gen-2 | Cheapest/fastest | Value|T3 Datacentre | M Military | 658.2 | 6.29 | 90.0 % | 33.3 | 473–496 | 18 | 2028-05 |
| Gen-2 | Cheapest/fastest | Value|T3 Datacentre | P Private | 944.2 | 7.88 | 90.0 % | 23.2 | 330–346 | 18 | 2028-05 |
| Gen-2 | Cheapest/fastest | Value|T4 Hyperscale | C Commercial | 1,048.9 | 7.54 | 87.8 % | 32.0 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Value|T4 Hyperscale | M Military | 1,414.2 | 9.58 | 87.8 % | 23.7 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Value|T4 Hyperscale | P Private | 1,823.7 | 11.85 | 87.8 % | 18.4 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Middle|T4 Hyperscale | C Commercial | 1,246.5 | 15.05 | 87.8 % | 27.1 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Middle|T4 Hyperscale | M Military | 2,032.3 | 19.34 | 87.8 % | 16.6 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Middle|T4 Hyperscale | P Private | 3,013.9 | 24.97 | 87.8 % | 11.2 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Best|T4 Hyperscale | C Commercial | 3,545.5 | 46.43 | 87.8 % | 9.8 | 451–474 | 18 | 2028-05 |
| Gen-2 | Cheapest/fastest | Best|T4 Hyperscale | M Military | 5,992.3 | 59.66 | 87.8 % | 5.8 | 267–280 | 18 | 2028-05 |
| Gen-2 | Cheapest/fastest | Best|T4 Hyperscale | P Private | 8,887.2 | 76.11 | 87.8 % | 3.9 | 180–189 | 18 | 2028-05 |
| Gen-2 | In-between | Value|T1 Edge | C Commercial | 29.1 | 0.52 | 96.1 % | 64.8 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T1 Edge | M Military | 34.7 | 0.56 | 96.1 % | 54.3 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T1 Edge | P Private | 40.9 | 0.59 | 96.1 % | 46.1 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T2 Workstation | C Commercial | 109.2 | 1.78 | 94.1 % | 52.6 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T2 Workstation | M Military | 130.4 | 1.9 | 94.1 % | 44.1 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T2 Workstation | P Private | 153.5 | 1.98 | 94.1 % | 37.4 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T3 Datacentre | C Commercial | 407.6 | 4.9 | 89.5 % | 55.2 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T3 Datacentre | M Military | 658.2 | 6.29 | 89.5 % | 34.2 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T3 Datacentre | P Private | 944.2 | 7.88 | 89.5 % | 23.8 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T4 Hyperscale | C Commercial | 1,048.9 | 7.54 | 87.3 % | 32.8 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T4 Hyperscale | M Military | 1,414.2 | 9.59 | 87.3 % | 24.3 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T4 Hyperscale | P Private | 1,823.7 | 11.86 | 87.3 % | 18.9 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Middle|T4 Hyperscale | C Commercial | 1,246.5 | 15.05 | 87.3 % | 27.8 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Middle|T4 Hyperscale | M Military | 2,032.3 | 19.34 | 87.3 % | 17.1 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Middle|T4 Hyperscale | P Private | 3,013.9 | 24.97 | 87.3 % | 11.5 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Best|T4 Hyperscale | C Commercial | 3,617.4 | 48.05 | 87.3 % | 9.8 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Best|T4 Hyperscale | M Military | 6,141.3 | 61.72 | 87.3 % | 5.8 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Best|T4 Hyperscale | P Private | 9,125.6 | 78.75 | 87.3 % | 3.9 | not modelled | 21 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T1 Edge | C Commercial | 43.7 | 0.51 | 78.4 % | 38.1 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T1 Edge | M Military | 48.5 | 0.54 | 78.4 % | 34.4 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T1 Edge | P Private | 53.6 | 0.57 | 78.4 % | 31.1 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T2 Workstation | C Commercial | 143.1 | 1.8 | 76.9 % | 35.1 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T2 Workstation | M Military | 156.2 | 1.91 | 76.9 % | 32.2 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T2 Workstation | P Private | 169.8 | 1.99 | 76.9 % | 29.6 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T3 Datacentre | C Commercial | 699.3 | 5.01 | 72.0 % | 28.6 | 249–259 | 30 | 2029-05 |
| Gen-2 | Best-in-slot | Value|T3 Datacentre | M Military | 949.8 | 6.4 | 72.0 % | 21.0 | 183–191 | 30 | 2029-05 |
| Gen-2 | Best-in-slot | Value|T3 Datacentre | P Private | 1,233.6 | 7.98 | 72.0 % | 16.2 | 141–147 | 30 | 2029-05 |
| Gen-2 | Best-in-slot | Value|T4 Hyperscale | C Commercial | 1,064.8 | 7.6 | 71.3 % | 28.0 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T4 Hyperscale | M Military | 1,435.3 | 9.67 | 71.3 % | 20.8 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T4 Hyperscale | P Private | 1,850.5 | 11.97 | 71.3 % | 16.1 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Middle|T4 Hyperscale | C Commercial | 2,089.4 | 15.15 | 66.8 % | 15.7 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Middle|T4 Hyperscale | M Military | 3,013.4 | 19.41 | 66.8 % | 10.9 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Middle|T4 Hyperscale | P Private | 4,134.5 | 24.97 | 66.8 % | 7.9 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Best|T4 Hyperscale | C Commercial | 7,312.4 | 52.79 | 63.8 % | 4.9 | 204–214 | 30 | 2029-05 |
| Gen-2 | Best-in-slot | Best|T4 Hyperscale | M Military | 10,617.5 | 67.82 | 63.8 % | 3.4 | 140–147 | 30 | 2029-05 |
| Gen-2 | Best-in-slot | Best|T4 Hyperscale | P Private | 14,597.7 | 86.55 | 63.8 % | 2.4 | 102–107 | 30 | 2029-05 |
