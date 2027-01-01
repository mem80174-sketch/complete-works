# DETECTOR-BUILD : dark-port oil + smoke rig with a MULTI-SENSE ring

Credit: the project, with the AI assistant review (project-tooling). Build in the order given in `../BUILD-ORDER.md`. Prices are typical retail ranges as of late 2026. They were **not** checked live this session, so confirm before buying.

## TIER-1 BOM (target under $300)
| item | purpose | approx. |
|---|---|---|
| 2 x small full-range speakers + 2-ch amp (TPA3116 class) | antiphase still point / dark port | $35 |
| Phone (owned) + clip macro lens | 240 fps video for lever, PIV, droplet | $10 |
| Class 2 laser pointer (1 mW or less) + white screen | oil optical lever | $8 |
| Small shaker or subwoofer cone + petri dish / 3D-printed tray | vibrated oil bath | $30 |
| 20 cSt silicone oil, 250 mL | oil channel | $20 |
| Incense sticks + LED light sheet (line laser, eye-safe) | smoke PIV | $15 |
| USB measurement mic or MEMS breakout + USB audio interface | dark-port mic, KNOWN-FAINT recovery | $45 |
| ESP32 dev board + SD card | synchronous logging | $12 |
| NOSE: MQ-2 + MQ-135 MOS sensors, SGP40 VOC + BME280 | smoke/VOC/humidity context | $30 |
| TONGUE: 2 stainless electrodes + AD5933 impedance board, pH strip/probe | oil/water impedance and pH context | $35 |
| SKIN: PVDF piezo film, 4 x NTC thermistors, capacitive pad (FDC1004 class) | vibration, heating, pressure context | $20 |
| Lazy-susan + camera ball head | orientation flip (0/90/180 deg, slow rotation) | $25 |
| Cardboard/foam draft shield | air currents | $5 |
| **Total** | | **~$290** |
| optional: GPS-PPS module (RIG-NETWORK) | ~1 us time stamps | $12-20 |

TIER-2 add-ons (outside the $300 core): 72 x 40 kHz transducers + Arduino/driver (TinyLev class, ~$70-90; per-element phase board ~$60-120), plywood echo box + foam (~$55-70), MEMS scan stage for the hologram map (~$40), sound-bullet chains (~$60), 100-1000 cSt oil cell for the inverted layer (~$20). TIER-3 (lab only): Penning trap, squeezed light, optical holographic interferometry table, positron-annihilation Bell test. These need licensed sources and an institution's safety rules.

## Build steps (TIER-1)
1. Mount the two speakers facing each other about 1 m apart. Feed the song to one and the inverted song to the other. Trim gain and delay with the mic at the midpoint until the 72 Hz tone shows its deepest null (expect about -30 dB in a room, about -43 dB in a damped corner).
2. Put the oil tray at the null. Aim the laser at about 45 deg onto the oil and catch the spot on a screen 2 m away. Film at 240 fps.
3. Light one incense stick upwind, behind the draft shield, and lay the LED line laser as a light sheet over the tray. Film for PIV (OpenPIV or PIVlab).
4. Arrange the MULTI-SENSE ring around the dark port: NOSE about 10 cm downwind of the smoke, TONGUE electrodes in the oil and a water dish, SKIN film under the tray, and thermistors on the speaker magnets, the tray and the air.
5. Log everything on the ESP32 with one clock. Every sample carries a millisecond timestamp, and an audio sync click at session start is recorded by the mic and the PVDF film to align the phone video and audio.
6. Each session: KNOWN-FAINT calibration first, then the randomized stimulus blocks (song, scrambled, non-antiphase, silence, ghost pass-through), then upright/inverted/90 deg.

## MULTI-SENSE ring (generic public sensor concepts)
| sense | sensors | baseline noise / drift (typical) | known confounds | logging |
|---|---|---|---|---|
| NOSE | MQ-2/MQ-135 MOS, SGP40 VOC index, BME280 | MOS: few % of reading, warm-up drift for hours, strong T/RH dependence; SGP40 index +/-~5 points; RH +/-3% | smoke plume drift, humidity, heater self-heating, door openings | ESP32 ADC 1 Hz + I2C, ms timestamps |
| TONGUE | AD5933 impedance (1-100 kHz), pH, conductivity as a zeta-potential proxy | impedance about 0.5-1% repeatability; electrode drift and polarization over minutes; pH +/-0.1 | temperature (~2%/K for conductivity), smoke deposition on the oil, evaporation, electrode fouling | I2C sweep every 10 s |
| SKIN | PVDF film (charge amp), NTC thermistors, capacitive pressure | PVDF: mV-level, pyroelectric drift; NTC +/-0.05 K resolution with slow drift; capacitive pad fF-level noise | transducer and speaker heating, airflow cooling, the song directly shaking the film | ADC at 1-5 kHz for PVDF, 1 Hz for thermistors |

Rule (prereg ADD4): a candidate needs >= 2 independent senses among oil, smoke, droplet and mic. NOSE, TONGUE and SKIN are context senses: they catch confounds such as heating, humidity and deposition, and cannot serve as the second sense on their own.

## Safety
Class 2 laser of 1 mW or less, and never at eyes. One incense stick only, in a ventilated room, with no other combustion. No lead water and no radioactive sources at home. Keep amp volumes moderate (under ~90 dB at your ears). Any high voltage for Millikan-in-node (tier 2) only with a current-limited supply under 1 mA and an enclosure. SF6 is not used (very high GWP).

## Add-ons (late)
| item | purpose | price |
|---|---|---|
| dummy rig: second tray + oil, $15 USB camera, contact mic, baffle | DUMMY-RIG common-mode subtraction | $40-70 |
| mineral oil 500 mL, distilled water, 1 mm glass beads, 1-2 mm aluminum balls, EPS beads, hollow glass microspheres | MATERIAL-SWAP | ~$45 |
| 1 mg pocket scale | weigh each bead (dominant systematic) | ~$25 |
| GPS-PPS module (optional) | RIG-NETWORK time stamps | $12-20 |
Lock-in needs no hardware: the ESP32 or the playback file switches the drive on a 13 s square or m-sequence schedule. The core tier-1 rig stays under $300; these add-ons are listed separately.

## Late add-ons : lunar control, heat layer, multi-echo, decay constancy, reveal, veto
| item | tier | price |
|---|---|---|
| shutter (servo + 3D-printed blade), 10 cm lens or gold-coated mirror/prism ('focusing optic'), thermopile/power meter, BH1750 | LUNAR + HEAT-LAYER | ~$60 |
| 1 W LED heat spot with constant-current driver; lycopodium/talc; mirror + LED + razor schlieren | HEAT-LAYER | ~$60-100 |
| MLX90614 pyrometer ($6-25) or MLX90640 array ($35-45); DIY self-mixing displacement reader (~$50-100) | HEAT-LAYER readers (tier 1) | ~$60-150 |
| HG-C1030 laser triangulation sensor | tier 2 | ~$430 |
| Chladni plate: aluminum 26 cm x 1.5 mm + tone generator, fine sand | still-point mapper | ~$30 |
| Al block 5 kg + foil shields + DIY integrating sphere + copper cavity + NanoVNA | MULTI-ECHO tier 1 | ~$150-250 |
| laser-diode Fabry-Perot cavity (R=99% mirrors, PZT) | MULTI-ECHO tier 2 | ~$300-800 |
| 1 kg KCl salt substitute (consumer), pancake Geiger counter, second counter as dummy | DECAY-CONSTANCY tier 1 | ~$100-250 |
| CosmicWatch muon detector | REVEAL | ~$100 |
| ESP32 + geophone/accelerometer + QMC5883 + BME280 + BH1750 + mains pickup | VETO-CHANNELS tier 1 | ~$50-150 |
| Raspberry Shake-class seismometer | VETO tier 2 | ~$400 (verify) |
Core tier-1 rig stays under $300; add-ons are separate. Only consumer-safe materials: KCl salt substitute is the only radioactive item.

## Late add-ons II 
| item | note | price |
|---|---|---|
| WATER-CHERENKOV: 30 cm tank, pure water, diffuse liner, 4 SiPM 6x6 mm + amplifier + 30 V bias | tier 1 (low voltage) | ~$150-250 |
| 2 inch PMT + ~1 kV supply, enclosed and interlocked | tier 2 | ~$300-600 |
| TWISTED-LIGHT: spiral phase plate or printed fork hologram or q-plate; 532 nm green laser (class 2/3R, eyewear) | tier 1-2 | ~$30-300 |
| SENSOR-BAND: InGaAs photodiode (1 mm) or thermopile for IR bins | tier 1 | ~$15-60 |
| HYDRAULIC-MAGNIFIER: bellows/diaphragm 20 cm2, glass capillary, degassed oil, reservoir | tier 1 | ~$40-80 |
Tier 4 (partner licensed lab): no home hardware and no sources; public files name the tests only.

## Late add-ons III : spin, helix, gold, light-atom, comb (home tier unless stated)
| item | note | price |
|---|---|---|
| SPIN: record player / small enclosed shielded turntable (<= 300 rpm tray; 600 rpm only sealed), accelerometer, mu-metal shield | tier 1 | ~$150-400 |
| SPIN-MAG samples: iron/steel, Al, Bi, pyrolytic graphite, PTFE, oil, talc; NdFeB checkerboard for graphite levitation | tier 1 | ~$100-250 |
| gyro-weight retest: sealed battery gyro unit + 0.1 mg balance + 3-axis accelerometer/magnetometer + dummy unit | tier 1-2 | ~$200-600 |
| EdH-HELIX: 0.5 mm iron wire helix pair (L/R), 25 um W fiber, drive coil, laser lever (1 m), mu-metal can, compensation coils | tier 2 | ~$300-700 |
| TIME-REVERSAL: plywood/acrylic box, 4-8 speakers + mics, audio interface | tier 1-2 | ~$150-400 |
| STOCHASTIC-RESONANCE / HOP-STATS: two-well trap (TinyLev-class 40 kHz), noise transducer, 240 fps camera | tier 2 | ~$200-500 |
| EDGE-AMPLIFIER: leveled oil tray, tiltmeter (1e-5 rad), shaker, camera | tier 1 | ~$100-250 |
| DUAL-RETRACE / TRUE: turbid water cell, MHz transducer, DMD/SLM (lab) | tier 2-3 | ~$300-5000 |
| PRISM-GRID: prisms, calcite, L/R quartz, lights, spectrometer, polarizers | tier 1 | ~$400-900 |
| GOLD-LAYER: 0.2 mm gold-coated copper plate ($20-60); SPR: SF10 prism, 50 nm Au slide, 633 nm diode, rotation stage, thermistor | tier 1-2 | ~$250-500 |
| GOLD-HISS: 50 nm gold film strip, two 1 nV/rtHz amplifiers (AD797-class), ADC, shielded box | tier 1-2 | ~$150-400 |
| RAINBOW: 532 nm laser, levitated drop/mist cell, camera + lens, goniometer, liquids (water, saline, glycerol, silicone oil) | tier 1-2 | ~$250-700 |
| CLOUD-LINK: cloud chamber (isopropanol + dry ice; ventilated, no ignition) | tier 1 | ~$60-150 |
| WGM-INTERFERE: tapered fiber + microsphere/microtoroid setup (tier 2-3), heterodyne receiver | tier 2-3 | ~$1000-5000 |
| COMB-SPLIT home: AOM + RF multi-tone DDS + balanced detector + SDR | tier 2 | ~$400-1300 |
| TOOTH-GATE: Faraday isolator, boxcar/sample-and-hold board | tier 2 | ~$200-700 |
Tier 4 / lab only, named: Cf-252 tracks in a chamber, Casimir sphere-plate, neutron tests, microtoroid cavity QED + NV qubit, high-index and molten-metal rainbow cells, Kerr comb hardware.

## Late add-ons IV : EXTRA-FORCES and HEAT-CONTROL
| item | note | price |
|---|---|---|
| EXTRA-FORCES: 3-axis fluxgate (e.g. Bartington class) in mu-metal can + 24-bit logger + GPS-PPS | tier 2 | ~$300-1200 |
| turntable at a non-solar rate for the sidereal control (reuse SPIN turntable) | tier 1 | in SPIN |
| HEAT-CONTROL: two thermistor probes, 1 mK, + insulated bar pair for the thermal diode | tier 1 | ~$60-150 |
| thermal cloak: copper ring + PDMS/foam block, thermal camera (MLX90640) | tier 1 | ~$60-120 |
| thermoacoustic stack: acrylic resonator tube, ceramic stack, 2 speakers, hearing protection | tier 1-2 | ~$80-250 |
| Rijke tube: 0.5 m metal tube, stainless gauze heater (low-voltage, guarded) | tier 1-2 | ~$40-100 |
| candle pair on a separate stable table, photodiode, fire extinguisher, metal tray | tier 1 (supervised) | ~$40-80 |
| Leidenfrost: covered hot plate with splash guard, thermocouple, saw-tooth aluminum plate | tier 1-2 (water only) | ~$80-250 |
Tier 3-4 / lab only, named: laser Doppler cooling (vacuum, laser table), anti-Stokes optical refrigeration (Yb:YLF + class-4 laser), larger flames and oil combustion (hood, extinguisher, fire controls), oil Leidenfrost, nuclear spin temperature (partner NMR lab), GNOME-class optical magnetometer.

## Late add-ons V : COSMIC-SONG ... COSMIC-PUSH
| item | note | price |
|---|---|---|
| two oscillators or two fiber arms for DRIVE-RESPONSE / LOCKSTEP, random-schedule driver, GPS-PPS | tier 1-2 | ~$100-250 |
| triple-slit mask, laser pointer, photodiode with linearity check (Sorkin) | tier 1 | ~$100-250 |
| generic coil loop, bench supply, matched-power non-inductive heater control | tier 1 | ~$80-200 |
| E-reversal electrodes (low-voltage) + electrometer for the systematics check | tier 1-2 | ~$50-150 |
| oil/Faraday tray for SAKHAROV-ANALOG (analog) | tier 1 | ~$80-200 |
| public-data modules (BAO, SPARC, SLICHTER, CELESTIAL, COSMIC-PUSH) | data only | $0 |
Lab / partner (names only): optical lattice clock pair, NV pair, atomic-magnetometer network station, eEDM-class experiments.

## Late add-ons VI 
| item | note | price |
|---|---|---|
| second independent fiber/free-space interferometer or oscillator, separate laser/supply, third shielded channel (QUANTUM-FISSION, CLOCK-ENTANGLE analog) | tier 1-2 | ~$300-1,500 |
| polarisation rotator/analyser and polarisation controller (CLOCK-ENTANGLE analog) | tier 1 | ~$100-300 |
| shallow tank, vibration exciter, laser line (DENT-SEESAW analog) | tier 1 | ~$150-400 |
| 1 L cavity, 10 mT coil, low-noise amplifier (mini-haloscope demo) | tier 2 | ~$400-1,500 |
| public-data modules (BAO-REWIND, SPIN-TIMING, WAVE-DM-RIDE, EMERGENT-SPACE, GRB timing) | data only | $0 |
Lab / partner (names only): seesawing mass + gravimeter/torsion/MEMS sensor, mesoscopic-superposition GIE experiment, Holometer-class interferometers.
