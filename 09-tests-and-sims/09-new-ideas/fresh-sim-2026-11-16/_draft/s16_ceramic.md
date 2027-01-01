## 16. Ceramic options (the idea, 9:28 PM)

*In plain words: today's ceramics do not beat glass as the main AI base, but they are the best choice for rugged, military and space versions, and they widen your claims.*

project asked (9:28 PM, verbatim): " 🤔". It is logged as the idea.

Scripts: `sims/ceramic_base_run.py`, `sims/spreader_sim.py`, `sims/ceramic_screens.py`. RNG-fixed results are in `results/ceramic_rngfix/`; the first, pre-fix run is in `results/ceramic/` (same conclusions, within 0.3 %).

Assumptions **(A)**:
- **Cost per area (relative to glass):**
  - AlN 1.2 (range 0.9–1.6)
  - LTCC 0.9 (range 0.7–1.2)
- **Base yield:**
  - AlN 0.82
  - LTCC 0.78
- **Time to first unit:**
  - AlN 24 months
  - LTCC 18 months
- **Panel and wiring limits** come from public data:
  - LTCC fired size is at most about 100 × 100 mm (TTM)
  - LTCC lines/spaces are 100/150 µm (DuPont 951)
  - glass panels are 300 × 400 mm with 2/2 µm lines

### 16.1 (a) Ceramic as the base / interposer, next to glass and silicon

Gen-2 Best T4, RNG-fixed, preferred towers. Rack figures are not derated.

| Base | Package TB/s | Rack TB/s per kW (× VR NVL72) | Min yield (A) | Cost per TB/s index (A) | Months to first unit (A) | Link pJ/b at ceiling |
|---|---|---|---|---|---|---|
| **B2 glass core (preferred)** | **14,754.3** | **103.3 (16.7×)** | 63.8 % | **2.26** | 30 | **0.160** |
| B1 large silicon | 9,727.4 | 68.1 (11.0×) | 11.6 % | 63.6 | 24 | 0.38 |
| B0opt bridges | 9,162.1 | 73.3 (11.9×) | 87.3 % | 3.64 | 18 | 0.196 |
| **AlN co-fired, today's sheet** | 9,727.4 | 68.1 (11.0×) | 73.1 % | 4.89 (3.70–6.49) | 30 | 0.196 |
| **LTCC** | 8,794.0 | 61.6 (10.0×) | 69.5 % | 4.30 (3.37–5.69) | 24 | 0.196 |
| AlN if panels reach glass size (sensitivity) | 14,705.2 | 102.9 (16.7×) | 65.4 % | 3.69 (2.81–4.87) | 30 | 0.196 |

**Other cells:**
- Gen-2 Middle T4: glass 4,262.4, AlN 3,693.7, LTCC 3,107.1.
- Gen-2 Value T3: glass 1,271.8, AlN 1,244.2, LTCC 973.4.
- Gen-1 T3 and T1 Edge are the same on every base, because those cells are heat-bound, not base-bound.

**Why ceramics lose here.**
- The loss comes from **sheet size and wiring density** (I/O area and sites), not from the optics.
- An AlN panel the size of a glass panel almost matches glass (14,705 vs 14,754), but costs about **+63 % per TB/s**.
- **Second check:** with sites and I/O area set equal to glass, the AlN run matches glass within 0.3 %. That confirms the gap is all geometry.

### 16.2 (b) Heat spreaders

3-D finite-volume sim, checked by a 2-D axisymmetric run (agree within ~3 %). Hot spot 1 mm², 3 W/mm² on a 1 W/mm² background, h = 30k W/m²K.

| Spreader | Peak °C | vs Cu + indium (60.24) |
|---|---|---|
| Embedded die microchannels (already in C4/C5) | 48.13 | −12.1 K |
| Bare die + liquid-metal TIM | 48.93 | −11.3 |
| CVD diamond 0.5 mm | 54.50 | −5.7 |
| Cu-diamond | 56.29 | −4.0 |
| SiC | 59.44 | −0.8 |
| BeO (toxic dust; not recommended) | 59.66 | −0.6 |
| AlN 0.5 mm insert | 60.30 | ≈ 0 |
| AlN 1 mm | 62.58 | +2.3 |
| Vapour chamber + indium | 63.27 | +3.0 |
| Si₃N₄ | 70.28 | +10 |
| AlSiC | 80.50 | +20 |
| Alumina / LTCC with vias | 102.4 | +42 |
| Glass / plain LTCC | 994 / 375 | fails |

At h = 100k, every value is about 24 K lower and the order is the same.

**In the tower model:**
- A diamond-class spreader (−6 °C inlet-equivalent, upper bound) raises Gen-2 Best to **15,589.8 TB/s (+5.7 %)**, but at 92.3 kW. Rack TB/s per kW **falls about 9 %**.
- SiC (−1 °C) gives 14,877.1 (+0.8 %), which is inside the noise.

**Verdict:** ceramic spreaders do not beat Cu + indium. Diamond buys package TB/s, not efficiency.

### 16.3 (c) Vented-case material

| Material | Wall leak (tray 126.5 kW) | Cost of a 0.6 m² skin | EMI shield |
|---|---|---|---|
| Aluminium 2 mm | 45 W (0.036 %) | $13–26 | Yes |
| AlN | 45 W | $792–2,376 | No, unless metallised |
| CMC (SiC/SiC) | 45 W | $6,480–32,400 | No |

**Verdict:** the material does not matter thermally, because the heat leaves with the coolant. Ceramics only add cost, unless the case needs heat or fire resistance (military / space).

### 16.4 (d) Rugged, space and military versions — where ceramics win

Fatigue life vs an organic (ABF) base, Coffin–Manson / Engelmaier (A: 15 mm die DNP, 30 µm bumps; 40 mm package DNP, 0.4 mm BGA):

| Joint | Glass | AlN | Si₃N₄ | LTCC | Alumina / HTCC |
|---|---|---|---|---|---|
| Die to base | 190× / 336–630× | **43× / 64–100×** | **615×** | 15× | 8× |
| Package to an organic board | **0.02–0.04× (worse)** | same | same | same | same |

- **Ceramic and glass bases protect the die joints**, which matters for military temperature cycling (−55 to 125 °C).
- **They hurt the package-to-board joint.** Pair them with a ceramic column grid array (CCGA), a ceramic or LTCC board, or an interposer socket.
- **Hermetic sealing:** AlN and HTCC can be sealed hermetically for space and harsh sites. Glass needs a lid.
- **High temperature:** ceramics are fine above 200 °C; organics are not.
- **In space:** the vents are irrelevant (vacuum), and ceramic radiator coatings are the stable choice (§21).

### 16.5 Tiers for ceramics

| Tier | Build | Why |
|---|---|---|
| **Best-in-slot (data centre)** | Glass core (B2) with a CVD-diamond or Cu-diamond insert under hot spots only | Highest TB/s and TB/s per kW. Diamond only where the hot spot is |
| **In-between** | Glass core + AlN inserts / AlN laser-and-latch carrier with a TEC hold | Better laser and latch temperature stability; small cost |
| **Cheapest / fastest** | B0opt bridges on organic, no ceramics | 18 months; highest yield |
| **Rugged / military** | **AlN or Si₃N₄ co-fired base + CCGA + hermetic lid**, M-line derating | Joint life 43–615× on the die side |
| **Space** | AlN / HTCC hermetic base, ceramic-coated radiators, two-phase loop with acoustic bubble control (§20) | Hermetic, rad-tolerant, stable emissivity |

### 16.6 US vs foreign supply, and an all-US ceramic option

| Input | US source | Foreign leaders | Note |
|---|---|---|---|
| AlN substrates | **CoorsTek** (principal US supplier) | Kyocera, Maruwa, Nippon Precision Ceramics (>80 % of high-end DPC, Japan) | US capacity exists, but is small at high end |
| AlN powder | Surmet, Accumet (US) | **Tokuyama >70 % of high-end powder (Japan)**; H.C. Starck (DE); Toyo Aluminium (JP) | Powder is the choke point |
| Alumina / bauxite | Some US refining | Net import reliance 71 % (alumina), >75 % (bauxite); 71 % of alumina imports from Brazil (USGS MCS 2026) | Brazil is now a licence-country for chips (not for alumina) |
| LTCC foundry | **TTM, Johanson (US)** | Kyocera, Murata (JP) | US-capable |
| SiC fibre / CMC | **GE Aerospace, Huntsville AL** (first US high-volume plant, NGS licence) | NGS (JP) | US-capable |
| AlN price | — | 114 mm AlN $46–52 (China listing) to $109 (made in Japan, MSE) | Indicative only |

**All-US ceramic option:**
- CoorsTek AlN + TTM / Johanson LTCC + GE CMC is buildable.
- It still depends on imported high-end AlN powder or on the small US powder makers (Surmet, Accumet).
- Estimate (A): +20–40 % cost for the ceramic parts, and about +6–12 months while US powder and substrate capacity is qualified.

### 16.7 Do ceramics broaden the claims?

**Yes**, as alternates — not as a new claim group.
- **Base:** claim "a glass, glass-ceramic or ceramic (e.g. AlN, LTCC, HTCC, Si₃N₄) core". This blocks a "same idea on ceramic" workaround.
- **Laser / latch carrier:** an AlN carrier with temperature hold driven by the latch signal (a TEC set ahead of load). This is an implementation option tied to the signal.
- **Spreaders:** "diamond, Cu-diamond, SiC or AlN insert under the hot spot". Diamond, Cu-diamond and SiC are well-known prior art, so they are alternates only.
- **Rugged / space:** "hermetic ceramic package version with CCGA attach and ceramic-coated radiator".

**Where ceramics do not help (honest):**
- the case thermally
- spreaders other than diamond / SiC
- the base at today's AlN / LTCC panel sizes and line widths
- the package-to-organic-board joint (it is worse)
