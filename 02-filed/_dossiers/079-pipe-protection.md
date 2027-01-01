# 079 Pipe protection

## Versions retained

- Dec 7: tiny pins in a grid.
- Dec 7: anode or diode lining under a protective layer.
- Dec 7: inflatable disposable liner.
- Dec 7: rods inside or outside the pipe.
- Dec 7: paired lead and coil sensing.

## Latest complete design

Purpose: protect pipes from corrosion cheaply and watch their condition.

The concept: a grid of tiny pins that use the water and stray electrons to stop corrosion, reversible to make a barrier; diodes or anodes lining the pipe under a protective layer that catch and hold natural charges; cheap liners that inflate, stick to the pipe, hold the needed charge, then break down and flush out to be replaced; rods inside or outside the pipe; and paired sensing for the Dataplex pipes or pipes in general.

Filed form: rings and rows of zinc, aluminum or magnesium pins through sealed fittings, bonded to the pipe with test links. A lining of anode metal under a porous protective layer with diodes in the bonds. A barrier mode with pins and a diode between the pipe and a stray-current source, and DC-driven rods where more current is needed. An inflatable liner with an anode layer and a tube that breaks down once the anode is used. Leads on the wall and a coil around the pipe let a controller compute wall loss, find spent pins and read flow across an insulating section.

Tiers: five stages from standard rods to the full system in the city pipe networks. Grade C is pins alone, M adds sensing or rods, and P adds liners, flow sections and full sensing.

Works with: Dataplex, the pipe inspection unit, the spider units and the earth detector network.

## What is in the filed text

- Filing of 12/19/2026 (64/224,725), T/44.txt:1538-1572: Title, field, background, summary and drawings.
- Filing of 12/19/2026 (64/224,725), T/44.txt:1573-1625: Pin grid, pin life and reach, lining and barrier mode, inflatable liner and paired sensing.
- Filing of 12/19/2026 (64/224,725), T/44.txt:1626-1650: Build chain, grades, assembly, sources and numerals.
- Filing of 12/19/2026 (64/224,725), T/44.txt:1651-1744: Run results, chaotic-path placements, pulse cancellation, firmware and tamper protection.
- Filing of 12/19/2026 (64/224,725), T/44.txt:1745-1792: Parts table and assembly sequence.
- Filing of 12/11/2026 (64/218,343), T/35.txt:431-440: Earlier magnet-electrode flow and fouling readout results.
- Filing of 12/12/2026 (64/218,617), T/36.txt:530-550: Earlier parts table and assembly.
- Filing of 12/19/2026 (64/224,723), T/43.txt:1769-1771: Vibration catchers powering the pipe sensors.
- Filing of 12/19/2026 (64/224,727), T/45.txt:1747-1748: Electromagnetic flow section used elsewhere.


## Missing or altered

- The magnetic field first described was replaced by electric potential with the agreement.
- Reversing the pins to make a barrier is filed as a barrier mode with a diode against stray current (T/44.txt:1604-1606), not as reversed pins.
- Catching and holding charges is mentioned in the summary, but the filed lining and liner protect by sacrificial anode metal rather than stored charge.
- AC drive is filed only as an alternating component for sensing, because AC speeds corrosion.

## Assumed values (not measured)

- Given value: None.
- Assumed value: All pin sizes, spacings, lifetimes, reach, voltages, liner loadings and sensor figures.

## Parts, assembly and drawings

Filed parts: T/44.txt:1745-1784. Assembly: T/44.txt:1633-1641 and 1785-1792.

## Scope note

Read all 11 rows tagged to this entry in the source map, searched all rows for anode, corrosion, rust, cathodic, 046 and liner, and checked ALL-tagged design changes. Quoted 9 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter.

## Test inputs

- Intended purpose: Stop pipe corrosion and detect wall loss and leaks.
- Metric that matters: Protected pipe length, service life, replacement cost, detection accuracy and water safety.
- Strongest real-world alternative: Standard sacrificial anodes or impressed-current cathodic protection with a coating, and conventional pipeline inspection.
- Versions to test separately: Pin grid; lining; barrier mode; inflatable liner; driven rods; paired sensing; the full system.
- Combinations from the full day-one set: Dataplex pipes, the pipe inspection unit and spider units (T/44.txt:1630), the earth detector network, chaos mixing and cleaning, the static dampener or collector rod and the Hybrid battery and capacitor store. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/09-new-ideas/packet-B2-runs/runs_b2.py (lines 118-175); 09-tests-and-sims/09-new-ideas/DEEP-SIMS-31-DEC10/sims/run_31_sims.py (lines 211-231); 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/79.py
