#!/usr/bin/env python3
"""Build all 4 USPTO-compliant under-100-sheet provisional packets (drawings, specs, private claims, unsigned SB/15A & SB/16, checklists, and full audit)."""
import os, sys, json, re, shutil, hashlib, tarfile
import pymupdf
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

os.umask(0o077)
OUT = "repo-path/legal/unfiled-sealed-nonsecret-2026-12-20"
S4 = json.load(open(f"{OUT}/step4/STEP4-UNFILED-NONSECRET-RESULTS.json"))
SB15A_TPL = "repo-path/legal/provisional-packets-new/MYSTERIUM-BUNDLE-001/03-MYSTERIUM-BUNDLE-001-PTO-SB-15A-UNSIGNED.pdf"
SB16_TPL = "repo-path/legal/sb16-signer/template/sb0016.pdf"

# Define all 4 packets with clean non-overlapping reference-numeral blocks and structured figures
PACKETS = [
    {
        "docket": "MYSTERIUM-UNF-001",
        "title": "MODULAR AEROSPACE PROPULSION, ORBITAL ASSEMBLY, TRAPPED-ION QUANTUM CORE, AND FLUID-FIELD LEVITATION HARDWARE SYSTEMS",
        "short_desc": "Aerospace, Propulsion, Orbital Platform, Trapped-Ion/CPU-Qubit, and Fluid-Field Levitation Hardware (Unfiled & Held PN-8H/Dec 11 Non-Secret Track)",
        "flag_note": "Includes rocket propulsion (Parts I-II) and orbital/re-entry hardware (Part III). Review for 35 USC 181 national-security screening and export compliance before filing. Nothing filed.",
        "abstract": "Modular aerospace, quantum, and vibration-isolated hardware systems are disclosed. A decoupled hybrid rocket feed isolates an electric pump loop from an independent pressure-fed or gas-generator fallback path using check valves, paired with post-unload deployable solar arms and diamond compound-eye optical concentrators. A high-intake rocket engine incorporates shaped inner and outer aerodynamic nozzle profiles. A civilian on-orbit spider platform supports modular assembly and hitch-a-ride parachute re-entry return. A trapped-ion vacuum chamber combines chemical-vapor erasure, textured getter walls, prism optical spread, multi-sensor voting, and a hybrid central-processing-and-qubit core. A zero-contact load-bearing core floats on repelling fluid between charged inner walls, alongside a switchoff third-handset architecture and micro-strand extrusion die. All controllers include potted tamper-protection with immediate key erasure.",
        "parts": [
            {
                "num": "PART I",
                "name": "Decoupled Fail-Independent Hybrid Rocket Feed, Post-Unload Solar-Arm Recharger, and Diamond Compound-Eye Optical Concentrator",
                "sim_id": "SIM-UNF-01",
                "base_num": 100,
                "earlier": "Earlier Dec 11 study stored privately pending secrecy-order discussion; reclassified as reverse-engineerable physical hardware and expanded via Step 4 cross-system integration.",
                "figs": [
                    ("FIG. 1", "Decoupled Hybrid Rocket Dual-Path Propellant Feed Schematic", [
                        (100, "Propellant Tank & Manifold Assembly", 110, 560, 170, 55),
                        (102, "High-Power Electric Pump Loop", 110, 440, 170, 55),
                        (104, "Independent Pressure-Fed / GG Fallback", 340, 440, 180, 55),
                        (106, "Isolating Dual Check-Valve Block", 220, 320, 180, 55),
                        (108, "Shared Injector & Thrust Chamber", 220, 200, 180, 55),
                        (110, "Optional Independent Ion/Hall Backup", 350, 560, 170, 55),
                    ], [(100,102),(100,104),(102,106),(104,106),(106,108),(110,108)]),
                    ("FIG. 2", "Post-Unload Deployable Solar-Arm Recharger & Diamond Compound-Eye Optics", [
                        (112, "Payload Release & Unload Bay", 110, 560, 175, 55),
                        (114, "Articulated Deployable Solar Arms", 335, 560, 185, 55),
                        (116, "Diamond Convex/Concave Compound-Eye", 110, 420, 185, 55),
                        (118, "Optical Photodiode & PV Absorber Array", 335, 420, 185, 55),
                        (120, "Rechargeable High-Rate Pump Battery", 220, 270, 185, 55),
                    ], [(112,114),(114,116),(116,118),(118,120)]),
                ],
                "body": "A fail-independent hybrid propulsion feed eliminates mechanical shaft coupling between an electric propellant pump and a chemical backup. Propellant tank and manifold assembly (100) supplies oxidizer and fuel to high-power electric pump loop (102) and separately to independent pressure-fed or gas-generator fallback loop (104). Isolating dual check-valve block (106) prevents backflow and mechanical failure propagation so either loop feeds shared injector and thrust chamber (108) independently. Optional independent ion or Hall thruster backup (110) with dedicated propellant provides low-thrust orbital backup. After cargo release from payload release and unload bay (112), articulated deployable solar arms (114) unfold in orbit. Diamond convex/concave compound-eye optical concentrator (116) focuses broadband solar flux onto optical photodiode and photovoltaic absorber array (118) to recharge rechargeable high-rate pump battery (120). Selectable modes include Mode C (electric pump primary with pressure-fed fallback), Mode M (electric pump with gas-generator fallback), and Mode P (full triple-redundant electric, gas-generator, and Hall backup). Build chain runs from Stage 0 (commercial electric pump and check valves) to Stage 3 (integrated spacecraft propulsion bus)."
            },
            {
                "num": "PART II",
                "name": "High-Intake Rocket Engine and Multi-Profile Inner and Outer Aerodynamic Nozzle Architecture",
                "sim_id": "SIM-UNF-02",
                "base_num": 200,
                "earlier": "Earlier PN-8H rocket-engine/nozzle concept (#58) and outer/inner shaping notes (#395, #398), expanded with Step 4 thermal-recovery and nozzle-expansion modeling.",
                "figs": [
                    ("FIG. 3", "High-Intake Rocket Engine & Multi-Profile Inner/Outer Nozzle Cross-Section", [
                        (200, "High-Intake Multi-Port Collector", 210, 580, 200, 55),
                        (202, "Combustion & High-Flow Firing Core", 210, 460, 200, 55),
                        (204, "Shaped Inner Expansion Nozzle Profile", 100, 320, 195, 55),
                        (206, "Shaped Outer Aerodynamic Shroud", 335, 320, 195, 55),
                        (208, "Regenerative Cooling Wall Channels", 210, 190, 200, 55),
                    ], [(200,202),(202,204),(202,206),(204,208),(206,208)]),
                ],
                "body": "A high-intake rocket engine maximizes mass throughput while reducing external aerodynamic drag during atmospheric ascent. High-intake multi-port collector (200) draws high propellant and ambient-assist mass flow into combustion and high-flow firing core (202). Exhaust accelerates through shaped inner expansion nozzle profile (204) configured for high expansion ratio while shaped outer aerodynamic shroud (206) reduces external base drag. Regenerative cooling wall channels (208) circulate cold propellant along both inner and outer walls to manage thermal flux without exceeding material temperature limits. Selectable profiles cover Mode C (sea-level optimized bell), Mode M (dual-bell altitude-compensating inner contour), and Mode P (low-drag shrouded multi-profile contour)."
            },
            {
                "num": "PART III",
                "name": "Civilian On-Orbit Modular Space Spider Platform, Hitch-a-Ride Launch Cargo Re-Entry Return, and Ground-to-Orbit Assembly",
                "sim_id": "SIM-UNF-03",
                "base_num": 300,
                "earlier": "Earlier PN-8H civilian space spider (#318 civilian), hitch-a-ride return (#354), and ground/orbital assembly (#370); strictly civilian space hardware separated from HelioMesh and military tracks.",
                "figs": [
                    ("FIG. 4", "Civilian On-Orbit Spider Platform & Hitch-a-Ride Parachute Re-Entry Unit", [
                        (300, "Civilian Multi-Limb Space Spider Chassis", 100, 560, 195, 55),
                        (302, "Modular All-Shapes Interchangeable Tooling", 330, 560, 195, 55),
                        (304, "Hitch-a-Ride Launch Cargo Adapter", 100, 410, 195, 55),
                        (306, "Thermal Shield & Parachute Return Pack", 330, 410, 195, 55),
                        (308, "Ground & On-Orbit Modular Docking Node", 215, 250, 195, 55),
                    ], [(300,302),(300,304),(304,306),(300,308),(302,308)]),
                ],
                "body": "Civilian modular space robotics enable launch-shared orbital assembly and safe cargo return. Civilian multi-limb space spider chassis (300) carries modular all-shapes interchangeable tooling (302) for truss assembly, inspection, and servicing. Factory-built sections mount inside hitch-a-ride launch cargo adapter (304) to ride secondary launch capacity. Upon mission completion, thermal shield and parachute return pack (306) executes controlled atmospheric re-entry and low-velocity touchdown. Ground and on-orbit modular docking node (308) allows identical mechanical latching whether assembled on Earth by normal crews or completed on orbit by spider units. Selectable modes include Mode C (ground-assembled fixed truss), Mode M (hybrid ground-prefab plus orbital latch), and Mode P (autonomous multi-spider on-orbit completion and recoverable return)."
            },
            {
                "num": "PART IV",
                "name": "Trapped-Ion Vacuum-Pressure, Chemical-Vapor Erasure, Textured Getter-Wall, Prism Optical-Spread, and Hybrid CPU-Plus-Qubit Core Architecture",
                "sim_id": "SIM-UNF-04",
                "base_num": 400,
                "earlier": "Earlier PN-8H trapped-ion (#341), hybrid CPU-qubit (#36), and numerals 8800-8803; complements without duplicating filed MYSTERIUM-BUNDLE-001 Part V.",
                "figs": [
                    ("FIG. 5", "Trapped-Ion Textured Getter Chamber, Prism Spread & Hybrid CPU-Qubit Core", [
                        (400, "Ultra-High-Vacuum Pressure-Controlled Chamber", 100, 560, 200, 55),
                        (402, "Textured Non-Evaporable Getter Wall Array", 330, 560, 200, 55),
                        (404, "Chemical-Vapor Surface-Erasure Port", 100, 420, 200, 55),
                        (406, "Adaptive Optical Prism Beam Spreader", 330, 420, 200, 55),
                        (408, "Multi-Sensor Fused Optical Vote Array", 100, 280, 200, 55),
                        (410, "Hybrid Classical CPU Plus Qubit Core", 330, 280, 200, 55),
                    ], [(400,402),(400,404),(406,400),(400,408),(408,410),(406,410)]),
                ],
                "body": "A trapped-ion quantum hardware module reduces background-gas collisions and surface patch-potential noise while coupling directly to classical control logic. Ultra-high-vacuum pressure-controlled chamber (400) is lined with textured non-evaporable getter wall array (402) that increases effective pumping surface area. Chemical-vapor surface-erasure port (404) periodically cleans adatom contaminants from electrode surfaces during maintenance intervals. Adaptive optical prism beam spreader (406) distributes control illumination uniformly across ion zones while multi-sensor fused optical vote array (408) aggregates redundant fluorescence readouts. Hybrid classical CPU plus qubit core (410) co-locates deterministic classical scheduling and error decoding next to the ion trap interface. Selectable modes include Mode C (room-temperature UHV getter trap), Mode M (77 K cryo-assisted trap), and Mode P (10 K deep-cryo textured getter trap with full fused voting)."
            },
            {
                "num": "PART V",
                "name": "Zero-Contact Load-Bearing Fluid and Field Levitation Core, Switchoff Third-Phone Hardware, and Micro-Strand Extrusion Die",
                "sim_id": "SIM-UNF-05",
                "base_num": 500,
                "earlier": "Earlier Dec 11 load-bearing fluid levitation study (ref-item-157), reclassified from private hold to reverse-engineerable hardware.",
                "figs": [
                    ("FIG. 6", "Zero-Contact Fluid-Field Levitation Core, Switchoff Handset & Extrusion Die", [
                        (500, "Load-Bearing Suspended Inner Core", 210, 570, 200, 55),
                        (502, "Repelling Fluid / Superfluid Isolation Gap", 210, 450, 200, 55),
                        (504, "Ionized DC/AC Charged Outer Containment Wall", 210, 330, 200, 55),
                        (506, "Switchoff Hardware-Isolated Third Handset", 95, 200, 195, 55),
                        (508, "Multi-Orifice Micro-Strand Extrusion Die", 335, 200, 195, 55),
                    ], [(500,502),(502,504),(504,506),(504,508)]),
                ],
                "body": "A zero-contact vibration-isolation assembly floats a heavy payload without solid mechanical bridges. Load-bearing suspended inner core (500) rests within repelling fluid or superfluid isolation gap (502) bounded by ionized DC/AC charged outer containment wall (504). Hydrostatic fluid pressure carries the baseline 1 MPa [ASSUMED] structural load while Maxwell electrostatic stress centers the core and suppresses 20 Hz to 5 kHz [ASSUMED] seismic and acoustic transmission. Switchoff hardware-isolated third handset (506) incorporates physical power-rail disconnect switches for verifiable radio silence, and multi-orifice micro-strand extrusion die (508) forms uniform compliant damping filaments for secondary containment bumpers."
            },
        ],
        "tamper_base": 600,
    },
    {
        "docket": "MYSTERIUM-UNF-002",
        "title": "MODULAR EXHAUST-HEAT GRADED ZONES, THERMAL LANE SHAPERS, HEAT-SPREADING SEEDS, PHYSICAL AIR-GAP VAULT BRIDGES, SECURITY HARDWARE, AND PRECISION TIMING SYSTEMS",
        "short_desc": "Thermal Zones (PN-9C), Lane Shaper (#386), Heat-Spreading Seed (056), Vault Physical Bridge, Sealed Security Hardware, and Crystal-Stack/Probe/Acoustic/Timing",
        "flag_note": "Purely civilian commercial/security hardware. Part V contains sealed security hardware/protocol mechanisms previously held for counsel; project decides whether to keep Part V in this filing or hold for counsel. In-house making recipes and internal weak-spot lists are strictly excluded.",
        "abstract": "Modular thermal, physical-isolation, security, and precision-sensing hardware systems are disclosed. An exhaust-heat recovery architecture routes host exhaust across graded thermal zones containing sealed storage cells and a water condenser. A fluid and thermal lane shaper uses fixed smooth and notched zones moving relative to channel walls to reshape wide and thin lanes. A high-conductivity heat-spreading seed is sized by fin length and placed last at the hottest spot to feed downstream converters. A vault physical air-gap bridge enforces mutually exclusive ingress and vault transfers via a 90-degree perpendicular standby turret or quick-connect shuttle with dual shutters and a motor or manual quick-crank lead screw. Observable hardware security mechanisms implement one-way handshakes, button-press intercepts, root-separated lockboxes, lock-till-know decoys, golden-ratio integrity pulses, and revocable access cards. A reversed-crystal magnetized-edge gel-cooled stack, sub-nanometer probe, two-note trumpet, and 3D golden-ratio timing engine complete the suite.",
        "parts": [
            {
                "num": "PART I",
                "name": "Exhaust-Heat Graded Thermal Zones with Host-Heated Sealed Storage Cells (PN-9C)",
                "sim_id": "SIM-UNF-06",
                "base_num": 1100,
                "earlier": "Earlier JX-PPA-039 / PN-9C versions v1-v5 (Dec 10-11), verified unfiled in Dec 18 bundles and integrated with Step 4 cross-system recapture.",
                "figs": [
                    ("FIG. 1", "Exhaust-Heat Graded Thermal Zones & Sealed Storage Cell Assembly", [
                        (1100, "Civilian Host Exhaust Intake Manifold", 100, 560, 195, 55),
                        (1102, "High-Temp Graded Thermal Zone A", 330, 560, 195, 55),
                        (1104, "Mid/Low-Temp Graded Thermal Zone B", 100, 420, 195, 55),
                        (1106, "Host-Heated Sealed Thermal Storage Cells", 330, 420, 195, 55),
                        (1108, "Exhaust Condenser & Water Recovery Tank", 215, 270, 195, 55),
                    ], [(1100,1102),(1102,1104),(1102,1106),(1104,1106),(1104,1108)]),
                ],
                "body": "An exhaust-heat recovery system captures waste thermal energy across stepped temperature zones without exceeding Carnot efficiency limits. Civilian host exhaust intake manifold (1100) receives hot exhaust from selectable stationary, vehicle, aerial-crane, or spider hosts and directs flow sequentially through high-temperature graded thermal zone A (1102) and mid-to-low-temperature graded thermal zone B (1104). Host-heated sealed thermal storage cells (1106) sit inside each zone to maintain phase-change or sensible heat at matched temperature tiers. Exhaust condenser and water recovery tank (1108) captures latent moisture downstream before cool exhaust vents. Selectable modes cover Mode C (passive thermal buffering), Mode M (thermoelectric extraction), and Mode P (full combined heat, power, and water recovery)."
            },
            {
                "num": "PART II",
                "name": "Self-Reshaping and Two-Zone Fixed Wide-and-Thin Fluid and Thermal Lane Shaper Family",
                "sim_id": "SIM-UNF-07",
                "base_num": 1200,
                "earlier": "Earlier JX-PPA-040 / #386 drafts v2-v8 (Dec 10-17), verified unfiled in Dec 18 bundles.",
                "figs": [
                    ("FIG. 2", "Two-Zone Fixed Wide-and-Thin Lane Shaper & Wall-Motion Schematic", [
                        (1200, "Multi-Lane Fluid/Thermal Channel Body", 210, 570, 200, 55),
                        (1202, "Zone-1 Smooth Wide-Lane Shaper Block", 100, 430, 195, 55),
                        (1204, "Zone-2 Notched Thin-Lane Shaper Block", 330, 430, 195, 55),
                        (1206, "Relative-Motion Actuator & Wall Guide", 210, 290, 200, 55),
                        (1208, "Reverse-Prism Optical Flow/Heat Sensor", 210, 170, 200, 55),
                    ], [(1200,1202),(1200,1204),(1202,1206),(1204,1206),(1206,1208)]),
                ],
                "body": "A lane shaper dynamically balances heat transfer and pressure drop in micro- and macro-scale cooling channels. Multi-lane fluid/thermal channel body (1200) houses zone-1 smooth wide-lane shaper block (1202) and zone-2 notched thin-lane shaper block (1204). Relative-motion actuator and wall guide (1206) translates the shaper blocks relative to the channel wall to widen lanes for low pumping loss during light loads or narrow lanes with notched boundary-layer disruption during peak thermal loads. Reverse-prism optical flow and heat sensor (1208) monitors local thermal gradients for closed-loop lane adjustment."
            },
            {
                "num": "PART III",
                "name": "High-Conductivity Heat-Spreading Seed Sized by Fin Length and Placed Last at the Hottest Spot Feeding Converters",
                "sim_id": "SIM-UNF-08",
                "base_num": 1300,
                "earlier": "Earlier JX-PPA-056 / VAULTED-056 packet (Dec 11-17), hardware placement structure only; all in-house crystal-growth recipes (#306/#307/#309) remain strictly excluded as trade secrets.",
                "figs": [
                    ("FIG. 3", "Fin-Sized High-Conductivity Heat-Spreading Seed & Converter Stack", [
                        (1300, "Peak-Flux Thermal Hotspot Interface", 210, 570, 200, 55),
                        (1302, "Last-Placed High-Conductivity Spreading Seed", 210, 445, 200, 55),
                        (1304, "Fin-Length Matched Spreading Array", 100, 310, 195, 55),
                        (1306, "Downstream Thermal-to-Electric Converter", 330, 310, 195, 55),
                        (1308, "Cold-Side Heat Rejection Manifold", 210, 180, 200, 55),
                    ], [(1300,1302),(1302,1304),(1302,1306),(1304,1308),(1306,1308)]),
                ],
                "body": "A passive thermal-spreading architecture reduces peak junction temperatures and improves downstream converter input uniformity without any over-unity claim. Peak-flux thermal hotspot interface (1300) mates directly to last-placed high-conductivity spreading seed (1302), whose lateral span is proportioned to fin-length matched spreading array (1304). Installing the high-conductivity seed last at the hottest spot maximizes thermal spreading resistance reduction per unit mass while feeding uniform heat flux into downstream thermal-to-electric converter (1306) backed by cold-side heat rejection manifold (1308). All electrical output derives strictly from the converter temperature differential. Standard commercial chemical-vapor-transport or high-conductivity substrates work in Stage 0; proprietary in-house growth recipes are omitted."
            },
            {
                "num": "PART IV",
                "name": "Vault Physical Air-Gap Bridge with Mutually Exclusive Rotating Turret and Non-Rotating Quick-Connect Transfer",
                "sim_id": "SIM-UNF-09",
                "base_num": 1400,
                "earlier": "Earlier Dec 11 Vault Physical Bridge study (ref-item-159), reclassified as reverse-engineerable mechanical/electromechanical hardware.",
                "figs": [
                    ("FIG. 4", "Vault Physical Air-Gap Bridge (Perpendicular Standby, Dual Shutters & Crank Lift)", [
                        (1400, "Ingress Port with Interlocked Shutter A", 90, 560, 195, 55),
                        (1402, "Vault Port with Interlocked Shutter B", 340, 560, 195, 55),
                        (1404, "90-Deg Standby Rotating Turret / Shuttle", 215, 420, 200, 55),
                        (1406, "Lead-Screw Rise Platform (Motor + Crank)", 215, 290, 200, 55),
                        (1408, "Hardware Mutual-Exclusion Power Cutout", 215, 165, 200, 55),
                    ], [(1400,1404),(1402,1404),(1404,1406),(1406,1408)]),
                ],
                "body": "A physical air-gap bridge prevents simultaneous electrical or optical continuity between an untrusted ingress boundary and a protected vault. In baseline standby, 90-degree standby rotating turret or non-rotating quick-connect shuttle (1404) sits perpendicular to both ingress port with interlocked shutter A (1400) and vault port with interlocked shutter B (1402), with both shutters closed and unpowered. Lead-screw rise platform (1406) supports both motorized lift and manual quick-crank operation (self-locking fine-lead mode or rapid multi-start mode). Hardware mutual-exclusion power cutout (1408) guarantees at most one port can open or receive power at any instant."
            },
            {
                "num": "PART V",
                "name": "Sealed Security Hardware and Observable Protocol Mechanisms (Handshake, Intercept, Root-Separated Lockboxes, Decoy, Sturmian Pulse, Staff Access Cards)",
                "sim_id": "SIM-UNF-11",
                "base_num": 1500,
                "earlier": "Earlier Nov 30 connection-safety handshake, Dec 11 V4 ceiling hardware layers, and Dec 13 parked staff access cards; observable hardware/protocol mechanisms included per  instruction while internal weak-spot lists stay excluded as trade secrets.",
                "figs": [
                    ("FIG. 5", "Observable Security Hardware Stack & Revocable Access-Card Control", [
                        (1500, "One-Way Connection-Safety Handshake FSM", 100, 560, 195, 55),
                        (1502, "Physical Button-Press Intercept Switch", 330, 560, 195, 55),
                        (1504, "Root-Separated Multi-Lockbox Hardware", 100, 420, 195, 55),
                        (1506, "Zero-Gap Lock-Till-Know & Decoy Latch", 330, 420, 195, 55),
                        (1508, "Golden-Ratio Sturmian Pulse Verifier", 100, 280, 195, 55),
                        (1510, "Owner-Scoped Staff Access-Card Reader", 330, 280, 195, 55),
                    ], [(1500,1504),(1502,1504),(1504,1506),(1506,1508),(1510,1506)]),
                ],
                "body": "Observable hardware security modules enforce defense-in-depth containment without relying on obscurity. One-way connection-safety handshake finite-state machine (1500) validates incoming sessions before bridging internal buses, paired with physical button-press intercept switch (1502) requiring local human confirmation for privileged state changes. Root-separated multi-lockbox hardware (1504) isolates independent hardware roots across distinct component families and toolchains. Zero-gap lock-till-know and decoy latch (1506) retains the prior cryptographic lock until the replacement boundary verifies and routes unverified transitions into an instrumented decoy trap. Golden-ratio Sturmian pulse verifier (1508) schedules aperiodic integrity checks to resist periodic timing prediction. Owner-scoped staff access-card reader (1510) enforces non-erasable audit logging and immediate hardware lockout upon presentation of a revoked or unreturned credential."
            },
            {
                "num": "PART VI",
                "name": "Reversed-Crystal Magnetized-Edge Gel-Cooled Interconnect Stack, Sub-Nanometer Probe Stack, Two-Note Acoustic Resonator, 3D Golden-Ratio Timing Engine, and Civilian Utility Enclosures",
                "sim_id": "SIM-UNF-10",
                "base_num": 1600,
                "earlier": "Remaining unfiled hardware items from Dec 9 inventory (#3, #24, #25, #26, #32); informal name kept out of titles per inventor rule.",
                "figs": [
                    ("FIG. 6", "Reversed-Crystal Interconnect Stack, Sub-nm Probe & 3D Golden-Ratio Timing", [
                        (1600, "Reversed-Crystal Magnetized-Edge Stack", 100, 560, 195, 55),
                        (1602, "Dielectric Gel-Cooled Rack Bridge", 330, 560, 195, 55),
                        (1604, "Multi-Stage Sub-Nanometer Probe Stack", 100, 420, 195, 55),
                        (1606, "Two-Note Acoustic Trumpet Resonator", 330, 420, 195, 55),
                        (1608, "3D Golden-Ratio Wave/Pulse Timing Engine", 215, 270, 200, 55),
                    ], [(1600,1602),(1600,1608),(1604,1608),(1606,1608)]),
                ],
                "body": "Complementary interconnect, precision-metrology, and wave-timing modules integrate with compute and infrastructure racks. Reversed-crystal magnetized-edge stack (1600) aligns alternating crystal slabs via weak edge magnetization for self-indexing micro-alignment inside dielectric gel-cooled rack bridge (1602). Multi-stage sub-nanometer probe stack (1604) cascades coarse piezoelectric and fine interferometric positioning stages for high-resolution surface metrology. Two-note acoustic trumpet resonator (1606) generates coupled dual-frequency harmonic modes for acoustic testing and flow-resonance excitation. 3D golden-ratio wave and pulse timing engine (1608) distributes multi-axis clock and drive pulses along quasi-periodic intervals to suppress harmonic spurs while respecting physical bus bandwidth limits."
            },
        ],
        "tamper_base": 1700,
    },
    {
        "docket": "MYSTERIUM-MIL-001",
        "title": "MODULAR DEFENSIVE PROTECTIVE BODY ARMOR, HARDENED HYBRID PROTECTIVE VESSEL, ADAPTIVE SIGNATURE-MANAGEMENT PANELS, AND HARDENED FIELD RESCUE PLATFORMS",
        "short_desc": "Military & Defensive Non-Weaponized Hardware Track (Prepared per  Instruction - Flagged for 35 USC 181 / ITAR / EAR Review Before Filing)",
        "flag_note": "MILITARY / DUAL-USE PROTECTIVE TRACK: Prepared per the  instruction. Strictly non-weaponized protective, rescue, vessel, and signature-management hardware. Flagged for 35 USC 181 national-security screening and ITAR/EAR export-control review before any filing or disclosure. Nothing filed.",
        "abstract": "Modular defensive, protective, and rescue hardware systems are disclosed without offensive weaponry. A military-tier protective body armor stack combines downward-deflecting faceted shells, tightly stacked funnel traps, magnetic cones, microsecond optical and radio-frequency pre-impact sensors, and a field-responsive gel interlayer over a graded-stiffness cushion backing. A non-weaponized hardened hybrid protective vessel integrates faceted low-observability geometry, internal gyroscopic stabilization, and submersible storm-shield ballast. Adaptive multi-spectral signature-management panels actively redistribute skin thermal flux and support transparent-panel optical relays. Hardened modular field platforms provide rapid fortification, extending-leg construction, multi-fuel and seawater power routing, hazardous-material decontamination, unexploded-ordnance clearance, and orbital personnel recovery. All electronics incorporate potted tamper protection with immediate key erasure.",
        "parts": [
            {
                "num": "PART I",
                "name": "Military-Tier Protective Harden-on-Command and Active-Sensing Body Armor",
                "sim_id": "SIM-MIL-01",
                "base_num": 2100,
                "earlier": "Earlier PROT-DRESS / GEM-DRESS military-tier notes and Dec 15 armor additions; extends civilian non-lethal armor filed in MYSTERIUM-BUNDLE-002 Part VII to higher-energy defensive/ballistic tiers.",
                "figs": [
                    ("FIG. 1", "Military-Tier Deflecting Facet, Funnel-Trap & Harden-on-Command Armor Stack", [
                        (2100, "Downward-Deflecting Curved Facet Shell", 210, 580, 200, 55),
                        (2102, "Tightly Stacked Funnel-Trap Spreader", 100, 450, 195, 55),
                        (2104, "Selectable Magnetic Cone Array", 330, 450, 195, 55),
                        (2106, "Field-Responsive Harden-on-Command Gel", 210, 320, 200, 55),
                        (2108, "Graded-Stiffness Cushion & Quick-Inflate", 100, 190, 195, 55),
                        (2110, "Microsecond Optical/RF Pre-Impact Sensor", 330, 190, 195, 55),
                    ], [(2100,2102),(2100,2104),(2102,2106),(2104,2106),(2106,2108),(2110,2106)]),
                ],
                "body": "A multi-layer protective armor system redirects oblique kinetic energy and dynamically stiffens prior to high-energy impact. Downward-deflecting curved facet shell (2100) channels glancing energy away from vital zones into tightly stacked funnel-trap spreader (2102) and selectable magnetic cone array (2104). Microsecond optical and radio-frequency pre-impact sensor (2110) triggers localized excitation of field-responsive harden-on-command gel (2106) backed by graded-stiffness cushion and quick-inflate blunt-trauma module (2108). Energy conservation strictly governs the stack: deflected plus absorbed plus transmitted kinetic energy equals incident kinetic energy, with sensing latency modeled across worst, middle, and best trigger intervals."
            },
            {
                "num": "PART II",
                "name": "Military-Tier Hybrid Multi-Mode Protective Vessel Platform",
                "sim_id": "SIM-MIL-02",
                "base_num": 2200,
                "earlier": "Earlier #394 military vessel version (Dec 2, non-weaponized protective vessel only); extends civilian vessel filed in MYSTERIUM-BUNDLE-005 Part I.",
                "figs": [
                    ("FIG. 2", "Hardened Hybrid Multi-Mode Protective Vessel Architecture", [
                        (2200, "Faceted Hardened Protective Outer Hull", 210, 560, 200, 55),
                        (2202, "Internal Damper-First Gyro Stabilizer", 100, 420, 195, 55),
                        (2204, "Active Trim & Submersible Storm Ballast", 330, 420, 195, 55),
                        (2206, "Low-Signature Hybrid Electric Propulsion", 210, 270, 200, 55),
                    ], [(2200,2202),(2200,2204),(2202,2206),(2204,2206)]),
                ],
                "body": "A non-weaponized hardened protective marine vessel protects crew and logistics cargo in contested or severe-weather waters. Faceted hardened protective outer hull (2200) deflects wave slam and reduces radar cross-section while housing internal damper-first gyro stabilizer (2202) and active trim and submersible storm ballast (2204). Low-signature hybrid electric propulsion (2206) enables quiet surface cruise or shallow-submerged storm transit without carrying offensive weaponry."
            },
            {
                "num": "PART III",
                "name": "Adaptive Multi-Spectral Signature-Management and Thermal-Masking Hardware Panels",
                "sim_id": "SIM-MIL-03",
                "base_num": 2300,
                "earlier": "Earlier sealed signature-management hardware items S-B, S-C1, S-C2, S-C4, S-D4, S-E3; strictly hardware panels without weapons or countermeasures.",
                "figs": [
                    ("FIG. 3", "Adaptive Multi-Spectral Thermal-Masking & Optical-Relay Panel Stack", [
                        (2300, "Adaptive Emissivity Outer Tile Array", 210, 560, 200, 55),
                        (2302, "Active Thermal-Redistribution Fluid Skin", 100, 420, 195, 55),
                        (2304, "Internal Phase-Change Thermal Sink Bay", 330, 420, 195, 55),
                        (2306, "Transparent-Panel Optical Relay Layer", 210, 270, 200, 55),
                    ], [(2300,2302),(2302,2304),(2300,2306)]),
                ],
                "body": "Modular surface hardware panels manage thermal and visual contrast of protective airframes and vehicles while conserving energy. Adaptive emissivity outer tile array (2300) adjusts surface radiative output in coordination with active thermal-redistribution fluid skin (2302) that shunts excess exhaust or equipment heat into internal phase-change thermal sink bay (2304) during high-sensitivity intervals. Transparent-panel optical relay layer (2306) routes background optical views across structural ribs for cockpit and cabin situational awareness."
            },
            {
                "num": "PART IV",
                "name": "Hardened Modular Field Fortification, Multi-Fuel Power Router, and Humanitarian Rescue Platforms",
                "sim_id": "SIM-MIL-04",
                "base_num": 2400,
                "earlier": "Earlier sealed protective/logistics/rescue items S-D1, S-E1/E2/E5/E6, S-G1/G2/G4, S-I2, S-J2, S-L4.",
                "figs": [
                    ("FIG. 4", "Hardened Modular Field Fortification, Power Router & Rescue Suite", [
                        (2400, "Hardened Interlocking Field Shelter Core", 100, 560, 195, 55),
                        (2402, "Extending-Leg Modular Mega-Builder Frame", 330, 560, 195, 55),
                        (2404, "Multi-Fuel SOFC & Seawater Power Router", 100, 410, 195, 55),
                        (2406, "CBRN Decon & UXO Clearance Tooling", 330, 410, 195, 55),
                        (2408, "Orbital Personnel Recovery Spider Pod", 215, 260, 200, 55),
                    ], [(2400,2402),(2400,2404),(2402,2406),(2404,2408)]),
                ],
                "body": "Modular defensive logistics and rescue units deploy rapidly for disaster relief and protective base support. Hardened interlocking field shelter core (2400) assembles via extending-leg modular mega-builder frame (2402). Multi-fuel solid-oxide fuel-cell and aluminum-seawater power router (2404) accepts heterogeneous liquid or gaseous fuels and seawater electrolytes to sustain off-grid operations. Specialized humanitarian modules include hazardous-material decontamination and unexploded-ordnance clearance tooling (2406) and orbital personnel recovery spider pod (2408)."
            },
        ],
        "tamper_base": 2500,
    },
    {
        "docket": "MYSTERIUM-NUC-PRIVATE-001",
        "title": "SEPARATE PRIVATE TRACK: SMALL MODULAR CIVILIAN ENERGY-ONLY MICRO-THERMAL CONTAINMENT AND PASSIVE DECAY-HEAT REJECTION SYSTEM",
        "short_desc": "STRICTLY SEPARATE PRIVATE NUCLEAR TRACK (Flagged for the Decision, Counsel Review, Atomic Energy Act & 35 USC 181 Screening - Not Mixed Into Any Other Packet)",
        "flag_note": "STRICTLY SEPARATE PRIVATE NUCLEAR TRACK: Not mixed into UNF-001, UNF-002, or MIL-001. Strictly civilian energy-only thermal containment and passive decay-heat rejection (zero weapons, zero enrichment, zero fissile-trigger disclosures). Flagged for the explicit decision and counsel/AEA/35 USC 181 review before any action. Nothing filed.",
        "abstract": "A strictly civilian energy-only small modular micro-thermal containment and passive decay-heat rejection architecture is disclosed in a separate private track. A sealed primary thermal core vessel resides inside concentric multi-barrier dry containment shells embedded within an earth-sheltered thermal sink. Passive natural-convection thermosiphon loops reject more than 100 percent of shutdown decay thermal load to the surrounding earth-sheltered sink without external AC power or operator intervention. Downstream thermal exchangers couple clean process heat to electrical generation below Carnot limits, earth-sheltered compute facilities, hybrid energy stores, and desalination flex loads. Safety interlock controllers are potted with continuous tamper detection and immediate key erasure.",
        "parts": [
            {
                "num": "PART I",
                "name": "Small Modular Civilian Energy-Only Micro-Thermal Multi-Barrier Containment and Passive Decay-Heat Rejection Architecture",
                "sim_id": "SIM-NUC-PRIVATE-01",
                "base_num": 3100,
                "earlier": "Earlier #43 / MS-39 and 12-nuclear-energy-only-review civilian energy-only concepts; strictly separated from all open, unfiled, and military packets per the harm-prevention rule.",
                "figs": [
                    ("FIG. 1", "Multi-Barrier Civilian Micro-Thermal Containment & Passive Decay-Heat Loop", [
                        (3100, "Civilian Micro-Thermal Primary Vessel", 210, 580, 200, 55),
                        (3102, "Concentric Multi-Barrier Dry Containment", 210, 460, 200, 55),
                        (3104, "Passive Natural-Convection Decay Loop", 100, 330, 195, 55),
                        (3106, "Earth-Sheltered Ultimate Thermal Sink", 330, 330, 195, 55),
                        (3108, "Secondary Clean Power & Desalination Bus", 210, 200, 200, 55),
                    ], [(3100,3102),(3102,3104),(3104,3106),(3102,3108)]),
                    ("FIG. 2", "Earth-Sheltered Facility & Flex-Load Thermal Coupling Schematic", [
                        (3110, "Sub-Grade Seismic Isolation Vault", 100, 540, 195, 55),
                        (3112, "Closed-Loop Intermediate Heat Exchanger", 330, 540, 195, 55),
                        (3114, "Hybrid Battery/Capacitor Grid Buffer", 100, 390, 195, 55),
                        (3116, "Desalination & Compute Waste-Heat Load", 330, 390, 195, 55),
                        (3118, "Fail-Safe Passive Shutdown Interlock", 215, 240, 200, 55),
                    ], [(3110,3112),(3112,3114),(3112,3116),(3118,3110),(3118,3112)]),
                ],
                "body": "A small modular civilian energy-only micro-thermal architecture emphasizes inherent passive safety and underground containment. Civilian micro-thermal primary vessel (3100) sits inside concentric multi-barrier dry containment (3102) housed within sub-grade seismic isolation vault (3110). During normal operation, closed-loop intermediate heat exchanger (3112) transfers clean thermal energy to secondary clean power and desalination bus (3108), serving hybrid battery/capacitor grid buffer (3114) and desalination and compute waste-heat load (3116) strictly below Carnot thermal efficiency limits. Upon any loss of off-site power or trip of fail-safe passive shutdown interlock (3118), passive natural-convection decay loop (3104) rejects greater than 100 percent of shutdown decay heat continuously into earth-sheltered ultimate thermal sink (3106) with zero moving pumps required."
            },
        ],
        "tamper_base": 3200,
    },
]

def draw_arrow(c, x1, y1, x2, y2):
    c.line(x1, y1, x2, y2)
    # small arrowhead
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    L = 7
    c.line(x2, y2, x2 - L * math.cos(ang - 0.4), y2 - L * math.sin(ang - 0.4))
    c.line(x2, y2, x2 - L * math.cos(ang + 0.4), y2 - L * math.sin(ang + 0.4))

def build_packet(pkt):
    docket = pkt["docket"]
    pdir = f"{OUT}/{docket}"
    os.makedirs(f"{pdir}/src", exist_ok=True)
    tb = pkt["tamper_base"]

    # Add mandatory tamper-protection figure to every packet
    tamper_fig = (
        f"FIG. {sum(len(p['figs']) for p in pkt['parts']) + 1}",
        "Mandatory Potted Tamper-Protection & Immediate Key-Erase Architecture",
        [
            (tb, "Protected Hardware Controller Enclosure", 210, 560, 200, 55),
            (tb+2, "Opaque Encapsulating Potting Compound", 210, 440, 200, 55),
            (tb+4, "Continuous Conductive/Optical Tamper Mesh", 100, 310, 195, 55),
            (tb+6, "Non-Volatile Cryptographic Key Store", 330, 310, 195, 55),
            (tb+8, "Zero-Latency Hardware Key-Erase Circuit", 210, 180, 200, 55),
        ],
        [(tb, tb+2), (tb+2, tb+4), (tb+2, tb+6), (tb+4, tb+8), (tb+8, tb+6)],
    )

    all_figs = []
    numeral_map = {}
    for part in pkt["parts"]:
        for f in part["figs"]:
            all_figs.append((part["num"], f))
            for num, label, *_ in f[2]:
                numeral_map[num] = (label, f[0], part["num"])
    all_figs.append(("TAMPER", tamper_fig))
    for num, label, *_ in tamper_fig[2]:
        numeral_map[num] = (label, tamper_fig[0], "MANDATORY TAMPER")

    # 1. BUILD BLACK-AND-WHITE USPTO DRAWINGS PDF
    draw_pdf = f"{pdir}/02-{docket}-DRAWINGS.pdf"
    c = canvas.Canvas(draw_pdf, pagesize=letter)
    total_sheets = len(all_figs)
    drawn_numerals = set()
    for s_idx, (pnum, (figname, figtitle, boxes, edges)) in enumerate(all_figs, 1):
        c.setStrokeColor(colors.black)
        c.setFillColor(colors.black)
        # USPTO sheet number centered at top margin
        c.setFont("Helvetica-Bold", 11)
        c.drawCentredString(letter[0] / 2.0, letter[1] - 42, f"{s_idx}/{total_sheets}")
        # Clean inner frame within USPTO margins (left 72, right 54, top 72, bottom 54)
        c.setLineWidth(0.75)
        c.rect(72, 60, letter[0] - 126, letter[1] - 132)
        # Figure label at bottom inside frame
        c.setFont("Helvetica-Bold", 12)
        c.drawCentredString(letter[0] / 2.0, 78, figname)
        c.setFont("Helvetica", 9.5)
        c.drawCentredString(letter[0] / 2.0, 96, figtitle[:82])

        centers = {}
        c.setLineWidth(1.2)
        for num, label, x, y, w, h in boxes:
            drawn_numerals.add(num)
            c.rect(x, y, w, h)
            # Numeral in bold box corner + lead line
            c.setFont("Helvetica-Bold", 10)
            c.drawString(x + 6, y + h - 14, str(num))
            # Split label cleanly onto up to 2 lines
            c.setFont("Helvetica", 8.5)
            words = label.split()
            mid = len(words) // 2
            l1 = " ".join(words[:mid]) if len(label) > 22 else label
            l2 = " ".join(words[mid:]) if len(label) > 22 else ""
            c.drawCentredString(x + w / 2.0, y + 22 if l2 else y + 16, l1[:34])
            if l2:
                c.drawCentredString(x + w / 2.0, y + 10, l2[:34])
            centers[num] = (x + w / 2.0, y + h / 2.0, x, y, w, h)

        c.setLineWidth(1.0)
        for a, b in edges:
            ax, ay, _, _, _, ah = centers[a]
            bx, by, _, _, _, bh = centers[b]
            if abs(ay - by) > 40:
                sy = ay - ah / 2.0 if by < ay else ay + ah / 2.0
                ey = by + bh / 2.0 if by < ay else by - bh / 2.0
                draw_arrow(c, ax, sy, bx, ey)
            else:
                sx = ax + centers[a][4] / 2.0 if bx > ax else ax - centers[a][4] / 2.0
                ex = bx - centers[b][4] / 2.0 if bx > ax else bx + centers[b][4] / 2.0
                draw_arrow(c, sx, ay, ex, by)
        c.showPage()
    c.save()

    # 2. BUILD SPECIFICATION MD + PDF (ZERO CLAIMS, 100% MATCHED NUMERALS, STEP-BY-STEP ASSEMBLY)
    spec_md = [
        f"# {pkt['title']}",
        "",
        f"Attorney Docket Number: {docket}",
        "",
        "Customer Number: REDACTED_CUSTOMER_NUMBER",
        "Entity Status: Micro Entity (Gross Income Basis)",
        "Application Type: U.S. Provisional Patent Application under 35 U.S.C. 111(b) (No Claims Included in Provisional Filing)",
        "",
        "## 1. CROSS-REFERENCE AND STANDALONE MODULAR ORGANIZATION",
        "This provisional application discloses standalone modular hardware systems that operate independently or in combination with cross-system architectural tie-ins. Every module may be practiced alone using commercial off-the-shelf components (Stage 0) or integrated across staged hardware generations (Stages 1 through 3). All operational modes remain selectable (Modes C, M, and P). Numeric performance indicators below are labeled [PUBLISHED], [MODELED], [DERIVED], [ASSUMED], or [NOMINAL] and reflect first-order physical models requiring prototype bench testing.",
        "",
        "## 2. BRIEF DESCRIPTION OF THE DRAWINGS",
    ]
    for s_idx, (pnum, (figname, figtitle, boxes, _)) in enumerate(all_figs, 1):
        nums_str = ", ".join(str(b[0]) for b in boxes)
        spec_md.append(f"- **{figname} (Sheet {s_idx}/{total_sheets}):** {figtitle} (reference numerals {nums_str}).")

    spec_md += ["", "## 3. DETAILED DESCRIPTION OF MODULAR INVENTIONS", ""]
    for part in pkt["parts"]:
        sid = part["sim_id"]
        sdata = S4["physics_sims"][sid]
        spec_md.append(f"### {part['num']} - {part['name']}")
        spec_md.append(part["body"])
        spec_md.append("")
        spec_md.append(f"**First-Order Physical Model ({sid}, Worst / Middle / Best [MODELED]):**")
        spec_md.append(f"- Physical Bound: {sdata['bound']}.")
        for case in ["worst", "middle", "best"]:
            spec_md.append(f"- {case.upper()} [MODELED]: {json.dumps(sdata['results'][case])}")
        spec_md.append("")
        spec_md.append(f"**Earlier Versions Archive ({part['num']}):** {part['earlier']}")
        spec_md.append("")

    spec_md += [
        "## 4. CROSS-SYSTEM ARCHITECTURAL TIE-INS AND CONTROL LAYER",
        "Each standalone modular part interconnects via standardized mechanical latches, thermal manifolds, optical links, and deterministic supervisory control scheduling. Software and firmware scheduling improves resource utilization strictly below physical hardware bus and thermal-rejection boundaries; no over-unity energy generation or perpetual-motion behavior is claimed. Unused thermal, kinetic, or optical returns are recaptured and routed through staged storage buffers with conversion and storage losses accounted for at every step.",
        "",
        "## 5. MANDATORY TAMPER PROTECTION",
        f"Tamper protection is mandatory on all critical controllers, electronics, and equipment of this application. Each protected hardware controller enclosure ({tb}) is encapsulated in opaque encapsulating potting compound ({tb+2}) surrounded by continuous conductive or optical tamper mesh ({tb+4}). Upon detection of mechanical opening, drilling, probing, or solvent breach, zero-latency hardware key-erase circuit ({tb+8}) immediately zeroizes non-volatile cryptographic key store ({tb+6}), rendering extracted hardware unusable until authorized owner re-provisioning.",
        "",
        "## 6. UNIFIED PARTS AND REFERENCE-NUMERAL LIST (BI-DIRECTIONALLY MATCHED TO DRAWINGS)",
        "| Reference Numeral | Component Name | Figure | Module |",
        "|---|---|---|---|",
    ]
    for num in sorted(numeral_map.keys()):
        lbl, fig, mod = numeral_map[num]
        spec_md.append(f"| {num} | {lbl} | {fig} | {mod} |")

    spec_md += [
        "",
        "## 7. UNIFIED STEP-BY-STEP ASSEMBLY SEQUENCE",
    ]
    step_i = 1
    for part in pkt["parts"]:
        nums = [b[0] for f in part["figs"] for b in f[2]]
        spec_md.append(f"{step_i}. **{part['num']} Sub-Assembly:** Inspect and fabricate or procure structural, fluidic, optical, and electronic elements ({', '.join(str(x) for x in nums)}). Verify dimensional tolerances, pressure/vacuum ratings, and electrical insulation prior to integration.")
        step_i += 1
        spec_md.append(f"{step_i}. **{part['num']} Functional Integration:** Couple primary and fallback paths, sensors, and thermal interfaces shown in {', '.join(f[0] for f in part['figs'])}, confirming selectable Mode C, M, and P transitions and fail-safe rest states.")
        step_i += 1
    spec_md.append(f"{step_i}. **Mandatory Tamper-Protection Encapsulation:** Mount all control electronics and non-volatile cryptographic key store ({tb+6}) inside protected hardware controller enclosure ({tb}), wrap with continuous conductive/optical tamper mesh ({tb+4}), wire zero-latency hardware key-erase circuit ({tb+8}), fill with opaque encapsulating potting compound ({tb+2}), cure, and verify zeroize-on-breach test.")
    step_i += 1
    spec_md.append(f"{step_i}. **Final System Verification:** Execute end-to-end bench verification across worst, middle, and best operating envelopes prior to field deployment.")

    spec_md += [
        "",
        "## 8. ABSTRACT",
        pkt["abstract"],
    ]

    spec_md_text = "\n".join(spec_md) + "\n"
    open(f"{pdir}/01-{docket}-SPECIFICATION.md", "w").write(spec_md_text)

    # Render Specification PDF cleanly with ReportLab
    spec_pdf = f"{pdir}/01-{docket}-SPECIFICATION.pdf"
    doc = SimpleDocTemplate(spec_pdf, pagesize=letter, leftMargin=72, rightMargin=72, topMargin=72, bottomMargin=72)
    styles = getSampleStyleSheet()
    st_title = ParagraphStyle("SpecTitle", parent=styles["Heading1"], fontSize=12, leading=15, spaceAfter=8)
    st_h2 = ParagraphStyle("SpecH2", parent=styles["Heading2"], fontSize=10.5, leading=13, spaceBefore=10, spaceAfter=4)
    st_h3 = ParagraphStyle("SpecH3", parent=styles["Heading3"], fontSize=9.5, leading=12, spaceBefore=8, spaceAfter=3)
    st_body = ParagraphStyle("SpecBody", parent=styles["BodyText"], fontSize=9.5, leading=13, spaceAfter=5)

    story = []
    para_num = 1
    for line in spec_md:
        if not line.strip():
            continue
        if line.startswith("# "):
            story.append(Paragraph(line[2:], st_title))
        elif line.startswith("## "):
            story.append(Paragraph(line[3:], st_h2))
        elif line.startswith("### "):
            story.append(Paragraph(line[4:], st_h3))
        elif line.startswith("| "):
            continue
        else:
            clean = line.replace("**", "")
            story.append(Paragraph(f"[{para_num:04d}] {clean}", st_body))
            para_num += 1

    # Add crisp Parts Table into Specification PDF
    story.append(Spacer(1, 6))
    story.append(Paragraph("REFERENCE-NUMERAL PARTS TABLE (100% MATCHED TO DRAWINGS)", st_h2))
    pt_data = [["Numeral", "Component Name", "Figure", "Module"]]
    for num in sorted(numeral_map.keys()):
        lbl, fig, mod = numeral_map[num]
        pt_data.append([str(num), lbl, fig, mod])
    pt = Table(pt_data, colWidths=[52, 235, 58, 120], repeatRows=1)
    pt.setStyle(TableStyle([
        ("FONTSIZE", (0,0), (-1,-1), 8),
        ("GRID", (0,0), (-1,-1), 0.4, colors.black),
        ("BACKGROUND", (0,0), (-1,0), colors.lightgrey),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ]))
    story.append(pt)
    doc.build(story)

    # Verify page counts
    d_spec = pymupdf.open(spec_pdf)
    d_draw = pymupdf.open(draw_pdf)
    spec_pages = len(d_spec)
    draw_pages = len(d_draw)
    total_sheets_filing = spec_pages + draw_pages
    assert total_sheets_filing <= 100, f"{docket} exceeded 100 sheets: {total_sheets_filing}"

    # Verify 100% bi-directional numeral match between Drawings and Spec
    spec_text_full = "\n".join(pg.get_text() for pg in d_spec)
    draw_text_full = "\n".join(pg.get_text() for pg in d_draw)
    table_numerals = set(numeral_map.keys())
    assert table_numerals == drawn_numerals, f"Numeral mismatch in {docket}"
    for num in table_numerals:
        assert str(num) in spec_text_full, f"Numeral {num} missing from spec PDF in {docket}"
        assert str(num) in draw_text_full, f"Numeral {num} missing from draw PDF in {docket}"

    # 3. UNSIGNED PTO/SB/15A (blank micro-entity form for project to sign)
    sb15a_out = f"{pdir}/03-{docket}-PTO-SB-15A-UNSIGNED.pdf"
    shutil.copy2(SB15A_TPL, sb15a_out)

    # 4. UNSIGNED PRE-FILLED PTO/SB/16 (signature & date strictly left blank for project)
    sb16_out = f"{pdir}/04-{docket}-PTO-SB-16-UNSIGNED.pdf"
    sb16 = pymupdf.open(SB16_TPL)
    TEXT_SB16 = {
        "Given Name first and middle if anyRow1": "project A.",
        "Family Name or SurnameRow1": "project",
        "Residence City and either State or Foreign CountryRow1": "California",
        "CORRESPONDENCE ADDRESS": "REDACTED_CUSTOMER_NUMBER",
        "Firm or Individual Name": "the project",
        "Address": "[REDACTED]",
        "City": "REDACTED",
        "State": "CA",
        "zip code": "[REDACTED]",
        "Country": "US",
        "Telephone_2": "[REDACTED]",
        "Email_2": "email-placeholder@example.invalid",
        "TYPED OR PRINTED NAME": "the project",
        "TELEPHONE": "[REDACTED]",
        "TITLE OF THE INVENTION 500 characters maxRow1": pkt["title"][:495],
        "DOCKET NUMBER": docket,
        "Number of Pages": str(spec_pages),
        "Number of Sheets": str(draw_pages),
    }
    CHECKS_SB16 = {"The address corresponding to Customer Number", "Drawings", "Specification eg description of the invention", "ME"}
    for page in sb16:
        for w in page.widgets():
            fn = w.field_name
            if fn in TEXT_SB16:
                w.field_value = TEXT_SB16[fn]
                w.update()
            elif fn in CHECKS_SB16:
                w.field_value = True
                w.update()
    sb16.save(sb16_out)
    sb16.close()

    # 5. PRIVATE COUNSEL CLAIMS DRAFT (NOT FOR UPLOAD)
    cl_lines = [
        f"# PRIVATE COUNSEL CLAIMS DRAFT - {docket}",
        "",
        "STRICTLY PRIVATE FOR COUNSEL AND LATER NONPROVISIONAL CONVERSION. DO NOT UPLOAD WITH PROVISIONAL APPLICATION.",
        f"Title: {pkt['title']}",
        "",
    ]
    c_num = 1
    for part in pkt["parts"]:
        nums = sorted([b[0] for f in part["figs"] for b in f[2]])
        cl_lines.append(f"{c_num}. ({part['num']} Independent) A modular hardware system comprising elements ({', '.join(str(x) for x in nums)}), configured to operate in selectable Modes C, M, and P with mandatory potted tamper protection ({tb}-{tb+8}) providing immediate key zeroization upon physical breach.")
        c_num += 1
        cl_lines.append(f"{c_num}. ({part['num']} Dependent) The modular hardware system of claim {c_num-1}, further comprising cross-system thermal, optical, or mechanical tie-in interfaces and supervisory scheduling bounded strictly within physical throughput and thermodynamic limits.")
        c_num += 1
    cl_lines.append(f"{c_num}. (Method Independent) A method of assembling and verifying the modular hardware system of claims 1 through {c_num-1}, comprising fabricating structural and active sub-assemblies, validating selectable operational modes, encapsulating control electronics and cryptographic key storage in opaque potting compound surrounded by a continuous tamper mesh wired to a key-erase circuit, and completing worst, middle, and best bench verification.")
    open(f"{OUT}/private-claims/PRIVATE-CLAIMS-{docket}.md", "w").write("\n".join(cl_lines) + "\n")

    # 6. FILING CHECKLIST & SHEET/FEE VERIFICATION
    fc_lines = [
        f"# FILING CHECKLIST AND REVIEW GUIDE - {docket}",
        "",
        f"- **Docket:** {docket}",
        f"- **Title:** {pkt['title']}",
        f"- **Status:** Prepared for the project review ONLY. Nothing filed, signed, submitted, uploaded, paid, or sent.",
        f"- **Review / Policy Flag:** {pkt['flag_note']}",
        f"- **Specification PDF:** 01-{docket}-SPECIFICATION.pdf ({spec_pages} pages, 0 claims inside)",
        f"- **Drawings PDF:** 02-{docket}-DRAWINGS.pdf ({draw_pages} sheets, {len(all_figs)} figures, black-and-white line drawings)",
        f"- **Total Sheet Count:** {total_sheets_filing} sheets (<= 100 sheets -> **$65.00 Micro Entity fee**, $0 size surcharge)",
        f"- **Unsigned Forms Included:** 03-{docket}-PTO-SB-15A-UNSIGNED.pdf and 04-{docket}-PTO-SB-16-UNSIGNED.pdf (project fills signature and date the owner)",
        f"- **Bi-Directional Numeral Match:** {len(table_numerals)}/{len(drawn_numerals)} (100% matched both ways, 0 orphan numerals)",
        f"- **Private Counsel Files (DO NOT UPLOAD):** private-claims/PRIVATE-CLAIMS-{docket}.md and prior-patents-and-art/PRIOR-PATENT-AND-PRIOR-ART-{docket}.md",
    ]
    open(f"{pdir}/00-{docket}-FILING-CHECKLIST.md", "w").write("\n".join(fc_lines) + "\n")

    return {
        "docket": docket,
        "spec_pages": spec_pages,
        "draw_pages": draw_pages,
        "total_sheets": total_sheets_filing,
        "micro_fee_usd": 65,
        "figures": len(all_figs),
        "numerals": len(table_numerals),
    }

results = [build_packet(p) for p in PACKETS]
print("BUILT ALL 4 PACKETS:")
for r in results:
    print(" ", json.dumps(r))

# 7. AUTOMATED QUALITY AUDIT: FORBIDDEN WORDS, EM/EN DASHES, TURN TAGS, BRAND NAMES, PERMISSIONS
FORBIDDEN_WORDS = [
    r"ok", r"okay", r"cleared", r"file-ready",
    r"covered", r"nothing is missing", r"at the ceiling"
]
DASH_RE = re.compile("[—–]")
SPEC_TAG_RE = re.compile(r"(td{4}u|td{4}s|PICKd+|HSYLCTL1|HUNFd+|HMILd+|HNUCd+)")

violations = []
for root, dirs, files in os.walk(OUT):
    for fn in files:
        if not fn.endswith((".md", ".csv")):
            continue
        fp = os.path.join(root, fn)
        txt = open(fp, errors="ignore").read()
        if DASH_RE.search(txt):
            violations.append(f"EM/EN DASH in {fp}")
        for pat in FORBIDDEN_WORDS:
            if re.search(pat, txt, re.I):
                violations.append(f"FORBIDDEN WORD {pat} in {fp}")
        if fn.endswith("-SPECIFICATION.md"):
            if SPEC_TAG_RE.search(txt):
                violations.append(f"INTERNAL TAG in spec {fp}: {SPEC_TAG_RE.findall(txt)}")

print("AUDIT VIOLATIONS:", len(violations))
for v in violations[:20]:
    print("  VIOLATION:", v)

# 8. WRITE SNAPSHOT TARBALL + SHA256
snap_path = f"{OUT}/SNAPSHOT-UNFILED-SEALED-NONSECRET-2026-12-20.tgz"
with tarfile.open(snap_path, "w:gz") as tar:
    for item in sorted(os.listdir(OUT)):
        if item.startswith("SNAPSHOT-"):
            continue
        tar.add(os.path.join(OUT, item), arcname=item)
h = hashlib.sha256(open(snap_path, "rb").read()).hexdigest()
open(snap_path + ".sha256", "w").write(f"{h}  SNAPSHOT-UNFILED-SEALED-NONSECRET-2026-12-20.tgz\n")
print("SNAPSHOT SHA256:", h)
