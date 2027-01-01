## 17. Options checklist and missed items (project, 9:32 PM and 9:48 PM)

**In plain words:** we went back over everything from the first design days to now and checked that every option was tested or written down. The full list is in `OPTIONS-COVERAGE-CHECKLIST.md`, and the audit is in `MISSED-ITEMS-AUDIT.md`. Four items had been dropped, and they are now back.

### 17.1 Both rack builds again (16 sites and 12 sites)
`sims/upgrade_screen.py` → `results/upgrade_screen.json`, Gen-2 Best T4 on the glass base (B2), RNG-fixed models.

| Build | Endpoints | Delivered TB/s per package | After 3 % derate | Package kW | Packages per 1 MW rack | Rack TB/s per kW (derated) | × Vera Rubin NVL72 |
|---|---|---|---|---|---|---|---|
| **12 sites** (main build) | 20 µm, 50 % area | 15,286.3 | 14,827.7 | 83.54 | 7 | 103.8 | **16.8×** |
| 16 sites | 30 µm | 14,754.2 (17,834 built) | 14,311.6 | 96.88 | 6 | 85.8 | 13.9× |
| 20 or 24 sites | — | — | — | — | — | 71.6 | 11.6× |
| Bridge base (B0opt), 12 sites | — | 9,162.1 | — | — | — | — | 11.5× |
| Bridge base (B0opt), 16 sites | — | — | — | — | — | — | 10.1× |

**Honest reading:**
- **More sites lose.** The extra towers are built but not carried, because the endpoint layer caps them, and they add power.
- **12 sites with 20 µm endpoints is the best rack.** It beats the earlier 30 µm endpoint by 3.6 %.
- **Do not stack the two upgrades.** Adding the 5 % margin on top of 20 µm ("both" run) gave 14,991.4 TB/s at 81.96 kW (104.9 rack). That is lower than 20 µm alone, so the two upgrades do not add up.

### 17.2 LED instead of laser (alternate embodiment)
`sims/led_screen.py`. LED light is wider in colour and spreads more, so fewer colours fit and less light gets through (A, optimistic for LED).

| Design | Laser | LED, 8 colours, 5 % coupling | LED, 4 colours, 2 % |
|---|---|---|---|
| Gen-1 today | 101.4 TB/s | 82.9 (−18 %) | 36.9 (−64 %) |
| Gen-2 near | 6,374.4 | 960 (−85 %) | 499.2 (−92 %) |

**LED loses.** Keep it only as a claim alternate ("laser, LED or other light source"), because it would still work for small edge parts.

### 17.3 Where the prism sits (alternate embodiments)
`sims/location_screen.py`. Location is modelled only as a change in light loss (A).

| Case | Hybrid (current) | In the shaft only, +1 dB | In the shaft only, +4 dB | At the edge only, −1 dB | Inside the layer, −2 dB |
|---|---|---|---|---|---|
| Gen-2 ceiling | 14,352.4 | 14,499.8 (+1.0 %) | 14,893.1 (+3.8 %) | 14,155.8 (−1.4 %) | 13,860.9 (−3.4 %) |
| Gen-2 near | 6,374.4 | 6,451.2 | 6,604.8 | 6,297.6 | 6,220.8 |

- **Gen-1 today:** TB/s does not change; only power does.
- **Shaft-only:** looks better, but **only if** the transition loss really goes away. The model does **not** check whether the columns fit. The concept write-up (§17.8) says 375–480 shaft columns do **not** fit. So shaft-only is unproven.
- **Recommendation:** claim all three locations.

### 17.4 GB200 ratio fixes
`ceiling-v4/CEILING-v4.md` now uses Vera Rubin NVL72 ratios. The old GB200 figures are kept in brackets (for example S3 20.3× (28.6×)). The backup and the details are in `CORRECTIONS-LOG.md`. No other file had GB200 rack ratios.
