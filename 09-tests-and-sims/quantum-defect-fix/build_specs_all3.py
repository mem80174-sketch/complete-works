#!/usr/bin/env python3
import os, re
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors

def make_part_trapped_ion(part_label, fig1, fig2, fig3, B, p_start):
    p = p_start
    def np():
        nonlocal p
        s = f"[{p:04d}]"
        p += 1
        return s
    lines = [
        f"# {part_label} - MODULAR 2D/3D OPEN-MIDDLE TRAPPED-ION QUANTUM COMPUTING SYSTEM (FIG. {fig1} - FIG. {fig3})",
        "",
        "### TECHNICAL FIELD",
        f"{np()} This standalone modular disclosure relates to trapped-ion quantum computing architectures, and more specifically to a three-dimensional (3D) open-middle stacked-cup and half-pipe segmented ultra-high-vacuum (UHV) ion trap inside a 4 K / 40 K cryogenic shroud, paired with a 3D mirror and micro-drilled prism fluorescence collector, polarization-timed and motional-shaking/distance 0/1 and 2 parity optical encoding, golden-ratio coiled optical recirculation, multi-barrel tripod optical quantum error-correction (QEC) decoding, and mandatory hardware tamper protection.",
        "",
        "### BACKGROUND",
        f"{np()} Conventional planar surface-electrode ion traps restrict optical collection to a narrow solid angle above the chip plane (typical numerical aperture NA = 0.35-0.55 [PUBLISHED], capturing roughly 4.20%-14.00% [MODELED] of spontaneous fluorescence), lengthening state-readout integration times (45-180 us [MODELED]) and limiting remote entanglement rates. Room-temperature surface traps also suffer elevated electric-field noise and anomalous motional heating (15-120 quanta/s [MODELED]), while bulk free-space beam paths waste pump laser energy and lack deterministic physical tamper zeroization.",
        "",
        "### BRIEF SUMMARY",
        f"{np()} The disclosed 2D/3D open-middle trapped-ion quantum computing system ({B+0}) replaces planar occlusion with a 3D open-middle stacked-cup / half-pipe segmented RF/DC Paul trap electrode stack ({B+4}) housed inside a 4 K / 40 K cryogenic UHV shroud chamber ({B+2}). Open-middle optical access feeds a 3D mirror and micro-drilled angled-aperture prism/reverse-prism fluorescence collector ({B+10}) paired with mapped miss-intercept optical catch receivers ({B+12}), raising net fluorescence capture to 72.40% worst, 86.80% middle, and 93.60% best [MODELED] while cutting state readout to 11.8 us worst, 5.4 us middle, and 2.7 us best [MODELED].",
        f"{np()} Qubit state framing combines polarization-timed 0/1 encoding, secular motional-shaking phase, and ion-spacing distance encoding ({B+100}) with a split-path parity multi-entry optical gate ({B+102}) routing 0/2-vs-odds (or 0/1-vs-evens) streams into a rounding-first lowest-first optical buffer router ({B+104}). Unabsorbed laser pump and miss pulses recycle through a golden-ratio [1, phi, phi^2, phi^3] coiled optical recirculation loop bank ({B+106}) achieving 85.80% worst, 91.87% middle, and 95.10% best energy recirculation [MODELED], while a 9-barrel 120-degree tripod optical QEC decoder ({B+108}) decodes syndromes in 4.95 ns worst, 3.68 ns middle, and 2.95 ns best [MODELED]. All control logic, wave-interference micromotion cancellation ({B+110}), and cryptographic keys ({B+116}) sit inside a mandatory opaque abrasive-filled potted enclosure ({B+112}) wrapped on all six faces by a continuous active tamper-detection sensor mesh ({B+114}).",
        "",
        "### BRIEF DESCRIPTION OF THE DRAWINGS",
        f"{np()} FIG. {fig1} is a schematic elevation and architecture diagram of the 2D/3D open-middle trapped-ion quantum computing system ({B+0}), showing the 4 K / 40 K cryo-UHV shroud ({B+2}), stacked-cup/half-pipe trap ({B+4}), ion chain ({B+6}), Y/star shuttling junction ({B+8}), 3D mirror/prism collector ({B+10}), miss-intercept catch array ({B+12}), 3-axis magnetic coils ({B+14}), tapered-cone OIS/gyro flange ({B+16}), and copper-foam/braid thermal wrap ({B+18}).",
        f"{np()} FIG. {fig2} is a functional block diagram of the polarization-timed/shaking/distance encoder ({B+100}), split-path 0/1/2 parity gate ({B+102}), rounding-first buffer router ({B+104}), golden-ratio recirculation bank ({B+106}), 9-barrel tripod QEC decoder ({B+108}), wave-interference micromotion canceller and supervisory processor ({B+110}), mandatory opaque potting ({B+112}), active tamper mesh ({B+114}), volatile key memory and hardware zeroization circuit ({B+116}), and interlocked owner service port / telecom QFC interop trunk ({B+118}).",
        f"{np()} FIG. {fig3} is a step-by-step fabrication, UHV/cryo assembly, and tamper-potting sequence flowchart ({B+200}) comprising Steps 1 through 6 ({B+202}-{B+212}).",
        "",
        "### COMPLETE BI-DIRECTIONALLY MATCHED BILL OF PARTS AND REFERENCE NUMERALS",
        "| Numeral | Component Name | Function & Key Parameters |",
        "|---:|---|---|",
        f"| {B+0} | 2D/3D open-middle trapped-ion quantum computing system | Top-level standalone and modularly interconnectable trapped-ion quantum node |",
        f"| {B+2} | 4 K / 40 K cryogenic UHV shroud chamber | Cryo-pumped UHV enclosure cutting anomalous heating to 0.68 quanta/s middle (2.1 worst / 0.18 best) [MODELED] |",
        f"| {B+4} | 3D open-middle stacked-cup / half-pipe segmented Paul trap | Opposing segmented RF/DC half-pipe and stacked-cup electrodes preserving wide 360-deg open-middle optical access |",
        f"| {B+6} | Trapped ion qubit chain | Linear or branched chain of atomic ions confined along the open-middle RF null axis |",
        f"| {B+8} | Y-junction and 6-way star/asterisk shuttling intersection | Multi-branch RF/DC ion-transport hub routing chains between storage, gate, and readout zones |",
        f"| {B+10} | 3D mirror and micro-drilled angled-aperture prism collector | Dual-hemisphere reflective optics plus laser-drilled sacrificial prism funnels raising collection to 86.80% middle [MODELED] |",
        f"| {B+12} | Mapped miss-intercept optical catch receiver array | Trajectory-mapped optical receivers capturing unabsorbed excitation and stray beams for recirculation |",
        f"| {B+14} | 3-axis magnetic clock-transition bias and shielding coils | Three-axis Helmholtz/shielding coils stabilizing magnetic clock transitions against ambient field drift |",
        f"| {B+16} | Self-centering tapered-cone cryo-UHV collar with OIS/gyro | Precision tapered-cone vacuum/optical flange with active optical image stabilization / gyro tip-tilt damping |",
        f"| {B+18} | Open-cell copper foam shock isolator & braided cooling wrap | 70%-porosity copper foam vibration isolator [NOMINAL] paired with twisted/braided hybrid thermal strap |",
        f"| {B+100} | Polarization-timed, shaking, and ion-distance encoder | Encodes logical 0/1 states via polarization arrival timing, secular motional shaking phase, and ion spacing |",
        f"| {B+102} | Split-path parity multi-entry optical gate | Routes incoming pulses via Setup A (0/2 vs odds) or Setup B (0/1 vs evens) parallel lanes |",
        f"| {B+104} | Rounding-first lowest-first optical buffer router | Holds and balances multi-entry bursts by filling lowest-occupancy parity lanes first |",
        f"| {B+106} | Golden-ratio [1, phi, phi^2, phi^3] coiled recirculation bank | Four interlocking golden-ratio optical delay loops cutting combiner collisions 13.4x [MODELED] |",
        f"| {B+108} | 9-barrel 120-deg tripod optical QEC decoder | Parallel optical color-code syndrome decoder (3.68 ns middle [MODELED]) with 68 ns [MODELED] Tier-2 union-find fallback |",
        f"| {B+110} | Wave-interference micromotion canceller & supervisory processor | Phase-matched RF/optical bounce-back micromotion suppression plus autonomous scheduling, cooling, and power gating |",
        f"| {B+112} | Mandatory opaque abrasive-filled potting compound | Hard thermoset epoxy/polyurethane with 30%-60% mineral abrasive [NOMINAL] permanently encapsulating control hardware |",
        f"| {B+114} | Continuous active tamper-detection sensor mesh | Six-face serpentine conductive trace and/or coiled optical fiber breach detector wired to zeroization circuit |",
        f"| {B+116} | Volatile key memory & hardware zeroization circuit | Battery-backed SRAM/register key store erased in < 1 microsecond [NOMINAL] via MOSFET discharge on tamper |",
        f"| {B+118} | Interlocked owner service port & telecom QFC interop trunk | Tamper-interlocked re-keying port and 1326 nm / 1550 nm optical frequency-conversion trunk to Type 1, Type 3, Dome & Data-Center racks |",
        f"| {B+200} | Trapped-ion assembly sequence flowchart | Six-step fabrication, alignment, cryo-UHV qualification, and tamper-potting sequence |",
        f"| {B+202} | Step 1 - Sacrificial prism & stacked-cup electrode fabrication | Multi-hole laser-shrunk prism fabrication and precision stacked-cup/half-pipe electrode machining |",
        f"| {B+204} | Step 2 - Open-middle trap & 3D collector alignment | Alignment of Y/star junctions ({B+8}), collector ({B+10}), and miss-intercept receivers ({B+12}) |",
        f"| {B+206} | Step 3 - Cryo-UHV shroud, collars, coils & thermal wrap | Sealing shroud ({B+2}), tapered-cone collars ({B+16}), magnetic coils ({B+14}), and foam/braid wrap ({B+18}) |",
        f"| {B+208} | Step 4 - Encoding, parity gate, golden-ratio & QEC coupling | Integration of encoder ({B+100}), parity gate ({B+102}), router ({B+104}), loops ({B+106}), and decoder ({B+108}) |",
        f"| {B+210} | Step 5 - UHV bakeout, cooldown & ion calibration | Bakeout, 4 K / 40 K cooldown, ion loading, anomalous heating (< 0.68 quanta/s middle [MODELED]) & 2Q gate tuning |",
        f"| {B+212} | Step 6 - Tamper mesh wrapping, potting & owner re-keying | Six-face mesh ({B+114}), opaque potting ({B+112}), < 1 us zeroization test ({B+116}), and owner provisioning ({B+118}) |",
        "",
        "### DETAILED DESCRIPTION - MODULES AND CONVERGED PERFORMANCE",
        f"{np()} **Open-Middle Trap Geometry and Cryo-UHV Shroud (FIG. {fig1}):** The 3D open-middle stacked-cup / half-pipe electrode stack ({B+4}) arranges opposing curved RF and segmented DC control electrodes around a central open optical waist, confining ion chain ({B+6}) while eliminating the opaque substrate occlusion of planar traps. Multi-branch Y-junctions and 6-way star/asterisk intersections ({B+8}) allow deterministic ion shuttling between storage, entangling-gate, and readout zones without linear-chain congestion. Operating inside a 4 K / 40 K cryogenic UHV shroud ({B+2}) with 3-axis magnetic clock-transition coils ({B+14}), self-centering tapered-cone OIS/gyro collars ({B+16}), and open-cell copper foam plus twisted/braided cooling wrap ({B+18}) suppresses anomalous motional heating to 2.1 worst, 0.68 middle, and 0.18 best quanta/s [MODELED] and lifts two-qubit gate fidelity to 99.81% worst, 99.94% middle, and 99.98% best [MODELED].",
        f"{np()} **3D Mirror/Prism Collector and Sacrificial Multi-Hole Fabrication (FIG. {fig1}):** Fluorescence emitted from ion chain ({B+6}) through the open-middle waist is gathered by 3D mirror and micro-drilled angled-aperture prism/reverse-prism collector ({B+10}). During manufacturing, sacrificial multi-hole prisms are patterned with color-tuned laser ablation to shrink aperture diameters uniformly across parallel arrays before final coating. Unabsorbed excitation light and mapped miss trajectories are captured by miss-intercept catch receivers ({B+12}) and fed back into golden-ratio [1, phi, phi^2, phi^3] coiled recirculation loops ({B+106}), conserving 85.80% worst, 91.87% middle, and 95.10% best optical pump energy [MODELED] while cutting combiner collisions 13.4x [MODELED] relative to integer-length loops.",
        f"{np()} **Polarization-Timed, Shaking/Distance, and 0/1/2 Parity Encoding (FIG. {fig2}):** Encoder ({B+100}) represents logical qubit states using polarization-controlled arrival timing, optionally combined with secular motional-shaking phase or controlled inter-ion spacing distance. Encoded optical streams enter split-path parity gate ({B+102}), where one branch handles 0/2 (zero/even) pulses and the opposing branch handles odd pulses (or reversed: 0/1 and evens). When more than two entry channels are active, rounding-first lowest-first optical buffer router ({B+104}) routes the first rounded arrival into the lowest-occupancy filler lane, reducing switching load and smoothing burst skew. Syndrome photons pass to 9-barrel 120-degree tripod optical QEC decoder ({B+108}) (3.68 ns middle decode [MODELED]; 68 ns Tier-2 union-find fallback [MODELED]). Supervisory control processor and wave-interference bounce-back micromotion canceller ({B+110}) coordinate cooling cycles, shuttling bursts, and utilization (83.0% worst, 92.4% middle, 96.5% best [MODELED]).",
        f"{np()} **Cross-System Tie-Ins and Mandatory Hardware Tamper Protection (FIG. {fig2}):** Telecom-band quantum frequency-conversion (QFC) optical interop trunk ({B+118}) links the trapped-ion node at 1326 nm / 1550 nm [NOMINAL] to Type 1 solid-state hybrid nodes, Type 3 pure 3D all-photonic nodes, overhead space-relay dome canopies, and earth-sheltered data-center racks via standardized rack rails. All supervisory logic ({B+110}) and volatile cryptographic key memory ({B+116}) are permanently encapsulated in mandatory opaque abrasive-filled potting compound ({B+112}) bounded on all six internal faces by active tamper-detection sensor mesh ({B+114}), which triggers sub-microsecond hardware key zeroization ({B+116}) upon any physical intrusion, drilling, solvent exposure, or unauthorized opening of service port ({B+118}).",
        "",
        "### BEST MODE AND STEP-BY-STEP ASSEMBLY SEQUENCE (FIG. " + str(fig3) + ")",
        f"{np()} In the best mode, trapped-ion system ({B+0}) operates at 4 K / 40 K cryo-UHV with stacked-cup/half-pipe open-middle electrodes ({B+4}), 86.80% middle fluorescence collection ({B+10}) [MODELED], polarization-timed plus 0/2-vs-odds parity routing ({B+100}-{B+104}), golden-ratio optical recirculation ({B+106}), 9-barrel tripod optical QEC ({B+108}), and mandatory potted tamper zeroization ({B+112}-{B+116}). Assembly ({B+200}) proceeds sequentially: Step 1 ({B+202}) fabricates sacrificial multi-hole laser-shrunk prism collectors and stacked-cup/half-pipe RF/DC electrodes; Step 2 ({B+204}) aligns Y/star junctions ({B+8}), collector ({B+10}), and miss-catch receivers ({B+12}); Step 3 ({B+206}) seals cryo-UHV shroud ({B+2}) with tapered-cone OIS/gyro collars ({B+16}), 3-axis magnetic coils ({B+14}), and copper-foam/braid thermal wrap ({B+18}); Step 4 ({B+208}) couples encoder ({B+100}), parity gate ({B+102}), buffer router ({B+104}), golden-ratio loops ({B+106}), and 9-barrel QEC decoder ({B+108}); Step 5 ({B+210}) performs UHV bakeout, 4 K / 40 K cooldown, ion loading, and heating/micromotion calibration; Step 6 ({B+212}) wraps six-face active tamper mesh ({B+114}), pours opaque potting ({B+112}), verifies < 1 us key zeroization ({B+116}), and completes authenticated owner re-keying via port ({B+118}).",
        "",
    ]
    return "\n".join(lines), p

def make_part_pure_photonic(part_label, fig1, fig2, fig3, C, p_start):
    p = p_start
    def np():
        nonlocal p
        s = f"[{p:04d}]"
        p += 1
        return s
    lines = [
        f"# {part_label} - MODULAR PURE 3D ALL-PHOTONIC ZERO-VACUUM QUANTUM COMPUTING SYSTEM (FIG. {fig1} - FIG. {fig3})",
        "",
        "### TECHNICAL FIELD",
        f"{np()} This standalone modular disclosure relates to linear-optical and fusion-based photonic quantum computing, and more specifically to a zero-vacuum pure 3D all-photonic quantum processor combining volumetric 3D mirror/prism and reverse-prism routing with micro-drilled multi-aperture arrays, multiplexed Type-II photonic fusion gates, golden-ratio coiled optical recirculation loops, cryogenic Euler-bend racetrack trimmers, split-path 0/1 and 2 parity routing, multi-barrel tripod optical QEC decoding, an isolated compact 2-4 K cryo-SNSPD readout pod, and mandatory hardware tamper protection.",
        "",
        "### BACKGROUND",
        f"{np()} Prior photonic quantum processors rely on 2D planar waveguide wafers where waveguide crossings, bends, and unmultiplexed probabilistic Type-II fusion gates (50% single-attempt upper bound [PUBLISHED]; 28.00%-44.50% net baseline with loss [MODELED]) cause rapid photon loss. Standard integer-length fiber interleaving loops suffer periodic least-common-multiple arrival pile-ups (75.89% combiner collision rate [MODELED]), while placing entire optical switching networks inside vacuum or large cryostats multiplies system cost and thermal load.",
        "",
        "### BRIEF SUMMARY",
        f"{np()} The disclosed pure 3D all-photonic quantum computing system ({C+0}) eliminates vacuum chambers and UHV pumping entirely (0.0 W vacuum power [NOMINAL]) by routing photonic qubits through a zero-vacuum volumetric 3D optical routing chassis ({C+2}) built around 3D mirror, prism, and reverse-prism blocks with micro-drilled angled/coated apertures ({C+4}), multi-opening 2/4/6/8+ laser-matched port arrays ({C+6}), and Y/star/asterisk 3D optical couplers ({C+8}).",
        f"{np()} Multiplexed Type-II photonic fusion gates ({C+10}, M=6 spatial/temporal modes [NOMINAL]) fed by switched delay multiplexers ({C+12}) and Euler-bend racetrack BTO/TFLN phase/frequency trimmers ({C+14}, R=80 um, 0.04642 dB/pass, 810 mW continuous / 8.10 mW at 1% duty cycle [MODELED]) raise end-to-end transmission to 86.20% worst, 93.10% middle, and 96.60% best [MODELED] and effective multiplexed fusion probability to 86.80% worst, 94.60% middle, and 97.90% best [MODELED]. Failed or unheralded fusion photons are intercepted by mapped miss-catch receivers ({C+16}) and recycled through golden-ratio [1, phi, phi^2, phi^3] coiled recirculation loops ({C+100}), cutting combiner collisions to 6.80% worst, 4.85% middle, and 3.10% best [MODELED] (down from 75.89% integer-loop baseline). Only a compact, isolated 2-4 K superconducting nanowire single-photon detector (cryo-SNSPD) pod ({C+106}, 92.50% worst / 96.20% middle / 98.20% best detection efficiency [MODELED]) requires cold-plate operation. Split-path 0/1/2 parity routing ({C+102}), 9-barrel tripod optical QEC decoding ({C+104}, 3.5506 ns middle [MODELED]), supervisory burst control ({C+108}), and mandatory opaque potted tamper-zeroizing hardware ({C+110}-{C+116}) complete the standalone module.",
        "",
        "### BRIEF DESCRIPTION OF THE DRAWINGS",
        f"{np()} FIG. {fig1} is a schematic architecture diagram of the pure 3D all-photonic zero-vacuum quantum computing system ({C+0}), showing the zero-vacuum 3D routing chassis ({C+2}), micro-drilled 3D mirror/prism block ({C+4}), multi-opening 2/4/6/8+ port array ({C+6}), Y/star optical couplers ({C+8}), M=6 multiplexed Type-II fusion gate array ({C+10}), switched delay multiplexer ({C+12}), Euler-bend racetrack trimmer ({C+14}), mapped miss-intercept catch bank ({C+16}), and tapered-cone OIS/gyro couplers ({C+18}).",
        f"{np()} FIG. {fig2} is a functional block diagram of the golden-ratio coiled recirculation bank ({C+100}), split-path 0/1/2 parity gate with rounding-first buffer ({C+102}), 9-barrel tripod optical QEC decoder ({C+104}), compact isolated 2-4 K cryo-SNSPD pod ({C+106}), supervisory control processor ({C+108}), mandatory opaque potted tamper enclosure ({C+110}), six-face active tamper mesh ({C+112}), volatile key memory and hardware zeroization circuit ({C+114}), interlocked owner service port ({C+116}), and telecom-band Racklink optical interop trunk ({C+118}).",
        f"{np()} FIG. {fig3} is a step-by-step fabrication, optical calibration, and tamper-potting assembly flowchart ({C+200}) comprising Steps 1 through 6 ({C+202}-{C+212}).",
        "",
        "### COMPLETE BI-DIRECTIONALLY MATCHED BILL OF PARTS AND REFERENCE NUMERALS",
        "| Numeral | Component Name | Function & Key Parameters |",
        "|---:|---|---|",
        f"| {C+0} | Pure 3D all-photonic zero-vacuum quantum computing system | Top-level standalone and modularly interconnectable zero-vacuum photonic quantum node |",
        f"| {C+2} | Zero-vacuum volumetric 3D optical routing chassis | Thermally stabilized ambient-pressure optical frame eliminating UHV chambers and pumps (0.0 W UHV [NOMINAL]) |",
        f"| {C+4} | 3D mirror, prism & reverse-prism routing block | Volumetric beam-steering block with micro-drilled angled/coated apertures fabricated via sacrificial laser shrinkage |",
        f"| {C+6} | Multi-opening 2/4/6/8+ laser-matched optical port array | Parallel aperture ports scaled to laser beam waist for lossless multi-channel optical entry and exit |",
        f"| {C+8} | Y-junction and 6-way star/asterisk 3D optical couplers | Multi-branch non-planar optical routing junctions reducing 2D waveguide crossing losses |",
        f"| {C+10} | Multiplexed Type-II photonic fusion gate array | M=6 spatial/temporal multiplexed Bell/fusion gates reaching 94.60% middle fusion probability [MODELED] |",
        f"| {C+12} | Switched optical delay multiplexer & photon source bank | Resource-state single-photon/entangled-pair emitters with active temporal/spatial switching |",
        f"| {C+14} | Euler-bend racetrack BTO/TFLN phase/frequency trimmer | Low-loss electro-optic trimmer (R=80 um, 0.04642 dB/pass, 810 mW continuous / 8.10 mW at 1% duty [MODELED]) |",
        f"| {C+16} | Mapped miss-intercept catch receiver bank | Trajectory-mapped optical receivers capturing failed/unheralded fusion photons for golden-ratio reuse |",
        f"| {C+18} | Self-centering tapered-cone optical couplers with OIS/gyro | Precision expanded-beam mechanical couplers with active tip-tilt vibration stabilization |",
        f"| {C+100} | Golden-ratio [1, phi, phi^2, phi^3] coiled recirculation bank | Four interlocking irrational-ratio delay loops lowering collision rate to 4.85% middle [MODELED] (from 75.89%) |",
        f"| {C+102} | Split-path 0/1/2 parity gate & rounding-first filler buffer | Parallel Setup A (0/2 vs odds) or Setup B (0/1 vs evens) entry router balancing skewed photon bursts |",
        f"| {C+104} | 9-barrel 120-deg tripod optical QEC decoder | Parallel optical color-code syndrome decoder (3.5506 ns middle [MODELED]) with 68 ns [MODELED] Tier-2 fallback |",
        f"| {C+106} | Compact isolated 2-4 K cryo-SNSPD detector pod | Dedicated cold-plate superconducting nanowire detector array (96.20% middle efficiency [MODELED]) decoupled from ambient routing |",
        f"| {C+108} | Supervisory control processor | Autonomous burst scheduling, fusion switch timing, thermal/power gating (93.2% middle utilization [MODELED]) |",
        f"| {C+110} | Mandatory tamper-protected opaque potted enclosure | Hard abrasive-filled opaque thermoset potting (30%-60% mineral grit [NOMINAL]) sealing control electronics |",
        f"| {C+112} | Continuous active tamper-detection sensor mesh | Six-face serpentine conductive trace and/or optical fiber breach sensor wired directly to zeroization MOSFETs |",
        f"| {C+114} | Volatile key memory & hardware zeroization circuit | Battery-backed SRAM/register key store erased in < 1 microsecond [NOMINAL] upon tamper detection |",
        f"| {C+116} | Interlocked owner service port | Tamper-interlocked physical access port for authenticated owner key provisioning |",
        f"| {C+118} | Telecom-band (1326 nm / 1550 nm) Racklink interop trunk | Optical trunk interconnecting Type 3 with Type 1 solid hybrid, Type 2 trapped-ion, Dome & Data-Center hubs |",
        f"| {C+200} | Pure 3D all-photonic assembly sequence flowchart | Six-step fabrication, optical alignment, calibration, and tamper-potting sequence |",
        f"| {C+202} | Step 1 - Sacrificial multi-hole prism & aperture fabrication | Laser-shrunk sacrificial prism processing and micro-drilled 2/4/6/8+ aperture coating |",
        f"| {C+204} | Step 2 - 3D routing chassis, ports & Y/star alignment | Mounting routing block ({C+4}), port array ({C+6}), and Y/star couplers ({C+8}) inside chassis ({C+2}) |",
        f"| {C+206} | Step 3 - Fusion gates, Euler racetracks & golden-ratio coils | Integrating M=6 fusion gates ({C+10}), mux ({C+12}), trimmers ({C+14}), miss receivers ({C+16}), and coils ({C+100}) |",
        f"| {C+208} | Step 4 - Parity gate, 9-barrel QEC & cryo-SNSPD coupling | Connecting parity gate ({C+102}), QEC decoder ({C+104}), processor ({C+108}), and 2-4 K SNSPD pod ({C+106}) |",
        f"| {C+210} | Step 5 - Zero-vacuum transmission & collision calibration | Verifying 93.10% middle transmission, 94.60% fusion probability, and 4.85% collision rate [MODELED] |",
        f"| {C+212} | Step 6 - Tamper mesh wrapping, potting & owner re-keying | Six-face mesh ({C+112}), opaque potting ({C+110}), < 1 us zeroization test ({C+114}), and owner provisioning ({C+116}) |",
        "",
        "### DETAILED DESCRIPTION - MODULES AND CONVERGED PERFORMANCE",
        f"{np()} **Zero-Vacuum 3D Volumetric Routing and Micro-Drilled Prism Arrays (FIG. {fig1}):** Pure 3D all-photonic system ({C+0}) operates its entire beam-steering, multiplexing, and fusion network inside zero-vacuum volumetric 3D optical routing chassis ({C+2}), eliminating UHV chambers, ion pumps, and vacuum bakeouts (0.0 W UHV overhead [NOMINAL]). Incoming photon streams enter through multi-opening 2/4/6/8+ laser-matched port arrays ({C+6}) into 3D mirror, prism, and reverse-prism routing block ({C+4}), whose micro-drilled angled and reflectively coated apertures distribute optical beams in three dimensions without 2D waveguide-crossing insertion losses. Sacrificial multi-hole prisms are laser-shrunk during manufacturing to produce uniform sub-millimeter/micron aperture spreads at high throughput. Y-junction and 6-way star/asterisk 3D couplers ({C+8}) feed tapered-cone OIS/gyro module couplers ({C+18}), sustaining 86.20% worst, 93.10% middle, and 96.60% best end-to-end transmission [MODELED].",
        f"{np()} **Multiplexed Fusion Gates, Euler Racetracks, and Golden-Ratio Recirculation (FIG. {fig1}-FIG. {fig2}):** Switched optical delay multiplexer and resource-state photon source bank ({C+12}) drive multiplexed Type-II photonic fusion gate array ({C+10}, M=6 spatial/temporal modes [NOMINAL]), lifting effective fusion probability to 86.80% worst, 94.60% middle, and 97.90% best [MODELED]. Spectral and phase matching across channels uses cryogenic/low-loss Euler-bend racetrack BTO/TFLN trimmers ({C+14}, R=80 um, 0.04642 dB/pass, 810 mW continuous / 8.10 mW at 1% duty cycle [MODELED]). Rather than discarding failed or unheralded fusion photons, mapped miss-intercept catch receivers ({C+16}) route recaptured pulses into golden-ratio [1, phi, phi^2, phi^3] coiled recirculation loop bank ({C+100}), reducing combiner collisions from 75.89% (integer loops) down to 6.80% worst, 4.85% middle, and 3.10% best [MODELED].",
        f"{np()} **Split-Path 0/1/2 Parity Routing, 9-Barrel Tripod QEC, and Isolated Cryo-SNSPD Pod (FIG. {fig2}):** Photonic qubit frames enter split-path parity gate ({C+102}), separating 0/2-vs-odds (or 0/1-vs-evens) lanes with a rounding-first lowest-first optical filler buffer. Syndrome readout feeds 9-barrel 120-degree tripod optical QEC decoder ({C+104}) (4.60 ns worst, 3.5506 ns middle, 2.88 ns best decode [MODELED]; 68 ns Tier-2 fallback [MODELED]). Final photon-number/herald detection occurs inside compact isolated 2-4 K cryo-SNSPD detector pod ({C+106}, 92.50% worst / 96.20% middle / 98.20% best detection efficiency [MODELED]), keeping cryogenic volume small while leaving the 3D optical chassis ({C+2}) at ambient pressure. Supervisory control processor ({C+108}) schedules bursts, fusion switches, and power gating to 84.0% worst, 93.2% middle, and 97.1% best utilization [MODELED].",
        f"{np()} **Cross-System Tie-Ins and Mandatory Hardware Tamper Protection (FIG. {fig2}):** Telecom-band Racklink optical interop trunk ({C+118}) connects Type 3 pure 3D all-photonic nodes at 1326 nm / 1550 nm [NOMINAL] directly to Type 1 solid-state hybrid nodes, Type 2 trapped-ion nodes, overhead space-relay dome canopies, and earth-sheltered data-center racks. Mandatory tamper-protected enclosure ({C+110}) permanently encapsulates supervisory control processor ({C+108}) and volatile key-storage memory ({C+114}) in opaque abrasive-filled potting compound wrapped on all six faces by continuous active tamper-detection sensor mesh ({C+112}), triggering < 1 microsecond hardware key zeroization ({C+114}) upon breach or unauthorized opening of interlocked owner service port ({C+116}).",
        "",
        "### BEST MODE AND STEP-BY-STEP ASSEMBLY SEQUENCE (FIG. " + str(fig3) + ")",
        f"{np()} In the best mode, pure 3D all-photonic system ({C+0}) runs zero-vacuum volumetric prism/mirror routing ({C+2}-{C+8}) with M=6 multiplexed Type-II fusion gates ({C+10}), Euler-bend racetrack trimmers ({C+14}), golden-ratio coiled recirculation ({C+100}, 4.85% middle collision rate [MODELED]), split-path 0/1/2 parity routing ({C+102}), 9-barrel tripod QEC ({C+104}), isolated 2-4 K cryo-SNSPD pod ({C+106}), and mandatory potted tamper zeroization ({C+110}-{C+116}). Assembly ({C+200}) proceeds sequentially: Step 1 ({C+202}) fabricates sacrificial multi-hole laser-shrunk prisms and coated 2/4/6/8+ aperture arrays; Step 2 ({C+204}) mounts routing block ({C+4}), ports ({C+6}), and Y/star couplers ({C+8}) in chassis ({C+2}); Step 3 ({C+206}) integrates M=6 fusion gates ({C+10}), delay mux ({C+12}), Euler racetracks ({C+14}), miss receivers ({C+16}), and golden-ratio coils ({C+100}); Step 4 ({C+208}) couples parity gate ({C+102}), 9-barrel QEC ({C+104}), processor ({C+108}), and isolated 2-4 K SNSPD pod ({C+106}); Step 5 ({C+210}) verifies zero-vacuum transmission (93.10% middle), fusion probability (94.60% middle), and collision suppression (4.85% middle) [MODELED]; Step 6 ({C+212}) wraps six-face tamper mesh ({C+112}), pours opaque potting ({C+110}), tests < 1 us key zeroization ({C+114}), and completes owner key provisioning via port ({C+116}).",
        "",
    ]
    return "\n".join(lines), p

def md_to_pdf(md_text, out_pdf, header_left, header_right):
    doc = SimpleDocTemplate(out_pdf, pagesize=letter, leftMargin=60, rightMargin=60, topMargin=62, bottomMargin=54)
    st_h1 = ParagraphStyle("H1", fontName="Times-Bold", fontSize=12, leading=14.5, spaceBefore=10, spaceAfter=5, alignment=TA_LEFT)
    st_h2 = ParagraphStyle("H2", fontName="Times-Bold", fontSize=10.5, leading=13, spaceBefore=8, spaceAfter=4)
    st_h3 = ParagraphStyle("H3", fontName="Times-Bold", fontSize=9.8, leading=12.2, spaceBefore=6, spaceAfter=3)
    st_body = ParagraphStyle("Body", fontName="Times-Roman", fontSize=9.5, leading=11.8, spaceAfter=4, alignment=TA_JUSTIFY)
    st_cell = ParagraphStyle("Cell", fontName="Times-Roman", fontSize=8.0, leading=9.6)
    st_cellb = ParagraphStyle("CellB", fontName="Times-Bold", fontSize=8.0, leading=9.6)

    def fmt_inline(s):
        s = escape(s)
        s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
        s = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", s)
        return s

    story = []
    lines = md_text.splitlines()
    i = 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("|") and i + 1 < len(lines) and lines[i+1].strip().startswith("|---"):
            rows = []
            hdr = [c.strip() for c in ln.strip().strip("|").split("|")]
            rows.append([Paragraph(fmt_inline(c), st_cellb) for c in hdr])
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                cols = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                while len(cols) < len(hdr): cols.append("")
                rows.append([Paragraph(fmt_inline(c), st_cell) for c in cols[:len(hdr)]])
                i += 1
            ncols = len(hdr)
            avail = 492.0
            if ncols == 3:
                cw = [52.0, 155.0, avail - 207.0]
            else:
                cw = [avail / ncols] * ncols
            t = Table(rows, colWidths=cw, repeatRows=1)
            t.setStyle(TableStyle([
                ("GRID", (0,0), (-1,-1), 0.4, colors.black),
                ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#EFEFEF")),
                ("VALIGN", (0,0), (-1,-1), "TOP"),
                ("TOPPADDING", (0,0), (-1,-1), 2.5),
                ("BOTTOMPADDING", (0,0), (-1,-1), 2.5),
                ("LEFTPADDING", (0,0), (-1,-1), 3.5),
                ("RIGHTPADDING", (0,0), (-1,-1), 3.5),
            ]))
            story.append(t)
            story.append(Spacer(1, 5))
            continue
        if ln.startswith("# "):
            if story: story.append(Spacer(1, 6))
            story.append(Paragraph(fmt_inline(ln[2:].strip()), st_h1))
        elif ln.startswith("## "):
            story.append(Paragraph(fmt_inline(ln[3:].strip()), st_h2))
        elif ln.startswith("### ") or ln.startswith("#### ") or ln.startswith("##### "):
            txt = re.sub(r"^#+\s*", "", ln)
            story.append(Paragraph(fmt_inline(txt), st_h3))
        elif ln.strip() == "---":
            story.append(Spacer(1, 4))
        else:
            story.append(Paragraph(fmt_inline(ln), st_body))
        i += 1

    class NumberedCanvas(doc.__class__):
        pass

    from reportlab.pdfgen import canvas as rl_canvas
    class PageNumCanvas(rl_canvas.Canvas):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self._saved_page_states = []
        def showPage(self):
            self._saved_page_states.append(dict(self.__dict__))
            self._startPage()
        def save(self):
            num_pages = len(self._saved_page_states)
            for state in self._saved_page_states:
                self.__dict__.update(state)
                self.setFont("Helvetica", 8.5)
                self.drawString(60, letter[1] - 40, header_left)
                if header_right:
                    self.drawRightString(letter[0] - 60, letter[1] - 40, header_right)
                self.drawCentredString(letter[0] / 2.0, 32, f"Page {self._pageNumber} of {num_pages}")
                super().showPage()
            super().save()

    doc.build(story, canvasmaker=PageNumCanvas)
    os.chmod(out_pdf, 0o600)

# --- 1. UPDATE MYSTERIUM-BUNDLE-001 ---
b_orig_md = open("/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-001/backups-pre-all3-quantum-/01-MYSTERIUM-BUNDLE-001-SPECIFICATION.md").read()
abs_idx = b_orig_md.rfind("## ABSTRACT")
b_head = b_orig_md[:abs_idx].rstrip()
b_abs = b_orig_md[abs_idx:]
p5_md, next_p = make_part_trapped_ion("PART V", 23, 24, 25, 5100, 181)
p6_md, next_p = make_part_pure_photonic("PART VI", 26, 27, 28, 6100, next_p)
b_abs_upd = b_abs.rstrip() + " The disclosure further includes standalone modular Part V (2D/3D open-middle stacked-cup/half-pipe trapped-ion quantum computing system with 3D mirror/prism collection, polarization-timed and 0/1/2 parity encoding, golden-ratio recirculation, 9-barrel tripod optical QEC, and mandatory potted tamper zeroization) and standalone modular Part VI (zero-vacuum pure 3D all-photonic quantum computing system with micro-drilled prism routing, M=6 multiplexed Type-II fusion gates, Euler-bend racetrack trimmers, golden-ratio recirculation, isolated 2-4 K cryo-SNSPD readout pod, and mandatory potted tamper zeroization), each interoperable across 1326 nm / 1550 nm Racklink optical trunks.\n"
b_new_md = b_head + "\n\n" + p5_md + "\n" + p6_md + "\n" + b_abs_upd
# Clean any em-dashes just in case
b_new_md = b_new_md.replace("\u2014", "-").replace("\u2013", "-")
b_md_path = "/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-001/01-MYSTERIUM-BUNDLE-001-SPECIFICATION.md"
b_pdf_path = "/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-001/01-MYSTERIUM-BUNDLE-001-SPECIFICATION.pdf"
open(b_md_path, "w").write(b_new_md); os.chmod(b_md_path, 0o600)
md_to_pdf(b_new_md, b_pdf_path, "Attorney Docket No.: MYSTERIUM-BUNDLE-001", "")

# --- 2. UPDATE MYSTERIUM-Q4K-001 (Standalone All-3-Quantum-Types Packet) ---
q_orig_md = open("/workspace/legal/provisional-packets-new/MYSTERIUM-Q4K-001/backups-pre-all3-quantum-/01-MYSTERIUM-Q4K-001-SPECIFICATION.md").read()
q_abs_idx = q_orig_md.rfind("## ABSTRACT")
q_head = q_orig_md[:q_abs_idx].rstrip()
q_abs = q_orig_md[q_abs_idx:]
qp2_md, q_next_p = make_part_trapped_ion("PART II", 7, 8, 9, 700, 54)
qp3_md, q_next_p = make_part_pure_photonic("PART III", 10, 11, 12, 1000, q_next_p)
q_abs_upd = q_abs.rstrip() + " Standalone modular Part II discloses a 2D/3D open-middle stacked-cup/half-pipe cryo-UHV trapped-ion quantum computing system (700) with 3D mirror/prism fluorescence collection (710), polarization-timed/shaking/distance and 0/1/2 parity encoding (800-804), golden-ratio recirculation (806), 9-barrel tripod QEC (808), and mandatory potted tamper zeroization (812-816). Standalone modular Part III discloses a zero-vacuum pure 3D all-photonic quantum computing system (1000) with micro-drilled 3D prism/mirror routing (1004), M=6 multiplexed Type-II fusion gates (1010), Euler-bend racetrack trimmers (1014), golden-ratio recirculation (1100), isolated 2-4 K cryo-SNSPD pod (1106), and mandatory potted tamper zeroization (1110-1114).\n"
q_new_md = q_head + "\n\n" + qp2_md + "\n" + qp3_md + "\n" + q_abs_upd
q_new_md = q_new_md.replace("\u2014", "-").replace("\u2013", "-")
q_md_path = "/workspace/legal/provisional-packets-new/MYSTERIUM-Q4K-001/01-MYSTERIUM-Q4K-001-SPECIFICATION.md"
q_pdf_path = "/workspace/legal/provisional-packets-new/MYSTERIUM-Q4K-001/01-MYSTERIUM-Q4K-001-SPECIFICATION.pdf"
open(q_md_path, "w").write(q_new_md); os.chmod(q_md_path, 0o600)
md_to_pdf(q_new_md, q_pdf_path, "PROVISIONAL PATENT APPLICATION SPECIFICATION", "Docket: MYSTERIUM-Q4K-001")

from pypdf import PdfReader
print("BUNDLE spec pages:", len(PdfReader(b_pdf_path).pages))
print("Q4K spec pages:", len(PdfReader(q_pdf_path).pages))