# Hand-off: acoustic / vacuum + radiator / environment / angle work (main job → parallel-env-angles job)

Written 16 Nov 2026,. PRIVATE. Nothing filed, sent or uploaded. The main job stopped work on these four items when the scope changed at 11:55 PM. Everything already done is listed here so nothing is lost. **The parallel job owns these items from now on.** The main job will not write to `parallel-env-angles/`. It will merge that job's MERGE-NOTES at the end, or leave a clear merge point.

All files are under `fresh-sim-2026-11-16/`. Models used: the RNG-fixed work copy `work-rngfix/prism-concept` (per-call fixed seeds in `verification/redesign.py`). The shape-merged copy is `work-merged/prism-concept`.

## Already logged as the ideas (decisions log, append-only, backups in)
- 10:40 / 10:42 PM: sound / vibration (`IDEA-PRISM-OPTICAL-STACK.md.pre-acoustic-log-20261116-224249`)
- 10:43 PM: vacuum (`...pre-vacuum-log-20261116-224406`)
- 10:44 PM: radiator (`...pre-radiator-log-20261116-224542`)
- 10:55 PM: place / climate (`...pre-environment-log-20261116-225603`)
- 11:08 PM: angles (`...pre-angle-log-*`)

The parallel job should **not** log these again.

## Checklist sections already written (`OPTIONS-COVERAGE-CHECKLIST.md`)
- §13 sound/vibration
- §14 vacuum
- §15 radiator
- §16 place/climate
- §17 angles

The parallel job may supersede these through its MERGE-NOTES. The main job will apply the changes, with a backup first.

## 1. Acoustic / vibration (complete first pass)
- **Script:** `sims/acoustic_screen.py` → `results/acoustic_screen.json/.out`. It uses `sims/vent_sim.py` with A["tau_valve"]["package"] at 0.2 → 0.05 → 0.005 s.
- **Piezo valves:**
  - Gen-2 Best, training: rack power −1.687 → −1.814 → −1.823 %. Inference: −1.064 → −1.216 %.
  - Value: −1.676 → −1.81 % (training) and −1.004 → −1.158 % (inference).
  - Guard 2.0 → 0.01 K. Margin stays at the 0.05 floor.
- **Synthetic jets:** 0.32–2.92 W/cm²; short by 26–231×.
- **T2 boost:** margin +2.1–4.4 % of budget at 1.6 W.
- **Piezo pump:** would need 119.4 L/min.
- **Acousto-optic:**
  - best 0.67 Gb/s (37–48× short), 746–1,493 pJ/b
  - TeO₂ 60 µm formula gives 9.4 ns vs G&H 14 ns
- **Brillouin storage:** 3.5–40 ns.
- **MEMS clock jitter:** 0.022 % of UI.
- **Vibration harvesting:** 4e-9 to 1.1e-7 of tray power.
- **Valve failures:** 0.061–0.307 per rack per year (7 valves); 0.403–2.015 (46 valves).
- **Draft report section:** `_draft/s20_acoustic.md` (verdicts, claim notes, prior art).
- **Prior art:**
  - US 2020/0049388 (piezo MEMS cooling driven by predicted heat — very close)
  - US 2012/0073788, US 2015/0104310, US 2016/0360606
  - ultrasonic boiling: US 12,010,816, US 2016/0286694, US 10,563,931, CN110487095B
  - acousto-optic: US 5,173,794, US 5,002,349, US 6,016,216, US 6,052,497
  - WO 2022/265796 A2

## 2. Vacuum + radiator (complete first pass)
- **Vacuum script:** `sims/vacuum_screen.py` → `results/vacuum_screen.json`.
  - Fresnel loss per face: glass 0.149 dB, SiN 0.512, Si 1.589.
  - Thermal break: air 650 W/m², aerogel 375, vacuum low-e 6.5, bare 208.9.
  - Space rows, TB/s per m² (Gen-2 ceiling): S0 95.3, S2 95.8, S3 104.0, S5 104.8, S6 82.4.
- **Radiator script:** `sims/radiator_screen.py` → `results/radiator_screen.json`.
  - Flux, ε 0.9: 656 / 1,107 / 1,437 W/m² at 25 / 60 / 80 °C.
  - Areas, Gen-2 ceiling S3 at 72.6 kW: 110.6 / 81.1 / 65.6 / 50.5 m² at 25 / 45 / 60 / 80 °C.
  - Areas, 1 MW rack: 1,523 / 1,117 / 903 / 696 m².
  - Predicted heat store: radiator −18.7 % (training) and −13.6 % (inference); PCM 19 / 13 kg per MW rack.
  - Variable emissivity needs ε 0.32–0.9.
  - Heat pump does not pay: 1.60 vs 1.52 m²/kW at 60 °C.
  - Earth vacuum case: ~225 W/m², ~560 m² per tray.
- **Draft report section:** `_draft/s21_vacuum.md`, including the invention verdict (hot-tolerant 95–105 °C towers are the top target).
- **Prior art:**
  - Boeing US 7,691,284, MPB US 7,761,053, US 2011/0111147, EclipseVED
  - Starcloud, Google Suncatcher, SpaceX AI1, NASA NVCT

## 3. Environment / climate (complete first pass)
- **Script:** `sims/env_screen.py` → `results/env_screen.json/.out`. It sweeps coolant inlet 15–55 °C on Gen-1 today, Gen-2 near and Gen-2 ceiling. Below 30 °C is extrapolated (A).
- **Gen-2 ceiling package results:**

| Environment | TB/s | Change | TB/s per kW | Cooling energy |
|---|---|---|---|---|
| Baseline (30 °C) | 14,352.4 | — | 141.05 | 2.5 % |
| Seawater / deep lake / fjord (15 °C) | 18,726.9 | +30 % | 144.85 | 1.5 % |
| Desert, no water (55 °C) | 7,176.2 | −50 % | 138.86 | — |
| Desert, chiller to 20 °C | 17,203.2 | — | 110.13 | ~24 % |
| Tropical (45 °C) | 10,076.2 | — | 140.78 | — |
| Temperate (40 °C) | 11,501.6 | — | 142.47 | — |
| Arctic | same as baseline | — | — | 2 % |
| 3,000 m altitude (35 °C) | 12,877.8 | — | — | 5.1 % fan |
| Space (45 °C loop) | 10,076.2 | — | 143.57 | — |

- **Pool:** 1 MW heats 1,000 m³ by 0.86 K/h. Use it as a thermal store, not a sink.
- **Underground:**
  - dry rock: ~20 W/m² long-term (A), i.e. ~50,000 m² of wall per MW
  - boreholes: ~20 km per MW at 50 W/m (A)
- **Draft report section:** `_draft/s23_environment.md` (per-place best picks table, claim notes).
- **Precedents:** Microsoft Natick (PUE 1.07, 1/8 failure rate, dry N₂), Lefdal Mine (PUE 1.08–1.15), HiCloud Hainan (PUE ~1.1).

## 4. Angles (complete first pass)
- **Script:** `sims/angle_screen.py` → `results/angle_screen.json/.out`.
- **Prism TIR, 5 µm beam (±3.3° spread):**
  - glass 45° in air: 0.58 dB per turn
  - glass with coolant / oxide / underfill behind: the turn fails
  - Si faces: 0 dB with any backing
  - LN: 0 dB, except 0.84 dB at 45° with underfill
  - SiN with oxide at 45°: 4.65 dB
  - 2 × 67.5° glass turn: 0 dB in air, 0.015 dB with n 1.29 coolant, 2.1 dB with water
  - mirror coat: 0.02–0.09 dB
- **Loss → TB/s:** −1.4 % per dB at Gen-2 ceiling; Gen-1 today unaffected.
- **Cooling strength → TB/s:** +5 % cooling gives +4.1 % TB/s (Gen-2 ceiling).
- **Oval pins:** 0° attack angle gives ~1.36× (crude; needs CFD). ±10° keeps ≥96 % of best.
- **Beam entry tolerance:** ±1.6–3.8° for 0.5 dB.
- **Detector incidence:** flat to 20°.
- **Murray branch angle:** 37.5°.
- **Louvers:** 0° best; 45° costs +2.8 % IT.
- **Space radiator:** edge-on to the Sun; ±10° costs +2.7–7.1 % area. Keep panels flat: a 120° fold costs +8.5 % area.
- **Draft report section:** `_draft/s24_angles.md` (best angle / tolerance table, claim ranges).

## What the main job keeps and how it will merge
- The main report will carry §20 (acoustic), §21 (vacuum/radiator), §23 (environment) and §24 (angles) **from these drafts as a first pass**, each marked "superseded by the parallel-env-angles job where its MERGE-NOTES differ".
- **Merge point:** `parallel-env-angles/MERGE-NOTES.md`.
  - If it exists at the main job's final step, it will be applied with backups.
  - If not, report §27 will say "merge pending".
- **Fallback F1 (prism turn) and F19 (radiator) in report §25** reuse numbers from items 2 and 4.
