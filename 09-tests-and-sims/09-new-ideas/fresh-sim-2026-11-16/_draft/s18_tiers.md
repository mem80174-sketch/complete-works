## 18. Tiers rebuilt: cheapest, in-between and best, with the spread, sourcing variants and higher/lower versions (project, 9:35–9:48 PM and 11:50 PM)

**In plain words:** every product line now comes in three builds:
- **Cheapest / fastest to make:** bridge base, ready 2028-05.
- **In-between:** bridge base + tray lasers, 2028-08.
- **Best-in-slot:** glass core, 2029-05.

Each build also comes in US-only, US + allies and global versions, plus abundant-materials and cost-capped versions.

**Headline best-in-slot build:**
- **14,598 TB/s per package** (after the 3 % derate)
- **16.8× Vera Rubin NVL72 per kW** at the rack, including vents
- about **$102–107 per TB/s** with US + allies sourcing

**US-only** costs about 1–46 % more and is about 10 months later (it waits for US-made HBM). **Global** sourcing saves only ~3 % and carries high export-control risk.

### 18.1 Spread table (fixed seeds; best row of the RNG-fixed and shape-merged runs)
`sims/best_spread.py` → `results/best_spread_rngfix.md`, `results/best_spread_merged.md`, `results/best_spread_final.md`.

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

**Honest reading:**
- **The shape knob helps the big builds** (Gen-2 Best T4: +2.0 %, 16.5 → 16.8×; Gen-1 Best T4: +6.0 %). It **hurts Gen-2 Value T3**: the GPU-level climb picks 12 wide hollow towers that the base's endpoint layer can't feed. Those rows keep the square-tower design. A proper base-aware shape re-check is pending (CORRECTIONS row 13).
- **Cheapest vs best:**
  - Best-in-slot gives 1.3–2.8× more rack speed per kW than cheapest (Gen-1 1.3–1.4×, Gen-2 1.9–2.8×).
  - It costs 12 months more and 18–24 points of package yield (glass panel, A).
  - **Cost-cap plan = In-between on the bridge base (B0opt):** 11.5×, $145–152 per TB/s, 87.3 % yield, ready 2028-08. The glass core moves to the next generation if it can't hit cost.

### 18.2 Lower versions (cut-downs) and rugged
**Lower versions:**
- The C (cut-down) and M (rugged / military) columns are in the table above.
- Small builds (from §22): edge card 27.6 TB/s; workstation 46.1 TB/s; 2-tower build 25.3–27.6 TB/s; Gen-2-near half build 163.2 TB/s.
- **A laptop build on today's memory does not fit 150 W** and needs smaller towers (< 2,048 bits). That size falls outside claim D1's lower bound (see BULLETPROOF-AUDIT §3).

**Latch-only retrofit:** a link energy of 0.22 pJ/b vs 0.267 ungated (Gen-1) and 0.16 vs 0.207 (ceiling).

**Rugged / space / military:** these use the M column, ceramic AlN / LTCC options (§16) and environment builds (§23).

### 18.3 Higher versions
The Gen-3 / Gen-4 projections are in §22.5. They are **projections, not proven**:
- Gen-3: 26.2–33.6×
- Gen-4: 37.7–43.5×
- If the new C6 cooling fails, Gen-3 on C5 cooling keeps −14 to −28 % (§25 F20).

### 18.4 Sourcing variants (project, 11:50 PM)
`sims/sourcing_variants.py`:
- `results/sourcing_variants_rngfix.md` (all rows)
- `results/sourcing_variants_merged.md` (rows where the merged run is used)

Key rows:

| Build | Variant | Rack COGS $M | $ per TB/s | × VR NVL72 per kW | Min yield | First unit | Supply risk (A) |
|---|---|---|---|---|---|---|---|
| Gen-2 Best-in-slot, Best T4 (merged) | US + allies | 10.47–10.97 | 102–107 | 16.6× | 63.8 % | 2029-05 | Medium (Taiwan packaging, Korean HBM, Japanese ABF / T-glass) |
| same | US-only (secrecy-capable) | 11.09–14.62 | 108–143 | 16.6× | 58.8–63.8 % | 2030-03 (40 months) | Low geopolitical, high schedule (10 US gaps) |
| same | Global | 10.16–10.86 | 99–106 | 16.6× | 63.8 % | 2029-05 | High (export controls; final assembly must stay US / allied) |
| same | Abundant, practical | 10.47–11.19 | 104–111 | 16.3× | 63.8 % | 2029-05 | Low-medium |
| same | Abundant, strict (later gen / fallback) | 10.47–11.19 | 142–151 | 12.0× | 63.8 % | 2029-05 | Lowest materials risk; costs 26 % per kW |
| Gen-2 In-between 1, Best T4 (**cost cap**) | US + allies | 10.32–10.82 | 145–152 | 11.5× | 87.3 % | 2028-08 | Medium |
| same | US-only | 11.44–15.09 | 161–212 | 11.5× | 82.3–87.3 % | 2030-03 | Low geopolitical, high schedule |

**Second check:**
- Rack $/TB/s scales with 1/(TB/s per kW), because the racks are power-limited (CORRECTIONS row 11).
- 16.6× vs 16.5× moves $/TB/s by ~1 %, as expected.

The sourcing table's × column has no vents, so it reads 16.6×; the spread table includes vents, so it reads 16.8×.

**Too costly → next generation:**
- The glass core moves to the next generation under the cost cap.
- The strict abundant variant is a later-generation / fallback option.
- Gen-3 C6 cooling waits on lab proof.

**Claim alternates:** each variant is a materials / sourcing embodiment in the spec. None of them changes the claims (§26.3 covers trade-secret vs patent for US-only process know-how).

### 18.5 Environment and manufacturing columns
- Per-place speed is in §23 (merged numbers from parallel-env-angles). The tier tables stay at the 30 °C baseline (MERGE-NOTES M2d).
- The manufacturing yield and cost effects per tier are in §26 (latch-BIST known-good-tile sorting: Gen-2 Best glass package yield 60–68 % → 66–78 %).
