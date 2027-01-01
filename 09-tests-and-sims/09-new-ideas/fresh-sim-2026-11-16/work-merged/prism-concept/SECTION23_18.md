# 23.18 Reusing the heat, and an outside-the-box materials screen (engineering estimate)

**the question (16 Nov 2026, verbatim):** "."

*Everything below except the question and laser gating (§23.15, the idea) is an **implementation option**, not the conception. Patch-only text; the PDF and earlier files were not edited. Script `prism_heatreuse.py` (imports `prism_materials.py`), results `prism_heatreuse_results.json`, chart `fig20-heatreuse-materials.png`. Private; nothing uploaded or shared. Speeds are unchanged in every option below (all thermal/energy changes; gating keeps speed per §23.15).*

## 1. Can the heat be turned back into power? (honest answer: very little at the chip)
Physics limit: the chip runs at most ~85 °C (DRAM) and the coolant is ~40 °C. Carnot limit = 45/358 = **12.6 %**; real Bi₂Te₃ thermoelectrics reach ~2 % for a 400→360 K source (https://pmc.ncbi.nlm.nih.gov/articles/PMC5453363/), and only about half the temperature difference actually crosses the legs (https://pmc.ncbi.nlm.nih.gov/articles/PMC5503391/). Record Bi₂Te₃ modules hit 8 % but need ΔT = 230 °C (https://pmc.ncbi.nlm.nih.gov/articles/PMC7369584/).

| Method | Where | Saved (% of a 13.25 kW Gen-2, 12-top + 8-around package incl. lasers) | Catch |
|---|---|---|---|
| Thermoelectric layer in the tower | in-chip | **0.24 %** (~1 W per tower) | It is a thermal blanket: tower cooling ceiling drops **21–56 %**. Net loss. |
| Thermoelectric on 60 °C return water | facility | 0.5–0.9 % | Cheap-ish but tiny |
| Recycle leftover laser light with laser-power PV cells (52.8 % at 1310 nm / 53.7 % at 1550 nm, https://www.mdpi.com/1996-1073/17/13/3299 and refs) | in-package | **0.9–2.3 %** (ASSUMPTION: 20–50 % of the 1.2 kW optical light is dumped) | Only light that would otherwise be wasted; heavy prior art (§4) |
| Thermophotovoltaic / heat radiation | in-chip | ~0.002 % | 85 °C glows almost nothing (0.055 W per tower) |
| Piezo / pyroelectric | in-chip | ~0 % | Needs vibration or temperature cycling; microwatts |
| Adsorption chiller on a hot (65–70 °C) GPU loop: zeolite/silica-gel, COP ~0.5–0.75, demonstrated on HPC (iDataCool, https://ar5iv.labs.arxiv.org/html/1309.4887; InvenSor/AQSOA zeolite, https://www.m-chemical.co.jp/en/news/mpi/201307010618.html) | facility | 0.9–1.7 % | Tower DRAM cannot sit on a 65 °C loop; GPU loop only |
| **Warm-water, chiller-free cooling** (≥45 °C loop, dry coolers) | facility | **0–27 % of facility power** (vs a PUE-1.5 chiller plant → PUE 1.1; ~0 if already at 1.1) (cooling 30–40 % of DC power: https://www.osti.gov/servlets/purl/3740567) | Needs hotter coolant → needs the §23.17 C1/C2 cooling (below) |
| **District heating** (Meta Odense ~45 MW to 12,000+ homes; Microsoft/Fortum Espoo up to 350 MW, ~75 % of waste heat reused: https://insidethedatacenter.com/articles/waste-heat-reuse/, https://www.fortum.com/en/media/2026/05/fortum-has-started-heat-production-two-large-data-centre-sites-finland) | city | 0 % of chip power; replaces heating fuel elsewhere | Needs a heat network + heat pumps |

**For comparison, real power cutters (same speed):**
- the laser gating (§23.15, Premium, bursty traffic): **−49–51 % package power at 10 % activity, −24–25 % at 50 %** (Gen-2; Gen-1 −23–25 % / ~12 %).
- Better lasers: wall-plug 15 → 25 % (ASSUMPTION, future parts) cuts ~24 % of this package (lasers are 61 % of it in Gen-2).
- These beat every heat-to-power idea by 10–100×.

**Coolant temperature the towers allow** (85 °C DRAM, 15 % margin): S3 only 11–33 °C (needs chilled water for Premium); **C1 (today) 41–55 °C; C2 (near-term) 56–65 °C.** So the §23.17 cooling upgrades are what unlock chiller-free, reusable warm water.

## 2. Outside-the-box materials screen
Model test: each material used as the top heat-paste layer (50 µm, +2 mm²K/W contact; grease reference = 165 W). k = W/m·K.

| Material | k | Heat storage | Tower ceiling as paste | Verdict | Why |
|---|---|---|---|---|---|
| Down feathers / feathers / wool | 0.025 / 0.034 / 0.039 (https://www.engineeringtoolbox.com/thermal-conductivity-d_429.html) | — | 61–63 W | Not useful in chip; insulation only | Superb insulators; shed fibres, oils, moisture, burnable |
| Cork / wood / leather | 0.043 / 0.12 / 0.14 (same) | — | 63–73 W | Not useful | Insulators; outgas, absorb water, ions |
| Animal fats / paraffin waxes | ~0.2 | ~200 J/g, melt tunable 40–70 °C | 78 W | **Package/facility PCM only** | Too slow (low k), creep, oxidise; fats go rancid |
| Sheetrock (gypsum) | ~0.25 | 464 kJ/kg, but at 90–250 °C and it **releases steam** (https://journals.sagepub.com/doi/10.1177/0734904111433265) | 83 W | Not useful in chip | One-shot fire barrier, water vapour kills chips; stable only <40 °C |
| Crab/lobster shell powder (chitin + CaCO₃) | not found (no numeric value in sources); nacre ≈ 1 (https://www.cambridge.org/core/journals/journal-of-materials-research/article/abs/relationship-between-thermal-conductivity-and-structure-of-nacre-from-haliotis-fulgens/7AE27934E2C1235B4ED25929243B67A6) | — | ~122 W (as nacre) | Not useful in chip | Lower than today's paste; calcium/chloride ions and protein residue contaminate silicon; BN/AlN/silica fillers do the job better |
| Seashells / nacre / eggshell | ~1 (eggshell assumed similar, unverified) | — | 122 W | Not useful | Same as above; nacre's *brick-and-mortar shape* is useful and is already copied in BN/mica composites (https://pmc.ncbi.nlm.nih.gov/articles/PMC9268294/) |
| Bone / hydroxyapatite | not found numerically | — | — | Not useful | Ceramic insulator; phosphate/Ca contamination |
| Obsidian / volcanic glass | 0.96–1.06 (https://www.deschutesmeridian.com/IAOS/pdf/husien_2004.pdf, via search) | — | 122 W | Not useful in chip | It is basically glass (≈ fused silica, already the filler in mould compound); expanded obsidian/pumice/basalt wool = insulation |
| Spider silk | 349–416 claimed (https://web.me.iastate.edu/wang/2012_ADVMAT_spider.pdf) but **re-measured 1.2** (KU Leuven, https://lirias.kuleuven.be/handle/123456789/533341) | — | 128 W (at 1.2) | Not useful | Disputed; even at 416 W/mK, single 4 µm fibres can't be made into a chip layer |
| Mica | low cross-plane | — | — | Package insulator | Good electrical insulator, not a spreader |
| Sodium acetate trihydrate (hand-warmer salt) | ~0.5 | 264 J/g at 58 °C (https://backend.orbit.dtu.dk/ws/files/171629664/Englmair_et._al_APE_2018.pdf) | 100 W | **Facility/package heat store** | Corrosive salt, supercools; never inside the stack |
| [REDACTED media B] (sugar alcohol) | ~0.7 | 340 J/g at 118 °C (search result) | 110 W | Facility only | Melts above the DRAM limit; 70–100 °C sugar-alcohol blends exist (https://www.sciencedirect.com/science/article/abs/pii/S0927024816302215) |
| Zeolites / MOFs | — | adsorb water | — | **Facility (adsorption chillers) + "sweating" coatings** | MOF sweat coating cut a chip 7 °C (https://doi.org/10.1016/j.mtnano.2022.100198); hydrogel 5 °C (https://pmc.ncbi.nlm.nih.gov/articles/PMC11672180/) — consumer/edge devices, not sealed liquid-cooled packages |
| Ice / water tanks | — | 334 J/g (ice) | — | **Facility** | Fortum uses a 20,000 m³ / 800 MWh hot-water store |
| Gallium / [REDACTED media A] | 29 / 16.5 | Ga 80 J/g but melts 29.8 °C (always liquid here) | 187–191 W | **In package (TIM)** | Best "odd" material that works; must be sealed (attacks aluminium) |
| Natural diamond | up to ~2,200 (Science BAs paper cites diamond ~2,200) | — | 196 W | Package spreader | CVD diamond is cheaper, consistent, already in S3 |
| Biomass graphite / biochar | variable | — | — | Package (as graphite foil) | Only after high-temperature graphitisation, which turns it into PGS-like foil |
| Silica aerogel | 0.020 | — | 60 W | Package insulator | Cleanest insulator for shielding DRAM from laser/GPU heat |

**Top non-obvious engineered materials (all package/in-chip):** cubic BAs (1,000–1,300, lab), hBN (~390 in-plane, https://doi.org/10.3390/nano16020101), CVD diamond (>2,000), graphene/PGS foil (1,950 in-plane), bonded CNT arrays (0.3–3.5 mm²K/W contact, https://doi.org/10.2298/tsci180625289s), MXene films (50–200 in-plane, 1–5 cross-plane), vapour chambers, and the §23.17 microfluidic channels. As paste they all plateau at ~196 W because the rest of the top path then dominates; the big gains need the §23.17 shapes (channels, side foil).

**Bottom line on materials:** natural/animal/mineral materials are insulators (k ≈ 0.02–1.2) and contaminate silicon with ions, moisture or organics. Their *ideas* survive in engineered form: down → aerogel, shells/nacre → layered BN composites, fats/wax → sealed PCM, gypsum's water → zeolite/MOF sweating and adsorption chillers, obsidian → fused-silica filler (already used).

## 3. Best combo (keeps speed, lowers power)
1. the laser gating (§23.15): −24–51 % package power on bursty traffic.
2. §23.17 C1 today → C2 near-term cooling, which lets the tower loop run at **41–60 °C** warm water.
3. Warm water → chiller-free dry coolers (up to ~27 % facility power vs a chiller plant) and heat sold to district heating where a network exists.
4. Optional: split loops — GPU on a hotter 65–70 °C loop feeding an adsorption chiller (+0.9–1.7 %); towers on the 40–60 °C loop.
5. Optional: laser-light recycling PV (+0.9–2.3 %), and better lasers (~−24 %).
Not recommended: thermoelectric layers inside the tower (lose 21–56 % cooling to gain ~0.2 %).

## 4. Prior art (quick, not a legal opinion)
- Hot-water cooling + adsorption chillers on HPC: iDataCool (2013) — **high risk**, known.
- Data-centre heat to district heating: widespread practice — not patentable.
- Recovering unused light with photovoltaic detectors: US20130202292A1 "Power recapture in an optical communications system" (https://patents.google.com/patent/US20130202292A1/en) and US11509260 "Reclamation of energy leaking from waveguides" (via exa.ai, search excerpt) — **high risk**.
- PCM in stacks, insulation, microfluidics: see §23.17 (high risk).
- **Possible narrow angle (medium risk, nothing found yet):** using the gating/top-latch activity signal to *set the coolant temperature and loop split* ahead of time (raise the loop temperature when gating keeps towers cool, to maximise reusable heat), as a dependent claim. Not searched deeply; counsel to check.

## 5. Limits
- Same 1-D model as §§23.16–23.17; ceilings scale linearly with coolant temperature.
- Package figure (13.25 kW) uses Sec 23.17 optimistic 12-top fit; gating %s are from the per-tower §23.15 tables, not re-run for this package.
- Facility savings depend entirely on the site's starting PUE, climate and whether a heat network exists.
- Several material values came from search excerpts only (engineering toolbox, obsidian, [REDACTED media B], MXene, CNT, US11509260); crab-shell, eggshell and hydroxyapatite conductivities were not found numerically.
