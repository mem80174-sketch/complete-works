# -*- coding: utf-8 -*-
"""PHASE A content for the third pass (the  18 Nov words): lock-and-key principles, clock and watch principles, their mapping to the components,
the overlapping rotating keys sweep definition, rotor physics constants (A = assumption or published range), and existing art.
No sims here. Everything is an option for the owner; optional-found mappings stay CHOICES until selection open."""
W146=" 18 Nov ' ... overlap while rotating ...  ... try all patterns shapes sizes'"
W1152="17 Nov  ''"
W247="17 Nov  freed fan space (claim 197 uses)"
WGATE="17 Nov  ''"
WPUMP="17 Nov  ''"
WSPIN="17 Nov 1:25- magnet uses ('spinning parts', K23)"
# ---------------------------------------------------------------- LOCK AND KEY principles
# (id, name, how it works, physical idea, scale it works at, existing art / maturity, maps to the parts (component ids), role, words tag)
LOCKS=[
("L01","Pin tumbler (Yale)","Spring-loaded pin pairs block the plug until the key lifts every pair to the shear line","many independent elements must ALL be at the right height at once (an AND of alignments)","0.5 to 5 mm pins, 5 to 6 pins","everyday art","K07 K20 K06","code-keyed gate: opens only when every condition is met","W146"),
("L02","Wafer tumbler","Flat spring wafers in a slot; the key lifts each to flush with the plug","thin plates that align to open a through-channel","0.3 to 2 mm plates","everyday art","K20 K11 K08","stacked thin gates (like layers of the tower) that line up to open a channel","W146"),
("L03","Lever lock","Levers lifted to fixed height so a gate slot lines up with the bolt","multi-level positions, each lever a step height","10 to 40 mm levers","everyday art","K07 K20","stepped gate levels (cycler step positions)","W146"),
("L04","Disc-detainer (Abloy-style)","Rotating notched discs; the key turns each disc until all notches line up with a sidebar","rotating discs whose notches align to open a channel: the closest lock to the overlapping rotating keys","10 to 30 mm discs, 6 to 11 discs","industrial art","K07 K03 K06 K20","rotating aperture stack: gate for light, fluid or powder","W146 W1152"),
("L05","Combination dial","Rotating wheels with notches; the dial turns each wheel to a code so a fence drops into aligned notches","code in angle positions; a channel opens only at one setting of all wheels","20 to 60 mm wheels, 3 to 4 wheels","everyday art","K07 K03 K08","combinational route: which path opens depends on angle settings (setup, not per-bit)","W146"),
("L06","Warded lock and baffles","Fixed obstacles only the right key profile can pass","shape-matched obstruction","mm scale","everyday art","K21 K24","shaped baffle in a coolant or acoustic path","W146"),
("L07","Rotary cylinder plug and rotary valve","The turning plug retracts the bolt; a ball or plug valve opens a bore by a quarter turn","a rotating element opening a through-bore","5 to 100 mm","everyday art (rotary valves)","K20 K21 K19","loop switch valve between coolant loops","W146 WGATE"),
("L08","Keyed alignment, indexing and detent (Geneva, Maltese cross, indexing plate)","A detent or pin drives a wheel in exact steps and holds it there","repeatable stop positions and intermittent motion","1 to 100 mm","industrial art","K07 K15","cycler or lens-wheel stops at preset openings or strengths (the eye-machine words)","W1152"),
("L09","Master key and key-in-key (hierarchy)","One key set opens many locks at different levels","nested authority levels","-","everyday art","K32","tamper and access levels on special variants (K32 'tamper')","W146"),
("L10","Magnetic and electronic keyed locks","Magnet pattern or code lifts hidden elements","contactless keyed alignment","mm to cm","industrial art","K23 K32","contactless coupling and keyed drive","W146 WSPIN"),
]
# ---------------------------------------------------------------- CLOCK AND WATCH principles
CLOCKS=[
("C01","Verge and foliot (earliest escapement)","A crown wheel is released one tooth at a time by a swinging bar","drive power released in equal steps by a swinging regulator","cm","historic","K16","first idea of 'beat': release energy in fixed quanta","W146"),
("C02","Anchor escapement and grandfather pendulum","A weight drives a gear train; the anchor lets one tooth pass per swing of a long pendulum (seconds pendulum is 0.994 m on Earth)","the swinging pendulum sets the beat; its period depends on length and gravity: T = 2 pi sqrt(L/g)","0.5 to 2 m","everyday art","K16 K19 K07","slow reference and regulator for pumps and cyclers on the ground; useless in zero gravity and weak on the Moon (needs 0.16 m for 1 s)","W146"),
("C03","Swiss lever escapement with balance wheel and hairspring","A lever pallet fork releases the escape wheel once per half swing of a spring-driven balance wheel (typical 4 Hz, 28,800 beats per hour)","a spring-mass oscillator f = (1/2 pi) sqrt(kappa/I); independent of gravity; small and shock-resistant","5 to 40 mm balance","everyday art; silicon hairsprings sold","K16 K07 K19","position-independent regulator for timing, shutters, cyclers; works in space and on the Moon","W146"),
("C04","Gear train (going train, 'clock work')","Gears of fixed ratio turn one fast shaft into slow ones (second, minute, hour hands)","exact integer speed ratios: a mechanical frequency divider","cm","everyday art","K16 K07 K19","divides one reference into slow schedules for pumps, shutters, cyclers; cannot multiply up to GHz","W146"),
("C05","Regulator and precision clock (Riefler, free pendulum)","The pendulum swings almost free, driven by tiny impulses; temperature-compensated rod (Invar, mercury, gridiron)","high Q regulator with temperature compensation","1 m","museum art","K16 K14","temperature compensation idea for any reference that sits in a hot package","W146"),
("C06","Remontoire, fusee and constant-force drive","A small spring is rewound at intervals so the escapement sees constant torque","energy buffer smooths a varying supply","cm","everyday art","K19 K22 K26","constant-drive buffer for a pump or cycler fed by excess heat or power (the 'excess power or heat to power coolant')","W146 WPUMP"),
("C07","Complications: calendar (cams), chronograph, repeater, differential gear","Cams program dates; a differential adds or subtracts two rotations","a programmed schedule from cam shapes; mechanical adder from a differential","cm","everyday art","K16 K07","cam-programmed cycling schedules; the mechanical adder is concept only, not competitive with electronics (core problem P2 stays open)","W146"),
("C08","Tourbillon and carrousel (rotating carriage)","The whole escapement sits in a cage rotating about once a minute to average gravity-position error","rotation averages out a direction-dependent error; multi-axis versions exist","10 to 15 mm cage","luxury art","K23 K07","the 'triangle that spins': a spinning carrier holding the rotating set","W146"),
("C09","Planetary and epicyclic gear train","Planet gears orbit a sun gear inside a ring gear on a carrier","orbiting and spinning at once; ratio set by tooth counts","mm to m","industrial art","K19 K07","orbiting-and-spinning arrangement of three or more rotors on a carrier (the 3 in a triangle that spins)","W146"),
("C10","Jewel bearings and shock protection (Incabloc)","Ruby pivots in a spring-mounted setting","low-friction pivots that survive drops","mm","everyday art","K24 K07","bearing and shock setting for tiny rotors","W146"),
("C11","Winding, automatic rotor (self-winding)","A swinging weight winds the spring from motion","harvest power from motion","cm","everyday art","K19 K26","coil or rotor harvesting from motion beside a pump (the join: coil next to a pump)","W146"),
("C12","Quartz and MEMS resonator (modern watch and chip clock)","A vibrating crystal or MEMS beam sets the beat (32,768 Hz watch; MHz MEMS)","a high-Q resonator, locked by electronics","mm","everyday art","K16","the real source of a chip clock; the mechanical ideas above are for the slow side","W146"),
]
# ---------------------------------------------------------------- mapping to the components (optional-found mappings: CHOICES)
# (id, the component or problem, principle ids, mapping, honest limit)
MAPS=[
("KM01","Shutters and cycler (K07, 17 Nov  'eye doctor' machine)","L04 L05 L08 C03 C04","a disc-detainer stack of rotating apertures, stepped by an indexing wheel (Geneva or detent), driven by a balance-wheel regulator; sets opening shape and length per step","mechanical window rate is kHz to hundreds of kHz; per-bit gating (ns) is not possible (sim X2)"),
("KM02","Rotating lens wheel (K07; the eye-test machine, 17 Nov )","L08 C03 C09","a wheel of lens strengths or openings indexed to preset stops; spinning carrier option","setup and slow cycling only"),
("KM03","HoldGate latch (K01)","L01 L08","pawl-and-detent is the mechanical cousin of hold-until-change; the latch stays electronic or optical","mechanical latches are 6 to 9 orders too slow"),
("KM04","TwinPath short and long path (K02)","C04 C03","a gear-ratio picture: fast path and slow path with a fixed ratio; escapement tick and tock","picture only"),
("KM05","Laser gate and path selector (K06, K03)","L04 L05 C08","aperture discs aligned by rotation act as a time-slotted burst gate and slow route selector","duty falls with tight alignment; see sim X2"),
("KM06","Timing reference and the core-clock problem (P4)","C02 C03 C04 C05 C12","a mechanical or MEMS reference for slow schedules (Hz to MHz) with electronics multiplying to GHz; a regulator, not a core beat","a mechanical train cannot make GHz; the question 'does the core need a beat' stays the to answer"),
("KM07","Pumps (K19, the 'pump or flow gage or pocket traps')","L07 C06 C09","gear or planetary pumps: rotors that overlap carry pockets of coolant; constant-force drive from excess heat or power","known art (gear pumps); the new part is the use inside the package and the heat-driven drive"),
("KM08","Flood gates for gas, liquid, solid, powder (K20)","L01 L02 L06 L07","pin or wafer gate that opens only when conditions align; rotary valve for powders","known art (rotary valves)"),
("KM09","Heat exchange between loops and the freed fan volume (K27, K21,  17 Nov)","L07 C09","a rotating regenerator (heat wheel) or overlapping rotors passing heat pockets between a hot stream and a cold stream","known art (heat wheels); sim X1 sizes it"),
("KM10","Heat store (K22)","L07 C06","a rotating store carrying heat between a hot and a cold port","slow, needs seals"),
("KM11","Spinning parts and magnets (K23)","L10 C08 C09","magnetic gear coupling hands torque between overlapped rotors without contact","sim X4"),
("KM12","Sound and vibration helpers (K24)","C10","jewel-style pivots and shock settings for tiny rotors","sim X5"),
("KM13","Tamper and access levels (K32)","L09 L10","key hierarchy for special variants","concept only"),
("KM14","Radiator in space (K29, PPA-5)","L07 C09","rotary joint to keep a radiator edge-on to the sun (art: solar array drive)","existing art"),
]
MAPS+=[
("KM15","Step release for the cycler and lens wheel (K07; 17 Nov  'cycles different lenses')","C01 L03","a verge or lever-style release lets the wheel advance one stop per beat; stepped lever heights give the step levels of a gate stack","slow stepping only; Hz to kHz"),
("KM16","Programmed schedule (K07, K19, K27) as a cam stack","C07","a cam stack or differential adder sets a repeating schedule of gate openings, pump speeds or heat-exchange phases without electronics","slow schedule only; electronics still do the fast work"),
("KM17","Power for pumps from motion or excess heat (K19, K26; 'power coolant thru using a pump')","C11 C06","a self-winding style rotor or a heat-driven rotor charges a remontoire spring that drives the pump","known art; small power (mW to W)"),
]
QNOTE="Quantum honesty: HoldGate and TwinPath are classical devices. Adding rotating keys, locks or clocks around them does not make them quantum. Mechanical rotors only set up, route, exchange heat or cooling, and give slow timing references."
ART=[
("Gear pump, Roots pump, lobe pump","industrial art (cm to m); micro gear pumps exist (mm)"),
("Rotary heat wheel / regenerator (enthalpy wheel, Ljungstrom air preheater)","industrial art; effectiveness 0.7 to 0.85, 10 to 60 rpm"),
("Rotary joint, slip ring, fluid rotary union","industrial and space art"),
("Fibre-optic rotary joint","commercial art; 1 to 3 dB loss, up to kilo-rpm"),
("MEMS micromotor, MEMS gear, MEMS rotor on gas bearing","research and niche art; wear is the limit"),
("Optical chopper wheel, rotating polygon scanner, Nipkow disc","everyday art; kHz to hundreds of kHz line rates"),
("Magnetic gear and magnetic coupling","commercial art; torque density 50 to 150 kN m per m3"),
("Geneva drive, indexing table, rotary valve","industrial art"),
("Escapement-based timing, balance-wheel regulators, silicon hairsprings","watch art"),
("Tourbillon, planetary gear, epicyclic gearbox","watch and gearbox art"),
("Flywheel energy storage, momentum wheels","commercial and space art"),
]
# ---------------------------------------------------------------- the overlapping rotating keys: sweep definition
PATTERNS=["single","pair","line","triangle","square","pentagon","hex_ring","hex_plus_centre","grid2x2","nested_3_in_6","triangle_spinning_carrier","square_spinning_carrier","hex_spinning_carrier"]
# pattern -> (number of rotors, adjacency edges for overlap pairs (index pairs), ring radius factor, carrier (rotating frame)?)
import math
def ring(n,R=1.0): return [(R*math.cos(2*math.pi*i/n),R*math.sin(2*math.pi*i/n)) for i in range(n)]
def pattern_geom(name,d=1.0):
    """centres (units of d = nearest centre spacing) and the list of overlapping neighbour pairs"""
    if name=="single": c=[(0,0)]
    elif name=="pair": c=[(0,0),(d,0)]
    elif name=="line": c=[(i*d,0) for i in range(5)]
    elif name in("triangle","triangle_spinning_carrier"): R=d/math.sqrt(3); c=ring(3,R)
    elif name in("square","square_spinning_carrier"): R=d/math.sqrt(2); c=ring(4,R)
    elif name=="pentagon": R=d/(2*math.sin(math.pi/5)); c=ring(5,R)
    elif name in("hex_ring","hex_spinning_carrier"): R=d; c=ring(6,R)
    elif name=="hex_plus_centre": c=[(0,0)]+ring(6,d)
    elif name=="grid2x2": c=[(0,0),(d,0),(0,d),(d,d)]
    elif name=="nested_3_in_6": c=ring(3,d/math.sqrt(3))+ring(6,d/math.sqrt(3)+d)
    n=len(c); edges=[]
    for i in range(n):
        for j in range(i+1,n):
            if math.dist(c[i],c[j])<=d*1.0001: edges.append((i,j))
    if name=="nested_3_in_6":    # inner ring spacing d*0.866; connect inner to nearest outer too
        edges=[(i,j) for i in range(n) for j in range(i+1,n) if math.dist(c[i],c[j])<=d*1.0001]
    return c,edges
SHAPES=["disc (circle)","lobed disc (k lobes)","lens aperture disc","polygon (triangle, square, hex)","spiral cam","star or gear"]
LOBES=[1,2,3,4,6,8,12,24]
SIZES_M=[1e-4,3e-4,1e-3,3e-3,1e-2,3e-2,1e-1,3e-1,1.0]            # rotor diameter, micro to macro
RPM=[1,10,100,1e3,1e4,1e5]
MEDIA_X=["water","oil (PAO)","liquid metal","sodium acetate PCM (pocket)","air/gas (1 atm)","copper block pocket (solid)"]
MODES=["rotors rotate, frame fixed","carrier spins, rotors spin too (planetary)","carrier spins, rotors fixed to it (rotating frame only)","counter-rotating pairs","stationary rotors, moving medium"]
# ---------------------------------------------------------------- physics constants (A = assumption, P = published range)
PHYS=dict(
 sigma_y_Pa={"silicon (MEMS)":1.0e9,"steel":1.0e9,"aluminium":3.0e8,"titanium":8.0e8,"copper":2.5e8,"polysilicon (MEMS)":1.2e9},   # A: working fracture or yield
 rho_kg_m3={"silicon (MEMS)":2330,"steel":7800,"aluminium":2700,"titanium":4500,"copper":8960,"polysilicon (MEMS)":2330},
 alpha_ppm={"silicon (MEMS)":2.6,"steel":12,"aluminium":23,"titanium":8.6,"copper":17,"polysilicon (MEMS)":2.6,"invar":1.2},
 SF=3.0,
 life_rev={"ball bearing (L10)":1e9,"jewel pivot":1e9,"polysilicon MEMS rubbing":1e8,"MEMS DLC or SiC coated":1e10,"MoS2 vacuum lubricated":1e8,"gas or air bearing / magnetic bearing (no contact)":1e12,"flexure (no sliding)":1e13},    # A: rev to wear-out or L10
 torque_density_kNm_m3=(50,150),           # P magnetic gears
 rotor_Cd_gap_um=(0.5,50),                  # A clearance between rotors and housing
 heat_wheel_eff=(0.70,0.85),               # P
 optical_rotary_joint_dB=(1,3),            # P
 line_rate_Gbps=100.0,                     # D lane rate order from the drafts (A for the model)
 balance_f_Hz=4.0, hairspring_Q=(100,300),
 gravity={"Earth":9.81,"Moon":1.62,"Mars":3.71,"orbit":0.0},
)
CHOICES_KEYS=[
("KC1","Overlap exchanger: rotors that overlap in plan but sit at different heights (no meshing), passing heat, coolant or light at the overlap","KM09 KM05"),
("KC2","Rotating heat wheel in the freed fan volume (K27) to move heat between the hot and a cooler stream","KM09"),
("KC3","Planetary gear pump (three or more rotors on a carrier) as the coolant pump, driven by a heat engine or excess power with a remontoire-style buffer","KM07"),
("KC4","Disc-detainer aperture stack as the shutter and cycler gate, indexed by a detent wheel","KM01 KM02"),
("KC5","Balance-wheel or MEMS-resonator regulator as the slow reference for pumps, shutters and cyclers","KM06"),
("KC6","Cam-programmed cycling schedule (calendar-complication style) for pump and shutter timing","KM01"),
("KC7","Counter-rotating pairs so net angular momentum is zero (space and shock)","KM11"),
("KC8","Magnetic gear coupling between overlapped rotors (contactless energy pass)","KM11"),
("KC9","Contactless bearings (gas, magnetic or flexure) for any continuously rotating part","KM12"),
("KC10","Spinning-carrier (tourbillon-style) arrangement of the rotor set","KM02"),
("KC11","Overlap exchange tag for space: rotary joint for the radiator and a heat wheel between loops","KM14"),
("KC12","Key-hierarchy levels for tamper and access on special variants","KM13"),
]
