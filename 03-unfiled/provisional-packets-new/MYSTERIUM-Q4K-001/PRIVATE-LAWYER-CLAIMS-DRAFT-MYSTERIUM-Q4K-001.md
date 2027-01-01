# PRIVATE LAWYER CLAIMS DRAFT - MYSTERIUM-Q4K-001

**CONFIDENTIAL - FOR PATENT COUNSEL AND FUTURE NONPROVISIONAL / DIVISIONAL CONVERSION ONLY**
**DO NOT UPLOAD THIS FILE WITH THE U.S. PROVISIONAL PATENT APPLICATION**

- **Prepared:** December 17, 2026 (PT)
- **Docket:** MYSTERIUM-Q4K-001
- **Purpose:** Modular independent and dependent claim sets spanning all 5 wedges (Modules A through E), verifying that every claimed limitation has full written-description and enablement support in `01-MYSTERIUM-Q4K-001-SPECIFICATION.pdf`. Mandatory tamper protection (potting + active mesh + hardware key zeroization) is included as a required system limitation, never optional.

---

## CLAIM SET 1 (MODULE C - PARITY-SPLIT OPTICAL ENTRY GATE, 3-LANE ROUTER & CRYO EULER RACETRACK)

1. An optical spectral-matching and photonic routing subsystem (300) for solid-state quantum emitters, comprising:
   - a multi-channel wavelength-binning pre-narrowing bank (302) configured to pair solid-state photon emitters across a plurality of static wavelength bins;
   - a split-path parity optical entry gate (304) coupled to an output of the pre-narrowing bank (302) and configured to partition arriving photon streams by quantized frequency-shift pass parity;
   - a three-lane rounding-first optical buffer router (306) coupled to the split-path parity optical entry gate (304), comprising a zero-bucket optical buffer lane (308), an odd-bucket optical buffer lane (310), and an even-bucket optical buffer lane (312), wherein the router drains lowest-pass-cost lanes first to eliminate burst drops and reduce active optical switching transitions;
   - a direct zero-pass crystal-gate optical bypass lane (314) coupled to the zero-bucket optical buffer lane (308) to route zero-shift photons without entering a frequency-shifting loop;
   - a cryogenic Euler-bend racetrack stadium waveguide loop (316) coupled to the odd-bucket (310) and even-bucket (312) lanes and incorporating a dual-arm quadrature zero-flyback electro-optic serrodyne phase modulator (318) driven by a pulsed radio-frequency quadrature drive controller (320);
   - an output optical combiner (322) merging photons from the direct zero-pass bypass lane (314) and the cryogenic Euler-bend racetrack loop (316) into an indistinguishable Hong-Ou-Mandel interference port; and
   - a mandatory tamper-protected control enclosure (500) housing routing and drive control electronics together with opaque dielectric potting compound (512), a continuous six-sided active tamper-detection sensor mesh (514), and an autonomous hardware zeroization discharge circuit (516) configured to erase volatile key-storage memory (510) upon breach.
   *(Spec support: [0010], [0016], [0029]-[0032], [0039]-[0040])*

2. The subsystem of claim 1, wherein the split-path parity optical entry gate (304) is configured in a Setup A topology separating zero-shift and even-pass photons onto a first branch and odd-pass photons onto a second branch. *(Spec support: [0030])*

3. The subsystem of claim 1, wherein the cryogenic Euler-bend racetrack stadium waveguide loop (316) is formed in cryogenic barium titanate or thin-film lithium niobate having an Euler bend radius of approximately 80 um, a straight modulation electrode length between 2.0 mm and 3.0 mm, and a round-trip insertion loss below 0.1 dB per pass. *(Spec support: [0031])*

4. The subsystem of claim 1, wherein the multi-channel wavelength-binning pre-narrowing bank (302) comprises 128 static color channels downstream of pre-stressed diamond arch strain pre-narrowing and electrostatic Stark trimming. *(Spec support: [0029])*

---

## CLAIM SET 2 (MODULE D - 6-BARREL / 9-BARREL 120-DEGREE TRIPOD OPTICAL QEC DECODER & COMPACT T-GATE FACTORY)

5. A parallel optical quantum error-correction (QEC) decoding apparatus (400) for a hexagonal two-dimensional color-code logical qubit array (412), comprising:
   - a single master pulsed optical laser source (402);
   - a biconcave optical fan-out diverger and symmetric 120-degree three-way optical splitter (404) receiving optical pulses from the master laser source (402) without an internal focus crossing;
   - three 120-degree optical tripod legs (406, 408, 410) mapped one-to-one onto Red, Green, and Blue stabilizer plaquette colors of the hexagonal two-dimensional color-code logical qubit array (412), wherein each tripod leg comprises at least two weight-tiered parallel optical correlator sub-barrels;
   - a Tier-1 fast optical syndrome pattern matcher (414) receiving optical correlation outputs from all sub-barrels to resolve syndrome corrections in a flat nanosecond optical decode window;
   - a next-cycle miss-light optical energy recapture and delay-line recycle loop (416) capturing unused optical pulse energy from non-matching sub-barrels and reinjecting the recaptured energy into the splitter (404) synchronized to a subsequent QEC clock cycle without adding latency to a current decode round;
   - a Tier-2 sub-100-nanosecond electronic union-find overflow decoder (418) coupled to the Tier-1 matcher (414) to resolve rare high-weight overflow syndromes; and
   - a mandatory tamper-protected hardware control enclosure (500) encapsulating supervisory decoding control logic and cryptographic identity keys inside opaque dielectric potting (512), a continuous six-sided active tamper sensor mesh (514), and an autonomous hardware key-zeroization circuit (516).
   *(Spec support: [0011], [0017], [0033]-[0036], [0039]-[0040])*

6. The apparatus of claim 5, wherein each of the three 120-degree tripod legs (406, 408, 410) comprises three weight-tiered optical sub-barrels corresponding to error weights w=1, w=2, and w=3, forming a nine-barrel (3x3) tripod optical decoder. *(Spec support: [0034]-[0035])*

7. The apparatus of claim 5, wherein each of the three 120-degree tripod legs (406, 408, 410) comprises two weight-tiered optical sub-barrels corresponding to error weights w=1 and w=2, forming a six-barrel (3x2) tripod optical decoder. *(Spec support: [0034])*

8. The apparatus of claim 5, further comprising a compact hexagonal color-code 15-to-1 T-gate magic-state distillation factory (420) driven by the Tier-1 matcher (414) and Tier-2 overflow decoder (418) to output distilled logical T-gates onto a logical output bus (422). *(Spec support: [0036])*

---

## CLAIM SET 3 (MODULE B - 24.44-DEGREE SNELL TIR BOUNCE-MAPPED DIAMOND PHOTON EXTRACTION)

9. A solid-state single-photon extraction and recapture assembly (200), comprising:
   - a single-crystal synthetic diamond host slab (202) having a refractive index of approximately 2.417 and a critical total-internal-reflection angle of approximately 24.44 degrees;
   - a solid-state color-center optical emitter (204) disposed within the diamond host slab (202) at a defined emitter depth;
   - a pre-stressed suspended diamond nanobeam Purcell cavity arch (206) enclosing the emitter (204);
   - a bottom metallic-dielectric reflector mirror (210) disposed beneath the diamond host slab (202);
   - an upper extraction structure disposed above the emitter (204) comprising at least one of concentric circular bullseye Bragg grating rings (208) and a carved diamond solid immersion lens and inverted cone-horn (212);
   - deterministic bounce-mapped micro-deflector extraction dots (220) and anti-total-internal-reflection high-index dielectric film patches (222) positioned at geometrically mapped Zone-1 near-critical (24.44 to 45.0 degrees) and Zone-2 mid-angle (45.0 to 68.0 degrees) Snell total-internal-reflection bounce coordinates (214, 216); and
   - at least one sidewall active serrodyne and heralding photodiode recapture tap (224) positioned along a Zone-3 shallow waveguide-trapped sidewall bounce zone (218) corresponding to emission angles greater than 68.0 degrees.
   *(Spec support: [0009], [0015], [0025]-[0028])*

10. The assembly of claim 9, wherein the emitter depth is nominally 5.0 um, Zone-1 spans radial coordinates 2.27 to 5.00 um, Zone-2 spans radial coordinates 5.00 to 12.38 um, and Zone-3 spans radial coordinates greater than 12.38 um. *(Spec support: [0025]-[0026])*

11. The assembly of claim 9, wherein the upper extraction structure stacks both the concentric circular bullseye Bragg grating rings (208) and the carved diamond solid immersion lens and inverted cone-horn (212) over the pre-stressed nanobeam Purcell cavity arch (206) to output a collimated primary top-collection optical beam (226). *(Spec support: [0027]-[0028])*

---

## CLAIM SET 4 (MODULE E - TIMED FADING-DOT WAVE-INTERFERENCE COHERENCE SHAPING & MANDATORY TAMPER-PROTECTED POTTING)

12. A cryogenic quantum coherence-shaping and tamper-protected hardware control unit (500), comprising:
    - a timed fading-dot coherence-shaping capsule array (502) configured to apply soft-edge temporal envelope modulation to suppress spectral overlap with 4 K spin-bath and acoustic-phonon noise;
    - a short-burst destructive wave-interference pulse synthesizer (504) synchronized with the capsule array (502);
    - a phase-matched acoustic and electromagnetic bounce-back noise-cancellation reflector (506) positioned to phase-align counter-propagating cancellation bursts at solid-state qubit sites;
    - a supervisory cryogenic and optical-routing control processor (508) and a volatile cryptographic key-storage memory (510);
    - a mandatory opaque dielectric and thermally conductive potting compound (512) permanently encapsulating internal control electronics within the unit (500);
    - a mandatory continuous six-sided active tamper-detection sensor mesh (514) embedded within the potting compound (512);
    - a mandatory autonomous hardware-enforced zeroization discharge circuit (516) wired directly between the sensor mesh (514) and the volatile key-storage memory (510) to erase all stored keys within sub-microsecond latency independently of processor firmware upon any tamper event; and
    - an owner-authenticated re-keying and diagnostic service port (518) incorporating a physical cover interlock coupled to the zeroization discharge circuit (516).
    *(Spec support: [0012], [0018], [0037]-[0040])*

13. The unit of claim 12, wherein the continuous six-sided active tamper-detection sensor mesh (514) integrates fine-pitch serpentine conductive traces, an optical-fiber continuity loop, and thermal-voltage glitch monitors. *(Spec support: [0040])*

14. The unit of claim 12, wherein the autonomous hardware-enforced zeroization discharge circuit (516) is powered by an independent local hold-up energy store and shorts the volatile key-storage memory (510) via a solid-state crowbar discharge in under 100 nanoseconds. *(Spec support: [0040])*

---

## CLAIM SET 5 (MODULE A - UNIFIED 4 K DUAL-SPECIES HYBRID QUANTUM SYSTEM & HEXAGONAL CRYO MANIFOLD + FABRICATION)

15. A unified 4.0 K solid-state quantum computing system (100), comprising:
    - a closed-cycle 4.0 K cryocooler cold stage (102) operating without a sub-kelvin dilution refrigerator;
    - a monolithic hexagonal-prism optical manifold (104) thermally coupled to the cold stage (102);
    - a dual-species hybrid quantum core disposed inside the manifold (104), comprising a tin-vacancy (SnV-) diamond fast compute core (106) operating at 619 nm optically coupled to a complementary metal-oxide-semiconductor silicon T-center telecom optical gateway (108) operating at 1326 nm;
    - three-way 120-degree star optical junction couplers (110) and six-way hexagonal star multimode-interference couplers (112) interconnecting optical waveguides inside the manifold (104) without 90-degree T-junctions;
    - a three-axis magnetic bias coil assembly (114) surrounding the manifold (104) to bias solid-state qubits onto magnetic-field-insensitive clock transitions;
    - multi-aperture micro-window hexagonal handoff walls (116) each defining between 2 and 12 micro-windows of approximately 250 um diameter while retaining greater than 97% solid conductive wall web;
    - hybrid three-pad tapered-cone collar couplers (118) paired with expanded-beam microlenses and active optical image stabilization and gyroscopic tip-tilt actuators (120);
    - a cryogenic thermal-mechanical mount comprising a coefficient-of-thermal-expansion matched silicon-carbide cold clamp (126), an open-cell oxygen-free high-conductivity copper foam vibration isolator (122), and a twisted braided copper hybrid thermal-damping strap (124); and
    - a mandatory tamper-protected control enclosure (500) incorporating opaque potting compound (512), a continuous six-sided active tamper sensor mesh (514), and an autonomous hardware key-zeroization circuit (516).
    *(Spec support: [0008], [0014], [0019]-[0024], [0040]-[0041])*

16. The system of claim 15, wherein the open-cell copper foam vibration isolator (122) has approximately 70% porosity and attenuates 1.7 Hz pulse-tube cryocooler vibration amplitude by more than 70% while conducting heat to the twisted braided copper hybrid strap (124). *(Spec support: [0024])*

17. The system of claim 15, wherein the monolithic hexagonal-prism optical manifold (104) is fabricated by wafer-stack lithography and direct fusion-bonding without a sacrificial cover plate, or by pre-perforated sacrificial stencil etching using pre-formed pilot holes. *(Spec support: [0043])*

18. The system of claim 15, wherein the system further integrates the bounce-mapped diamond photon extraction assembly (200) of claim 9, the parity-routed optical switching subsystem (300) of claim 1, the multi-barrel tripod optical QEC decoder (400) of claim 5, and the coherence-shaping control unit (500) of claim 12. *(Spec support: [0041])*

19. A method of fabricating and assembling a unified 4.0 K solid-state quantum computing system (600), comprising:
    - fabricating a monolithic hexagonal-prism optical manifold (104) via wafer-stack direct fusion-bonding or pre-perforated sacrificial stencil etching (602);
    - implanting tin-vacancy and silicon T-center emitters, etching pre-stressed Purcell arches (206), bullseye rings (208), and carved cone-horns (212), and depositing 24.44-degree Snell TIR bounce-mapped deflector dots (220) and dielectric patches (222) with sidewall taps (224) (604);
    - integrating a 128-channel wavelength-binning bank (302), split-path parity entry gate (304), three-lane rounding-first router (306), zero-pass bypass lane (314), and cryogenic Euler-bend racetrack quadrature serrodyne loop (316, 318) (606);
    - aligning a nine-barrel 120-degree tripod optical QEC decoder (400) with a 58% next-cycle miss-light recycle loop (416) and 68 ns Tier-2 union-find fallback (418) (608);
    - installing 250 um micro-window walls (116), hybrid three-pad tapered-cone collars (118), OIS/gyro actuators (120), silicon-carbide cold clamp (126), open-cell copper foam isolator (122), and twisted braided copper strap (124) onto a closed-cycle 4.0 K cryocooler cold stage (102) (610); and
    - wrapping control and key hardware with a mandatory six-sided active tamper sensor mesh (514), encapsulating the hardware in mandatory opaque dielectric potting compound (512), verifying sub-microsecond hardware zeroization (516), and provisioning owner keys via an authenticated service port (518) (612).
    *(Spec support: [0042]-[0048])*

20. The method of claim 19, further comprising coupling an external facility interface (128) of the 4.0 K quantum rack unit to a modular hexagonal-body capsule facility housing up to 1,200 4.0 K cryocooler racks. *(Spec support: [0024])*


---

## PART II PRIVATE COUNSEL CLAIMS - 2D/3D OPEN-MIDDLE TRAPPED-ION QUANTUM COMPUTING SYSTEM (FIG. 7-9; NOT FILED WITH PROVISIONAL)

21. A modular 2D/3D open-middle trapped-ion quantum computing system, comprising:
    a 4 K / 10 K cryogenic ultra-high-vacuum shroud chamber housing a 3D open-middle stacked-cup or half-pipe electrode trap confining an ion chain and coupled to a Y-junction and eight-way star/asterisk ion-shuttling intersection;
    a 3D mirror, prism, and micro-drilled angled-aperture fluorescence collector paired with a mapped miss-intercept optical catch receiver array;
    a polarization, timer-5/1, sectoral-shining, and chiral-distance encoder feeding a split-path 0/1/2 parity gate, a golden-ratio coiled optical recirculation loop bank, and a nine-barrel 120-degree tripod optical quantum error-correction decoder; and
    a mandatory opaque abrasive-filled potted tamper-protected enclosure with a continuous six-face active tamper-detection sensor mesh, a sub-microsecond volatile key-zeroization discharge circuit, and an interlocked owner re-keying service port.

22. The system of claim 21, further comprising a wave-interference bounce-back micromotion canceller, three-axis magnetic bias and clock shield coils, self-centering tapered-cone couplers with OIS/gyro stabilization, and an open-cell copper foam shock isolator with a twisted-braided hybrid cooling strap.

## PART III PRIVATE COUNSEL CLAIMS - PURE 3D ALL-PHOTONIC ZERO-VACUUM QUANTUM COMPUTING SYSTEM (FIG. 10-12; NOT FILED WITH PROVISIONAL)

23. A pure three-dimensional all-photonic zero-vacuum quantum computing system, comprising:
    a zero-vacuum volumetric 3D optical chassis housing a multi-opening laser-matched optical port array, a 3D mirror/prism and micro-drilled aperture block, and Y-junction and eight-way star/asterisk 3D optical couplers;
    a switched optical delay multiplexer and resource photon source bank coupled to a multiplexed Type-II photonic fusion gate array, an Euler-bend racetrack phase/frequency trimmer, and a mapped miss-intercept catch receiver bank;
    a golden-ratio coiled recirculation loop bank, a split-path 0/1/2 parity gate with a rounding-first lowest-first buffer, a nine-barrel 120-degree tripod optical QEC decoder, and a compact isolated 3-4 K cryo-SNSPD detector pod; and
    a mandatory opaque abrasive-filled potted tamper-protected enclosure with a continuous six-face active tamper-detection sensor mesh, a sub-microsecond volatile key-zeroization discharge circuit, and an interlocked owner re-keying service port.

24. The system of claim 23, wherein the system interconnects optically via a 1326 nm / 1550 nm telecom interoperability trunk with a 4 K solid-state hybrid quantum computing rack and a 2D/3D open-middle trapped-ion quantum computing rack.
