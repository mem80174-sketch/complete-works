# Flood, empty and seal enclosures

Whole system: a 40 ft container and a 30 by 20 by 6 m hall. Metric: computing power per volume and cooling overhead.

## Shaped racks: mixed
- Result: In a 20 by 20 m floor, hexagons fill 94 percent against 92 for squares and use 7 percent less wall. Rectangles sized to the space fill all of it. Rectangular boards fill only 67 percent of a hexagon.
- Baseline: Rectangular racks
- Break-even: Hexagons win on wall material; rectangles win on fill
- Left out: Structure and access

## Container as rack: beats
- Result: Packing trays directly into the container with 30 percent for service and 20 percent for utilities holds 5.3 MW, 2.1 times one row of racks. Two rows of racks serviced from outside doors reach 5.1 MW.
- Baseline: One row of GB200-class racks
- Break-even: Wins while service and utilities take under 76 percent of the volume
- Left out: Weight limits and fire code

## Room as rack: beats
- Result: Filling the hall with 40 percent for service holds 253 MW against 53 MW, or 106 MW for racks stacked two high. Floor load rises to 4699 kg/m2.
- Baseline: Standard rack rows
- Break-even: Wins on density if the building carries the load
- Left out: Power and cooling plant outside the hall

## Submerged housings: mixed
- Result: Oil at 0.5 m/s gives 0.19 K/W over 100 cm2 against 0.02 for a cold plate. Water gives 0.034 and liquid metal 0.0041. Matching a cold plate in oil needs 971 cm2 of surface.
- Baseline: Cold plate and immersion tank
- Break-even: Fluid conductivity of 4.3 W/mK; liquid metals reach this, dielectric oils do not
- Left out: Seal reliability

## Data strips on housings: mixed
- Result: A 1 cm2 strip pair 1 mm apart couples 1.9 pF, usable for short links.
- Baseline: Wired or optical links
- Break-even: Short range only
- Left out: Crosstalk in a shared bath

## Flood, empty and seal with gravity circulation: loses
- Result: Gravity circulation drives only 68 Pa at a 10 K rise, so through cold plates the coolant rises about 60 K. An inline turbine returns 0.05 W. A pump for the same loop uses 64 W. Draining a 10 L housing takes 11 s.
- Baseline: Pumped liquid loop
- Break-even: Gravity flow works only with very low resistance paths
- Left out: Two-phase thermosyphons were not modeled


Code: test.py in this folder. Inputs: ../common/inputs.json. Raw output: ../raw/.
