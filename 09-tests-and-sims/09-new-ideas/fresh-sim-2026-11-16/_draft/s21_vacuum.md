## 21. Vacuum, space and the radiator (the ideas, 10:43 and 10:44 PM)

*In plain words: a vacuum helps in only a few places. In space, the radiator is the real limit. Your latch signal and a design that tolerates heat are what shrink it.*

project wrote (verbatim):
- 10:43 PM: ""
- 10:44 PM: ""

Both ideas are logged as the in `IDEA-PRISM-OPTICAL-STACK.md`, after backups.

Scripts: `sims/vacuum_screen.py` and `sims/radiator_screen.py`. Results: `results/vacuum_screen.json` and `results/radiator_screen.json`. The space rows use the RNG-fixed rack study. Assumptions are marked **(A)**.

### 21.1 Vacuum at every level

| Level | Option | Result | Verdict |
|---|---|---|---|
| Optics | Evacuated light path or gap | Loss is the same as dry air. Light is 0.03 % faster than in air. Each uncoated face reflects some light: glass 0.15 dB, SiN 0.5 dB, Si 1.6 dB. **A vacuum, like air, keeps a 45° glass prism face reflecting by itself (TIR).** Coolant, underfill or oxide behind the face destroys TIR (see §22.3) | **Neutral to small win.** A sealed vacuum or dry-gas gap also stops fogging, dust and outgassing films on the prisms. Claim "a free-space path of air, dry or inert gas, or vacuum" |
| Package / base | Vacuum-gap thermal break between GPU and towers | Across a 1 mm gap at ΔT 25 K: air 650 W/m², aerogel 375, vacuum with low-e faces 6.5 (**58–100× better**). But that is only 0.04–0.07 W per cm² of facing wall even with air. Heat really crosses through the base and wiring (about 0.2 W in a glass-core strip example), and a gap does not stop that | **No TB/s gain** in liquid builds. The intercept die already separates the heat paths. Small value in air-cooled and space builds. Claim the thermal break as "gas, aerogel or vacuum" |
| Case (Earth) | Vacuum-sealed enclosure | Walls carry 101 kN/m² (about 10 t per m²). The vents in §9 stop working. Radiation alone from a 60 °C case sheds about 225 W/m², so a 126.5 kW tray would need about 560 m². Liquid must still leave through the wall | **Loses** against a dry-nitrogen case at 1 atm, which gives the same benefits: no condensation, dust or oxidation. Keep only as a space or harsh-site embodiment |
| Latch drive / laser drivers | Vacuum-channel transistors (NASA Ames) | 0.45–0.46 THz, radiation-immune, but they run at 2–7 V, so each switch costs 8–100× the energy. Devices exist on wafers; no flip-flop yet (NASA, 2025) | **Loses today.** A far-term rad-hard option for space builds |
| Spreader / tray | Heat pipes and vapour chambers (already vacuum devices) | 3 K worse than copper at the 3 W/mm² hot spot (§16 spreader sim) | Use them to carry heat over a distance (tray → radiator in space, air workstations), not at the hot spot |
| System | Space / orbital (radiation only) | See 21.2 | The radiator sets the size |

### 21.2 Radiator: sizes, using the methods

**Flux** (two-sided panel, absorbed sunlight and Earth glow 150 W/m², A):

| Radiator temperature | ε 0.8 | ε 0.9 | ε 0.95 |
|---|---|---|---|
| 25 °C | 567 | 656 | 701 |
| 45 °C | 779 | 896 | 954 |
| 60 °C | 968 | 1,107 | 1,177 |
| 80 °C | 1,261 | 1,437 | 1,526 |

Values are W/m². Second check: Starcloud's white paper gives about 633 W/m² net at 20 °C, which lies between our 15 °C (554) and 25 °C (656) rows.

**Area needed (ε 0.9):**

| Load | 25 °C | 45 °C | 60 °C | 80 °C |
|---|---|---|---|---|
| Gen-2 ceiling package, gated (72.6 kW) | 110.6 m² | 81.1 | 65.6 | 50.5 |
| Gen-2 Value T4 package (12 kW) | 18.3 | 13.4 | 10.8 | 8.3 |
| Gen-1 T2 workstation package (2 kW) | 3.0 | 2.2 | 1.8 | 1.4 |
| 1 MW rack | 1,523 | 1,117 | 903 | 696 |

Allow about +40 % for coating wear over 5 years (IEEE Spectrum).

**Which build gives the most TB/s per m² of radiator** (Gen-2 ceiling, RNG-fixed rack steps, A radiator temperature 15 K below the coolant inlet):

| Build | Package TB/s | TB/s per m² of radiator |
|---|---|---|
| S0 baseline | 10,813 | 95.3 |
| S2 latch-predicted coolant | 11,502 | 95.8 |
| **S3 + latch-gated light** | 11,502 | **104.0 (+9 %)** |
| S5 warm 45 °C loop | 9,830 | **104.8** |
| S6 cold 30 °C loop (best on Earth) | 14,057 | 82.4 (−21 %) |

**In space the best build changes.** The cold "top speed" loop that wins on Earth loses 21 % per m² of radiator. **Latch gating and a warm loop win.**

**The levers on the radiator:**
1. **Latch-predicted heat store (size for average heat, not peak).** On the §9 activity traces, average heat is 81–86 % of the peak (72–77 % of full power). A store pre-charged and drained from the latch signal cuts radiator area by **13.6–18.7 %**. That needs only about 13–19 kg of wax-type phase-change material per MW rack (A: 200 kJ/kg; 600 s trace).
2. **Signal-switched variable emissivity / deployable panels.** At idle, heat drops to 35 % of full. A fixed panel would then over-cool the loop about 2.9×, so heaters or bypasses are needed. Holding the loop temperature needs emissivity to swing from about 0.32 to 0.9 (Δ ≈ 0.6). Public devices reach Δ 0.3–0.8 (EclipseVED electrochromic 0.8 in the 7–12 µm band; ESA/CNES electrochromic 0.3, VO₂ 0.4). Switching **ahead** of each burst from the latch signal avoids a cold-coolant dip when the burst starts.
3. **Hotter radiator — the biggest lever.**
   - Going from 25 °C to 60 °C cuts area by about **40 %**; going to 80 °C cuts it by about **55 %**.
   - The limit is the memory: DRAM at 85 °C today.
   - A heat pump also shrinks the radiator, to 767 m² per MW at 100 °C. But it adds 13–40 % power that the solar array must supply. Counting array area (A: 2.45 m² per kW), the total is never smaller than a plain 25 °C radiator (e.g. 60 °C: 1.09 + 0.51 = 1.60 vs 1.52 m² per kW).
4. **Shapes.**
   - A flat, two-sided fin that sees only deep space is best per projected area and per kg.
   - V-grooves and honeycomb raise the effective emissivity of a *low-ε* metal surface, but they never beat a black flat panel of the same projected area.
   - Body-mounted boxes or cylinders see themselves and the Earth: about 30–50 % less flux (A).
5. **Coatings.**
   - White ceramic (Z-93 type): ε ≈ 0.9, solar absorptance 0.15–0.2.
   - OSR (second-surface mirror): ε ≈ 0.8, absorptance 0.08.
   - SiC or AlN ceramic panel: ε ≈ 0.85–0.9 (A). Rigid, and tolerant of atomic oxygen and UV.
   - A stable ceramic surface could cut the 40 % end-of-life margin to about 10–15 % (A). **This is where §16 ceramics pay off in space.**

### 21.3 Does project need to invent something better?

- **The radiator itself cannot be beaten.** Stefan–Boltzmann fixes W/m² at a given temperature and emissivity, so no shape or material beats a black, two-sided fin.
- **Where a new invention could beat existing designs:**
  - **(a) Memory towers and latches that tolerate 95–105 °C instead of 85 °C.** This is a hot-tolerant HoldGate / DRAM tower, and it would shrink every space radiator by 40–55 %. It is the single most valuable invention target for space. It also helps on Earth with warm-water heat reuse.
  - **(b) The system combination:** latch-signal-predicted routing into a phase-change store, plus signal-switched emissivity or deployable panel sections. These parts exist separately; the latch signal as the controller is the hook.
- **Prior art to distinguish:**
  - variable-emissivity radiators: Boeing US 7,691,284; MPB US 7,761,053; US 2011/0111147; EclipseVED
  - orbital AI compute with large deployable radiators: Starcloud / Lumen Orbit white paper; Google Suncatcher; SpaceX AI1 public statements
  - phase-change thermal storage: common spacecraft practice
  - space vacuum electronics: NASA Ames NVCT
  - hollow / air-gap optical vias in memory stacks: Micron US 2024/0268131 A1

**Claim-alternate notes (drafts for counsel; project decides):**
1. A space or vacuum version of the optical-memory package in which the latch change-count / gating signal pre-charges a thermal store and/or switches radiator emissivity or panel deployment ahead of load.
2. A free-space prism path of air, dry gas or vacuum. In a vacuum version, glass prism faces may rely on TIR. Otherwise they are mirror-coated, or made of silicon or LN (§22.3).
3. A thermal break between GPU and towers of gas, aerogel or vacuum.
4. Hot-tolerant towers as the enabler for a smaller radiator. This is an invention target, not yet an invention.

The ideas are the (logged 10:43 and 10:44 PM). The numbers, placements and coating choices are project-tooling implementation options. Inventorship is a question for counsel.
