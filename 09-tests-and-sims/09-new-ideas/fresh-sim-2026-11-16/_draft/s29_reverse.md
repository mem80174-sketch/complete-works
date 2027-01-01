## 29. "Reverse" mode: run hot on purpose and store or reuse the heat (project, 12:51 AM)

**In plain words:**
- **Running hot to harvest heat doesn't pay for itself in electricity.** Chip-grade heat is too cool: at a 60 °C loop the best heat engine returns about 5–7 % as power, while each package runs about 60 % slower.
- **Where it does help:**
  - selling or reusing the heat (district or greenhouse heating, warming buildings in cold climates)
  - smoothing peaks with a heat store
  - in space, where a hotter loop shrinks the radiator

  So keep the reverse mode as a **heat-reuse and storage embodiment**, not a power source.

**Model:** `sims/reverse_cover_screen.py` → `results/reverse_cover_screen.json`, using the fixed-seed hot-combo results (best combination of the methods).

**Assumptions:**
- recovery at loop + 10 K against 25 °C ambient (A)
- heat engine / ORC at 40–50 % of Carnot (A)
- thermoelectric at 10–20 % of Carnot (A)

| Build | Loop °C | Package TB/s (vs 30 °C) | TB/s per kW, no recovery | Carnot limit | ORC 40–50 % of Carnot: net TB/s per kW | Thermoelectric: net TB/s per kW | Net vs 30 °C without recovery (best ORC) |
|---|---|---|---|---|---|---|---|
| Gen-1|today | 30 | 119.8 (+0 %) | 26.07 | 4.8 % | 26.55–26.68 (1.9–2.4 % recovered) | 26.17–26.3 | +2.3 % |
| Gen-1|today | 45 | 92.2 (-23 %) | 24.31 | 9.1 % | 25.25–25.49 (3.7–4.6 % recovered) | 24.55–24.78 | -2.2 % |
| Gen-1|today | 60 | 55.3 (-54 %) | 20.64 | 13.1 % | 21.78–22.08 (5.2–6.6 % recovered) | 20.91–21.19 | -15.3 % |
| Gen-1|today | 70 | infeasible (memory limit) | — | — | — | — | — |
| Gen-1|today | 80 | infeasible (memory limit) | — | — | — | — | — |
| Gen-2|ceiling | 30 | 15,777.8 (+0 %) | 134.06 | 4.8 % | 136.68–137.35 (1.9–2.4 % recovered) | 134.71–135.36 | +2.5 % |
| Gen-2|ceiling | 45 | 11,059.2 (-30 %) | 132.13 | 9.1 % | 137.14–138.46 (3.7–4.6 % recovered) | 133.35–134.59 | +3.3 % |
| Gen-2|ceiling | 60 | 6,340.6 (-60 %) | 131.57 | 13.1 % | 138.86–140.81 (5.2–6.6 % recovered) | 133.32–135.12 | +5.0 % |
| Gen-2|ceiling | 70 | 3,194.9 (-80 %) | 127.96 | 15.6 % | 136.45–138.75 (6.2–7.8 % recovered) | 129.97–132.06 | +3.5 % |
| Gen-2|ceiling | 80 | infeasible (memory limit) | — | — | — | — | — |

**Honest reading:**
- **Gen-2 ceiling:** TB/s per kW is nearly flat with temperature, so recovery adds +3 to +5 % net per kW at 45–60 °C.
  - But each package delivers 30–60 % less, so the same total speed needs 1.4–2.5× more packages (capital cost).
- **Gen-1 today loses** at any hot loop (−2 to −15 % net).
- **Thermoelectric recovery** is about a quarter of a heat engine's.
- **Verdict:**
  - **Earth:** run at the normal 30–45 °C loop and sell the warm water as heat (heat pumps lift it for district heating).
  - **Space:** run as hot as the memory allows (§28) to shrink the radiator.
  - **Reverse mode for power is an honest loser.** It stays as an embodiment.

**Storage units** (typical textbook properties, A):

| Store medium | Tonnes per MWh | m³ per MWh | Works at | Supply |
|---|---|---|---|---|
| water (ΔT 30 K) | 28.7 | 28.7 | <100 °C | all |
| paraffin wax PCM (latent ~200 kJ/kg, melts 40–70 °C) | 18.0 | 22.5 | 40–70 °C | US / allies / global |
| salt hydrate PCM (~150–250 kJ/kg, 30–90 °C) | 18.0 | 12.0 | 30–90 °C | US / allies / global |
| sand (cp ~0.8, ΔT 30 K) | 150.0 | 93.8 | any | everywhere |
| basalt / volcanic rock (cp ~0.84, ΔT 30 K) | 142.9 | 49.3 | any | US (Pacific NW, HI) / allies / global |
| molten nitrate salt | — | — | freezes ~220 °C: does NOT work with ≤105 °C chip loops | — |

**Second check:** water at 4.18 kJ/kg·K × 30 K = 125 kJ/kg → 3.6 GJ / 125 kJ = 28.7 t per MWh ✓.

**Reading:**
- **Salt-hydrate or wax PCM is the most compact** for a 40–90 °C loop.
- **Sand and basalt are cheapest and plentiful** (volcanic rock in the US Pacific Northwest and Hawaii) but 5–8× heavier.
- **Molten salt does not work** with chip loops: it freezes near 220 °C.
- **Latch link:** the latch-predicted heat store (the radiator stack's PCM pre-charge) uses the same media on Earth to shave peaks (parallel P4).

**Claim note:** "latch-predicted charging of a thermal store from the chip coolant, with heat export" is a dependent embodiment under the latch-activity control (B7 / E1(ii)). Heat reuse and PCM stores are prior art by themselves.
