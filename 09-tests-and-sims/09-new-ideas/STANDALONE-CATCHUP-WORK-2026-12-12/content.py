
import json, re, os
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rlcanvas
from xml.sax.saxutils import escape

W='/workspace/legal/09-new-ideas/STANDALONE-CATCHUP-WORK-2026-12-12'
O='/workspace/legal/09-new-ideas/STANDALONE-CATCHUP-PARTS-ASSEMBLY-FIRMWARE-2026-12-12'
D=json.load(open(W+'/parsed.json'))
import sys; sys.path.insert(0,W)
from polish import DROP_NUMS, trim_trunc, walk
from groups import GROUPS, classify
for _k,_v in D['pn8'].items():
    _v['entries']=[dict(x,title=trim_trunc(x['title'])) for x in _v['entries'] if x['num'] not in DROP_NUMS]
    _v['rows']=[r for r in _v['rows'] if r[0] not in DROP_NUMS]
OVR={'4812':'G3','5952':'G3','5959':'G3','5971':'G3','5987':'G3','5930':'G3','4841':'G5','4854':'G2','4863':'G1','5925':'G1','5958':'G2','5968':'G4','4828':'G7','4937':'G7','6006':'G7','6009':'G7','5985':'G7','4913':'G7','4935':'G3','5961':'G3','4859':'G2','5972':'G3','5960':'G2'}
SHORT={'G1':('fans, pumps, cold plates, tanks','moves or rejects heat or fluid'),'G2':('power supplies, batteries, PV, contactors','supplies, stores or switches power'),'G3':('motors, actuators, frames, latches','holds, moves or joins parts'),'G4':('lenses, prisms, emitters, sensors','guides light or senses state'),'G5':('processors, memory, racks, PLCs','computes, routes or controls'),'G6':('coating, bonding, casting tools','forms, joins or treats parts'),'G7':('civil, marine and piping plant','deploys units at a site')}

TITLE='MODULAR FIRMWARE, ELECTRONICS AND SAFETY ARCHITECTURE, STANDARDIZED BILLS OF MATERIALS, AND MECHANICAL AND ELECTRICAL ASSEMBLY METHODS FOR MODULAR HARDWARE SYSTEMS'
blocks=[]   # (kind, payload)
pn=[0]
def H(t,lvl=1): blocks.append(('h%d'%lvl,t))
def P(t): pn[0]+=1; blocks.append(('p',(pn[0],t,None)))
def PS(t,steps): pn[0]+=1; blocks.append(('p',(pn[0],t,steps)))
def T(head,rows,widths): blocks.append(('t',(head,rows,widths)))
def N(t): blocks.append(('n',t))   # unnumbered note line

# ---------------- FRONT
N('Attorney Docket Number: JX-PPA-065-CATCHUP')
N('Provisional application for patent. , California.')
N('Related applications: None (standalone). This application does not seek the benefit of, and does not incorporate by reference, any other application. Every part, numeral, table and step needed to understand this disclosure is set out in this document and its drawings (FIG. 1 to FIG. 5).')

H('FIELD')
P('This disclosure relates to modular hardware systems, and in particular to a standalone control and firmware module with a signed boot chain, calibration records, EMI control and grounding, a hardware-enforced safe state, power-up self-test and diagnostic logging, and keyed latched connectors; to standardized bills of materials; and to mechanical and electrical assembly and verification methods for families of modular hardware that range from thermal, fluidic and power modules to mechanical, optical, sensor and compute modules.')

H('STANDALONE NOTICE AND BUILD CHAIN')
P('Related applications: None (standalone). Family labels used in this document (for example "JX-PPA-039" or "PN-8A") are internal inventor identifiers used only to group parts lists and assembly steps. They are not citations, and no document they may refer to is incorporated by reference. Reference numerals in this application are self-contained: FIG. 1 to FIG. 5 use numerals 100 to 520; the figure families of Section 2 use numerals 1100 to 1634, which are described in text only; the families of Section 3 use the four- and five-digit numerals listed in their own tables.')
P('Each embodiment is described in a staged build chain. Tier 1 (today) uses off-the-shelf commercial equipment: commercial microcontroller or programmable logic controller boards, commercial sensors, relays, contactors, valves, enclosures, DIN-rail hardware and standard harness connectors. Tier 2 (intermediate upgrade) replaces loose commercial wiring with the standalone control and firmware module of Section 1 and keyed, latched, swappable hardware-class modules that can be retrofitted to existing equipment. Tier 3 (advanced) integrates the same control module, interface definition and firmware format into molded, printed or machined integrated blocks, which may be produced by automated build units when those units are built. The same signed firmware format, calibration record format, connector keying and mounting pattern persist through all three tiers (FIG. 4).')

H('SUMMARY')
P('A standalone control and firmware module boots only a cryptographically signed runtime image through a fixed, deterministic boot order from an immutable boot ROM, initializes peripherals, and then passes an admission gate before any actuator is enabled. Calibration made at assembly and at scheduled field intervals against a reference standard is stored as a signed record bound to the hardware identifier of the module. A single-point star ground, shielded differential sensor leads and a controlled bleed path to earth control electromagnetic interference. An independent hardware watchdog, out-of-range sensor trips and a failed admission check each open a series interlock loop that drives actuators, valves, relays and contactors to a passive safe state without relying on the processor. A power-up built-in self-test and an append-only diagnostic event log record every check. Keyed, mechanically latched, vibration-rated connectors with strain relief join the module to generic hardware classes.')
P('The disclosure further sets out complete bills of materials and step-by-step assembly sequences for twenty public hardware families and six figure families (Section 2), per-section bills of materials and assembly sequences for five modular families labeled PN-8A, PN-8BC, PN-8D, PN-8E1 and PN-8E2, and an expanded parts table and assembly sequence for a control-layer family labeled PPA-FS-F (Section 3).')

H('BRIEF DESCRIPTION OF THE DRAWINGS')
P('FIG. 1 is a block diagram of the standalone signed-boot firmware and safe-state control architecture (numerals 100 to 128).')
P('FIG. 2 is a schematic of single-point grounding, shielded sensor routing, keyed latched connectors and the hardware safe-state interlock (numerals 200 to 224).')
P('FIG. 3 is a flowchart of the master hardware assembly, calibration and power-up self-test (POST) sequence (numerals 300 to 320).')
P('FIG. 4 is a diagram of the modular hardware build-chain interface from Tier 1 off-the-shelf commercial equipment through Tier 2 modular serviceable equipment to a Tier 3 upgraded integrated block (numerals 400 to 420).')
P('FIG. 5 is a section view of a standardized sub-assembly mechanical and electrical mounting stackup (numerals 500 to 520).')

H('DETAILED DESCRIPTION')
H('SECTION 1 - STANDALONE MODULAR FIRMWARE, ELECTRONICS, CALIBRATION, EMI, SAFE-STATE, DIAGNOSTICS AND CONNECTOR ARCHITECTURE',2)
P('Referring to FIG. 1, the parts are: control and firmware module 100; immutable boot ROM serving as hardware root of trust 102; one-time-programmable key store holding the hash of the firmware signing public key and the module hardware identifier 104; first-stage bootloader 106; signed runtime firmware image 108; signature verification engine 110; peripheral initialization stage 112; admission gate 114; main processor 116; independent hardware watchdog timer 118; multichannel sensor input interface 120; signed calibration record store 122; hardware safe-state logic 124; actuator and output driver stage 126; append-only diagnostic event log 128.')
H('1.1 Signed firmware image and fixed deterministic boot order',3)
PS('On every power-up and every reset, the module 100 executes the same boot order, which cannot be reordered by software:',[
 'The boot ROM 102, which is mask-programmed or write-protected and therefore immutable in the field, starts first and reads the public-key hash and hardware identifier from the one-time-programmable key store 104.',
 'The boot ROM 102 loads the first-stage bootloader 106 and has the signature verification engine 110 check its signature against the key whose hash is held in the key store 104. A failed check halts the boot and leaves the safe-state logic 124 holding all outputs in the safe state.',
 'The bootloader 106 loads the signed runtime firmware image 108 and verifies its signature, version counter and image length. A version counter lower than the last accepted counter is rejected so that an older image cannot be rolled back onto the module.',
 'The runtime 108 runs the peripheral initialization stage 112, which brings up clocks, the sensor input interface 120, the watchdog 118, communication ports and the output driver stage 126 with every output held off.',
 'The runtime then runs the admission gate 114, which requires a passing power-up self-test (Section 1.5), a valid signed calibration record 122 whose bound hardware identifier matches the key store 104, and in-range readings on every required channel of the sensor input interface 120. Only when every admission condition passes does the admission gate 114 release the safe-state logic 124 so that the output driver stage 126 may be enabled.'])
P('Firmware updates are accepted only as complete signed images. The new image is written to an inactive slot, verified in place by the signature verification engine 110, and activated only at the next boot; the previous image stays in its slot so that a failed activation returns to the last image that passed. Every update attempt, accepted or rejected, is written to the diagnostic event log 128.')
H('1.2 Factory calibration and scheduled field recalibration',3)
P('At assembly, each sensor channel of the interface 120 is calibrated against a reference standard traceable to a recognized measurement authority. The calibration record holds the channel identifier, the reference standard identifier, the coefficients or table entries, the date, the operator or fixture identifier and the due date of the next recalibration. The record is signed and stored in the calibration record store 122 together with the hardware identifier read from the key store 104, so that a record copied onto a different module fails the admission gate 114. Field recalibration repeats the same procedure on the schedule stored in the record; a record past its due date is logged and, where the hardware class requires it, causes the admission gate 114 to hold the safe state until recalibration is completed.')
H('1.3 EMI control and grounding',3)
P('Referring to FIG. 2, the parts are: single-point star ground node 200; chassis or enclosure ground 202; earth bond conductor 204; controlled bleed path to earth through a bleed resistor 206; power return bus 208; signal ground reference 210; shielded twisted-pair differential sensor lead 212; cable shield terminated at one end only by a 360-degree clamp 214; sensor 216; differential receiver with input filter 218; keyed latched connector with strain-relief boot and vibration-rated mounting 220; series normally-closed safe-state interlock loop 222; safety contactor or relay that de-energizes to the safe state 224.')
P('The power return bus 208, the signal ground reference 210 and the chassis ground 202 meet only at the star ground node 200, which is joined to earth by the earth bond conductor 204, so that no ground loop is formed. Each sensor 216 is connected by a shielded twisted-pair differential lead 212 to a differential receiver 218 whose input filter limits bandwidth to the band the measurement needs. The shield of each lead is terminated at one end only, at the module, by the 360-degree clamp 214 bonded to the star ground node 200. Static charge on enclosures, ducts, rods or moving parts is drained through the controlled bleed path 206, whose resistance is chosen so that charge drains without a hazardous discharge current.')
H('1.4 Hardware-enforced fault and safe-state architecture',3)
P('The safe state of each output is the state that output takes with no power applied: valves close or open to their fail-safe side by spring return, relays and contactors open, motor drives coast or brake, and heaters de-energize. The series interlock loop 222 carries the coil current of the safety contactor 224 through normally-closed contacts of the hardware watchdog 118, of any emergency-stop and enclosure interlock switches, and of the hardware safe-state logic 124. The watchdog 118 runs from its own clock and must receive a heartbeat from the runtime 108 within its window; a missed heartbeat opens its contact. The safe-state logic 124 also opens the loop when a hardware comparator sees a sensor channel outside its permitted range, or when the admission gate 114 has not passed. Opening the loop at any point de-energizes the contactor 224 and drives every actuator, valve, relay and contactor to its passive safe state without any action by the processor 116. Restart requires a fresh pass of the admission gate 114.')
H('1.5 Power-up built-in self-test and append-only diagnostic logging',3)
P('The power-up self-test checks memory, the firmware image signature, the calibration record signature and binding, the reference voltages, open-circuit and short-circuit detection on each sensor channel, each output driver with its load held off, and the operation of the watchdog 118 by deliberately withholding one heartbeat and confirming that the interlock loop 222 opens. Each check result, each admission decision, each safe-state entry and its cause, each firmware update attempt and each calibration event is written to the append-only diagnostic event log 128 with a monotonic sequence number and a hash chained to the previous entry, so that a removed or altered entry is detectable.')
H('1.6 Keyed, latched, vibration-rated connectors and strain-relieved mounting',3)
P('Every harness joint uses a keyed latched connector 220 whose housing keying prevents mating with the wrong module or in the wrong orientation and whose positive latch must be released by hand before unmating. Connectors are rated for the vibration of the host hardware class, carry a strain-relief boot so that cable load is not carried by the contacts, and are mounted to the enclosure wall or baseplate rather than hung on the cable. Signal and power connectors use different keying so that they cannot be cross-mated.')
H('1.7 Hardware-class interface matrix',3)
P('The control and firmware module 100 attaches to generic hardware classes through the same keyed connectors 220, mounting stackup (FIG. 5) and signed firmware and calibration formats. The following matrix lists, for each class, the typical Tier 1 commercial items, what the module reads, what it drives, and the passive safe state.')
T(['Hardware class','Tier 1 commercial items','Module reads (via 120)','Module drives (via 126)','Passive safe state'],[
 ['Thermal / cooling blocks','fans, pumps, cold plates, heat exchangers, thermostats','temperatures, coolant flow, fan tachometer','fan and pump speed, bypass valves','pumps and fans run at a fixed safe speed or stop per class rule; heaters off'],
 ['Fluidic / manifold modules','valves, manifolds, pumps, pressure and flow sensors','pressure, flow, level','valve position, pump speed','valves to spring-return side; pumps off'],
 ['Power / electrical modules','power supplies, contactors, breakers, converters','voltage, current, temperature, insulation','contactors, converter enable','contactors open; converters disabled'],
 ['Mechanical / enclosure modules','motors, actuators, latches, doors, enclosures','position, limit switches, door switches','motor drives, latches','drives coast or brake; latches hold'],
 ['Optical / display modules','light sources, shutters, detectors, displays','detector levels, shutter position','source enable, shutter','sources off; shutters closed'],
 ['Sensor / compute modules','sensor boards, compute boards, network interfaces','sensor data, health status','data release, compute enable','outputs held; data marked invalid until admission passes']],
 [1.15,1.45,1.3,1.25,1.35])

H('1.8 Master assembly, calibration and power-up self-test sequence',3)
P('Referring to FIG. 3, every powered embodiment of Sections 2 and 3 is built and released by the same sequence. At start 300, sub-assemblies are received and each part numeral is checked against the bill of materials of its family. At mechanical assembly 302, the baseplate, vibration mounts, modules and enclosure are assembled in the stackup of FIG. 5. At electrical assembly 304, the harness, keyed latched connectors 220 and star ground 200 of FIG. 2 are installed. At step 306, continuity, insulation and ground-bond checks are made. At step 308, the signed firmware image 108 is loaded and the module hardware identifier is recorded. At step 310, each sensor channel is calibrated against the reference standard. At step 312, the calibration record is signed and stored in the store 122 bound to the hardware identifier. At step 314, the power-up built-in self-test of Section 1.5 is run. At decision 316, a passing self-test leads to step 320, where the unit is released to service and its scheduled field recalibration interval is set; a failing self-test leads to step 318, where the unit holds the safe state, the failure is logged in the log 128 and the unit is returned to electrical assembly 304 for rework.')
H('1.9 Modular hardware build-chain interface',3)
P('Referring to FIG. 4, the Tier 1 off-the-shelf commercial stage 400 uses a commercial controller 402, such as a programmable logic controller or a microcontroller board, commercial sensors and actuators 404, and a commercial enclosure and DIN rail 406. The Tier 2 modular serviceable stage 408 retrofits the standalone control and firmware module 410, which is the module 100 of FIG. 1, a keyed latched harness and connectors 412, and swappable hardware-class modules 414 (thermal, fluidic, power, mechanical, optical, and sensor or compute). The Tier 3 upgraded integrated block stage 416 integrates the control module into an integrated block 418 with a molded, printed or machined housing. A common interface definition 420, consisting of the mounting pattern, the connector keying and pinout, and the signed firmware and calibration record format, persists across all three tiers, so that a unit built at any tier can be serviced, upgraded or replaced by a unit of another tier without rewiring.')
H('1.10 Standardized sub-assembly mounting stackup',3)
P('Referring to FIG. 5, the parts are: enclosure 500; sub-assembly module 502; thermal interface material layer 504; heat spreader or cold plate 506; baseplate 508; vibration isolation mounts 510; captive mounting fasteners with thread locking 512; keyed latched connector at the enclosure wall 514; cable strain-relief clamp 516; ground strap 518; host structure or mounting rail 520. The host structure 520 carries the vibration isolation mounts 510, which carry the baseplate 508; the captive fasteners 512 pass through the baseplate 508 into the mounts 510. The heat spreader 506 sits on the baseplate 508, the thermal interface material layer 504 lies between the spreader 506 and the sub-assembly module 502, and the enclosure 500 closes over the stack onto the baseplate 508. The internal harness runs from the module 502 to the keyed latched connector 514 mounted in the enclosure wall, and the external cable leaving the connector 514 is held by the strain-relief clamp 516 so that cable load is not carried by the contacts. The ground strap 518 bonds the baseplate 508 to the star ground and earth of FIG. 2.')

H('SECTION 2 - COMPLETE ASSEMBLY SEQUENCES AND FULL BILLS OF MATERIALS FOR TWENTY PUBLIC HARDWARE FAMILIES AND SIX FIGURE FAMILIES',2)
P('Each family below is given with its bill of materials, its numbered assembly sequence and its staged build chain. Every measurement is reproduced exactly as recorded in the source parts list. Every powered embodiment of every family in this section uses the control and firmware module 100 of Section 1, the grounding and interlock of FIG. 2, the assembly, calibration and power-up self-test sequence of FIG. 3 and the mounting stackup of FIG. 5.')
H('2.1 Twenty public hardware families',3)
for p in D['packets']:
    H('Family %s - %s'%(p['fam'],p['title']),4)
    P('Field of family %s: %s'%(p['fam'],p['field']))
    T(['Item','Part','Specification'],p['bom'],[0.5,2.2,3.8])
    PS('Assembly sequence for family %s:'%p['fam'], p['steps']+['Verify per FIG. 3, steps 306 to 320, and confirm the passive safe state of every output when the interlock loop 222 opens.'])
    PS('Staged build chain for family %s:'%p['fam'], p['chain'])

H('2.2 Six figure families',3)
P('The six figure families below are described in text with numerals 1100 to 1634; they are not shown in FIG. 1 to FIG. 5. Their assembly sequences follow the arrangement of the listed parts.')
FIGFAM=[
 ('A','One-way optical gate',[('1100','one-way optical gate housing'),('1102','entrance aperture with graded-index (moth-eye style) face'),('1104','optical diode gate (Faraday isolator)'),('1106','first lock chamber'),('1108','second lock chamber'),('1110','mechanical blade gate between lock chambers'),('1112','stepped hexagonal tree tiles in carbon-nanotube black'),('1114','sunken parabola well'),('1116','pinpoint absorber at the well focus'),('1118','diode window over the well'),('1120','electrostatic bleed rod, outside the beam path'),('1122','bleed resistor to ground'),('1124','single-mode fiber receiver'),('1126','photodiode catcher at the diode reject port'),('1128','cooled wall')],
 ['Prepare the housing 1100 with the cooled wall 1128.','Line the interior walls with the stepped hexagonal tree tiles 1112.','Form the sunken parabola well 1114 in the floor, place the pinpoint absorber 1116 at its focus and close it with the diode window 1118.','Install the entrance aperture 1102 with its graded-index face and the optical diode gate 1104 at the entry, and route the diode reject port to the photodiode catcher 1126.','Divide the interior into the first lock chamber 1106 and the second lock chamber 1108 with the mechanical blade gate 1110 between them, so that only one chamber is open to the next at a time.','Mount the single-mode fiber receiver 1124 at the exit.','Mount the bleed rod 1120 outside the beam path and connect it through the bleed resistor 1122 to ground.']),
 ('B','Cargo hull stack',[('1200','cargo hull'),('1202','sleek slightly rounded bow'),('1204','stem nose radius'),('1206','rounded-tip micro-riblet film on the wetted hull'),('1208','riblet cross-section detail with spacing s'),('1210','rounded riblet tip of radius r_tip'),('1212','retractable waterline collar with baffled hexcomb cells'),('1214','collar retraction actuator'),('1216','hexcomb sandwich deck panel'),('1218','hexcomb sandwich hatch cover'),('1220','hexcomb sandwich bulkhead'),('1222','hull-flush sea-chest sampling channel'),('1224','electrode pair'),('1226','permanent magnet'),('1228','piezo sensing rod'),('1230','sacrificial anode'),('1232','foul-release coating layer carrying the riblets')],
 ['Form the bow 1202 of the hull 1200 with a stem nose radius 1204 selected for the route: between 0.05 m and 0.15 m for open-water routes, or a thicker reinforced rounded stem nose for heavy-sea, cold-water or ice-bearing routes.','Install hexcomb sandwich panels as the deck panel 1216, the hatch cover 1218 and the bulkhead 1220, where local bending governs.','Apply the foul-release coating layer 1232 carrying the rounded-tip micro-riblet film 1206 to the wetted hull, with r_tip/s between 0.02 and 0.05 (detail 1208, tip 1210).','Install the retractable waterline collar 1212 with its baffled hexcomb cells and the retraction actuator 1214.','Form the hull-flush sea-chest sampling channel 1222, place the electrode pair 1224 across the field of the permanent magnet 1226 and mount the piezo sensing rod 1228.','Fit the sacrificial anode 1230.']),
 ('C','Staged canal-lock ballast',[('1300','pressure hull or tunnel module'),('1302','valved seawater intake'),('1304','spring check valve'),('1306','motive nozzle'),('1308','staggered angled teeth (partial baffles)'),('1310','throat'),('1312','diffuser'),('1314','first ballast compartment'),('1316','second ballast compartment'),('1318','third ballast compartment'),('1320','interlocking lock gate between compartments'),('1322','isobaric pressure exchanger'),('1324','booster pump'),('1326','one-atmosphere gas bag'),('1328','recovery turbine'),('1330','discharge to sea')],
 ['Fit the valved seawater intake 1302 with the spring check valve 1304 to the module 1300.','Install the motive nozzle 1306, the staggered angled teeth 1308, the throat 1310 and the diffuser 1312 in series leading into the first ballast compartment 1314.','Install the second ballast compartment 1316 and the third ballast compartment 1318 behind the interlocking lock gates 1320.','Connect the isobaric pressure exchanger 1322 between a flooding and a draining compartment, with the booster pump 1324 supplying only the loss.','Connect the one-atmosphere gas bag 1326 on the suction side, the recovery turbine 1328 and the discharge to sea 1330.']),
 ('D','Three-way surface rule',[('1400','turbulent transport duct wall'),('1402','rounded-tip micro-riblets'),('1404','heat-transfer wall'),('1406','concave dimples'),('1408','laminar cold-plate microchannel'),('1410','smooth microchannel wall'),('1412','turbulent coolant supply manifold with riblets'),('1414','turbulent coolant return manifold with riblets'),('1416','water lane pipe with riblet liner'),('1418','hydraulic-ram drive pipe'),('1420','flow direction'),('1422','riblet detail showing spacing s and tip radius r_tip')],
 ['Apply the rounded-tip micro-riblets 1402 to each turbulent transport duct wall 1400, aligned with the flow direction 1420, with spacing s set at s+ 15 and tip radius r_tip (detail 1422).','Form the concave dimples 1406 on each heat-transfer wall 1404.','Keep each laminar cold-plate microchannel 1408 with its smooth microchannel wall 1410.','Line the turbulent coolant supply manifold 1412, the return manifold 1414, the water lane pipe 1416 and the hydraulic-ram drive pipe 1418 with riblets.']),
 ('E','Skyhook, eddy-current and pad mount',[('1500','supported core or payload mass'),('1502','base'),('1504','tuned mass'),('1506','voice-coil actuator'),('1508','inertial velocity sensor'),('1510','skyhook amplifier controller'),('1512','eddy-current damper rod'),('1514','conductive tube'),('1516','permanent magnet array'),('1518','hydrostatic pad'),('1520','mid restrictor'),('1522','air-vessel gas spring'),('1524','shorted or regenerative coil load'),('1526','energy store')],
 ['Set the base 1502.','Install the hydrostatic pad 1518 fed through the mid restrictor 1520 for horizontal float, and the air-vessel gas spring 1522 for vertical support.','Rest the supported core or payload mass 1500 on the pad 1518 and the gas spring 1522.','Hang the tuned mass 1504 from the core.','Mount the voice-coil actuator 1506 to react against the base 1502, and connect it to the skyhook amplifier controller 1510 fed by the inertial velocity sensor 1508.','Install the eddy-current damper rod 1512 inside the conductive tube 1514 past the permanent magnet array 1516.','Connect the shorted or regenerative coil load 1524 to the energy store 1526.']),
 ('F','Keyed five-channel sensor admission',[('1600','input field'),('1602','canal-lock admission room'),('1604','entry gate'),('1606','exit gate'),('1608','first channel'),('1610','second channel'),('1612','third channel'),('1614','fourth channel'),('1616','fifth channel'),('1618','per-channel iris'),('1620','keyed chaotic schedule generator'),('1622','per-block key store'),('1624','cross-channel consistency check (D1)'),('1626','keyed challenge injector (C2)'),('1628','closed-hold step check (C3)'),('1630','constrained hold-trend check (C4)'),('1632','signed outside reference input'),('1634','release controller')],
 ['Wire the input field 1600 to the entry gate 1604 of the canal-lock admission room 1602.','Split the admitted readings into the first through fifth channels 1608, 1610, 1612, 1614 and 1616, with unequal time constants and equal apertures.','Fit a per-channel iris 1618 on each channel, driven by the keyed chaotic schedule generator 1620 from a key held in the per-block key store 1622.','Implement the cross-channel consistency check 1624, the keyed challenge injector 1626, the closed-hold step check 1628 and the constrained hold-trend check 1630 to run while the entry gate 1604 is closed, and connect the signed outside reference input 1632 for comparison with the admitted value.','Connect the release controller 1634 so that it opens the exit gate 1606 only when every check passes.'])]
for code,name,parts,steps in FIGFAM:
    H('Figure family %s - %s'%(code,name),4)
    T(['Numeral','Part'],[list(x) for x in parts],[0.9,5.6])
    PS('Assembly sequence for figure family %s:'%code, steps+['Verify per FIG. 3, steps 306 to 320, and confirm the passive safe state of every output when the interlock loop 222 opens.'])

H('SECTION 3 - PER-SECTION BILLS OF MATERIALS AND ASSEMBLY SEQUENCES FOR FIVE MODULAR FAMILIES (PN-8A, PN-8BC, PN-8D, PN-8E1, PN-8E2) AND AN EXPANDED PARTS TABLE AND ASSEMBLY SEQUENCE FOR A CONTROL-LAYER FAMILY (PPA-FS-F)',2)
P('Each modular family below is organized by section. For each section the bill of materials lists the part numeral, the component, its mounting or interface (where it goes) and its function, followed by the commercial (C) build that uses today\'s equipment and a numbered assembly sequence. In the upgrade (M) build the C parts are upgraded with materials, cooling and control; in the advanced (P) build the element uses best parts and every higher combination. Every lesser mode stays a selectable option. Materials, sizes and counts for each mode are chosen by test or calculation model before build; no material or size beyond those listed is asserted here. Further chain versions are listed in tables by numeral, component, tier (C, M or P) and the host feature each version fits into.')
FAMS=[('PN-8A','Rack, path and signal modular family'),('PN-8BC','Energy, building, vehicle, materials and field-platform modular family'),('PN-8D','Cooling, storage, conversion and infrastructure modular family'),('PN-8E1','Rack, path, signal and compute chain versions grouped by hardware subsystem'),('PN-8E2','Prism-face spacer and further chain versions')]
fam_stats={}
E1_STATS={}
def grouped_e1(key,ents):
    H('Family %s - chain versions grouped by modular hardware subsystem'%key,4)
    P('The chain versions of family %s are grouped below into seven modular hardware subsystem groups, G1 to G7. For each group the parts table gives the part numeral with the lowest build tier (C, M or P) in parentheses, the component as recorded, the commercial basis for a build with today\'s equipment, and the function of the group, followed by a numbered assembly sequence and verification steps. Every lesser tier stays a selectable option. No size, material or count beyond those recorded is asserted; sizes, materials and counts are chosen by test or calculation model before build.'%key)
    by={g[0]:[] for g in GROUPS}
    for e in ents: by[OVR.get(e['num']) or classify(e['title'])].append(e)
    for code,name,basis,func,_rx in GROUPS:
        g=by[code]
        if not g: continue
        E1_STATS[code]=len(g)
        H('Family %s, group %s - %s'%(key,code,name),4)
        rows=[]
        for i,e in enumerate(g):
            comp=e['title']+((' (fits at: %s)'%e['host']) if e['host'] and e['host']!='any host apparatus' else '')
            rows.append(['%s (%s)'%(e['num'],e['tier'] or '-'),comp,SHORT[code][0] if i==0 else 'as above',SHORT[code][1] if i==0 else 'as above'])
        T(['Numeral (tier)','Component (chain version)','Commercial basis (today\'s equipment)','Function'],rows,[0.75,3.55,1.2,1.0])
        nums=[e['num'] for e in g]
        rng='%s to %s'%(nums[0],nums[-1]) if len(nums)>1 else nums[0]
        PS('Assembly sequence for family %s, group %s (%d parts, numerals %s; commercial (C) build uses %s):'%(key,code,len(g),rng,basis),[
         'Confirm each host apparatus is built and verified, and set its mode selector to the tier stated for the part or a lesser tier.',
         'Mount the group on the stackup of FIG. 5 (520, 510, 508, 512, with heat-carrying parts on 506 over 504) and fit each part in numeral order at its host feature.',
         'Join each powered or sensed part through a keyed latched connector 220 to the control and firmware module 100 with shielded leads 212, bond to the star ground node 200 by the ground strap 518, and wire every output into the interlock loop 222.',
         'Size each part by test or calculation model and record its size, tier and numeral in the diagnostic event log 128.'])
        PS('Verification steps for family %s, group %s:'%(key,code),[
         'Check every numeral against the table above and perform FIG. 3 steps 306 to 312.',
         'Run the power-up self-test (step 314), withhold one heartbeat, confirm that the interlock loop 222 opens and every output of the group reaches its passive safe state, and release to service (step 320).'])
for key,label in FAMS:
    v=D['pn8'][key]
    H('3.%d Family %s - %s'%(FAMS.index((key,label))+1,key,label),3)
    P('Common assembly order for family %s, applied to every section below: (1) choose the host apparatus; (2) choose the C, M or P mode; (3) fit each numbered part at the place stated in the section bill of materials, in numeral order; (4) connect the control-layer link where the section has one, through a keyed latched connector 220 to a control and firmware module 100; (5) run the tests or calculation models that choose sizes, materials and counts; (6) keep every lesser mode that passes as a buyer option.'%key)
    nsec=0; nrows=0
    for s in v['sections']:
        rows=[r for r in v['rows'] if r[4]==s['code']]
        if not rows: continue
        nsec+=1; nrows+=len(rows)
        H('Family %s, section %s - %s'%(key,s['code'],s['title']),4)
        T(['Numeral','Component','Mounting / interface','Function'],[r[:4] for r in rows],[0.7,1.6,2.1,2.1])
        rng=('%s to %s'%(rows[0][0],rows[-1][0])) if len(rows)>1 else rows[0][0]
        cb=re.split(r';?\s*filed combination partners|\(filed:?\)?',s['C'])[0].strip(' ;,.') if s['C'] else ''
        cbt=(' Commercial (C) build using today\'s equipment: %s.'%cb) if cb else ''
        P('Assembly sequence for family %s, section %s (numerals %s): (1) choose the host apparatus and the C, M or P mode; (2) fit each part %s in numeral order at the mounting or interface stated for it in the table above; (3) size the parts by the tests or calculation models of this section, connect any control-layer link through a keyed latched connector 220, and keep every lesser mode that passes as an option.%s'%(key,s['code'],rng,rng,cbt))
    ents=v['entries']
    if ents and key=='PN-8E1':
        grouped_e1(key,ents)
    elif ents:
        H('Family %s - further chain versions'%key,4)
        P('Each further chain version of family %s is its own parts-list line and assembly step: fit the version at its host feature, join it to the mode selector and the control-layer link of that host, and size it by test. The tier states the lowest mode in which the version is built; every lesser tier stays a selectable option.'%key)
        T(['Numeral','Component (chain version)','Tier','Host feature'],[[e['num'],e['title'],e['tier'] or '-',e['host'] or 'as stated for the family'] for e in ents],[0.7,3.6,0.4,1.8])
        for tier in 'CMP':
            k=[e['num'] for e in ents if e['tier']==tier]
            if k:
                PS('Assembly sequence for tier %s chain versions of family %s (numerals %s):'%(tier,key,', '.join(k)),[
                 'Confirm the host feature named for each version is built and has passed its own verification.',
                 'Fit each version at its host feature in numeral order.',
                 'Join each version to the mode selector of its host and set the selector to tier %s or a lesser tier.'%tier,
                 'Connect the control-layer link of each version through a keyed latched connector 220 to the control and firmware module 100.',
                 'Size each version by the test or calculation model that chose it, and record the chosen size in the diagnostic event log 128.'])
        k=[e['num'] for e in ents if not e['tier']]
        if k:
            PS('Assembly sequence for chain versions of family %s with no stated tier (numerals %s):'%(key,', '.join(k)),['Fit each version at the host stated in its component description.','Join it to the mode selector and control-layer link of that host and size it by test.'])
    PS('Post-assembly verification for family %s:'%key,[
     'Confirm each numbered part is at the place stated in its bill of materials, against the table above.',
     'Confirm each mode selector reads the chosen mode.',
     'Perform the continuity, insulation and ground-bond checks of FIG. 3 step 306 on every powered part.',
     'Load the signed firmware, calibrate against a reference standard and store the signed calibration record (FIG. 3 steps 308 to 312).',
     'Run the power-up self-test of FIG. 3 step 314; on a failure, hold the safe state, log the result and return to step 304; on a pass, release to service (step 320).'])
    fam_stats[key]={'sections':nsec,'section_rows':nrows,'chain_versions':len(ents)}

H('3.6 Family PPA-FS-F - control layer, expanded parts table and assembly sequence',3)
P('The control layer 906 receives the state of, and sends dispatch or timing commands to, a computing package or rack and its parts. It does not invent a performance number; it raises utilization toward, and not above, a physical limit of the hardware, and it does not recover more than an unused remainder.')
FSF=[['906','control layer (controller and firmware)','state inputs and command outputs to every part below; hosted on a control and firmware module 100','coordinates dispatch and timing commands'],
 ['902','switchable path midpoint','branch point of the branching path system','switch among branches'],
 ['904','depot','on the branching path system','hold or release'],
 ['888','depot (second depot location)','on the branching path system','hold or release'],
 ['910','recycle unit','at a loss node','recover not more than the unused remainder'],
 ['960','cooling actuator','on the computing package or rack cooling path','act ahead of heat in response to a thermal or workload state'],
 ['844','inner door','at the store-feed door of the package','load, index, release sequence'],
 ['860','index member','at the inner door','load, index, release sequence'],
 ['962','path assignment logic','between the values and the unequal-delay paths','assign a more frequently occurring value to the shorter path'],
 ['964','light source','at the optical store of the package','withhold firing when a held value has not changed'],
 ['928','rack frame member, first','rack frame','power, heat or short-path use'],
 ['930','rack frame member, second','rack frame','power, heat or short-path use'],
 ['932','rack frame member, third','rack frame','power, heat or short-path use'],
 ['954','container rack','container enclosure arrangement','coordinate with the enclosure arrangement'],
 ['956','wall rack','wall enclosure arrangement','coordinate with the enclosure arrangement'],
 ['970','selectable-ratio shifter or throttle','on a gear set of different gear sizes with a chain or coupling and a main gear','select the ratio on command'],
 ['972','controlled shunt or bypass (not an uncontrolled short)','across the regulated flow','pause or regulate a flow without raising useful output above the source'],
 ['974','regulator','in the regulated flow','throttle, pause or regulate the flow'],
 ['976','magnetic or diamagnetic support','under the supported part','support the part when commanded or permitted'],
 ['978','reconfigurable pin array or displaceable granular medium','at the reconfigurable surface','change which elements are used'],
 ['980','priority preemption and lane-shift function','in the path traffic control of the control layer 906','give a priority carrier an open path by moving other traffic aside and shift carriers side to side to open a lane'],
 ['982','order-and-reorder register stage','at a serializer or deserializer','order and reorder values at that end'],
 ['984','converter adjustment function','at the converters','adjust converter digital codes, resolution, effective number of bits and jitter']]
T(['Numeral','Commanded part','Mounting / interface','Command or function'],FSF,[0.7,1.9,2.1,1.8])
PS('Assembly sequence for family PPA-FS-F:',[
 'Mount the control and firmware module 100 that hosts the control layer 906 on the rack using the stackup of FIG. 5, and bond it to the star ground node 200.',
 'Connect the control layer 906 to the state output and the command input of each part listed in the table above, through keyed latched connectors 220 with signal and power keyed apart.',
 'Load the signed firmware image 108 and confirm the boot order of Section 1.1.',
 'Commission one command at a time: for each part, issue its command with every other part held, and confirm the state output answers as listed.',
 'After every part is commissioned singly, enable coordinated operation.',
 'Confirm that utilization is raised toward, and not above, the physical limit of the hardware, and that the recycle unit 910 recovers not more than the unused remainder.'])
PS('Post-assembly verification for family PPA-FS-F:',[
 'Run the power-up self-test of Section 1.5 and confirm a passing admission gate 114.',
 'Withhold one heartbeat and confirm that the interlock loop 222 opens and every commanded part reaches its passive safe state.',
 'Confirm that every commissioning result is written to the diagnostic event log 128.'])
fam_stats['PPA-FS-F']={'parts':len(FSF)}

H('ABSTRACT')
ABS='A standalone control and firmware module boots only a signed runtime image through a fixed boot order from an immutable boot ROM, initializes peripherals and passes an admission gate before outputs are enabled. Signed calibration records are bound to the module hardware identifier. A single-point star ground, shielded differential sensor leads and a bleed path to earth control interference. A hardware watchdog, out-of-range trips or a failed admission check open a series interlock loop that drives actuators, valves, relays and contactors to a passive safe state without the processor. Power-up self-test results and events go to an append-only log. Keyed, latched, vibration-rated connectors join the module to thermal, fluidic, power, mechanical, optical and sensor or compute hardware. Standardized bills of materials and assembly and verification sequences are given for many modular hardware families across a build chain from off-the-shelf equipment to integrated blocks.'
N(ABS)
blocks=walk(blocks)
fam_stats['PN-8E1_groups']=E1_STATS
json.dump({'blocks':blocks,'title':TITLE,'fam_stats':fam_stats,'abstract_words':len(ABS.split()),'paragraphs':pn[0]},open(W+'/blocks.json','w'))
print('paragraphs',pn[0],'abstract words',len(ABS.split()),fam_stats)
