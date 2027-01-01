## Claims (optional for a provisional)

The following claims are provided to illustrate the subject matter of this provisional application. They do not limit the disclosure above.

1. A processor core, comprising:
   a plurality of light sources, each emitting a different color of M available colors;
   a selector configured to form each instruction identifier as a set of exactly k lit colors of the M colors, where k is at least two and less than M;
   at least a shorter fetch path and a longer fetch path, wherein instruction identifiers are assigned to the shorter fetch path or the longer fetch path according to a frequency of use;
   a dispersive element configured to direct each color to a respective detector of a detector row;
   threshold circuits at the detectors configured to determine which colors are lit;
   a count check configured to request the instruction again when the number of lit colors differs from k;
   execution circuitry at or adjacent to the detectors configured to execute an operation identified by the lit colors; and
   a plurality of registers, each register being a hold-until-change element that updates and signals only when an incoming value differs from a held value.

2. The processor core of claim 1, wherein the dispersive element comprises a prism of at least one of optical glass, crystal, and quartz.

3. The processor core of claim 1, wherein the instruction identifiers are assigned in prime order or in odd-and-even order, the most frequently used instructions being assigned identifiers that are easiest to detect.

4. The processor core of claim 1, wherein the execution circuitry is configured to split a value too large for a lane into equal parts carried in parallel and rebuilt on output, and to grow a value too small for the lane.

5. The processor core of claim 1, wherein the execution circuitry is configured so that division by zero returns zero as a defined result.

6. The processor core of claim 1, wherein the execution circuitry comprises a three-way compare-and-jump unit that compares two values and selects one of three targets for lower, equal, and higher.

7. The processor core of claim 1, further comprising a plurality of pulsed sources arranged around the core, each pulsed source having its own time slot in a schedule and its own amount.

8. The processor core of claim 7, further comprising at least one of an opaque element and a deflecting element placed at a point where pulses of the pulsed sources are predicted to overlap.

9. The processor core of claim 1, further comprising a master pulsed source and a plurality of radial spokes of equal optical length carrying clock pulses to receivers, each receiver comprising a hold-until-change deskew element, and a controller that learns a per-spoke offset over repeated passes.

10. The processor core of claim 1, wherein one lit-color beam is broadcast to a plurality of execution units.

11. The processor core of claim 1, located at a processor site of a computing package comprising memory towers arranged around the processor site and at least one of shutters with a cycling element, a one-window-early gate, and spare lanes.

12. The processor core of claim 1, further comprising a hypervisor layer running on the core, virtual cores serving as workers of an endless-cores arrangement, and a control layer that spawns, contains, heals, and recycles the virtual cores and traps and denies cross-guest access.

13. The processor core of claim 1, further comprising a control layer configured, for an idle unit, to choose between leaving the unit on with backfill work from a queue and gating the unit off, according to the value of the backfill work and the idle energy of the unit.

14. A method of executing instructions, comprising:
   assigning frequently used instructions to a shorter fetch path and other instructions to a longer fetch path;
   sending each instruction as an identifier consisting of exactly k lit colors of M colors;
   dispersing the colors onto a detector row and determining, by threshold circuits, which colors are lit;
   requesting the instruction again when the number of lit colors differs from k;
   executing the identified operation with electronic circuitry at or adjacent to the detector row; and
   writing results into hold-until-change registers that update only when a value changes.

15. The method of claim 14, wherein executing comprises returning zero for division by zero.

16. The method of claim 14, wherein executing comprises a three-way compare selecting one of lower, equal, and higher targets.

17. The method of claim 14, wherein executing comprises splitting an oversize value into equal parts and rebuilding it on output.

18. The method of claim 14, further comprising timing a plurality of pulsed sources around the core in separate time slots and blocking or deflecting light at predicted overlap points.

19. The method of claim 14, further comprising checking, with a machine proof checker before building, at least that the three-way compare covers all cases, that division by zero returns zero, that a hold-until-change register does not fire on an unchanged value, and that loss of light from an identifier always lowers its lit count.

20. The method of claim 14, further comprising translating software written for another instruction set by a sealed-zone instruction translator before fetch.

21. A converter body, comprising:
   a housing holding a plurality of parallel lanes arranged as a packed array;
   the lanes comprising, in the same housing, at least one analog-to-digital lane, at least one digital-to-analog lane, and at least one serializer/deserializer lane;
   wherein the analog-to-digital lane comprises an electro-optic steering element that steers a beam according to an input signal onto a detector row, timed pulsed sources that set sampling instants, and a hold-until-change element that holds each sample until it changes;
   wherein the digital-to-analog lane comprises a plurality of sources of different amounts switched by input bits and summed on a detector;
   an output monitor; and
   a controller configured to correct lane timing and source amounts over repeated passes according to the output monitor.

22. The converter body of claim 21, wherein the packed array is a honeycomb array.

23. The converter body of claim 21, wherein the electro-optic steering element comprises a crystal or prism of lithium niobate.

24. The converter body of claim 21, further comprising at least one photoconductive sample-gate lane in which a light pulse makes a semiconductor gate conduct only for the duration of the pulse.

25. The converter body of claim 21, further comprising level labels marking the level reached at each conversion step.

26. The converter body of claim 21, further comprising a warm-up element that brings lanes to working temperature using redirected heat, and a heat-recapture path that returns heat to a store, the recapture being limited to the unused remainder.

27. The converter body of claim 21, wherein the controller spreads bursts of samples across free lanes and time slots in volleys.

28. The converter body of claim 21, wherein lanes are added to form a larger converter and matched to form a more efficient converter.

29. The converter body of claim 21, wherein light is coupled into the lanes at joints by graded-index tapers or lenses.

30. A signal-passing system, comprising:
   a gate limited by heat or rate;
   a splitting converter located before the gate and configured to break bits or energy into smaller pieces so that heat or energy per piece is lowered and more pieces pass the gate;
   a reinstater located after the gate and configured to restore the pieces; and
   a controller configured to set the number of pieces according to a measured condition of the gate.

31. The system of claim 30, wherein the splitting converter is a prism converter that releases smaller colors and the reinstater is a reversed prism that recombines them.

32. The system of claim 30, comprising more than one splitting converter or more than one reinstater on a side of the gate.

33. The system of claim 30, wherein the reinstater re-amplifies, re-shapes, and re-times the pieces.

34. The system of claim 30, wherein the gate is in a converter body according to claim 21.

35. The system of claim 30, wherein the gate is in a chambered cable carrying light, energy, or both.

36. An energy arrangement for a computing system, comprising:
   a computing heat source comprising at least one of a processor core, a converter, a computing package, and a rack;
   a phase-change store thermally connected to receive heat from the computing heat source;
   a thermoelectric harvester connected between the phase-change store and a sink;
   a controller configured to time harvesting to a state of the phase-change store; and
   a ledger of unused remainders, wherein the controller limits any recapture to the unused remainder recorded in the ledger.

37. The arrangement of claim 36, further comprising a radiative skin facing the sky and configured to refreeze the phase-change store, the controller scheduling refreeze to the coldest sky conditions.

38. The arrangement of claim 36, further comprising a boiling chamber and a condenser cooling the computing heat source, the phase-change store being refrozen when demand is low.

39. The arrangement of claim 36, further comprising a laser sending power along a chambered cable to photovoltaic converters at a receiving part, the same cable carrying data.

40. The arrangement of claim 36, further comprising a prism splitting sunlight onto at least two photovoltaic cells of different bandgaps feeding a store.

41. The arrangement of claim 36, further comprising a vehicle or carrier with a motor-generator recovering kinetic energy into a store during braking.

42. The arrangement of claim 36, further comprising an electrolyser, a hydrogen store, and a fuel cell, and a catalytic honeycomb body treating exhaust where combustion remains, exhaust heat entering the phase-change store.

43. The arrangement of claim 36, further comprising superconducting segments placed at an inner door only where the loss saved exceeds the cooling work for a cold stage.

44. The arrangement of claim 36, wherein the phase-change store comprises ice or an ice composite.

45. A method of controlling a computing system comprising a light-decoded processor core, a multi-lane converter body, and a plurality of energy-conversion routes, the method comprising:
   for each energy-conversion route, reading a sensor assigned to that route;
   learning an operating point for each route over repeated passes;
   scheduling work, sampling, cooling, harvesting, and refreeze according to the learned operating points;
   limiting recapture on each route to an unused remainder of that route; and
   rejecting any schedule in which a closed chain of stages would return more energy than it received without an outside input.

46. The method of claim 45, wherein the routes include waste-heat harvest, phase-change storage, radiative cooling, laser power delivery, and photovoltaic conversion.

47. The method of claim 45, further comprising correcting converter lane timing and source amounts from an output monitor, as an oxygen sensor corrects a three-way catalytic converter.

48. The method of claim 45, further comprising checking, with a machine proof checker, that recapture never exceeds the unused remainder and that a closed chain never outputs more than its input.

49. The method of claim 45, further comprising choosing, for each idle unit, leave-on with backfill or gate-off.

50. The method of claim 45, further comprising scheduling guests by a hypervisor on the processor core and on virtual cores, and trapping and denying cross-guest access.

51. A computing installation, comprising:
   a multi-chamber cable carrying light and energy, divided into a plurality of segments, each segment having at least one light emitter or link;
   at each of a plurality of the segments, a local energy store connected to feed the emitter or link of that segment;
   a plug-in connection from each local energy store to an outside source;
   a controller configured to charge each local energy store from the outside source when the outside source is available and to release energy from that store to its segment during a dip in the outside source; and
   a ledger of stored and released energy, wherein the controller limits any recapture into a store to an unused remainder recorded in the ledger.

52. The installation of claim 51, wherein the local energy store at a segment feeding a pulsed light source comprises a capacitor that supplies short bursts and is refilled from the outside source between bursts.

53. The installation of claim 51, further comprising a computing unit formed of cells or boards wrapped around the cable, each cell or board having its own local energy store and a plug-in connection to a rack feed, such that the cell or board rides through a dip and may be removed while powered.

54. The installation of claim 51, wherein a local energy store holds the state of hold-until-change registers through a dip in the outside source.

55. The installation of claim 51, wherein the controller and an owner stop path of the controller are powered from their own local energy store when the outside source is cut.

56. The installation of claim 51, wherein a local energy store is also charged from at least one of a thermoelectric harvester, a photovoltaic converter fed by light carried in the cable, and regenerative braking of a carrier.

57. The arrangement of claim 36, wherein each of a plurality of units of the computing system has its own local energy store and a plug-in connection to an outside source, the controller charging the local energy stores from the outside source and from the thermoelectric harvester and releasing them during dips or peaks.

58. The installation of claim 51, wherein the controller releases energy from the local energy stores in at least one pocket-trigger mode selected from release when a store reaches capacity, release each time a pulse or carrier passes the segment, and release at a selected speed.

59. The installation of claim 51, wherein each local energy store is a power cube nested in a wall of a chamber of the cable in a honeycomb arrangement and is charged from a heat and power cross-feed loop.

60. The installation of claim 51, wherein a stripped section of the cable carries no store on its path, and local energy stores for that section are placed only at its endpoints or at emitter drivers.

61. An energy arrangement for a computing system, comprising:
   a spark source comprising at least one of a pyrophoric alloy, flint and steel, pyrite, and a piezoelectric element;
   a trigger configured to actuate the spark source from at least one of light carried in the computing system, recaptured heat acting on a thermal actuator that releases stored mechanical energy, and energy accumulated in a local store and released in a pocket-trigger mode;
   a use of the spark comprising at least one of igniting a fuel, measuring by passing spark light through a dispersive element onto a detector row, and converting spark or piezoelectric energy into a local store; and
   a ledger recording consumed spark material and trigger energy, wherein spark output is limited to the chemical energy of the consumed material plus the trigger energy.

62. The arrangement of claim 61, wherein the dispersive element and the detector row are those of the processor core of claim 1.

63. The arrangement of claim 61, wherein pulses from the piezoelectric element are accumulated in the local store and released when the local store reaches capacity.

64. The arrangement of claim 61, further comprising a pyroelectric element charged by temperature swings of pulsed light sources or refreeze cycles of a phase-change store, the charge feeding the local store.

65. The arrangement of claim 61, wherein the fuel is ignited in a catalytic-converter-style body or a burner of a fuel-cell reformer, and spark timing is set by a control layer from oxygen-sensor feedback.

66. The arrangement of claim 61, wherein the spark serves as a test light source for loss measurement along paths of a multi-chamber cable.

67. The arrangement of claim 61, wherein a control layer counts consumed spark material and schedules its replacement.

68. The installation of claim 51, wherein the controller selects the chemistry of each local energy store according to the role of its unit from lithium-ion, sodium-ion, lead-acid, nickel-based, flow, metal-air, solid-state, and capacitor stores.

69. A battery pack for a computing system, comprising:
   cells seated in a honeycomb within walls of chambers of a cable or rack unit, with a heat spreader between the cells and coolant in the chamber walls;
   a pocket buffer configured to carry load pulses and to release in at least one pocket-trigger mode, such that the cells deliver a substantially flat current; and
   a controller configured to schedule charge and release of the cells according to their chemistry.

70. The battery pack of claim 69, further comprising a light-read monitor that assigns each cell a colour lane and passes the lanes through a dispersive element onto a detector row, such that one detector row reads a plurality of cells.

71. The battery pack of claim 70, wherein the dispersive element and the detector row are those of the processor core of claim 1.

72. The battery pack of claim 69, further comprising a thermal hold loop that uses recaptured heat, limited to an unused remainder, to keep the cells within a working range.

73. The battery pack of claim 69, wherein the cells are flow-battery cells and the electrolyte moves through the honeycomb in self-moving loops.

74. The battery pack of claim 69, wherein the heat spreader comprises boron arsenide or aluminum nitride.

75. A latch arrangement for a computing system, comprising:
   a bistable latch configured to stay in each of two states without holding energy and to change state when moved by at least one of recaptured heat, light, fluid flow, and contact; and
   at least one function performed by the change of state, selected from releasing a local energy store, striking a spark source, gating light in a light path, reversing a flow, light, current, or heat path, and opening a coolant bypass;
   wherein each change of state uses a switching pulse and the latch delivers no more energy than it receives.

76. The arrangement of claim 75, wherein the latch comprises a plurality of materials in layers selected from laminates, bimetal or trimetal stacks, fibre composites, and graded layers, the layers setting a snap temperature.

77. The arrangement of claim 75, wherein the latch is lined with at least one of a heat-spreader layer, a light-channel coating, and a liquid-metal contact layer.

78. The arrangement of claim 75, wherein the latch turns a polarizer or waveplate in the light path of the processor core of claim 1.

79. The arrangement of claim 75, wherein the latch strikes the spark source of claim 61 through a piezoelectric or pyrophoric striker.

80. The arrangement of claim 75, wherein the latch releases the pocket buffer of claim 69 or a local energy store of claim 51 in a pocket-trigger mode.

81. The arrangement of claim 75, wherein the latch closes a contact that carries current with no diode forward drop, and diodes are placed only where one-way flow is always needed.

82. The arrangement of claim 75, further comprising at least one of an optical isolator protecting a light source, a thermal diode, and a check-flap, giving one-way flow of light, heat, or coolant.

83. The arrangement of claim 75, wherein the latch is a one-piece flexure that replaces a hinge, a pin, a spring, and a clip.

84. The arrangement of claim 75, further comprising a flow-driven piezoelectric flap placed only in exhaust or waste flow and charging a local store.

85. A zoned flow arrangement for a cable or unit of a computing system, comprising:
   a plurality of chambers or paths including at least two of a suction zone held at partial vacuum with suction applied at one or more points, a hard-vacuum zone, and an ionized-air zone having an emitter and a collector producing an ionic wind at about atmospheric pressure;
   valves separating the zones; and
   a controller configured to operate the zones according to a zone map;
   wherein useful flow work does not exceed the energy supplied to pumps and emitters.

86. The arrangement of claim 85, wherein the hard-vacuum zone surrounds a light path or a local energy store and the suction zone carries coolant.

87. The arrangement of claim 85, wherein suction is applied at a plurality of points spaced along the path.

88. The arrangement of claim 85, further comprising a reservoir pumped down over time and released in bursts through the valves in a pocket-trigger mode to move carriers, coolant, or cleaning plugs.

89. The arrangement of claim 85, wherein the valves are bistable latches of claim 75 that hold each state without holding energy.

90. The arrangement of claim 85, wherein the controller prevents high voltage in any zone whose pressure approaches a region of minimum breakdown voltage and prevents ignition in any zone containing hydrogen.

91. The arrangement of claim 85, wherein ozone from the ionized-air zone is decomposed on a catalytic surface of the catalytic-converter-style body of claim 21.

92. The arrangement of claim 85, wherein heat from the pumps and emitters is passed to an energy recapture arrangement limited to an unused remainder.

93. The arrangement of claim 85, wherein the cable is the multi-chamber cable of claim 51 and the zones are placed in its chambers.

94. The arrangement of claim 85, wherein the hard-vacuum zone surrounds the battery pack of claim 69 or a thermal store to reduce heat exchange with surroundings.

95. A foam arrangement for a cable or unit of a computing system, comprising at least one foam selected from closed-cell foam, open-cell metal foam, ceramic or carbon foam, aerogel-like foam, and liquid foam formed by mixing air and a liquid through a mesh, the foam being placed for at least one of insulating, cooling, sealing, damping, and diffusing light, wherein any liquid foam is placed only in a zone at about atmospheric pressure.

96. The arrangement of claim 95, further comprising a foaming pump that meters air and a liquid through at least one mesh screen to form the liquid foam on demand.

97. The arrangement of claim 95, wherein a foam core is held in a hard-vacuum zone of claim 85 to insulate a store or light path.

98. The arrangement of claim 95, wherein open-cell metal foam with coolant flowing through it is placed in a suction zone of claim 85.

99. The arrangement of claim 95, wherein a clear or translucent foam diffuses spark or test light outside signal paths.

100. The arrangement of claim 95, wherein the foam comprises layers or a graded mix of a plurality of materials.

101. The arrangement of claim 95, wherein the foam is lined or filled with a heat spreader or a coating.

102. The arrangement of claim 96, wherein the liquid foam seals, cleans, or suppresses fire around the battery pack of claim 69.

103. A surface pocket arrangement for a computing system, comprising a face of a rack, unit, cable, or store having a plurality of pockets formed as indents or out-pockets of half-sphere or other selected shape, each pocket being empty, filled, filled and sealed, or solid, the pockets being placed for at least one of heat transfer, heat buffering, insulation, and seating of battery cells.

104. The arrangement of claim 103, wherein pockets near hot spots are filled with a phase-change material and sealed, and are reset by refreeze cycles.

105. The arrangement of claim 103, wherein out-pockets seat cells of the battery pack of claim 69.

106. The arrangement of claim 103, wherein pockets are sealed with vacuum to insulate.

107. The arrangement of claim 103, wherein pocket fills are selected from phase-change material, liquid metal, gas, foam, and a heat spreader.

108. A vortex arrangement for a computing system, comprising at least one of a swirl element in a coolant or air chamber, a vortex-shedding body with a sensor measuring flow by shedding frequency, a cyclone removing particles or droplets from a suction zone, a vortex tube on an existing compressed-air supply, and a vortex-ring generator carrying bursts from a reservoir, wherein heat flows from the vortex tube are limited by its compressor work and inlet stream.

109. The arrangement of claim 108, wherein the swirl element is placed over a dimpled surface of claim 103 and the controller sets swirl by net heat transfer less pumping cost.

110. The arrangement of claim 108, wherein the vortex-shedding body drives a piezoelectric flap of claim 84 so that the sensor is self-powered.

111. The arrangement of claim 108, wherein the hot stream of the vortex tube is passed to an energy recapture arrangement limited to an unused remainder.

112. The arrangement of claim 85, further comprising a regenerative wall through which coolant passes before being used or reused.

113. The arrangement of claim 95, wherein coolant transpires through a porous or foam wall to cool a hot surface.

114. The arrangement of claim 103, further comprising a heat-shield skin or honeycomb thermal-protection cells with filled pockets on a hot spot.

115. A structure for a computing system, comprising at least one of a graded spreader of aluminum nitride with copper pillars and a boron arsenide skin, a phase-change material held in open-cell metal foam, a graded metal-to-ceramic foam wall, a laminated latch with a spreader lining, a metasurface dispersive element, a thermal metamaterial skin, a vibration pocket array, and a frequency-selective skin, placed in a cable, unit, rack, or store.

116. The structure of claim 115, wherein the metasurface dispersive element replaces the dispersive element of the processor core of claim 1 and disperses lanes onto its detector row.

117. The structure of claim 115, wherein the phase-change material in open-cell metal foam fills pockets of claim 103.

118. The structure of claim 115, wherein the boron arsenide skin is placed only at the hottest spots of the graded spreader.

119. The structure of claim 115, wherein the graded foam wall carries transpiration coolant of claim 113.

120. An arrangement for a computing system applying principles drawn from particle accelerators at low power, comprising at least one of a resonant cavity that stores energy and releases it at a pocket trigger, a focusing or steering lens shaping an ion-wind flow or charged carriers in an ionized-air zone, and a buncher compressing pulse trains or bursts into timed bunches, wherein the cavity returns no more energy than it stored and focusing adds no energy.

121. The arrangement of claim 120, wherein the lens is electrostatic or magnetic and is placed in an ionized-air zone of claim 85.

122. The arrangement of claim 120, wherein the buncher times reservoir bursts of claim 88 or light pulses of the processor core of claim 1.

123. The arrangement of claim 120, wherein the resonant cavity is superconducting and is cooled by a cold-liquid stage.

124. A method of making a structure of claim 115, comprising ion implantation or beam processing of at least one of boron arsenide, aluminum nitride, diamond, and a metasurface layer.

125. A bait layer for a control layer of a computing system, comprising a plurality of baits having no legitimate use, distributed across units of the computing system and including at least one of decoy credentials, decoy data, decoy services, tarpits, decoy hardware ports, decoy light lanes, decoy memory regions, and decoy energy pockets, wherein upon interaction with any bait the control layer records behavior, builds a fingerprint, isolates the source, and exposes it to an owner, and takes no action against systems outside the computing system.

126. The bait layer of claim 125, wherein the decoy light lanes and decoy memory regions are lanes and regions of the light-based memory of the processor core of claim 1.

127. The bait layer of claim 125, wherein legitimate tools are recorded on a list of marked correct behavior and are not flagged.

128. The bait layer of claim 125, wherein fingerprints from a plurality of baits are correlated to group swarms of automated agents and unknown attack types.

129. The bait layer of claim 125, wherein the isolated source is held in a contained enclosure and its activity is stamped and followed.

130. The bait layer of claim 125, wherein the baits rotate and fade on their own.

131. The bait layer of claim 125, wherein baits are placed in chambers of the multi-chamber cable of claim 51 and in zones of claim 85.

132. The bait layer of claim 125, wherein the decoy energy pockets imitate local energy stores of claim 51.

133. A passive ventilation arrangement for a computing system, comprising a vertical stack channel having a low inlet and a high outlet through a rack, unit, or room, and vent flaps formed by self-moving latches or flaps of claim 75 that open according to temperature or pressure difference, wherein air is moved only by existing temperature and pressure differences.

134. The arrangement of claim 133, further comprising wind-side inlets and lee-side outlets.

135. The arrangement of claim 133, further comprising a pressure-relief flap that passes the burst of flow when a door, panel, or chamber is opened until pressures equalize.

136. The arrangement of claim 133, further comprising a thermosiphon liquid loop that circulates without a pump.

137. The arrangement of claim 133, wherein the stack channel is assisted by a suction zone of claim 85 and a fan or suction backup operates when the differences are insufficient.

138. The arrangement of claim 133, wherein the outlet carries a swirl element of claim 108 or the channel is lined with pockets of claim 103 or foam of claim 95.

139. A nose-like inlet for a computing system, comprising a hair array of fibres, wires, or flexures that catches particles, a cilia conveyor of beating elements that moves caught particles toward a purge, and a sensor array of broadly responsive sensors whose combined pattern identifies a substance, wherein the purge clears the inlet with a burst from a stored-pressure or suction zone.

140. The inlet of claim 139, further comprising a renewable sticky trap.

141. The inlet of claim 139, further comprising a swirl channel that warms, cools, or humidifies incoming air using recovered heat.

142. The inlet of claim 139, wherein the sensor array includes light-based sensors and identifies at least one of smoke, coolant leaks, battery venting, and arcing.

143. The inlet of claim 139, placed at an inlet of at least one of the multi-chamber cable of claim 51, a zone of claim 85, a stack channel of claim 133, and a battery pack.

144. A control layer that places and throttles parallel processor workloads using readings from at least one of the sensor array of claim 139, the pockets of claim 103, the vent flaps of claim 133, and battery packs, toward cooler and cleaner zones, and feeds the readings to safety alarms and to the bait layer of claim 125.

145. A computing system comprising a plurality of through-material power links, each comprising a transmitter and a receiver separated by a wall and coupled inductively, resonantly, capacitively, by radio frequency, optically, or ultrasonically, the links being placed in or around chambers of the multi-chamber cable of claim 51, wherein each receiver feeds a local energy store.

146. The system of claim 145, wherein an outside power source couples to the system through at least one of the links at a short gap.

147. The system of claim 145, wherein an optical link is received by a photovoltaic converter.

148. The system of claim 145, wherein the links are placed in or around rack boards, pockets of claim 103, or zones of claim 85.

149. The system of claim 145, wherein a control layer caps transmitted power to within exposure limits and loss heat is recovered.

150. The system of claim 145, wherein the receiver feeds a battery pack and a pulse buffer.

151. A unified cell for a computing system, comprising in one tile at least four of: a lane slice of the processor core of claim 1, a lane of the converter body of claim 21, a chamber segment with a local energy store of claim 51, a latch of claim 75, a zone of claim 85, a foam of claim 95, pockets of claim 103, a swirl element of claim 108, a nose-like inlet of claim 139, a power link of claim 145, and a bait of claim 125, wherein faces of the tile carry matching interfaces so that a plurality of the cells tile into a larger unit.

152. The cell of claim 151, wherein the tile is hexagonal.

153. The cell of claim 151, provided in a plurality of sizes, wherein the size at each placement is selected by scaling rules including that surface-to-volume ratio varies inversely with size.

154. The cell of claim 151, wherein a power link gap is scaled with the size of the cell so that coupling is kept.

155. The cell of claim 151, wherein each cell carries a control-layer agent and the control layer selects cell count and size for each placement.

156. An energy compression arrangement for a computing system, comprising a field compression store holding magnetic or electric field energy in a chamber segment of the multi-chamber cable of claim 51 or in a capsule, a pulse compressor that releases stored energy in a pulse shorter than its charging time, and a polarity reverser that runs a path in normal and reversed polarity, wherein the released energy does not exceed the energy supplied.

157. The arrangement of claim 156, wherein the chamber holds a pressurized or insulating fill that raises the breakdown limit of the electric field store.

158. The arrangement of claim 156, wherein the compressed energy is carried on a superconducting path.

159. The arrangement of claim 156, wherein the pulse compressor is a chirped optical pulse compressor in a light lane.

160. The arrangement of claim 156, carried in the unified cell of claim 151.

161. A breathable skin for a face of a unit, cable, rack, or battery pack of a computing system, comprising a wicking layer, a vapor-permeable liquid-proof layer, and self-regulating pores that open when hot and close when cool, wherein water drawn by the wicking layer evaporates to cool the face.

162. The skin of claim 161, wherein the pores are formed of self-moving bimetal or shape-memory flaps of claim 75.

163. The skin of claim 161, further comprising a hydrogel layer that absorbs moisture and releases it as evaporative cooling.

164. The skin of claim 161, wherein the wicking layer draws water recovered as condensate from a cooling loop, or from pockets of claim 103.

165. The skin of claim 161, wherein the vapor-permeable liquid-proof layer vents gas from a sealed battery pack.

166. The system of claim 145, wherein at least one link carries data and power together, and its receiver comprises a splitter that divides received energy between information decoding and the local energy store.

167. The system of claim 145, wherein links in a plurality of cable segments or unified cells of claim 151 form a relay chain carrying signals from one side of a building to another, and nodes of the chain serve as wireless hotspots.

168. The system of claim 145, further comprising a shared entry that joins an outside power feed and an outside communication line to light lanes of the multi-chamber cable of claim 51.

169. The system of claim 145, further comprising a harvester that collects spare radio energy to power the sensor array of claim 139 or a bait of claim 125.

170. The system of claim 166, wherein a control layer sets the division between data and power and caps transmitted power within exposure limits.

171. An eye-like sensing arrangement for a computing system, comprising at least three of: a compound array of lens-and-detector units; an iris that sets the light entering a lane or detector; a layered detector with a back reflector that returns light for a second pass; polarization and multi-band channels; an infrared pit detector; and an eyelid wiper with a fluid film that cleans a window; wherein the arrangement senses light lanes, a processor core, an inlet, a rack, or a part during making.

172. The arrangement of claim 171, wherein the back reflector is behind photodetectors of the processor core of claim 1 or a photovoltaic converter.

173. The arrangement of claim 171, wherein the iris or the eyelid wiper is formed of a self-moving latch of claim 75.

174. The arrangement of claim 171, wherein the fluid film is fed by the breathable skin of claim 161.

175. The arrangement of claim 171, used to test a unified cell of claim 151 before the cell is tiled.
