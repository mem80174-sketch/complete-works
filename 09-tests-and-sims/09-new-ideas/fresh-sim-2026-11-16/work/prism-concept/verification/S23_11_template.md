### 23.11 Addendum: further speed-neutral heat levers (direction)

This addendum records the direction on **12 November 2026, America/Los_Angeles** (verbatim): "Can we improve the 3 designs" and then "Try please 🙏". Per-bit rates are **not** lowered (C 16, P 18, M 17 Gb/s), and widths stay at 8,192 / 10,240 / 12,288 bits. The inventive elements are unchanged. **Every lever below is an implementation option or engineering note, not the conception.** All numbers are **engineering estimates** (`verification/thermal2.py`, `thermal2_results.json`).

**Thermal model (new, replaces the flat 75 W / 160 W envelopes of 23.3):**
- **Ladder:** a 1-D thermal resistance ladder of the base die plus 16 DRAM dies (121 mm²), with a top cold plate and an optional bottom (base/interposer/substrate) path.
- **Limits:** DRAM limit 85 °C with 40 °C coolant, i.e. a 45 K rise. The 85 °C figure is the standard DRAM normal-operating limit, taken from reference knowledge and not reopened in this run. The coolant temperature is an assumption.
- **Calibration:**
  - The baseline (single-sided cooling, MR-MUF micro-bump stack, weak bottom path 3 K/W) is set to a **75 W** ceiling, the published HBM4 per-stack envelope.
  - Hybrid bonding is set to cut whole-stack thermal resistance by **20%** (conservative end of the published 20–35%). This fixes the micro-bump interface at ≈0.040 K/W and the top path at ≈0.50 K/W.
  - The hybrid-bond interface is 1.2 mm²·K/W (published test structure), ≈0.010 K/W.
- **Ceiling rule:** the ceiling is the stack power at which the hottest die reaches 85 °C, for each version's own heat distribution.
- **Verdict rule:** feasible ≤ 85% of ceiling (15% headroom); marginal ≤ ceiling; not feasible above.

**Levers evaluated:**
- **(a) Two-sided cooling** (a cold path through the base and substrate as well as the top). Bottom path assumed 1.0 K/W, with sensitivity 0.6–2.0 K/W (assumption). Ceiling ≈74 → **≈107 W** alone.
- **(b) Better inter-die interfaces: hybrid (Cu–Cu / Cu–oxide) bonding instead of micro-bumps and underfill.** Published: ≈20% (review) to 35% (SK hynix) lower stack thermal resistance vs MR-MUF, and 22.8% vs micro-bump. One ECTC 2023 report gives less than 20% of conventional, which is not used because it is far outside the other figures. Ceiling ≈74 → **≈93 W** alone.
  - **Thinner DRAM dies by themselves barely help:** silicon (k ≈ 148 W/m·K) is not the bottleneck, and 35 → 25 µm changes stack resistance by ≈1%.
  - The real gain is removing the bond and underfill layer. SK hynix notes hybrid bonding even allows a thicker core die.
- **(a)+(b) together:** ceiling **≈125 W** (≈102 W if the bottom path is weak at 2.0 K/W; ≈153 W if strong at 0.6 K/W).
- **(d) Move the electro-optic path-select (switch) die off the stack**, onto the interposer beside it or onto the GPU-side die. Its drivers and the modulator/mux light losses then dissipate outside the stack. It costs ≈1 dB extra coupling, so external laser power rises ≈26%. In-stack heat falls ≈11–12% (C-8192: 95 → 84 W).
  - Also credible but not modeled: dedicated hotspot heat paths (SK hynix reports >30% extra local reduction near the PHY) and thermal dummy bumps / higher-k molded underfill (MR-MUF lowered peak temperature 14 °C vs TC-NCF in a published comparison).
- **(c) Finer-grained DRAM banks and subarrays** (more, smaller grains with a dedicated narrow data path). Published Fine-Grained DRAM (O'Connor et al., MICRO 2017) cuts row activation 909 → 227 pJ and on-die data movement 1.51 → 0.98 pJ/b vs HBM2.
  - Applied to today's HBM2 core, that is 2.72 → ≈1.28 pJ/bit.
  - Applied on top of the 2035 roadmap core, that is 0.57 → **≈0.27 pJ/bit**. This **may double-count**, because the roadmap projection may already assume such changes, so it is shown only as an optimistic case and not used for the main verdict.
  - Speed-neutral: it does not change per-bit rate or TB/s.

**Before vs after** (6.0 dB budget, roadmap-class DRAM energy, 0.57 pJ/b, for the before/after columns). "Before" is the Section 23.4 design judged against the new calibrated single-sided ceiling. The earlier 160 W "advanced cooling" figure was a projection, and the physics ladder now gives ≈125 W for two-sided cooling plus hybrid bonding.

{{T1}}

Lever-by-lever detail (in-stack W / ceiling W, verdict):

{{T2}}

**What this means:**
- **The 8,192-bit versions (C, P, M) become feasible** with two-sided cooling plus hybrid bonding plus an off-stack switch die, at roadmap DRAM energy: 84–94 W in-stack against a ≈125 W ceiling. **C-10240 is feasible (narrowly); P-10240 and M-10240 are marginal.**
- **The 12,288-bit versions do not become safer under this calibrated model.** At 126–140 W they sit at or above the ≈125 W ceiling. They only fit with a strong bottom heat path (0.6 K/W → ≈153 W ceiling: C feasible, P and M marginal) or with lever (c).
- **≤ 75 W in-stack** is reached **only with lever (c) on top of roadmap DRAM** (optimistic): all nine come out at 44.5–73.6 W. The 8,192-bit versions (44.5–49.1 W) would then be feasible even with ordinary single-sided cooling.
- **At today's DRAM energy (2.72 pJ/b), no version is feasible** (C-8192 ≈366 W after all levers). Even with fine-grained DRAM on today's process (≈1.28 pJ/b), C-8192 is ≈177 W, which is over the ≈125 W ceiling.
- **Total package heat rises slightly with lever (d)** (e.g. C-8192 243 → 277 W), because the laser works ≈1 dB harder and the switch drivers move outside the stack. The heat is moved out of the memory, not removed.

**Link, timing, WDM rerun:**
- **Link:** with the +1 dB coupler of lever (d), the worst-lane launch stays ≈10.4–10.6 dBm (C/P) and ≈7 dBm (M), under the 100 mW (20 dBm) per-line class. Feasible at 6.0 dB.
- **Timing:** inside the stack the geometry is unchanged, and hybrid bonding shortens stack height (published ≥15%), which slightly shortens paths. The off-stack switch die adds a fixed, length-matched delay, not skew. **The top-latch deskew still holds within one period** (99.9th-percentile skew ≈34 ps unequalized, ≈10 ps length-matched, vs 55.6–62.5 ps).
- **WDM:** unchanged (32 colors at 100 GHz from one comb, ≈0.16 dB median penalty).

**Remaining risks:**
1. Every "feasible" still depends on **roadmap-class DRAM energy**. None is feasible at today's.
2. The **bottom heat path** in two-sided cooling is an assumption (0.6–2.0 K/W). It decides whether the 10,240- and 12,288-bit versions fit.
3. **Hybrid bonding of 16-high stacks** is still being qualified industry-wide.
4. **The photodiode-driven top latch** (−10 dBm assumption) is still unproven.
5. The ladder model is 1-D, with no lateral hotspots and no refresh-rate increase at high temperature.

Private written-concept material only. Not filed, not published, not a legal opinion. FIG. 14 is new.
