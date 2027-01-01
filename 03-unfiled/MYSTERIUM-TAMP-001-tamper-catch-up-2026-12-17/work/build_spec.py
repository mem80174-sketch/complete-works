
import docx, os, io, re, subprocess
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from fractions import Fraction as F
from decimal import Decimal
H='/workspace/legal/MYSTERIUM-TAMP-001-tamper-catch-up-2026-12-17'
def r(x):
    if isinstance(x,F):
        dd=x.denominator
        for p in (2,5):
            while dd%p==0: dd//=p
        if dd==1: return format((Decimal(x.numerator)/Decimal(x.denominator)).normalize(),'f')
        return repr(float(x))
    return repr(x)
Rk=[r(F('0.625')/F(k)) for k in ('0.27','0.7','1.0','5.0')]
dTk=[r(F(100)*F('0.625')/F(k)) for k in ('0.27','0.7','1.0','5.0')]
E=F(1,2)*F('0.1')*(F('3.3')**2-F('1.8')**2); ts=E/F('12.5e-6'); th=ts/3600
hold=F(225)/F('0.005'); days=hold/24; yrs=hold/F(8760)
er=F(8,32768)
m=F('2.72')+F('3.0'); mlb=m/F('453.59237')
win=r(F(25)/F(205))
TITLE='TAMPER-RESPONSIVE PROTECTION OF POTTED SECURE CORES IN COMPUTING, POWER, OPTICAL, CABLE, ENCLOSURE, VEHICLE, FLOATING, FACTORY AND BUILDING EQUIPMENT'
APPS='64/204,907; 64/204,951; 64/204,976; 64/204,991; 64/205,008; 64/205,021; 64/205,038; 64/205,050; 64/205,061; 64/205,065; 64/205,075; 64/205,084; 64/205,090; 64/205,094; 64/205,101; 64/205,358; 64/206,028; 64/206,175; 64/209,170; 64/209,179; 64/209,196; 64/209,206; 64/209,213; 64/209,221; 64/209,228; 64/209,236; 64/209,246; 64/209,401; 64/209,404; 64/209,407; 64/209,409; 64/209,410; 64/210,233; 64/210,235; 64/218,343; 64/218,617'
S=[]
H_=lambda t: S.append(('H',t)); P_=lambda t: S.append(('P',t))
H_('TAG KEY')
P_('[N] Every number in this specification carries, or sits in a sentence that carries, one of these tags: [PUBLISHED] a value taken from a published standard, datasheet or table; [MODELED] a result of models; [DERIVED] a value calculated from other stated values; [ASSUMED] an engineering assumption to be checked on a bench; [NOMINAL] a broad design range or a typical quantity given so that the disclosure supports variation. Values are reported as computed and are not rounded.')
H_('FIELD')
P_('[N] The disclosure relates to protecting equipment against copying and reverse engineering, and more particularly to a potted secure core watched by a tamper detector that erases a stored key, applied to each important unit of computing, power, optical, cable, enclosure, vehicle, floating, factory and building equipment.')
H_('BACKGROUND')
P_('[N] Equipment may be shipped to places where a patent gives no protection, and a copier may strip a unit and study its parts, its firmware and its stored data. A unit that keeps its working secrets in plain parts, open memory and unsealed firmware can be copied once it is opened.')
P_('[N] Equipment of many kinds has a small part that a copier wants most, such as a processor, a controller, a secure element, a key store or a firmware memory, and a much larger part that must stay open for cooling, service and repair. A protection that treats the whole unit the same way either leaves the sensitive part open or blocks cooling and service.')
H_('SUMMARY')
P_('[N] In one embodiment a protected unit 100 has a sensitive core 102 that is encapsulated in a potting compound 104 inside a frame 110, with a heat window 112 that keeps a bare heat face for cooling and a connector area 142 that stays open. A tamper trace 114, a serpentine conductive trace wound around the core on at least two layers with offset runs, lies in the potting compound or in the shell wall. A tamper detector, which is a secure element 116 with tamper-detect inputs 118 kept alive by a stored-energy source 124, watches the trace and further sensors 126, 128, 130, 132 and 134, and when the potting, the trace or a seal is broken it erases the stored key 120 from the key store 122, so that the unit does not boot, its data cannot be read and its pairing cannot be copied. Tamper protection is required on every important unit, not optional, and is applied to each kind of equipment described in earlier applications listed in the section RELATED APPLICATIONS.')
H_('BRIEF DESCRIPTION OF THE DRAWINGS')
P_('[N] FIG. 1 is a section of a protected unit 100 showing the shell 144, the shell-wall loop 146, the sensitive core 102, the potting compound 104 with the opaque filler 106 and the X-ray-attenuating filler 108, the frame 110, the heat window 112, the two-layer tamper trace 114, the connector area 142 and the tamper-evident seal 136.')
P_('[N] FIG. 2 is a block diagram of the tamper detector, showing the secure element 116, the tamper-detect inputs 118, the stored key 120 in the key store 122, the stored-energy source 124, the light sensor 126, the pressure sensor 128, the seal-break sensor 130, the temperature sensor 132, the voltage and clock monitor 134, the event log 138, the host controller 140 and the service port 148, together with the response steps S1 to S6.')
P_('[N] FIG. 3 is an exploded assembly view of the potted secure core in the protected unit 100, showing, from the bottom up along the assembly axis, the bottom part of the shell 144 with the service port 148, the board with the connector area 142 left open, the stored-energy source 124, the first layer of the tamper trace 114, the sensitive core 102 with the secure element 116, the key store 122 and the sensors, the second layer of the tamper trace 114 offset by half a pitch, the frame 110 with the heat window 112 and the potting compound 104 with the fillers 106 and 108, the top part of the shell 144 with the shell-wall loop 146, the tamper-evident seal 136 over the lid seam with the seal-break sensor 130, and the heat sink or cold plate on the heat window 112.')
P_('[N] FIG. 4 shows, in FIG. 4A, the two layers of the tamper trace 114 with the runs of the second layer offset by half a pitch from the runs of the first layer, and, below it, the assembly and service sequence A1 to A8 from preparing the shell 144 to owner re-keying at the service port 148.')
H_('DETAILED DESCRIPTION')
P_('[N] Protected unit and sensitive core. A protected unit 100 is any important unit of the equipment described below. Its sensitive core 102 is the part whose structure or stored data a copier would want: a processor or processor module, a controller board, a secure element, a key store, a firmware memory, a converter controller, an optical transceiver controller, or a sensor and control module. The rest of the unit is not potted, so that fans, filters, pumps, cells, valves, fins, ports and other service parts stay open and replaceable.')
P_('[N] Potting compound. The potting compound 104 is a two-part thermally conductive epoxy, silicone or polyurethane that is poured or dispensed around the sensitive core and cured. Published values for commercial compounds are: an epoxy of thermal conductivity 0.7 W/(m K), density 1.7 g/mL and service range -30 to 175 C; a silicone encapsulant of thermal conductivity 1.00 W/(m K) and density 1.65 g/cm3; a polyurethane of thermal conductivity 1.15 W/(m K), specific gravity 1.56 (resin) and operating range -65 to +135 C; and an unfilled silicone elastomer of thermal conductivity 0.27 W/(m K) and a range of -45 to 200 C [PUBLISHED, datasheets]. A silicone is chosen where flexibility is wanted, an epoxy where hardness and adhesion to metal are wanted, and a polyurethane where low stress on parts is wanted. For outdoor, marine, vehicle and orbital units the compound is chosen for the temperature range, moisture and vibration of that unit.')
P_('[N] Opaque and X-ray-attenuating fillers. The compound 104 is black or opaque, carrying an opaque filler 106 of pigment or carbon, so that a light or an optical inspection shows only a surface, and an X-ray-attenuating filler 108 of an element of high atomic number, such as barium (Z 56) or tungsten (Z 74), so that an X-ray image of the core shows little detail. The published mass attenuation coefficient is 2.196 cm2/g for barium and 4.438 cm2/g for tungsten at 0.1 MeV, and 13.79 cm2/g and 5.949 cm2/g at 0.05 MeV [PUBLISHED, national standards institute tables]. For a compound of 1.7 g/mL carrying tungsten powder at 0.30 by mass [ASSUMED], counting the tungsten only, the transmission through 1.0 mm is 0.6586117448440026 at 0.05 MeV and 0.7323120544126884 at 0.1 MeV, and through 3.0 mm is 0.28568564144633335 and 0.3927250006032528 [DERIVED]. For barium sulfate counting barium only, the transmission through 1.0 mm is 0.026165329852476132 at 0.05 MeV and 0.5597956213827431 at 0.1 MeV [DERIVED]. A conductive filler is coated or kept apart so that it does not short the tamper trace.')
P_('[N] Tamper trace. The tamper trace 114 is a serpentine conductive trace on a thin film, on the printed board or on the inner shell wall, wound around the sensitive core on at least two layers with the runs of one layer offset by half a pitch from the other, at a width of 0.15 mm and a pitch of 0.15 mm [ASSUMED]. The period of line plus space is then 0.3 mm [DERIVED], so a drill of 0.3 mm or more [ASSUMED] that crosses a layer always cuts or shorts at least one run [DERIVED], and milling, cutting or dissolving the compound breaks the trace. A shell-wall loop 146 in the wall of the shell 144 does the same for the case. In an active embodiment the secure element drives a changing pattern through the trace and compares what returns, so that bridging the trace with a wire is also detected.')
P_('[N] Tamper detector and key erase. The tamper detector is the secure element 116, or a security monitor beside it, with tamper-detect inputs 118 joined to the trace 114, the loop 146 and the sensors. The secure element holds the stored key 120 in a key store 122, which is a battery-backed register or a small memory that is erased by overwriting and by removal of power. Data and firmware of the unit are encrypted with the stored key, so that erasing the key makes them unreadable. When an input reports a break, a short, a bridge or a sensor event, the secure element overwrites the key store and removes its power. For a 256-bit key held as 8 words of 32 bits and overwritten at one word per cycle of a 32,768 Hz clock [ASSUMED], the overwrite takes '+r(er)+' s [DERIVED]. An off-the-shelf security manager device with tamper-detect inputs for meshes that rapidly erases selected memory banks is published [PUBLISHED, datasheet].')
P_('[N] Stored-energy source. A stored-energy source 124, which is a coin cell, a supercapacitor or both, keeps the tamper detector alive when outside power is off, so that a stripped unit that is unplugged is still guarded. For a coin cell of 225 mAh [NOMINAL] and a standby draw of 5 uA [ASSUMED], the hold time is '+r(hold)+' h, which is '+r(days)+' days or '+r(yrs)+' years [DERIVED]. For a supercapacitor of 0.1 F charged to 3.3 V and run down to 1.8 V [ASSUMED], the usable energy is '+r(E)+' J and at 12.5 uW (5 uA at 2.5 V [ASSUMED]) the hold time is '+r(ts)+' s, which is '+r(th)+' h [DERIVED]. The supercapacitor may be kept charged from the unit supply or from light in a module.')
P_('[N] Sensors. A light sensor 126 in the dark inside the opaque potted core reports light above a threshold, which means the core was opened. A pressure sensor 128 in a sealed cavity reports a pressure step above 1.0 kPa [ASSUMED] when the cavity is pierced. A seal-break sensor 130, which is a switch, a magnet and reed pair or a conductive loop across a seam, reports that a seam or a lid was opened. A temperature sensor 132 reports a temperature outside the rated range, such as freezing meant to slow memory loss, and a voltage and clock monitor 134 reports a supply or clock glitch. Any qualified event triggers the erase. Where a container wall must pass light by design, the light sensor is not used there and the loop and pressure sensors are used.')
P_('[N] Avoiding false erases. Shock, drop and vibration events within the rated range of the unit are debounced and do not trigger the erase; normal removal of a cartridge, a module or a cable does not break any loop; and the thresholds are set so that ordinary service of the open parts does not touch the core. A low stored-energy reading is reported to the owner before the source runs out, and the unit may be set either to erase or to lock when the source runs out.')
P_('[N] Heat path. A core that dissipates tens of watts cannot have potting compound in its main heat path: for a package face of 40 mm x 40 mm [ASSUMED], 1.0 mm of compound has a resistance of '+' K/W, '.join(Rk[:3])+' K/W and '+Rk[3]+' K/W at 0.27, 0.7, 1.0 and 5.0 W/(m K) [DERIVED], so 100.0 W [ASSUMED] would raise the core by '+' K, '.join(dTk[:3])+' K and '+dTk[3]+' K respectively [DERIVED]. The heat face of such a core therefore stays bare in a heat window 112 of the frame 110 and meets the heat sink, spreader, cold plate or vapor chamber directly, and the compound forms a frame, a perimeter fill and a fill on the board side. A metal slug through the window of aluminium of 205 W/(m K) [ASSUMED], 2.0 mm thick over 400 mm2 [ASSUMED], adds '+win+' K at 5.0 W [DERIVED, rise = P t / (k A)]. Low-power cores, such as controllers and key stores, may be fully potted.')
P_('[N] Confinement and service. The compound is confined to the sensitive core and the frame 110, and a connector area 142 stays open so that the potted core module can be exchanged as one unit. A tamper-evident seal 136, a label with a void pattern or a frangible layer, a serial number and in some embodiments a printed pattern checked by a camera, lies over each seam, lid screw or fastener that gives access to the core. The added mass of a small core is 2.72 g of potting plus 3.0 g of film and secure element [ASSUMED], '+r(m)+' g or '+r(mlb)+' lb [DERIVED].')
P_('[N] Response, logging and service. On an event the secure element erases the key, writes a latched entry with the time and the input to an event log 138, and reports to the host controller 140 if the host is powered. An erased unit does not boot or answer. The owner may return a unit to service only through a service port 148 by re-keying it with the owner\'s credentials after the core is replaced or re-sealed, so that a copier who opens a unit gains nothing and the owner keeps the use of the open parts.')
H_('APPLYING THE PROTECTION TO EACH KIND OF EQUIPMENT')
P_('[N] Required on every important unit. The potted secure core and the tamper detector that erases a stored key are fitted to each important unit of each kind of equipment below. In each case the sensitive core is the processor, controller, key store or firmware memory of that unit, and the open parts are left serviceable.')
fam=[
 ('Service and care vehicles with deployable work bays','the vehicle control unit, the work-bay controller and each tool controller'),
 ('Floating modules, buoyancy cells and hull structures of floating platforms','the module monitoring and control electronics, sealed against seawater by a marine-rated compound'),
 ('Co-located power islands and modular compute campuses with direct-current distribution','each compute module, each power converter controller, each battery management controller and each metering and export controller'),
 ('Orbital solar compute blocks and rechargeable energy blocks','each compute block and power controller, using a compound and stored-energy source rated for vacuum, radiation and thermal cycling'),
 ('Multi-fab industrial parks with modular fab shells and shared utility islands','the tool controllers, the utility island controllers and the shell control nodes'),
 ('Optical memory, hold-until-change and value-dependent path units, multi-lane path families, edge-length stores and front buffers','each optical controller, transceiver controller and path selector, with the light sensor omitted where light passes by design'),
 ('Intake cones, inner doors and indexing releases','the indexing and release controllers'),
 ('Function-placed material regions, sectioned units and functional rack frames','each sectioned compute or storage unit and each rack-frame controller'),
 ('Control layers coordinating the apparatus','each control node and its key store, each node holding its own key so that erasing one node does not erase the others'),
 ('Container and rack enclosures, wall-and-floor racks and housings with flood, empty and seal networks','each enclosed module, the port and valve controller and the rack management controller, with the loop in the container or housing wall'),
 ('Accelerator software platforms with a protected translation zone','the hardware key holder or accelerator card that holds the protected zone keys'),
 ('Marking and one-way containment systems','each marking and containment controller'),
 ('Chambered energy and signal cable paths','the connector-end controllers, energy doors and signal converters at each end of a cable'),
 ('Light-decoded hybrid processor cores and multi-lane signal converter bodies','the processor core and the converter controller, with a bare heat face in a heat window'),
 ('Equal-length branching superlinks with energy accounting','each branch controller and each accounting ledger store'),
 ('Modular self-building factory systems and their work units','each work unit controller and each section controller'),
 ('Pumped thin-fin liquid cooling blocks and cooling headers','the pump and header controllers'),
 ('Heating and water-side building retrofits','each retrofit controller and metering unit'),
 ('Rack, path, signal and compute chains; energy, building, vehicle, materials and field-platform chains; and prism-face spacers','each compute, control and conversion module of each chain'),
 ('Single-unit stacked processors, plug-in memory sticks and stacked memory towers','the stacked processor unit and each memory stick controller, with a bare heat face and potting at the frame and board side'),
 ('Gel-carried computing media, parts, assembly and firmware build details','each sealed module and each firmware memory, each module erasing its own key on loss of its link or on a break of its loop'),
]
for a,b in fam: P_('[N] '+a+'. The protected cores are '+b+'.')
H_('VERSIONS AND BUILD CHAIN')
P_('[N] Version that works today with normal existing equipment: a commercial two-part potting compound poured around a processor module or a controller region; a commercial secure element with tamper-detect pins wired to a printed serpentine trace; a coin cell; a commercial tamper-evident label over the seams; and a commercial board-level light sensor and seam switch. Intermediate version: an X-ray-attenuating filler and a woven mesh or layered foil in the compound, the active driven trace, the pressure, temperature and voltage and clock sensors, a supercapacitor kept charged by the unit, cryptographic erase of the unit data, and a heat window in a frame. Advanced version using inventions: each module of a stacked processor, crystal unit or gel-carried computing medium protected by its own potted core module with the traces and sensors above. Every lower version stays available, and each option is kept as a selectable mode.')
H_('ASSEMBLY STEPS')
P_('[N] The steps below follow the exploded assembly of FIG. 3 and the sequence A1 to A8 of FIG. 4, and they are written so that a person skilled in the art can assemble the protected unit 100. Each step is done for each protected core of the unit.')
P_('[N] Step 1 (A1), prepare the enclosure. Form or choose the shell 144 of the protected unit 100 with its seams, lid and fasteners. Lay the shell-wall loop 146 in or on the wall of the shell 144 so that it crosses each seam or lid joint that gives access to the core, and bring its two ends to the board position. Clean the board and the core area of dust, oil and flux residue so that the potting compound bonds.')
P_('[N] Step 2 (A2), place the core and frame. Mount the sensitive core 102, with the secure element 116 and the key store 122, on its board. Place the frame 110 around the core and fix it to the board, leaving the heat window 112 open above the heat face of the core and leaving the connector area 142 open. Fit the heat sink, spreader, cold plate or vapor chamber to the bare heat face through the heat window, or leave it to be fitted after curing for a low-power core that is fully potted.')
P_('[N] Step 3 (A3), apply the tamper trace. Lay the first layer of the tamper trace 114 under or beside the core, then lay the second layer over and around the core with its runs offset by half a pitch from the runs of the first layer, so that the two layers together surround the core. Join the two layers in series or to separate tamper-detect inputs. Keep any conductive filler away from the trace.')
P_('[N] Step 4 (A4), fit the sensors and the energy source. Fit the light sensor 126 inside the space that the frame 110 will close, the pressure sensor 128 in the cavity that will be sealed, the seal-break sensor 130 across the seam or lid that the tamper-evident seal 136 will cover, the temperature sensor 132 and the voltage and clock monitor 134 at the secure element 116. Fit the stored-energy source 124, a coin cell, a supercapacitor or both, beside the core. Load the stored key 120 into the key store 122, and encrypt the data and firmware of the unit with it.')
P_('[N] Step 5 (A5), make the interconnects. Wire the trace 114, the shell-wall loop 146 and the sensors 126, 128, 130, 132 and 134 to the tamper-detect inputs 118 of the secure element 116. Connect the stored-energy source 124 to the tamper detector, the event log 138 and the host controller 140 to the secure element, and the service port 148 to the secure element by a path that is reachable only with the owner credentials. Check continuity of the trace and the loop before potting.')
P_('[N] Step 6 (A6), pot the core. Mix the two-part potting compound 104 with the opaque filler 106 and the X-ray-attenuating filler 108, degas it if the compound requires it, and pour or dispense it into the frame 110 around the core, the trace and the sensors, keeping the heat window 112 and the connector area 142 free of compound. Cure the compound as its maker specifies.')
P_('[N] Step 7 (A7), seal and arm. Close the shell 144, fit the tamper-evident seals 136 over each seam, lid screw and fastener that gives access to the core, and arm the tamper detector so that it monitors the inputs.')
P_('[N] Step 8 (A8), test and commission. Confirm that drop and vibration within the rated range cause no erase. On a test unit, cut the trace, open a seam and admit light in turn, and confirm each time that the stored key 120 is erased, the unit does not boot and the event log 138 holds the event. Commission the unit. Later, if a unit has erased its key, the owner replaces or re-seals the core and re-keys the unit only through the service port 148 with the owner credentials.')
H_('BILL OF PARTS')
S.append(('T','BILL'))
P_('[N] Per protected core [NOMINAL], every part generic: two-part potting compound, about 1.6 mL for a small core; opaque pigment or carbon filler; barium sulfate or tungsten powder filler; molded or printed frame with heat window; serpentine trace film or printed trace, two layers; secure element or security monitor with tamper-detect inputs; coin cell, supercapacitor or both; light sensor; pressure sensor for sealed cavities; seam switch or reed pair; temperature sensor; tamper-evident labels; and a service port connector.')
H_('BEST MODE')
P_('[N] The best mode known to the inventor on the filing date for carrying out the protection is: a two-part epoxy of 0.7 W/(m K) [PUBLISHED] with a carbon opaque filler and a barium sulfate X-ray-attenuating filler (no conductive particles near the trace), confined to a molded frame around the core with a bare heat face in a heat window to the heat sink; a two-layer serpentine trace of 0.15 mm width and 0.15 mm pitch [ASSUMED] with half-pitch offset, actively driven with a changing pattern by the secure element; a shell-wall loop in the case; a light sensor and a seam switch; a battery-backed key store erased by overwrite and power removal; a coin cell of 225 mAh [NOMINAL] backed by a supercapacitor; debounced shock handling; an event log; and owner re-keying only through the service port after a core is replaced.')
H_('ALTERNATIVES')
P_('[N] The compound may be silicone or polyurethane; the fillers may be other opaque or high-atomic-number materials; the trace may be a woven wire mesh, a layered foil or a printed board layer; the detector may be a discrete security monitor or a microcontroller with a battery domain; the stored-energy source may be a thin-film cell or an energy-harvesting supply; the key store may be a one-time pad register or a physically unclonable function whose response is destroyed when the core is opened; and the sensors may be used singly or together. All options are kept as selectable modes.')
H_('RELATED APPLICATIONS')
P_('[N] This application adds tamper protection for equipment of the kinds described in the following United States provisional applications of the same inventor: '+APPS+'. Those applications are related and are not incorporated by reference; the protection and its application to each kind of equipment are described in full in this specification.')
H_('REFERENCE NUMERALS')
P_('[N] 100 protected unit; 102 sensitive core; 104 potting compound; 106 opaque filler; 108 X-ray-attenuating filler; 110 frame; 112 heat window; 114 tamper trace; 116 secure element; 118 tamper-detect inputs; 120 stored key; 122 key store; 124 stored-energy source; 126 light sensor; 128 pressure sensor; 130 seal-break sensor; 132 temperature sensor; 134 voltage and clock monitor; 136 tamper-evident seal; 138 event log; 140 host controller; 142 connector area; 144 shell; 146 shell-wall loop; 148 service port; S1 to S6 response steps (S1 monitor, S2 event, S3 qualify and debounce, S4 erase key, S5 latch log, S6 refuse boot until owner re-key).')

BILL=[
('100','Protected unit','Any important unit of the equipment that carries a potted secure core','Unit housing and its electronics, generic','1 per important unit'),
('102','Sensitive core','Part whose structure or stored data a copier would want','Processor, controller board, secure element, key store or firmware memory','1 or more per unit'),
('104','Potting compound','Encapsulates the sensitive core','Two-part epoxy, silicone or polyurethane, thermally conductive','About 1.6 mL for a small core [NOMINAL]'),
('106','Opaque filler','Makes the compound opaque to light and optical inspection','Pigment or carbon','Mixed into 104'),
('108','X-ray-attenuating filler','Reduces detail in an X-ray image of the core','Barium sulfate or tungsten powder, kept apart from the trace','Mixed into 104'),
('110','Frame','Confines the compound to the core','Molded or printed polymer or metal','1 per core'),
('112','Heat window','Keeps the heat face of the core bare for cooling','Opening in the frame, optionally with a metal slug','1 per core that needs cooling'),
('114','Tamper trace','Breaks, shorts or changes when the core is attacked','Serpentine conductive trace film, printed trace, mesh or foil, two layers','2 layers per core'),
('116','Secure element','Tamper detector; holds and erases the stored key','Secure element or security monitor with tamper-detect inputs','1 per core'),
('118','Tamper-detect inputs','Receive the trace, loop and sensor signals','Inputs of the secure element','As needed for the inputs'),
('120','Stored key','Key that encrypts the data and firmware of the unit','Cryptographic key','1 or more per core'),
('122','Key store','Holds the stored key','Battery-backed register or small memory','1 per core'),
('124','Stored-energy source','Keeps the detector alive when outside power is off','Coin cell, supercapacitor or both','1 per core'),
('126','Light sensor','Reports light when the opaque core is opened','Board-level light sensor','1 per core, omitted where light must pass'),
('128','Pressure sensor','Reports a pressure step when a sealed cavity is pierced','Pressure sensor','1 per sealed cavity'),
('130','Seal-break sensor','Reports that a seam or lid was opened','Switch, magnet and reed pair, or conductive loop','1 or more per seam'),
('132','Temperature sensor','Reports a temperature outside the rated range','Temperature sensor','1 per core'),
('134','Voltage and clock monitor','Reports a supply or clock glitch','Monitor circuit of the secure element','1 per core'),
('136','Tamper-evident seal','Shows that a seam or fastener was opened','Void-pattern label or frangible layer','1 per seam or fastener'),
('138','Event log','Latches the time and input of an erase event','Memory of the secure element or unit','1 per core'),
('140','Host controller','Receives the tamper report if powered','Controller of the unit','1 per unit'),
('142','Connector area','Lets the potted core module be exchanged as one unit','Board connector, left open','1 per core module'),
('144','Shell','Outer case of the protected unit','Polymer or metal case','1 per unit'),
('146','Shell-wall loop','Detects opening or cutting of the case','Conductive loop in the shell wall','1 per shell'),
('148','Service port','Owner re-keying after a core is replaced or re-sealed','Connector or contact set','1 per unit'),
]
def add_bill():
    t=d.add_table(rows=1,cols=5); t.style='Table Grid'
    for i,h in enumerate(['Ref.','Part','Function','Material / generic type','Quantity / placement']):
        c=t.rows[0].cells[i]; c.text=''; rr=c.paragraphs[0].add_run(h); rr.bold=True
    for row in BILL:
        cs=t.add_row().cells
        for i,v in enumerate(row): cs[i].text=v
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                p.paragraph_format.line_spacing=1.0; p.paragraph_format.space_after=Pt(1)
                for rr in p.runs: rr.font.size=Pt(8)
    for row in t.rows:
        for i,wd in enumerate([0.45,1.05,1.9,1.8,1.3]): row.cells[i].width=Inches(wd)

d=docx.Document()
sec=d.sections[0]; sec.left_margin=sec.right_margin=sec.top_margin=sec.bottom_margin=Inches(1)
st=d.styles['Normal']; st.font.name='Times New Roman'; st.font.size=Pt(12)
st.paragraph_format.line_spacing=1.5; st.paragraph_format.space_after=Pt(6)
def para(t,bold=False,center=False,size=None):
    p=d.add_paragraph(); rn=p.add_run(t); rn.bold=bold
    if size: rn.font.size=Pt(size)
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.JUSTIFY
    return p
para(TITLE,True,True,13); para('UNITED STATES PROVISIONAL PATENT APPLICATION',False,True); para('',False,True); para('Attorney Docket Number: MYSTERIUM-TAMP-001',False,True); para('Entity status: Micro Entity',False,True)
n=0
for k,t in S:
    if k=='T': add_bill()
    elif k=='H': para(t,True)
    else:
        n+=1; para(t.replace('[N]','[%04d]'%n,1))
hp=sec.header.paragraphs[0]; hp.text='Attorney Docket No. MYSTERIUM-TAMP-001    Provisional Application    '; hp.alignment=WD_ALIGN_PARAGRAPH.CENTER; hp.runs[0].font.size=Pt(9)
fp=sec.footer.paragraphs[0]; fp.text='MYSTERIUM-TAMP-001'; fp.alignment=WD_ALIGN_PARAGRAPH.CENTER; fp.runs[0].font.size=Pt(9)
out=H+'/MYSTERIUM-TAMP-001_Provisional_Specification.docx'; d.save(out); print('paras',n)

