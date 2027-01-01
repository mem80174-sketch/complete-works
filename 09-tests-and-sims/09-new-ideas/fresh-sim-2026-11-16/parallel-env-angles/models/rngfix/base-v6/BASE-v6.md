# Base v6: base, board, tray and rack built with the methods (16 Nov 2026, private)

CONFIDENTIAL. the project. Not filed, not published, not a legal opinion. Nothing sent or paid for. No existing file was edited: this folder is new. No patent drawings were made. Only quick web checks were done; the full prior-art search comes later.

**the requests (verbatim, logged in `../../IDEA-PRISM-OPTICAL-STACK.md`):**
- 4:17 PM: *"[logB-4142]"*
- 4:20 PM: *"!!!"*
- 4:21 PM: *"Yes all 4 including rack"*
- 5:11 PM ([card@1609]"*

**What is the and what is added.**
- **the methods:**
  - TwinPath: value-dependent short/long optical paths, with the common value on the short path.
  - HoldGate: a latch that holds until the value changes.
  - Laser gating driven by the latch: light only on a change.
  - Activity signals from the latch driving power and cooling.
- **Everything else is an implementation option or an assumption.** This includes glass cores, endpoint tiles, pitches, power chains, fibre counts and loop temperatures. Each is labelled `A:` in `sims/base_v6.py`.

**Files:**
- Model: `sims/base_v6.py` (reuses the gpu-v5 → ceiling-v4 → v3 models read-only).
- Charts: `sims/figs_v6.py`.
- Results: `results/base_cells.json`, `results/board_tray_rack.json`, `results/base_v6.log`.
- Charts: `figs/figB1-base-package-TBs.png`, `figs/figB2-energy-per-bit.png`, `figs/figB3-base-embodiments.png`, `figs/figB4-rack-levers.png`, `figs/figB5-combination-tiers.png`.
- Choices pass (16 Nov 2026): `sims/base_v6.py <variant>` (7 variants), `sims/rack_builds_v6.py`, `sims/check_choices.py`, `sims/interference_v6.py`, `sims/system_check_v6.py`, `sims/doc_tables_v6.py`. Results: `results/variants/`, `results/choices_summary.json`, `results/rack_builds.json`, `results/interference_v6.json`, `results/system_check_v6.json`, `results/doc_blocks.json`. First-pass results kept in `results/pre-choices/`.
- Backups: (before base-v6) (before the choices pass).
- Runtime: about 3 minutes per variant; all 7 run in parallel in about 7 minutes. Checks and charts take about 2 minutes.

**Brand names, for reference only:** Foundholt (LLC) and Wardlyte (chip) are tentative. They are **never** to be used in patent text, which keeps descriptive terms.

## Changes from choices (16 Nov 2026, 5:23–)

**the final choices (verbatim entries in `../../IDEA-PRISM-OPTICAL-STACK.md`; the 5:28 PM final set replaces the 5:25/5:26 PM entries).** Every choice is written as **all listed embodiments**, with one preferred version. The sims run the preferred version; the alternatives are embodiment rows with numbers where the model supports them.

| # | Choice | Embodiments (all claimed) | Preferred (run in the sims) |
|---|---|---|---|
| 1 | Base material | (a) glass core + silicon light tiles + glass waveguides; (b) one large silicon light interposer; (c) bridge-based interposer (CoWoS-L class) + light bridges | (a) glass core |
| 2 | Short/long paths (TwinPath) | (a) every base lane; (b) inside the endpoint tiles; (c) both: the short/long paths start on the base lane and continue inside the tile to the latch | (c) both |
| 3 | Latch (HoldGate) placement | (a) receiving end only; (b) both ends of each lane; (c) a hub tile that also sends the activity signal to power and cooling | **(c) hub tile on receiving-end latches** (project, 6:18 PM) |
| 4 | Light for boards and trays | (a) rack shared laser shelf only; (b) a laser per tray; (c) tray lasers with the rack shelf as backup | (c) tray + shelf backup |
| 5 | Links outside the package | (a) the methods over fibre everywhere; (b) package-only, with standard optics outside | (a) fibre everywhere |
| 6 | What the rack latch signal controls | (L1) coolant + power; (L2) L1 + energy storage + grid smoothing; (L3) L2 + light routing + job placement | (L3) |

project also asked (5:41 PM) for a check that the light does not interfere with itself, and (5:42 PM) for a whole-system check of every embodiment. Both are new sections below.

**Key numbers, before → after (Private line; all are engineering estimates, not measurements):**

| Item | Before choices | After choices (preferred) | Source |
|---|---|---|---|
| Base hop energy, today → ceiling (gated) | 0.211 → 0.151 pJ/b | **0.22 → 0.16 pJ/b** | `link_pJ`. Up because the long path (+0.2 dB) and the in-tile path (+0.3 dB) are now charged on the laser |
| Package TB/s, Gen-2 T4 Best | 13,025.3 | **13,623.8** (+4.6 %) | 16 sites instead of 12. The no-hub variant gets the same, so this gain comes from this pass's model fixes (start-point search, endpoint power on carried traffic), not from a choice |
| Package TB/s, Gen-1 T4 Best | 4,939.8 | **4,939.8** | unchanged |
| Package TB/s, Gen-2 T1 Edge | 53.0 | **55.3** | same in the no-hub variant: from this pass's model fixes, not from a choice |
| Other package cells | — | unchanged or +0.9 % | §1.3 table |
| Rack TB/s per kW, Gen-1 T3 / Gen-2 T3 (227 kW, same budget as NVL72) | 25.5 / 84.0 | **25.5 / 84.0** (unfloored 26.6 / 87.4) | whole packages only (floor); see §4.2 |
| × Vera Rubin NVL72 per kW | 4.1–4.8× (Gen-1), 13.6–16.9× (Gen-2) | **4.1–4.8× (Gen-1), 13.6–16.9× (Gen-2)** | §4.2 (no derate; the Combination tiers apply a 3 % link-protection derate, e.g. 16.9× → 16.4×) |
| Light interference | not checked | **all 486 embodiment combinations pass** after 9 mitigations; preferred total crosstalk penalty 0.35–0.38 dB (target ≤ 1.0 dB) | §Light interference check |
| Whole-system check | not checked | **all checks pass after fixes, except the large silicon interposer's yield (open)**; 46 items can only be proven in a lab demo | §Whole-system check |

**Choices that were NOT optimal in the sims (and why):**
1. **Latch at both ends (3b)** loses up to 23 % package TB/s at Gen-2 ceiling cells. The extra 0.005 pJ/b pushes the endpoint layer over its 1.0 W/mm² heat limit, so fewer lanes fit. It stays as an embodiment; its real value is stuck-lane detection and lane remap, which suits the Military line.
2. **The hub tile (3c)** adds nothing to package TB/s against receiving-end-only (3a); the two are within 0.0 % in every cell. Its value is the activity signal: lower power droop (1.5 % vs 3.0 %), the predictive margin cut, and everything in choice 6.
3. **Tray + shelf backup (4c)** is about 0.0–0.6 % *behind* tray-only (4b) in rack TB/s per kW (unfloored), because the warm backup shelf costs about 2 % extra laser power (assumption). In return, tray outage on a laser failure drops from 0.35 h per tray-year to about zero (assumed MTBF and swap time). project kept 4c as preferred (6:18 PM).
4. **The maximum package build is not the best rack build at Gen-2 T4 Best.** The 16-site package (13,623.8 TB/s, 83.0 kW) gives 95.4 TB/s per kW at the rack. The 12-site build (13,025.3 TB/s, 71.34 kW) gives 104.2. project (6:18 PM): list both. The rack table uses the 12-site build; the package table shows the 16-site maximum.
5. **L1 (coolant + power) and L2 (storage + grid) are each below 2 %** at rack level (+0.3 to +0.8 % and +1.9 to +2.1 %; assumptions). L3 adds +0.9 to +3.0 %. They are kept because they cost almost nothing, and the main value of L1/L2 is power quality and grid limits, not TB/s.

**Fixes to my own model found in this pass:**
- The base-hop laser watts (GPU ↔ around-tower traffic) were **never charged** anywhere. They are now added to the off-package laser load (0.01–4.8 kW per package).
- Endpoint power was charged on all around-tower traffic, even when the endpoint layer could carry only part of it. It is now charged on carried traffic only.
- The package loop could crash when its start point failed the power cap (seen with the new variants). It now tries each endpoint option for the start point, and the cap refit runs up to 10 iterations instead of 4.
- The package loop could keep towers whose traffic the endpoint layer cannot carry (powered but not delivered). A trim step now keeps the fewest sites that hold ≥98 % of the result.
- No stale cells: every table in this file is generated from `results/*.json` by `sims/doc_tables_v6.py`. C < M < P holds in all 12 cells for all 7 variants.

## 0. Mistake found and fixed (in my own earlier model)

The v3/v4 `ev` result cache did not include GPU watts in its key. gpu-v5 therefore reused stale package watts in some cells:
- T1 Gen-1 Value was **understated**: 16.1 TB/s, which rechecks to 18.4.
- T2 Gen-2 Value: 179.7 rechecks to 188.9.
- T4 Gen-1 Value used T3's GPU watts.

base-v6 clears the cache for every cell. The "v5 recheck" column below is the corrected value. gpu-v5 files are not edited; this note is the record.

## 1. THE BASE (interposer + package substrate)

### 1.1 Design

**the choice (5:23 PM):** all three bases are embodiments. B2 below (glass core) is the preferred one and is what the sims run. The silicon light interposer and the bridge-based interposer with light bridges are embodiment rows in §1.4.

1. **Core.** A glass core substrate with through-glass vias (TGVs) for power and signal.
   - Glass CTE is tunable to about 3–10 ppm/K, against silicon's 2.6.
   - Glass is flat and comes in panel sizes (510 × 515 mm).
2. **Light in the base.**
   - Ion-exchange glass waveguides carry the light: Corning measured 0.034 dB/cm, stable for 5 years at 85 °C.
   - A light route of 10–15 cm across the package loses only about 0.3–0.5 dB. Tower sites therefore no longer have to touch the GPU edge, which removes the electrical 2 mm reach limit.
3. **the methods on every base lane (GPU ↔ tower):**
   - **TwinPath-coded lanes.** Each lane's 0/1 takes a short or long route, with the common value on the short route. **the choice (5:28 PM):** on every base lane AND inside the endpoint tiles. In the preferred version, the two paths continue from the base lane into the tile and end at the latch, so the tile has no receive-then-re-drive stage.
   - **HoldGate latch at the receiving endpoint.** It holds the last value, so the lane sends nothing while data repeats. **the choice (5:24 PM):** all three placements are embodiments: receiving end only; both ends of each lane; and a hub tile that also sends the activity signal to power and cooling.
   - **Laser gating driven by the latch.** The comb light for a lane is gated off while its latch holds.
   - **The latch-change count is used as a live activity signal.** It feeds the base's voltage regulators and coolant valves, which is claim group F carried down to the package.
4. **Endpoint tiles (implementation option).** Small, known-good-tested silicon-photonic tiles (about 50 mm² each) sit under the GPU and memory dies. They hold the modulators and receivers, the HoldGate latches and the clocking.
   - Pitch is 40 µm today, 30 µm near-term and 20 µm at the ceiling.
   - They take 15–50 % of the GPU underside. The rest stays for power bumps.
5. **Power.**
   - 800 V DC to the board, then 800→12 V next to the package. NVIDIA describes a 64:1 LLC stage next to the GPU.
   - An integrated voltage regulator (IVR) is built into the base, 12 V → core. TSMC's AI IVR shows 5× vertical power density against a board PMIC.
   - At T4 ceiling power, a 0.8 V lateral feed would need about 4–5 A/mm² across the package. With 12 V into the base IVR that drops about 15×. For scale, Lightmatter demonstrated >2.5 A/mm² through TSVs.
6. **Cooling.**
   - Microchannels in the silicon tiles and the bottom-side cold plate give two-sided cooling. This is modelled crudely as a −4 °C inlet equivalent (assumption).
   - Glass itself conducts heat poorly (about 1 W/m·K), so the heat path runs through copper TGV thermal vias and the silicon tiles, not the glass.
   - Reference: TSMC IMC-Si handled 3.2 W/mm² over a 2 kW load.
7. **Comb-laser fibre attach** at the base edge, from the rack or tray comb shelf. Glass co-packaged-optics coupling is about 0.5–0.65 dB, against the 1.5 dB used in ceiling-v4. This is modelled as +0.5 dB of link margin.
8. **Warpage.** Outside measurements show 30–40 % lower warpage with glass (OSAT data, ECTC 2026), and Intel claims about 50 % less pattern distortion. The model does not compute warpage. Laser-to-waveguide alignment under warpage is a **risk to test**.

### 1.2 Base core options (sourced reference numbers; estimates labelled)

| Option | Reach | Energy per bit, GPU↔memory hop | Size | Yield | Notes |
|---|---|---|---|---|---|
| **B0 standard CoWoS-L** (silicon bridges + RDL + organic substrate) | ~2 mm (UCIe-A) | HBM IO ~0.9 pJ/b measured (HBM3); UCIe-A 0.29 pJ/b measured on CoWoS | 5.5× reticle now, 12 HBM; 9.5× in 2027 (120×150 mm substrate); >14× and 24 HBM5E by 2029 | >98 % (TSMC claim) | Sites must touch the GPU edge. Per-site cap about 14.5 TB/s (11 mm edge × 1.317 TB/s/mm, UCIe-A top spec) |
| B1 one large silicon photonic interposer (Passage-class) | >100 mm | Lightmatter 2.3 pJ/b incl. laser (56G SerDes) | 4,000 mm² | **Est. about 13 %** raw (assumed D0 0.05/cm²) before stitch/redundancy repair | Proven product class. Big active silicon is costly |
| **B2 glass core + small Si photonic endpoint tiles + glass waveguides (recommended)** | 100–150 mm | **project hop, est. 0.22 pJ/b today → 0.16 pJ/b at the ceiling, gated** (0.267 → 0.207 ungated; choices pass) | Panel-scale, larger than 120×150 mm | Glass 75–85 % (industry view, not disclosed) × KGD tiles (est. 97.5 % each, screened before attach) | Cheapest big area; glass is still in qualification (Absolics samples Q1 2026) |

**How the project hop estimate is built** (`link_pJ`, all assumptions):

| Part | pJ/b |
|---|---|
| TX path-select | 0.05 |
| HoldGate latch | 0.005 |
| Forwarded clock | 0.03 → 0.01 |
| Ring/EAM tuning on a locked comb grid | 0.05 → 0.01 |
| Laser (see below) | 0.132 at the wall, before gating (was 0.118 before the long-path and in-tile losses were charged) |

The laser figure comes from:
- An 8.54 dB budget: attach 0.6, 10 cm waveguide 0.34, 2 vertical couplers 1.6, path-select 1.5, mux/demux 2.0, margin 2.0, plus the long path 0.2 and the in-tile path 0.3 (both assumptions, added in the choices pass).
- Latch input of −10 dBm at 18 Gb/s.
- A 30 % WPE comb shelf.

Gating at 50 % bursty activity removes about a third of the laser energy.

**Plain comparison:** about **5.5–7.5× less energy per bit** than today's electrical HBM IO path (1.2 pJ/b), and about **10–19× less** than published optical interposers (Lightmatter 2.3, Celestial 3.1 pJ/b). It is roughly equal to the best electrical die-to-die link (UCIe-A 0.29), but with **50–75× the reach**. These are estimates; the latch and lanes are unproven.

### 1.3 Ceiling simulation (fix–check loop)

**How the loop worked.**
- The towers come from the gpu-v5 cells, rechecked.
- The base check makes all traffic from the towers around the GPU fit through the GPU-side endpoint tiles (lanes = area ÷ pitch² × lane rate).
- The endpoint watts count inside the package cap, and the endpoint layer is held to ≤1.0 W/mm² (assumption).
- Fuse-binning (implementation option): Commercial gets 80 % of endpoints, Military 90 % with 20 % spare lanes as extra area, Private 100 %.
- Moves tried:
  - Glass attach (+0.5 dB).
  - Two-sided base cooling (−4 °C equivalent).
  - More sites, up to T1 4, T2 8, T3 16, T4 24.
  - Endpoint pitch and area.
  - Choices pass: the hub-tile activity signal allows the predictive margin cut (15 → 10 %, the ceiling-v4 S2 assumption). This is offered only when the hub tile is present.
- A move was kept only if it added ≥2 %. The loop then trimmed to the fewest sites (choices pass) and the smallest endpoint area keeping ≥98 % of the result.

**Package memory TB/s, Private line, preferred embodiment** (Commercial < Military < Private holds in all 12 cells; generated from `results/base_cells.json`):

| Cell | Standard base (same towers, electrical) | Before choices (base-v6 first pass) | **After choices (preferred)** | Change | Package kW | Endpoint pitch / area | Sites (around + top) | C / M / P delivered |
|---|---|---|---|---|---|---|---|---|
| Gen-1 Value T1 Edge | 14.7 | 16.1 | **16.1** | +0.0 % | 0.56 | 40 µm / 15 % | 2 + 0 | 10.2 / 13.1 / 16.1 |
| Gen-1 Value T2 Workstation | 45.4 | 50.7 | **50.7** | +0.0 % | 1.9 | 40 µm / 15 % | 4 + 0 | 36.9 / 43.5 / 50.7 |
| Gen-1 Value T3 Datacentre | 273.8 | 304.1 | **304.1** | +0.0 % | 7.9 | 40 µm / 15 % | 12 + 12 | 147.5 / 217.6 / 304.1 |
| Gen-1 Value T4 Hyperscale | 304.1 | 456.2 | **456.2** | +0.0 % | 11.89 | 40 µm / 15 % | 24 + 12 | 258.0 / 348.2 / 456.2 |
| Gen-1 Middle T4 Hyperscale | 666.3 | 1,036.8 | **1,036.8** | +0.0 % | 24.95 | 40 µm / 15 % | 12 + 12 | 563.2 / 765.4 / 1,036.8 |
| Gen-1 Best T4 Hyperscale | 1,746.7 | 4,939.8 | **4,939.8** | +0.0 % | 113.23 | 30 µm / 25 % | 24 + 12 | 3,060.3 / 4,013.7 / 4,939.8 |
| Gen-2 Value T1 Edge | 21.8 | 53.0 | **55.3** | +4.3 % | 0.59 | 30 µm / 15 % | 2 + 0 | 45.1 / 50.0 / 55.3 |
| Gen-2 Value T2 Workstation | 46.8 | 175.1 | **175.1** | +0.0 % | 1.98 | 30 µm / 15 % | 8 + 0 | 139.3 / 156.7 / 175.1 |
| Gen-2 Value T3 Datacentre | 721.5 | 1,271.8 | **1,271.8** | +0.0 % | 7.98 | 30 µm / 25 % | 12 + 12 | 720.9 / 979.2 / 1,271.8 |
| Gen-2 Value T4 Hyperscale | 1,051.7 | 1,903.1 | **1,903.1** | +0.0 % | 12.0 | 40 µm / 25 % | 16 + 12 | 1,033.5 / 1,461.2 / 1,903.1 |
| Gen-2 Middle T4 Hyperscale | 2,273.5 | 4,224.0 | **4,262.4** | +0.9 % | 24.99 | 40 µm / 35 % | 12 + 12 | 2,154.0 / 3,106.6 / 4,262.4 |
| Gen-2 Best T4 Hyperscale | 6,686.5 | 13,025.3 | **13,623.8** | +4.6 % | 82.89 | 30 µm / 50 % | 16 + 12 | 7,108.1 / 10,055.0 / 13,623.8 |

**What this shows.**

1. **Against a standard base, with the same towers, v6 delivers 1.1–2.8× at Gen-1 and 1.8–3.7× at Gen-2.**
   - The electrical base caps each site at about 14.5 TB/s and only allows sites that touch the GPU edge.
   - For **Gen-1 Value at T1–T3, a standard CoWoS base is nearly enough** (within about 10–20 %). The optical base pays off from Gen-1 T4 and in every Gen-2 cell.
2. **base-v6 is sometimes slightly below v5** (Gen-1 Value T1 Edge -12 %, Gen-2 Value T1 Edge -8 %, Gen-2 Value T2 Workstation -10 %, Gen-2 Value T3 Datacentre -2 %, Gen-2 Middle T4 Hyperscale -3 %). This is an **honest correction**: v5 assumed the GPU-side receive end cost nothing. v6 charges 11 W–1.4 kW of endpoint power inside the cap.
3. **New ceiling limit: the GPU underside.** At Gen-2 T4 Best, the around towers push 8.7 PB/s toward the GPU; the endpoint layer carries 7.1 PB/s of it (30 µm endpoints over 50 % of a 3,200 mm² underside, 1424 W, 0.89 W/mm²). Endpoint pitch and area, together with package power, are the base's binding limit.
4. **More sites only help where power is not capped:** T4 Value and T4 Best at Gen-1, T2 and T4 Value at Gen-2, and Gen-2 T4 Best (16 sites). At T1–T3 the package cap mostly binds first. One build per tier still holds at T1–T3.

### 1.4 Embodiment rows for choices 1–3 (package TB/s, Private line; each column is a full fix–check run)

All three columns in each table use the same towers and the same loop. Only the named choice changes. **Bold = preferred.** Assumptions per embodiment are in `sims/base_v6.py` (`BASEV`, `REDRIVE`, `TILE_PS`, `TILE_dB`, `LONG_dB`, `HUB_W`) and §9.

**Choice 1, base material** (`figs/figB3-base-embodiments.png`):

| Cell | Glass core + light tiles (PREFERRED) | One large silicon light interposer | CoWoS-L + light bridges |
|---|---|---|---|
| Gen-1 Value T1 Edge | **16.1** | 16.1 | 16.1 |
| Gen-1 Value T2 Workstation | **50.7** | 50.7 | 50.7 |
| Gen-1 Value T3 Datacentre | **304.1** | 304.1 | 304.1 |
| Gen-1 Value T4 Hyperscale | **456.2** | 354.8 | 354.8 |
| Gen-1 Middle T4 Hyperscale | **1,036.8** | 1,036.8 | 1,036.8 |
| Gen-1 Best T4 Hyperscale | **4,939.8** | 3,779.8 | 3,670.0 |
| Gen-2 Value T1 Edge | **55.3** | 55.3 | 42.2 |
| Gen-2 Value T2 Workstation | **175.1** | 165.9 | 158.2 |
| Gen-2 Value T3 Datacentre | **1,271.8** | 1,271.8 | 973.4 |
| Gen-2 Value T4 Hyperscale | **1,903.1** | 1,852.4 | 1,852.4 |
| Gen-2 Middle T4 Hyperscale | **4,262.4** | 4,224.0 | 3,107.1 |
| Gen-2 Best T4 Hyperscale | **13,623.8** | 11,490.4 | 8,646.0 |

- The glass core is best or tied in every cell. The silicon light interposer is -23 to 0 % against it (assumed 16-site limit, higher routing loss). The bridge-based interposer with light bridges is -37 to 0 % (edge-band tiles only, no base microchannels).
- At Gen-1 Value T1–T3 all three bases tie. This is where the bridge-based interposer is the fastest licence, because GPU makers keep their existing packages.

**Choice 2, where the short/long paths run:**

| Cell | Every lane AND inside tiles (PREFERRED) | Every lane only | Inside tiles only |
|---|---|---|---|
| Gen-1 Value T1 Edge | **16.1** | 16.1 | 16.1 |
| Gen-1 Value T2 Workstation | **50.7** | 50.7 | 50.7 |
| Gen-1 Value T3 Datacentre | **304.1** | 304.1 | 304.1 |
| Gen-1 Value T4 Hyperscale | **456.2** | 456.2 | 456.2 |
| Gen-1 Middle T4 Hyperscale | **1,036.8** | 1,030.4 | 1,024.0 |
| Gen-1 Best T4 Hyperscale | **4,939.8** | 4,939.8 | 3,842.0 |
| Gen-2 Value T1 Edge | **55.3** | 53.0 | 53.0 |
| Gen-2 Value T2 Workstation | **175.1** | 170.5 | 165.9 |
| Gen-2 Value T3 Datacentre | **1,271.8** | 1,244.2 | 1,216.5 |
| Gen-2 Value T4 Hyperscale | **1,903.1** | 1,852.4 | 1,824.8 |
| Gen-2 Middle T4 Hyperscale | **4,262.4** | 4,185.6 | 2,131.2 |
| Gen-2 Best T4 Hyperscale | **13,623.8** | 10,512.7 | 6,512.7 |

- **Both (preferred) is best or tied in every cell.** Lane-only is -23 to 0 %; it needs a receive-then-re-drive stage on the tile (assumed 0.02 pJ/b). Tile-only is -52 to 0 %; it needs a second path-select inside the tile (0.05 pJ/b). Both push the endpoint layer over its heat limit at the ceiling. the pick is confirmed optimal under these assumptions.

**Choice 3, latch placement:**

| Cell | Receiving-end latches + hub tile (sim preferred) | Receiving end only | Both ends of each lane |
|---|---|---|---|
| Gen-1 Value T1 Edge | **16.1** | 16.1 | 16.1 |
| Gen-1 Value T2 Workstation | **50.7** | 50.7 | 50.7 |
| Gen-1 Value T3 Datacentre | **304.1** | 304.1 | 304.1 |
| Gen-1 Value T4 Hyperscale | **456.2** | 456.2 | 456.2 |
| Gen-1 Middle T4 Hyperscale | **1,036.8** | 1,036.8 | 1,036.8 |
| Gen-1 Best T4 Hyperscale | **4,939.8** | 4,939.8 | 4,939.8 |
| Gen-2 Value T1 Edge | **55.3** | 55.3 | 55.3 |
| Gen-2 Value T2 Workstation | **175.1** | 175.1 | 175.1 |
| Gen-2 Value T3 Datacentre | **1,271.8** | 1,271.8 | 1,244.2 |
| Gen-2 Value T4 Hyperscale | **1,903.1** | 1,903.1 | 1,852.4 |
| Gen-2 Middle T4 Hyperscale | **4,262.4** | 4,262.4 | 4,224.0 |
| Gen-2 Best T4 Hyperscale | **13,623.8** | 13,623.8 | 10,512.7 |

- Receiving end only: +0.0 to +0.0 % against the hub version (equal). Both ends: -23 to 0 %, from the extra transmit-side latch energy at the heat limit.

**Base hop energy by embodiment (pJ/b, gated; `results/base_cells.json` → `link_embodiments`).** Hub = receiving-end latches plus hub tile, so it equals `rx` per bit; the hub tile's 0.5–2 W is charged per package.

| Base | Short/long paths | Latch | pJ/b today | pJ/b ceiling |
|---|---|---|---|---|
| B2 | lane | rx | 0.234 | 0.174 |
| B2 | lane | both | 0.239 | 0.179 |
| B2 | tile | rx | 0.266 | 0.206 |
| B2 | tile | both | 0.271 | 0.211 |
| B2 | lane+tile | rx | 0.22 | 0.16 |
| B2 | lane+tile | both | 0.225 | 0.165 |
| B1 | lane | rx | 0.44 | 0.38 |
| B1 | lane | both | 0.445 | 0.385 |
| B1 | tile | rx | 0.476 | 0.416 |
| B1 | tile | both | 0.481 | 0.421 |
| B1 | lane+tile | rx | 0.44 | 0.38 |
| B1 | lane+tile | both | 0.445 | 0.385 |
| B0opt | lane | rx | 0.268 | 0.208 |
| B0opt | lane | both | 0.273 | 0.213 |
| B0opt | tile | rx | 0.301 | 0.241 |
| B0opt | tile | both | 0.306 | 0.246 |
| B0opt | lane+tile | rx | 0.256 | 0.196 |
| B0opt | lane+tile | both | 0.261 | 0.201 |

## 2. THE BOARD / ACCELERATOR MODULE (the package mounts on it)

### 2.1 Design (implementation options, except where marked as the)

1. **Power.**
   - 800 V DC enters the board, then a 64:1 LLC brings it to 12 V beside the package. NVIDIA reports this single stage is more efficient and uses 26 % less area than multi-stage.
   - The base IVR then takes 12 V to core.
   - Modelled chain: 97.5 % × 91 % × 1 % I²R ≈ **87.8 %**, against **85.1 %** for today's 54 V → 12 V → VRM path. Both are assumptions.
   - The OCP OAM v2.0 module (170 × 102 mm, 48/54 V, about 1 kW) cannot carry T3/T4 packages of 8–113 kW. A new high-voltage module class is needed.
2. **the methods on board links.** Package-to-package and package-to-switch links are **TwinPath-coded fibre lanes with HoldGate receivers and latch-gated laser**, so each link sends light only on change and has no DSP. **the choice (5:28 PM):** both embodiments. (a) The lanes over fibre everywhere (preferred, modelled). (b) Package-only: the lanes inside the package, standard co-packaged optics outside (modelled as the always-on CPO row).
   - Estimate: 1.0 pJ/b active today, 0.8 near-term, 0.6 at the ceiling. When a lane is held, it idles at about 10 % of active power.
   - At 40 % average link use, that is **about 1.0–1.15 pJ per useful bit**, against **14 pJ per useful bit** for always-on co-packaged optics. The CPO figure is NVIDIA's 5.6 pJ/b at 40 % use.
3. **Fibre I/O.** Detachable fibre arrays at the base edge:
   - 256 fibres today (the Lightmatter M1000 count), 512 near-term, 1,024 at the ceiling.
   - 32–64 comb colours × 18–32 Gb/s per fibre.
4. **Cooling.** Board coolant manifold. Valves and pump speed are driven ahead of time by the HoldGate change-rate signal (claim F logic, now at board level). Flow at a 10 K rise is 0.8 L/min (T1) to 162 L/min (Gen-1 T4 Best).

### 2.2 Board results (Private line, from `results/board_tray_rack.json`)

| Cell | Network wanted (16 % of memory) | Fibre limit | Network power: always-on CPO → gated fibre lanes | Off-package laser (tower + base hop) |
|---|---|---|---|---|
| Gen-1 Value T3 Datacentre | 47.5 TB/s | 18.4 | 2.06 → **0.17 kW** | 1.67 kW |
| Gen-1 Middle T4 Hyperscale | 162.0 TB/s | 102.4 | 11.47 → **0.75 kW** | 3.43 kW |
| Gen-2 Value T3 Datacentre | 198.7 TB/s | 102.4 | 11.47 → **0.75 kW** | 4.51 kW |
| Gen-2 Best T4 Hyperscale | 2,128.7 TB/s | 262.1 | 29.36 → **1.45 kW** | 32.8 kW |

- The off-package laser column now includes the base-hop laser, which was missing before the choices pass.

**Findings.**
- Gated links cut board network power about **12–20×**. This is the biggest new win above the package.
- **The board's fibre count is the new wall.** At T3/T4 the network can only be about 2–10 % of memory bandwidth, not Rubin's 16 %. Getting past it needs more fibres per board, more colours, or memory-heavy workloads that need less network. This is flagged rather than assumed away.

## 3. THE SERVER TRAY / NODE

### 3.1 Design (implementation options)

1. **Tray layout.**
   - **T3:** 4 packages + 2 CPUs per tray, as in GB200-class trays. About 44 kW per tray.
   - **T4 Value:** 2 packages per tray (about 33 kW).
   - **T4 Middle/Best:** 1 package per blade, 33–145 kW per package. This is beyond any tray shipping today and needs a blade with its own manifold.
2. **Optical midplane.** It carries the TwinPath/HoldGate fibre lanes between boards and to the switch blades, in place of the PCB midplane in Vera Rubin.
3. **Tray comb laser (option) or rack comb shelf.**
   - A comb laser per tray saves about 0.8 dB of shelf-to-tray fibre and connector loss. Modelled: −17 % laser power.
   - **the choice (5:28 PM):** all three are embodiments: (a) rack shelf only; (b) a laser per tray; (c) tray lasers with the rack shelf as backup (preferred). In (c), a break-before-make optical switch moves a tray onto shelf light when its laser fails. The latches hold their values during the switch gap, and link replay covers any change in the gap.
4. **Two loops.** Private and top-tier boards run on the 30 °C loop; Commercial and heat-reuse trays on 45 °C. This is consistent with ceiling-v4.
5. **Tray controller** sums the HoldGate change rates of all boards into one load forecast for the tray. It drives pump speed, valve position and 12 V converter phase-shedding.

**Tray result (choice 4 embodiment rows, rack TB/s per kW, unfloored; full table in §4.2):**
- Tray-only beats shelf-only by about 1.3–5.2 % (largest at Gen-2, where lasers are a bigger share).
- Tray + shelf backup (preferred) is 0.0–0.6 % behind tray-only on power. It costs about 2 % more laser power (assumption: warm standby shelf).
- Availability (assumptions: laser MTBF 100,000 h, 4 h swap, shelf N+1 with 8+1 modules):
  - Shelf only: 0.000252 whole-rack outages per year.
  - Tray only: 0.35 h of outage per tray-year.
  - Tray + backup: about 4e-08 h per tray-year, with 0.0876 switch-overs per tray-year.

## 4. THE RACK (upgrade pass over ceiling-v4; ceiling-v4 not edited)

### 4.1 Design

This builds on ceiling-v4's rack: 800 V DC, the comb-laser shelf, 30/45 °C loops, and predictive coolant and power control from the latch signal (claim group F). New items:

1. **Optical scale-up spine.** The same gated TwinPath/HoldGate fibre lanes run tray to switch to tray. Because they are optical, the scale-up domain can span racks, unlike the roughly 2 m copper spine.
2. **Base IVR + 800 V chain.**
3. **Light source (choice 4):** tray lasers with the rack shelf as backup (preferred); shelf-only and tray-only are embodiments.
4. **Rack HoldGate activity bus (choice 6, all three levels as embodiments; L3 preferred).** The summed latch-change rate becomes a rack load forecast. Uses:
   - Size and steer the rack energy storage. Vera Rubin NVL72 carries 20× the prior energy storage to smooth power swings.
   - Smooth the swings the grid sees.
   - Pre-position coolant flow.
   - Route light to the lanes about to change, and place jobs where the latches are changing (L3).

   Choices pass: these are now modelled with stated assumptions. L1 cuts pump/CDU/fan overhead from 3 % to 2.5 %. L2 lets the same grid feed carry 3 % more average load, minus 1 % storage round-trip loss. L3 cuts shared laser power by 10 % and lifts average link use from 40 % to 45 %. None of these are measured; each is shown separately in §4.2 so it can be zeroed.

### 4.2 Rack fix–check loop

**Method.**
- Choices pass: the preferred levers are all on (800 V, base IVR, fibre links, tray + shelf backup, L3). Each lever's step is shown in `figs/figB4-rack-levers.png` and `results/board_tray_rack.json` → `loop`. Steps under 2 % are flagged rather than dropped, because they are the chosen embodiments.
- Packages per rack = floor(rack kW × chain ÷ per-package wall kW).
- Per-package wall power counts: package + base endpoints + network + off-package laser (tower + base hop) + CPU share (0.3 kW per CPU, A) + pumps/CDU (3 %, or 2.5 % with L1, A).
- 'Unfloored' = the same ratio without rounding down to whole packages. It shows small levers that the floor hides.
- Rack budgets: **T3 = 227 kW** (the Vera Rubin NVL72 MaxP rating) and **T4 = 1 MW** (800 V DC class).

| Cell (Private) | Before choices: TB/s per kW | S0 (54 V, package-only links, shelf, no signal) | **After choices: preferred, TB/s per kW** (unfloored) | Packages per rack | Rack memory TB/s | **× Vera Rubin NVL72 per kW** (6.2) |
|---|---|---|---|---|---|---|
| Gen-1 Value T3 Datacentre | 25.5 | 18.8 | **25.5** (26.6) | 19 | 5,778 | **4.1×** |
| Gen-1 Value T4 Hyperscale | 25.5 | 20.1 | **26.5** (26.5) | 58 | 26,460 | **4.3×** |
| Gen-1 Middle T4 Hyperscale | 29.0 | 18.7 | **29.0** (29.9) | 28 | 29,030 | **4.7×** |
| Gen-1 Best T4 Hyperscale | 29.6 | 19.8 | **29.6** (32.3) | 6 | 29,639 | **4.8×** |
| Gen-2 Value T3 Datacentre | 84.0 | 39.2 | **84.0** (87.4) | 15 | 19,077 | **13.6×** |
| Gen-2 Value T4 Hyperscale | 85.6 | 47.6 | **87.5** (88.5) | 46 | 87,543 | **14.2×** |
| Gen-2 Middle T4 Hyperscale | 97.2 | 63.9 | **98.0** (99.4) | 23 | 98,035 | **15.9×** |
| Gen-2 Best T4 Hyperscale (rack-optimal build: 12 sites) | 104.2 | 68.1 | **104.2** (114.9) | 8 | 104,202 | **16.9×** |

**Embodiment rows for choices 4–6** (rack TB/s per kW, unfloored; every other lever at its preferred setting. The Gen-2 T4 Best row uses the 16-site package build):

| Cell | Light: shelf only | Light: tray only | **Light: tray + shelf backup (PREFERRED)** | Links: package-only, standard optics outside | **Links: methods over fibre (PREFERRED)** | Signal: none | L1 coolant+power | L2 +storage/grid | **L3 +routing/jobs (PREFERRED)** |
|---|---|---|---|---|---|---|---|---|---|
| Gen-1 Value T3 Datacentre | 26.0 | 26.6 | **26.6** | 22.7 | **26.6** | 25.6 | 25.7 | 26.2 | **26.6** |
| Gen-1 Value T4 Hyperscale | 26.0 | 26.6 | **26.5** | 23.9 | **26.5** | 25.5 | 25.7 | 26.2 | **26.5** |
| Gen-1 Middle T4 Hyperscale | 29.4 | 29.9 | **29.9** | 22.7 | **29.9** | 28.9 | 29.0 | 29.6 | **29.9** |
| Gen-1 Best T4 Hyperscale | 31.9 | 32.3 | **32.3** | 27.2 | **32.3** | 31.2 | 31.4 | 32.0 | **32.3** |
| Gen-2 Value T3 Datacentre | 83.6 | 87.9 | **87.4** | 49.9 | **87.4** | 82.9 | 83.3 | 84.9 | **87.4** |
| Gen-2 Value T4 Hyperscale | 84.5 | 88.9 | **88.5** | 58.7 | **88.5** | 83.9 | 84.3 | 85.9 | **88.5** |
| Gen-2 Middle T4 Hyperscale | 95.0 | 99.9 | **99.4** | 79.2 | **99.4** | 94.3 | 94.8 | 96.6 | **99.4** |
| Gen-2 Best T4 Hyperscale | 100.3 | 104.5 | **104.0** | 85.4 | **104.0** | 99.2 | 99.7 | 101.7 | **104.0** |

**Which lever does what** (step sizes from the lever ladder, unfloored):
- **the lanes over fibre (choice 5a) are the largest rack lever**, at +13 to +78 %. The package-only alternative (5b) is -43 to -10 % against it.
- 800 V DC: +5.6 to +6.0 %. Base IVR: +2.0 to +2.4 %.
- Tray lasers + shelf backup (choice 4c): +1.3 to +5.1 %.
- Latch signal (choice 6): L1 +0.3 to +0.8 %; L2 +1.9 to +2.1 %; L3 +0.9 to +3.0 % (all assumptions).

**Honest notes.**
- These figures sit **below ceiling-v4's 117 TB/s per kW** for Gen-2. The reason is that v6 now charges network, CPUs, base endpoints, pumps and whole-package packing, where v4 assumed a flat 85 % of power reaches memory. v6 is the more realistic figure.
- **Compute per rack falls as packages grow.** A 1 MW T4 Best rack holds only 6–8 packages, against 72 GPUs in NVL72. At Gen-2 T4 Best, the rack-optimal build is 12 sites (8 packages), not the 16-site package maximum (7 packages). Buyers pick a balanced build (T3/T4 Value, 15–56 packages per rack) or a memory/inference-appliance build (T4 Best).
- Per-rack memory bandwidth is 5,778–104,202 TB/s, against 1,400 TB/s for NVL72 (Vera Rubin).

## 5. Lines and tiers (4 per line: Edge, Workstation, Datacentre, Hyperscale; Commercial < Military < Private)

- **Commercial:** lowest. 80 % of endpoints fuse-enabled, 45 °C loop and heat reuse, rack-shelf laser (embodiment 4a) or tray lasers (4b).
- **Private:** best. 100 % of endpoints, 30 °C loop, tray lasers with rack-shelf backup (4c), latch signal at L3, 1,024 fibres at the ceiling.
- **Military (separate application, general only):** between the two.
  - 90 % of endpoints plus 20 % spare lanes as extra area. HoldGate lane-remap moves traffic around a failed lane. Latches at both ends (3b) suit this line: the transmit-side read-back finds stuck lanes.
  - Tray lasers with shelf backup (4c) for fail-operational light.
  - +5 % thermal margin and +5 °C coolant, as in all earlier work.
  - **General use classes (project, 5:11 PM):** rugged, vehicle, shipboard, airborne and unmanned uses.
  - Ruggedising options at board, tray and rack level, all general:
    - Sealed conduction-cooled or closed-loop liquid boards.
    - Shock- and vibration-rated fibre attach with redundant fibres.
    - Wide-input DC power with hold-up storage sized from the HoldGate forecast.
    - Extended temperature range.
    - Conformal coating.
    - Tamper-evident optical paths.
    - Fail-operational lane remap.
  - **No named platforms or weapons.** Kept in the separate outline (`lawyer-package/v3/07-MILITARY-OUTLINE-v3.md` is not edited; this list is to be merged later with the OK).
- **Order check:** C < M < P holds in delivered TB/s in all 12 package cells (`order_ok: true`).
- **One build per tier at T1–T3; three builds (Value/Middle/Best) only at T4.** This is unchanged from v5 and confirmed again.

## 6. What is new, and prior-art risk (quick check only, 16 Nov 2026)

**Known, so not ours to claim alone:**
- Optical interposers: Lightmatter Passage M1000/L200; Celestial AI / Marvell Photonic Fabric and OMIB optical bridge in CoWoS.
- Glass core substrates with TGVs: Intel, Absolics.
- Glass substrates with optical waveguides: Intel at ECTC 2026; Corning ion-exchange waveguides and its glass co-packaged-optics platform.
- TSMC COUPE silicon photonics, IVR and IMC-Si / direct-to-silicon cooling.
- NVIDIA 800 V DC with a 64:1 LLC; Vera Rubin's liquid-cooled busbar and energy storage.
- Co-packaged optics switches.
- Laser/transceiver gating by link presence: US 2012/0020675 pulsed transceiver with latch on link presence. Intel US 8,712,236, optical-link power management.
- Adaptive laser power control in photonic networks-on-chip: EcoLaser (Demir and Hardavellas, ISLPED 2014, doi 10.1145/2627369.2627620) turns on-chip photonic data-channel lasers off when idle, with hysteresis. Identified from public bibliographic/abstract pages in `../../searches/PRIOR-ART-AND-TM-2026-11-16.md` (H-3); PDF not downloaded.
- Transition-only optical links with a hold flip-flop: US4497068A (Eaton, expired; pulse-width coding, searches file G-7) and US4236256A (Bell Labs, expired; transition-encoded receiver driving an SR flip-flop, `../CHECK-2026-11-16.md` C2). In both, the light carries transitions; neither keeps the lane dark because a latch holds an unchanged value, and neither uses path length or a change count.
- Optical data latch as a device: US7787719B1 (Sandia, active; searches file G-8).

**Likely new combinations** (claim support to be checked by counsel and in the full search):
1. A package base whose optical lanes carry **value-dependent short/long-path (TwinPath) coding** between GPU and memory, with the more common value on the shorter, lower-loss path.
2. **HoldGate latches at base endpoints** that hold the last value. The **laser for that lane is gated off while the latch holds**, and the **latch-change count is used as the activity signal** for the base IVR and coolant control.
3. The same TwinPath/HoldGate/gated lanes **reused at board, tray and rack levels.** One lane format runs from memory to the spine, with idle-off on every hop.
4. **Rack and tray load forecasting from summed latch-change rates**, used to size and steer energy storage, power ramp and coolant pre-positioning.
5. Fuse-binned endpoint counts with spare-lane remap by HoldGate, giving the Commercial/Military/Private lines.
6. (Choices pass) Short/long paths that **start on the base lane and continue inside the endpoint tile to a two-input latch** (short path sets, long path resets). There is no receive-then-re-drive stage and no optical re-merge, which also removes same-wavelength interference between the two paths.
7. (Choices pass) **Tray laser with a shared shelf backup**, where the lane latches hold their values through the break-before-make switch-over.
8. (Choices pass) **Light routing and job placement driven by the summed latch-change signal**, in a nested control ladder (regulator → light routing → storage → coolant → pumps → grid → jobs).

**Risk level:**
- **High** for any claim on an optical or glass interposer alone. That is crowded.
- **Medium** for gating optics by activity.
- **Lower** where claims require the TwinPath coding or the hold-until-change latch driving the gating and the power/cooling signals.

Keep the claims tied to the methods.

**Folded in from `../../searches/PRIOR-ART-AND-TM-2026-11-16.md` (final recheck, 16 Nov 2026).** That pass found the following five combinations **not found** in the records it opened ("not found here", not "does not exist"; a professional search may find closer art):
1. Classical data value coded by short vs long optical path, more frequent value on the shorter, lower-loss path, on a processor-to-memory package lane (and reused at board, tray, rack).
2. That path coding with the two paths ending at the set and reset inputs of a hold latch, with no optical re-merge and no receive-and-re-drive stage.
3. The lane's light gated off for as long as that latch holds an unchanged value (not gating on link presence, FIFO empty or network idle).
4. The count or rate of those latch changes used as the feed-forward signal for power, cooling, storage, grid ramp, light routing and job placement, as a nested ladder.
5. A per-tray laser with a rack-shelf backup, break-before-make switch-over, and lane latches holding their values through the switch-over.

These map to items 1, 6, 2, 4/8 and 7 above. §7 carries the matching counsel note.

## 7. Suggested claim groups (suggestions only, for counsel; project must understand and approve each)

Plain technical terms only. No brand or trade names (product or company names) are used in any claim text. Every embodiment is listed explicitly. "Value-dependent path lane" = a lane in which a first data value travels over a first optical path and a second value over a longer second optical path. "Hold latch" = a latch that holds the last received value until a different value arrives.

**G (base / package substrate):**
- G1. A package substrate or interposer comprising optical lanes between a processor site and memory sites, wherein each lane routes a first data value over a first optical path and a second data value over a longer second optical path, the more frequent value on the first path.
- G2. G1, wherein the first and second optical paths extend from the substrate into an endpoint tile and terminate at a hold latch in the tile, without an intermediate receive-and-re-drive stage.
  - G2a. The paths terminate at separate set and reset inputs of the latch, so the two paths are not optically re-combined.
- G3. G1 or G2, wherein a hold latch holds the last received value until a different value arrives, and the light for that lane is gated off while the latch holds.
- G4. Latch placement embodiments, each claimed:
  - (a) a hold latch at the receiving end of each lane;
  - (b) hold latches at both ends of each lane, the transmit-side latch providing read-back for stuck-lane detection and spare-lane remap;
  - (c) a hub tile that counts latch changes from a group of lanes and outputs an activity signal to a substrate-integrated voltage regulator and/or a coolant valve.
- G5. Substrate embodiments, each claimed:
  - (a) a glass core with through-glass vias, glass optical waveguides and silicon light tiles (preferred);
  - (b) a single large silicon light interposer;
  - (c) a bridge-based interposer with silicon bridges in an organic substrate, in which some or all bridges are light bridges carrying the G1 lanes.
- G6. Path placement embodiments, each claimed: (a) the G1 paths on every substrate lane; (b) the G1 paths inside the endpoint tiles only; (c) both, continuous from lane into tile (preferred).
- G7. Dependents covering:
  - memory sites not adjacent to the processor edge;
  - fuse-binned endpoint counts and spare-lane remap;
  - two-sided microchannel cooling;
  - fibre attach from an off-package comb source;
  - the predictive margin reduction enabled by the activity signal;
  - interference controls: absorber-terminated unused path ports; neighbouring lanes on alternate comb wavelengths; a dedicated activity-signal wavelength outside the data comb; detector shields between latch photodiodes.

**H (board/module):**
- H1. An accelerator board whose off-package links use the G1/G3 lane format over fibre, with no retiming DSP, and idle-off when latches hold (preferred embodiment).
- H1-alt. An accelerator board in which only the in-package links use the G1/G3 lane format and the off-package links use standard optics (alternative embodiment).
- H2. A board power path (high-voltage DC → intermediate → substrate-integrated regulator) controlled ahead of time by the latch-change signal.
- H3. A board coolant manifold whose valves are driven by the same signal.

**I (tray/node):**
- I1. A tray in which several boards share an optical midplane carrying G1/G3 lanes.
- I2. Light source embodiments, each claimed:
  - (a) a shared rack light shelf only;
  - (b) a light source per tray;
  - (c) a light source per tray with the rack shelf as backup through a break-before-make optical switch, the lane latches holding their values during switch-over (preferred).
- I3. A tray controller that sums board latch-change rates into a load forecast for pumps, valves and converter phase-shedding.

**J (rack additions, extending F; F-v2):**
- J1. A rack scale-up fabric of G1/G3 gated lanes spanning trays and racks.
- J2. Uses of the summed latch-change signal, each claimed as a level:
  - (L1) coolant and power control;
  - (L2) L1 plus energy-storage sizing and dispatch and grid ramp smoothing;
  - (L3) L2 plus routing light to lanes forecast to change, and placing jobs where latches are changing (preferred).
- J3. J2, wherein the control loops are nested with each outer loop at least five times slower than the loop inside it, and job placement has hysteresis and a move-rate limit.
- J4. Assigning loop temperature by product line (30 °C Private / 45 °C heat-reuse Commercial).

**Product-use embodiments to list explicitly** (one row each; breadth for nothing extra):
- Edge module (T1), workstation card (T2), datacentre package/tray (T3), and hyperscale package/blade (T4: Value, Middle, Best).
- Each with each base (G5 a/b/c), each path placement (G6 a/b/c), each latch placement (G4 a/b/c), each light source (I2 a/b/c), each link type (H1 / H1-alt) and each signal level (J2 L1/L2/L3).
- An organic substrate with embedded glass waveguide strips (an extra base variant).
- Memory-appliance / inference build (T4 Best) and balanced compute build (T3/T4 Value).
- Rugged/vehicle/shipboard/airborne/unmanned variants, general only, in the separate Military application.

**Counsel note on narrowing (from the prior-art pass; suggestions only, not claim text):**
- Do not make a glass-core interposer, photonic tiles, GPU-to-memory optical waveguides, optical latches, idle-off lasers, redundant/shared lasers or workload-aware power/cooling the independent hook; each is crowded standing alone (see §6).
- Tie independent claims to the five not-found combinations in §6: G1; G2/G2a; G3 worded as "light off while the hold latch holds an unchanged value" (this is what separates it from the transition-only art US4497068A and US4236256A, where light marks each transition); G4(c)/J2 with the activity signal defined as the summed latch-change rate of the gated lanes; and I2(c) with the latches holding values through the break-before-make switch-over.
- Make H1 depend on or incorporate G1 and G3; make I1/I3 and J1–J3 depend on the G1/G3 lanes and the latch-change signal.
- Keep G4(a)(b)(c), G5(a)(b)(c), G6(a)(b)(c), I2(a)(b) and H1-alt as listed embodiments, not as the only inventive hook.
- J2 level L2 (storage and grid ramp) had only a preliminary review in the search; counsel should search generic data-centre storage/grid art. MEMSYS 2019 (Werner et al.) and US12019354B2 (time-bin converter, not opened) are flagged for counsel.

## 8. DECISIONS (answered by project, 16 Nov 2026; verbatim in `../../IDEA-PRISM-OPTICAL-STACK.md`)

- Q1 base: all three (5:23 PM, "?"), glass core preferred (5:28 PM final set).
- Q2 short/long paths: every lane AND inside the endpoint tiles (5:25 PM, confirmed at 5:28 PM).
- Q3 latch: all three placements (5:24 PM, "Latch do all 3").
- Q4 light: all three, tray lasers + rack shelf backup preferred (5:28 PM final set).
- Q5 links: both, the methods over fibre preferred (5:28 PM final set).
- Q6 rack signal: all three levels, L3 preferred (5:28 PM final set).
- 5:41 PM: check that the light does not interfere with itself (done; see the light interference check below).
- 5:42 PM: whole-system check of every embodiment (done; see the whole-system check below).

**the answers to the four open points (16 Nov 2026):**
1. Preferred latch: **receiving-end latches with the hub tile**. Both-ends and receiving-end-only stay as embodiments.
2. Light: **tray lasers with the rack shelf as backup stays preferred**. Shelf-only and tray-only stay as embodiments.
3. Gen-2 T4 Best: **list BOTH** the 16-site package maximum (13,623.8 TB/s raw) and the 12-site rack-best build (13,025.3 TB/s raw, 16.9× NVL72 per kW raw).
4. One large silicon light interposer: **claim breadth only**, not a product tier.

**Standing rule (6:13 PM):** whenever project picks "all", every option is claimed AND the combinations are optimized into tiers. See the combination tiers section.

**Open for project (tiers and cost, 16 Nov 2026):**
1. ANSWERED 6:46 PM: the cheapest tier is offered in BOTH latch versions, receiving-end only and receiving-end + hub tile.
2. ANSWERED 6:46 PM: all three pricing models are planned (match the reference rack's $/kW; share of the bandwidth advantage; licence only), and one is picked per buyer.
3. Glass at 1.0 and 1.3 per mm² was re-run (6:46 PM request) and the tiers did not change (see the glass cost sensitivity section). Still to confirm or replace with quotes: the subsystem share (20 % of rack COGS), the capacity allocations, and the per-buyer pricing mapping.
4. Counsel items (not to be sent without the say-so): technology licensing and deemed-export questions; HBM licence-exception fit; how the 16 Nov 2026 BIS rule affects any Singapore/Malaysia assembly or test.

## Combination tiers (the standing rule, 6:13 PM; the answers of 6:18 PM applied)

Script `sims/tiers_v6.py` → `results/tiers_v6.json` (tiers, frontier, beaters) and `results/tiers_all_rows.json` (all 972 rows). Chart: `figs/figB5-combination-tiers.png`.

**Scope.** All 486 combinations (3 bases × 3 path placements × 3 latch placements × 3 light sources × 2 link types × 3 signal levels) for Gen-1 and for Gen-2, so 972 rows. Every combination stays claimed as an embodiment (claim groups G–J); the tiers only rank them as products.

**Method.**
- Package TB/s comes from the saved fix-check runs for all 27 package combinations (base × paths × latch). The 7 that were already run were reused unchanged; the other 20 were run with the same `base_v6.py`.
- Rack TB/s per kW is recomputed for every light × links × signal choice with `base_v6.rack`.
- Each row is scored per Gen by the geometric mean over that Gen's cells: package TB/s (all T1–T4 cells) and unfloored rack TB/s per kW (T3, T4 cells).
- The **3 % link-protection derate** (FEC + CRC-64 + replay + refresh) is applied to every TB/s figure here.
- **C<M<P is required** in every cell; a combination that breaks it in any cell is not a product tier.
- Product-tier screens: (1) C<M<P holds; (2) the large silicon interposer is claim breadth only (project, 6:18 PM); (3) package yield ≥ 50 % (A: cost screen); (4) light must survive one laser failure, so tray-only light is out (project kept tray + rack backup as preferred, 6:18 PM); (5) above the cheapest tier, core droop must keep ≥ 1 point of guard band below the 3 % limit (A). Only the hub tile does that (1.5 % vs 3.0 %, `results/system_check_v6.json`, LAB).
- BEST-IN-SLOT = highest package TB/s, then highest rack TB/s per kW, then the hub latch (the preferred latch), then lowest cost, then fewest months. CHEAPEST/FASTEST = fewest months to first unit, then lowest cost per TB/s.
- In-between tiers: take the Pareto frontier on (package TB/s, rack TB/s per kW, cost, months), pick the best combination at each distinct months value, and keep a rung only if it is ≥ 5 % better than the rung below.
- Cost, yield and months are **relative indices from stated assumptions (A:)** (listed in `tiers_v6.json` → `assumptions`), not quotes.

### Gen-1: 216 combinations pass screens 1–4; 72 also pass the droop guard band; Pareto frontier = 11

| Tier | Combination | Package TB/s (geo-mean, derated) | Rack TB/s per kW (geo-mean, unfloored / floored) | T3 × NVL72 per kW | T4 Best × NVL72 per kW | Min yield (A) | Cost per TB/s index (A) | Months to first unit (A) |
|---|---|---|---|---|---|---|---|---|
| **Cheapest / fastest-to-make** | bridge-based interposer + light bridges; paths every lane AND inside tiles; latch receiving end only; rack laser shelf; package only, standard optics outside; signal L1 | 255.6 | 21.02 / 20.21 | 3.2 | 3.5 | 86.0 % | 56.38 | 18 |
| **In-between 1** | bridge-based interposer + light bridges; paths every lane AND inside tiles; latch receiving end + hub tile; tray lasers + rack-shelf backup; methods over fibre; signal L3 | 255.6 | 27.37 / 26.39 | 4.0 | 4.6 | 85.6 % | 57.67 | 21 |
| **BEST-IN-SLOT** | glass-core base; paths every lane AND inside tiles; latch receiving end + hub tile; tray lasers + rack-shelf backup; methods over fibre; signal L3 | 280.1 | 27.86 / 26.77 | 4.0 | 4.7 | 65.1 % | 47.07 | 30 |

Cell detail (derated; floored = whole packages only):

| Tier | Cell | Package TB/s | Rack TB/s per kW | Packages per rack | Yield (A) | Cost index per package (A) |
|---|---|---|---|---|---|---|
| Cheapest / fastest-to-make | Value T1 Edge | 15.6 | — | — | 96.5 % | 1,843 |
| Cheapest / fastest-to-make | Value T2 Workstation | 49.2 | — | — | 94.6 % | 5,682 |
| Cheapest / fastest-to-make | Value T3 Datacentre | 295.0 | 19.5 | 15 | 90.0 % | 21,711 |
| Cheapest / fastest-to-make | Value T4 Hyperscale | 344.2 | 20.0 | 58 | 86.0 % | 34,055 |
| Cheapest / fastest-to-make | Middle T4 Hyperscale | 1,005.7 | 20.1 | 20 | 87.8 % | 33,379 |
| Cheapest / fastest-to-make | Best T4 Hyperscale | 3,559.9 | 21.3 | 6 | 86.0 % | 34,696 |
| In-between 1 | Value T1 Edge | 15.6 | — | — | 96.1 % | 1,886 |
| In-between 1 | Value T2 Workstation | 49.2 | — | — | 94.1 % | 5,745 |
| In-between 1 | Value T3 Datacentre | 295.0 | 24.7 | 19 | 89.5 % | 22,290 |
| In-between 1 | Value T4 Hyperscale | 344.2 | 24.4 | 71 | 85.6 % | 34,943 |
| In-between 1 | Middle T4 Hyperscale | 1,005.7 | 28.1 | 28 | 87.3 % | 34,233 |
| In-between 1 | Best T4 Hyperscale | 3,559.9 | 28.5 | 8 | 85.6 % | 35,541 |
| BEST-IN-SLOT | Value T1 Edge | 15.6 | — | — | 78.4 % | 1,668 |
| BEST-IN-SLOT | Value T2 Workstation | 49.2 | — | — | 76.9 % | 5,030 |
| BEST-IN-SLOT | Value T3 Datacentre | 295.0 | 24.7 | 19 | 73.1 % | 19,372 |
| BEST-IN-SLOT | Value T4 Hyperscale | 442.5 | 25.7 | 58 | 67.1 % | 32,025 |
| BEST-IN-SLOT | Middle T4 Hyperscale | 1,005.7 | 28.1 | 28 | 71.3 % | 29,702 |
| BEST-IN-SLOT | Best T4 Hyperscale | 4,791.6 | 28.7 | 6 | 65.1 % | 33,981 |

**Why nothing feasible beats Gen-1 BEST-IN-SLOT.** Every combination within 0.05 % of best (or above it) on either metric:

| Combination | Package TB/s | Rack TB/s per kW (unfloored) | Why it is not the best product |
|---|---|---|---|
| glass-core; paths lane+tile; latch both; light tray; links fibre_gated; signal L3 | 280.1 | 27.89 | single laser failure takes a tray down |
| glass-core; paths lane+tile; latch hub; light tray; links fibre_gated; signal L3 | 280.1 | 27.89 | single laser failure takes a tray down |

- No feasible combination has higher package TB/s. Every combination that ties on package TB/s and is ahead on rack TB/s per kW fails a screen: either one laser failure takes a tray down, or droop sits at the limit with no guard band. The margins are small (≤ 0.1 % rack TB/s per kW).
- Within the model, the package knobs are already at their fix-check optimum in every cell: endpoint pitch and area, sites, hub margin, glass attach and two-sided cooling. So no feasible move is left inside the 486-combination space. Anything beyond that needs lab data (items marked LAB) or a new embodiment.

### Gen-2: 180 combinations pass screens 1–4; 60 also pass the droop guard band; Pareto frontier = 11

| Tier | Combination | Package TB/s (geo-mean, derated) | Rack TB/s per kW (geo-mean, unfloored / floored) | T3 × NVL72 per kW | T4 Best × NVL72 per kW | Min yield (A) | Cost per TB/s index (A) | Months to first unit (A) |
|---|---|---|---|---|---|---|---|---|
| **Cheapest / fastest-to-make** | bridge-based interposer + light bridges; paths every lane AND inside tiles; latch receiving end only; rack laser shelf; package only, standard optics outside; signal L1 | 803.6 | 45.44 / 43.02 | 4.7 | 8.2 | 87.8 % | 17.94 | 18 |
| **In-between 1** | bridge-based interposer + light bridges; paths every lane AND inside tiles; latch receiving end + hub tile; tray lasers + rack-shelf backup; methods over fibre; signal L3 | 803.6 | 72.20 / 69.62 | 10.1 | 10.9 | 87.3 % | 18.35 | 21 |
| **BEST-IN-SLOT** | glass-core base; paths every lane AND inside tiles; latch receiving end + hub tile; tray lasers + rack-shelf backup; methods over fibre; signal L3 | 1021.1 | 91.73 / 88.32 | 13.2 | 15.0 | 62.6 % | 13.46 | 30 |

Cell detail (derated; floored = whole packages only):

| Tier | Cell | Package TB/s | Rack TB/s per kW | Packages per rack | Yield (A) | Cost index per package (A) |
|---|---|---|---|---|---|---|
| Cheapest / fastest-to-make | Value T1 Edge | 40.9 | — | — | 96.5 % | 1,843 |
| Cheapest / fastest-to-make | Value T2 Workstation | 153.5 | — | — | 94.6 % | 5,682 |
| Cheapest / fastest-to-make | Value T3 Datacentre | 944.2 | 29.1 | 7 | 90.0 % | 21,931 |
| Cheapest / fastest-to-make | Value T4 Hyperscale | 1,796.8 | 48.5 | 27 | 87.8 % | 33,534 |
| Cheapest / fastest-to-make | Middle T4 Hyperscale | 3,013.9 | 48.2 | 16 | 87.8 % | 33,766 |
| Cheapest / fastest-to-make | Best T4 Hyperscale | 8,386.6 | 50.3 | 6 | 87.8 % | 34,557 |
| In-between 1 | Value T1 Edge | 40.9 | — | — | 96.1 % | 1,886 |
| In-between 1 | Value T2 Workstation | 153.5 | — | — | 94.1 % | 5,745 |
| In-between 1 | Value T3 Datacentre | 944.2 | 62.4 | 15 | 89.5 % | 22,487 |
| In-between 1 | Value T4 Hyperscale | 1,796.8 | 80.9 | 45 | 87.3 % | 34,387 |
| In-between 1 | Middle T4 Hyperscale | 3,013.9 | 69.4 | 23 | 87.3 % | 34,641 |
| In-between 1 | Best T4 Hyperscale | 8,386.6 | 67.1 | 8 | 87.3 % | 35,430 |
| BEST-IN-SLOT | Value T1 Edge | 53.6 | — | — | 78.4 % | 1,668 |
| BEST-IN-SLOT | Value T2 Workstation | 169.8 | — | — | 75.3 % | 5,307 |
| BEST-IN-SLOT | Value T3 Datacentre | 1,233.6 | 81.5 | 15 | 72.0 % | 19,988 |
| BEST-IN-SLOT | Value T4 Hyperscale | 1,846.0 | 84.9 | 46 | 67.8 % | 31,849 |
| BEST-IN-SLOT | Middle T4 Hyperscale | 4,134.5 | 95.1 | 23 | 66.8 % | 32,741 |
| BEST-IN-SLOT | Best T4 Hyperscale | 13,215.1 | 92.5 | 7 | 62.6 % | 36,522 |

**Why nothing feasible beats Gen-2 BEST-IN-SLOT.** Every combination within 0.05 % of best (or above it) on either metric:

| Combination | Package TB/s | Rack TB/s per kW (unfloored) | Why it is not the best product |
|---|---|---|---|
| glass-core; paths lane+tile; latch rx; light tray; links fibre_gated; signal L3 | 1021.1 | 92.67 | single laser failure takes a tray down |
| glass-core; paths lane+tile; latch rx; light tray+backup; links fibre_gated; signal L3 | 1021.1 | 92.23 | core droop 3.0 % = 3.0 % limit, no guard band (A: >= 1.0 pt needed above the cheapest tier) |
| glass-core; paths lane+tile; latch hub; light tray; links fibre_gated; signal L3 | 1021.1 | 92.19 | single laser failure takes a tray down |

- No feasible combination has higher package TB/s. Every combination that ties on package TB/s and is ahead on rack TB/s per kW fails a screen: either one laser failure takes a tray down, or droop sits at the limit with no guard band. The margins are small (≤ 1.0 % rack TB/s per kW).
- Within the model, the package knobs are already at their fix-check optimum in every cell: endpoint pitch and area, sites, hub margin, glass attach and two-sided cooling. So no feasible move is left inside the 486-combination space. Anything beyond that needs lab data (items marked LAB) or a new embodiment.

**Gen-2 T4 Best, BEST-IN-SLOT combination: BOTH builds listed (project, 6:18 PM)**

| Build | Sites | Package TB/s (derated) | Package kW | Packages per 1 MW rack | Rack TB/s per kW (floored) | × NVL72 per kW | C<M<P |
|---|---|---|---|---|---|---|---|
| 16-site package maximum | 16 | 13,215.1 | 82.89 | 7 | 92.5 | 15.0× | yes |
| 12-site rack-best | 12 | 12,634.5 | 71.32 | 8 | 101.1 | 16.4× | yes |

- Cheapest / fastest-to-make: the bridge-based interposer's fix-check optimum is already 12 sites, so its 16- and 12-site builds are the same: 8,386.6 TB/s, 50.3 TB/s per kW floored (8.2×), 6 packages.

- In-between 1: the bridge-based interposer's fix-check optimum is already 12 sites, so its 16- and 12-site builds are the same: 8,386.6 TB/s, 67.1 TB/s per kW floored (10.9×), 8 packages.

**What "cheapest" means here.** Under the cost assumptions, glass costs less per mm² than an organic base with silicon bridges (A: 0.7 vs 1.0). That makes BEST-IN-SLOT also the lowest cost per TB/s and, in most cells, per package. The cheapest/fastest tier's real advantages are: first units 12 months sooner (18 vs 30 months, A); it runs on processes in volume today; package yield is 86–88 % vs 63–65 % (A); and it does not depend on glass-core supply, which is not yet in volume (see the supply section). At glass 1.0 or 1.3 per mm² the tiers stay the same, but best-in-slot loses its cost-per-TB/s lead (see the glass cost sensitivity section).

**Why three tiers.**
- The frontier has 11 points per Gen, but they fall on only three months values: 18, 21 and 30. Each rung is ≥ 5 % better than the one below.
- 18 → 21 months adds the preferred light, links and signal (tray + backup, fibre, L3), plus the hub tile.
- 21 → 30 months is the base change from bridge interposer to glass core, which is the main jump in package TB/s.
- A fourth rung would have to sit between them on time, and no combination does. Rungs closer than 5 % are left as embodiment alternatives.

**Second-method checks.**
- Package TB/s was rebuilt by hand from built, around, cap and heat in every cell of every combination. Maximum deviation: 9.9e-06.
- Rack TB/s per kW was rebuilt from per-package wall power without calling `rack`, and compared unfloored. Maximum deviation: 0.42 %.
- Floored values can differ by one whole package on rounding. That is why the earlier floored comparison showed up to 7.6 %; per-package wall power agrees within 0.1 %.

**the 6:18 PM answers, as applied.**
- The hub tile is the preferred latch, and it is in every tier above the cheapest.
- Tray + rack-shelf backup is the preferred light, and tray-only is excluded from product tiers.
- Both Gen-2 T4 Best builds are listed above.
- The large silicon interposer is claimed for breadth only and is not a product tier (its yield is about 11–13 %; system check).
- **Cheapest tier is offered in BOTH latch versions (project, 6:46 PM):**

| Gen | Cheapest-tier latch | Package TB/s | Rack TB/s per kW (unfloored / floored) | × NVL72 (T3 / T4 Best) | Min yield (A) | Cost per TB/s index (A) | Months (A) | Droop |
|---|---|---|---|---|---|---|---|---|
| Gen-1 | receiving end only | 255.6 | 21.02 / 20.21 | 3.2 / 3.5 | 86.0 % | 56.38 | 18 | 3.0 % (at limit, LAB) |
| Gen-1 | receiving end + hub tile | 255.6 | 21.02 / 20.21 | 3.2 / 3.5 | 85.6 % | 56.94 | 18 | 1.5 % |
| Gen-2 | receiving end only | 803.6 | 45.44 / 43.02 | 4.7 / 8.2 | 87.8 % | 17.94 | 18 | 3.0 % (at limit, LAB) |
| Gen-2 | receiving end + hub tile | 803.6 | 45.39 / 43.02 | 4.7 / 8.2 | 87.3 % | 18.12 | 18 | 1.5 % |

  The hub version costs 1.0 % more per TB/s with the same TB/s and the same months, and keeps the droop guard band (source: `results/tiers_v6.json` → `fast` and `fast_guard`).

**Implementation options (mine, not the):** the droop guard-band screen and the 5 % rung rule are my implementation options for ranking; neither changes what is claimed.

## Cost, profit, production and global supply (6:23 PM task; estimates, NOT quotes; policy facts as of 16 Nov 2026)

Script `sims/cost_supply_v6.py` → `results/cost_supply_v6.json`. Every $ figure below is **built from cited public anchors plus assumptions (A:)**. The anchors are a street price, a company-wide margin and a plant capacity; the assumptions are the multipliers on them. None are quotes from a supplier or buyer.

**Anchors (sourced):**
- Vera Rubin NVL72 rack ≈ $7.8M ([Digital Citizen](https://www.digitalcitizen.life/nvidias-vera-rubin-ai-rack-may-cost-7-8-million-as-memory-prices-surge/)) to $8.8M ([Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/price-of-nvidias-vera-rubin-nvl72-racks-skyrockets-to-as-much-as-usd8-8-million-apiece-but-server-makers-margins-will-be-tight-nvidia-is-moving-closer-to-shipping-entire-full-scale-systems)), for 227 kW. That is $34.4k–38.8k per kW.
- NVIDIA gross margin: 74.0 % guided for Q3 FY27, and 72–73 % outlook for FY28 ([NVIDIA Q2 FY27 release](https://nvidianews.nvidia.com/_gallery/download_pdf/6a8f4ad73d6332b41f76ab70/); [Seeking Alpha](https://seekingalpha.com/news/4637259-nvidia-expects-70-percent-fiscal-2028-revenue-growth-as-it-resets-gross-margin-outlook-to-72)). This is a company-wide figure, not a per-rack margin.
- First US glass-core plant, Phase 1: 12,000 m²/yr, still in qualification, mass production targeted for end-2026 ([Korean Tech Texas](https://koreantechtexas.com/korean-glass-substrate-race-covington-georgia/); [Seoul Economic Daily](https://en.sedaily.com/business/2026/08/21/skc-injects-290-million-into-glass-substrate-unit-absolics)).
- Leading foundry advanced-package capacity ≈ 130,000 wafers/month by end-2026 ([TrendForce](https://www.trendforce.com/news/2026/09/14/news-tsmc-reportedly-targets-22-2nm-16-3nm-capacity-boost-by-mid-2027-cowos-to-double-by-2028/)).

**Assumptions (A):**
- Reference rack COGS = price × (1 − margin) = $9,621–10,079 per kW.
- The package base + light + links subsystem these methods change is 20 % of rack COGS. It scales with each tier's cost index per rack-kW, relative to the cheapest tier in the same cell.
- **Three pricing models, all planned; one is picked per buyer (project, 6:46 PM):** (1) kW parity, the same $/kW as the reference rack; (2) value share, parity × (1 + s × (×NVL72 − 1)), with s = 10–25 %; (3) licence only, with a royalty of 2–5 % of the licensee's price.
- Licence royalty 2–5 % of price.
- Ramp to volume 6–12 months after first unit; months are counted from Nov 2026.
- Capacity allocation to this product: 5–10 % of the glass plant, or 1–3 % of advanced-package wafers at 1 large package per wafer-equivalent.
- The reference COGS includes the compute dies and HBM, assumed the same per kW in all tiers.

### Gen-1: per-tier cost, price, margin and time-to-volume

| Tier | Cell | × NVL72 per kW | Subsystem cost index vs cheapest (A) | Rack COGS $M (A) | COGS per package $M (A) | COGS $ per TB/s (A) | Price $M: kW parity / value share (A) | Gross margin: parity / value (A) | Royalty per rack $k (A) | First unit | Volume | Rack/yr capacity cap (A) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cheapest/fastest | Value T3 Datacentre | 3.2 | 1.0 | 2.18–2.29 | 0.146–0.153 | 494–517 | 7.8–8.8 / 9.52–13.64 | 72.0–74.0 % / 77.0–83.2 % | 156–682 | 2028-05 | 2028-11 to 2029-05 | 936–2,808 (advanced-package capacity) |
| Cheapest/fastest | Best T4 Hyperscale | 3.5 | 1.0 | 9.62–10.08 | 1.604–1.68 | 450–472 | 34.36–38.77 / 42.95–63.0 | 72.0–74.0 % / 77.6–84.0 % | 687–3,150 | 2028-05 | 2028-11 to 2029-05 | 2,236–6,708 (advanced-package capacity) |
| In-between 1 | Value T3 Datacentre | 4.0 | 1.3 | 2.32–2.43 | 0.122–0.128 | 413–433 | 7.8–8.8 / 10.14–15.4 | 70.3–72.4 % / 77.2–84.3 % | 156–770 | 2028-08 | 2029-02 to 2029-08 | 735–2,205 (advanced-package capacity) |
| In-between 1 | Best T4 Hyperscale | 4.6 | 1.366 | 10.33–10.82 | 1.291–1.352 | 363–380 | 34.36–38.77 / 46.73–73.66 | 70.0–72.1 % / 77.9–85.3 % | 687–3,683 | 2028-08 | 2029-02 to 2029-08 | 1,669–5,008 (advanced-package capacity) |
| Best-in-slot | Value T3 Datacentre | 4.0 | 1.13 | 2.24–2.35 | 0.118–0.124 | 400–419 | 7.8–8.8 / 10.14–15.4 | 71.3–73.3 % / 77.9–84.8 % | 156–770 | 2029-05 | 2029-11 to 2030-05 | 1,282–2,565 (glass panel) |
| Best-in-slot | Best T4 Hyperscale | 4.7 | 0.979 | 9.58–10.04 | 1.597–1.673 | 333–349 | 34.36–38.77 / 47.07–74.63 | 72.1–74.1 % / 79.6–86.5 % | 687–3,731 | 2029-05 | 2029-11 to 2030-05 | 2,411–4,822 (glass panel) |

### Gen-2: per-tier cost, price, margin and time-to-volume

| Tier | Cell | × NVL72 per kW | Subsystem cost index vs cheapest (A) | Rack COGS $M (A) | COGS per package $M (A) | COGS $ per TB/s (A) | Price $M: kW parity / value share (A) | Gross margin: parity / value (A) | Royalty per rack $k (A) | First unit | Volume | Rack/yr capacity cap (A) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cheapest/fastest | Value T3 Datacentre | 4.7 | 1.0 | 2.18–2.29 | 0.312–0.327 | 330–346 | 7.8–8.8 / 10.69–16.94 | 72.0–74.0 % / 79.6–86.5 % | 156–847 | 2028-05 | 2028-11 to 2029-05 | 2,006–6,017 (advanced-package capacity) |
| Cheapest/fastest | Best T4 Hyperscale | 8.2 | 1.0 | 9.62–10.08 | 1.604–1.68 | 191–200 | 34.36–38.77 / 59.1–108.55 | 72.0–74.0 % / 83.7–90.7 % | 687–5,427 | 2028-05 | 2028-11 to 2029-05 | 2,283–6,848 (advanced-package capacity) |
| In-between 1 | Value T3 Datacentre | 10.1 | 2.197 | 2.71–2.84 | 0.18–0.189 | 191–200 | 7.8–8.8 / 14.9–28.82 | 65.3–67.8 % / 81.8–90.2 % | 156–1,441 | 2028-08 | 2029-02 to 2029-08 | 931–2,792 (advanced-package capacity) |
| In-between 1 | Best T4 Hyperscale | 10.9 | 1.367 | 10.33–10.82 | 1.291–1.352 | 154–161 | 34.36–38.77 / 68.38–134.71 | 69.9–72.1 % / 84.9–92.0 % | 687–6,736 | 2028-08 | 2029-02 to 2029-08 | 1,702–5,107 (advanced-package capacity) |
| Best-in-slot | Value T3 Datacentre | 13.2 | 1.953 | 2.6–2.72 | 0.173–0.182 | 141–147 | 7.8–8.8 / 17.32–35.64 | 66.7–69.0 % / 85.0–92.4 % | 156–1,782 | 2029-05 | 2029-11 to 2030-05 | 1,600–3,200 (glass panel) |
| Best-in-slot | Best T4 Hyperscale | 15.0 | 1.233 | 10.07–10.55 | 1.439–1.507 | 109–114 | 34.36–38.77 / 82.47–174.45 | 70.7–72.8 % / 87.8–94.0 % | 687–8,722 | 2029-05 | 2029-11 to 2030-05 | 1,987–3,975 (glass panel) |

Royalty range = 2 % of the kW-parity low price to 5 % of the value-share high price. Capacity cap = allocated good packages per year ÷ packages per rack; it is for this product alone and ignores the HBM and laser limits below, which may bind first.

Second method: gross margin was recomputed as (price − COGS)/price from totals; maximum deviation 1e-16.


### Reading the cost table
- **Per unit.** COGS per package is about $0.12–0.33M in T3 racks and $1.3–1.7M in a T4 Best rack (A). The large T4 Best packages carry more compute and HBM each.
- **Per TB/s.** COGS per TB/s falls with every tier: Gen-2 goes from $330–346 per TB/s (T3, cheapest) to $109–114 per TB/s (T4 Best, best-in-slot) (A). That is where the methods pay.
- **Model 1, kW parity.** At the same $/kW as the reference rack, gross margin stays at about 65–74 % in every tier. The higher subsystem cost of the faster tiers is absorbed, and the buyer gets 3.2–15.0× the memory TB/s per kW for the same money.
- **Model 2, value share.** Keeping 10–25 % of the per-kW advantage lifts margin to about 77–94 % (A). The upper end assumes a buyer pays $82–174M for a 1 MW rack, which is untested. Treat it as a ceiling, not a forecast.
- **Production speed.**
  - First units: May 2028 (cheapest), Aug 2028 (in-between) and May 2029 (best-in-slot) (A: index months from Nov 2026).
  - Volume: 6–12 months after first units.
  - Capacity caps for this product alone: about 700–6,800 racks a year, depending on tier and allocation (A).

- **Model 3, licence only.** the income is the royalty column only. The licensee carries COGS, supply and export licensing.
- **Picking per buyer (implementation option, for project to confirm):**
  - Hyperscalers that buy on power-limited sites: model 1 or a light model 2.
  - Memory- or inference-appliance buyers who value bandwidth: model 2.
  - Chip makers or system vendors that build it themselves: model 3.

### Glass cost sensitivity (project, 6:46 PM: rerun with glass at 1.0 and 1.3 per mm² vs 0.7)
Runs: `GLASS_C=1.0` / `1.3 python3 sims/tiers_v6.py` → `results/tiers_v6_glass1.json`, `results/tiers_v6_glass1.3.json`; then `TIERS_SUFFIX=… python3 sims/cost_supply_v6.py` → `results/cost_supply_v6_glass1*.json`. The base run is unchanged.

| Glass cost per mm² (A) | Gen-1 tiers (cost per TB/s index: cheapest / in-between / best) | Gen-2 tiers (cost per TB/s index: cheapest / in-between / best) | Gen-2 T4 Best COGS $ per TB/s, best-in-slot (A) | Gen-2 T4 Best gross margin at kW parity (A) |
|---|---|---|---|---|
| 0.7 (base) | same three combos; 56.38 / 57.67 / 47.07 | same three combos; 17.94 / 18.35 / 13.46 | 109–114 | 70.7–72.8 % |
| 1.0 | same three combos; 56.38 / 57.67 / 65.88 | same three combos; 17.94 / 18.35 / 18.73 | 119–124 | 68.1–70.4 % |
| 1.3 | same three combos; 56.38 / 57.67 / 84.69 | same three combos; 17.94 / 18.35 / 24.01 | 128–134 | 65.5–67.9 % |

**Result: the tiers do not change.** The same three combinations are picked at both higher glass costs, in both Gens.
- **Why:** tiers rank on package TB/s, rack TB/s per kW and months, and use cost only as a tie-break. Glass cost moves none of the first three.
- **What does change:** best-in-slot is no longer the lowest cost per TB/s overall.
  - At 1.0, it is 14 % above the in-between tier in Gen-1 and 2 % above in Gen-2.
  - At 1.3, it is 47 % above in Gen-1 and 31 % above in Gen-2.
  - In Gen-2 T4 Best racks it is still the lowest COGS per TB/s: $128–134 vs $191–200 for the cheapest tier at 1.3.
- **So:** if glass costs ≥ 1.0 per mm², the Gen-1 best-in-slot case rests on TB/s, not cost. Gen-2 holds up on both.

### Component supply map (as of 16 Nov 2026)

| Component (generic) | Where made today | Volume status | Single-source / concentration risk | Friendly alternates | Sources |
|---|---|---|---|---|---|
| Glass-core base (B2) | US (Georgia; first dedicated plant, Phase 1 12,000 m²/yr); Korea pre-production lines | Not in volume. The US plant is in customer qualification, targeting end-2026, after missing 2024 and 2025 targets. Korean lines target a 2027 pre-production start, with full volume 2028 or later; one maker is reported to have slipped to ~2030 | **High.** Effectively one supplier in volume window | Korea (two makers), Japan/Taiwan panel lines later; the bridge-based interposer (B0opt) as fallback base | [Korean Tech Texas](https://koreantechtexas.com/korean-glass-substrate-race-covington-georgia/); [Weekly Silicon](https://weeklysilicon.com/fabs/absolics-covington-ga); [TrendForce Sep 2026](https://www.trendforce.com/news/2026/09/23/news-boe-joins-glass-substrate-race-as-samsung-electro-mechanics-skc-lg-eye-2027-2028-ramp/); [TrendForce Jan 2026](https://www.trendforce.com/news/2026/01/13/news-lg-reportedly-delays-glass-substrate-commercialization-to-2030-on-demand-uncertainty/); [digitaltoday](https://www.digitaltoday.co.kr/en/view/125847/glass-substrate-market-big-tech-qualification-test-results-near-mass-production-timing-diverges) |
| Bridge-based interposer / large-package assembly (B0opt) | Taiwan (≈130k wafers/month end-2026, doubling by 2028) | In volume | **High.** One foundry dominates; capacity sold out to large buyers | US: Arizona OSAT advanced-packaging campus, Phase 1 production early 2028; Korea/Japan OSATs | [TrendForce](https://www.trendforce.com/news/2026/09/14/news-tsmc-reportedly-targets-22-2nm-16-3nm-capacity-boost-by-mid-2027-cowos-to-double-by-2028/); [Amkor IR](https://ir.amkor.com/news-releases/news-release-details/amkor-announces-new-site-us-semiconductor-advanced-packaging-and); [West Valley Post](https://westvalleypost.com/amkor-peoria-chip-campus-12-billion/) |
| HBM stacks | Korea (two makers, 83 % of HBM revenue Q2 2026); third maker Taiwan/Japan/Singapore | In volume, tight. First US HBM packaging (Indiana) starts volume Q3 2029 | **High.** Three suppliers, two in one country | US (Indiana, 2029), Japan/Taiwan (third maker) | [Counterpoint](https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share); [Yonhap](https://en.yna.co.kr/view/AEN20260903010700320); [Reuters](https://www.reuters.com/world/asia-pacific/sk-hynix-holds-groundbreaking-ceremony-4-billion-indiana-ai-chip-packaging-2026-08-27/); [SK hynix newsroom](https://news.skhynix.com/en/groundbreaking-ceremony-in-indiana/) |
| Silicon-photonics light tiles / optical engines | Taiwan (foundry co-packaged-optics platform in volume 2H 2026); US/Israel/Singapore specialty foundries | Ramping; optical-engine yield and packaging capacity named as bottlenecks | Medium–high | US and Singapore specialty photonics foundries; Europe research fabs | [TrendForce May 2026](https://www.trendforce.com/news/2026/05/18/news-tsmc-targets-2h26-coupe-on-substrate-nvidia-could-eye-long-term-substrate-deals-amid-cpo-push/); [TrendForce Jul 2026](https://www.trendforce.com/presscenter/news/20260727-13151.html); [CommonWealth](https://english.cw.com.tw/article/article.action?id=4958) |
| InP lasers (tray and shelf sources) | US, Japan, China, Europe | **Short.** Demand exceeds supply by >30 % in 2026, likely through 2027–28. A new US InP fab starts ramping mid-2028 | **High.** Plus the InP substrate and indium-chemical licences below | US (new 6-inch InP fab, 2028), Japan, Europe | [MLQ / Lumentum](https://mlq.ai/news/lumentum-says-ai-laser-demand-exceeds-supply-by-more-than-30-as-inp-capacity-lags/); [Lumentum IR](https://investor.lumentum.com/financial-news-releases/news-details/2026/Lumentum-Announces-New-U-S--Manufacturing-Facility-to-Produce-Advanced-Lasers-for-the-Worlds-Largest-AI-Data-Centers/default.aspx) |
| Indium / InP substrates, gallium, germanium | China dominant | Licensed exports. InP needs a Chinese export licence since 4 Feb 2025, with slow approvals. The US-specific Ga/Ge/Sb ban is suspended only **until 27 Nov 2026**, and licences are still required | **High.** Policy risk 11 days out | Non-China refiners (Japan, Korea, Canada, Europe); recycling; stockpile (A) | [Reuters Jun 2026](https://www.reuters.com/world/china/chinas-control-over-indium-phosphide-exports-threatens-ai-data-centre-rollout-2026-06-11/); [USGS MCS 2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-indium.pdf); [Reuters Nov 2025](https://www.reuters.com/world/china/china-suspends-ban-exports-gallium-germanium-antimony-us-2025-11-09/); [MOFCOM 2025 No. 72](https://www.mofcom.gov.cn/zwgk/zcfb/art/2025/art_5c68985a6b1a46778e2e8dbff1bb1601.html) |

**What single-source risk does to the tiers:**
- The cheapest and in-between tiers depend on Taiwan advanced packaging, Korean HBM and InP lasers.
- Best-in-slot adds glass-core supply, which is not yet in volume.
- Every tier keeps the bridge-based interposer as a fallback base, since all three bases stay claimed as embodiments. That fallback is the main hedge for best-in-slot.
- Tray + shelf backup also lets a shelf-only build ship if InP tray sources are short. This is an implementation option.

### US tariffs and trade deals (as of 16 Nov 2026)
- **Section 232 duty on chips.** Proclamation of 14 Jan 2026, effective 15 Jan 2026: a 25 % duty on advanced chips in two narrow performance/DRAM-bandwidth bands. These cover H200/MI325X-class parts (TPP 14,000–17,500 with 4,500–5,000 GB/s; TPP 20,800–21,100 with 5,800–6,200 GB/s).
  - The duty does **not** apply to imports for US data centres, US R&D, US startups, US public-sector use and other listed uses.
  - The White House said broader chip tariffs may follow.
  - These products are well above both bands. As read, the duty does not apply unless the bands are widened. Re-check before any import.
  - Sources: [White House proclamation](https://www.whitehouse.gov/presidential-actions/2026/01/adjusting-imports-of-semiconductors-semiconductor-manufacturing-equipment-and-their-derivative-products-into-the-united-states/); [fact sheet](https://www.whitehouse.gov/fact-sheets/2026/01/fact-sheet-president-donald-j-trump-takes-action-on-certain-advanced-computing-chips-to-protect-americas-economic-and-national-security/); [CBP CSMS #67400472](https://content.govdelivery.com/accounts/USDHSCBP/bulletins/4047318); [Annex](https://www.whitehouse.gov/wp-content/uploads/2026/01/2026SemiConductor.prc_.rel-ANNEX.pdf).
- **US–Taiwan agreement (15 Jan 2026).**
  - Reciprocal tariff on Taiwanese goods capped at 15 %.
  - Taiwanese firms building US chip capacity may import 2.5× planned capacity free of Section 232 duty during construction, and 1.5× after completion.
  - Taiwan commits $250B in direct investment plus $250B in credit guarantees.
  - Sources: [Commerce fact sheet](https://content.govdelivery.com/accounts/USDOC/bulletins/4049bf0); [Reuters](https://www.reuters.com/world/china/us-taiwan-reach-trade-deal-focused-semiconductors-commerce-department-says-2026-01-15/); [CNBC](https://www.cnbc.com/2026/01/15/us-taiwan-chips-deal-china.html).
- **US–Korea (joint fact sheet, 13–14 Nov 2025).** Future Section 232 chip tariffs will give Korea terms no less favourable than any partner with equal or larger chip trade, which Korean officials read as no worse than Taiwan. Sources: [White House](https://www.whitehouse.gov/fact-sheets/2025/11/joint-fact-sheet-on-president-donald-j-trumps-meeting-with-president-lee-jae-myung/); [Korea Times full text](https://www.koreatimes.co.kr/foreignaffairs/20251114/full-text-joint-fact-sheet-on-korea-us-trade-deal).
- **China-origin chips.** Section 301 duties stack on other tariffs (from `../../research/MARKET-SUPPLY-2026-11-16.md`):
  - 2024 four-year-review action: tariffs on 16 semiconductor HTSUS subheadings, including integrated circuits, rose from 25 % to **50 %** effective 1 Jan 2025. The 50 % figure comes from consistent secondary legal summaries; counsel to confirm from the HTSUS/FR notice before any cost model uses it.
  - New stacked action (90 FR 60848, 29 Dec 2025, effective 23 Dec 2025): **0 %** initially, rising on **23 Jun 2027** to a rate not yet announced (USTR to give at least 30 days' notice).
  - `cost_supply_v6.py` has no tariff or duty term, and the plan below makes nothing in China ("Make: No" in the country table), so these rates change no tier figure. China-origin InP/mineral inputs are a supply risk, not modelled as a duty.

### US export controls, EAR/BIS (as of 16 Nov 2026)
- **The product itself.** These packages far exceed the advanced-computing thresholds (ECCN 3A090/4A090 class). Expect licence requirements for many destinations. HBM is controlled under 3A090.c.
  - License Exception HBM (15 CFR 740.25) covers only HBM below 3.3 GB/s/mm² bandwidth density, under exporter and packaging-site conditions. Whether these HBM stacks qualify is a counsel item.
  - Sources: [eCFR 740.25](https://www.ecfr.gov/current/title-15/subtitle-B/chapter-VII/subchapter-C/part-740/section-740.25); [Federal Register 2024-28270](https://www.federalregister.gov/documents/2024/12/05/2024-28270/foreign-produced-direct-product-rule-additions-and-refinements-to-controls-for-advanced-computing).
- **China/Macau (rule effective 15 Jan 2026).**
  - Case-by-case review applies only to chips below TPP 21,000 and below 6,500 GB/s DRAM bandwidth, with certifications and a 50 % volume cap.
  - Anything above those levels, which includes all tiers here, stays under the stricter policy.
  - Source: [Federal Register 2026-00789](https://www.federalregister.gov/documents/2026/01/15/2026-00789/revision-to-license-review-policy-for-advanced-computing-commodities).
- **New interim final rule (16 Nov 2026, today).**
  - Licence now required for advanced chips to Indonesia, Malaysia, Singapore, Thailand and Brazil, unless the end user's ultimate parent is US-headquartered (with reporting).
  - Restrictions on overseas data centres that supply significant compute to firms headquartered in D:5 countries or Macau.
  - Tighter presumptions for foundries and packagers.
  - Formal rescission of the AI diffusion rule.
  - The rule takes effect on Federal Register publication.
  - Sources: [BIS IFR text](https://www.bis.gov/media/documents/rin-0694-ak50.pdf); [KPMG](https://kpmg.com/us/en/taxnewsflash/news/2026/11/commerce-advanced-semiconductor-export-controls.html); [Fortune](https://fortune.com/2026/11/16/new-commerce-rule-nvidia-chip-singapore-malaysia-china/).
  - Note: Singapore is a HBM packaging site for one supplier. Moving controlled items there now needs a licence check.
- **Technology, not just hardware.** Licensing the methods, or sharing design files with foreign persons (including foreign staff in the US), can be a controlled export of technology (deemed export). **Flag for counsel before any licensing talks.** This is not legal advice.

### Allied vs restricted countries (making and selling)

| Group | Countries (examples) | Make | Sell | Notes |
|---|---|---|---|---|
| Core allied, deal-covered | US, Taiwan, Korea, Japan | Yes (all key steps exist here) | Yes, licence checks per EAR | Taiwan/Korea tariff terms above; Japan holds HBM, laser and substrate supply |
| Allied, other | EU members, UK, Canada, Australia | Partial (photonics, lasers, research fabs) | Generally yes, licence checks per EAR | Friendly alternates for lasers and photonics |
| Licence-required since 16 Nov 2026 | Indonesia, Malaysia, Singapore, Thailand, Brazil | Assembly/test only with licence diligence | Licence needed unless US-parent end user | Diversion-risk countries named in the IFR |
| Restricted | China, Macau, other D:5 (e.g. Russia, Iran, North Korea) | No | No (presumption of denial above thresholds; remote-access limits) | Also the main source of indium, gallium and germanium inputs |

Country groups are summarised from the cited rules. Confirm the current Supplement 1 to Part 740 lists before acting.

**Conflict note (final recheck).** `../../research/MARKET-SUPPLY-2026-11-16.md` lists Singapore among friendly assembly / making-and-selling countries. That predates or does not reflect the 16 Nov 2026 BIS interim final rule above, which now requires a licence for advanced chips to Singapore and Malaysia unless the end user has a US-headquartered parent. This file treats Singapore as licence-required. The research file is owned by another worker and was not edited.

### Friendly-country sourcing plan (implementation options)
1. **Base.** Dual-qualify the glass-core base (US plant plus one Korean line) and keep the bridge-based interposer as a claimed fallback. Use US packaging (Arizona, 2028) where the timeline allows.
2. **HBM.** Contract two of the three makers. The US Indiana site (2029) covers the Gen-2 best-in-slot volume window.
3. **Lasers.** Source tray lasers from at least two InP makers in US/Japan/Europe. Keep the rack-shelf backup in the design so either source can carry the rack.
4. **Minerals.** Qualify non-China indium and InP substrate supply, and hold a buffer stock (A: size to cover the ramp). Watch the 27 Nov 2026 end of the Ga/Ge/Sb ban suspension.
5. **Sales.** Sell first into US and core-allied data centres. US data-centre imports are outside the Section 232 duty as read.

### Cost/supply limits
- All $ figures are estimates from public anchors and stated assumptions. Each "(A)" column moves with its assumption.
- The 20 % subsystem share and the value-share range matter most.
- No supplier quotes were requested and nothing was sent.
- Policy facts are as of 16 Nov 2026 and change often. Today's BIS rule may be amended on Federal Register publication.
- The 12-site Gen-2 T4 Best build is not costed separately. It uses 8 packages instead of 7, with fewer tiles each.


## Light interference check (project, 5:41 PM: "")

**Method** (`sims/interference_v6.py` → `results/interference_v6.json`). The check covers 486 embodiment combinations: 3 bases × 3 path placements × 3 latch placements × 3 light sources × 2 link types × 3 endpoint pitches (40/30/20 µm). The design started from a plain implementation, and mitigations were added one at a time; a mitigation was kept only if it reduced the failures. All parameters are assumptions from typical published ranges, not measurements.

**Targets (assumptions):**
- Each same-wavelength (in-band) crosstalk term ≤ −30 dB.
- Total inter-channel (WDM) crosstalk ≤ −25 dB per receiver.
- Light reflected back into any laser ≤ −40 dB after isolation.
- Total crosstalk power penalty ≤ 1.0 dB, which is half of the 2.0 dB link margin, at a pre-FEC BER of 1e-12. A further 0.5 dB is reserved for laser ageing.

**What was checked:**
1. **Adjacent-waveguide crosstalk.** Coupled-mode model: XT = sin²(κL), with κ falling off exponentially with the gap. The lane pitch and the parallel run length (10 cm in glass and in the large silicon interposer, 1 cm on bridges) are the inputs.
2. **Short/long path interference at merge points.** The comb-line coherence length is about 63.7 m (assumed 1 MHz linewidth) against a 1.9 mm path difference. The two paths are therefore fully coherent, and phase noise is negligible (0.00773 rad rms). Leakage from the "off" path would beat with the "on" path at the same wavelength (worst-case penalty 0.75 dB with 25 dB path-select extinction and two merges). **Fix: the two-input latch (short path → set, long path → reset), so the paths never re-merge optically.** Time gating does not help here because the paths are coherent; the separate inputs remove the problem instead.
3. **WDM inter-channel crosstalk.** 64 comb lines at 100 GHz, with the receive demux's adjacent and non-adjacent isolation.
4. **Back-reflections into lasers.** Fibre attach, vertical couplers, connectors and unused path ports, with round-trip loss and isolator isolation counted.
5. **Shared shelf vs per-tray coupling.** The shelf has a 30 dB isolator. A shared shelf is one fibre plant, so a reflection from one tray reaches others only after the splitter loss. With tray + backup, the warm backup laser must not light the lanes at the same time as the tray laser (two unrelated lasers on one wavelength beat in-band). **Fix: a break-before-make switch with ≥30 dB off-isolation.**
6. **Fibre links.** The same demux check on fibre WDM, plus multipath interference from pairs of connector reflections.
7. **Latch/hub tile optical isolation.** Stray light between latch photodiodes at 40/30/20 µm pitch, the transmit-side read-back tap for both-ends latches, and the hub activity signal.

**Fix–check loop (failing combinations after each step):**

| Step | Embodiment combos failing (of 486) | Checks still failing |
|---|---|---|
| plain implementation | 486 | adjacent_waveguide, back_reflection, backup_leak, crossings, detector_stray, fibre_wdm, total_penalty, twinpath_merge, wdm_total |
| + isolator in each tray comb module (A: 25 dB micro-optic) | 486 | adjacent_waveguide, backup_leak, crossings, detector_stray, fibre_wdm, total_penalty, twinpath_merge, wdm_total |
| + second-order ring demux (adjacent -35 dB) | 486 | adjacent_waveguide, backup_leak, crossings, detector_stray, total_penalty, twinpath_merge |
| + dual-input latch: short path -> set, long path -> reset (no optical merge) | 486 | adjacent_waveguide, backup_leak, crossings, detector_stray, total_penalty |
| + path-select extinction >= 25 dB | 486 | adjacent_waveguide, backup_leak, crossings, detector_stray, total_penalty |
| + wider waveguide pitch (glass 32 um, Si 4 um, bridge 3 um) | 486 | adjacent_waveguide, backup_leak, crossings, detector_stray, total_penalty |
| + neighbouring lanes on alternate comb lines (wavelength interleave) | 342 | backup_leak, crossings, detector_stray, total_penalty |
| + deep trench / metal shield between latch photodiodes | 270 | backup_leak, crossings, total_penalty |
| + break-before-make backup switch, >= 30 dB off-isolation | 162 | crossings |
| + multilayer routing, <= 4 crossings per lane | 0 | none |

**Final result by embodiment (all pass):**

| Choice | Embodiment | Combos passing | Worst total penalty (dB) | Worst same-wavelength total (dB) | Worst WDM total (dB) | Worst reflection at laser (dB) |
|---|---|---|---|---|---|---|
| 1 base | B2 | 162/162 | 0.45 | -26.3 | -25.9 | -45.6 |
| 1 base | B1 | 162/162 | 0.49 | -25.6 | -25.9 | -45.6 |
| 1 base | B0opt | 162/162 | 0.49 | -25.6 | -25.9 | -45.6 |
| 2 short/long paths | lane | 162/162 | 0.49 | -25.6 | -25.9 | -45.6 |
| 2 short/long paths | tile | 162/162 | 0.49 | -25.6 | -25.9 | -45.6 |
| 2 short/long paths | lane+tile | 162/162 | 0.49 | -25.6 | -25.9 | -45.6 |
| 3 latch | rx | 162/162 | 0.39 | -27.6 | -25.9 | -45.6 |
| 3 latch | both | 162/162 | 0.49 | -25.6 | -25.9 | -45.6 |
| 3 latch | hub | 162/162 | 0.42 | -26.8 | -25.9 | -45.6 |
| 4 light | shelf | 162/162 | 0.39 | -27.6 | -25.9 | -50.1 |
| 4 light | tray | 162/162 | 0.39 | -27.6 | -25.9 | -45.6 |
| 4 light | tray+backup | 162/162 | 0.49 | -25.6 | -25.9 | -45.6 |
| 5 links | fibre_gated | 243/243 | 0.49 | -25.6 | -25.9 | -45.6 |
| 5 links | package_only | 243/243 | 0.49 | -25.6 | -25.9 | -45.6 |

**Preferred embodiment** (glass core, paths on lane + in tile, hub latch, tray + shelf backup, fibre links): total penalty 0.35 / 0.35 / 0.38 dB at 40 / 30 / 20 µm endpoint pitch, leaving 1.12–1.15 dB of margin. Worst combination overall: 0.49 dB (B1, lane, both, 20 µm). WDM total is -25.9 dB, just inside the −25 dB target. A 200 GHz grid with second-order rings is the next step if bench data comes in worse.

**Mitigations (implementation options, all needed by at least one embodiment):**
- isolator in each tray comb module (A: 25 dB micro-optic)
- second-order ring demux (adjacent -35 dB)
- dual-input latch: short path -> set, long path -> reset (no optical merge)
- path-select extinction >= 25 dB
- wider waveguide pitch (glass 32 um, Si 4 um, bridge 3 um)
- neighbouring lanes on alternate comb lines (wavelength interleave)
- deep trench / metal shield between latch photodiodes
- break-before-make backup switch, >= 30 dB off-isolation
- multilayer routing, <= 4 crossings per lane
- Also recommended although the loop did not need them (cheap insurance): angled (APC) fibre attach and connectors; absorber-terminated unused path ports; trenches between glass waveguides; a 200 GHz grid.
- Not needed in the model: incoherent combining. The two-input latch removes the only coherent merge.

**Lab demo needed:** real waveguide coupling coefficients, path-select extinction, demux isolation, isolator performance in a tray laser module, and photodiode stray light. Every number above is a screening estimate.

## Whole-system check (project, 5:42 PM: every embodiment as a whole system)

**Method** (`sims/system_check_v6.py` → `results/system_check_v6.json`). It covers thermal, power delivery, timing and latch correctness, signal integrity, failure modes, control-loop stability, mechanical, yield, testability and reliability. Each check has a target. A failing check gets an implementation-option fix and is re-checked ("before fix" rows are kept for the record). LAB = can only be proven in a lab demo. Inputs come from the sims where possible (heat flux, tile counts, margins) and are otherwise labelled assumptions.

| Area | Check | Result | Target | Pass | Lab demo needed | Fix applied (implementation option) |
|---|---|---|---|---|---|---|
| thermal | endpoint-layer heat flux, max over cells that carry all traffic [pref] | 0.84 W/mm2 | <= 1.0 W/mm2 (A) | yes |  |  |
| thermal | endpoint-layer heat flux, max over cells that carry all traffic [base_B1] | 0.85 W/mm2 | <= 1.0 W/mm2 (A) | yes |  |  |
| thermal | endpoint-layer heat flux, max over cells that carry all traffic [base_B0opt] | 0.88 W/mm2 | <= 1.0 W/mm2 (A) | yes |  |  |
| thermal | endpoint-layer heat flux, max over cells that carry all traffic [tp_lane] | 0.94 W/mm2 | <= 1.0 W/mm2 (A) | yes |  |  |
| thermal | endpoint-layer heat flux, max over cells that carry all traffic [tp_tile] | 0.96 W/mm2 | <= 1.0 W/mm2 (A) | yes |  |  |
| thermal | endpoint-layer heat flux, max over cells that carry all traffic [latch_rx] | 1.0 W/mm2 | <= 1.0 W/mm2 (A) | yes |  |  |
| thermal | endpoint-layer heat flux, max over cells that carry all traffic [latch_both] | 0.99 W/mm2 | <= 1.0 W/mm2 (A) | yes |  |  |
| thermal | ring drift, silicon ring (plain), Private 30 C loop | 0.80 nm -> 3.2 mW/ring = 0.100 pJ/b at 32 Gb/s | < 0.4 nm (half spacing) or tuning <= 0.03 pJ/b charged | **NO** |  | athermal rings, or lock the comb to the ring temperature (implementation option) |
| thermal | ring drift, silicon ring (plain), Commercial 45 C loop | 1.60 nm -> 6.4 mW/ring = 0.200 pJ/b at 32 Gb/s | < 0.4 nm (half spacing) or tuning <= 0.03 pJ/b charged | **NO** |  | athermal rings, or lock the comb to the ring temperature (implementation option) |
| thermal | ring drift, silicon ring (plain), Military (+5 C, extended range) | 2.80 nm -> 11.2 mW/ring = 0.350 pJ/b at 32 Gb/s | < 0.4 nm (half spacing) or tuning <= 0.03 pJ/b charged | **NO** |  | athermal rings, or lock the comb to the ring temperature (implementation option) |
| thermal | ring drift, athermal ring (A: 0.008 nm/K, TiO2/polymer clad), Private 30 C loop | 0.08 nm -> 0.3 mW/ring = 0.010 pJ/b at 32 Gb/s | < 0.4 nm (half spacing) or tuning <= 0.03 pJ/b charged | yes | LAB |  |
| thermal | ring drift, athermal ring (A: 0.008 nm/K, TiO2/polymer clad), Commercial 45 C loop | 0.16 nm -> 0.6 mW/ring = 0.020 pJ/b at 32 Gb/s | < 0.4 nm (half spacing) or tuning <= 0.03 pJ/b charged | yes | LAB |  |
| thermal | ring drift, athermal ring (A: 0.008 nm/K, TiO2/polymer clad), Military (+5 C, extended range) | 0.28 nm -> 1.1 mW/ring = 0.035 pJ/b at 32 Gb/s | < 0.4 nm (half spacing) or tuning <= 0.03 pJ/b charged | yes | LAB |  |
| thermal | comb laser wavelength drift (tray module with TEC, A: +/-0.5 K, 0.1 nm/K) | 0.05 nm | < 0.08 nm (10 % of spacing) | yes | LAB |  |
| power | core droop on 50 % activity step, hub tile (feed-forward from latch count) | 1.5 % | <= 3 % of Vcore (A) | yes | LAB |  |
| power | core droop on 50 % activity step, receiving end only (local sensing) | 3.0 % | <= 3 % of Vcore (A) | yes | LAB | keep 15 % tower margin (no predictive cut) and add on-base decoupling (implementation option) |
| power | core droop on 50 % activity step, both ends (local sensing) | 3.0 % | <= 3 % of Vcore (A) | yes | LAB | keep 15 % tower margin (no predictive cut) and add on-base decoupling (implementation option) |
| power | base regulator current density at T4 ceiling with 12 V feed | about 0.3 A/mm2 (4-5 A/mm2 / 15) | < 2.5 A/mm2 (Lightmatter TSV demo) | yes |  |  |
| timing | short/long path skew at 18 Gb/s | long-short <= 3.33 mm for 0.3 UI | <= 0.3 UI, or deskewed at the latch clock edge | yes |  |  |
| timing | short/long path skew at 25 Gb/s | long-short <= 2.40 mm for 0.3 UI | <= 0.3 UI, or deskewed at the latch clock edge | yes |  |  |
| timing | short/long path skew at 32 Gb/s | long-short <= 1.88 mm for 0.3 UI | <= 0.3 UI, or deskewed at the latch clock edge | yes |  |  |
| timing | base latency, 10 cm glass route | 0.5 ns + latch/clock ~0.1 ns (A) | < 2 ns added vs electrical HBM path (A) | yes |  |  |
| timing | metastability, 2-flop synchronizer at 2 GHz word clock, 1e7 lanes | MTBF 1.3e+07 s per package | > 1e15 s (A) | **NO** | LAB | 3-flop synchronizer or 1 GHz word clock |
| timing | metastability, 3-flop synchronizer at 2 GHz word clock, 1e7 lanes | MTBF 6.7e+28 s per package | > 1e15 s (A) | yes | LAB |  |
| timing | metastability, 2-flop synchronizer at 1 GHz word clock, 1e7 lanes | MTBF 2.7e+29 s per package | > 1e15 s (A) | yes | LAB |  |
| timing | missed-change / silent corruption, none | 8.0e+03 undetected/s per package (2.9e+16 FIT) | < 1 FIT (A) | **NO** |  | next protection row |
| timing | missed-change / silent corruption, CRC-32 + replay | 1.8e-06 undetected/s per package (6.6e+06 FIT) | < 1 FIT (A) | **NO** |  | next protection row |
| timing | missed-change / silent corruption, FEC (BER->1e-15) + CRC-32 + replay | 1.8e-09 undetected/s per package (6.6e+03 FIT) | < 1 FIT (A) | **NO** |  | next protection row |
| timing | missed-change / silent corruption, FEC (BER->1e-15) + CRC-64 + replay + 1 us refresh | 4.3e-19 undetected/s per package (1.6e-06 FIT) | < 1 FIT (A) | yes |  |  |
| timing | protection overhead (FEC + CRC-64 + refresh) | about 3 % of lane capacity (A) | charged in reported TB/s? | yes |  |  |
| timing | error recovery: CRC fail -> replay; count mismatch -> resend full held state | tens of ns per event (A) | no lost data | yes | LAB |  |
| signal_integrity | optical margin left, preferred (2.0 dB margin - crosstalk penalty - 0.5 dB laser ageing) | 1.12 dB | >= 0 dB at BER 1e-12 pre-FEC | yes |  |  |
| signal_integrity | optical margin left, worst embodiment | 1.01 dB ({'base': 'B1', 'tp': 'lane', 'latch': 'both', 'light': 'tray+backup', 'links': 'fibre_gated', 'n_ch': 64, 'ep_pitch': 20}) | >= 0 dB | yes |  |  |
| signal_integrity | electrical: latch output to GPU micro-bump | < 0.5 mm on-tile (A) | no SerDes/DSP needed | yes |  |  |
| failure_modes | tray laser failure -> rack shelf backup | break-before-make switch, ~us gap; latches HOLD during the gap; CRC/replay covers changes in the gap | no data loss, tray stays up | yes | LAB |  |
| failure_modes | tray laser failure, tray-only embodiment | tray down for swap: 0.35 h per tray-year (A: MTBF 1e5 h, 4 h swap) | documented availability | yes |  |  |
| failure_modes | rack shelf failure, shelf-only embodiment | N+1 modules; whole-rack outage ~2.5e-4 per year (A) | documented | yes |  |  |
| failure_modes | hub tile failure | watchdog drops power/cooling to reactive control and restores 15 % margin; data path unaffected | fail-safe | yes | LAB |  |
| failure_modes | both-ends latch: transmitter-side read-back | detects stuck lanes -> spare-lane remap (C/P 5 %, Military 20 % spare) | fail-operational | yes |  |  |
| failure_modes | single lane / tile failure | spare lanes + fuse map; KGD-tested tiles | graceful | yes |  |  |
| control | package regulator feed-forward loop (A: delay 2e-06 s, gain K=min(0.4/T, inner/10)) | phase margin 67 deg, bandwidth 3.18e+04 Hz | >= 45 deg | yes | LAB |  |
| control | light routing loop (A: delay 0.0001 s, gain K=min(0.4/T, inner/10)) | phase margin 67 deg, bandwidth 637 Hz | >= 45 deg | yes | LAB |  |
| control | energy storage dispatch loop (A: delay 0.05 s, gain K=min(0.4/T, inner/10)) | phase margin 67 deg, bandwidth 1.27 Hz | >= 45 deg | yes | LAB |  |
| control | coolant valves loop (A: delay 2 s, gain K=min(0.4/T, inner/10)) | phase margin 67 deg, bandwidth 0.0318 Hz | >= 45 deg | yes | LAB |  |
| control | pumps loop (A: delay 5 s, gain K=min(0.4/T, inner/10)) | phase margin 84 deg, bandwidth 0.00318 Hz | >= 45 deg | yes | LAB |  |
| control | grid ramp shaping loop (A: delay 30 s, gain K=min(0.4/T, inner/10)) | phase margin 87 deg, bandwidth 0.000318 Hz | >= 45 deg | yes | LAB |  |
| control | job placement loop (A: delay 120 s, gain K=min(0.4/T, inner/10)) | phase margin 89 deg, bandwidth 3.18e-05 Hz | >= 45 deg | yes | LAB |  |
| control | time-scale separation package regulator feed-forward / light routing | 50.0x | >= 5x (else add hysteresis / rate limit) | yes |  |  |
| control | time-scale separation light routing / energy storage dispatch | 500.0x | >= 5x (else add hysteresis / rate limit) | yes |  |  |
| control | time-scale separation energy storage dispatch / coolant valves | 40.0x | >= 5x (else add hysteresis / rate limit) | yes |  |  |
| control | time-scale separation coolant valves / pumps | 10.0x | >= 5x (else add hysteresis / rate limit) | yes |  |  |
| control | time-scale separation pumps / grid ramp shaping | 10.0x | >= 5x (else add hysteresis / rate limit) | yes |  |  |
| control | time-scale separation grid ramp shaping / job placement | 10.0x | >= 5x (else add hysteresis / rate limit) | yes |  |  |
| control | job placement herding (jobs chase changing latches -> more changes there) | needs hysteresis + max moves per minute | no oscillation | yes | LAB | hysteresis band 10 %, <= 1 move per job per 10 min (implementation option) |
| mechanical | die-to-base shift at coupler, glass core (B2), assembly (200 K) | 3.6 um | <= 3 um coupler tolerance (A: adiabatic/evanescent coupler) | yes | LAB |  |
| mechanical | die-to-base shift at coupler, glass core (B2), operating cycle (60 K) | 1.1 um | <= 3 um coupler tolerance (A: adiabatic/evanescent coupler) | yes | LAB |  |
| mechanical | die-to-base shift at coupler, silicon interposer (B1) on organic, assembly (200 K) | 0.0 um | <= 3 um coupler tolerance (A: adiabatic/evanescent coupler) | yes | LAB |  |
| mechanical | die-to-base shift at coupler, silicon interposer (B1) on organic, operating cycle (60 K) | 0.0 um | <= 3 um coupler tolerance (A: adiabatic/evanescent coupler) | yes | LAB |  |
| mechanical | die-to-base shift at coupler, CoWoS-L organic + Si bridges (B0opt), assembly (200 K) | 49.6 um | <= 3 um coupler tolerance (A: adiabatic/evanescent coupler) | yes | LAB |  |
| mechanical | die-to-base shift at coupler, CoWoS-L organic + Si bridges (B0opt), operating cycle (60 K) | 14.9 um | <= 3 um coupler tolerance (A: adiabatic/evanescent coupler) | **NO** | LAB | couple only on the Si bridge/interposer side; keep fibre attach on a CTE-matched block (implementation option) |
| mechanical | die-to-base shift at coupler, CoWoS-L + light bridges, AFTER FIX (couplers on the Si bridge, fibre on CTE-matched block) | ~0 um Si-to-Si; organic motion taken by fibre block | <= 3 um | yes | LAB |  |
| mechanical | glass panel warpage | 30-40 % lower than organic (OSAT data, sourced) | not modelled | yes | LAB |  |
| yield | package assembly yield pref Gen-1|Value|T3 Datacentre | 73 % (17 tiles, glass panel 75-85 %, A: 99.5 % per attach) | >= 50 % (A, cost screen) | yes | LAB |  |
| yield | package assembly yield pref Gen-1|Value|T3 Datacentre + tile rework | 79 % (17 tiles, glass panel 75-85 %, A: 99.5 % per attach -> 99.95 % with rework) | >= 50 % (A, cost screen) | yes | LAB |  |
| yield | package assembly yield pref Gen-2|Best|T4 Hyperscale | 63 % (48 tiles, glass panel 75-85 %, A: 99.5 % per attach) | >= 50 % (A, cost screen) | yes | LAB |  |
| yield | package assembly yield pref Gen-2|Best|T4 Hyperscale + tile rework | 78 % (48 tiles, glass panel 75-85 %, A: 99.5 % per attach -> 99.95 % with rework) | >= 50 % (A, cost screen) | yes | LAB |  |
| yield | package assembly yield base_B1 Gen-1|Value|T3 Datacentre | 12 % (17 tiles, large Si interposer raw ~13 % (A), A: 99.5 % per attach) | >= 50 % (A, cost screen) | **NO** | LAB | stitch-repair / redundancy for the big interposer (not quantifiable from public data: OPEN) |
| yield | package assembly yield base_B1 Gen-1|Value|T3 Datacentre + tile rework | 13 % (17 tiles, large Si interposer raw ~13 % (A), A: 99.5 % per attach -> 99.95 % with rework) | >= 50 % (A, cost screen) | **NO** | LAB | stitch-repair / redundancy for the big interposer (not quantifiable from public data: OPEN) |
| yield | package assembly yield base_B1 Gen-2|Best|T4 Hyperscale | 11 % (35 tiles, large Si interposer raw ~13 % (A), A: 99.5 % per attach) | >= 50 % (A, cost screen) | **NO** | LAB | stitch-repair / redundancy for the big interposer (not quantifiable from public data: OPEN) |
| yield | package assembly yield base_B1 Gen-2|Best|T4 Hyperscale + tile rework | 13 % (35 tiles, large Si interposer raw ~13 % (A), A: 99.5 % per attach -> 99.95 % with rework) | >= 50 % (A, cost screen) | **NO** | LAB | stitch-repair / redundancy for the big interposer (not quantifiable from public data: OPEN) |
| yield | package assembly yield base_B0opt Gen-1|Value|T3 Datacentre | 90 % (17 tiles, CoWoS-L >98 % (TSMC claim), A: 99.5 % per attach) | >= 50 % (A, cost screen) | yes | LAB |  |
| yield | package assembly yield base_B0opt Gen-1|Value|T3 Datacentre + tile rework | 97 % (17 tiles, CoWoS-L >98 % (TSMC claim), A: 99.5 % per attach -> 99.95 % with rework) | >= 50 % (A, cost screen) | yes | LAB |  |
| yield | package assembly yield base_B0opt Gen-2|Best|T4 Hyperscale | 88 % (22 tiles, CoWoS-L >98 % (TSMC claim), A: 99.5 % per attach) | >= 50 % (A, cost screen) | yes | LAB |  |
| yield | package assembly yield base_B0opt Gen-2|Best|T4 Hyperscale + tile rework | 97 % (22 tiles, CoWoS-L >98 % (TSMC claim), A: 99.5 % per attach -> 99.95 % with rework) | >= 50 % (A, cost screen) | yes | LAB |  |
| testability | tile known-good test | wafer-level optical test points + electrical latch read-out | KGD before attach | yes | LAB |  |
| testability | in-package self test | short/long loop-back patterns; hub counts TX vs RX changes per lane group | BIST coverage of every lane | yes | LAB |  |
| reliability | laser life with latch gating | comb/tray lasers run at slowly varying power set by the forecast; per-lane gating is done by lane switches + light routing, not by fast laser on/off | no fast thermal cycling of lasers | yes | LAB |  |
| reliability | glass through-via thermal cycling | not modelled | JEDEC-style cycling | yes | LAB |  |
| reliability | photodiode / latch ageing | 0.5 dB optical ageing reserved in the margin (A) | >= 0 dB margin end of life | yes | LAB |  |

**Result:** after fixes, every check passes except **the large silicon light interposer's yield** (base_B1 Gen-1|Value|T3 Datacentre + tile rework, base_B1 Gen-2|Best|T4 Hyperscale + tile rework). That needs stitch-repair or redundancy data that is not public, so it stays **open**. 46 items are marked LAB.

**What the fixes changed in the design (implementation options):**
- **Athermal rings, or a comb locked to ring temperature.** Plain silicon rings would need 0.1–0.35 pJ/b of heater power, far above the 0.01–0.05 pJ/b tuning charged in the hop energy. **The hop numbers assume athermal rings; this is a lab item.**
- **Link protection is required because of how the hold latch works.** A missed change is held until the next change, so an error persists. FEC (to BER 1e-15) + CRC-64 + replay + a 1 µs refresh brings silent corruption under 1 FIT per package. It costs about 3 % of lane capacity, and **that overhead is not inside the TB/s tables**: derate the raw TB/s by about 3 % when quoting net payload.
- **Metastability.** Use a 3-flop synchronizer at 2 GHz or a 2-flop at 1 GHz into the GPU clock domain. The latch itself samples on the forwarded clock.
- **Control loops** are tuned as a nested ladder (≥5× separation; gains set by `K=min(0.4/T, inner/10)`). Job placement has hysteresis and a move-rate limit to stop jobs herding.
- **Bridge-based interposer with light bridges:** put the optical couplers on the silicon bridge side, and the fibre on a CTE-matched block. Coupling straight to organic would move about 15 µm per 60 K cycle.
- **Latch-driven laser gating saves wall power only if total comb power follows total demand.** This means light routing (L3) or slow comb-power control from the hub forecast. Per-lane gating alone just blocks light. This supports L3 and the hub as the preferred picks.
- **Hub tile failure:** a watchdog falls back to reactive power and cooling control and restores the 15 % margin. The data path is unaffected.

## 9. Limits and assumptions (read before quoting numbers)

**Status:**
- Engineering estimates only. Nothing is built or measured. The HoldGate latch, the TwinPath lanes and the comb grid are unproven, so bench steps 1–3 from gpu-v5 still come first.

**Assumed values:**
- Endpoint pitch and area.
- Endpoint energy (0.085 → 0.025 pJ/b).
- The 1.0 W/mm² limit on the endpoint layer.
- The −4 °C equivalent for two-sided cooling. This one is crude, and glass conducts heat poorly.
- The +0.5 dB from glass attach.
- PDN efficiencies.
- Fibre counts.
- 40 % link use and 10 % idle power.
- CPU 0.3 kW.
- Pumps 3 %.
- T4 die area of 3,200 mm².
- Choices pass (all labelled A: in `sims/base_v6.py`):
  - Per-base sites, I/O area and losses (`BASEV`).
  - Tile re-drive 0.02 pJ/b; in-tile path-select 0.05 pJ/b; in-tile loss 0.3 dB; long-path loss 0.2 dB.
  - Hub tile 0.5–2 W.
  - Predictive margin 10 % with the hub (from ceiling-v4).
  - Tray laser −17 %, backup +2 %.
  - L1/L2/L3 effects (pumps 2.5 %, feed +3 %, storage loss 1 %, laser −10 %, link use 45 %).
  - Laser MTBF 100,000 h, 4 h swap.
  - Interference and whole-system parameters (see those sections).
- Link protection overhead (about 3 %) is not inside the TB/s tables, except in the combination tiers and cost sections, which apply the 3 % derate.
- Tiers and cost (all A:): the cost, yield and months indices in `sims/tiers_v6.py` → `assumptions`; the droop guard band of 1 point; the $ anchors and multipliers in `sims/cost_supply_v6.py` → `assumptions`.

**How the standard-base column was built:**
- The per-site cap uses the UCIe-A top spec on an 11 mm edge.
- IO power uses the measured HBM3 0.9 pJ/b, scaled linearly inside the cap.

**Not modelled:**
- Warpage.
- Signal integrity, beyond reach and pJ/b.
- Yield, which is given as a range or a simple Poisson estimate.
- Cost, except as assumption-driven indices and anchored $ estimates in the tiers and cost sections. These are not quotes.
- Compute performance: no cycle-level model.

**Also noted:**
- The rack loop's floor packing makes small levers look jumpy (±1 package).
- Brand names (Foundholt, Wardlyte) are for reference only and must never go in patent text.
