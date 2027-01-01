

## Addendum (2026-12-20, Sunday choices): Real Prior-Patent and Prior-Art Search for Selected Add-On Embodiments HM-C2 to HM-C7 (Part XII-C, FIG. 22)

Search date:. Search method: web search of granted patents, published patent applications, and non-patent literature using general technical terms only. Each patent below was opened on its patent page (Google Patents) or official USPTO PDF and its title and abstract were read; each non-patent item was opened at the listed link or confirmed through its publisher record. Google Patents sometimes returned HTTP 503 or 429 on repeat requests; retries succeeded for the documents listed. Private review file; not part of the filing upload. This is a search record, not a patentability opinion.

### HM-C2: Dual-wavelength atmospheric compensation pair (2200)

Part A: Prior patents and published patent applications

| # | Number | Title | Link | Difference from HelioMesh HM-C2 |
|---|---|---|---|---|
| 1 | US20100276547A1 | Systems for solar power beaming from space | https://patents.google.com/patent/US20100276547A1/en | Uses several LEO laser stations and several ground receivers so beaming can continue when some receivers have bad weather. Differs: site choice from general weather, not a co-propagating low-power probe wavelength (1064 nm or 1310 nm) measured in real time to compute cloud optical depth, and no switch to microwave fallback. |
| 2 | US20240067366A1 | Ground to space laser power delivery method and system | https://patents.google.com/patent/US20240067366A1/en | Ground stations beam laser power up to satellites; sites are chosen partly by average cloud cover. Differs: upward delivery; no dual-wavelength probe pair and no real-time optical-depth switching between alternate ground hubs or microwave fallback. |
| 3 | CN121036371A | UAV wireless power supply method and system based on multi-band laser and intelligent tracking and aiming | https://patents.google.com/patent/CN121036371A/en | Picks 1064 nm or 1550 nm for the power laser depending on distance to a drone. Differs: the wavelengths are alternative power beams, not a low-power probe sent together with a 1550 nm power beam; no cloud optical depth processor and no orbital or ground-hub routing. |
| 4 | CN121308386A | Adaptive optics system for wireless laser power transfer and its application method | https://patents.google.com/patent/CN121308386A/en | A beacon at the receiver photovoltaic array feeds back turbulence data so the transmitter corrects wavefront phase. Differs: corrects turbulence; does not measure cloud optical depth to reroute to another hub or to microwave fallback. |
| 5 | US12066549B1 | Same-path and synchronous detection system and method for atmosphere data | https://patents.google.com/patent/US12066549B1/en | Sends several laser wavelengths along the same path at the same time and reads the echoes to measure atmospheric data. Differs: an atmospheric lidar instrument; no power beam, no space power network, and no delivery switching. |
| 6 | CN104034700B | Method of measuring atmospheric laser transmittance | https://patents.google.com/patent/CN104034700B/en | Derives laser atmospheric transmittance from solar radiometer readings. Differs: a measurement method only; no co-propagating probe with a power beam and no routing action. |

Part B: Non-patent literature

| # | Source | Link | Difference |
|---|---|---|---|
| 1 | NASA NTRS 19820048833, Meteorological effects on laser propagation for power transmission | https://ntrs.nasa.gov/search.jsp?R=19820048833 | Studies wavelength windows, site elevation and vertical paths to reduce atmospheric loss of laser power from solar power satellites. Differs: design guidance; no real-time probe measurement driving hub or microwave switching. |
| 2 | NASA NTRS 19810004049, Satellite Power System (SPS) laser studies, Volume 2: Meteorological effects on laser beam propagation | https://ntrs.nasa.gov/citations/19810004049 | Uses statistical weather data to estimate laser power availability at selected sites. Differs: planning statistics; no co-propagating probe or fallback switching. |
| 3 | Kim, McArthur and Korevaar, Comparison of laser beam propagation at 785 nm and 1550 nm in fog and haze for optical wireless communications, SPIE Proc. 4176 (2001) | https://doi.org/10.1117/12.417512 | Compares attenuation of two wavelengths in fog and haze for communications. Differs: link study; no space power delivery or rerouting. |
| 4 | arXiv 2612.26836, Aperture Versus Site Diversity in Optical Ground Segments for LEO Satellite Downlinks | https://arxiv.org/abs/2612.26836 | Compares one large 1550 nm ground station with networks of small stations for cloud tolerance. Differs: communications downlinks; no probe-measured optical depth and no microwave fallback. |
| 5 | NASA/TM-2015-218726, Beamed-Energy Propulsion: Considerations for Beaming High Energy-Density Electromagnetic Waves Through the Atmosphere | https://ntrs.nasa.gov/api/citations/20150010986/downloads/20150010986.pdf | Compares atmospheric effects on optical and millimeter-wave beams. Differs: propagation analysis; no dual-wavelength probe and switching system. |

### HM-C3: Metamaterial reconfigurable-surface ground concentrator (2220)

Part A: Prior patents and published patent applications

| # | Number | Title | Link | Difference from HelioMesh HM-C3 |
|---|---|---|---|---|
| 1 | US11404917B2 | Metamaterial reflectors for radio-frequency wireless power transfer | https://patents.google.com/patent/US11404917B2/en | A controller applies phase shifts to metamaterial elements so reflected power arrives in phase at a receiver. Differs: reflects the main beam to small IoT receivers; not passive tiles around the edges of a space-power rectenna that recapture sidelobe and edge spill, and not tied to a perimeter safety interlock. |
| 2 | US12294423B2 | Multi-functional reconfigurable intelligence surface integrating signal reflection, refraction and amplification and energy harvesting | https://patents.google.com/patent/US12294423B2/en | One surface reflects, refracts or amplifies signals and harvests energy for communications coverage. Differs: communications surface; no spill recapture path onto a rectenna array of a ground receiver hub. |
| 3 | US20250300339A1 | Self-powered reconfigurable intelligent surfaces utilizing radio frequency energy harvesting | https://patents.google.com/patent/US20250300339A1/en | Each surface element couples a small part of the incident wave to power itself while reflecting the rest. Differs: self-powering for communications; not edge tiles that steer spilled power back onto a rectenna. |
| 4 | WO2025255412A1 | Transmitarrays for wireless power transfer | https://patents.google.com/patent/WO2025255412A1/en | A passive wireless power relay receives an RF beam from a solar-powered transmitter and re-transmits it with phase shifts. Differs: a relay between transmitter and receiver; not ground tiles around a rectenna perimeter recovering spill. |
| 5 | US12381319B2 | System and method for long-range wireless power transfer | https://patents.google.com/patent/US12381319B2/en | A transmitting antenna sends a collimated beam to a rectifying antenna. Differs: no metamaterial or reconfigurable edge tiles and no spill recapture. |

Part B: Non-patent literature

| # | Source | Link | Difference |
|---|---|---|---|
| 1 | arXiv 2106.11805, Reconfigurable Intelligent Surface-Aided Wireless Power Transfer Systems: Analysis and Implementation | https://arxiv.org/html/2106.11805v2 | Analyzes and prototypes RIS-aided RF power transfer. Differs: focuses the main beam; does not describe passive edge tiles recapturing sidelobe spill around a space-power rectenna. |

### HM-C4: Lunar permanently shadowed crater rim passive relay tower (2240)

Part A: Prior patents and published patent applications

| # | Number | Title | Link | Difference from HelioMesh HM-C4 |
|---|---|---|---|---|
| 1 | US10989443B1 | Systems and methods for obtaining energy in shadowed regions | https://patents.google.com/patent/US10989443B1/en | Reflectors on supports, including towers, direct sunlight into permanently shadowed lunar craters. Differs: redirects sunlight; not a passive mirror tower on a sunlit rim that receives a power beam from a lunar-orbiting father hub and redirects it to a crater floor receiver. |
| 2 | US20210333019A1 | Systems and methods for obtaining energy in shadowed regions | https://patents.google.com/patent/US20210333019A1/en | Published application of the same sunlight reflector family. Differs: same as above. |
| 3 | US20250321025A1 | Systems and methods for obtaining energy in shadowed regions | https://patents.google.com/patent/US20250321025A1/en | Later publication of the same family. Differs: same as above. |
| 4 | CN104199170B | Light energy directional transmission device for the lunar polar light and dark boundary | https://patents.google.com/patent/CN104199170B/en | A mobile platform with two adjustable reflectors sends sunlight across the lunar polar terminator. Differs: sunlight on a rover-like platform; no orbital power beam, no fixed rim relay tower, and no crater floor receiver of a power network. |

Part B: Non-patent literature

| # | Source | Link | Difference |
|---|---|---|---|
| 1 | NASA NIAC Phase II Final Report 2018, Transformers for Lunar Extreme Environments (NTRS 20180007435) | https://ntrs.nasa.gov/api/citations/20180007435/downloads/20180007435.pdf?attachment=true | Places reflecting units on a crater rim, raised on towers, to redirect sunlight into Shackleton Crater. Differs: sunlight reflectors; no beam from a lunar-orbiting father hub. |
| 2 | Landis, Laser Power Beaming for Lunar Polar Exploration (NTRS 20205005063) | https://ntrs.nasa.gov/api/citations/20205005063/downloads/Lunar-laser_beaming-AIAA_Paper%20Complete.pdf | Beams laser power from a source on the lit crater rim down to a rover in the shadowed region. Differs: an active rim laser source; not a passive relay of an orbital beam. |
| 3 | NASA NTRS 20230018523, Power Beaming From Lunar Orbit to Small Lunar Science Assets | https://ntrs.nasa.gov/api/citations/20230018523/downloads/Power%20Beaming%20From%20Lunar%20Orbit%20Final%20version.pdf | An orbiting spacecraft beams power to lunar surface assets. Differs: direct orbital delivery; no passive rim relay tower. |
| 4 | NASA NTRS 20240004427, Design Study of Surface to Surface Laser Power Beaming on the Moon | https://ntrs.nasa.gov/citations/20240004427 | Raises a laser on a mast to reach users up to 10 km away across the lunar surface. Differs: active surface laser; no orbital beam relay into a shadowed crater. |

### HM-C5: Automated ground perimeter millimeter-wave wildlife and airspace defocus curtain (2260)

Part A: Prior patents and published patent applications

| # | Number | Title | Link | Difference from HelioMesh HM-C5 |
|---|---|---|---|---|
| 1 | US4187506A | Microwave power transmission beam safety system | https://patents.google.com/patent/US4187506A/en | Detects an object entering a microwave power beam from changes in received, reflected and scattered power patterns, then reshapes, dims or douses the beam. Differs: senses the beam's own power patterns; no upward-looking millimeter-wave radar plus thermal curtain around the ground receiver perimeter, and no predicted intrusion with sub-millisecond phase-defocus. |
| 2 | US11209570B2 | Multi-layered safety system | https://patents.google.com/patent/US11209570B2/en | Several sensors at different distances detect objects near a high-flux power beam and stop the transmitter. Differs: stops the beam; no phase-defocus and refocus, and not a perimeter radar and thermal curtain of a space power ground hub. |
| 3 | US20200241165A1 | Multi-layered safety system | https://patents.google.com/patent/US20200241165A1/en | Published application of the same family. Differs: same as above. |
| 4 | US12401230B2 | Remote power safety system | https://patents.google.com/patent/US12401230B2/en | Guard emitters and detectors form a detection area around a laser power beam and step through safety modes. Differs: optical guard curtain for terrestrial laser beaming; no millimeter-wave radar and thermal fusion, and no phase-defocus. |
| 5 | US12379520B2 | Light curtain safety system | https://patents.google.com/patent/US12379520B2/en | Two emitter signals with different characteristics form a light curtain beside a power beam. Differs: light curtain; no radar and thermal perimeter sensing or beam defocus. |
| 6 | US20180136364A1 | Light curtain safety system | https://patents.google.com/patent/US20180136364A1/en | Published application of the same family. Differs: same as above. |
| 7 | US12306285B2 | Systems and methods for using one or more sensors to detect and classify objects in a keep-out zone of a wireless-power transmission field | https://patents.google.com/patent/US12306285B2/en | Classifies objects in a keep-out zone and withholds power while a sensitive object is present. Differs: short-range charging field; no ground beam corridor of an orbital power network. |
| 8 | US9983300B2 | Systems, methods, and apparatus for living object protection in wireless power transfer applications | https://patents.google.com/patent/US9983300B2/en | Radar transceivers detect objects near a wireless charging area and reduce or stop power. Differs: vehicle charging pads; no airspace curtain or phase-defocus. |
| 9 | US11159059B2 | Systems and methods for wireless power transmission | https://patents.google.com/patent/US11159059B2/en | A low-power guard beam to a retroreflector is monitored, and the power laser is interrupted when the return drops. Differs: guard-beam continuity interlock; no radar or thermal detection of birds and aircraft. |
| 10 | WO2025222245A1 | Interlock systems and methods for optical power beaming | https://patents.google.com/patent/WO2025222245A1/en | Detects obstacle intrusion into a constituent beam of an optical power beam and interlocks. Differs: intrusion sensed from the beam itself; no perimeter millimeter-wave radar and thermal curtain. |
| 11 | JP2002154497A | Photovoltaic satellite energy transmission protection system | https://patents.google.com/patent/JP2002154497A/en | Warning signal beams surround the energy beam from a solar power satellite so aircraft can detect and avoid it. Differs: warns the aircraft; does not detect intruders at the ground receiver and defocus the beam. |

Part B: Non-patent literature

| # | Source | Link | Difference |
|---|---|---|---|
| 1 | DOE/ER-0069, Environmental Assessment for the Satellite Power System Concept Development and Evaluation Program (1980) | https://nss.org/wp-content/uploads/SSP-DOE-Environmental-Assessment-For-The-Satellite-Power-System.pdf | Discusses possible effects of the microwave beam on birds in flight. Differs: environmental study; no detection and defocus system. |
| 2 | NASA TM-80355, Preliminary Environmental Assessment for the Satellite Power System, Volume 2 (1979) | https://ntrs.nasa.gov/api/citations/19790016265/downloads/19790016265.pdf | Environmental assessment of the satellite power system microwave link. Differs: assessment only; no perimeter radar and thermal defocus curtain. |
| 3 | Towards net zero: A technological review on the potential of space-based solar power and wireless power transmission (PMC11064435) | https://pmc.ncbi.nlm.nih.gov/articles/PMC11064435/ | Reviews space solar power and notes safety questions for birds and aircraft. Differs: review; no specific radar, thermal and defocus control system. |

### HM-C6: Counter-rotating magnetic-bearing flywheel orbital buffer (2280)

Part A: Prior patents and published patent applications

| # | Number | Title | Link | Difference from HelioMesh HM-C6 |
|---|---|---|---|---|
| 1 | US6113033A | Combined flywheel energy storage and attitude control apparatus for spacecraft | https://patents.google.com/patent/US6113033A/en | Gimbaled flywheels rotating in opposite directions, plus non-gimbaled counter-rotating flywheel pairs, store energy and control spacecraft attitude. Differs: combines storage with attitude control; not a buffer interface scheduled by a network control layer for 0.5 to 10 minute hand-offs in a space power relay chain. |
| 2 | US6019319A | Momentum wheel energy storage system using magnetic bearings | https://patents.google.com/patent/US6019319A/en | Magnetic-bearing momentum wheel stores solar energy on orbiting spacecraft and controls attitude. Differs: single wheel with attitude role; no counter-rotating pair used only as a hand-off buffer. |
| 3 | US8368271B2 | Magnetically suspended flywheel energy storage system with magnetic drive | https://patents.google.com/patent/US8368271B2/en | Magnetic bearings suspend a flywheel and a magnetic drive applies torque. Differs: general flywheel device; no spacecraft hand-off buffer role. |
| 4 | US6794777B1 | Robust minimal-loss flywheel systems | https://patents.google.com/patent/US6794777B1/en | Flywheel on magnetic bearings exchanges power with a DC bus through a motor/generator. Differs: terrestrial bus storage; no orbital relay hand-off scheduling. |
| 5 | EP1055278A4 | Flywheel battery system with active counter-rotating containment | https://patents.google.com/patent/EP1055278A4/en | An outer containment rotor counter-rotates around an inner rotor to balance gyroscopic forces. Differs: manages containment and gyroscopic force; not a network-scheduled orbital energy buffer. |
| 6 | EP1391383A1 | System and method for reducing mechanical disturbances from energy storage flywheels | https://patents.google.com/patent/EP1391383A1/en | Counter-rotating flywheels on a vehicle with control to counter disturbances. Differs: vehicle application; no spacecraft power relay hand-off. |

Part B: Non-patent literature

| # | Source | Link | Difference |
|---|---|---|---|
| 1 | NASA NTRS 20050205865, Flywheel Energy Storage System Designed for the International Space Station | https://ntrs.nasa.gov/citations/20050205865 | A two-flywheel system intended to replace a battery string on the ISS. Differs: station battery replacement for eclipse cycles; no short hand-off buffer scheduled by a relay network. |
| 2 | NASA/TM-2000-210209, The Electric Power System of the International Space Station, A Platform for Power Technology Development (NTRS 20000063506) | https://ntrs.nasa.gov/api/citations/20000063506/downloads/20000063506.pdf | Describes ISS power system technology development, including flywheels. Differs: station power; no counter-rotating hand-off buffer in a beaming chain. |

### HM-C7: Cross-constellation cryptographic power-docking billing ledger (2300)

Part A: Prior patents and published patent applications

| # | Number | Title | Link | Difference from HelioMesh HM-C7 |
|---|---|---|---|---|
| 1 | US20220343310A1 | Wireless powered transaction systems and methods | https://patents.google.com/patent/US20220343310A1/en | A blockchain application and two-part currency handle payments between wireless power buyers and suppliers. Differs: payment currency on Earth; no signed watt-hour telemetry receipts exchanged by both sides of an orbital docking or beamed power delivery across constellations. |
| 2 | US20250173698A1 | Wireless energy transaction systems and methods | https://patents.google.com/patent/US20250173698A1/en | Later publication of the same blockchain wireless power transaction family. Differs: same as above. |
| 3 | US20220029464A1 | Receiver device for facilitating transaction of energy wirelessly received by the receiver device | https://patents.google.com/patent/US20220029464A1/en | A receiver registers with a transmitter and handles transactions for received terahertz energy. Differs: receiver-side energy asset transactions; no docked third-party delivery with matching signed receipts held by each constellation. |
| 4 | WO2024118762A1 | Systems, methods, apparatuses, and devices for facilitating wireless energy transmissions | https://patents.google.com/patent/WO2024118762A1/en | Ground station sends terahertz energy to an orbiting space station. Differs: energy transmission path; no billing ledger of signed watt-hour receipts. |
| 5 | US20090106137A1 | Power transmitting device, power receiving device, authentication/billing proxy device, electrical charging system | https://patents.google.com/patent/US20090106137A1/en | Charges a portable device during contactless authentication, with an authentication and billing proxy. Differs: consumer device charging; no orbital docking or cross-constellation ledger. |
| 6 | US20230274345A1 | Distributed Energy Trading with Blockchain Settlement | https://patents.google.com/patent/US20230274345A1/en | Settles energy trades from IoT meter data on a blockchain. Differs: terrestrial grid trading; no spacecraft docking interface. |
| 7 | KR102163559B1 | System for multi-digital signature energy trading by applying energy wallet device | https://patents.google.com/patent/KR102163559B1/en | Uses a hardware wallet and multiple digital signatures for trades between distributed energy sources. Differs: terrestrial trading; no signed watt-hour receipts for orbital power delivery. |
| 8 | US20180130130A1 | Autonomous peer-to-peer energy networks operating on a blockchain | https://patents.google.com/patent/US20180130130A1/en | Logs metered energy data in a blockchain ledger. Differs: network energy optimization; no orbital delivery metering. |
| 9 | US12202631B2 | Servicing systems for on-orbit spacecrafts | https://patents.google.com/patent/US12202631B2/en | Servicing spacecraft captures and docks with client spacecraft. Differs: docking hardware; no power metering or billing ledger. |
| 10 | US20190135456A1 | Systems and methods for spacecraft reprovisioning | https://patents.google.com/patent/US20190135456A1/en | Reprovisioning units mate with a spacecraft through mechanical, thermal, data and electrical interfaces. Differs: servicing interfaces; no cryptographic billing of delivered watt-hours. |

Part B: Non-patent literature

| # | Source | Link | Difference |
|---|---|---|---|
| 1 | CONFERS, AIAA standards project proposal for Rendezvous and Proximity Operations and On-Orbit Servicing, Refueling (2021) | https://cdn.ymaws.com/satelliteconfers.org/resource/resmgr/confers_publications/confers-recommendations-for-.pdf | Proposes standards for rendezvous, servicing and refueling interfaces. Differs: interface standards; no signed watt-hour billing ledger across constellations. |

### Summary for HM-C2 to HM-C7

Each add-on has prior documents that share individual parts: weather-diverse laser ground stations and multi-wavelength atmospheric sensing (HM-C2), metamaterial and reconfigurable surfaces for wireless power (HM-C3), crater-rim sunlight reflectors and lunar laser beaming (HM-C4), power beam safety sensors and interlocks (HM-C5), counter-rotating and magnetic-bearing spacecraft flywheels (HM-C6), and blockchain or signed energy transactions and on-orbit servicing docks (HM-C7). None of the documents found combines these parts with the HelioMesh relay chain, Earth and Moon father hubs, ground receiver hubs, and Syldrun control as described in Part XII-C. This is a factual search record for counsel, not a patentability opinion.
