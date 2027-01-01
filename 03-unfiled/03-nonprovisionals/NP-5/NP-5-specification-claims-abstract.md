# ORBITAL SOLAR COMPUTE BLOCKS IN A DAWN-DUSK ORBIT THAT OFFLOAD GROUND COMPUTING LOAD, AND RECHARGEABLE ENERGY RETURN PACKS


## CROSS-REFERENCE TO RELATED APPLICATIONS

[0001] This application does not claim the benefit of any prior-filed provisional or other application.


## STATEMENT REGARDING FEDERALLY SPONSORED RESEARCH OR DEVELOPMENT

[0002] Not applicable.


## TECHNICAL FIELD

[0003] The present disclosure relates to space-based computing powered by sunlight and used to reduce the electrical load of ground computing facilities, and to the transport of electrical energy stored in rechargeable packs charged in orbit.


## BACKGROUND

[0004] Ground computing facilities for artificial intelligence need very large amounts of electric power and cooling, and their growth is limited by grid interconnection and by water use.

[0005] Space-based data centres have been proposed, including solar-powered satellites carrying accelerators in a dawn-dusk sun-synchronous orbit and linked by free-space optics. Space-based solar power that beams energy to the ground has also been proposed, but beaming power through the atmosphere raises efficiency, safety and regulatory problems.

[0006] There is a need for orbital compute that is operated specifically to free ground power, that sends only data through the atmosphere, and for alternative ways to deliver energy charged in space to where it is needed.


## SUMMARY

[0007] In one aspect, a computing system comprises a spacecraft (a compute block) in a dawn-dusk sun-synchronous orbit carrying solar arrays, computing accelerators, a liquid cooling loop and radiators that reject heat to space; an optical communication link transmitting computation results to a ground station; and a ground scheduler that selects latency-tolerant workloads from a ground computing facility and assigns them to the spacecraft so as to reduce the electrical load of the ground computing facility, wherein no electric power is transmitted from the spacecraft to the ground.

[0008] In another aspect, an energy delivery method comprises launching a rechargeable battery pack to orbit, charging the pack from sunlight in orbit, returning the pack through an atmosphere with a heat shield and a guided landing system, and discharging the pack into a grid connection. In a further aspect, the charged pack delivers its energy to a lunar or planetary surface, to another spacecraft or to an orbital tug without returning to Earth.

[0009] The compute blocks and the return packs are disclosed alone and in combination, for example compute blocks whose arrays also charge return packs.


## BRIEF DESCRIPTION OF THE DRAWINGS

[0010] FIG. 1 is a schematic view of an orbital compute block 100 with solar arrays 110, computing racks 120 and radiators 130.

[0011] FIG. 2 is a schematic diagram of the thermal path of the compute block 100.

[0012] FIG. 3 is a block diagram of the data path between the compute block 100, a ground station 160 and a ground scheduler 170.

[0013] FIG. 4 is a flow chart of a return-pack cycle, steps S1 to S5.

[0014] FIG. 5 is a schematic view of a combination in which the compute block 100 charges return packs 200 at a charging port 240.


## DETAILED DESCRIPTION


### Overview

[0015] The following description and the drawings describe examples. Terms such as "preferably" and "for example" indicate options, not requirements. Ranges include their end points and every value between them. Unless stated otherwise, each feature may be used alone or with any other feature described herein. Sizing figures are design estimates, not results. The drawings are schematic and not to scale. As used herein, "about" means within plus or minus 10% of the stated value, and a range stated with "about" includes its exact end points.

[0016] As used herein, a "latency-tolerant workload" is a computing job whose results are useful if delivered seconds to hours after submission, for example batch training of machine-learning models, batch inference, rendering and scientific simulation, as distinguished from interactive jobs that need sub-second responses. "Dawn-dusk sun-synchronous orbit" means a sun-synchronous orbit whose orbital plane stays close to the day-night terminator, so that a spacecraft in it is in sunlight for nearly all of each orbit.


### Compute block (FIG. 1)

[0017] Referring to FIG. 1, a compute block 100 is a spacecraft placed in a dawn-dusk sun-synchronous orbit, where its solar arrays 110 are lit almost continuously. The solar arrays 110 have a specific power of about 80 W/kg to about 120 W/kg. The compute block 100 carries computing racks 120 holding computing accelerators. In one example the block provides about 100 MW of IT load; variations range from about 10 MW to about 1,000 MW. Two-sided deployable radiators 130 are held edge-on to the sun and reject heat at a coolant temperature of 27 °C to 60 °C. Three radiator embodiments are provided: R1, a 27 °C loop needing about 1,200 m2 of two-sided panel per MW (about 830 W/m2); R2, a 60 °C hot loop rejecting about 1,250 W/m2 two-sided and needing about 800 m2 per MW, about one-third less radiator; and R3, deployable pumped-fluid panels, usable at either temperature. Infrared and reflected sunlight from the Earth reduce net rejection by up to about 25% (estimate), so panels may be oversized accordingly. Total mass is about 20 t to 40 t per MW (about 2,000 t to 4,000 t per 100 MW block), launched in about 20 to 40 flights of a 100 t reusable launcher (estimates). Multiple blocks may be assembled on orbit and linked by optical inter-satellite links 145.


### Thermal path (FIG. 2)

[0018] Referring to FIG. 2, cold plates 122 on the accelerators transfer heat to a pumped liquid cooling loop 124, which carries the heat to the radiators 130, which reject it to deep space.


### Data path (FIG. 3)

[0019] Referring to FIG. 3, an optical (laser) space-to-ground link 140 sends computation results to ground stations 160, and satellite-internet links 150 provide backup. Optical inter-satellite links 145 connect blocks. Only data crosses the atmosphere; no electric power is beamed from the compute block 100 to the ground. A ground scheduler 170, which is a computer at or connected to a ground computing facility 180, selects latency-tolerant workloads from the jobs of the facility 180 and uplinks them to the compute block 100, so that the facility 180 draws less power. In one example each 100 MW block frees about 115 MW of ground power including cooling (estimate). The compute block 100 may also serve as a test bed for space-solar arrays and radiators.


### Return packs (FIG. 4)

[0020] Referring to FIG. 4, in an alternative embodiment rechargeable battery packs 200 are used. In step S1 a pack 200 is launched to orbit. In step S2 the pack is charged from sunlight, either by solar cells on the pack 200 or from a charging station in orbit. In step S3 the pack re-enters the atmosphere behind a heat shield 210. In step S4 a guided landing system 220, using a parachute or propulsive landing, lands the pack 200. In step S5 the pack 200 is discharged into a grid connection 230. Packs 200 may be re-launched and reused many times.

[0021] In variants, a pack 200 charged in orbit delivers its energy to a lunar or planetary surface such as the Moon or Mars, to another spacecraft in orbit, or to an orbital tug, without returning to Earth.


### Combination (FIG. 5)

[0022] Referring to FIG. 5, the compute block 100 may charge return packs 200 from its solar arrays 110 through a charging port 240 and release them for delivery, or packs 200 may deliver energy to compute blocks 100. Other sun-synchronous or high orbits may be used. Each embodiment is disclosed both alone and in every combination with the others.


### Assembly sequence (FIG. 1, FIG. 2, FIG. 3, FIG. 4, FIG. 5)

[0023] The following steps give one order for making and assembling the compute block and its ground segment. They are separate from the return-pack cycle of FIG. 4, which describes operation. Steps may be reordered where a step does not depend on an earlier one.

[0024] Assembly step A1. Build the structure of the compute block 100 and integrate the computing racks 120 with their cold plates 122 on the pumped liquid cooling loop 124.

[0025] Assembly step A2. Mount the two-sided deployable radiators 130 in their stowed position and connect them to the cooling loop 124; mount the solar arrays 110 in their stowed position and connect them to the power system of the racks 120.

[0026] Assembly step A3. Fit the terminals of the space-to-ground link 140, the optical inter-satellite links 145 and the satellite-internet links 150, and connect them to the racks 120.

[0027] Assembly step A4. Build each rechargeable battery pack 200 with its heat shield 210, guided landing system 220 and charging port 240, and seat the packs 200 in their bays on the compute block 100.

[0028] Assembly step A5. Tamper protection, required: pot the flight computer, the key-store modules of the racks 120 and the link terminals in potting compound inside sealed housings, and fit a tamper detector (case switch, mesh or light sensor) that erases the stored keys of those units when an opening, drilling or removal attempt is sensed; test the erase path before the housings are closed.

[0029] Assembly step A6. Build the ground segment: the ground stations 160, the ground scheduler 170, the ground computing facility 180 and, at the landing site, the grid connection 230 into which landed packs 200 discharge.

[0030] Assembly step A7. Test the block on the ground (thermal vacuum, deployment of the radiators 130 and arrays 110, and link tests), launch it into the dawn-dusk orbit, deploy the arrays 110 and radiators 130, and confirm data flow through the links 140, 145 and 150 to the ground stations 160.


### Reference numeral list

[0031] The reference numerals used in the drawings and in this description are: 100 compute block; 110 solar arrays; 120 computing racks; 122 cold plates; 124 pumped liquid cooling loop; 130 two-sided deployable radiators; 140 space-to-ground link; 145 optical inter-satellite links; 150 satellite-internet links; 160 ground stations; 170 ground scheduler; 180 ground computing facility; 200 rechargeable battery packs (return packs); 210 heat shield; 220 guided landing system; 230 grid connection; 240 charging port.


## CLAIMS

What is claimed is:

1. A computing system comprising:
    a spacecraft in a dawn-dusk sun-synchronous orbit, the spacecraft carrying solar arrays, computing accelerators, a liquid cooling loop and radiators that reject heat to space;
    an optical communication link transmitting computation results from the spacecraft to a ground station; and
    a ground scheduler configured to select latency-tolerant workloads from jobs of a ground computing facility and to assign the latency-tolerant workloads to the spacecraft so as to reduce an electrical load of the ground computing facility,
    wherein no electric power is transmitted from the spacecraft to the ground.

2. The computing system of claim 1, wherein the radiators are two-sided panels held edge-on to the sun that reject heat at a coolant temperature of 27 °C to 60 °C and are sized 800 m2 to 1,200 m2 per megawatt of computing load.

3. The computing system of claim 1, further comprising a satellite-internet link providing backup to the optical communication link.

4. The computing system of claim 1, comprising a plurality of the spacecraft linked by optical inter-satellite links.

5. The computing system of claim 1, wherein the spacecraft provides 10 MW to 1,000 MW of computing load.

6. The computing system of claim 1, wherein the latency-tolerant workloads comprise batch training of machine-learning models.

7. The computing system of claim 1, further comprising a plurality of rechargeable battery packs charged from the solar arrays, each battery pack having a heat shield and a guided landing system and being releasable from the spacecraft.

8. An energy delivery method comprising:
    launching a rechargeable battery pack to orbit;
    charging the rechargeable battery pack from sunlight in orbit;
    returning the rechargeable battery pack through an atmosphere behind a heat shield and landing it with a guided landing system; and
    discharging the rechargeable battery pack into a grid connection.

9. The method of claim 8, wherein the charging is performed by solar cells on the rechargeable battery pack.

10. The method of claim 8, wherein the charging is performed at a charging station in orbit.

11. The method of claim 10, wherein the charging station is a computing spacecraft whose solar arrays also power computing accelerators.

12. The method of claim 8, wherein the guided landing system uses a parachute or a propulsive landing.

13. The method of claim 8, further comprising re-launching the rechargeable battery pack after the discharging and repeating the charging, returning and discharging.

14. An energy delivery method comprising:
    launching a rechargeable battery pack to orbit;
    charging the rechargeable battery pack from sunlight in orbit; and
    delivering the charged rechargeable battery pack, without returning it to Earth, to a destination selected from a lunar surface, a planetary surface, a spacecraft and an orbital tug, and discharging it there.

15. The method of claim 14, wherein the destination is the lunar surface or a surface of Mars.

16. The method of claim 14, wherein the destination is a computing spacecraft in orbit.

17. The computing system of claim 1, wherein the radiators are deployable pumped-fluid panels.


## ABSTRACT

Solar-powered compute blocks are placed in a dawn-dusk sun-synchronous orbit, where their arrays are lit almost continuously. Each block carries computing accelerators cooled by a liquid loop to two-sided radiators that reject heat to space. A ground scheduler selects latency-tolerant jobs, such as batch training, from a ground computing facility and assigns them to the blocks, reducing the facility's electrical load. Only data crosses the atmosphere, over optical links with satellite-internet backup; no electric power is beamed to the ground. In an alternative, rechargeable battery packs are launched, charged from sunlight in orbit, returned behind a heat shield with a guided landing system and discharged into a grid connection, or delivered to the Moon, Mars, a spacecraft or an orbital tug. Compute blocks may also charge the packs.
