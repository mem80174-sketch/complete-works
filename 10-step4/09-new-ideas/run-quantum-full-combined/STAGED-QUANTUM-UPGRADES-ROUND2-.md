# Staged Quantum Upgrades Round 2 (-)
Status: HELD - collecting the designs for all 4 quantum upgrades before running the Round-2 combined simulation + real prior-art screen.

## Upgrade #1 - LOCKED (Dec 17 2026, 22:00 PT): Breaking Diamond's Light Trap (45% -> 85-95%+ Collection)
- **Primary extraction stack (test individually and combined):**
  1. Concentric bullseye Bragg rings + bottom mirror.
  2. 1D photonic-crystal nanobeam Purcell cavity integrated into pre-stressed diamond arches.
  3. Carved diamond solid-immersion dome / inverted cone-horn exit geometry.
- **the refraction-mapped secondary recapture & bounce-zone redirection :**
  - Use exact Snell's law / ray-traced diamond internal-reflection coordinates (`n = 2.417`, critical angle `24.44 deg`) to map the precise facet bounce zones where trapped photons strike.
  - Place **targeted recapture taps** directly on those bounce zones: either electro-optic / serrodyne waveguide pickups (same hardware shifting `737.003 nm`) or superconducting/photodiode recapture nodes (heralding/syndrome pickup so stray photons are not wasted).
  - Coat secondary bounce zones with **micro-deflector dots, flat multi-layer dielectric film covers, or shaped angled reflectors** to bounce trapped photons back into the primary exit cone or into the side recapture channel.


## Upgrade #2 - Killing the 30.56% Serrodyne Loop Loss (IN PROGRESS - , 2026-12-17 22:06 PT)
- project selected: ALL 3 levers PLUS combos and hybrids:
  1. Zero-flyback dual-arm / quadrature serrodyne shifter
  2. Ultra-low-loss < 0.1 dB/pass BTO/TFLN waveguide loop + direct 0-pass Crystal-LightGate bypass lane
  3. Tighter static pre-narrowing (pre-stressed diamond arches + DC Stark + 128-ch HyperID color-binning so 90%+ pairs need 0 passes)
  - Plus combos and hybrids across all 3.
- the design questions to also include in the Upgrade #2 sweep:
  - Multiple loops / interconnected multi-loop topologies (e.g., coarse + fine cascade, dual-ring Vernier, parallel multi-lane banks, shared bypass bus).
  - Loop geometry (shape & size: racetrack vs Euler-bend stadium vs circular ring vs spiral; bend radius vs waveguide length vs footprint vs bending loss).
  - Entry-point 1/0 switching lever / coupler idea (project has an idea coming next message - wait to capture before locking #2!).

### the Addition to Upgrade #2: Split-Path Parity Entry Gate + Rounding-First Multi-Entry Buffer 
- **2-Entry Parity Split (two variants to benchmark side-by-side):**
  - Variant A: Lane 1 handles `0` and `2` (zero-bypass + even/2-step); Lane 2 handles `odds` (`1, 3, 5...`).
  - Variant B (reversed): Lane 1 handles `0` and `1`; Lane 2 handles `evens` (`2, 4, 6...`).
  - Benefits to test: faster parallel intake when bursts of `1`s or `0`s arrive, halved per-arm switching rate / no sawtooth reset collision, and short optical hold/storage buffering in one arm while the other processes or clears.
- **Multi-Entry (> 2 lanes: `0`, `odd`, `even` + multi-bucket) with Rounding-First "Filler / Lowest-First" Routing:**
  - Incoming offset/pulse rounds to its nearest entry bucket (`0`, `odd`, or `even`) first.
  - Whichever bucket it hits first accumulates to the target filler amount and/or always drains the lowest-pass/lowest-cost bucket first.
  - Handles bursty/random arrival distributions deterministically without photon drops.
- **Upgrade #2 STATUS: LOCKED IN (2026-12-17 22:18 PT).**

## Upgrade #3 - True 4 K Qubit Species (LOCKED IN - , 2026-12-17 22:34 PT)
- project selected: ALL 3 species PLUS combos, hybrids, and portfolio cross-pulls:
  1. Diamond `SnV-` (Tin-Vacancy) + High-Strain `SiV-` on pre-stressed diamond arches
  2. Silicon telecom color centers (`T-Center`, plus `G-Center` and `W-Center` comparison) AND physical optical junction comparison (`T-junction` vs `Y-branch` vs `3-way / 6-way star *` multi-branch splitters)
  3. Silicon-Carbide (`SiC` divacancies / silicon vacancies)
  - Plus Dual-Species Hybrids (e.g., `SnV-` compute core + `Si T/G/W` telecom gateway).
- the added levers for #3:
  - Steady & 3-axis magnetic bias fields / 3 magnetic forces (Zeeman alignment, clock-transition noise-suppression sweet spots, individual emitter tuning).
  - Cross-pull from previous portfolio steps (pre-stressed arches, Cu foam + braided thermal wrap, micro-window hex walls, magnetic/force items from Step 4 portfolio) AND Hex-Body Capsule Dome outer cryostat/facility enclosure & active/breathable warm-stage skins.
- **Upgrade #3 STATUS: LOCKED IN (2026-12-17 22:34 PT).**

## Upgrade #4 - Tier-2 Overflow, T-Gate Magic-State Factories & Q-FADING-NOISE-1 (LOCKED IN - , 2026-12-17 22:44 PT)
- project selected: ALL 3 levers PLUS combos and hybrids:
  1. Fast Tier-2 Overflow Decoder (`< 100 ns` union-find / graph fallback paired with **Para-Shotty** optical Tier-1)
     - **the added Para-Shotty benchmark:** Compare (a) pure first-shot wider/fuller optical spread (`~3.55 ns` latency, cuts Tier-2 overflow even lower), (b) miss-reuse Tier-1.5 recycled optical pass (`~7 ns`, reuses unmatched probe light), and (c) hybrid wide first-shot spread + next-cycle optical energy recycle (recapturing misses for the next clock cycle without adding latency to the current round).
  2. Compact Hex 2D Color-Code `T`-Gate Magic-State Factory (transversal Clifford savings vs surface codes).
  3. First real coherence physics sim of **`Q-FADING-NOISE-1`** (timed fading-dot capsules + **short-burst wave-interference tuning and controlled bounce-back cancellation** against `4 K` phonon/spin noise).
- **Upgrade #4 STATUS: LOCKED IN (2026-12-17 22:44 PT).**
- **HOLDING:** All 4 upgrades locked and staged; waiting for the explicit "run" before launching the Round 2 physics sim + real prior-art screen.

### the Addition to Upgrade #4: Multi-Barrel Tripod Para-Shotty 
- Fit **2 smaller barrels per tripod leg (`3 x 2 = 6` barrels)** or **3 smaller barrels per tripod leg (`3 x 3 = 9` barrels total)** onto the 120-deg 3-way tripod (driven from 1 master laser via ball/biconcave fan-out).
- Native Hex 2D Color-Code mapping: 3 tripod legs = 3 check colors (Red, Green, Blue); 2-3 sub-barrels per leg = parallel error-weight tiers (`w=1`, `w=2`, `w=3`/boundary chains) all firing simultaneously in `~3.55 ns` with much lower per-barrel fan-out loss than one giant barrel, plus optional next-cycle miss-light recycle.
- Benchmark `1` mega-barrel vs `6`-barrel (`3x2`) vs `9`-barrel (`3x3`) tripod Para-Shotty head-to-head in Upgrade #4.

## LAUNCHED (2026-12-17 22:49 PT)
- project approved full Quantum Round 2 Upgrades (1-4) + full Step 4 all-against-all combine (including dome items) + real prior-art screen.
