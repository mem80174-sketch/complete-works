# -*- coding: utf-8 -*-
# Content-only combo pass data (18 Nov 2026 PT). Every piece is the: a verbatim quote with date, or an existing draft piece.
# Basis: W = the words; D = in the draft file (origin confirmed  17 Nov "1. Yes 2. Yes go", counsel decides inventorship); P = inventor pick.

PIECES = {
# code: (name, date label PT, verbatim quote or None, draft refs, basis)
"PR": ("Prism paths with angles","12 Nov 2026, ",".","CONCEPT §§3-9; claims 10, 32","W"),
"HG": ("HoldGate: side/top latch holds a value until it changes","12 Nov 2026, ","","claims 1-3, 15-20","W"),
"TP": ("TwinPath: short path and long path by bit value","12 Nov 2026, ",".","claims 10, 137, 145","W"),
"BN": ("Bounces add delay on the short or long path","12 Nov 2026, ",".","CONCEPT §9.4","W"),
"PF": ("Top latch for perfect timing","12 Nov 2026, ","","claim 18 (deskew to a common timing reference)","W"),
"FS": ("Faster-firing light on the short path","12 Nov 2026, ","","claims 171-172","W"),
"MT": ("Mid-elevator then edges, a third of the way up","12 Nov 2026, ","","claims 146-147; CONCEPT §17","W"),
"LG": ("Pulsed / change-only light gated by the latch","13 Nov 2026, ","","claims 4-6, 169; CONCEPT §23.15","W"),
"AS": ("Activity signal from the latches; rack signal, three levels","16 Nov 2026, ","[logB-4067]","claims 7-9, 85-86","W"),
"LP": ("Latch placements; receiving end with the hub tile preferred","16 Nov 2026, 5:28 PM and ","[card@1721]","claims 15-20","W"),
"CPU": ("The intent for a better CPU","16 Nov 2026, ","","CONCEPT §26 (package only); claims 14, 137","W"),
"CT": ("Cryogenic operation of the stack or the path and latches","CONCEPT §11.4 (written under the 12 Nov 'more advanced versions' direction)",None,"CONCEPT §11.4, §29; honest limits written there","D"),
"RH": ("Radiation-hardened latches","CONCEPT §11.3",None,"CONCEPT §11.3, §31 item 25 (export flag)","D"),
"TM": ("Tamper-evident path monitor","CONCEPT §11.6",None,"CONCEPT §11.6, §31 item 26 (export flag)","D"),
"RR": ("Reroute around a failed column; partly-failed tower as a lower tier","CONCEPT §11.7; pick A6, 17 Nov 2026, : 'A6: adopt as a tier route'",None,"CONCEPT §11.7, §31 items 27 and 45; claims 94, 96","D/P"),
"WD": ("Wavelength (colour) per layer","CONCEPT §11.2",None,"CONCEPT §11.2; claims 42-47","D"),
"FI": ("Fibre to the base for source delivery","CONCEPT §19",None,"CONCEPT §19; claim 77","D"),
"SC": ("Shutters and a cycling element (eye-test machine)","17 Nov 2026, ","","claims 144-145, 156, 170-172","W"),
"W1": ("Open the gate one window early","17 Nov 2026, ",".","claims 21, 169-172","W"),
"NP": ("Steering without a prism (polarization, lenses, path length, sound)","17 Nov 2026, ","","claims 130-136","W"),
"FG": ("Flood-gate (gravity) movement of gas, liquid, solid or powder","17 Nov 2026, ","","claims 150-151, 162-164","W"),
"TW": ("Towers; widths down to a single light lane","17 Nov 2026, ",".","claims 13, 14, 48-52, 191, 193-195","W"),
"SZ": ("Scale: smallest to largest, down to components","17 Nov 2026, ",".","claims 184-195; CONCEPT §28","W"),
"HC": ("Hollow core (power, speed, heat, wires)","17 Nov 2026, ","Hollow should help power, speed, heat","claims 56, 125, 161","W"),
"SH": ("Shapes: alphabet and keyboard, honeycomb, leaf veins, golden ratio, egg and shell","17 Nov 2026, , , ","Also perhaps golden ratios if that helps","claims 113, 115, 116, 127-129, 153","W"),
"NA": ("Coolant through a nautilus shape, pushed by excess heat or power","17 Nov 2026, ",".","claim 148","W"),
"PU": ("Pump driven by heat plus regular power","17 Nov 2026, ","?","claims 159-161, 166-168, 173-174","W"),
"HR": ("Absorb and reuse the heat as energy","16 Nov 2026 (afternoon)","?","claims 85, 174, 197","W"),
"RS": ("Room to spare: save power or charge the top piece","16 Nov 2026 (afternoon)","?","claim 197","W"),
"FN": ("No fan; use that space for other stuff","17 Nov 2026, ",".","claims 196-197, 199","W"),
"ST": ("Battery or storage device; heat/power loop; reverse so heat feeds storage","17 Nov 2026,  (also  and )","","claims 85, 125; CONCEPT §24.1 item 13","W"),
"MG": ("Magnets: four uses, shielding options, store or convert the field, spinning and power lines","17 Nov 2026,  (also ,  and )","?","claim 88; idea log  to ; FRESH-SIM-REPORT.md part 34","W"),
"SV": ("Sound, frequency, vibration","16 Nov 2026, ","?","claims 68, 135, 160","W"),
"RD": ("Radiator and vacuum like outer space","16 Nov 2026, 10:43 PM and ","","claims 81, 86-87, 189","W"),
"CL": ("Climates and enclosures","16 Nov 2026, ",".","claims 81-84","W"),
"MA": ("Materials genus, ceramic, pykrete, insulation, foil covers","16 Nov 2026 (afternoon); 12 Nov ; 17 Nov ","","claims 141-142, 204; CONCEPT §23.17","W"),
"CC": ("Cooling and power supply at the racks; cooling classes","16 Nov 2026 (afternoon)",".","CONCEPT §23.20, §31.8 (classes C1-C5)","W"),
"DP": ("Drop what costs the most power","17 Nov 2026, ",".","claims 169-172","W"),
"LS": ("Other light sources: gas laser, pure light, tray lasers plus rack backup","16 Nov 2026 (afternoon); ","?","claims 4-6, 77; CONCEPT §19","W"),
"QR": ("Quantum control racks as a use (place of use only)","17 Nov 2026, ","","CONCEPT §24.1 item 24, §29; claim 198","W"),
"PK": ("Computing package: a processor plus the memory towers","16 Nov 2026, : 'Yes, run a CPU sim'","Yes, run a CPU sim","claim 14; CONCEPT §26; Use 8","W"),
"HOLD": ("A4/A9 picks: fibre-ice cold store; quantum rack cold and space-facing, concept only","17 Nov 2026, ","A9: add as a concept only","CONCEPT §31 items 47 and 49","P"),
"AN": ("Angles up, down, changed in places","16 Nov 2026, ","","CONCEPT §9, §17","W"),
}

# Flag codes
FLAGS = {
"Q":"Classical, not quantum. Control, timing, memory or cooling support only. It is not a qubit, not error correction, not a quantum memory, sensor or key link.",
"K1":"Crowded known art (see Prior-art sanity).",
"K2":"Looks like existing qubit-converter art (two paths, unequal delay, a switch, a clock). Counsel should check.",
"X":"Export-sensitive. Keep generic and hold for counsel.",
"I":"Draft-only basis (D). Counsel decides inventorship.",
"N":"Not measured. No sim or test was run in this pass.",
"O":"Obvious-join risk: joining known things may not be enough alone.",
"TS":"Keep settings, cutoffs and recipes as trade secrets.",
}

# Combos: id, pieces, plain text, type (T already in drafts / J new join of the pieces, pending the pick), strength (DIRECT/ASSIST/WEAK), flags, limit, include in CONCEPT 32
C = {}
def add(pid, cid, pieces, text, typ, strength, flags, limit, inc32=False, title=None):
    C.setdefault(pid, []).append(dict(id=cid, pieces=pieces, text=text, typ=typ, strength=strength, flags=flags, limit=limit, inc32=inc32, title=title or text.split(".")[0]))

# ---------------- P1 core / fetch-decode-run
add("P1","1.1",["PK","TW","PR","HG"],"Instructions come from the towers over the optical memory links into the processor. The links replace wires between memory and processor.","T","DIRECT",["K1"],"This is the feed path only. The part that reads, decodes and runs instructions is not the yet.",True,"Instruction feed over the optical memory link")
add("P1","1.2",["PK","CPU"],"The core itself is an open or licensed core inside the package. The package works with it today. the core is the stated wish, with no design words yet.","T","DIRECT",[],"Use 8 and claim 14 keep core logic unchanged. The words show intent only.",True,"Open or licensed core inside the package")
add("P1","1.3",["TP","HG","LG"],"The more common bit value takes the short path and arrives first. A value that has not changed sends no light. Both can sit on the instruction and data feed.","J","ASSIST",["N","O"],"Gain depends on how skewed real instruction bits are. Saved runs used random or bursty data. Random data saved about 0-1.6 percent (CONCEPT §23.15).",False)
add("P1","1.4",["HG","LG","AS"],"The activity signal tells the controller what changed on the feed link, so cooling and job placement can follow it.","T","ASSIST",["N"],"It steers power and heat for the package. It does not decode anything.",True,"Activity signal steers package power and heat")
add("P1","1.5",["W1","AS"],"The one-window-early gate opens before a predicted change. The prediction today is the latch-activity prediction for control. Nothing of the says what to predict in an instruction stream.","J","WEAK",["N"],"A slot for prediction exists. What fills it is a problem for the owner (see problems).",False)
add("P1","1.6",["TW","SZ","HC"],"One lane to 16,384 bits. A core at any size can have a feed link at a matching size.","T","ASSIST",["N"],"Width sets feed bandwidth only.",True,"Feed link width matched to core size")
add("P1","1.7",["FN","PU","FG","DP","CC"],"No-fan package cooling, a pump on heat plus power, flood-gate valves, and dropping the biggest power cost serve whatever core sits inside.","T","ASSIST",["N"],"Cooling and power only. The core is untouched.",True,"No-fan cooling and power for the core package")
add("P1","1.8",["RR","SZ"],"A tower that lost a column keeps working by rerouting, and can be sold as a lower tier. The package keeps running around a fault.","T","WEAK",["I","N"],"Memory reliability, not core logic.",False)

# ---------------- P2 math unit
add("P2","2.1",["HG"],"The controller already compares a new bit with the held bit and updates only if they differ. That is a same-or-different test on one bit.","T","WEAK",["O","K1"],"It is not add, subtract, or greater-or-less. Equality tests are ordinary. Do not call this an ALU.",False)
add("P2","2.2",["PK","TW","PR"],"A normal electronic math unit inside the core gets its numbers over the optical feed link.","T","ASSIST",["K1"],"Transport only.",True,"Operands travel over the optical feed link")
add("P2","2.3",["TP","FS","BN","W1"],"A 0 and a 1 reach the end at different times. The timing tools can move those times. Whether that can do math is not in the words.","J","WEAK",["N","K1"],"No arithmetic is described. See problem 2.",False)
add("P2","2.4",["FN","PU","CC","SH","HC"],"Cooling and power pieces serve the hot spot of any math unit.","T","ASSIST",["N"],"Support only. Hollow core and shapes are tower items, not die items.",False)

# ---------------- P3 cache levels / registers
add("P3","3.1",["HG","LP","TW"],"The top or receiving-end latch holds a value until it changes. That is the fast buffer, the nearest level.","T","DIRECT",["K1","O"],"Optical latches and optical caches are published. The edge is hold-until-change that keeps the light dark.",True,"Latch as the nearest, fastest level")
add("P3","3.2",["TW","PK"],"The memory tower is the bulk level under the latch.","T","DIRECT",["K1"],"Capacity levels only.",True,"Tower as the bulk level")
add("P3","3.3",["LP","TW","SZ"],"Three placements already named: standalone stack, stack on the processor, stack beside the processor. They give near, middle and far levels by distance.","J","DIRECT",["K1","N"],"Placements are in CONCEPT §22. Calling them levels is a join, not yet in the drafts.",True,"Levels by placement: on, beside, standalone")
add("P3","3.4",["SZ","TW","MT"],"Small stacks near the core (1, 2 or 4 towers), larger ones farther out (up to 48).","J","ASSIST",["N"],"Sizes exist. Which size sits at which level is not set.",False)
add("P3","3.5",["TP","FS"],"The common value arrives sooner on the short path. That is a faster read for that value, not a level.","T","WEAK",["N"],"Hit time for one value. Not a cache policy.",False)
add("P3","3.6",["HG","AS"],"The activity signal shows which latch changed. It looks like a change marker in a cache. This is an analogy only.","J","WEAK",["N","O"],"No line size, replacement or coherence rule exists in the words.",False)
add("P3","3.7",["WD"],"Colour per layer could pick a layer. Published optical-cache work already uses colour (wavelength) addressing. Avoid.","T","WEAK",["K1","I"],"Known art. Not recommended as a cache claim.",False)
add("P3","3.8",["RR"],"A failed column is routed around, so a level keeps working.","T","WEAK",["I","N"],"Reliability only.",False)

# ---------------- P4 core clock
add("P4","4.1",["HG","PF"],"The latch lines up bits that arrive over unequal paths to one common timing reference.","T","DIRECT",["K1"],"The latch needs a reference. The source of that reference is not in the words.",True,"Latch aligns unequal paths to a common reference")
add("P4","4.2",["W1","LG"],"The gate opens one window before a predicted change. Light fires on that timing window and not otherwise.","T","DIRECT",["N"],"This times the links. It is not a core clock.",True,"Early gate times the light")
add("P4","4.3",["SC","W1"],"Shutters and the cycling element open and close at set speeds, lengths and sizes. They time the gate.","T","DIRECT",["N"],"Mechanical, MEMS or electro-optic. Speed limits are physics, not yet measured here.",True,"Shutter or cycler sets gate timing")
add("P4","4.4",["TP","FS","BN"],"Short path, faster firing and bounces tune arrival times.","T","DIRECT",["N"],"Timing of the memory path only.",True,"Short path, faster firing and bounces tune arrival time")
add("P4","4.5",["LG","PF","HG"],"The pulse train that times the memory links is the one reference the latches align to.","J","ASSIST",["K1","N"],"Optical clock distribution is old and well published, including a 2023 femtosecond demonstration. Not recommended as a claim.",False)
add("P4","4.6",["LG","HG","AS"],"No change means no light, and no idle tick on the link.","J","ASSIST",["K1","O"],"Event-driven links are known art. It saves power only when data holds still.",False)
add("P4","4.7",["TW","SZ"],"Higher shaft rates tighten the timing budget. the write-up says so.","T","WEAK",["N"],"A limit, not a design.",False)
add("P4","4.8",["CT"],"Cold changes how latches and modulators behave. Timing must be re-checked cold.","T","WEAK",["I","N"],"A caution already written in §11.4.",False)

# ---------------- P5 fan space
add("P5","5.1",["FN","RS","PU","HC"],"A pump or hollow-core micro-assist in the freed volume.","T","DIRECT",[],"Claim 197 already lists it.",True,"Pump or micro-assist in the freed fan volume")
add("P5","5.2",["FN","RS","HR"],"A heat-to-energy recovery path in the freed volume.","T","DIRECT",["N"],"Claim 197 lists it. Yield not measured.",True,"Heat-to-energy path in the freed volume")
add("P5","5.3",["FN","RS"],"Charge or power the top piece of the tower from the freed volume.","T","DIRECT",[],"Claim 197 lists it.",True,"Power or charge the top piece")
add("P5","5.4",["FN","TW"],"One more tower or optical lane in the freed volume.","T","DIRECT",[],"Claim 197 lists it.",True,"Extra tower or lane in the freed volume")
add("P5","5.5",["FN","SC","FG"],"A shutter, cycler or flood gate in the freed volume.","T","DIRECT",[],"Claim 197 lists it.",True,"Shutter, cycler or flood gate in the freed volume")
add("P5","5.6",["FN","ST","RS"],"A battery or storage device in the freed volume, as a hold-up store.","J","DIRECT",["N"],"The words say battery or storage device. Placing it in the fan volume is a join.",True,"Battery or storage device in the freed volume")
add("P5","5.7",["FN","ST","HR"],"A heat store and a loop where one side feeds heat and one feeds power.","J","DIRECT",["N"],"The loop words are from  and . Size and gain not measured.",True,"Heat store and heat-and-power loop in the freed volume")
add("P5","5.8",["FN","MG","MA"],"Magnetic shielding material where a magnet-using pump or bearing sits near latches or detectors.","J","ASSIST",["N","TS"],"Which shield and how thick are test items. Recipes stay secret.",True,"Magnetic shielding in the freed volume")
add("P5","5.9",["FN","MG","PU"],"A coil next to a pump to harvest power from moving or changing fields.","J","WEAK",["N"],"Power gain likely small. Not measured.",False)
add("P5","5.10",["FN","MA","SH"],"Closed-cell insulation blocks, outboard only, in the freed volume.","T","ASSIST",["I","N"],"From PPA-3 and §31 item 3. Never inboard where coolant and light run.",True,"Outboard insulation blocks in the freed volume")
add("P5","5.11",["FN","RD","CL"],"A finned condenser or radiator extension in the freed volume.","J","ASSIST",["N"],"Passive loops only work while the room is colder than the tower.",False)
add("P5","5.12",["FN","MA"],"A foil or space-blanket cover that holds heat where it helps, from the  words.","J","WEAK",["N"],"Helps only if heat is wanted there.",False)

# ---------------- P6 qubit
add("P6","6.1",["QR","PK","PU","FG","FN"],"A control, memory, timing and cooling rack around someone else's qubits, with no fan.","T","ASSIST",["Q","K1","X"],"No qubit is described. Optical-fibre control of qubits is published art.",True,"Rack around someone else's qubits")
add("P6","6.2",["CT","RH"],"Latches that run cold or tolerate radiation sit next to a cold system.","T","ASSIST",["Q","I","X","N"],"Support electronics only.",False)
add("P6","6.3",["MG","QR"],"The shielding options protect a magnet-sensitive rack neighbour from the magnets.","J","WEAK",["Q","N","TS"],"Which qubits care, and how much, is not in the words.",False)
add("P6","6.4",["MG","PU","QR"],"A magnetic-bearing or no-moving-part magnetic pump (claim 88) in the warm loop avoids pump vibration.","J","WEAK",["Q","N"],"Vibration need is not in the words. Claim 88 names the pump only.",False)
add("P6","6.5",["TP","PR"],"One split, a 0 path and a 1 path. This looks like the two-path way some photon qubits are encoded. The split routes by the bit value. It is not a superposition. It is not a qubit.","J","NONE",["Q","K2"],"A qubit would need single photons and phase-stable paths. None of that is the. Do not claim.",False)

# ---------------- P7 error correction
add("P7","7.1",["QR","HG","W1","TP"],"The classical side holds data and times a gate for someone else's decoder.","J","WEAK",["Q","K1","N"],"Fast decoders already run in under a microsecond on FPGAs. Nothing here corrects a qubit.",False)
add("P7","7.2",["LG","AS"],"Change-only light and an activity signal move sparse events.","J","WEAK",["Q","K1","O"],"Event-driven sparse decoding is published. Not the words about error correction.",False)
add("P7","7.3",["RR","RH"],"Reroute around a failed column and radiation-hard latches cut classical bit faults.","T","WEAK",["Q","I","X"],"Classical fault tolerance. It is not quantum error correction.",False)
add("P7","7.4",["TM","AS"],"A path monitor and the activity signal flag a disturbed classical link.","T","WEAK",["Q","I","X"],"Classical link alarm only.",False)

# ---------------- P8 cold fridge
add("P8","8.1",["CT","QR"],"The path and latches run cold next to a cryogenic computer, with the honest limits already written.","T","DIRECT",["Q","I","X","N"],"The cold stage is someone else's.",True,"Path and latches run cold next to a cryogenic system")
add("P8","8.2",["PU","FG","HC","CC","FN"],"Pumps, flood gates and hollow core cool the warm electronics around the cold system.","T","DIRECT",["Q","N"],"Warm side only.",True,"Pumps and flood gates cool the warm side")
add("P8","8.3",["HOLD","RD","CL"],"Put the rack in a cold, space-facing setting so the radiator faces deep space. Concept only (the A9 pick).","T","ASSIST",["Q","X","N"],"A radiator alone reaches tens of kelvin at best. JWST's passive radiators sit near 35-40 K. Millikelvin still needs a fridge stage.",True,"Cold, space-facing site, concept only")
add("P8","8.4",["HOLD","MA"],"A site-level fibre-ice cold store as a heat sink for the warm-side loop, in cold regions (the A4 pick).","T","ASSIST",["Q","N"],"Near freezing, not cryogenic.",True,"Site-level cold store for the warm-side loop")
add("P8","8.5",["HR","ST","PU"],"Reuse heat taken off the warm stages as energy.","J","WEAK",["Q","N"],"Size and use not measured.",False)
add("P8","8.6",["FI","LS","CT"],"Light fed by fibre to the cold stage keeps wired heat out. That is how published qubit control links work.","J","WEAK",["Q","K1","X"],"Known art. The fibre claim 77 is about the base of a package.",False)
add("P8","8.7",["CL","MA","RD"],"Vacuum enclosure, insulation and foil covers around a cold stage.","J","WEAK",["Q","K1","O"],"Layered insulation in a vacuum is standard cryostat practice.",False)

# ---------------- P9 quantum beyond qubits
add("P9","9a.1",["QR","TP","HG","W1","SC","AS"],"Control and readout rack: the classical paths, hold-until-change, early gate, shutters and activity signal as control and data paths.","T","DIRECT",["Q","K1","X"],"Use only. Optical fibre control and readout of qubits is published. The edge must come from HoldGate, TwinPath or gating.",True,"Control and readout data paths for a quantum rack")
add("P9","9a.2",["FI","CT","TM"],"Fibre to a cold stage with a latch and a path monitor on the classical side.","J","ASSIST",["Q","K1","I","X"],"Fibre links to cryostats are known art.",False)
add("P9","9b.1",["HG","PF","W1"],"Quantum timing: the common timing reference is a slot that could take any reference. The latch aligns to it.","J","ASSIST",["Q","K1","N"],"the owner has not said where the reference comes from. A clock source is not the.",False)
add("P9","9b.2",["LG","CT"],"Pulsed light and cold operation keep timing marks steady in a cold rack.","J","WEAK",["Q","N","K1"],"Not measured.",False)
add("P9","9c.1",["HG","CT"],"Quantum memory: the HoldGate holds a classical bit by photocurrent. It is not a stored quantum state. Do not call it quantum memory.","T","NONE",["Q"],"No quantum memory exists in the words.",False)
add("P9","9d.1",["LG","W1","LS"],"Photon sources: gated or pulsed sources, tray lasers with rack backup, gas laser or pure light named in the words. These are classical sources fired in windows.","T","ASSIST",["Q","K1"],"Single-photon and entangled-pair sources are not the.",True,"Gated or pulsed classical light sources")
add("P9","9d.2",["HG","CT"],"Photon detectors: the detector plus latch can sit in a classical readout path. Cold lowers some detector noise per §11.4.","J","ASSIST",["Q","I","X","N"],"Single-photon detectors are not the.",False)
add("P9","9d.3",["WD","TW"],"Colour per channel gives more streams on one path.","T","WEAK",["K1","I"],"Per-layer colour taps exist in earlier art (Samsung).",False)
add("P9","9e.1",["HG","LG","AS"],"Quantum sensing: a change-only readout and data path for a sensor.","J","WEAK",["Q","K1","O"],"Fire-on-change sensors are known art (event sensors, flagged HIGH in the improve list). The sensor is not the.",False)
add("P9","9e.2",["RH","TM","RD","HOLD"],"A sensor rack in space: radiation-hard latches, a path monitor and a radiator facing deep space.","T","WEAK",["Q","I","X","N"],"Place of use only. Concept only for the cold space setting.",False)
add("P9","9f.1",["TM","FI","WD"],"Secure links: a path monitor flags a disturbed optical path on the classical link.","T","WEAK",["Q","K1","I","X"],"It is not a quantum key link and not unbreakable. Quantum key and quantum seal art is large.",False)
add("P9","9f.2",["TM","TW","SZ"],"The monitor can sit on links from one lane up to orbital blocks.","J","WEAK",["Q","K1","X","N"],"Scale only.",False)

VERDICT = {
"P1":("PARTLY","Feed path, power and cooling around a core are covered. Fetch, decode and run logic is still a gap."),
"P2":("STILL GAP","Only a same-or-different bit test exists. No add, subtract or magnitude compare."),
"P3":("PARTLY","Three levels can be built from the pieces by placement. Cache rules and registers are still a gap."),
"P4":("PARTLY","Timing for the memory links is covered. A core clock is still a gap."),
"P5":("COVERED","Every use named is covered, and seven more come from the words."),
"P6":("STILL GAP","No qubit in the words. Only a support rack around someone else's."),
"P7":("STILL GAP","No error-correction idea in the words. Only classical fault tolerance."),
"P8":("PARTLY","Warm side and cold-running electronics are covered. The cold stage is still a gap."),
"P9":("PARTLY","Control and readout rack is covered as a use. Sensing, secure links, quantum memory and quantum sources are still a gap."),
}
TITLES = {
"P1":"P1 Core: fetch, decode, run","P2":"P2 Math unit (ALU)","P3":"P3 Cache levels and registers","P4":"P4 Core clock",
"P5":"P5 Fan space: further use","P6":"P6 Qubit","P7":"P7 Quantum error correction","P8":"P8 Cold fridge (cryostat)",
"P9":"P9 Quantum tech beyond qubits (9a control and readout, 9b timing, 9c memory, 9d photon sources and detectors, 9e sensing, 9f secure links)"}
