# SOURCES - interactive midair holo (PRIVATE, UNFILED) - checked Dec 15, 2026
Tags: [PUBLISHED] = figure as printed in the cited source. Nothing here is rounded.
Sources were read this session (abstract or full text); the item noted as secondary is a non-paper web page.

## Retroreflector aerial imaging (AIRR)
- Yamamoto, Tomiyama, Suyama. "Floating aerial LED signage based on aerial imaging by retro-reflection (AIRR)." Optics Express 22(22), 26919 (2014). doi 10.1364/oe.22.026919
  - [PUBLISHED] No significant luminance change between 0 and 80 degrees retroreflector tilt ("80-degrees tolerance").
  - [PUBLISHED] FWHM "more than 90 degrees" = viewing angle with a planar retro-reflector. Aerial LED image luminance "about 80 cd/m2" (laptop-screen level, visible in ordinary room lighting).
  - [PUBLISHED] "This wide directivity enables imaging with a curved retro-reflective material." Black gaps between 6-mm-pitch LEDs (about 3 mm) were filled by blurred LED images; image size grows linearly with pop-up distance.
- Tokuda, Hiyama, Hirose, Large. "Comparison of Material Combinations for Bright and Clear Floating Image by Retro-reflective Re-imaging Technique." Proc. IDW'14, 21, 818-819 (2014).
  - [PUBLISHED] 16 retroreflector/beam-splitter combinations. Brightest (corner-cube + quarter-wave film + DBEF reflective polarizer): 41.9% of original display brightness. Next group: 32.6%. Corner-cube retroreflectors gave clearer images than glass beads.
- Poster "pAIRR" (Tokuda, ytokuda.github.io/publication/2015_poster_dhip): [PUBLISHED] AIRR 16.7% efficiency -> pAIRR 41.9%. Reflective polarizers also shift the spectrum (APCF green, WGF red).
- IEEE Access 2021, "Aerial Imaging by Retro-Reflection for Mid-Air Image Display and Camera Viewpoint Transfer." doi 10.1109/access.2021.3057056
  - [PUBLISHED] AIRR = beam splitter + retro-reflector; forms the image "at a position symmetrical to the light source" about the optical element. ASKA3D-Plate and DCRA are a different kind (two orthogonal mirror arrays, "MMAPs"). AIRR keeps constant resolution up to 40 degrees camera gaze, with no stray light.
- Kikuchi et al. "AIR-range" (J-STAGE MTA 11(2), 75): [PUBLISHED] dual slit-mirror arrays limited by viewing angle; luminance discontinuities when enlarging.
- NOTE: a retroreflector sheet by itself does NOT make a floating image. It needs a beam splitter and a light source (which can be a screen, LEDs, or in principle a lit 3D scene).

## Optical (photophoretic) trap display
- Smalley et al. "A photophoretic-trap volumetric display." Nature 553, 486-490 (2018). doi 10.1038/nature25176
  - [PUBLISHED] Full-colour, ten-micrometre image points, persistence of vision, single cellulose particle scanned with RGB light; visible from almost any direction, not subject to clipping.
- Rogers and Smalley. "Simulating virtual images in optical trap displays." Sci. Rep. 11, 7522 (2021). doi 10.1038/s41598-021-86495-6
  - [PUBLISHED] Display volume "typically 1 cm3"; must be redrawn "more than ten times a second"; next challenges: scale from 1 cm3 to "greater than 100 cm3" and use parallel traps; volumetric displays cannot show virtual images (occlusion), simulated with a time-varying perspective backdrop; "fluid drawing volume" lets images be much larger than the display itself.

## Acoustic trapping
- Hirayama, Martinez Plasencia, Masuda, Subramanian. "A volumetric display for visual, tactile and audio presentation using acoustic trapping." Nature 575, 320-323 (2019). doi 10.1038/s41586-019-1739-5
  - [PUBLISHED] Particle speeds up to 8.75 m/s (vertical) and 3.75 m/s (horizontal). Two opposed 16 x 16 arrays of Murata MA40S4S (40 kHz, 1 cm diameter) 24 cm apart. Trap updates limited only by 40 kHz. POV scan time 0.1 s ("conservative estimate"). Complex 2D/3D rasterized content could not be scanned in 0.1 s (needed 20 s exposure photos). Tactile: 250 Hz modulation, 25% duty, focus above 150 dB SPL, 10 kHz tactile update. Audio sound 60 dB with colour content. Bead described in the IDW proceeding as "1-mm-radius, EPS bead".
  - Companion: Hirayama et al. "Multimodal Acoustic Trapping Display," IDW20 (UCL discovery 10144697).
- Marzo and Drinkwater. "Holographic acoustic tweezers." PNAS 116(1), 84-89 (2019). doi 10.1073/pnas.1813047115
  - [PUBLISHED] 40-kHz airborne system, two 256-emitter phased arrays, manipulates individually "up to 25 millimetric particles simultaneously"; maximum trapping force needs Nyquist sampling and phase discretization below pi/8 radians.
- Hirayama, Christopoulos, Martinez Plasencia, Subramanian. "High-speed acoustic holography with arbitrary scattering objects." Science Advances 8, eabn7614 (2022).
  - [PUBLISHED] More than 10,000 updates per second; multipoint levitation (photo with 10 traps; four particles with a fabric projection screen); works above and below sound-scattering objects.
- Fushimi, Marzo, Drinkwater, Hill. "Acoustophoretic volumetric displays using a fast-moving levitated particle." Appl. Phys. Lett. 115, 064101 (2019). doi 10.1063/1.5113467
  - [PUBLISHED] EPS particle diameter about 1.5 mm; simple figures in real time at 10 frames per second; dynamics are nonlinear and distort the image, more at higher speed.
- Ochiai, Hoshi, Rekimoto. "Pixie Dust." ACM Trans. Graph. 33(4), 85 (2014). doi 10.1145/2601097.2601118
  - [PUBLISHED] Multiple particles levitated together at 4.25-mm intervals; position resolution 0.5 mm; particles move up to 72 cm/s; density up to 7 g/cm3; 2D grid, high-speed movement, motion-capture interaction.

## Acoustic traps and touch
- Jankauskis, Elizondo, ..., Marzo, Martinez Plasencia. "TipTrap." UIST '22 (2022). doi 10.1145/3526113.3545675
  - [PUBLISHED] Hands in the field disturb acoustic fields and make particles fall; TipTrap uses ultrasound reflected off skin to make traps 2.1 mm below the fingertips with a closed-loop system. Earlier work kept hands at least 20 mm away.
- Bachynskyi, Paneva, Mueller. "LeviCursor." arXiv 2005.06301 (2020).
  - [PUBLISHED] Round-trip latency 15 ms, sub-millimetre accuracy, fingernail marker control of a levitating particle.

## Laser plasma
- Ochiai et al. "Fairy Lights in Femtoseconds: Aerial and Volumetric Graphics Rendered by Focused Femtosecond Laser Combined with Computational Holographic Fields." ACM Trans. Graph. 35(2), Article 17 (2016). doi 10.1145/2850414
  - [PUBLISHED] System A: 800 nm, 1 kHz, up to 2 mJ (30-100 fs; plasma at about 0.2 mJ for 30 fs; peak intensity 36 PW/cm2 vs plasma threshold >1 PW/cm2). System B: 1,045 nm, 200 kHz, up to 50 uJ, 269 fs. Workspaces 10 x 10 x 10 mm3 (A) and 8 x 8 x 8 mm3 (B). Max 4,000 points/s (A, four voxels addressed at once) and 200,000 points/s (B). One to four simultaneous voxels visible; five or more not visible.
  - [PUBLISHED] Skin test on leather: up to 2,000 shots (about 2,000 ms at 1 W) gave only 100-um holes with no heat damage; longer showed heat effects; a nanosecond laser burned leather within 100 ms. Authors say plasma still poses danger to the retina.
  - [PUBLISHED] Noise: maximum 77.2 dB SPL at 20 mm (40 fs pulses), background 55.7 dB SPL.
  - Note: the paper's line "theoretical rendering limit is 33 dots/s for 30 fps" (1 kHz laser) reads like dots per frame (1000/30 = 33.3). Kept as a leftover, not corrected silently.
  - Earlier laser-plasma: Kimura 2006 (nanosecond, 100 dots/s), Saito 2008 (100 fs, 1,000 dots/s) as listed in Table I of that paper.

## Flicker and persistence of vision
- Emoto and Sugawara. "Critical Fusion Frequency for Bright and Wide Field-of-View Image Display." J. Display Technol. 8(7), 424-429 (2012).
  - [PUBLISHED] 26 participants; "more than 90 Hz was required to avoid flicker perception with wide FOV displays"; flicker regularly seen at 60 Hz with 50% duty ratio.
- MATD / OTD papers above: 0.1 s scan time and "more than ten times a second".

## Laser safety (secondary source, check the real standard before building)
- Abridged Optics "Laser Safety - Abridged Guide" (abridgedoptics.com/abridged/lasers/laser-safety), a web summary, not the standard: visible CW class limits Class 1 <= 0.39 uW, Class 2 <= 1 mW, Class 3R <= 5 mW, Class 3B <= 500 mW, Class 4 > 500 mW; visible CW MPE at 0.25 s = 2.54 mW/cm2. These are for CW beams; femtosecond pulsed and infrared beams need the real ANSI Z136.1 / IEC 60825-1 calculation and a laser safety officer. [OPEN ITEM]
