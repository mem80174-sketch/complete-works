## 20. Sound, frequency and vibration (the idea, 10:40 PM)

*In plain words: we tested whether sound, vibration or frequency tricks beat anything in the design. Mostly they do not. Three small helpers are worth keeping, and each is tied to your latch signal.*

project asked (10:40 PM, verbatim): "?" At 10:42 PM added: "". The idea is logged as the in `IDEA-PRISM-OPTICAL-STACK.md`, after a backup. Script: `sims/acoustic_screen.py`; results: `results/acoustic_screen.json`. Part 1 is a real rerun of the vent model. Part 2 uses formulas with public anchors. **(A)** marks an assumption.

### 20.1 Results at every level

| Level | Option | Speed / TB/s | Power / heat | Cost / yield | Verdict |
|---|---|---|---|---|---|
| Package + tray (vented enclosure) | **Piezo fast valve** (5–50 ms instead of 0.2 s, A; public piezo valves: 0.7 ms microvalve, <10 ms class) | No extra TB/s: the margin is already at its 5 % floor | Guard 1.1–2.0 K → 0.01 K. Rack power **−1.69 → −1.82 %** (training) and **−1.06 → −1.22 %** (inference) | Piezo valves cost more than solenoids (A); same count of valve points | **Small win (+0.12–0.16 points of rack power).** Keep |
| Package (air builds, T1/T2) | **Synthetic jets / piezo fans / acoustic streaming** | Air jets: h 72–650 W/m²K → 0.3–2.9 W/cm² at 45 K. That is **26–231× short** of the 75 W/cm² GPU average. As a booster in the T2 air workstation: +9–22 % channel h for 1.6 W → about **+2–4 % thermal budget (A)** | +1.6 W per 20 jets | Low | **Loses as main cooling. Small win as an air-workstation booster** |
| Package (two-phase / immersion / space only) | **Ultrasonic boiling enhancement** | Critical heat flux **+31 to +106 %** (public: Georgia Tech 183 W/cm² plain / 460 textured; 45 → 72 W/cm² in ethanol; 107 → 191 W/cm² VIBE). Textured + acoustic covers a 300 W/cm² hot spot | Transducer power not public (A) | Moderate | **Not needed in the single-phase design.** The embedded channels already hold the 3 W/mm² hot spot at 48 °C. **Useful in a two-phase or space variant**, where acoustics can replace buoyancy for bubble removal |
| Package / tray | **Piezo micropumps** | Need about 119 L/min per Gen-2 Best package vs ≤1 L/min (A) | — | — | **Loses (119–12,000× short)** |
| Optics | **Acousto-optic modulator / switch / tunable filter** | Rise time = 0.66 × beam ÷ sound speed. Best case (GaP, 10 µm beam) ≈ 1 ns → ~0.67 Gb/s vs 25–32 Gb/s lanes (**37–48× short**) | ~750–1,500 pJ/b at 0.5–1 W drive vs 0.16–0.38 pJ/b (**~2,000–9,000× worse**) | Bulk crystals; low yield at array scale (A) | **Loses as a data path.** Possible only as slow (µs) colour or route reconfiguration, e.g. swapping a failed colour or lane at the shaft switch |
| Latch | **Acoustic (Brillouin) light storage** | Holds 3.5–40 ns, read-out 15–32 % | Needs strong pump light | Research only | **Loses** to HoldGate's hold-until-change |
| Package / board | **MEMS / acoustic resonator clock** | 7 fs jitter = 0.02 % of a 31 ps bit, the same as quartz | Same | Same | **Equal alternate, no gain** |
| Latch | **MEMS mechanical bistable latch** | 10⁴–10⁶× too slow for data | Zero hold power | — | **Loses for data.** Only set-and-forget states (lane map, fuse-bin, safe state) |
| Board | **SAW / BAW signal paths** | 50 MHz–1 GHz bandwidth; 90–330 ns delay per mm | — | — | **Loses**; RF and management radios only |
| Tray / rack | **Vibration energy harvesting** (50–1,450 µW/cm³ public) | — | 0.5–15 mW per tray = **4×10⁻⁹ to 1×10⁻⁷** of tray power | — | **Useless for energy.** Can power battery-free sensors |
| Pump, valve, fan, solder joints (tray / rack / case) | **Vibration / acoustic health monitoring** | — | — | $5–30 per sensor (A). Valve failures 0.06–2 per rack per year (vent-sim MTBF range) | **Keep (reliability).** The latch signal says what each pump or valve *should* do next. A vibration signature that disagrees flags a stuck valve, cavitation or bearing wear early |

**Second checks.**
- Acousto-optic rise time: the formula gives 60 µm in TeO₂ → 9.4 ns. G&H's AOMO 3200-121 datasheet gives 14 ns at 60 µm. That is the same order, and the formula is the optimistic side.
- Synthetic-jet flux: 650 W/m²K × 45 K = 2.9 W/cm², by hand.
- Piezo-valve saving: the same vent model and seed as §9. The valve time constant is the only change.

**Plain answer to the question.**
- No sound, vibration or frequency method beats light for moving the data, or liquid for removing the heat.
- Three things help a little and are worth claiming as alternates:
  - fast piezo valves driven by the latch signal
  - ultrasonic bubble control in two-phase or space versions
  - vibration health checks steered by the latch signal

### 20.2 Claim-alternate notes (drafts for counsel; project decides)

Each note ties the acoustic part to **the** methods. On its own, the acoustic part is prior art.

1. **Latch-signal-timed piezo flow control.** A piezoelectric valve, flap or synthetic jet is opened or driven *ahead of* a heat rise. The timing comes from the HoldGate latch change-count / gating signal of the optical memory links.
   - Prior art to distinguish: **US 2020/0049388** (piezo MEMS cooling elements driven by predicted heat generation, very close); IBM US 8,909,383 (instruction-rate workload forecast); US 2012/0073788 (synthetic-jet frequency control); US 2015/0104310 (synthetic-jet health tracking); workload-hint sub-ambient cooling.
   - **The hook is the signal source** (latch change counts at the optical links) together with latch-gated light. Generic "predicted heat" is taken.
2. **Acoustic bubble control in two-phase / immersion / space versions, gated by the latch signal.** Ultrasound is applied to the boiling surface under the memory towers or GPU only when the latch signal predicts a burst.
   - Prior art: **US 12,010,816** (piezo transducer on microchannel boiling surface, server-rack controller); **US 2016/0286694** (ultrasound-assisted immersion cooling with heat/workload-triggered transducers); US 10,563,931; CN110487095B.
   - Keep it narrow: the latch signal, plus placement under the stacked optical memory.
3. **Vibration / acoustic health check of pumps and valves against the latch-predicted command.** Prior art: US 2015/0104310 and general predictive-maintenance art. The comparison against the *latch-predicted* actuator state is the hook.
4. **Acousto-optic colour / route reconfiguration at the shaft switch, commanded by the latch / hub controller** (slow spare-lane swap, not data).
   - Prior art: AOTF WDM routing (Bellcore US 5,173,794 and US 5,002,349; US 6,016,216; Lucent US 6,052,497); wavelength-routed memory (WO 2022/265796 A2, AWGR to stacked memory).
   - Low value. Keep it as one line in an "any switching element: thermo-optic, electro-optic, MEMS or acousto-optic" list.
5. **Clock reference "quartz or MEMS resonator"**: one-word alternate, no claim value on its own.

**Ownership note.**
- The idea of bringing sound, vibration and frequency into the system is logged as **the (10:40 PM)**.
- The device values, valve speeds and placements above are project-tooling **implementation options**.
- Whether those details make anyone else a co-inventor, or count as obvious engineering, is a question for counsel. It cannot be settled by labelling here.
