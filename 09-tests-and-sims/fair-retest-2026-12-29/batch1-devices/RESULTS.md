# Fair retest of the device and computing inventions

December 29, 2026. This is the first batch. Each test had its pass mark written down before it ran, and each design was compared with a strong standard design on the same budget. No gains were typed in. Where I added a follow-up check after seeing a result, I say so.

## Short version

- AI vision passed its test against fixed-rate sampling. It is the clearest positive result here.
- The crystal unit's cooling between layers works well compared with a stack under one cold plate, and is about even with the same chips laid flat.
- The plug-in memory stick, the color-coded core and the wrapped super cable are competitive only in narrow cases.
- The HoldGate tensor engine, HoldGate and TwinPath, LightGate, the shared cache pool, the H-tree superlink and the light-powered gel modules did not beat the standard.
- The diode gel, micro-diode fluid, superconducting fabric, cooling fin block, console shell and GPU bridge still need a lab, a prototype or more design detail.

## Results

### Gel computing, diode gel stage
Verdict: Not enough design detail
Test type: circuit simulation and physics bound
The design describes a network of diodes in a gel but no working logic circuit. A chain of diode-only stages fell from 5 V to 3.0 V after three stages, and from 1.8 V to 0.07 V. Even granting the missing transistors, a 20-stage clock came out at 0.56 MHz at mobility 1 and 3 um spacing, and 8.9 MHz in the upgraded case. The most extreme case reached 800 MHz. Silicon runs near 4 GHz, and the formula I used already overstates a measured organic transistor by 11 to 17 times. Matching silicon would need mobility of 50 at 0.25 um spacing or 800 at 1 um.

### Gel computing, micro-diode fluid stage
Verdict: Not enough design detail
Test type: circuit simulation and break-even
No logic circuit is described. For a 5 um particle, reaching 100 GHz needs 355 ohms or less in total. With the best published metal contacts across the whole face, one particle reaches 3.5 THz, a chain of 4 reaches 413 GHz and a chain of 16 reaches 31 GHz. If only 1 percent of the face touches, one particle drops to 35 GHz. A lab would need to measure the real contact resistance between held particles.

### Gel computing, superconducting fabric stage
Verdict: Can't be known without a lab
Test type: energy accounting and break-even
No logic family is specified, so I used published superconducting designs. Cooling to 4 K costs about 325 W per watt removed. A demonstrated 8-bit superconducting processor used 64 pJ per clock at the wall, 166 times a GPU's 0.39 pJ per 8-bit operation. Projected designs for the arithmetic unit alone come in below the GPU. To break even, the whole system must use under 1.18 fJ per operation inside the cold stage. The next step is a full superconducting processor design with memory included, then a measured chip.

### Gel computing, light-powered Hyperid modules
Verdict: Worse
Test type: energy accounting and light-blocking model
With record laser and solar-cell efficiencies and no other loss, light power needs 1.91 W at the wall for each watt of computing, against 1.11 W for wired power. That is 1.73 times as much. Light links use 3.07 pJ per bit against 0.25 for wired chip-to-chip links. At the filing's example of 100,000 modules per litre, 62 percent of the light reaches 15 cm in with 200 um modules, and almost none with 1 mm modules. A 200 um module at 0.01 W needs 32 W per square cm of light, above the 21 W record.

### Zero-drift HoldGate tensor engine
Verdict: No better
Test type: real model data, circuit simulation and chip-area synthesis
On real data from a small language model, the exact HoldGate gave zero error, the same as a standard 32-bit integer accumulator and standard 32-bit floating point. The error that remains comes from rounding the inputs, 0.7 to 4.7 percent at 8 bits. Chip area was 775 square um for the compact HoldGate against 768 for a standard 26-bit accumulator and 850 for 32-bit. On a second chip process it was 4 percent smaller than 26-bit, short of the 10 percent pass mark. Switching activity was 501 against 493. The literal version was 67 percent larger. Rounding at the end gave exactly the same result as rounding a standard accumulator. Pooled error spreading raised each value's error by about a third while lowering total drift.

### Crystal unit
Verdict: Competitive in a niche
Test type: heat conduction and flow model
Cooling between layers: a 4-layer stack rose 20.6 K, against 85.2 K for the same stack under one cold plate and 20.4 K for the same chips laid flat. At 2 layers it was 31.2 K against 40.7 K flat, and at 8 layers 15.3 K against 10.2 K flat. With a 4-way manifold and 50 um gaps, pumping took 1.2 to 5 W. So it helps when a stack is required, and it is roughly even with a flat layout.
Memory cooling layer: 39.8 K against 15.9 K for memory placed beside the logic. A follow-up with the most favorable layout gave 19.6 K.
Hollow core: no change in peak temperature when the layer is cooled on its face.
Water cube: a 180 W burst heated the gel's surface by 20 K in 0.04 to 0.37 seconds, against 2.5 to 32 seconds for the same volume of copper. Spread thin, the gel lasted 0.7 to 1.0 seconds.
Side power feed: 9.1 percent less loss with the 50 micro-ohm side path, just under the 10 percent pass mark, and 16.7 percent with 25 micro-ohms.

### Plug-in memory stick
Verdict: Competitive in a niche
Test type: power accounting and break-even
At the middle interface energy of 11.6 pJ per bit, the stick used 6.5 to 7.7 W against a 5.9 W DDR5-5600 stick, and 9.1 to 10.8 W against a 10 W DDR5-8000 stick. It only clearly wins with the 4.4 pJ per bit interface, which counts the transmitter alone. Bandwidth stays limited by the slot. The expansion-link version leaves 18.8 W for its controller before it matches a 27 W commercial module, and that controller's power is unknown.

### Color-coded optical processor core
Verdict: Competitive in a niche
Test type: coding analysis and circuit synthesis
Lighting 2 of 16 colors carries 6.9 bits, against 15 for ordinary binary with a check bit and 11 with error correction. It lights fewer colors per bit, 0.29 against 0.53, so it can save light where only lit channels cost power. Its undetected errors were lower than a check bit and higher than error correction. Broadcasting instructions by light at today's 3.07 pJ per bit lost to wiring in nearly every case. To win for 16 receivers 1 mm away, light would need 0.0625 pJ per bit. The hold-until-change register was 18 percent larger and switched 13 percent more than a plain register.

### LightGate
Verdict: Worse
Test type: optical loss model
Light in the gel loop lasts 0.85 nanoseconds. A silicon nitride ring lasts 352 nanoseconds and optical fiber 106 microseconds. After 100 nanoseconds, a switched silicon nitride store keeps 41 percent and fiber keeps 99.9 percent, though fiber only gives a fixed delay. Sharing one entry tip saves switches but releases every loop at once. Making up 99 percent of the loss with an amplifier leaves a 15.6 dB signal for 10,000 photons.

### Four-mode computing and shared memory pool
Verdict: Worse
Test type: serving throughput model
Moving part of the cache into a shared pool held 0 to 16 percent more conversations but gave 4 to 61 percent of the throughput, because the pool link is much slower than local memory. Used only to fetch a saved prefix once, the pool is 28 times faster than recomputing it, which is what standard prefix stores already do. Powering only some units fully gave 36 units of work, while slowing all 72 units together gave 52.

### Cuda replacement and Hybrid GPU runtime
Verdict: Can't be known without a lab
Test type: measured overhead
There is no native platform to run, so only the cost of encrypted staging could be measured. On this computer's processor, encrypting and wiping the data took 1.3 to 3.1 times as long as the matrix math itself. Dedicated encryption hardware would cost less. Whole-difference rounding matched the standard TwoSum method exactly. A prototype on the native hardware is needed.

### AI vision
Verdict: Beats the standard
Test type: measured on 12 public video clips
Sending a frame only when the scene changes kept the held picture closer to the real one than fixed-rate sampling with the same number of frames. At 47 percent of frames the error was 1.43 against 3.43, and at 29 percent it was 3.75 against 5.93. It also beat a simple scene-change picker. A follow-up using edge detail kept the lead at 47 and 29 percent of frames and nearly tied at 15 percent. This measures picture difference, not a real AI's accuracy, and change detection is a known technique.

### Liquid cooling fin block
Verdict: Can't be known without a lab
Test type: heat transfer correlations
The published formulas for offset-strip and louvered fins do not fit the tall, thin fins this block uses, so the first run's results are not reliable. Inside the formulas' valid range, offset-strip fins beat plain fins of the same shape by 18 to 42 percent, but lost to freely optimized plain fins by 26 to 58 percent. Offset-strip cold plates are also already sold. The next step is a bench test of the chosen fin shapes against an optimized plain-fin plate at the same pumping power.

### H-tree superlink
Verdict: Worse
Test type: network geometry model
For the same amount of copper, an H-tree lost 2.3 times as much power as a plain bus with branches at 16 endpoints and 3.1 times at 64. It used 20 to 33 percent more length. Its benefit is equal delay to every endpoint, which is what standard H-trees already provide.

### Super cable and Superunit
Verdict: Competitive in a niche
Test type: geometry model
Wrapping boards around a central cable cut the average distance to about 0.3 m from 0.54 m for a rack with a rear bus. A square rack with a central bus also gets 0.3 m, so the gain comes from putting the bus in the middle. In a container with a 0.9 m aisle, round wrapped units held 12 percent more than a standard rack row and 23 percent less than a deeper rack row filling the same width.

### Hex game console
Verdict: Can't be known without a lab
Test type: airflow and heat model
With the earlier assumed swirl and vortex gains removed, the hex shell and a plain box of the same volume were identical at 70.9 K. The shell would need to improve heat transfer by 4.6 percent to win by 2 K. A 3D airflow simulation or a prototype next to a plain box would settle it.

### HoldGate and TwinPath
Verdict: No better
Test type: real model data
Firing light only on a change used 0.22 pulses per bit. Plain on-off signaling used 0.40, and standard bus inversion used 0.19. Bus inversion won in every case, including two other encodings. Sending rare values down a longer path made the average path 17 percent longer when that path was 1.5 times as long.

## Still to test

### Filed inventions not yet tested
- Cone intake (#438): intake cone, inner door and indexing release for a computing package
- Multi-lane signal paths inside a computing package
- Rack-edge storage (#439): storage along the rack edge that recovers unused energy or signal
- Material regions and rack frame (#440): a package with materials placed by job and a rack frame that does several jobs
- Control layer (#441): the controller that runs the computing-package hardware
- Flood, empty and seal enclosures (#146): rack and container housings that can flood, drain and seal
- HyperID standalone: the spinning fluid or gel computing vessel with optical and radio readout
- GEM, gel energy matter: a gel that hardens on command and holds energy and computing parts
- Crystal hyperlink: arrays of crystal units in a wrap rack, with the light orb and the crystal screen
- Air-gap computer (#450): an isolated computer that takes in light one way through prism parts
- Chaos cooling paths (#410 to #437, 28 placements): twisting coolant channels and fins that stir the coolant
- Tamper-protected potted cores: sealed cores that erase their keys when tampered with
- Overflow lane: an extra lane that powers on only when traffic jams
- Sandwiched lanes and Collatz folding: mixed-width computing lanes, in-lane switching and number folding
- 3D conical X-hub: a cone-shaped 3D wiring hub for chips
- Sub-level rounding underlanes: rounding lanes dropped into a layer under the main lanes
- Tiny negative-exponent scaling and power jumps: carrying big numbers as a small number plus an exponent
- Roots, veins and Flashpoints: branching paths that run straight to the exit and convert numbers there
- Three-tier interconnect: copper nearby, laser and crystal links farther, and waves that hop past obstacles
- All-in-one display: the layered display and chimney screen for the console
- Floating console: a cable-free levitating gaming console and dock
- Syldrun containment and Switchoff (#42, #65, #255): trapping harmful software with an owner-only stop
- Security hooks and multi-CUDA fallback: built-in security cutoffs and extra independent CUDA planes
- Crystal wrap and hardware path-cut: wrapping the rack chain in crystal and cutting the physical path of bad signals
- Temp-cloud undo: incoming signals only touch temporary copies, so bad actions can be undone
- Four-way sensing: checking heat, frequency, electromagnetic waves and multi-color laser light against known devices
- Sealed backup containers and color control: sealed library backups, colored signals, hopping and carrier-encoded math
- Construction fleet: the electric pickup command vehicle and work fleet
- Noise-reshaping walls: walls that turn noise into a pleasant background hum
- See-through relay (#317): see-through pillars and craft skins
- Ceramic-hex sandwich panel: small ceramic hex tiles over a roll-packed braided tube and foam core
- Interactive holo: a midair holographic display
- Elder Freedom: lightweight wearable supports for older people
- Robot medical scans: a robot that does scans on site
- Body armor: protective armor that hardens on command

The cargo hull is being tested in the other batch.

### Parts of tested inventions not yet tested
- HoldGate and TwinPath (#7 to #10): Optical memory tower itself and the light-source gating hardware were not modeled.
- Color-coded optical processor core (#268 to #285): Converters and heat recovery were not tested.
- H-tree superlink (#286 to #293): Shared spare capacity, coolant and data sharing, and crystal test cores were not tested.
- Super cable and Superunit (#264, #265): The chambered cable itself (power and data in one cable) was not tested.
- Crystal unit (#399, with #380 and #381):  idea were not tested.
- Plug-in memory stick (#378, #448): The expansion-link version needs a controller power figure.
- Liquid cooling fin block (#400): Wavy, pin, hex lattice and gyroid fins and the header were not modeled.
- Gel computing (the Hyperid all-in-one): Density sorting under spin and the helically twisted stack were not tested.
- LightGate: Irrational loop steps and per-color pattern walls were not tested.
- Four-mode computing and shared memory pool: Switching between storage, compute and mixed modes was not tested.
- AI vision (#385): Multi-eye shell and a real perception model were not tested.
- Hex game console: Controllers, cartridges, dock, handheld and holsters were not tested.
- Cuda replacement: The sealed translator and tiered unlock were not tested.
- Hybrid GPU runtime: Tiered unlock and tamper module were not tested.

### Unfiled ideas
- Hazmat handling set and earthquake water reserve: two unfiled civilian twins
- Ground versions of the rocket engine: test stand, burner, heater and power unit
- Moon and Mars mission plans: a mothership in orbit, boosters, fuel and battery pods, and pre-staged mini ships
- Helium GEM craft: a helium-filled craft with a stiffening gel skin
- Jiggly hiss heat floor: measuring with background heat noise
- Private science notes: 36 hypotheses about physics and sensing
- Hunger model and Solvency debt model (#325, #326)

### Trade secrets and sealed ideas
- Sealed Syldrun security layers (#327 and the private Syldrun options)
- New media family 1 (#30): aligned pastes and gels
- New media family 2 (#30): optical and thermal layers
- New media family 3 (#30): coolant that also guides light
- New media family 4 (#30): magnet-closed gate media
- New media family 5 (#30): phase-change stores in scaffolds
- New media family 6 (#30): fiber-reinforced ice and phase-change material
- New media family 7 (#30): natural-fill and aerogel covers
- New media family 8 (#30): switching paste
- New media family 9 (#30): gas mixes
- New media family 10 (#30): powder damping
- Media A: the reserved liquid-metal paste
- Media B: the reserved heat-store medium
- Making cascade (#296): large-to-small staged making with a clear holed mat
- Layered making (#297): chemical and magnetic layering
- Trap-and-hold making (#298): flash-drive style trapping applied to making
- Stretch-bond mat (#299): stretching a bondable mat super thin
- Four making-step picks: test mask, prestretch release, fine layering stage and particle inspection
- Crystal-growth process ideas
- BAs growth chamber (#306): your chamber method for growing boron arsenide
- Boron-seeded BAs (#307)
- Multi-chamber making (#308): several chambers, recapture and ported molds
- Better boron (#309)
- Diamond-replacement films (#310)
- Coated-channel recipes (#311)
- New semiconductors (#312)
- New superconductor (#313)
- Low-cost conductors (#314)
- Contract-factory strategy (#315): splitting secrets across partners
- Mobius maps: a math tool for designing prism and light paths
- Hyperid making method: twisting, squeezing and stretching layers to make the Hyperid material
- Fusion mini sun (#294): a sealed fusion energy and propulsion idea
- Element-changing ideas: trapping and alchemy-style changes to elements
- Sealed outline-only defense ideas
- Two sealed option cards: a paste fallback and a making niche
- Private tuning notes: learning-layer processes, light-input tuning (#218), hearing tuning (#387) and private making combinations
