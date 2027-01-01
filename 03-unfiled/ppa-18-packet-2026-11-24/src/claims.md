## Claims (optional for a provisional)

The following claims are provided to illustrate the subject matter of this provisional application. They do not limit the disclosure above.

1. A linked-unit system, comprising:
   a power source;
   a superlink having a root fed by the power source and a plurality of branch levels, each branch point splitting into two branches of equal length, such that a plurality of end points each lie at the same path length from the root;
   a chain of units joined by the superlink, the chain comprising at least two of a chambered cable, a super cable, a memory tower, a rack wrap, and a pull-out board rack; and
   a control layer configured to read spare power, spare cooling, and spare computing capacity of the units and to lend spare power, spare cooling, or spare computing capacity from a unit having spare to a unit needing it over the superlink.

2. The system of claim 1, wherein the superlink carries at least two of electrical energy, coolant, light, and data along the same branches.

3. The system of claim 1, wherein the control layer is configured to reroute idle energy and extra energy of the units to units or stores where the energy is used.

4. The system of claim 1, further comprising isolating switches or valves by which a branch opts out of sharing and runs on its own reserve.

5. The system of claim 4, wherein the control layer opts a branch out when a fault is found, during maintenance, or when an attack is suspected.

6. The system of claim 1, further comprising alternate branches physically separated from the branches of the superlink, the control layer feeding a unit over an alternate branch when a link of the superlink breaks or is attacked.

7. The system of claim 1, wherein, when loads of the units peak together, the control layer shifts peaks in time using stores.

8. The system of claim 1, wherein the branches comprise at least one of tree-root paths, vein paths, helical paths, and coated channels.

9. A unit energy-accounting system, comprising:
   at least one sensor configured to measure energy of a unit;
   a memory holding (a) a baseline energy representing a total energy of the unit before outside loads act on it, (b) an effective energy representing the baseline energy adjusted or scaled for an environment of the unit, and (c) a molar heat-content budget for each of a plurality of substances of the unit; and
   a control layer configured to compare the measured energy with the baseline energy, the effective energy, and the molar heat-content budget, and to schedule work, route power or coolant, or place recapture according to the comparison.

10. The system of claim 9, wherein the environment comprises at least one of temperature, pressure, rotation, motion, field, and load.

11. The system of claim 9, wherein the control layer selects a phase change of a substance for cooling or storage according to the molar heat-content budget.

12. The system of claim 9, wherein the control layer flags a fault or an attack when the difference between the measured energy and the baseline energy does not fit an expected load.

13. The system of claim 9, wherein the memory further holds at least one of a per-photon energy of a light lane, a magnetic field strength limit of a coil or link, an alternating-current quantity, and an inductance of a coil.

14. The system of claim 9, wherein the unit is a unit of the linked-unit system of claim 1.

15. An energy-loss recapture arrangement, comprising:
   a follower stage placed along an energy-loss path of a unit and configured to track the loss path, the follower stage comprising at least one capture element selected from a heat exchanger, a heat-to-work converter, a vibration harvester, a photodetector, a radio-energy harvester, and a charge collector;
   a router configured to route what the capture element captures to at least one of a store, a recapture loop, cooling, preheating, drying, defrosting, and sensing; and
   a ledger recording, for the loss path, an amount given off and an amount captured, the amount captured being no more than the amount given off.

16. The arrangement of claim 15, wherein the follower stage is placed first at the hottest or most concentrated point of the loss path.

17. The arrangement of claim 15, wherein a control layer raises a hot-side temperature by collecting heat near its source and lowers a cold-side temperature using a cold store.

18. The arrangement of claim 15, wherein captured heat is used directly as heat when the control layer finds that more useful than conversion to work.

19. The arrangement of claim 15, comprising a plurality of follower stages on loss paths of different forms, including at least two of heat, vibration, stray light, stray radio energy, leftover charge, and warm exhaust.

20. The arrangement of claim 15, wherein the unit is joined to other units by the superlink of claim 1 and captured energy is shared over the superlink.

21. A test-core arrangement, comprising:
   a plurality of test cores, each being a physical core, a simulated core, or a hybrid thereof, run by a control layer;
   crystal elements held in the test cores and used as at least one of timing, memory, light filtering or steering, detection, and vibration sensing elements; and
   wherein the control layer applies crystal elements that test well to other units and repeats the tests.

22. The arrangement of claim 21, wherein the crystal elements comprise at least one of a piezoelectric resonator, a photonic crystal, a scintillating crystal, and a periodically driven many-body crystal system used as a timing, memory, or sensing element.

23. The system of claim 1, further comprising gravity sensors carried by the units, readings of the gravity sensors feeding at least one of navigation backup, site mapping, and finding dense materials or voids.

24. The system of claim 23, wherein the readings are shared over the superlink.

25. A networked service arrangement, comprising:
   a plurality of installed units of claim 1 placed in equipment, vehicles, or buildings and joined into a mesh by at least one of the superlink, a through-material wave link, and a wireless link;
   a control layer configured to survey, over the mesh, nearby outside systems that are not part of the installed units; and
   an authorization gate configured to require consent of an owner of an outside system before any connection to that outside system is made, the control layer offering, upon consent, an add-on service to the outside system.

26. The arrangement of claim 25, wherein the add-on service comprises at least one of lending spare power or cooling, acting as a relay or hotspot, carrying data or power over a shared wave link, running an energy-loss follower on losses of the outside system, and keeping an energy ledger for the outside system.

27. The arrangement of claim 25, wherein, in the absence of consent, the control layer makes no connection to and takes no control of the outside system.

28. The arrangement of claim 25, further comprising a metering and agreement record that logs each consented add-on service for licensing.

29. A deep-space relay sensing arrangement, comprising:
   a chain of relay nodes extending a mesh of claim 25 beyond installed units into space, the relay nodes joined to a control layer and used for mapping and early warning;
   each signal, data item, or message being marked on entry so that a forward-traced path is traced back for a return; and
   a relay node configured to hold a marked item when a next link is unavailable and to forward it when the link opens.

30. The arrangement of claim 29, wherein the relay nodes are carried on orbital units of an incorporated application.

31. The arrangement of claim 29, wherein the arrangement performs sensing and relay only.

32. A mapping and health-check arrangement, comprising:
   a control layer configured to pass sensing energy through a material and to range by reflected pulses;
   a mapping stage configured to measure and map, from returns of the sensing energy, at least one of an object, a body, and an item of equipment, including an interior feature reached by the through-pass sensing;
   a health-check stage configured to compare the returns against expected signatures to confirm that equipment is operating without a fault; and
   a warning stage configured to raise an alert when a measurement is out of range or a fault or hazard is found.

33. The arrangement of claim 32, wherein the alert feeds planning for evacuation or pre-staging of supplies.

34. The arrangement of claim 32, wherein the sensing energy comprises at least one of radar, sonar, optical, and through-material wave energy of an incorporated application.

35. A two-way transducer arrangement, comprising:
   a transducer element placed where a unit produces electrical hum, electrical noise, or mechanical vibration, the element being one of a piezoelectric, electromagnetic, and magnetostrictive element;
   a control layer configured to operate the element in a harvesting direction, in which stray hum, noise, or vibration is turned into electrical power routed to a store or recapture loop, and in a driving direction, in which the element is driven to produce controlled sound or vibration for at least one of sensing, signaling, cooling, and a defensive effect.

36. The arrangement of claim 35, further comprising a damping control configured to drive the element out of phase with an unwanted hum or vibration to cancel it.

37. The arrangement of claim 35, wherein harvested power is routed to the energy-loss follower of claim 15.

38. The arrangement of claim 35, wherein the produced sound or vibration is used for echo sensing by a mapping or health-check arrangement.

39. The arrangement of claim 35, wherein the control layer further operates the element in an amplifying direction that boosts a signal, electrical power delivered to a load, sound, or vibration, the boosted output being drawn from a supplied input energy.

40. The arrangement of claim 21, wherein the test cores comprise at least one of a digital core, a virtual core, and a quantum core run on quantum hardware or a quantum simulator, applied across units and arrangements of an incorporated application.
