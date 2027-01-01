# PROVISIONAL PATENT APPLICATION: DRAFT FOR UPLOAD

**Status: draft, not filed.** Prepared 12 November 2026 (Pacific Time). **Not legal advice;** attorney review strongly advised. Close prior art exists for orbital data centres (e.g. US 2025/0108938 A1, WO 2026/055239 A1, Google "Suncatcher" 2025), so patentability is uncertain. Space hardware can be export-controlled (ITAR USML Cat. XV / EAR 9x515); see `../07-export-control/itar-ear-note.md`. Upload with `pdf/PPA-5-drawings.pdf`.

**Inventor / applicant:** [project TO FILL: full legal name], [project TO FILL: city, state, country]
**Docket number (optional):** JX-PPA-005

## TITLE
ORBITAL SOLAR COMPUTE BLOCKS IN A DAWN–DUSK ORBIT THAT OFFLOAD GROUND COMPUTING LOAD, AND RECHARGEABLE ENERGY RETURN PACKS

## FIELD
Space-based computing powered by sunlight, and transport of energy charged in orbit.

## SUMMARY
**Embodiment 1 (Sunreach).** A compute block 100 is placed in a dawn–dusk sun-synchronous orbit where its solar arrays 110 are lit almost continuously. It carries accelerator racks 120 cooled by a liquid loop to two-sided radiators 130 that reject heat to deep space. Only data crosses the atmosphere: an optical (laser) link 140 and satellite-internet links 150 send results to ground stations 160. No electric power is beamed down. A ground scheduler 170 moves suitable workloads (e.g. batch training) to orbit, freeing ground power (in one example each 100 MW IT block frees about 115 MW of ground power including cooling, estimate).

**Embodiment 2 (Return packs, earlier model kept).** Rechargeable battery packs 200 are launched to orbit, charged from sunlight, and then re-enter and land on their own (guided, with heat shield 210 and landing system 220) to deliver stored energy to a grid connection 230. In variants, packs charged in orbit deliver energy to the Moon or Mars, to spacecraft in orbit, or to orbital tugs, without returning to Earth.

## DETAILED DESCRIPTION
1. **Block sizing (FIG. 1).** Example: 100 MW IT per block; arrays at about 80–120 W/kg; radiators about 1,200 m² of two-sided panel per MW at 27 °C (≈830 W/m²); total about 20–40 t per MW (2,000–4,000 t per block), launched in about 20–40 flights of a 100 t reusable launcher (estimates).
2. **Thermal (FIG. 2).** Cold plates on accelerators, pumped loop, deployable radiators edge-on to the sun.
3. **Data path (FIG. 3).** Optical inter-satellite and space-to-ground links; satellite-internet backup; ground scheduler selects latency-tolerant jobs.
4. **Return pack (FIG. 4).** Battery module, solar charging in orbit (on the pack or from a charging station), re-entry shell, guidance and parachute or propulsive landing, ground discharge to grid.
5. **Alternative embodiments (all kept).** Other sun-synchronous or high orbits; blocks of 10–1,000 MW; on-orbit assembly of multiple blocks; test-bed use for space-solar arrays and radiators; return packs for Earth, Moon, Mars or in-orbit delivery; packs re-used many times.

**Combinations.** Embodiments 1 and 2 may be combined: for example orbital compute blocks that also charge return packs, or packs that deliver energy to compute blocks. Each embodiment is disclosed both alone and in every combination with the others.

## FIGURES (pdf/PPA-5-drawings.pdf)
- FIG. 1: compute block 100 with arrays 110, racks 120, radiators 130.
- FIG. 2: thermal loop. FIG. 3: data path 140–170. FIG. 4: return-pack cycle 200–230.

## EXAMPLE CLAIMS
1. A computing system comprising: a spacecraft in a dawn–dusk sun-synchronous orbit carrying solar arrays, computing accelerators, a liquid cooling loop and radiators that reject heat to space; an optical communication link transmitting computation results to a ground station; and a ground scheduler that assigns latency-tolerant workloads to the spacecraft, wherein no electric power is transmitted from the spacecraft to the ground.
2. The system of claim 1, wherein the radiators are two-sided panels sized at least 1,000 m² per megawatt of computing load.
3. An energy delivery method comprising: launching a rechargeable battery pack to orbit; charging the pack from sunlight in orbit; returning the pack through an atmosphere with a heat shield and landing system; and discharging the pack into a grid connection.
4. The method of claim 3, wherein the pack delivers energy to a lunar or planetary surface, or to another spacecraft, instead of returning to Earth.
5. The system of claim 1, further comprising rechargeable battery packs charged from the solar arrays of the spacecraft and released for delivery according to the method of claim 3.

## ABSTRACT
Solar-powered compute blocks in a dawn–dusk orbit radiate their heat to space and send only data to the ground, offloading ground computing power. An alternative uses rechargeable packs charged in orbit and landed to deliver energy.
