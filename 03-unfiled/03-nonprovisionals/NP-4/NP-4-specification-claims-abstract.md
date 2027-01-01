# CO-LOCATED POWER ISLAND AND MODULAR COMPUTE CAMPUS WITH CURTAILABLE BATTERY-BACKED EXPORT TIE, DC DISTRIBUTION, WARM-WATER CLOSED-LOOP COOLING AND HEAT EXPORT


## CROSS-REFERENCE TO RELATED APPLICATIONS

[0001] This application does not claim the benefit of any prior-filed provisional or other application.


## STATEMENT REGARDING FEDERALLY SPONSORED RESEARCH OR DEVELOPMENT

[0002] Not applicable.


## TECHNICAL FIELD

[0003] The present disclosure relates to electric power supply, distribution and cooling for large computing facilities, and to their integration with a public electric grid and with district heating.


## BACKGROUND

[0004] Large artificial-intelligence computing sites need a gigawatt or more of electric power. Grid interconnection queues are long; in the United States about 2,290 GW of generation and storage was queued at the end of 2024, and the median time from interconnection request to operation for projects built in 2025 was about 61 months. Large power transformers have lead times of about 128 weeks. Evaporative cooling uses about 2 litres of water per kWh of computing energy.

[0005] Computing sites built behind the meter usually take power from on-site generation but do not support the grid, and flexible data centres that curtail their own load are known. There is a need for an installation that brings its own oversized power, supports the grid when the grid is stressed, distributes power to racks with fewer conversion stages, and uses little water while exporting its waste heat.


## SUMMARY

[0006] In one aspect, a power and computing installation comprises on-site generation including firm generators, solar generation and batteries, having a combined capacity greater than the load of a co-located computing campus; a single medium-voltage tie connecting the on-site generation, the campus and a public grid; and a controller configured, on receipt of a grid-stress signal, to stop grid import to the campus, supply the campus from the batteries and the on-site generation, and export power to the grid through the tie.

[0007] Solid-state transformers on the tie may feed a DC bus that supplies computing racks directly. A sealed warm-water direct-to-chip loop may reject heat through dry coolers, with heat pumps lifting loop heat for export to a heat network. The campus may be built from factory-made compute blocks, each with matching power and cooling skids.

[0008] In another aspect, a method of operating such an installation, and in a further aspect a factory-built compute block, are provided. Every power-island phase, siting option, storage option and heat-export option described below is disclosed alone and in every combination.


## BRIEF DESCRIPTION OF THE DRAWINGS

[0009] FIG. 1 is a block diagram of a power island 10, a medium-voltage tie 20, a computing campus 30, a public grid 40 and a controller 50.

[0010] FIG. 2 is a flow chart of a curtailment sequence performed by the controller 50, steps S1 to S5.

[0011] FIG. 3 is a schematic diagram of a closed cooling loop 60 with dry coolers 62, heat pumps 64, a thermal store 66 and a heat network 70.

[0012] FIG. 4 is a schematic diagram of a factory-built compute block 32 with a power skid 36 and a cooling skid 38.

[0013] FIG. 5 is a block diagram of a combination in which the power island 10 serves both the campus 30 and a semiconductor fabrication facility 80.


## DETAILED DESCRIPTION


### Overview

[0014] The following description and the drawings describe examples. Terms such as "preferably" and "for example" indicate options, not requirements. Ranges include their end points and every value between them. Unless stated otherwise, each feature may be used alone or with any other feature described herein. Figures stated as estimates or targets are design values, not measured results. As used herein, "about" means within plus or minus 10% of the stated value, and a range stated with "about" includes its exact end points. "Firm generators" are dispatchable generators whose output can be scheduled regardless of weather, such as gas turbines, reciprocating engines, geothermal plants and nuclear reactors. A "grid-stress signal" is a dispatch instruction, an emergency notice, or a frequency, voltage or price signal from a grid operator or market indicating that the grid needs load reduction or supply.


### Power island (FIG. 1)

[0015] Referring to FIG. 1, a power island 10 of on-site generation and storage is co-located with a computing campus 30. The power island 10 includes firm generators 12, batteries 14 and solar generation 16. Its combined capacity is greater than the load of the campus 30, for example about 1.3 times the load, and in variations between about 1.1 and about 2.0 times the load.

[0016] In one example for 1 GW of IT load (about 1.15 GW including cooling), the firm generators 12 total about 1.0 GW, the solar generation 16 about 1.5 GW and the batteries 14 about 4 GWh, for example about eight hundred battery units of about 5 MWh and 2.5 MW each, giving up to about 2 GW of discharge. Two firm-sizing embodiments are provided: in a base embodiment (W1-Base) the firm generators 12 total about 1.0 GW per GW of IT load, about 87% of full draw, with the batteries 14 and solar generation 16 covering the rest and the campus curtailing up to about 13% of its load or importing when needed; in a redundant embodiment (W1-N+1) the firm generators 12 total about 1.25 GW per GW of IT load in units of 25 MW to 50 MW, so that the loss of a unit does not reduce supply below full draw. Average supply of about 1.3 GW corresponds to about 1.3 times the IT load. In a first phase the firm generators 12 are hydrogen-ready gas turbines or reciprocating engines. In later phases enhanced geothermal plants or small modular reactors replace the gas units as firm generation, and the gas units are retained as backup. In a further variation the island is solar generation and batteries only, with grid backup. The batteries 14 may include second-life electric-vehicle battery packs as buffer storage.

[0017] The power island 10 may be sited at a retired power plant, a brownfield site or federal land, to reuse an existing interconnection and transmission corridor.


### Tie, distribution and controller (FIG. 1, FIG. 2)

[0018] A single medium-voltage tie 20 connects the power island 10, the campus 30 and the public grid 40. Solid-state transformers 22 connected to the tie 20 feed a DC bus 24, for example at a nominal voltage of 800 V DC, which supplies computing racks 34 directly, removing low-frequency transformer stages. Racks 34 may each draw about 130 kW to about 250 kW. A pool 26 of spare transformers of standard ratings is shared across sites.

[0019] A controller 50 controls the tie 20 with a priority order of grid emergency needs first, campus load second and export third. Referring to FIG. 2, in step S1 the campus 30 is supplied from the power island 10 and surplus is exported to the grid 40. In step S2 the controller 50 receives a grid-stress signal, for example a dispatch instruction or a frequency or price signal from a grid operator. In step S3 the controller 50 stops grid import to the campus 30 within minutes, for example within about 1 to about 15 minutes. In step S4 the controller 50 carries the campus 30 on the batteries 14 and the on-site generation while continuing or increasing export to the grid 40 through the tie 20. In step S5, when the stress ends, normal operation resumes. In the example, battery ride-through is about 3.5 hours at full load and export capacity is about 300 MW per GW of campus load (estimates).


### Cooling and heat export (FIG. 3)

[0020] Referring to FIG. 3, a sealed closed liquid loop 60 removes heat from cold plates 68 on every accelerator in the racks 34 at a supply temperature of at least about 35 °C, for example about 40 °C to about 45 °C. Dry coolers 62 reject the heat in most hours, and a small adiabatic stage 63 is used only on the hottest days. Design targets are a water-usage effectiveness below about 0.05 L/kWh and a power-usage effectiveness of about 1.10 to about 1.20 (targets).

[0021] Heat pumps 64 take loop return water at about 50 °C to about 55 °C (the loop supply being about 40 °C to about 45 °C) and lift it, for example to about 86 °C, and in general to at least about 70 °C; the small lift reduces heat-pump electricity. Lower-temperature sources, for example about 30 °C water, may also be used. The heat is exported to a heat network 70 such as district heating, greenhouses or absorption chillers. A thermal store 66, for example water tanks or shafts, is charged from the loop 60 during a daily period of highest ambient temperature, such as the afternoon, and discharged to the dry coolers 62 during a daily period of lower ambient temperature, such as at night. The installation may export heat only, power only, or both.


### Compute blocks (FIG. 4)

[0022] Referring to FIG. 4, the campus 30 consists of factory-built compute blocks 32, for example of about 50 MW of IT load and about 350 racks 34 each. Each block 32 has a matching power skid 36, which includes a solid-state transformer input from the tie 20 and a DC output to the racks 34, and a matching cooling skid 38, which includes a pump and heat exchanger for the loop 60 and an interface to the dry coolers 62. A co-packaged optical switching fabric 37 on a rail-optimised topology connects the racks 34. The blocks 32 are placed on pre-approved sites. In operation a scheduler targets utilisation above about 80%, older accelerators cascade from training to inference to low-cost tiers, memory is tiered (high-bandwidth memory for hot data and pooled CXL memory for cold data), and satellite links are used for backup and remote operations only.


### Combination with a fabrication facility (FIG. 5)

[0023] Referring to FIG. 5, the power island 10 may serve a semiconductor fabrication facility 80 on the same site instead of, or in addition to, the campus 30, through the same tie 20.


### Variations

[0024] Any combination of the power-island phases, firm-generation types, sizing factors, siting options, storage options and heat-export options above may be used together at one site or across sites. Each embodiment is disclosed both alone and in every combination with the others.


### Assembly sequence (FIG. 1, FIG. 2, FIG. 3, FIG. 4, FIG. 5)

[0025] The following steps give one order for building and assembling the installation. They are separate from the curtailment sequence of FIG. 2, which describes operation. Steps may be reordered where a step does not depend on an earlier one.

[0026] Assembly step A1. Prepare the site for the power island 10 and the computing campus 30 side by side. Install the firm generators 12, the batteries 14 and the solar generation 16 of the power island 10.

[0027] Assembly step A2. Build the single medium-voltage tie 20 between the power island 10 and the campus 30, install the solid-state transformers 22 and the DC bus 24 they feed, and stock the pool 26 of spare transformers of standard ratings on site.

[0028] Assembly step A3. Where a grid connection is used, connect the installation to the public grid 40 at the point described above.

[0029] Assembly step A4. Deliver the factory-built compute blocks 32 and set each one with its matching power skid 36 and matching cooling skid 38. Install the computing racks 34 in each block with the co-packaged optical switching fabric 37, connect the solid-state transformer input of the power skid 36 to the tie 20 and its DC output to the racks 34.

[0030] Assembly step A5. Build the sealed closed liquid loop 60 from the cold plates 68 at the racks 34 through the cooling skid 38 to the dry coolers 62 with their small adiabatic stage 63; connect the heat pumps 64 and the thermal store 66, and connect the heat-export side to the heat network 70.

[0031] Assembly step A6. Install the controller 50 and connect it to the generators 12, batteries 14, solar generation 16, transformers 22, power skids 36, cooling skids 38 and heat pumps 64.

[0032] Assembly step A7. Tamper protection, required: pot the controller 50 and the control electronics of the power skids 36 and cooling skids 38 in potting compound inside sealed housings, and fit a tamper detector (case switch, mesh or light sensor) that erases the stored keys of those units when an opening, drilling or removal attempt is sensed; test the erase path before the housings are closed.

[0033] Assembly step A8. For the combination embodiment (FIG. 5), connect the semiconductor fabrication facility 80 to the power island 10 and to the heat network 70.

[0034] Assembly step A9. Commission the installation by running the curtailment sequence of FIG. 2 at test loads and checking that the controller 50 holds the campus 30 within the capacity of the power island 10.


### Reference numeral list

[0035] The reference numerals used in the drawings and in this description are: 10 power island; 12 firm generators; 14 batteries; 16 solar generation; 20 medium-voltage tie; 22 solid-state transformers; 24 DC bus; 26 pool of spare transformers; 30 computing campus; 32 factory-built compute blocks; 34 computing racks; 36 power skid; 37 co-packaged optical switching fabric; 38 cooling skid; 40 public grid; 50 controller; 60 sealed closed liquid loop; 62 dry coolers; 63 adiabatic stage; 64 heat pumps; 66 thermal store; 68 cold plates; 70 heat network; 80 semiconductor fabrication facility.


## CLAIMS

What is claimed is:

1. A power and computing installation comprising:
    on-site generation including firm generators, solar generation and batteries, the on-site generation having a combined capacity greater than a load of a co-located computing campus;
    a single medium-voltage tie connecting the on-site generation, the computing campus and a public grid; and
    a controller configured, on receipt of a grid-stress signal, to stop grid import to the computing campus, to supply the computing campus from the batteries and the on-site generation, and to continue or increase export of power to the public grid through the single medium-voltage tie while the grid import is stopped, the controller applying a priority order of grid emergency needs first, the load of the computing campus second and export third.

2. The installation of claim 1, further comprising solid-state transformers connected to the single medium-voltage tie and feeding a DC bus that supplies computing racks of the computing campus directly.

3. The installation of claim 2, wherein the DC bus has a nominal voltage of 800 V and each of the computing racks draws 130 kW to 250 kW.

4. The installation of claim 1, further comprising a closed liquid loop removing heat from computing racks of the computing campus at a supply temperature of at least 35 °C, dry coolers rejecting the heat, and a heat pump lifting heat from the closed liquid loop to a temperature of at least 70 °C for export to a heat network.

5. The installation of claim 4, further comprising a thermal store charged from the closed liquid loop during a daily period of highest ambient temperature and discharged to the dry coolers during a daily period of lower ambient temperature.

6. The installation of claim 1, wherein the computing campus consists of a plurality of factory-built compute blocks, each compute block having a matching power skid and a matching cooling skid.

7. The installation of claim 1, wherein the combined capacity is between 1.1 and 2.0 times the load of the computing campus.

8. The installation of claim 1, wherein the firm generators are selected from hydrogen-ready gas turbines, hydrogen-ready reciprocating engines, enhanced geothermal plants and small modular reactors.

9. The installation of claim 1, wherein the batteries comprise second-life electric-vehicle battery packs.

10. The installation of claim 1, wherein the on-site generation also supplies a semiconductor fabrication facility on a site shared with the computing campus.

11. The installation of claim 1, wherein the grid-stress signal is a dispatch instruction, a frequency signal or a price signal from a grid operator.

12. A method of operating a power and computing installation having on-site generation that includes firm generators, solar generation and batteries, a computing campus, and a single medium-voltage tie connecting the on-site generation, the computing campus and a public grid, the method comprising:
    supplying the computing campus from the on-site generation and exporting surplus power to the public grid through the single medium-voltage tie;
    receiving a grid-stress signal; and
    in response to the grid-stress signal, stopping grid import to the computing campus, carrying the computing campus on the batteries and the on-site generation, and continuing or increasing export of power to the public grid through the single medium-voltage tie.

13. The method of claim 12, wherein the grid import is stopped within 15 minutes of receiving the grid-stress signal.

14. The method of claim 12, wherein the batteries have sufficient energy to carry the computing campus at full load for at least three hours.

15. The method of claim 12, further comprising removing heat from the computing campus in a closed liquid loop and exporting the heat through a heat pump to a heat network.

16. The method of claim 12, further comprising, in a later phase, replacing gas-fired firm generators with enhanced geothermal plants or small modular reactors and retaining the gas-fired firm generators as backup.

17. A factory-built compute block comprising:
    a plurality of computing racks having accelerators with cold plates;
    a power skid having a solid-state transformer input for connection to a medium-voltage tie and a DC output supplying the computing racks directly; and
    a cooling skid connected to a closed liquid loop that passes through the cold plates and having an interface for dry coolers.

18. The compute block of claim 17, further comprising a co-packaged optical switching fabric connecting the computing racks.

19. The installation of claim 1, wherein the firm generators have a combined capacity of 1.0 to 1.25 times an IT load of the computing campus, in units of 25 MW to 50 MW.

20. The installation of claim 4, wherein the closed liquid loop returns water to the heat pump at 50 °C to 55 °C.


## ABSTRACT

A computing campus is co-located with its own oversized power island of firm generators, solar generation and batteries, sized for example about 1.1 to 2.0 times the campus load. One medium-voltage tie links the island, the campus and the public grid. On a grid-stress signal a controller stops grid import to the campus within minutes, carries the campus on batteries and on-site generation, and continues or increases export to the grid. Solid-state transformers feed a DC bus that supplies racks directly. A sealed warm-water direct-to-chip loop rejects heat through dry coolers, and heat pumps lift loop heat for export to a heat network, with an optional thermal store. The campus is built from factory-made compute blocks with matching power and cooling skids, and the island may also serve a semiconductor fab.
