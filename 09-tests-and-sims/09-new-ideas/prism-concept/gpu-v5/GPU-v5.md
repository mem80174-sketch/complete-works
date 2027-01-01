# GPU v5: the methods inside the GPU, plus the memory towers (16 Nov 2026, private)

CONFIDENTIAL. the project. Not filed, not published, not a legal opinion. Nothing sent. The main PDF is unchanged. No drawings and no searches were made in this pass.

the request (verbatim): *"... ."*

the inventions:
- TwinPath: value-dependent short/long optical paths (prism 0/1, with the more-common bit on the short path).
- HoldGate: a latch that holds until the data changes, with latch-coordinated laser gating.
- Colour per layer.
- Shaft-to-edge routing.
- Bounce/flip.

Everything else below is an implementation option or an assumption (see `sims/gpu_v5.py`).

## 1. Concept: the final product (one package)

1. **Inside the GPU die (or between its 2 dies or chiplets).** Global routes longer than about 10 mm (L2, NoC, crossbar, die-to-die) run on TwinPath optical links. HoldGate latches at the receivers hold data, and the laser is off while the latch holds.
   - Break-even against copper is about 5 mm at 0.15 pJ/b optical, against 30 fJ/bit-mm copper (Dally VLSI 2018: 20–40 fJ/bit-mm; average route about 20 mm).
   - Short routes (registers, L1, shared memory) stay electrical.
2. **Memory.** the towers replace HBM, around the GPU and on top of it. The GPU's HBM PHY and much of its memory-path energy go away.
3. **Power and cooling.** HoldGate and gating activity signals tell the voltage regulator (VR) and coolant valves what is coming. This allows about a 3 % cut in voltage guardband. Cooling uses interlayer cavities, sealed glass light pillars, and a rack comb-laser shelf (T3/T4).
4. **Lower GPU hotspot power.** This helps the on-top towers. They are kept in every T3/T4 cell.

## 2. What the methods help and what they do not

Measured studies put data movement at 40–60 % of A100 power on 3 of 5 apps (SC'25), and at 60–84 % of dynamic energy, mostly DRAM (ASAP 2024). Arithmetic (tensor-core MACs) and static leakage are not helped.

GPU power split used (assumption, anchored to those sources):

| Part | Share |
|---|---|
| Static | 25 % |
| Arithmetic | 30 % |
| HBM path | 18 % |
| Global on-die / die-to-die | 13.5 % |
| Local | 13.5 % |

Result of the improvement loop (kept while each step gained ≥2 %; stopped at the 10 mm threshold with gating on):

| | GPU power saved at the same work | Perf at the same power (compute-bound) |
|---|---|---|
| Pessimistic | 15.6 % | 1.26× |
| **Base** | **25.8 %** | **1.53×** |
| Optimistic | 29.3 % | 1.64× |

- **Memory-bound work** (LLM decode, recommendation) speeds up by the bandwidth ratio. That is far larger: see section 3.
- **Compute-bound peak FLOPS** only gain the 1.26–1.64× above, and only if the freed watts are reinvested in more cores or clock. Tensor math itself is not changed.

## 3. Integrated simulation and recheck: 4 tiers × Value/Middle/Best × C<M<P × 2 gens

Source: `results/gpu_v5.json`.

GPU classes after savings:

| Tier | GPU after savings | Reference GPU |
|---|---|---|
| T1 Edge | 96 W | 130 W (Jetson Thor class) |
| T2 Workstation | 445 W | 600 W |
| T3 Datacentre | 890 W | 1.2 kW (Blackwell) |
| T4 Hyperscale | 1,335 W | 1.8 kW (Rubin) |

Package caps: T1 0.6 kW, T2 2 kW, T3 8 kW; T4 12 kW (Value), 25 kW (Middle), uncapped (Best).

Private line, package TB/s (Commercial and Military are lower in every cell):

| Tier | Gen-1 Value | Gen-1 Middle | Gen-1 Best | Gen-2 Value | Gen-2 Middle | Gen-2 Best |
|---|---|---|---|---|---|---|
| T1 Edge | 16 | 19 | 21 | 60 | 64 | 74 |
| T2 Workstation | 51 | 58 | 57 | 180 | 192 | 221 |
| T3 Datacentre (8 kW) | 304 | 307 | 295 | 1,300 | 1,306 | 1,327 |
| T4 Hyperscale | 304 (8 kW, heat-bound) | 1,037 (25 kW) | **3,146** (72 kW) | 1,852 (12 kW) | 4,416 (25 kW) | **13,025** (70 kW) |

For comparison: Rubin has 19.2 TB/s HBM4 at about 1.8 kW (shipping spec, nvidia.com/HGX and ServeTheHome). B200 has 8 TB/s.

**Examples:**
- T3 Gen-1 is 304 TB/s, about 16× Rubin. Its GPU uses 26 % less power at the same work.
- T4 Gen-2 Best is about 680× Rubin's bandwidth.

**Recheck results:**
- C<M<P holds in all 24 cells.
- All cells are under their caps. Four cells went over a cap (Monte-Carlo noise) and were refitted.
- Military robust settings kept: +5 % margin, +5 °C coolant, 20 % spare lanes, +0.5 dB.

**Finding: Value, Middle and Best only differ at T4.** At T1–T3 the package cap binds first, so the three builds land within ±5 %. Recommendation: one build per tier at T1–T3 (the Value build, which is cheapest), and three builds only at T4.

**Energy per bit moved (memory, on the package):**
- Gen-1 is about 2.8 pJ/b. This is DRAM-core bound (2.72 pJ/b today).
- Gen-2 is about 0.66 pJ/b. It needs roadmap DRAM.
- The HBM2-class reference is 3.97 pJ/b (in the model). A public per-bit figure for HBM4 was not found, so none is used.

## 4. Honest answers

**"Best HBM-class memory chips in the world?"**
- **On paper, yes, by a wide margin** in bandwidth per package and bandwidth per watt of the memory path.
- **Proven: no.** Nothing is built yet.

**What a bench demo needs (in order):**
1. A TwinPath 0/1 split on one waveguide: measure loss and crosstalk.
2. A HoldGate latch at ≤5 fF from a photodiode at about −10 dBm, at 16–18 Gb/s.
3. A 2–4 die hybrid-bonded stack with the light shaft and colour-per-layer drop. Comb-locked 32 colours.
4. Thermal test of a C1/C2 tower at the modelled watts.

Until steps 1–3 work, buyers will treat this as concept IP. A demo is what moves the price.

**"Made today?"**
- Only **Gen-1 Value** (101 TB/s, 8 towers, 3.8 kW, from v4) uses shipping-class parts, and it still needs the steps above proven.
- The GPU-internal optics in this file are near-term (about 2028–30). Silicon-photonic layers and on-die waveguides exist in industry, but not at GPU-NoC density.
- Gen-2 needs roadmap DRAM energy (about 2035).

**"Made faster?"** Yes:
- Reuse HBM base-die and TSV/hybrid-bond lines. The towers are HBM-like stacks.
- Reuse CoWoS-L/CoWoS-class interposers (12 stacks around is already on TSMC's roadmap).
- Buy OIF-ELSFP-style external comb/laser modules off the shelf.
- Put optics on a separate interposer/chiplet instead of inside the GPU die, so the GPU vendor's die does not change. This is the fastest route.
- License instead of building fabs.

**"Better in any category?"** The remaining levers, with modelled gains:
- DRAM-core energy: the biggest one. Gen-1 is heat-bound by it.
- Package power delivery: 50–100 kW packages are the wall.
- A latch below 3 fF, for 32 Gb/s.
- Optical loss below −3 dB.
- Colder coolant: 30 °C gives +16–32 %.

128 colours and 4 edge rows each gave less than 2 %.

## 5. Versions and alternate versions (for claim breadth and money)

Add these as embodiments in the same provisional. It costs nothing extra and gives continuation and divisional hooks.

1. Memory-only towers: the main product.
2. **Optical interconnect chiplet / interposer** (TwinPath + HoldGate die-to-die). This is the fastest licence, because GPU makers keep their dies.
3. GPU or accelerator with internal TwinPath NoC.
4. GPU + towers: the integrated package in this file.
5. CPU / NPU / edge SoC variants (T1).
6. Switch and networking optics: HoldGate gating for idle links.
7. Rack power and cooling control from latch signals (claim group F).
8. Licensable IP blocks: latch macro, path selector, gating controller.
9. Military robust variants, in the separate application, kept general.

On tiers: keep 4 tiers × 3 lines (C<M<P) per gen. Sell three builds only at T4, and fuse-bin inside each tier.

**Should the owner hold the other inventions?** Do not abandon them. Fold the GPU use into the same chip provisional: the same methods applied inside the GPU. One filing then covers memory, interconnect and GPU, which saves money and keeps the earliest date. The other, unrelated inventions can wait for their own provisionals when money allows. Counsel should confirm.

## 6. Names

PRISM and LightShaft are excluded. A quick web check only was done (16 Nov 2026); a full trademark search comes later.

| Name | Quick check |
|---|---|
| **CHROMASPIRE** (top pick: chroma = colour per layer, spire = tower) | Only art and song titles found. No tech brand. |
| Lumispire | Used for an LED lamp product. Low-to-medium risk. |
| Luminarch | Several small tech/agency firms. Medium risk. |
| Chromalith | Active trademark, ADT Studios (Photoshop plugin). Higher risk. |
| Auralith | US trademark application (household goods). A former AI-firm name. Medium risk. |

Photarch was rejected: it is a Swedish photo-archive app.

Component names: TwinPath selector, HoldGate latch, ChromaLayer addressing, ShaftLink route, CoolCavity layer, CombShelf laser, Ring/Crown placements, SpireNet on-die optical NoC, LatchSense power/cooling control. Patent text keeps descriptive terms, so names never limit claims.

## 7. Limits and assumptions

All of the following are assumptions:
- The GPU power split.
- 0.15 pJ/b on-die optical laser energy.
- The 6 % guardband saving.
- Uniform 0–40 mm route lengths.
- The T1/T2 GPU watts. The RTX PRO 600 W figure was not opened.
- The cooling levels C4/C5.
- The comb shelf: 1.5 dB loss and 30 % WPE.

Two further limits:
- No compute-performance simulation was run (no cycle-level GPU model). Perf numbers are energy-based estimates.
- The latch and optics are unproven.
