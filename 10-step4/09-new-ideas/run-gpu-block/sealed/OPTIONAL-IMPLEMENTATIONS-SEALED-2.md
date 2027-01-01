# SEALED: optional optional implementations for PN-9A rooms (/). NOT the. Numbered choices to pick or reject.

Private. Not filed. Not in the PN-9A specification, drawings or claims as the invention. project-tooling is not an inventor. These are settings and ideas used to make the room sims run, or that the sims suggested. They become the only if selection open them in the words (Approve / Change / Drop in chat), and then they would need a separate claim review.
Written Tue Dec 1, 2026, PM PT. Sources: run-cuda-w11- (SIM-CUBE-.json) and run-cube-all-cuda-crush- (RESULTS-.md). All numbers are model results, not bench.

Where the PN-9A spec uses these only inside simulation tables, it uses generic wording ("mirror-coated shell", "reflector at the catch point"). The tables for the best room plans (capsule 52 / 74 / 83 % caught) used OPT-R1 and OPT-R2.

- OPT-R1: Dielectric-mirror shell over a clear core inside each room (best wall in the sweep: 24 / 32 / 39 % caught for a cube room before any reflector; with the catch-point reflector in the room-plan table).
- OPT-R2: Compound parabolic concentrator (light funnel) at the PIN catch point (all faces + funnel on a clear cube: 30 / 57 / 73 %).
- OPT-R3: Baffled or bent (light-tight) channels and tunnels through rooms, so open channels do not cost about 10 points of capture (74 to 64 % mid).
- OPT-R4: Switched doors instead of moving rooms: electro-optic / PIN-diode / SOA switches (1-10 ns) or an electronic door as page-table remap or crossbar (10 ns-1 µs). In the model, physical turns (10-100 ms, assumed) are too slow for per-layer or per-token work.
- OPT-R5: Hex-prism room lattice with 8 doors per room for on-die and superunit meshes (mean 5.38 hops against 6.0 for cube rooms with 6 doors, -10.4 %); neutral for RACKLINK, where the filed hypercube already averages 4.51 hops.
- OPT-R6: Blocking (ideal-diode) switches at 48 V / 12 V feeds only (0.10 / 0.06 / 0.04 % loss at 48 V), never in series on a 0.65 V core rail (a Schottky there costs 69 / 54 / 46 % of the rail). An electrical diode does not stop light.
- OPT-R7: Physical Rubik-style turning only at rack or tray level (pads, wrap, superunit), where a 10-100 ms turn is fine for hour-scale rotation or service; not inside sealed units (model: a loss).
- OPT-R8: Room-score weights light 0.4 / cooling 0.3 / tiling 0.2 / doors 0.1, used only as a tie-break for the one-size-fits-all (lower tier) version; the individual-room version takes its own per-use winner.
- OPT-R9: Registered light from the PIN used to monitor, identify colour channels and contain crosstalk (energy back is only 0.03 / 0.22 / 0.92 % of link energy, so this is a monitoring value, not power).
- OPT-R10: A 15 % hollow core in a room (capsule room: 47 / 72 / 82 % caught against 52 / 74 / 83 % solid), kept for cooling reach.

Reading notes for the packet (not options):
- The "comb"  is read as honeycomb in claim 25 and the room plans.
- quote ends with an emoji in chat; the spec and claim review quote the words only.
- quote stops after "." The rest of that message concerns CUDA, which is on hold, and is left out of PN-9A.
- Heat-activated split cells in rooms (#379,  /) are on hold and not in PN-9A.
