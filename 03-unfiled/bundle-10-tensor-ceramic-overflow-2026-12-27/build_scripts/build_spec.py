#!/usr/bin/env python3
"""Build USPTO Provisional Patent Specification PDF for MYSTERIUM-BUNDLE-10.
Strictly ASCII hyphens (no em-dash or en-dash), 100% numeral match with 6-sheet drawings,
all Step 4 open combinations carried in, Tier C/M/P multi-option tables, honest physics,
and zero forbidden/restricted terms.
"""
import os
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Preformatted
)
from reportlab.lib import colors
import sys
sys.path.insert(0, '/workspace/legal/bundle-10-tensor-ceramic-overflow-2026-12-27/build_scripts')
from part8_content import PART8_BRIEF, PART8_BODY, PART8_CLAIMS
from appendix_8f import APPX

os.umask(0o077)
OUT_PDF = "/workspace/legal/bundle-10-tensor-ceramic-overflow-2026-12-27/04-SPECIFICATION-BUNDLE-10.pdf"
DOCKET = "MYSTERIUM-BUNDLE-10"
TITLE = (
    "HOLDGATE TENSOR ENGINE, 3D CUBE, CERAMIC-HEX PANEL, OVERFLOW & SANDWICHED LANES, 3D CONICAL X-HUB & MORPHING EXITS, GEM-SILICON & ADAPTIVE SUBSTRATES, AND MULTI-PLANE CUDA FALLBACK, FORMAL SAFETY & DECEPTION CONTROL ARCHITECTURE"
)

def header_footer(canvas, doc):
    canvas.saveState
    canvas.setFont("Times-Roman", 9)
    canvas.drawString(1.0 * inch, 10.5 * inch, f"Docket No.: {DOCKET}")
    canvas.drawRightString(7.5 * inch, 10.5 * inch, "PROVISIONAL PATENT APPLICATION")
    canvas.line(1.0 * inch, 10.42 * inch, 7.5 * inch, 10.42 * inch)
    canvas.drawCentredString(4.25 * inch, 0.55 * inch, f"- {doc.page} -")
    canvas.restoreState

styles = getSampleStyleSheet
S_TITLE = ParagraphStyle("TitleUSPTO", fontName="Times-Bold", fontSize=13, leading=16, alignment=TA_CENTER, spaceAfter=10)
S_META  = ParagraphStyle("MetaUSPTO",  fontName="Times-Roman", fontSize=10, leading=13, alignment=TA_CENTER, spaceAfter=12)
S_H1    = ParagraphStyle("H1USPTO",    fontName="Times-Bold", fontSize=11.5, leading=14, alignment=TA_LEFT, spaceBefore=12, spaceAfter=5)
S_H2    = ParagraphStyle("H2USPTO",    fontName="Times-Bold", fontSize=10.5, leading=13, alignment=TA_LEFT, spaceBefore=9, spaceAfter=4)
S_BODY  = ParagraphStyle("BodyUSPTO",  fontName="Times-Roman", fontSize=10, leading=13.5, alignment=TA_JUSTIFY, spaceAfter=6)
S_BUL   = ParagraphStyle("BulUSPTO",   fontName="Times-Roman", fontSize=10, leading=13.0, alignment=TA_JUSTIFY, leftIndent=16, spaceAfter=4)
S_CLAIM = ParagraphStyle("ClaimUSPTO", fontName="Times-Roman", fontSize=10, leading=13.2, alignment=TA_JUSTIFY, leftIndent=14, firstLineIndent=-14, spaceAfter=5)
_CELL   = ParagraphStyle("CellUSPTO",  fontName="Times-Roman", fontSize=7.8, leading=9.5, alignment=TA_LEFT)
_CELL_H = ParagraphStyle("CellHUSPTO", fontName="Times-Bold",  fontSize=7.8, leading=9.5, alignment=TA_LEFT)
S_CODE  = ParagraphStyle("CodeUSPTO",  fontName="Courier",     fontSize=7.0, leading=8.4, alignment=TA_LEFT, leftIndent=8, spaceBefore=3, spaceAfter=6)

def P(txt, style=S_BODY):
    return Paragraph(escape(txt), style)

def B(txt):
    return Paragraph(escape(txt), S_BUL)

def make_table(rows, col_widths):
    wrapped = [
        [Paragraph(escape(str(c)), _CELL_H if r == 0 else _CELL) for c in row]
        for r, row in enumerate(rows)
    ]
    t = Table(wrapped, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.92, 0.92, 0.92)),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t

def build:
    doc = SimpleDocTemplate(
        OUT_PDF, pagesize=letter,
        leftMargin=1.0 * inch, rightMargin=1.0 * inch,
        topMargin=0.85 * inch, bottomMargin=0.8 * inch,
        title=TITLE, author="the project",
    )
    story = []

    # Title block
    story.append(P(TITLE, S_TITLE))
    story.append(P("  |  Docket No.: MYSTERIUM-BUNDLE-10", S_META))

    # 1. Cross-Reference & Field
    story.append(P("1. CROSS-REFERENCE TO RELATED APPLICATIONS AND FIELD OF THE INVENTION", S_H1))
    story.append(P(
        "This provisional patent application relates to civilian compute-acceleration arithmetic, "
        "three-dimensional compute interconnects, curved ceramic-composite structural enclosures and marine panels, "
        "and power-gated congestion-managed data lanes. Part I optionally interoperates with the "
        "previously filed compatibility-bridging GPU software platform (U.S. Provisional App. No. 64/205,094) "
        "and deterministic hardware-routed identity fabric, while Part II builds upon the tunable ceramic skin "
        "family disclosed in U.S. Provisional App. No. 64/235,176 to enable tight curved-hull and enclosure "
        "flexing with ductile backing. All architectures disclosed herein are strictly civilian commercial, "
        "industrial, marine, transportation, and data-center engineering systems."
    ))

    # 2. Background
    story.append(P("2. BACKGROUND AND TECHNICAL PROBLEMS SOLVED", S_H1))
    story.append(P(
        "Modern artificial-intelligence inference, scientific matrix multiplication, and heterogeneous GPU/TPU "
        "workloads face three linked engineering bottlenecks. First, pushing matrix arithmetic down to 4-bit "
        "or 8-bit lanes saves memory bandwidth and silicon area, but standard rounding and truncation throw away "
        "fractional remainders on every step, causing severe accumulator drift across long dot products and early-exit "
        "branches. Second, flat two-dimensional compute arrays suffer from long corner-to-corner wire hops as "
        "lane counts scale into the thousands, wasting interconnect energy. Third, sizing on-chip or rack-level "
        "compute lanes for rare peak traffic bursts wastes continuous static power during nominal load, whereas "
        "narrow fixed-width lanes drop operations or spike tail latency during transient jams. Independently, "
        "hard structural ceramic skins resist corrosion, fire, and abrasion, yet rigid flat ceramic plates crack "
        "when bent over curved marine hulls, electric-vehicle battery pans, or impact-prone industrial compute "
        "enclosures unless decoupled into small articulating tiles backed by a compliant core and ductile load-spreader."
    ))

    # 3. Summary
    story.append(P("3. SUMMARY OF THE INVENTION", S_H1))
    story.append(P(
        "The present disclosure unites four modular, independently deployable and jointly integrable civilian "
        "engineering subsystems into a single cohesive platform:"
    ))
    story.append(B(
        "Part I - HoldGate + Per-Lane Carry Tensor Math Engine and 3D Compute Cube (FIGS. 1-3): "
        "A streaming low-bit tensor engine (100) pairing a compatibility-bridging front-door interface (102) "
        "with a dynamic block scale-down gate (104), parallel fused multiply-add (MAC) streaming lanes (106), "
        "low-bit accumulator registers (108), and independent per-lane T=1 digital residual-carry buckets (110) "
        "with quantum release feedback (112). Subtraction is handled as signed addition and division via reciprocal "
        "multiplication at a dedicated gate (118) so fast lanes execute pure MAC speed. At an early-exit HoldGate "
        "branch (114) or an end HoldGate flush and boost unit (116), held digital remainders are flushed exactly "
        "(zero accumulator drift relative to quantized inputs) and dynamically boosted back to full range. "
        "Lanes, fused tolls, and precision/wavelength tiers map onto a 3D compute cube (300) with distributed "
        "inter-layer cooling (308) and an optional optical-crystal core (310) coupled to a bonded-silicon-edge "
        "HoldGate register strip (312)."
    ))
    story.append(B(
        "Part II - Curved Ceramic-Hex Tube-Foam Sandwich Panel (FIGS. 4-5): "
        "A buoyant, corrosion-immune, curve-conforming composite panel (400) combining 10 mm-radius (20 mm width) "
        "hexagonal ceramic outer tiles (402) joined by compliant elastomeric/resin seams (404) and pre-mounted "
        "on a flexible braided carrier sheet (406), bonded over a roll-packed braided basalt/silica tube core (408) "
        "infused with resin and closed-cell structural buoyancy foam (410), a galvanic-isolation barrier (412), "
        "a thin ductile backing sheet (414) of 1.0-1.5 mm A36 mild steel, 1.5-2.0 mm 5083/5052 marine aluminum, "
        "or 4 mm E-glass/vinyl-ester laminate, and an optional diagnostic/identity sensor bus (416)."
    ))
    story.append(B(
        "Part III - Power-Gated Congestion-Triggered Overflow Lane (FIG. 6): "
        "A multi-lane tensor and data highway (600) comprising always-active primary straight lanes (602) flanked "
        "by segmented outward-widening overflow shoulder lanes (610) controlled by an input queue and HoldGate "
        "congestion monitor (604), a hysteresis watermark controller (606), a power-gating supply switch (608), "
        "and a congestion diverter gate (612) feeding a combined drain output (614). Shoulder lanes remain "
        "power-gated OFF under nominal traffic and wake strictly during congestion jams to drain bursts with "
        "zero dropped operations while saving 11.49% to 27.34% static power versus always-on wide lanes."
    ))

    story.append(B(
        "Part IV - Sandwiched Heterogeneous Sub-1/Wide Lanes, In-Road Whole-Lane Switching, Inverse Path-Length "
        "Balancing, and Collatz-Guided Chunked Scale-Folding (FIGS. 7-8): "
        "A standalone, independently deployable (and optionally Parts I-III / 64/205,094 integrable) heterogeneous "
        "compute fabric (700) organizing mixed-scale operands (702) across a repeating physical sandwiched triad "
        "[Fast 1x/2x (712)] | [Sub-1 Fractional (714)] | [Wide 512b/1024b+ (716)], guaranteeing 1-hop lateral "
        "escalation and division-free shift/add/multiply sub-1 boosting. Inline in-road magnitude/leading-zero "
        "sensors (704) drive a whole-lane dynamic mode-switch fabric (706) in 1 cycle with zero tollbooth stall, "
        "paired with a lightweight Y-split filter (708), split-side HoldGate (710), and doubled merge-side "
        "HoldGate reconciler (718). Inverse physical path-length balancing routes wide 512b/1024b+ lanes along "
        "shortest wires and fast narrow 1x/2x lanes along longer wires (-94.17% arrival skew, -72.70% wire energy). "
        "A chunked 8-bit/16-bit Collatz prefix lookup table pipeline (800) folds wide words and boosted sub-1 "
        "fractions using shift-add affine jumps (808) paired with a 1-bit-per-step parity trace (810) and HoldGate "
        "side-channel (812) for verified 0.000000 exact bidirectional round-trip reconstruction (814)."
    ))

    # 4. Brief Description of Drawings
    story.append(P("4. BRIEF DESCRIPTION OF THE DRAWINGS", S_H1))
    story.append(B("FIG. 1 is a block diagram of the HoldGate and per-lane T=1 residual-carry tensor math engine (100), illustrating front-door interface (102), dynamic block scale-down gate (104), parallel fused MAC lanes (106), low-bit accumulator registers (108), per-lane T=1 residual-carry buckets (110), quantum release feedback path (112), early-exit HoldGate branch (114), end HoldGate exact/grid flush and boost unit (116), and reciprocal-multiply/signed-add gate (118)."))
    story.append(B("FIG. 2 is a process flowchart of early-exit HoldGate rescaling and exact digital remainder conservation, showing input tile block (200), block max-abs scale extractor (202), scaled low-bit MAC stream (204), intermediate remainder extractor (206), T=1 threshold comparator (208), early-exit depth trigger (210), exact or low-bit grid residual flush (212), dynamic scale-boost output stage (214), and retained secondary embodiments (216)."))
    story.append(B("FIG. 3 is an isometric schematic of the 3D compute cube (300) mapping X-axis parallel streaming lanes (302), Y-axis sequential fused math tolls (304), Z-axis precision/wavelength layers (306), and distributed inter-layer cooling channels (308), together with a hybrid optical-crystal core array (310), bonded-silicon-edge HoldGate register strip (312), and deterministic hardware-routed identity/switching fabric (314)."))
    story.append(B("FIG. 4 is a cross-sectional diagram of the ceramic-hex tube-foam sandwich panel (400), illustrating 10 mm-radius hexagonal ceramic tiles (402), flexible seam matrix (404), pre-mounted flexible braided carrier sheet (406), roll-packed braided basalt/silica tubes (408), closed-cell buoyancy foam and resin fill (410), galvanic-isolation barrier layer (412), thin ductile backing sheet (414), and optional diagnostic/identity tie-in module (416)."))
    story.append(B("FIG. 5 shows a plan view (500) of the pre-mounted 10 mm-radius hex ceramic carrier sheet with 20 mm tile width (502) and 1.5 mm compliant elastomeric seams (504), together with a curved cross-section (506) illustrating outer seam articulation without tile fracture (508), ductile backing point-hit load spreading (510), and the civilian deployment envelope (512)."))
    story.append(B("FIG. 6 is a schematic diagram of the power-gated congestion-triggered overflow lane architecture (600), illustrating always-active primary straight lanes (602), queue buffer and HoldGate congestion monitor (604), hysteresis watermark controller (606), power-gating supply switch (608), segmented outward-widening overflow shoulder lanes (610), congestion diverter gate (612), and combined drain output (614)."))

    story.append(B("FIG. 7 is a block and physical-layout schematic of the standalone Part IV sandwiched heterogeneous lane system (700), illustrating mixed-scale input operand stream (702), in-road inline magnitude and leading-zero sensor (704), whole-lane dynamic mode-switch fabric (706), lightweight Y-split lane filter and router (708), split-side HoldGate residual register (710), fast small 1x/2x lane with longer physical routing path (712), sandwiched sub-1 fractional lane executing shift/add/multiply operations with zero hardware division (714), wide-bit 512b/1024b+ lane with shortest physical routing path (716), and doubled merge-side HoldGate reconciler and exact flush output (718)."))
    story.append(B("FIG. 8 is a pipeline diagram of the Collatz-guided chunked prefix lookup table scale-folding and exact recovery architecture (800), illustrating wide-bit or shift-boosted sub-1 input word (802), k-bit LSB chunk splitter (804), 8-bit (256-entry) or 16-bit (65,536-entry) chunked prefix lookup table SRAM (806), shift-add and multiply-only affine fold engine (808), compact 1-bit-per-step parity/branch trace buffer (810), HoldGate residual and exact value side-channel (812), exact bidirectional unfold reconstructor (814), and multi-option civilian Tier C / Tier M / Tier P deployment envelope (816)."))
    story.append(B("FIG. 9 is a schematic of the Part IV upgrade options (900), illustrating the every-lane interleaved layout (902) in which a sub-1 rounding lane with a Y-split is placed between every primary lane, Y-split routing (904) of sub-1 operands and rounding leftovers to the adjacent sub-1 lane, a selectable comparison (906) of the triad option and the every-lane option, a Collatz compress stage (908), a cluster packer (910), a prime-stride bank array (912) of 17, 31, or 61 banks, a HoldGate exact release stage (914), an optional multiple-of-4 alignment stage (916), an optional chunk window scheduler (918), and a standalone or integrated deployment envelope (920)."))

    story.append(B("FIG. 10 is a block and hierarchical topology diagram of the standalone Part V 3D conical spread-entry and scaled 2-level 3D intersecting-X omnidirectional hub architecture (1000), illustrating a logical software front door (1002), an outward-and-forward 3D conical spread-entry fan-out (1004), a Level-1 3D intersecting-X omnidirectional hub (1006) with orthogonal upright intersecting X-planes (1010), Level-2 local balanced 45-degree X-hub clusters (1008), endpoint-column vertical via landings (1012), a diagonal-capable interposer or package metal routing layer (1018), a Global W-Overlay serpentine delay matcher (1014), and a 2-Zone W-Overlay staggered sync wave matcher (1016)."))
    story.append(B("FIG. 11 is a schematic of the Part V modular geometric routing library and power-gated fault-bypass architecture (1100), illustrating an X or mini-H zero-skew local hub cell (1102), a V-slice forward conical spread branch (1104), a K-tap straight fast trunk with angled sub-1 and wide 512b+ side taps (1106), a Y-split 120-degree hex branch (1108), an F/E multi-tap parallel lane comb (1110), a direct normal-traffic fast path (1118), a fault/thermal hotspot/stall detector and sleep-gate controller (1116), a power-gated D-loop dual-path fault-bypass ring (1112), and a power-gated P-loop stem plus HoldGate retry return loop (1114)."))
    story.append(B("FIG. 12 is a block diagram of the Part V zero-cycle lookahead morphing universal hub exit assembly (1200), illustrating an upstream packet header or HoldGate width-tag extractor (1202), a zero-cycle lookahead pre-switch controller (1204), a local pass-gate ganging switch fabric (1208), a fine-grained narrow micro-slice bank (1206), selectable active modes including a sub-1 fractional single-slice mode (1210), a standard 1x/2x medium ganged group mode (1212), and a wide 512b+ full-bank ganged burst mode (1214), feeding a downstream universal adaptive lane interface (1216)."))
    story.append(B("FIG. 13 is a combined top-plan and system block schematic of the Part V 3D hollow-hex stacked compute module with ceramic edge frame and rapid-fire exit bay (1300), illustrating a hollow-hex 3D stacked lane cluster (1302), a central hollow thermal/optical core cavity or solid core option (1304), explicit door-to-door inter-cluster pairings (1306), pure silicon stacked logic dies or optical-crystal core with bonded silicon edge (1308), a thin AlN, SiC, Si3N4, or ceramic-silicon composite side/edge thermal and structural interposer frame (1310), a lateral heat-spreading and CTE-matching edge contact interface (1312), an 8-door HoldGate rapid-fire exit bay (1314) fenced by a synchronized HoldGate exit fence (1316), and a high-throughput burst output bus or interconnect bridge (1318)."))
    story.append(B("FIG. 14 is a system block diagram of the Part VI full-spectrum hardware/software security and HoldGate quarantine architecture (1400), illustrating high-salience inbound and outbound entry/exit integrity and trap markers (1402), an upstream-heavy trace engine (1404), rotating decoy/canary doors, canary lanes, and tarpits with zero legitimate traffic and allow-listed normal paths (1406), a remainder-switched generalized Collatz state-transition authentication and tamper-trap gate (1408), an O(1) keyed-epoch moving-target slot and lane remapper with finite anti-exhaustion caps (1410), a zero-cycle lookahead morphing-exit permission and width enforcer (1412), a verified compute fabric (1414), a power-gated HoldGate D/P quarantine and isolated intake loop (1416), and an unneeded-bit bounce-back, diversion, and zero-leakage register scrubber (1418)."))
    story.append(B("FIG. 15 is a block diagram of the Part VI unified native and translated CUDA execution bridge with scalable N-plane independent cut-off runtime fallback (1500), illustrating a direct native CUDA kernel execution path (1502), a CUDA-to-TPU/GPU/XPU hybrid translator path (1504), a unified runtime dispatch and security integrity bridge (1506), a hardware HoldGate physical/logical cut-off isolation bar (1508), a scalable N-plane independent cut-off runtime fallback domain array (1510) comprising mutually severed fallback planes (1512, 1514, 1516), and a target 3D conical intersecting-X hub, morphing-exit, and HoldGate tensor compute stack (1518)."))
    story.append(B("FIG. 16 is a combined cross-sectional and structural schematic of the Part VI Gem-Silicon hybrid compute substrate and adaptive-stiffness harden-or-soften chiplet package (1600), illustrating in Panel A a Gem-Silicon hybrid compute substrate stack (1602) having thinned 20-50 um active CMOS/SiC/GaN tensor chiplets (1604), a side/top cold-plate and ceramic edge frame spreader (1606), a CTE-matched buffer and low-thermal-resistance bonding interface layer (1608), and a passive gem or optical-crystal heat-spreading interposer core (1610), and in Panel B an adaptive-stiffness flexible-to-rigid package (1612) having thinned rigid silicon or Gem-Silicon chiplet islands (1614), serpentine or W-overlay flexible interconnects (1616), and a switchable-modulus variable-stiffness interposer frame or ribs (1618)."))
    story.append(B("FIG. 17 is a system block diagram of the Standalone Part VII Syldrun multi-CUDA scalable N-plane independent cut-off fallback and control-layer orchestrator (1700), illustrating a Syldrun control-layer orchestrator (1702) supervising thermal/cooling scheduling, fault/stall quarantine, power-gated lane morphing, and HoldGate synchronization, a direct native CUDA dispatch plane (1704), a CUDA-to-TPU/GPU/XPU hybrid translator plane (1706), a hardware HoldGate physical and logical cut-off isolation bar (1708), a scalable N-plane independent cut-off multi-CUDA fallback fabric (1710) comprising independent cut-off CUDA plane #1 (1712) and mutually severed sibling cut-off CUDA planes #2 through #N (1714), an O(log N) HoldGate failover multiplexer and attestation switch (1716), and a cross-stack target interface to the Parts I-VI compute and substrate fabric (1718)."))
    story.append(B("FIG. 18 is a system block diagram of the Standalone Part VII Syldrun non-secret safety, deception, formal-policy, and hardware quarantine architecture (1800), illustrating high-salience entry/exit integrity trap markers (1802), a bidirectional upstream-and-downstream adaptive audit trace and trail density sampler (1804), a zero-legitimate-use decoy doors, canary lanes, and tarpit array (1806), a remainder-switched generalized Collatz state-transition verifier (1808), a Hilbert's Hotel dynamic O(1) slot-remapping moving-target defense engine (1810), a formally verified fail-closed safety policy enforcer (1812) executing machine-checked safety invariants with an owner-authorized control link and strict prohibition on self-propagation, an unneeded-bit bounce-back, diversion, and zero-leakage register scrubber (1814), a one-way hardware HoldGate quarantine and power-gated D/P bypass isolation loop (1816), and a Syldrun protected 3D conical, intersecting-X hub, and hollow-hex compute and thermal envelope (1818)."))

    for _b in PART8_BRIEF:
        story.append(B(_b))

    # 5. Detailed Description - Part I
    story.append(P("5. DETAILED DESCRIPTION OF PART I: HOLDGATE + PER-LANE CARRY TENSOR ENGINE & 3D CUBE", S_H1))
    story.append(P("5.1 Honest Physics and Digital Conservation Boundary", S_H2))
    story.append(P(
        "The residual-carry mechanism disclosed herein operates strictly at the digital data-register level. "
        "Each per-lane residual-carry bucket (110) resides in a digital register or SRAM cell and stores the "
        "numerical rounding remainder dropped when a streaming intermediate value is quantized into a low-bit slot. "
        "This architecture does not harvest physical transistor leakage current or waste heat and makes no "
        "over-unity or perpetual-motion claim. Subject to non-clipping range bounds, the digital conservation "
        "invariant sum(outputs) + held_bucket = sum(exact_quantized_values) holds to machine precision (~1e-13)."
    ))

    story.append(P("5.2 Fused Fast Lanes, HoldGate Scale-Down/Boost, and Per-Lane T=1 Carry", S_H2))
    story.append(P(
        "Referring to FIGS. 1 and 2, incoming matrix or tensor tiles (200) enter through compatibility-bridging "
        "front-door interface (102) (supporting phased migration of GPU/CUDA workloads onto heterogeneous accelerators "
        "without day-one code rewrites). Block max-abs scale extractor (202) computes per-block scaling factors "
        "sa = max|A| and sb = max|B| at dynamic block scale-down gate (104), compressing values into a tight "
        "normalized range (for example, scaling by 0.02 maps 50 to 1.0, while scaling by 0.20 maps 50 to 10.0) "
        "matched to 4-bit or 8-bit lane widths so lanes run at full streaming speed without overflow. "
        "Fast streaming lanes (106) execute fused multiply-add (MAC) tolls in-register (204) without intermediate "
        "memory write-backs; subtraction is folded into signed addition and division is converted into multiplication "
        "by a precomputed reciprocal at gate (118) so fast lanes avoid slow iterative dividers."
    ))
    story.append(P(
        "On each streaming accumulation step, remainder extractor (206) computes the dropped quantization remainder "
        "rem = raw - quant(raw) and adds rem into independent per-lane residual-carry bucket (110). Threshold "
        "comparator (208) evaluates |bucket| >= T * step (with primary verified threshold T = 1 quantum, configurable "
        "to T = 2 or fractional steps). Whenever the threshold is met, feedback path (112) injects one signed "
        "quantum back into low-bit accumulator register (108) and subtracts that quantum from bucket (110). "
        "If an operation exits early at depth trigger (210) (such as d in {16, 32, 48} of a 64-step chain), "
        "early-exit HoldGate branch (114) immediately executes residual flush (212) and dynamic scale boost (214). "
        "At full chain completion (d = 64), end HoldGate unit (116) executes either an exact flush (out_scaled = "
        "acc + bucket, wiping out accumulator drift completely) or a low-bit grid flush (rounding the held bucket "
        "onto the nearest low-bit slot step), followed by dynamic scale boost out = out_scaled * (sa * sb)."
    ))
    story.append(P(
        "For completeness under 35 U.S.C. 112, secondary alternative embodiments (216) tested during Round 2 "
        "benchmarking are also disclosed: (a) a pooled cross-lane bucket synchronizing remainders across lanes "
        "at column boundaries via largest-remainder allocation; (b) rotating collector wheels/trays configured as "
        "fine-to-coarse ring buffers sweeping fractional bins (0.02 and smaller) into neighboring lanes; and "
        "(c) mixed-precision pyramid clusters stepping accumulated values from 1 rounding lane through fast narrow "
        "lanes up to 64x width and back down. Quantitative benchmarks verified that the leaner primary blueprint "
        "(fused MAC lanes + dynamic HoldGate scale-down/boost + independent per-lane T=1 carry + exact flush) "
        "outperforms both the rotating tray and the 1->64x->1 pyramid (0.0952 vs 0.1999 MAE) with lower control overhead."
    ))

    # Table 1: Part I Verified Benchmarks
    story.append(P("Table 1: Verified Part I HoldGate Early-Exit & Round 2 Simulation Results (64x64 Matmul, Seed 20261227)", S_H2))
    t1_rows = [
        ["Case / Configuration", "Depth d", "MAE vs FP64", "MAE vs Quant Exact", "Sum Drift vs Quant", "Engineering Verdict"],
        ["Worst: 4-bit Static No-Boost", "16 / 32 / 48 / 64", "0.2801 / 0.4376 / 0.5504 / 0.6603", "0.1659 - 0.2672", "2.60 - 25.28", "Severe accumulator drift without HoldGate flush"],
        ["Middle: 4-bit Early-Exit HoldGate + T=1 Carry + Exact Flush", "16 / 32 / 48 / 64", "0.2298 / 0.3895 / 0.5054 / 0.6083", "0.000000 (all d)", "0.000000 (all d)", "Zero drift at every early-exit and end gate"],
        ["Best: 8-bit Early-Exit HoldGate + T=1 Carry + Exact Flush", "16 / 32 / 48 / 64", "0.0126 / 0.0214 / 0.0280 / 0.0342", "0.000000 (all d)", "0.000000 (all d)", "High accuracy + exact conservation at all depths"],
        ["Round 2: HoldGate Scale-Down/Boost (8-bit matched)", "64", "0.0154", "0.000000", "0.000000", "Matched dynamic scaling crushes quantization error"],
        ["Round 2: HoldGate Low-Bit Grid Flush (4-bit)", "64", "1.174 (vs 1.740)", "Low-bit grid", "-42.2 to -169.9", "Strictly low-bit output option; lowers per-element MAE"],
    ]
    story.append(make_table(t1_rows, [1.55*inch, 0.85*inch, 1.30*inch, 0.90*inch, 0.80*inch, 1.10*inch]))
    story.append(Spacer(1, 6))

    story.append(P("5.3 3D Compute Cube Topology and Hybrid Optical-Crystal / Bonded-Silicon-Edge Co-Design", S_H2))
    story.append(P(
        "Referring to FIG. 3, parallel streaming lanes (X-axis, 302), sequential fused math tolls (Y-axis, 304), "
        "and precision or optical wavelength layers (Z-axis, 306) are arranged into a 3D compute cube (300). "
        "Compared to a flat 51x51x1 2D grid holding 2,601 nodes (worst-case Manhattan diameter 100 hops, exact "
        "mean pairwise distance 33.987 hops), an elongated 8x64x5 3D layout (2,560 nodes) cuts diameter to 74 hops "
        "(-26.0%) and mean hops to 25.553 (-24.81%). Balancing the cube to 16x16x10 (exact 2,560 nodes) cuts "
        "diameter to 39 hops (-61.0%) and mean hops to 13.925 (-59.03%, relative wire energy proxy 0.4097x), "
        "matching a 14x14x14 cubic array (2,744 nodes, 39-hop diameter, 13.929 mean hops)."
    ))
    story.append(P(
        "In a hybrid photonic-electronic embodiment (FIG. 3, bottom), an optical-crystal core array (310) using "
        "prism reflective coatings executes linear multi-wavelength matrix routing and feeds a bonded-silicon-edge "
        "HoldGate and T=1 carry register strip (312) via an optical-electrical-optical (O-E-O) boundary. "
        "First-order cycle budgets span: worst-case high O-E-O penalty (180 ps O-E-O + 45 ps silicon flush = "
        "225 ps, 4.44 GHz, 5.5 ENOB, 0.42 pJ/MAC), middle co-packaged silicon edge (65 ps + 28 ps = 93 ps, "
        "10.75 GHz, 7.2 ENOB, 0.16 pJ/MAC), and best monolithic bonded edge (22 ps + 15 ps = 37 ps, 27.03 GHz, "
        "8.0 ENOB, 0.07 pJ/MAC). Per verified Step 4 combinations, distributed inter-layer cooling channels (308) "
        "route coolant across Z-layers and deterministic hardware-routed identity/color-binning fabric (314) "
        "provides low-heat lane addressing."
    ))

    # 6. Detailed Description - Part II
    story.append(P("6. DETAILED DESCRIPTION OF PART II: CERAMIC-HEX TUBE-FOAM SANDWICH PANEL", S_H1))
    story.append(P(
        "Referring to FIGS. 4 and 5, curved structural sandwich panel (400) solves the brittleness and bending "
        "limits of monolithic ceramic plates by scaling hexagonal ceramic outer tiles (402) down to approximately "
        "10 mm radius (20 mm flat-to-flat width, 502; 3 to 4 mm thickness, formed from slag-basalt/SiO2 or "
        "high-toughness ceramic skins). Tiles (402) are factory pre-mounted onto a flexible braided carrier sheet "
        "(406) with 1.5 mm compliant elastomeric or flexible resin seams (404, 504), enabling rapid large-area "
        "layup without hand-sealing thousands of individual joints. Under convex curvature (506), compliant seams "
        "articulate in tension (508) so individual rigid tiles experience virtually zero bending fracture down "
        "to minimum bend radii R_min of 1.29 m to 1.83 m."
    ))
    story.append(P(
        "Beneath carrier sheet (406), a varying inner core combines roll-packed braided basalt or high-silica "
        "tubes (408) infused with thermoset/elastomeric resin and closed-cell structural buoyancy foam (410) "
        "(effective core density 80 to 300 kg/m3, thickness 20 to 40 mm). To stop behind-tile point-hit cracking "
        "and absorb dock or crash impacts (510), a galvanic-isolation resin/basalt barrier layer (412) separates "
        "the core from a thin ductile backing sheet (414) selected by tier: 1.0 to 1.5 mm A36 mild steel "
        "(sealed from saltwater by the outer ceramic-resin skin), 1.5 to 2.0 mm 5083/5052 marine aluminum "
        "(one-third steel weight, naturally saltwater-resistant), or 4.0 mm E-glass/vinyl-ester laminate. "
        "Tungsten, raw stone, tin, and magnesium are expressly excluded from hull/chassis backing due to weight, "
        "brittleness, softness, or corrosion/fire risk. An optional diagnostic/identity bus (416) integrates "
        "structural health monitoring or deterministic asset identification. Every modeled build achieves "
        "seawater buoyancy (slab density 645.9 to 874.3 kg/m3 < 1025 kg/m3) and 36.9% to 62.1% weight savings "
        "versus 6 mm mild steel plate (47.1 kg/m2), making the panel ideal for civilian curved marine hulls, "
        "self-righting vessels, EV battery pans, and fire/impact-resistant enclosures housing Part I/III compute clusters (512)."
    ))

    story.append(P("Table 2: Verified Part II Ceramic-Hex (r = 10 mm) Tube-Foam Sandwich Builds (vs 6 mm Steel = 47.1 kg/m2)", S_H2))
    t2_rows = [
        ["Build / Tier", "Outer + Core + Ductile Backing", "Total Thick (mm)", "Areal Mass (kg/m2)", "vs 6mm Steel", "Slab Density (kg/m3) / Buoyant", "R_min (m)", "Thermal R (m2K/W)"],
        ["Tier C Opt 1 (Low-Cost)", "3mm Cer Hex + 20mm Tube/Foam + 1.2mm A36 Steel", "24.2", "21.16", "-55.08%", "874.3 / YES", "1.45", "0.365"],
        ["Tier C Opt 2 (Marine)", "3mm Cer Hex + 20mm PVC80 Foam + 4.0mm E-Glass/VE", "27.0", "17.84", "-62.13%", "660.7 / YES", "1.29", "0.502"],
        ["Tier M Opt 1 (Industrial/Marine)", "4mm Cer Hex + 30mm Braided Tube/Resin + 1.8mm 5083 Al", "35.8", "24.48", "-48.03%", "683.8 / YES", "1.71", "0.355"],
        ["Tier P Opt 1 (Top-End Enclosure)", "4mm Cer Hex + 40mm Graded Tube/Foam + 2.0mm 5083 Al + GEM/HyperID", "46.0", "29.71", "-36.92%", "645.9 / YES", "1.83", "0.423"],
    ]
    story.append(make_table(t2_rows, [0.95*inch, 1.55*inch, 0.55*inch, 0.65*inch, 0.60*inch, 0.90*inch, 0.55*inch, 0.75*inch]))
    story.append(Spacer(1, 6))

    # 7. Detailed Description - Part III
    story.append(P("7. DETAILED DESCRIPTION OF PART III: POWER-GATED CONGESTION-TRIGGERED OVERFLOW LANE", S_H1))
    story.append(P(
        "Referring to FIG. 6, multi-lane tensor and data highway (600) comprises M always-active primary straight "
        "lanes (602) (e.g., 8 base lanes handling nominal traffic at 100% duty) flanked by segmented outward-widening "
        "overflow shoulder lanes (610) (e.g., 4 supplemental lanes). An input queue buffer and HoldGate congestion "
        "monitor (604) continuously compares real-time queue depth Q against hysteresis watermark controller (606). "
        "During nominal operation, power-gating supply switch (608) keeps overflow shoulder lanes (610) fully "
        "power-gated OFF, eliminating idle static leakage. When a traffic burst pushes queue depth Q >= HI_WM "
        "(e.g., HI_WM = 12 operations), controller (606) closes supply switch (608) (accounting for 1 to 3 cycles "
        "of realistic wakeup latency) and signals congestion diverter gate (612) to route excess operations onto "
        "outward-widening shoulder lanes (610). Once the jam drains below low watermark Q <= LO_WM (e.g., LO_WM = 4), "
        "shoulder lanes (610) power-gate back OFF. Both primary lanes (602) and active shoulder lanes (610) merge "
        "cleanly into combined drain output (614) feeding the Part I HoldGate exact flush and boost unit (116)."
    ))

    story.append(P("Table 3: Verified Part III Overflow-Lane Discrete-Event Simulation (4,000 Cycles, 8 Base + 4 Overflow Lanes)", S_H2))
    t3_rows = [
        ["Scenario (Worst / Middle / Best)", "Policy", "Served Ops", "Dropped Ops", "Mean Q", "P99 Q", "Overflow Duty %", "Static Power Saved vs Wide"],
        ["Worst: 95% Sustained, 3-cyc wake", "Narrow (No Overflow)", "31,907", "3,746", "40.70", "56.0", "0.0%", "33.33% (severe drops)"],
        ["Worst: 95% Sustained, 3-cyc wake", "Always-On Wide (12)", "35,704", "0", "1.97", "23.0", "100.0%", "0.00% (baseline)"],
        ["Worst: 95% Sustained, 3-cyc wake", "Power-Gated Overflow", "35,704", "0", "3.19", "25.0", "65.53%", "11.49% saved, 0 drops"],
        ["Middle: 75% Bursty, 2-cyc wake", "Narrow (No Overflow)", "27,634", "1,583", "16.81", "56.0", "0.0%", "33.33% (severe drops)"],
        ["Middle: 75% Bursty, 2-cyc wake", "Power-Gated Overflow", "29,251", "0", "1.85", "20.0", "33.73%", "22.09% saved, 0 drops"],
        ["Best: 60% Spiky, 1-cyc wake", "Narrow (No Overflow)", "22,107", "678", "8.18", "56.0", "0.0%", "33.33% (drops)"],
        ["Best: 60% Spiky, 1-cyc wake", "Power-Gated Overflow", "22,785", "0", "0.89", "16.01", "17.98%", "27.34% saved, 0 drops"],
    ]
    story.append(make_table(t3_rows, [1.35*inch, 1.05*inch, 0.60*inch, 0.58*inch, 0.50*inch, 0.48*inch, 0.68*inch, 1.26*inch]))
    story.append(Spacer(1, 6))


    # 7B. Detailed Description - Part IV (Standalone & Integrable)
    story.append(P("7B. DETAILED DESCRIPTION OF PART IV: SANDWICHED SUB-1/WIDE LANES, IN-ROAD SWITCHING, INVERSE PATH BALANCING & COLLATZ SCALE-FOLDING", S_H1))
    story.append(P("7B.1 Sandwiched [Fast 1x/2x] | [Sub-1 Fractional] | [Wide 512b+] Triad and Y-Split HoldGate", S_H2))
    story.append(P(
        "Referring to FIG. 7, Part IV provides a standalone, independently deployable heterogeneous compute lane "
        "fabric (700) that also integrates optionally with Parts I-III and compatibility-bridging platform 64/205,094. "
        "In AI inference, tensor training, and sensor processing, over 80% of active weights and gradients lie in "
        "the sub-1 interval (-1, 1), alongside fast small control/activation scalars (1x/2x) and rare 512-bit or "
        "1024-bit+ wide-word accumulators or outliers. Rather than segregating lanes into distant homogeneous banks "
        "or discarding dedicated sub-1 lanes, fabric (700) arranges compute lanes in a repeating physical sandwiched "
        "triad: [Fast Small Lane 1x/2x (712)] | [Sub-1 Fractional Lane < 1 (714)] | [Wide-Bit Lane 512b/1024b+ (716)]. "
        "Because every sub-1 lane (714) sits physically between one fast lane (712) and one wide lane (716), any "
        "sub-1 boost, underflow rescue, or wide-word overflow hops at most 1 lateral lane (reducing mean lateral hop "
        "distance by 60.0%, from 2.5 hops in segregated banks to 1.0 hop). Mixed-scale input stream (702) is steered "
        "by lightweight Y-split filter (708), backed by split-side HoldGate register (710) and doubled merge-side "
        "HoldGate reconciler (718) so sub-1 rounding remainders are conserved to 0.000000 flushed sum drift. "
        "Sub-1 lanes (714) boost and scale fractional values strictly via binary shifts, additions, and multiplications "
        "(0 hardware divisions), avoiding slow silicon dividers while delivering 85.38% energy savings compared to "
        "promoting sub-1 operands onto 512-bit wide lanes and 1,161.7x lower per-element MAE compared to coarse "
        "fast-lane integer quantization."
    ))

    story.append(P("7B.2 In-Road Inline Sensor Whole-Lane Switching and Inverse Path-Length Balancing", S_H2))
    story.append(P(
        "Conventional multi-precision switches halt packets at a separate tollbooth checkpoint to inspect operand "
        "width and arbitrate lane transfers, injecting multi-cycle stall bubbles on every mode change. Part IV embeds "
        "in-road inline magnitude, exponent, and leading-zero sensors (704) directly along the lane wiring ('toll "
        "built into the road like a sensor'). Sensor (704) drives whole-lane dynamic mode-switch fabric (706) to "
        "reconfigure an entire lane's active width/mode on the fly in 1 cycle with zero booth halt (2.504x speedup "
        "and 60.07% cycle reduction across 2,000 mixed-scale packets with 404 mode transitions). Physically, fabric "
        "(700) enforces inverse path-length balancing: high-capacitance wide lanes (716) (512-bit at 3.5 mm, 1024-bit "
        "at 2.0 mm) receive the shortest direct routing wires, sub-1 lanes (714) take intermediate routes (7.5 mm), "
        "and low-capacitance fast 1x/2x lanes (712) take longer paths (9.0 mm). Across a first-order global-metal RC "
        "model, inverse path balancing cuts cross-lane arrival skew by 94.17% (from 277.0 ps to 16.16 ps), slashes "
        "1024-bit wide-lane wire energy by 80.0%, and reduces total system wire energy by 72.70% (567.0 pJ to 154.79 pJ)."
    ))

    story.append(P("7B.3 Collatz-Guided Chunked Prefix Lookup Table Scale-Folding with Exact Lossless Recovery", S_H2))
    story.append(P(
        "Referring to FIG. 8, pipeline (800) enables rapid bidirectional scale transitions between 512-bit/1024-bit+ "
        "wide words (or left-shift-boosted sub-1 fractions) (802) and compact 64-bit fast-lane regimes without "
        "hardware division. Because a monolithic lookup table for 512-bit numbers is physically impossible, chunk "
        "splitter (804) partitions word n = q * 2^k + r into a compact k-bit LSB chunk r (k = 8 bits or 16 bits) "
        "that indexes chunked prefix lookup table SRAM (806) (256 entries ~1.5 KB for 8-bit; 65,536 entries ~384 KB "
        "for 16-bit). Each lookup returns precomputed affine fold parameters (c_odd, b_r, trace) so shift-add and "
        "multiply-only fold engine (808) executes k compressed Collatz steps in a single lookup via exact identity "
        "T^k(n) = (3^c_odd * q) + b_r. Because raw Collatz iteration is many-to-one (lossy by itself), pipeline (800) "
        "explicitly records a compact 1-bit-per-step parity/branch trace in buffer (810) (bit 0 = even shift n>>1; "
        "bit 1 = odd step (3n+1)>>1) alongside HoldGate residual/value side-channel (812). Bidirectional unfold "
        "reconstructor (814) replays the parity trace in reverse (bit 0 -> n<<1; bit 1 -> exact integer (2n-1)/3), "
        "guaranteeing 100% lossless round-trip recovery (verified 0.000000 error across 73/73 integers including "
        "27, 6147, 6174, 50 random 512-bit words, and 20 random 1024-bit words, plus 200/200 sub-1 dyadic fractions)."
    ))

    story.append(P("Table 5: Verified Part IV Private Simulation Benchmarks (Deterministic Seed 20261227, 13/13 Unit Tests Passed)", S_H2))
    t5_rows = [
        ["Part IV Benchmark Subsystem", "Baseline Comparison", "Part IV Measured Result", "Verified Gain / Exactness"],
        ["Sandwiched Sub-1 Lanes (10,000 mixed ops: 8,187 sub-1)", "No Sub-1 (Coarse Fast): 0.011978 MAE, 0.5644 drift; Wide Promote: 159,175 E", "1.031e-5 MAE, 0.000000 HoldGate flush drift, 23,270.8 E, 0 divisions", "1,161.7x lower MAE; 85.38% energy saved vs wide promote; -60.0% lateral hops (1.0 vs 2.5)"],
        ["In-Road Sensor Whole-Lane Switch (2,000 pkts, 404 flips)", "Separate Tollbooth Checkpoint: 6,020 cycles (2,020 stall cycles)", "In-Road Wire Sensor: 2,404 cycles (404 1-cycle dynamic flips, 0 booth stalls)", "60.07% cycle reduction (2.504x speedup)"],
        ["Inverse Path-Length Balancing (32b/512b/1024b lanes)", "Uniform 10.0 mm Layout: 277.0 ps skew, 567.0 pJ wire energy", "Inverse Balanced (2.0/3.5/7.5/9.0 mm): 16.16 ps skew, 154.79 pJ energy", "-94.17% arrival skew; -72.70% total wire energy (-80.0% on 1024b lane)"],
        ["Collatz Chunked Prefix LUT Fold & Exact Recovery", "Monolithic 512b table infeasible; raw Collatz lossy (many-to-one)", "8-bit (256-ent) & 16-bit (65k-ent) LUT + 1-bit/step parity trace + HoldGate", "73/73 ints (to 1024b) & 200/200 sub-1 fractions: 0.000000 error (424.7b mean fold)"],
    ]
    story.append(make_table(t5_rows, [1.50*inch, 1.65*inch, 1.75*inch, 1.60*inch]))
    story.append(Spacer(1, 6))


    # 7B.4 Part IV upgrades: every-lane interleaved sub-1 rounding lanes and prime-stride / multiple-of-4 / Fibonacci cluster packing
    story.append(P("7B.4 Every-Lane Interleaved Sub-1 Rounding Lanes and Prime-Stride Cluster Packing (FIG. 9)", S_H2))
    story.append(P(
        "Referring to FIG. 9, an optional extension (900) of Part IV places a sub-1 rounding lane with a Y-split "
        "between every primary lane (902), giving the repeating pattern ... | [Lane] | [Sub-1 Y-Split] | [Lane] | ..., "
        "instead of one sub-1 lane per fast/wide pair as in the triad of FIG. 7. Each Y-split (904) routes sub-1 "
        "operands and rounding leftovers from the adjacent primary lane into the neighboring sub-1 rounding lane, "
        "and HoldGate registers release held leftovers exactly at the merge. The triad and every-lane layouts are "
        "selectable options (906); the every-lane layout uses 33.33% more lanes than the triad for the same number "
        "of primary lanes (32 lanes versus 24 lanes for 16 primary lanes)."
    ))
    story.append(P(
        "A discrete-event queue model (20,000 operands, 16 primary lanes, each sub-1 lane serving one routed operand "
        "per cycle) compared the layouts. On a sub-1-heavy AI workload (82% sub-1 operands), the triad drained in "
        "2,429 cycles with a mean sub-1 queue wait of 587.07 cycles, while the every-lane layout drained in 1,267 "
        "cycles (47.84% fewer) with a mean wait of 7.80 cycles; throughput rose from 8.234 to 15.785 operands per "
        "cycle, mean lateral hops fell from 2.001 to 1.626, and the static-plus-hop energy proxy fell 38.81%. At an "
        "equal 32-lane budget, a 32-lane triad (22 primary + 10 sub-1 lanes) reached 10.299 operands per cycle versus "
        "15.785 for the every-lane layout. On a high-bit cluster-packing workload (60% wide operands), drain cycles "
        "fell from 2,061 to 1,251 (39.30% fewer), mean wait from 402.75 to 0.085 cycles, throughput rose from 9.704 "
        "to 15.987 operands per cycle, and the energy proxy fell 29.28%. Both layouts produced the same sub-1 lane "
        "accuracy (Q1.15 MAE 1.004e-5 and 1.019e-5) and HoldGate sum drift of 0.000000 (at most 8e-15 floating-point "
        "residue). One tradeoff: a triad given the same 16 sub-1 lanes but 32 primary lanes (48 lanes total) reached "
        "16.367 operands per cycle on the AI workload and 19.249 on the cluster-packing workload, slightly above or "
        "above the every-lane layout, but with mean waits of 293.55 and 201.58 cycles and 50% more lanes. These are "
        "first-order model results, not silicon measurements."
    ))
    story.append(P(
        "The cluster-packing path comprises a Collatz compress stage (908), a cluster packer (910) grouping folded "
        "words with their parity traces, a bank array (912), and a HoldGate exact release stage (914). Bank conflicts "
        "were modeled for 16 parallel accesses with mixed strides from 1 to 64. Power-of-2 bank counts conflict "
        "heavily on power-of-2 strides: 16 banks were conflict-free on 37.33% of mixed accesses (mean serialization "
        "depth 5.453), 32 banks on 54.92% (depth 4.200), and 64 banks on 69.00% (depth 2.869). Prime bank counts were "
        "conflict-free on 97.67% (17 banks, depth 1.349), 98.75% (31 banks, depth 1.188), and 99.12% (61 banks, depth "
        "1.131). Relative fill rate rose 304.25% (17 vs 16 banks), 253.67% (31 vs 32 banks), and 153.59% (61 vs 64 "
        "banks). The tradeoff is that prime bank counts require modulo addressing rather than a bit-slice, and that "
        "cost is not included in the fill-rate figures; prime strides are therefore offered as a selectable option, "
        "strongest where power-of-2 strides dominate."
    ))
    story.append(P(
        "An optional multiple-of-4 alignment stage (916) relates to the Mobius function, which is zero for any integer "
        "divisible by a square, including every multiple of 4. Among 3,000 random starts below 2^20, multiples of 4 "
        "averaged 122.28 standard Collatz steps and a mean peak-to-start ratio of 3.161, versus 133.48 steps and 20.170 "
        "for other square-divisible starts and 137.71 steps and 23.596 for square-free starts. The lower peak ratio is "
        "largely because a multiple of 4 halves twice immediately. For 400 random 512-bit starts, multiples of 4 "
        "averaged 3,627.9 steps versus 3,674.9 for the rest, a difference of about 1.3%. Left-shifting an odd start by "
        "2 adds exactly 2 steps and lowers the peak-to-start ratio to 0.2775 of its unpadded value by enlarging the "
        "start; it does not shorten the trajectory. Rounding a start up to the next multiple of 4 changed the step "
        "count by -12.574 on average, but changes the value. In both cases the pad is stored (2 bits) and undone, and "
        "recovery was exact on 1,000/1,000 vectors. Alignment is therefore an optional aid, not a required stage."
    ))
    story.append(P(
        "An optional chunk window scheduler (918) compares fixed chunk widths with Fibonacci windows. Folding 512-bit "
        "words to 64 bits took a mean of 273.66 lookups with fixed 8-bit chunks (256 table entries), 137.12 with fixed "
        "16-bit chunks (65,536 entries), 156.68 with a Fibonacci 8/13/21 schedule, and 129.16 with an alternating "
        "13/21 schedule. The Fibonacci schedules need about 2.1 million table entries because of the 21-bit window, "
        "roughly 32 times the 16-bit table, so the fixed 16-bit chunk remains the preferred default and Fibonacci "
        "windows are retained only as an optional tier choice. All schedules, including 200/200 sub-1 fractions for "
        "the Fibonacci schedule, recovered every test vector exactly (73/73 integer vectors, 0.000000 error) using "
        "the 1-bit-per-step parity trace."
    ))

    story.append(P("Table 6: Part IV Upgrade Benchmarks (Every-Lane Sub-1 Interleave; Prime-Stride, Multiple-of-4, Fibonacci Options)", S_H2))
    t6_rows = [
        ["Test", "Reference", "Upgrade option", "Honest result"],
        ["Every-lane sub-1, AI sub-1-heavy (20,000 ops)", "Triad 24 lanes: 2,429 drain cycles, 587.07 mean wait, 8.234 ops/cycle", "Every-lane 32 lanes: 1,267 cycles, 7.80 mean wait, 15.785 ops/cycle", "-47.84% drain cycles; -38.81% energy proxy; +33.33% lanes; MAE 1.004e-5; drift 0.000000"],
        ["Every-lane sub-1, high-bit cluster packing", "Triad 24 lanes: 2,061 cycles, 402.75 mean wait, 9.704 ops/cycle", "Every-lane 32 lanes: 1,251 cycles, 0.085 mean wait, 15.987 ops/cycle", "-39.30% drain cycles; -29.28% energy proxy; drift 0.000000"],
        ["Equal 32-lane budget, AI workload", "Triad 32 lanes: 10.299 ops/cycle", "Every-lane 32 lanes: 15.785 ops/cycle", "Every-lane wins at equal lane budget"],
        ["Prime bank strides (16 parallel accesses)", "16/32/64 banks: 37.33% / 54.92% / 69.00% conflict-free", "17/31/61 banks: 97.67% / 98.75% / 99.12% conflict-free", "Fill rate +304.25% / +253.67% / +153.59%; modulo addressing cost not modeled"],
        ["Multiple-of-4 (Mobius mu = 0) alignment", "Square-free starts: 137.71 steps, peak ratio 23.596", "Multiples of 4: 122.28 steps, peak ratio 3.161; 512-bit: 3,627.9 vs 3,674.9 steps", "Small step benefit at 512 bits (~1.3%); padding adds 2 steps; exact 1,000/1,000"],
        ["Fibonacci / golden chunk windows", "Fixed 16-bit: 137.12 lookups, 65,536 entries", "Fib 8/13/21: 156.68 lookups; alt 13/21: 129.16 lookups; ~2.1M entries", "Fixed 16-bit preferred; all 73/73 exact"],
    ]
    story.append(make_table(t6_rows, [1.45*inch, 1.75*inch, 1.75*inch, 1.55*inch]))
    story.append(Spacer(1, 6))

    # 8. Mandatory Step 4 Combinations & Tier C/M/P Options
    story.append(P("8. VERIFIED STEP 4 CROSS-SYSTEM COMBINATIONS AND MULTI-OPTION TIER C / M / P BUILDS", S_H1))
    story.append(P(
        "A full Day-One two-way super-combine (3,031 items, 9,183,930 directed pairs, hub-fair top-10 concentration "
        "0.1482, max hub share 0.2484) verified the following civilian cross-system integrations, each expressly "
        "carried into the embodiments and claims of this specification:"
    ))
    story.append(B("1. HoldGate Tensor Engine + High-Throughput Rail/Optical Path + Prism Reflective Coatings + GPU Front-Door (64/205,094): Routes low-bit MAC streams across reflective optical-prism paths into bonded-silicon HoldGate registers with zero accumulator drift."))
    story.append(B("2. 3D Compute Cube + Distributed Inter-Layer Cooling + Deterministic Hardware-Routed Identity/Color-Binning Fabric: Routes cooling manifolds between Z-layers of 16x16x10 or 14x14x14 compute cubes while addressing lanes deterministically."))
    story.append(B("3. Ceramic-Hex Sandwich Panel + Curved Marine Hulls / Self-Righting Vessels + EV Battery Pans + Fin-Block Compute Enclosures: Protects marine hulls, energy-storage packs, and modular data-center racks housing Part I/III compute hardware with buoyant, corrosion-immune, fire-resistant curved armor."))
    story.append(B("4. Power-Gated Overflow Shoulder Lanes + HoldGate Queue Watermarks + Multi-Gate / Staged Bottleneck Geometry: Couples segmented outward-widening shoulder lanes directly to HoldGate flush queues and multi-stage gate geometries to eliminate burst drops while cutting idle power."))

    story.append(B("5. Sandwiched Sub-1/Wide Triad + Optical/Prism Conversion & Modular Energy-Storage Thermal Buffers (Step 4: HFILED269 1.6167, INV334 1.6064): Pairs division-free sub-1 fractional lanes with optical-prism sensor streams and thermally buffered compute racks."))
    story.append(B("6. In-Road Sensor Whole-Lane Switching + High-Throughput Rail/Optical Paths & Beamed-Power Telemetry (Step 4: PICK210 1.5992, HRAILTHRU1 1.5359): Applies zero-stall inline wire sensing to switch lane widths across high-throughput electrical and optical compute rails."))
    story.append(B("7. Inverse Path-Length Balancing + Selectable-Ratio Multi-Path Routing & Frame Enclosures (Step 4: HFUELBATT-INDEX 1.9757, PPATHFD1 1.8967): Combines short wide-lane routes and longer fast-lane routes inside modular rack frames for balanced multi-rate throughput."))
    story.append(B("8. Collatz Chunked Scale-Folding + Directional Store-and-Release Loops & Staged Inline Gates/Filters (Step 4: INV434 1.8311, PICK10 1.7841, INV115/HSTAGE1 1.7631): Couples chunked prefix LUT scale-folding and parity-trace buffering with directional store-and-release loops and staged inline filter gates."))

    story.append(B("9. Every-Lane Interleaved Sub-1 Rounding Lanes + Wring-Out Release and Directional Store-and-Release Loops (Step 4: HWRING-T4537U1 1.2609, INV434 1.2163): Routes held rounding leftovers from each between-lane sub-1 Y-split into release loops that return stored remainders at the HoldGate exact release."))
    story.append(B("10. Prime-Stride / Multiple-of-4 / Fibonacci Cluster Packing + Hyperid State Tagging and Focusing Elements (Step 4: HHYPERID-NEWSTATE-T4536U1 1.1714, HD1M/INV077 1.1714, HMATMAKE1 1.1692): Tags packed clusters for deterministic identification and applies focusing/concentrating elements as optional routing aids; both new knobs scored identical partner lists, so these partners are weak generic matches."))

    story.append(P("Table 4: Multi-Option Civilian Build Tiers (Tier C Commercial, Tier M Middle/Industrial, Tier P Private/Top-End)", S_H2))
    t4_rows = [
        ["Build Tier", "Part I (Tensor Engine & 3D Cube) Options", "Part II (Ceramic-Hex Sandwich) Options", "Part III (Overflow Lane) Options"],
        ["Tier C (Commercial)",
         "Opt C1: Pure software CUDA/Triton front-door + 8-bit HoldGate & T=1 carry; Opt C2: 4-bit early-exit HoldGate + grid flush for edge inference.",
         "Opt C1: 3mm ceramic hex (r=10mm) + 20mm tube-foam + 1.2mm A36 mild steel backing (21.16 kg/m2); Opt C2: 3mm hex + 20mm PVC80 foam + 4mm E-glass/VE (17.84 kg/m2).",
         "Opt C1: Software-scheduled burst worker lanes with watermark wake; Opt C2: 8+4 silicon power-gated shoulder lanes with 2-cycle wake."],
        ["Tier M (Middle / Industrial)",
         "Opt M1: Balanced 16x16x10 3D compute cube + distributed Z-layer cooling + exact end flush; Opt M2: Co-packaged optical-crystal + bonded-silicon-edge HoldGate (93 ps cycle).",
         "Opt M1: 4mm ceramic hex + 30mm roll-packed braided basalt/SiO2 tube-resin core + 1.8mm 5083 marine Al backing (24.48 kg/m2); Opt M2: Fire/impact rack enclosure for data-center compute.",
         "Opt M1: Multi-stage segmented outward-widening shoulder lanes coupled to HoldGate queue monitors; Opt M2: Rack-level congestion-gated optical/electrical bypass links."],
        ["Tier P (Private / Top-End)",
         "Opt P1: Cubic 14x14x14 3D compute cube + monolithic bonded-silicon-edge optical-crystal HoldGate (37 ps, 0.07 pJ/MAC); Opt P2: Full deterministic identity/color-binning fabric + Z-layer cooling.",
         "Opt P1: 4mm high-toughness ceramic hex + 40mm graded braided-tube/closed-cell foam + 2.0mm 5083 marine Al + GEM/HyperID diagnostic bus (29.71 kg/m2); Opt P2: Integrated buoyant hull + compute vault.",
         "Opt P1: 1-cycle predictive HoldGate watermark wake on multi-tier outward-widening shoulder lanes (27.34% static power saved, 0 drops); Opt P2: Full 3D-cube + overflow + ceramic-enclosure turn-key node."],
    ]
    story.append(make_table(t4_rows, [0.95*inch, 1.90*inch, 1.90*inch, 1.75*inch]))
    story.append(Spacer(1, 8))


    story.append(P("Table 4B: Part IV Multi-Option Civilian Build Tiers (Deployment Envelope 816)", S_H2))
    t4b_rows = [
        ["Build Tier", "Part IV Sandwiched Triad & In-Road Sensor Options", "Part IV Collatz Chunked LUT & Integration Options"],
        ["Tier C (Commercial)",
         "Opt C1: 8-bit/32-bit Fast + Q1.15 Sub-1 + 512-bit Wide triad with 1-hop Y-split & split HoldGate; Opt C2: Software-assisted inverse path PCB/interposer routing for edge AI accelerators.",
         "Opt C1: Compact 8-bit prefix LUT (256 entries, ~1.5 KB SRAM) + 1-bit/step parity FIFO for standalone deployment; Opt C2: GPU front-door (64/205,094) plug-in library."],
        ["Tier M (Middle / Industrial)",
         "Opt M1: Full 32-bit Fast + Q1.23 Sub-1 + 1024-bit Wide triad with inline LZD in-road whole-lane switching (1-cycle flip) & doubled merge HoldGate; Opt M2: Integrated with Part III power-gated overflow shoulder lanes.",
         "Opt M1: High-speed 16-bit prefix LUT (65,536 entries, ~384 KB L1 SRAM) folding 16 Collatz steps/lookup; Opt M2: Coupled to Part I 16x16x10 3D compute cube & Part II fire-resistant rack enclosure."],
        ["Tier P (Private / Top-End)",
         "Opt P1: Multi-triad 1024b/2048b+ wafer-scale inverse-path fabric (16.16 ps skew, -80% wide-wire energy) with predictive in-road sensors; Opt P2: Hybrid optical-edge HoldGate + directional store-and-release loop (INV434).",
         "Opt P1: Multi-bank chained 16-bit prefix LUTs executing parallel wide-word scale-folds with zero-stall parity recovery; Opt P2: Turn-key civilian data-center node uniting Parts I, II, III, and IV."],
    ]
    story.append(make_table(t4b_rows, [1.00*inch, 2.80*inch, 2.70*inch]))
    story.append(Spacer(1, 8))


    story.append(P("Table 4C: Part IV Upgrade Options by Tier (FIG. 9, Envelope 920)", S_H2))
    t4c_rows = [
        ["Build Tier", "Sub-1 Layout Options", "Cluster-Packing Options"],
        ["Tier C (Commercial)", "Opt C1: triad layout (FIG. 7) for lowest lane count; Opt C2: every-lane sub-1 Y-split layout on sub-1-heavy inference.", "Opt C1: 16-bit fixed chunks with 32 power-of-2 banks; Opt C2: 31 prime banks where strided packing dominates."],
        ["Tier M (Middle / Industrial)", "Opt M1: every-lane layout with split and doubled merge HoldGates; Opt M2: mixed triad/every-lane regions selected by in-road sensor.", "Opt M1: 31 or 61 prime banks with parity-trace cluster packing; Opt M2: optional multiple-of-4 alignment with stored pad bits."],
        ["Tier P (Private / Top-End)", "Opt P1: every-lane layout across 1024-bit+ lanes with inverse path-length balancing; Opt P2: integrated with Parts I and III overflow lanes.", "Opt P1: 61 prime banks + 16-bit chunks; Opt P2: optional Fibonacci 13/21 windows where table memory is plentiful."],
    ]
    story.append(make_table(t4c_rows, [1.00*inch, 2.80*inch, 2.70*inch]))
    story.append(Spacer(1, 8))


    # 8B. Detailed Description - Standalone Part V
    story.append(P("8B. DETAILED DESCRIPTION OF PART V (STANDALONE): 3D CONICAL SPREAD-ENTRY, SCALED 3D INTERSECTING-X OMNIDIRECTIONAL HUB, MODULAR GEOMETRIC ROUTING LIBRARY, ZERO-CYCLE LOOKAHEAD MORPHING UNIVERSAL EXITS, HOLLOW-HEX STACK, CERAMIC EDGE FRAME, AND 8-DOOR HOLDGATE EXIT BAY", S_H1))

    story.append(P("8B.1 3D Conical Spread-Entry, Scaled 2-Level Intersecting-X Hub, Endpoint-Column Via Landings, and W-Overlay Sync (FIG. 10)", S_H2))
    story.append(P(
        "Referring to FIG. 10, standalone Part V discloses a 3D conical and intersecting-X interconnect architecture (1000) "
        "usable either as a standalone 3D semiconductor/interposer/package routing fabric or integrated directly with "
        "Parts I-IV and the compatibility-bridging GPU software platform (U.S. Provisional App. No. 64/205,094). "
        "A single logical software front door (1002) drives an outward-and-forward 3D conical spread-entry fan-out (1004) "
        "that feeds 3D stacked lane clusters directly rather than distributing signals through a flat 90-degree T-junction bus. "
        "At the interior of the conical fan-out sits a scaled 2-level 3D intersecting-X omnidirectional hub hierarchy comprising "
        "a Level-1 top 3D intersecting-X hub (1006) feeding Level-2 local balanced 45-degree X-hub clusters (1008). "
        "The Level-1 hub (1006) combines a flat 45-degree X routing plane intersected at 90 degrees by one or two orthogonal "
        "upright intersecting X-planes (1010), providing 8 diagonal exit directions in a 2-plane configuration or 12 diagonal "
        "exit directions in a 3-plane configuration. Scaling from a flat star to a 2-level hierarchy reduces hub-center spokes "
        "from 128 down to 8 top spokes."
    ))
    story.append(P(
        "First-order modeled software verification caught two physical layout constraints that are explicitly solved in Part V: "
        "(a) vertical through-silicon vias (TSVs) or interposer vertical vias are landed at endpoint-column vertical via landings (1012) "
        "at each destination column rather than concentrated at the hub-center keepout, avoiding center via congestion (where 256 vias "
        "overflow 78 central keepout sites); and (b) 45-degree diagonal segments are routed on a diagonal-capable interposer or package "
        "metal routing layer (1018) so diagonal length savings are not lost to Manhattan stair-stepping. "
        "To provide synchronized zero-skew arrival without full balanced H-tree wire bloat, a selectable serpentine delay matcher is "
        "layered onto the conical X-hub fabric: either a Global W-Overlay serpentine delay matcher (1014) maintaining 0.0 ps global skew, "
        "or a 2-Zone W-Overlay staggered sync wave matcher (1016) providing 0.0 ps in-zone skew across two staggered arrival waves."
    ))

    story.append(P("8B.2 Modular Geometric Routing Library {X, H, W, Y, K, V, F, E, D, P} and Power-Gated D/P Fault-Bypass Loops (FIG. 11)", S_H2))
    story.append(P(
        "Referring to FIG. 11, Part V provides a modular geometric routing library (1100) selectable per branch inside the 3D cone "
        "and intersecting-X fabric: (i) X or mini-H zero-skew local hub cells (1102), where a local balanced 45-degree X-tree matches "
        "0.0 ps local skew while reducing local wire energy by 29.7%-31.1% and arrival time by 32.8%-33.5% relative to a local H-tree; "
        "(ii) V-slice forward conical spread branches (1104) providing the shortest direct path (1.08 mm modeled mean path, 11.8 ps skew) "
        "when locked-step arrival is unnecessary; (iii) K-tap straight trunks with angled side taps (1106) keeping a straight fast 1x/2x "
        "lane untouched (100.0 ps modeled arrival) while peeling off angled taps to sub-1 rounding lanes and wide 512b+ lanes; "
        "(iv) Y-split 120-degree hex branches (1108) aligning naturally with hex clusters at 0.0 ps skew and lower reflection than 90-degree bends; "
        "and (v) F/E multi-tap parallel lane combs (1110) stacking parallel fast, sub-1, and wide lanes side by side off one feeder with "
        "optional W-meander or HoldGate fence alignment."
    ))
    story.append(P(
        "For normal traffic, packets traverse a direct normal-traffic fast path (1118) while bypass loops remain power-gated OFF. "
        "A fault, thermal hotspot, or stall detector and sleep-gate controller (1116) selectively wakes either a power-gated D-loop "
        "dual-path fault-bypass ring (1112) or a power-gated P-loop stem plus HoldGate retry return loop (1114) strictly during lane faults, "
        "stalls, or thermal hotspots. In first-order 64-lane software modeling, keeping D/P loops power-gated off incurs only +0.5% delay "
        "and approximately 1% energy overhead during normal traffic, while waking D/P bypass during 1-2 faulted or overheated lanes raises "
        "delivery from 96.84%-98.64% to 99.99%-100.0% and cuts overheated mean wait from 27.65 cycles down to 4.15 cycles (with D-loop "
        "approximately 1 cycle faster than P-loop)."
    ))

    story.append(P("8B.3 Zero-Cycle Lookahead Morphing Universal Hub Exits (FIG. 12)", S_H2))
    story.append(P(
        "Referring to FIG. 12, each branch or hub exit incorporates a morphing universal hub exit assembly (1200) so any exit can dynamically "
        "adapt its active physical width to match the exact workload traversing that branch. Each exit comprises a fine-grained narrow "
        "micro-slice bank (1206) (for example, 8 x 64-bit narrow slices S0-S7) coupled through a local pass-gate ganging switch fabric (1208) "
        "(modeled at 3 ps mux delay and 2% switch energy). An upstream packet header or HoldGate width-tag extractor (1202) reads the incoming "
        "operand width tag one cycle ahead of packet arrival and drives a zero-cycle lookahead pre-switch controller (1204) that pre-configures "
        "pass-gate ganging before payload arrival. In operation, the exit morphs seamlessly across a sub-1 fractional active mode (1210) "
        "(lighting a single narrow slice S0 while power-gating S1-S7 off), a standard 1x/2x active mode (1212) (ganging a medium group such as "
        "S0-S3 for 256 bits), and a wide 512b+ burst active mode (1214) (ganging the full bank S0-S7), feeding a downstream universal adaptive "
        "lane interface (1216). First-order software modeling demonstrates a critical engineering rule: zero-cycle lookahead pre-switching "
        "achieves 98.47% bits delivered (vs 97.60% fixed 256-bit exits), reduces mean wait by 34.5% (49.0 vs 74.9 cycles), and reduces "
        "powered slice-cycles by 19.0% (0.810x vs 1.000x fixed); by contrast, allowing each width regroup to stall the lane by even 1 cycle "
        "collapses delivery to 68.91% and inflates mean wait to 815.1 cycles. Zero-cycle lookahead pre-switching is therefore a core structural "
        "requirement of the morphing exit."
    ))

    story.append(P("8B.4 Hollow-Hex 3D Stack with Door Pairings, Thin Ceramic Edge Frame, and 8-Door HoldGate Rapid-Fire Exit Bay (FIG. 13)", S_H2))
    story.append(P(
        "Referring to FIG. 13, the 3D stacked compute module (1300) arranges stacked compute lanes in a hollow-hex 3D stacked lane cluster "
        "(1302) (or solid hex or cube cluster) around a central hollow thermal/optical/cooling core cavity (1304) (with an optional solid core "
        "variant). Adjacent clusters communicate via explicit door-to-door inter-cluster pairings (1306) supporting near-instant digital local "
        "cache/register handoff as well as physical vertical interconnects. Physical implementation supports pure silicon stacked logic dies "
        "(1308) using HBM-style TSV/micro-bump stacking or an optical-crystal all-in-one core with bonded silicon edge logic. "
        "Encircling the stacked silicon dies is a thin ceramic side/edge thermal and structural interposer frame (1310) fabricated from AlN, "
        "SiC, Si3N4, or a high-ceramic silicon-composite mix providing a lateral heat-spreading and CTE-matching edge contact interface (1312) "
        "for heat removal and mechanical rigidity. Output traffic exits through an 8-door HoldGate rapid-fire exit bay (1314) fenced by a "
        "synchronized HoldGate exit fence (1316) capable of firing 8 parallel burst exit doors (D1-D8) simultaneously or aggregating them into "
        "one unified wide exit door feeding a high-throughput burst output bus or interconnect bridge (1318)."
    ))

    story.append(P("8B.5 Part V First-Order Modeled Software Benchmarks and Step 4 Civilian Synergies (Tables 7 and 8)", S_H2))
    story.append(P(
        "All quantitative results in Table 7 are explicitly labeled as first-order modeled software simulation outputs (not fabricated silicon "
        "measurements). Cross-combining Part V across the full civilian portfolio (all-vs-all Step 4 hub-fair scoring across 2,531 "
        "civilian items) identified direct civilian synergies carried into this specification: (1) Hollow-Hex 3D Stack (1302) paired with "
        "Part I HoldGate Per-Lane Carry (100, 110), Part I 3D Compute Cube (300), and Part IV In-Road Dynamic Switching (704, 706); "
        "(2) Scaled 3D Intersecting-X Hub (1006) and D/P Fault-Bypass Loops (1112, 1114) paired with Part II Ceramic-Hex Structural Enclosures "
        "(400) and Part III Power-Gated Overflow Shoulder Lanes (600); and (3) 3D Conical Spread-Entry (1004) paired with Zero-Cycle Lookahead "
        "Morphing Universal Exits (1200), W-Overlay Sync (1014, 1016), Thin Ceramic Edge Frames (1310), and 8-Door HoldGate Rapid-Fire Exit "
        "Bays (1314) for unified end-to-end civilian compute modules."
    ))

    story.append(P("Table 7: Part V First-Order Modeled Software Benchmark Summary (256 / 2,048 Endpoints & Exit Modeling)", S_H2))
    t7_rows = [
        ["Topology / Mechanism (Modeled)", "Mean Path (256 / 2048)", "Arrival Skew", "Mean Arrival", "Wire Energy / Key Modeled Metric"],
        ["Flat 90-deg T-Bus (Baseline)", "6.58 mm / --", "1,122.5 ps", "726.2 ps", "1,784 proxy (high skew)"],
        ["Pure 3D Cone (Direct)", "5.14 mm / --", "761.4 ps", "514.4 ps", "1,317 proxy (lowest raw energy)"],
        ["Full Balanced H-Tree (Ref)", "11.65 / 23.85 mm", "0.0 ps", "1,287.5 / 2,637.5 ps", "3,161 / 51,776 proxy (baseline)"],
        ["Cone + Mini-H + Global W", "8.99 / 17.78 mm", "0.0 ps", "924.6 / 1,832.1 ps", "2,337 / 37,034 (-26.1% to -28.5%)"],
        ["Cone + Scaled X-Hub + Global W", "8.69 / 17.49 mm", "0.0 ps", "890.0 / 1,796.9 ps", "2,254 / 36,362 (-28.7% to -29.8%)"],
        ["Cone + Scaled X-Hub + 2-Zone W", "7.06 / 13.97 mm", "0.0 ps in-zone", "716.6 / 1,424.2 ps", "1,818 / 28,872 (-42.5% to -44.2%)"],
        ["Power-Gated D/P Bypass (64-Lane)", "Normal +0.5% delay", "Fault/Hotspot", "Wait: 27.65->4.15 cyc", "Delivery: 96.84-98.64% -> 99.99-100%"],
        ["Morphing Exit (0-Cyc Lookahead)", "vs Fixed 256b Exit", "3 ps mux", "Wait: 49.0 vs 74.9 cyc", "98.47% deliv; 0.810x slice-cycles"],
        ["Morphing Exit (1-Cyc Stall Penalty)", "Collapse Baseline", "1-cyc stall", "Wait: 815.1 cyc", "68.91% deliv (proves lookahead rule)"],
    ]
    story.append(make_table(t7_rows, [1.85*inch, 1.15*inch, 0.90*inch, 1.15*inch, 1.45*inch]))
    story.append(Spacer(1, 8))

    story.append(P("Table 8: Part V Multi-Option Build Tiers (Tier C Commercial, Tier M Middle/Industrial, Tier P Private/Top-End)", S_H2))
    t8_rows = [
        ["Build Tier", "Routing, Hub & Exit Options", "3D Stack, Ceramic Frame & Exit Bay Options"],
        ["Tier C (Commercial)", "Opt C1: 3D Cone + Mini-H + Global W on standard Manhattan metal; Opt C2: Cone + 2-Plane Scaled X-Hub + Global W on 45-deg organic/silicon interposer with K-taps.", "Opt C1: Solid-hex HBM-style silicon stack with thin AlN edge frame (1310); Opt C2: 8-door HoldGate exit bay (1314) + fixed or 4-slice morphing exits."],
        ["Tier M (Middle / Industrial)", "Opt M1: Cone + 2-Level Scaled X-Hub + 2-Zone W-Overlay with endpoint-column vias (1012) and power-gated D-loop bypass (1112); Opt M2: 8-slice zero-cycle lookahead morphing universal exits (1200) + Y/K hex splits.", "Opt M1: Hollow-hex 3D stack (1302) with central cooling cavity (1304) and AlN/SiC ceramic edge frame (1310); Opt M2: Integrated with Parts I, III overflow, and Part IV in-road switching."],
        ["Tier P (Private / Top-End)", "Opt P1: Full 3-Plane (12-Direction) 2-Level Scaled 3D Intersecting-X Hub + selectable Global/2-Zone W-Overlay + full {X,H,W,Y,K,V,F,E,D,P} library + zero-cycle morphing exits (1200); Opt P2: Coupled with Part IV 1024b+ Collatz scale-folding.", "Opt P1: Hollow-hex optical-crystal core with bonded silicon edge (1308) + Si3N4/AlN ceramic-Si composite edge frame (1310) + dual 8-door HoldGate rapid-fire bays (1314); Opt P2: Full Parts I-V + 64/205,094 unified platform."],
    ]
    story.append(make_table(t8_rows, [1.05*inch, 2.75*inch, 2.70*inch]))
    story.append(Spacer(1, 8))


    # 8C. Detailed Description - Standalone Part VI
    story.append(P("8C. DETAILED DESCRIPTION OF PART VI (STANDALONE): HARDWARE/SOFTWARE SECURITY HOOKS, UNIFIED NATIVE/HYBRID CUDA & SCALABLE N-PLANE CUT-OFF FALLBACK, GEM-SILICON & ADAPTIVE-STIFFNESS SUBSTRATES, AND SUB-LEVEL ROUNDING UNDERLANES", S_H1))
    story.append(P(
        "Part VI is a fully standalone, commercially licensable civilian invention family that may be practiced independently "
        "or combined seamlessly with Parts I through V. Part VI discloses four mutually reinforcing engineering pillars: "
        "(1) a layered hardware/software intrusion-detection, moving-target, and HoldGate quarantine security architecture (1400); "
        "(2) a unified native CUDA and CUDA-to-TPU/GPU/XPU translated execution bridge paired with a scalable N-plane independent "
        "hardware-cut-off runtime fallback architecture (1500); (3) Gem-Silicon hybrid thermal/photonic substrates and adaptive-stiffness "
        "(harden-or-soften) flexible-to-rigid chiplet packages (1600); and (4) sub-level rounding underlanes accessed through compact "
        "vertical stepped-via or tapered micro-via drop-ducts beneath the main compute highway. All quantitative tables in Section 8C "
        "are explicitly identified as first-order software-modeled engineering estimates rather than fabricated laboratory hardware measurements."
    ))

    story.append(P("8C.1 Full-Spectrum Hardware/Software Security Stack & HoldGate Quarantine (FIG. 14)", S_H2))
    story.append(P(
        "Referring to FIG. 14, the hardware/software security architecture (1400) protects compute fabrics, on-chip interconnects, "
        "and accelerator memory against probing, fault injection, unauthorized lateral movement, and side-channel leakage while "
        "keeping normal-traffic overhead minimal. Inbound and outbound packet, kernel, and memory-transaction boundaries are stamped "
        "with high-salience entry and exit integrity and trap markers (1402). An upstream-heavy trace engine (1404) allocates denser "
        "audit and integrity trail sampling on hops closer to a suspected source or ingress boundary and progressively lighter sampling "
        "downstream, capturing forensic attribution while capping steady-state bandwidth and storage overhead."
    ))
    story.append(P(
        "Three active defensive mechanisms operate in parallel behind markers (1402) and trace engine (1404): "
        "(a) Hardware and software decoy/canary doors, canary lanes, decoy ports, decoy memory regions, and tarpits (1406) are deployed "
        "with strictly zero legitimate traffic; legitimate system tools and verified paths are registered on a deterministic allow-list "
        "so normal workloads incur near-zero false positives, while decoy placements periodically rotate and fade to stay fresh against "
        "reconnaissance; (b) A remainder-switched generalized Collatz state-transition gate (1408) applies remainder-dependent multiplier "
        "and offset transitions (inspired by generalized Collatz / Conway-style remainder switching) for hardware/firmware challenge-response "
        "authentication, control-flow integrity, and deterministic tamper state-traps; and (c) An O(1) moving-target slot and lane remapper "
        "(1410) rotates active logical-to-physical memory slots, buffer indices, and lane IDs per epoch using a keyed indirection table "
        "(avoiding O(N) data copying) with strict finite anti-exhaustion caps, wraparound guards, and a reserved isolated intake/quarantine slot."
    ))
    story.append(P(
        "A zero-cycle lookahead morphing-exit permission and width enforcer (1412) inspects the 1-cycle-ahead packet header and HoldGate "
        "security tag to enforce allow-list permissions, domain isolation, and micro-slice exit width simultaneously before data enters the "
        "exit bank (1206). Verified traffic proceeds to the verified compute fabric (1414) (Parts I-V tensor lanes, 3D conical entry, and "
        "scaled intersecting-X hub). Any decoy touch, marker mismatch, Collatz state-trap trigger, or thermal/fault anomaly immediately "
        "diverts the transaction into a power-gated HoldGate D/P quarantine and isolated intake loop (1416), leveraging the Part V D-loop "
        "(1112) and P-loop (1114) structures for hardware containment without stalling healthy lanes. Finally, an unneeded-bit bounce-back, "
        "diversion, and zero-leakage register scrubber (1418) returns or diverts leftover non-sensitive bits to reuse/prefetch stores for "
        "system-wide energy and cache-hit credit while deterministically zeroing quarantined, anomalous, or cross-domain registers upon "
        "domain cutover or exit."
    ))

    story.append(P("Table 9: First-Order Software-Modeled Security Stack Overhead vs. Detection & Containment (10,000 Monte Carlo Trials)", S_H2))
    t9_rows = [
        ["Security Configuration (Modeled)", "Normal Lat.", "Normal Eng.", "Probe Det.", "Tamper Det.", "Containment", "Legit FP"],
        ["Baseline (No Part VI Security)", "+0.0%", "+0.0%", "12.32%", "17.66%", "1.37%", "0.00%"],
        ["Decoy Doors (1406) + Entry/Exit Markers (1402)", "+0.4%", "+0.6%", "72.51%", "44.22%", "38.97%", "0.01%"],
        ["+ Upstream-Heavy Trace (1404)", "+0.9%", "+1.3%", "83.31%", "59.37%", "56.00%", "0.04%"],
        ["+ Collatz Remainder-Switched State Gate (1408)", "+1.7%", "+2.2%", "93.27%", "82.53%", "78.75%", "0.04%"],
        ["+ O(1) Moving-Target Slot Remapping (1410)", "+2.3%", "+2.9%", "97.42%", "89.36%", "88.90%", "0.02%"],
        ["Full Part VI Stack (+ HoldGate Quarantine 1416 + Scrub 1418)", "+2.9%", "+3.8%", "99.48%", "98.94%", "98.85%", "0.00%"],
    ]
    story.append(make_table(t9_rows, [2.45*inch, 0.65*inch, 0.68*inch, 0.68*inch, 0.72*inch, 0.72*inch, 0.60*inch]))
    story.append(Spacer(1, 6))

    story.append(P("8C.2 Unified Native/Hybrid CUDA Bridge & Scalable N-Plane Independent Cut-Off Runtime Fallback (FIG. 15)", S_H2))
    story.append(P(
        "Referring to FIG. 15, the dual-path runtime and fallback system (1500) supports BOTH a direct native CUDA kernel execution path "
        "(1502) (native warp/thread dispatch without mandatory translation overhead) AND a CUDA-to-TPU/GPU/XPU hybrid translator path "
        "(1504) (PTX/IR retargeting compatible with U.S. Provisional App. No. 64/205,094). A unified runtime dispatch and security "
        "integrity bridge (1506) maps kernels from either path directly onto the Parts I-V HoldGate per-lane carry engine (100), "
        "sandwiched sub-1/wide lanes (700), 3D conical spread-entry (1002), scaled intersecting-X hub (1004), and zero-cycle morphing "
        "exits (1200) while enforcing entry/exit markers (1402) and Collatz state gates (1408)."
    ))
    story.append(P(
        "To guarantee continuous uncompromised execution for security monitors and mission-critical workloads even if both the host "
        "vendor CUDA runtime and the primary translated runtime suffer compromise, deadlock, or fault, a hardware HoldGate cut-off "
        "isolation bar (1508) physically and logically severs a scalable N-plane independent cut-off runtime fallback domain array (1510) "
        "comprising mutually independent fallback planes (1512, 1514, 1516) (N = 2, 3, 4, 5, 6 or higher as coverage requires). Each "
        "fallback plane maintains independent power-gated standby state, zero shared mutable memory with the host vendor runtime or "
        "primary translated runtime, and mutual cut-off from sibling planes, feeding the target 3D conical X-hub and HoldGate tensor "
        "stack (1518) via O(log N) HoldGate mux failover (3 to 5 clock cycles)."
    ))

    story.append(P("Table 10: First-Order Software-Modeled Scalable N-Plane Independent Cut-Off Runtime Fallback Sweep (N = 1..6)", S_H2))
    t10_rows = [
        ["Cut-Off Planes (N)", "Modeled Survival Prob.", "Total Loss Risk (ppm)", "Area Overhead", "Idle Power Overhead", "Failover Latency"],
        ["N = 1 (Single Plane)", "91.8160%", "81,840.0 ppm", "+3.8%", "+1.1%", "2 cycles"],
        ["N = 2 Independent Planes", "99.2169%", "7,830.8 ppm", "+8.0%", "+2.2%", "3 cycles"],
        ["N = 3 Independent Planes (Sweet Spot C/M)", "99.8452%", "1,548.3 ppm", "+12.7%", "+3.3%", "4 cycles"],
        ["N = 4 Independent Planes (Sweet Spot M/P)", "99.9213%", "787.4 ppm", "+17.9%", "+4.4%", "4 cycles"],
        ["N = 5 Independent Planes", "99.9459%", "540.8 ppm", "+23.5%", "+5.5%", "5 cycles"],
        ["N = 6 Independent Planes (Ultra-Coverage)", "99.9613%", "387.2 ppm", "+29.5%", "+6.6%", "5 cycles"],
    ]
    story.append(make_table(t10_rows, [2.05*inch, 1.05*inch, 1.00*inch, 0.80*inch, 0.85*inch, 0.75*inch]))
    story.append(Spacer(1, 6))

    story.append(P("8C.3 Gem-Silicon Hybrid Substrates & Adaptive-Stiffness Harden-or-Soften Chiplet Packages (FIG. 16)", S_H2))
    story.append(P(
        "Referring to FIG. 16 (Panel A), the Gem-Silicon hybrid compute substrate stack (1602) obeys strict physical realism: active "
        "CMOS, SiC, or GaN logic transistors remain fabricated inside thinned active tensor chiplets (1604) (20-50 um thickness), while "
        "crystalline gem or optical-crystal materials replace the bulk passive substrate, heat spreader, or interposer core (1610) via "
        "a CTE-matched buffer and low-thermal-resistance reactive-nanolayer bonding interface (1608), optionally augmented by a side/top "
        "cold-plate and Part V ceramic edge frame spreader (1606). First-order modeling at 150 W on a 10x10 mm active chiplet (Table 11) "
        "shows synthetic diamond-on-silicon / diamond-core (k ~ 1,800 W/mK) cuts substrate thermal drop by 45.2% (3.26 K vs 5.95 K for "
        "bulk silicon), and 4H-SiC hybrid (k ~ 420 W/mK) cuts thermal drop by 38.8% (3.64 K) while adding 3 MV/cm breakdown field. "
        "Honest thermal boundaries are equally clear: sapphire/SOS (k ~ 38 W/mK, dT = 19.75 K) is suited to low-power RF/radiation-isolated "
        "nodes rather than unassisted 150 W hot dies, and quartz/optical-crystal cores (k ~ 8.5 W/mK, dT = 90.94 K if forced solely "
        "through quartz) require placing active silicon logic at the bonded edge with side/top diamond or cold-plate spreading (1606)."
    ))

    story.append(P("Table 11: First-Order Modeled Gem-Silicon Hybrid Substrates (150 W, 10x10 mm Thinned 30 um Active Si Chiplet)", S_H2))
    t11_rows = [
        ["Passive Substrate / Core (1610)", "k (W/mK)", "E (GPa)", "CTE (ppm/K)", "dT_sub (K)", "Honest Engineering Role & Constraint"],
        ["Bulk Monocrystalline Si (Baseline)", "148.0", "165", "2.60", "5.95 K", "Baseline active CMOS + bulk Si interposer"],
        ["Synthetic Diamond-on-Si / Diamond-Core", "1,800.0", "1,050", "1.10", "3.26 K", "-45.2% dT; requires CTE buffer (1608) for 1.5 ppm/K mismatch"],
        ["4H-SiC + Bonded Si Hybrid", "420.0", "450", "4.00", "3.64 K", "-38.8% dT + 3 MV/cm high-voltage/power isolation"],
        ["Sapphire (Al2O3) / Silicon-on-Sapphire", "38.0", "345", "7.50", "19.75 K", "Ultra-low parasitic cap, RF/rad isolation; low-power/top-cooled"],
        ["Quartz / Optical-Crystal + Bonded Si Edge", "8.5", "76", "0.55", "90.94 K*", "Photonic waveguide core; *must use side/top spreader (1606)"],
    ]
    story.append(make_table(t11_rows, [1.85*inch, 0.58*inch, 0.52*inch, 0.68*inch, 0.62*inch, 2.25*inch]))
    story.append(Spacer(1, 6))

    story.append(P(
        "Referring to FIG. 16 (Panel B), the adaptive-stiffness (harden-or-soften) flexible-to-rigid chiplet package (1612) enables "
        "curved, conformable, or shock-absorbing compute assemblies without fracturing rigid semiconductor dies. Thinned rigid silicon "
        "or Gem-Silicon chiplet islands (1614) (20-50 um, e.g., 25 um nominal) are placed near the neutral mechanical plane and linked "
        "by serpentine or Part V W-overlay flexible interconnects (1616) over a switchable-modulus variable-stiffness interposer frame "
        "or structural ribs (1618). In the softened state (E ~ 2-18 MPa), the package bends safely down to ~6.2-8.6 mm macro bend radius "
        "to conform to curved hulls, wearables, or robotics; once conformed, cooling or phase-locking hardens the frame (E ~ 2.4-9.2 GPa, "
        "178x to 2,400x stiffness switch) for vibration-locked high-speed operation (Table 12)."
    ))

    story.append(P("Table 12: First-Order Modeled Adaptive-Stiffness (Harden/Soften) Substrates (25 um Thinned Rigid Islands)", S_H2))
    t12_rows = [
        ["Switchable-Modulus Matrix / Ribs (1618)", "E_soft (MPa)", "E_hard (MPa)", "Switch Ratio", "T_trig (C)", "Safe R_bend"],
        ["Standard FR-4 / Rigid PCB (Baseline)", "18,000", "18,000", "1.0x", "N/A", "Rigid only"],
        ["Shape-Memory Polymer (SMP) Frame", "12.0", "2,400", "200.0x", "65.0 C", "8.1 mm"],
        ["Dynamic-Covalent Vitrimer Interposer", "18.0", "3,200", "177.8x", "110.0 C", "8.6 mm"],
        ["TPE + LMPA (Field's Metal Bi-In-Sn) Ribs", "4.5", "9,200", "2,044.4x", "62.0 C", "7.0 mm"],
        ["TPE + Ga-In Eutectic Microchannel Stiffener", "2.0", "4,800", "2,400.0x", "29.8 C*", "6.2 mm"],
    ]
    story.append(make_table(t12_rows, [2.25*inch, 0.78*inch, 0.80*inch, 0.78*inch, 0.82*inch, 0.72*inch]))
    story.append(Spacer(1, 6))

    story.append(P("8C.4 Sub-Level Rounding Underlanes via Vertical Stepped-Via / Tapered Drop-Ducts (Cross-Linked to Parts IV & V)", S_H2))
    story.append(P(
        "In a further 3D layout refinement applicable to the sandwiched heterogeneous lane fabric (700, 902) of Part IV and the 3D "
        "conical intersecting-X hub and morphing exits (1000, 1200) of Part V, the narrow sub-1 fractional and rounding lanes (714, 902) "
        "are relocated onto a dedicated lower-metal or sub-level rounding plane positioned vertically beneath the main primary highway "
        "rather than occupying sideways lateral tracks on the main routing layer. Because sub-1 rounding remainders carry significantly "
        "fewer bits than 512-bit+ wide bursts (716), they drop downward from main-layer Y-split/K-tap junctions through compact vertical "
        "drop-ducts into the sub-level rounding underlane and return upward at the merge HoldGate (718). Honest fabrication physics: in "
        "monolithic CMOS back-end-of-line (BEOL) metal stacks, each curved drop-duct is realized as a compact stepped-via staircase "
        "stepping across adjacent metal layers (e.g., M_k -> M_{k-1} -> M_{k-2}); in glass, organic, or silicon interposers and RDL "
        "packages, the drop-duct is realized as a tapered micro-via or plated conformal drop-duct. Removing sideways rounding lanes from "
        "the primary routing plane allows tighter lateral packing of fast 1x/2x (712) and wide 512b+ (716) lanes while preserving zero-drift "
        "HoldGate exact release."
    ))
    story.append(P(
        "Omnidirectional sub-level coverage: the sub-level rounding plane is not limited to one lane or one axis. "
        "Sub-level rounding underlanes are routed beneath every fast 1x/2x (712), wide 512b+ (716), and primary lane that "
        "needs rounding, in every routing direction of the highway, including the diagonal and orthogonal exits of the 3D "
        "intersecting-X hub (1000) and the door-to-door pairings of the hollow-hex stack (1300). Each such lane drops its "
        "narrow sub-1 rounding payload through its own compact vertical drop-duct, so the omnidirectional sub-level plane "
        "carries rounding traffic for all directions at once while the main highway layers stay free of sideways rounding lanes. "
        "Exact HoldGate release at the merge (718) is unchanged, so the speed gain comes from removing lateral congestion "
        "rather than from discarding any remainder."
    ))

    # 8C.4A /: tiny signed / negative-exponent multiplicative scaling with final HoldGate rescale
    story.append(P("8C.4A Tiny Signed / Negative-Exponent Multiplicative Scaling with Final HoldGate Rescale (Cross-Linked to Parts I & IV)", S_H2))
    story.append(P(
        "In tensor and wide-word workloads where the dominant arithmetic is multiplication and addition is comparatively rare, "
        "the compute lanes (100, 700, 714) may operate on values carried in a bounded tiny signed form. Each transported value x is "
        "represented as a compact signed mantissa m, with magnitude strictly inside the open interval (-1, 1), together with a separate "
        "signed scale exponent e and a 1-bit sign, so that the transported tiny value is t = x * 2^e with a negative scale exponent e (equivalently t = x * b^e for a chosen radix b), and the original value is recovered as x = t * 2^(-e). A giant magnitude is "
        "therefore transported as a tiny mantissa paired with a large negative scale exponent. For example, a value on the order of 2^512 is carried "
        "as a mantissa scaled by 2^-512 (a -512 scale), and the exponent field, not the lane width, records how large the value really is. "
        "The negative scale exponent is arbitrary and configurable, with no -512 cap: it may be -1, -2, -512, -1024, -4096, -65536, or any smaller (more negative) value the workload needs, so values can be scaled as tiny as wanted and inflated at the exit as large as needed. The exponent is held in a configurable E-bit signed exponent field, for example a 16-bit field (range beyond +/-32,000), a 32-bit field (range beyond +/-2 billion), or a variable-length exponent field that grows only when a larger magnitude is encountered, so the exponent storage stays small for ordinary values, and the mantissa may be "
        "multiplied by another tiny mantissa or by a small factor such as 1 or 2 without widening the lane."
    ))
    story.append(P(
        "Multiplication: when two transported values are multiplied, the compact mantissas are multiplied on a fast narrow lane and the "
        "scale exponents are added (e_product = e_a + e_b), while the result sign is the exclusive-or of the two operand signs (1-bit "
        "sign-parity tracking). Because both mantissas have magnitude below 1, their product also has magnitude below 1, so the mantissa "
        "multiply itself cannot overflow the narrow lane. Honest precision boundary: the product of two mantissas can have more "
        "fractional bits than either operand, and repeated multiplication drives mantissa magnitudes toward zero, which is underflow or "
        "loss of significant bits if left unchecked. The separate scale-exponent counter prevents this: whenever a mantissa product falls "
        "below a chosen normalization threshold, the mantissa is shifted left (renormalized) and the exponent counter is decremented by "
        "the same shift, so significant bits are preserved in the mantissa and the lost scale is recorded in the exponent. Any bits shifted "
        "out beyond the mantissa width are captured by the HoldGate residual registers (710, 718) or the sub-level rounding underlanes "
        "rather than discarded, so exactness is retained when those held bits are carried to the exit."
    ))
    story.append(P(
        "Rare addition: addition is not free in this form. Two transported values can be added directly only after their mantissas are "
        "aligned to a common scale exponent (the mantissa with the smaller exponent is shifted to match the larger exponent). The rare "
        "aligned additions are routed through the sub-level rounding underlanes beneath the lanes, where the alignment shift, the narrow "
        "add, and any rounding remainder are handled, and the HoldGate releases held remainders exactly at the merge. Thus the fast path "
        "stays multiply-dominant, and the uncommon additions still conserve remainders."
    ))
    story.append(P(
        "Final HoldGate rescale (inflate-on-exit): while a value stays inside the lanes it travels as the compact mantissa plus its "
        "exponent and sign. At the HoldGate exit, a single exact scale-up multiply (or an equivalent exact binary shift when the radix is 2) "
        "applies the accumulated scale exponent and restores the target magnitude, for example inflating a -512-scaled mantissa back to its "
        "full giant size. The inflation is exact when the mantissa and the held HoldGate remainder together contain every significant bit; "
        "if a deployment deliberately truncates the mantissa, the result is a bounded approximation and the bound is set by the retained "
        "mantissa width. The speed benefit is that intermediate transport and multiplication use narrow mantissas and cheap exponent "
        "addition instead of moving full 512-bit or 1024-bit words on every hop; the cost of restoring full width is paid once, at the exit. "
        "This negative-exponent multiplicative scaling is a selectable lane mode alongside the sandwiched sub-1 lanes (714), the Collatz "
        "scale-folding pipeline (800), and the sub-level rounding underlanes, and it may be enabled per lane by the in-road sensor (704)."
    ))

    story.append(P("8C.5 Civilian-Safe Part VI Step 4 Synergies & Multi-Option Tier C / Tier M / Tier P Build Matrix", S_H2))
    story.append(P(
        "An all-vs-all combinatorial Step 4 evaluation across the civilian-safe portfolio identified top Part VI pairings "
        "including: Decoy/Canary Doors (1406) x Upstream-Heavy Trace (1404); Upstream-Heavy Trace (1404) x Part IV Inverse-Path Balancing "
        "(700), Collatz Scale-Folding (800), Part V 3D Conical Entry (1002), and Native/Hybrid CUDA Bridge (1500); Decoy Doors (1406) x "
        "Ceramic-Hex Enclosure (400), Entry/Exit Markers (1402), HoldGate Quarantine/Scrubbing (1416, 1418), and Collatz State Gate "
        "(1408); and Gem-Silicon Hybrid Substrates (1602) x Part I HoldGate Per-Lane Carry Engine (100). Table 13 provides multiple "
        "concrete build options within every tier (Tier C, Tier M, and Tier P)."
    ))

    story.append(P("Table 13: Part VI Multi-Option Build Tiers (Multiple Options per Tier: C1-C3, M1-M3, P1-P3)", S_H2))
    t13_rows = [
        ["Build Tier", "Security, CUDA Bridge & N-Plane Fallback Options", "Gem-Silicon, Adaptive-Stiffness & Underlane Options"],
        ["Tier C (Commercial)", "Opt C1: Entry/Exit Markers (1402) + Decoy Doors (1406) + Native/Hybrid CUDA Bridge (1502/1504); Opt C2: Add Upstream-Heavy Trace (1404) + N=2 Cut-Off Fallback (99.22% survival); Opt C3: Add O(1) Slot Remapper (1410) + N=3 Sweet-Spot Fallback (99.85%).", "Opt C1: Bulk Si + AlN Ceramic Edge Frame (1606) + CMOS Stepped-Via Sub-Level Rounding Underlanes; Opt C2: 4H-SiC + Bonded Si Hybrid (3.64 K dT); Opt C3: SMP Adaptive-Stiffness Frame (200x switch, 65 C) + 25 um Thinned Si Islands."],
        ["Tier M (Middle / Industrial)", "Opt M1: Full Security Stack (1400: +2.9% lat, 99.48% probe / 98.94% tamper det.) + N=3 Cut-Off Fallback; Opt M2: Full Stack + Collatz State Gate (1408) + HoldGate D/P Quarantine (1416) + N=4 High-Assurance Fallback (99.92%); Opt M3: Add Zero-Leakage Scrubber (1418) + Morphing-Exit Enforcer (1412).", "Opt M1: Synthetic Diamond-on-Si / Diamond-Core + Thinned Active Si Chiplets (3.26 K dT, CTE buffer 1608); Opt M2: Dynamic-Covalent Vitrimer Adaptive Package (178x switch, self-healing >110 C); Opt M3: Tapered Micro-Via Interposer Sub-Level Rounding Underlanes + Sapphire/SOS RF/Rad Nodes."],
        ["Tier P (Private / Top-End)", "Opt P1: Full Part VI Security Stack (1400) + Dual Native & Translated CUDA (1502/1504) + N=4-6 Scalable Cut-Off Fallback (99.92%-99.96% survival, 4-5 cyc failover); Opt P2: Coupled with Parts I-V 3D Conical 3-Plane X-Hub + 8-Door HoldGate Bay; Opt P3: Dynamic Per-Epoch Collatz + MTD + D/P Quarantine + Full Zero-Leak Scrub.", "Opt P1: Diamond-Core + Optical-Crystal Core with Bonded Si Logic Edge & Side/Top Spreader (1606, 1610); Opt P2: TPE + LMPA Field's Metal Switchable Ribs (2,044x, 62 C) or Ga-In Microchannels (2,400x, 29.8 C active-cooled lock) + Serpentine/W-Overlay Traces (1616); Opt P3: Full 3D Stacked Sub-Level Rounding Underlanes + Ceramic-Hex Enclosure."],
    ]
    story.append(make_table(t13_rows, [1.05*inch, 2.75*inch, 2.70*inch]))
    story.append(Spacer(1, 8))


    # 8C.6 /: tapered root/vein all-direction spreading, unequal direct-to-exit paths, Flashpoint converters
    story.append(P("8C.6 Tapered Root/Vein All-Direction Spreading, Unequal-Length Direct-to-Exit Paths, and Exit/Staged Flashpoint Converters (Cross-Linked to Parts IV & V and Section 8C.4A)", S_H2))
    story.append(P(
        "Tapered root/vein spreading (FIGS. 10, 11, and 13): Instead of routing every branch at one uniform width, a distribution network "
        "spreads outward from a trunk in all directions like a tree, roots, or veins, dividing into branches and micro-leaves that reach the "
        "endpoints. The branch widths follow a Murray-law-style taper, in which the cube of a parent branch width is approximately the sum of "
        "the cubes of its child branch widths, so each branch is sized for the flow it actually carries. The same tapered topology is usable "
        "for three kinds of distribution: power delivery, thermal or liquid-coolant distribution, and compact-mantissa data fan-out. For data "
        "fan-out the taper has a floor: a branch cannot be narrower than the compact payload it carries (about 50-72 bits for the negative-exponent "
        "transit of Section 8C.4A), so the data taper stops at that payload width."
    ))
    story.append(P(
        "First-order modeled taper results (256 endpoints, 4-way branching, 4 levels; modeled pointers, not silicon measurements): for "
        "power or fluid distribution, a full Murray-style taper reduces the width-times-length distribution proxy by 75.44% versus uniform-width "
        "routing (37.72% at half taper). For compact data fan-out with a 64-bit payload floor against a 512-bit-wide uniform reference, the modeled "
        "reduction is 86.67% (43.33% at half taper). For liquid cooling, the honest condition matters: Murray's law is optimal at a fixed total "
        "channel volume. At equal total channel volume, the modeled pumping-power proxy falls 60.81% at half taper and 90.28% at full taper versus "
        "uniform channels. If instead the trunk radius is held fixed and only the branches are narrowed, branch resistance rises and the pumping "
        "proxy increases, so cooling embodiments use the equal-volume Murray sizing rather than simply shrinking branches."
    ))
    story.append(P(
        "Unequal-length direct-to-exit paths: Because the negative-exponent compact transit of Section 8C.4A carries only about 50-72 bits, a "
        "path can go straight to its exit along a direct any-direction root or vein route, and paths of different lengths remain inexpensive. Short "
        "paths shoot straight to the exit; longer paths cost little extra because each millimeter carries only the compact payload. In a first-order "
        "model of 256 endpoints on a 10 mm side, direct any-direction routes have a mean path of 3.82 mm (minimum 0.442 mm, maximum 6.629 mm) versus "
        "5.00 mm mean for Manhattan routes (minimum 0.625 mm, maximum 9.375 mm), a 23.6% shorter mean path, with mean arrival 420.2 ps versus 550.0 ps "
        "at 110 ps/mm. Direct routes leave a raw arrival skew of 680.6 ps (962.5 ps Manhattan) because path lengths are unequal; a HoldGate release "
        "holds earlier arrivals until the synchronized release epoch, giving 0.0 ps release skew at a release time set by the longest path (729.2 ps "
        "direct, 1031.2 ps Manhattan). Power-gated D/P capillary cross-links between neighboring branches stay dormant in normal traffic (about 1.0% "
        "energy overhead) and open only on a fault, stall, or hot spot, raising modeled delivery from 96.0% to 99.84% (worst, 4% fault fraction), "
        "98.0% to 99.96% (middle, 2%), and 99.0% to 99.99% (best, 1%)."
    ))
    story.append(P(
        "Flashpoint converters: A Flashpoint converter is the stage that converts a tiny negative-exponent compact value back into its large "
        "positive output value, that is, the exit rescale of Section 8C.4A realized as a physical conversion point. Where the Flashpoint sits decides "
        "how far the full-width value must travel. Three placements are disclosed: (i) centralized, converting near the root so the wide value travels "
        "almost the whole path; (ii) staged mid-path, converting partway so only the remaining segment is wide; and (iii) exit-placed, converting "
        "right at the exit pad or pin so no on-chip wide-wire hop remains. A fourth reference placement converts at the exit bay one hop before the pad. "
        "First-order modeled wire-energy savings versus a centralized wide-lane baseline, for 512-bit outputs: worst / middle / best compact payloads "
        "of 72 / 64 / 50 bits give centralized 10.74% / 10.94% / 11.28%, staged mid-path 42.97% / 43.75% / 45.12%, exit-bay-before-pad 75.2% / 76.56% / "
        "78.96%, and exit pad/pin 85.94% / 87.5% / 90.23%. For 1024-bit outputs the exit-pad savings are 92.97% / 93.75% / 95.12%. For deep exponents, "
        "computed symbolically from bit counts, exit-pad savings reach 99.89%-99.92% at e = -65536 and about 99.99% at e = -(2^20). The earlier "
        "exit-bay placement left one final wide hop that capped savings near 88.9% for very deep exponents; placing the Flashpoint at the exit pad or "
        "pin removes that hop. The same percentage savings hold for the 8-hop fixed topology and the unequal-length root/vein topology, because both "
        "the compact and wide costs scale with path length; the root/vein topology additionally shortens the absolute path by 23.6%. Honest boundary: "
        "the savings are on-chip interconnect energy up to the pad. If the consumer needs the full-width value off chip, the pad driver still drives "
        "the full-width output, and the Flashpoint itself costs area and conversion energy that are not included in the wire proxy."
    ))
    story.append(P(
        "Iterative first-order optimization (seven loops, stopping rule marginal relative gain below 0.25%), mean modeled wire-energy saving "
        "versus a uniform wide 512-bit baseline, worst / middle / best: Loop 1 compact transit with exit-bay Flashpoint 75.2% / 76.56% / 78.96% "
        "(mean 76.91%); Loop 2 Flashpoint moved to the exit pad 85.94% / 87.5% / 90.23% (mean 87.89%, +14.28% relative); Loop 3 tapered root/vein widths "
        "93.13% / 96.71% / 98.95% (mean 96.26%, +9.53% relative); Loop 4 unequal direct any-direction paths with HoldGate sync, unchanged percentage "
        "(mean 96.26%) but worst-case absolute energy proxy reduced from 197.06 to 150.57 by the 23.6% shorter direct path; Loop 5 gated D/P capillary "
        "cross-links 93.05% / 96.67% / 98.94% (mean 96.22%, -0.045% relative, traded for fault delivery); Loop 6 utilization scheduling plus recapture "
        "of unused returns 93.32% / 96.81% / 98.99% (mean 96.37%, +0.159% relative); Loop 7 taper refinement, unchanged (mean 96.37%). Gains leveled "
        "out from Loop 4 onward, with every later marginal change below 0.25% relative. Scheduling is modeled only as utilization of existing paths, "
        "never beyond physical path limits, and recapture of unused thermal, energy, or bit returns counts conversion losses and never exceeds the "
        "unused return recovered."
    ))
    story.append(P("Table 14: Root/Vein and Flashpoint Multi-Option Build Tiers (Multiple Options per Tier: C1-C3, M1-M3, P1-P3; first-order modeled)", S_H2))
    t14_rows = [
        ["Build Tier", "Root/Vein Spreading & Path Options", "Flashpoint Placement Options"],
        ["Tier C (Commercial)", "Opt C1: Half-taper root/vein power and data distribution (alpha 0.5); Opt C2: Manhattan unequal paths with HoldGate release; Opt C3: Direct any-direction unequal paths (3.82 mm mean) with HoldGate release.", "Opt C1: Staged mid-path Flashpoint (42.97%-45.12% modeled saving); Opt C2: Exit-bay Flashpoint one hop before pad (75.2%-78.96%); Opt C3: Exit pad/pin Flashpoint (85.94%-90.23% for 512-bit outputs)."],
        ["Tier M (Middle / Industrial)", "Opt M1: Full Murray-style taper for power distribution (75.44% proxy reduction); Opt M2: Equal-volume Murray cooling channels (pumping proxy -60.81% to -90.28%); Opt M3: Direct unequal paths + gated D/P capillary cross-links.", "Opt M1: Exit pad/pin Flashpoint for 512-bit outputs (87.5% middle); Opt M2: Exit pad/pin Flashpoint for 1024-bit outputs (93.75% middle); Opt M3: Mixed staged + exit-pad Flashpoints per exit group."],
        ["Tier P (Private / Top-End)", "Opt P1: Full taper + direct unequal root/vein paths + HoldGate release + D/P capillaries; Opt P2: Opt P1 plus 3D conical intersecting-X hub (1000) and 8-door HoldGate exit bay (1314); Opt P3: Opt P2 plus omnidirectional sub-level rounding underlanes.", "Opt P1: Exit pad/pin Flashpoint with 50-bit compact transit (90.23% for 512-bit, 95.12% for 1024-bit); Opt P2: Exit-pin Flashpoint for deep arbitrary exponents (99.89%-99.99% modeled); Opt P3: Per-pin Flashpoints with HoldGate exact residual release."],
    ]
    story.append(make_table(t14_rows, [1.05*inch, 2.75*inch, 2.70*inch]))
    story.append(Spacer(1, 8))


    # 8C.7 -: 3-tier hybrid interconnect
    story.append(P("8C.7 Three-Tier Hybrid Interconnect: Copper + Gem-Silicon/Hybrid Local Hops, Laser-Prism-Crystal Optical Medium/Long Hops, and Selective Wireless EM Hop-Past Links with Acoustic Sensing (Cross-Linked to Sections 8C.4A & 8C.6)", S_H2))
    story.append(P(
        "Flashpoint energy source (honest note): A Flashpoint converter as used herein is the on-chip or on-package exit rescale stage of Sections 8C.4A "
        "and 8C.6 that converts a compact negative-exponent value into its large positive output. It is powered from the ordinary chip power supply, "
        "which ultimately comes from an external source such as a wall supply, a battery, or, in an optically powered embodiment, a laser power feed. "
        "The Flashpoint does not create energy; it performs a scale multiply or equivalent shift, and its own conversion energy and area are part of the "
        "system energy budget. The energy savings reported for Flashpoints are savings of interconnect (wire) energy up to the exit, because compact "
        "payloads move fewer bits along the path."
    ))
    story.append(P(
        "Tier 1 - micron-scale local hops on copper with Gem-Silicon or hybrid cladding: Where wires are still needed, copper remains the conductor, "
        "because copper is the best common low-cost conductor, and the surrounding material is replaced or supplemented by the new materials, "
        "with or without gem materials, or hybrids, so that the local wiring runs cooler and more reliably. Gem-Silicon or hybrid cladding lowers the "
        "local temperature rise, and copper resistance rises about 0.393% per kelvin. First-order modeled result: with an assumed local rise of 4 K / 6 K / 8 K "
        "(worst / middle / best), 4H-SiC+Si hybrid cladding reduces copper resistance by 0.60% / 0.89% / 1.18%, and synthetic diamond-core cladding by "
        "0.70% / 1.04% / 1.38%, relative to plain copper at the same rise. The benefit is real but small in resistance; the larger cladding benefits are "
        "thermal headroom and reliability. Copper wins on energy for short hops because an optical link pays a fixed emitter/modulator and detector "
        "conversion overhead on every bit regardless of distance."
    ))
    story.append(P(
        "Tier 2 - millimeter-and-beyond hops on laser-prism-crystal optical waveguides: For medium and long hops, laser-prism-crystal optical "
        "waveguides replace wide copper runs, optionally stacking several wavelengths on one waveguide (wavelength-division multiplexing, WDM), and "
        "carry the compact negative-exponent payloads of Section 8C.4A to exit Flashpoints. The model counts the electrical-to-optical and "
        "optical-to-electrical conversion overhead honestly. Assumed first-order values: copper 300 / 150 / 80 fJ per bit per mm; optical conversion "
        "overhead 1000 / 400 / 150 fJ per bit; optical propagation 10 / 5 / 2 fJ per bit per mm (worst / middle / best). With these assumptions the "
        "crossover distance beyond which optical uses less energy than copper for the same bit count is 3.45 mm (worst), 2.76 mm (middle), and 1.92 mm "
        "(best). Below the crossover, for example at 0.1 mm and 1 mm, copper wins; at 5 mm optical wins in every case (for a 64-bit compact payload, middle: "
        "48,000 fJ copper versus 27,200 fJ optical), and at 10 mm the middle optical energy is 28,800 fJ versus 96,000 fJ copper. WDM with 4 / 8 / 16 "
        "wavelengths reduces the waveguide count for a 512-lane equivalent from 512 to 128 / 64 / 32. The crossover depends on the assumed overheads and "
        "should be re-measured for a specific process."
    ))
    story.append(P(
        "Tier 3 - selective wireless electromagnetic hop-past links, plus acoustic sensing: Wireless electromagnetic, mmWave, or THz links propagate "
        "at roughly 100,000-300,000 km/s depending on the medium, slower than light in vacuum but able to hop past obstacles, congestion, and faults "
        "instead of detouring around them. They are used selectively for broadcast, synchronization, and congestion or fault bypass, not as the main "
        "data fabric. First-order modeled delays include a transceiver latency of 40 / 20 / 10 ps (worst / middle / best). At 0.1 mm the wireless link is "
        "slower than direct copper (worst 41.0 ps versus 15.0 ps; best 10.5 ps versus 8.0 ps). At 1 mm it is faster than direct repeatered copper "
        "(middle 26.7 ps versus 110 ps) and faster than a copper detour. At 5 mm, middle wireless takes 53.4 ps versus 550 ps direct copper and 880 ps "
        "detoured copper. Optical remains fastest in flight (middle 26.7 ps at 5 mm). Wireless energy per bit is dominated by transceiver overhead "
        "(about 1000 / 500 / 200 fJ per bit), so at 1 mm it costs more than copper (middle 502 fJ versus 150 fJ per bit), while at 5 mm it costs less than "
        "copper (middle 510 fJ versus 750 fJ). Micron-scale acoustic or vibration waves travel much more slowly, about 8.4 km/s in silicon and about "
        "18 km/s in diamond, roughly 1,078 times and 505 times slower than repeatered copper electrical signals at 110 ps/mm; a 10 um hop takes about "
        "1.19 ns in silicon and 0.56 ns in diamond. Acoustic waves are therefore scoped to local thermal and tamper sensing and alert paths, not to "
        "clock-speed data transport."
    ))
    story.append(P(
        "Integration with compact payloads, Flashpoints, tapered root/vein spreading, and CUDA / replacement-CUDA security: The three tiers are "
        "selected per hop by distance and condition: Tier 1 copper-hybrid below the crossover, Tier 2 optical prism-crystal beyond it, and Tier 3 wireless "
        "hop-past selectively for broadcast, sync, and bypass. Payloads travel as compact negative-exponent values and are inflated by exit-pad Flashpoints. "
        "The tiers can follow the tapered root/vein distribution of Section 8C.6. Native CUDA and replacement-CUDA runtimes and the security hooks of "
        "Part VI schedule traffic across the tiers and isolate channel domains physically, so that a fault or compromise on one channel domain does not "
        "propagate to another, with the N-plane independent cut-off fallback available as a safe fallback. Iterative first-order optimization, mean modeled "
        "energy saving versus wide 512-bit copper, worst / middle / best: Loop 1 compact payload on copper with exit-bay Flashpoint 83.82% / 85.38% / 88.12% "
        "(mean 85.77%); Loop 2 exit-pad Flashpoint 85.94% / 87.5% / 90.23% (mean 87.89%); Loop 3 Tier 1 cladding 86.02% / 87.62% / 90.37% (mean 88.00%); "
        "Loop 4 Tier 2 optical beyond the crossover 90.38% / 92.52% / 95.21% (mean 92.70%); Loop 5 selective Tier 3 wireless bypass 90.40% / 92.48% / 95.17% "
        "(mean 92.68%, slightly lower energy efficiency, used for latency and bypass); Loop 6 channel isolation, fallback, scheduling, and recapture "
        "90.77% / 92.79% / 95.39% (mean 92.98%); Loop 7 refinement unchanged (mean 92.98%). Scheduling improves utilization only toward physical limits, "
        "and recapture of unused returns counts conversion losses and never exceeds the unused return."
    ))
    story.append(P("Table 15: Three-Tier Hybrid Interconnect Multi-Option Build Tiers (Multiple Options per Tier: C1-C3, M1-M3, P1-P3; first-order modeled)", S_H2))
    t15_rows = [
        ["Build Tier", "Tier 1 Local Copper-Hybrid & Tier 2 Optical Options", "Tier 3 Wireless Hop-Past, Acoustic Sensing & Security Options"],
        ["Tier C (Commercial)", "Opt C1: Copper local hops with hybrid cladding, optical only beyond 3.45 mm; Opt C2: Copper local hops, optical beyond 2.76 mm; Opt C3: Copper local hops with Gem-Silicon cladding plus exit-pad Flashpoints.", "Opt C1: Wireless hop-past only for fault bypass; Opt C2: Wireless broadcast and sync for HoldGate epochs; Opt C3: Acoustic thermal sensing alerts on silicon."],
        ["Tier M (Middle / Industrial)", "Opt M1: Laser-prism-crystal optical for hops beyond 2.76 mm with 8-wavelength WDM; Opt M2: Optical plus compact negative-exponent payloads; Opt M3: Optical plus tapered root/vein distribution.", "Opt M1: Wireless congestion and fault bypass on hops of 1 mm or more; Opt M2: Acoustic tamper sensing on silicon or diamond; Opt M3: Channel-domain isolation between copper and optical domains."],
        ["Tier P (Private / Top-End)", "Opt P1: Diamond-core cladding local copper plus optical beyond 1.92 mm with 16-wavelength WDM; Opt P2: Opt P1 plus 50-bit compact payloads and exit-pin Flashpoints; Opt P3: Opt P2 plus unequal direct root/vein paths.", "Opt P1: Wireless hop-past plus optical for long hops; Opt P2: Diamond acoustic tamper sensing plus wireless alerts; Opt P3: Full three-tier physical channel-domain isolation with N-plane cut-off fallback."],
    ]
    story.append(make_table(t15_rows, [1.05*inch, 2.75*inch, 2.70*inch]))
    story.append(Spacer(1, 8))


    # 8C.8 : crystal-wrapped rack-chain enclosure, hardware path-cut switches, 4-mode neutralization
    story.append(P("8C.8 Crystal-Wrapped or Crystal-Embedded Rack-Chain Enclosure, Physical Hardware Path-Cut Switches, and Four-Mode Owner-Perimeter Signal Neutralization (Cross-Linked to Sections 8C.1, 8C.6 & 8C.7)", S_H2))
    story.append(P(
        "Crystal-wrapped rack-chain enclosure: The rack-level build chain, from the base rack configuration up to the top all-in-one rack configuration, "
        "may be wrapped by, or embedded within, a crystal or optical-hybrid shell. The shell provides physical containment, an optical sensing mesh that "
        "detects drilling, probing, or opening, electromagnetic shielding, and a monitored thermal path, and it encloses the compute, interconnect, and "
        "security hardware of Parts I-VI together with the three-tier interconnect of Section 8C.7. First-order modeled results, starting from the prior "
        "Part VI stack (probe detection 99.48%, tamper detection 98.94%, containment 98.85%), for worst / middle / best cases: with the physical shell only, "
        "probe 99.70% / 99.79% / 99.86%, tamper 99.42% / 99.58% / 99.72%, containment 99.35% / 99.52% / 99.68%; adding the optical mesh, probe 99.78% / 99.88% / 99.94%; "
        "with all four wrap layers (physical shell, optical mesh, EM shield, thermal-path sensing), probe 99.84% / 99.93% / 99.98%, tamper 99.73% / 99.87% / 99.96%, "
        "and containment 99.66% / 99.83% / 99.94%. Honest residual gap: some attack classes bypass any shell, including use of compromised legitimate keys or "
        "credentials, insider or supply-chain implants, and side channels through required openings such as power, cooling, and owner input/output doors. "
        "The model assigns these a residual floor, so the wrapped enclosure approaches but does not reach 100%, and 99.99% is reached only for owner "
        "availability with redundant keys in the best case, not for detection or containment."
    ))
    story.append(P(
        "Physical hardware path-cut switches: Each copper, optical, and RF channel that crosses the owner perimeter includes a physical switch that can "
        "sever the hardware path itself, not only block traffic logically. A severed path isolates the connected segment into a hardware island on the "
        "owner's own equipment. First-order modeled switch isolation is 99.5% / 99.9% / 99.98% (worst / middle / best), limited by parasitic coupling, "
        "switch leakage, and alternate paths."
    ))
    story.append(P(
        "Four-mode owner-perimeter signal neutralization: When a contaminated or hostile signal, such as a signal from a compromised AI workload, bot, "
        "or intruder, is detected at the owner perimeter, the perimeter hardware selects one or more modes: (1) Reflect, using an impedance mismatch or "
        "optical mirror to send the signal back along its ingress stub; (2) Divert, shunting the signal to a HoldGate D/P hardware quarantine island or "
        "decoy sandbox; (3) Absorb, routing the signal into a grounded resistive or optical energy-absorption sink that physically extinguishes it, with "
        "optional recapture of absorbed energy that counts conversion losses; and (4) Counter-phase neutralize plus hardware path-cut lock, applying "
        "destructive counter-phase cancellation and then severing the copper, optical, or RF path to trap the contaminated workload in an isolated hardware "
        "island. All modes act only on the owner's own perimeter hardware and signals entering or leaving it; no action is taken against third-party systems. "
        "First-order modeled single-mode neutralization, worst / middle / best: reflect 80% / 88% / 93%, divert 90% / 95% / 98%, absorb 92% / 96% / 98.5%, "
        "counter-phase 85% / 92% / 96%. Divert followed by absorb reaches 99.2% / 99.8% / 99.97%, and adding the path-cut lock reaches 99.99% / 99.997% / 99.999% "
        "for signals that arrive through the perimeter paths. Combined with the wrapped enclosure, modeled containment becomes 99.75% / 99.88% / 99.96%, "
        "because perimeter neutralization cannot catch activity that bypasses the perimeter. Optional absorption recapture recovers 4.6% / 9.6% / 19.7% of "
        "hostile signal energy at 5% / 10% / 20% recovery efficiency."
    ))
    story.append(P(
        "Iterative first-order optimization, mean composite of probe detection, tamper detection, and containment across worst / middle / best: "
        "Loop 0 prior stack 99.09%; Loop 1 physical shell wrap 99.62% (+0.538% relative); Loop 2 optical mesh 99.77% (+0.150%); Loop 3 EM shield 99.83% "
        "(+0.061%); Loop 4 thermal-path sensing 99.86% (+0.025%); Loop 5 redundant multi-key streams, composite unchanged because keys improve owner "
        "availability rather than detection; Loop 6 four-mode neutralization plus path-cut lock 99.88% (+0.018%); Loops 7-8 unchanged. Every loop after "
        "Loop 4 changed the composite by less than 0.02%, and the residual floor prevents reaching 100%."
    ))
    story.append(P("Table 16: Crystal-Wrap, Path-Cut, and Neutralization Multi-Option Build Tiers (Multiple Options per Tier: C1-C3, M1-M3, P1-P3; first-order modeled)", S_H2))
    t16_rows = [
        ["Build Tier", "Crystal-Wrapped Rack-Chain Enclosure Options", "Path-Cut & Four-Mode Neutralization Options"],
        ["Tier C (Commercial)", "Opt C1: Physical crystal/optical-hybrid shell wrap; Opt C2: Shell + optical mesh sensing; Opt C3: Shell wrap around the three-tier interconnect.", "Opt C1: Divert to HoldGate D/P quarantine island; Opt C2: Divert + physical path-cut switch; Opt C3: Reflect + divert on copper and optical perimeter channels."],
        ["Tier M (Middle / Industrial)", "Opt M1: Shell + optical mesh + EM shield; Opt M2: Full four-layer wrap including thermal-path sensing; Opt M3: Embedded rack chain within crystal with monitored thermal path.", "Opt M1: Divert + absorb with grounded sink; Opt M2: Counter-phase neutralize + path-cut lock; Opt M3: All four modes selectable per detected signal, with absorption recapture."],
        ["Tier P (Private / Top-End)", "Opt P1: Full four-layer wrap + embedded all-in-one rack chain; Opt P2: Opt P1 + redundant multi-key streams; Opt P3: Opt P2 + full neutralization and path-cut lock.", "Opt P1: Four-mode neutralization on copper, optical, and RF perimeter channels; Opt P2: Path-cut lock into isolated hardware island + decoy sandbox; Opt P3: Full perimeter lock with loss-accounted energy recapture."],
    ]
    story.append(make_table(t16_rows, [1.05*inch, 2.75*inch, 2.70*inch]))
    story.append(Spacer(1, 8))


    # 8C.8A : ephemeral temp-cloud ingress isolation + staged commit + atomic undo
    story.append(P("8C.8A Ephemeral Temporary-Sandbox (Temp-Cloud) Ingress Isolation with Staged-Commit Verification and Atomic Rollback for Compromised Legitimate Credentials", S_H2))
    story.append(P(
        "The security hardware of Sections 8C.1 and 8C.8 continues operating while it handles hostile traffic. Every inbound signal, including a signal "
        "that carries a valid key or a stolen valid key, is executed only inside a disposable temporary sandbox instance (a temp-cloud or Temp). Inbound "
        "signals are never executed directly on the live production core. The live core handles only actions that have been verified as legitimate. "
        "Actions produced inside a Temp are staged and checked by behavioral, quorum, and policy verification. Verified legitimate actions are committed "
        "to the live core. If a stolen valid key produces a staged action that fails behavioral, quorum, or policy verification, the staged action is "
        "atomically rolled back or the Temp is discarded, and the compromised key is revoked, while the live core continues operating without downtime. "
        "In this way a stolen good key is fixed by undoing its action rather than by trusting the key."
    ))
    story.append(P(
        "First-order modeled containment, worst / middle / best, starting from the Section 8C.8 wrapped and neutralized state (overall containment "
        "99.75% / 99.88% / 99.96%). For write and corruption containment, which excludes read-only exposure: before 99.80% / 99.904% / 99.968%, and after "
        "adding temp-cloud ingress isolation, staged commit, atomic undo, and key revocation 99.88475% / 99.95974% / 99.98891%. For overall containment, "
        "including all residuals: after 99.84975% / 99.94894% / 99.98691%. Honest residual gaps remain: read-only exposure of data mirrored into a Temp "
        "unless that data is gated; irreversible external actions unless they are held behind a commit delay; hardware supply-chain implants inside the "
        "live core, which ingress Temps do not reach; side channels through required openings; hostile actions that escape a Temp; and stolen-key actions "
        "that look legitimate and pass behavioral, quorum, and policy checks. The model therefore does not reach 100%. The Tier C, Tier M, and Tier P "
        "options of Table 16 remain available, and each may additionally use temp-cloud ingress isolation with staged-commit undo."
    ))

    # 8C.8B -: 4-modality physical telemetry & known-device/kernel archive baseline verification
    story.append(P("8C.8B Four-Modality Physical Telemetry and Known-Device/Kernel Archive Baseline Verification for Security, Silent-Fault Failover, and Closed-Loop Compute Scheduling (FIGS. 14-16)", S_H2))
    story.append(P(
        "In a further civilian embodiment of the compute and security architecture (NCC, FIGS. 14-16), four orthogonal physical telemetry "
        "modalities are sampled continuously across compute dies, power rails, enclosures, and optical waveguides and compared in real time "
        "against known-device archives, signed kernel libraries, and temperature-normalized baseline logs: "
        "(1) Heat / thermal integration (1 ms to 2 s window) detecting sustained hidden compute, unauthorized total bit-volume dissipation, "
        "thermal-dissipating implants, and cooling or voltage drift; "
        "(2) Energy-frequency spectral profiling of power rails and switching harmonics (10 ns to 50 us window) detecting wrong-sized bit bursts, "
        "unauthorized instruction mixes, and stuck-lane switching shifts even when wire-level packets appear syntactically valid; "
        "(3) Electromagnetic (EM) wave sensing (near-field and RF emission spectra, 5 ns to 10 us window) detecting spoofed hardware modules, "
        "rogue RF transmitters, and unauthorized bus transitions; and "
        "(4) Multi-color / multi-wavelength WDM laser and optical light telemetry (0.5 ns to 50 ns window) monitoring per-wavelength optical power "
        "taps, optical signal-to-noise ratio (OSNR), and color-bin parity across 4 to 32 or more wavelength channels to detect optical tapping, "
        "wrong-sized optical payloads, wavelength drift, and color-lane spoofing."
    ))
    story.append(P(
        "Baseline Calibration and Dual Security / Runtime Function: To prevent legitimate ambient-temperature swings or authorized software updates "
        "from triggering false alarms, baseline signatures are indexed by signed kernel build hash and normalized against ambient and coolant "
        "temperature, while non-emergency anomalies use multi-modal corroboration (reducing first-order modeled false-positive rates from 2.5% to 8.0% "
        "for uncalibrated single-modality alarms down to 0.008% best / 0.035% middle / 0.140% worst). Hard optical-tap or boundary-cut events retain "
        "a single-modality fast path. On the security path, corroborated physical divergence routes traffic into ephemeral temp-cloud quarantine "
        "(Section 8C.8A), triggers atomic rollback and key revocation, or trips physical hardware path-cut switches and perimeter neutralization "
        "(Section 8C.8). Starting from the Section 8C.8A baseline (99.850% / 99.949% / 99.987% overall; 99.885% / 99.960% / 99.989% write/corruption), "
        "first-order software modeling (not silicon-measured) lifts overall containment to 99.904% (worst) / 99.978% (middle) / 99.996% (best) "
        "(-36.3% / -56.4% / -73.6% residual reduction) and write/corruption containment to 99.932% / 99.985% / 99.998% (-41.3% / -62.1% / -77.8% "
        "residual reduction). Honest residual gaps remain: ultra-low-duty stealth implants operating below sensor noise floors, authorized insider "
        "readouts matching signed archive profiles, and un-updated or poisoned calibration libraries; accordingly, no 100% guarantee is claimed."
    ))
    story.append(P(
        "On the NCC compute runtime path, the same four-modality telemetry loop performs self-verifying execution and closed-loop scheduling. "
        "Mid-run silent data corruption (SDC), stuck lanes, or voltage/cooling drift break away from the signed kernel energy-frequency, optical-parity, "
        "and thermal envelope (84.0% worst / 93.0% middle / 97.5% best modeled SDC catch rate), triggering 2-cycle Multi-CUDA plane failover and "
        "cutting wasted AI training compute by 75.0% to 94.0%. Simultaneously, feeding live thermal gradients and power-rail spectra to the scheduler "
        "steers workloads around emerging hotspots ahead of thermal throttling (42.0% / 64.0% / 81.0% modeled throttling-loss reduction; +6.5% / "
        "+11.8% / +18.4% sustained performance-per-watt lift) while dynamically selecting local copper (< 1.9-3.4 mm cool hops), multi-color WDM "
        "optical channels, or compact-mantissa bit widths."
    ))

    story.append(P("Table 17: Four-Modality Physical Telemetry and Closed-Loop NCC Scheduling Build Tiers (Tier C1-C3, M1-M3, P1-P3; First-Order Modeled)", S_H2))
    t17_rows = [
        ["Build Tier & Option", "Active Telemetry Modalities & Archive Scope", "WDM Colors", "Modeled SDC Catch", "Perf/Watt Lift", "Mid Containment"],
        ["Tier C - Opt C1", "Heat + Energy-Freq (2-mod BMC/runtime baseline)", "4", "84.0%", "+6.5%", "99.964%"],
        ["Tier C - Opt C2", "Heat + Energy-Freq + WDM Optical Tap (3-mod)", "8", "89.5%", "+9.2%", "99.971%"],
        ["Tier C - Opt C3", "Full 4-Modality (Heat + EF + EM + 8-color WDM)", "8", "92.0%", "+10.8%", "99.975%"],
        ["Tier M - Opt M1", "4-Modality + Temp-Normalized Signed Kernel Archive", "8", "93.0%", "+11.8%", "99.977%"],
        ["Tier M - Opt M2", "4-Modality + 16-Color WDM Parity + Multi-CUDA N=3", "16", "95.0%", "+13.6%", "99.980%"],
        ["Tier M - Opt M3", "4-Modality + Predictive Hotspot Scheduler + Path-Cut", "16", "96.0%", "+15.1%", "99.983%"],
        ["Tier P - Opt P1", "Full 4-Modality Crystal-Wrap + 16-Color WDM + N=4", "16", "96.8%", "+16.4%", "99.986%"],
        ["Tier P - Opt P2", "4-Modality + 32-Color WDM Parity + Sub-ns Optical Tap", "32", "97.2%", "+17.5%", "99.990%"],
        ["Tier P - Opt P3", "4-Modality + 32-Color WDM + Full Archive Lock + HoldGate", "32", "97.5%", "+18.4%", "99.994%"],
    ]
    story.append(make_table(t17_rows, [1.10*inch, 2.35*inch, 0.65*inch, 0.80*inch, 0.75*inch, 0.85*inch]))
    story.append(Spacer(1, 6))

    # 8C.8C : Bidirectional power-of-2 / squared-count exponent-jump scaling + HoldGate alignment
    story.append(P("8C.8C General Bidirectional Arbitrary-Base and Squared-Count Exponent-Jump Scaling with HoldGate Cross-Scale Residual Alignment (FIGS. 1, 2, 7, 14)", S_H2))
    story.append(P(
                "To accelerate large-magnitude numerical jumps across both scale-up and scale-down operations without hardware division, the compact-mantissa "
        "scaling path of Section 8C.5 is extended with general bidirectional exponent-jump counters supporting an arbitrary configurable base b^k "
        "(including binary b=2, hex b=16, byte-aligned b=256, decimal b=10, example 2^10=1024 coarse ticks, repeated-squaring ladders b^(+/-2^m), "
        "power-tower steps, and workload-adaptive jump bases). Rather than stepping an exponent by single unit shifts (+1 or -1 per cycle), the "
        "exponent counter traverses large dynamic-range jumps in O(log2 k) squaring/combine operations or coarse radix ticks. In first-order "
        "modeling across 2^(+/-1024) (~10^308), binary repeated-squaring 2^(+/-2^m) (10 ops, 102.4x fewer steps than linear) paired with "
        "byte-aligned radix-256 (2^8, 7 ops) or hex radix-16 (2^4, 8 ops) coarse ticks performed best for digital compute hardware because scaling "
        "uses zero hardware multipliers and aligns via exact bit/byte shifts into HoldGate carry buckets; decimal b=10 (9 ops via 5^k LUT) serves "
        "exact-decimal financial workloads, and power-tower / workload-adaptive bases (down to 4 ops) serve extreme-dynamic-range scientific workloads. "
        "Across 5,000 modeled trials, exponent-jump multiplications achieved 100.0% exactness (when mantissas fit active lane width) and cross-scale "
        "additions routed through HoldGate per-lane digital residual-carry buckets (110, 116) achieved 100.0% exactness whenever the exponent delta "
        "lies within the configured HoldGate guard-bucket span (e.g. 64 bits); deltas exceeding a single bucket route to a multi-word HoldGate "
        "residual bucket or bounded sticky-bit rounding, preserving honest physical precision limits."
    ))

    # 8C.8D -: Sealed-container backups, color control, Cloud-Temp profiles, power-jump hopping, carrier-encoded b^k math + NCC code
    story.append(P("8C.8D Sealed-Container Library Backups & Temporary Takeover, Active Live/Temp Signal Color Control, Cloud-Temp Active Profiles, Power-Jump Shielded Multi-CUDA Hopping, Physical Carrier-Encoded b^k Parallel Math, and Verified NCC Reference Code (FIGS. 1, 14-16)", S_H2))
    story.append(P(
        "To close residual calibration-library poisoning, target-pinning, and wide-bus serialization bottlenecks in the civilian compute and security "
        "architecture of Sections 8C.1 through 8C.8C, four coordinated hardware-software mechanisms and a physical carrier-encoded b^k parallel math "
        "path are disclosed for NCC (New CUDA Code), strictly civilian and independently deployable:"
    ))
    story.append(B(
        "1. Sealed-Container Library Backups & Temporary Role Takeover: Clean golden copies of all calibration, device-signature, and signed-kernel "
        "baseline libraries are stored inside physically and logically sealed backup containers that remain closed during normal operation. A sealed "
        "container opens strictly on demand to recalibrate a drifted or suspected live library and then reseals. When a live compute plane or library "
        "unit goes down due to fault, thermal drift, or tamper isolation, an opened sealed container temporarily assumes the operational role of the "
        "downed unit until the primary unit is restored and re-verified."
    ))
    story.append(B(
        "2. Active Live/Temp Signal Color Control & Ephemeral Tag Verification: Optical WDM and multi-band signal lanes enforce active, rotatable "
        "wavelength/color-bin control using distinct ephemeral color tags for live-core signals versus temporary-sandbox (temp-cloud) signals. Any "
        "inbound or internal packet arriving on the wrong color bin, carrying a replayed prior-epoch color tag, or crossing between temp and live "
        "color tags without staged verification fails hardware color-identity gating immediately."
    ))
    story.append(B(
        "3. Cloud-Temp Active Profile Isolation: All active runtime profiles, telemetry comparison state, and untrusted ingress workloads remain "
        "strictly inside ephemeral Cloud-Temp sandboxes and never execute directly inside the sealed core. Only staged, color-verified, and "
        "telemetry-corroborated commits promote across the isolation boundary."
    ))
    story.append(B(
        "4. Arbitrary-Base Power-Jump Non-Linear Hopping Across Independent Shielded Multi-CUDA Planes & Decoy-Lure Redirection: Rather than stepping "
        "sequentially through planes, color slots, or backup containers (0, 1, 2, ...), NCC schedules timed execution hopping (teleporting) across N "
        "independent shielded Multi-CUDA planes, rotatable live/temp color-bin pairs, and sealed-container backup indices using modular arbitrary-base "
        "power-jump / repeated-squaring schedules (idx = (offset + b^((step+1)*jump_pow) mod M) mod M, including b^k and b^(+/-2^m) ladders). "
        "Hostile, color-mismatched, or telemetry-divergent traffic is redirected to a non-production decoy lure plane while legitimate execution hops "
        "to the next shielded plane."
    ))
    story.append(B(
        "5. Physical Carrier-Encoded b^k Parallel Math Acceleration: Distinct multi-color WDM laser wavelengths and/or EM frequency bands physically "
        "represent distinct arbitrary-base b^k exponent/scale tiers (for example, WDM 1530/1538/1546/1554 nm carrying 2^0, 2^8, 2^16, 2^24 and "
        "60/90 GHz EM bands carrying 16^4, 16^8). Compact mantissas travel in parallel across their assigned physical carriers, and optical prism "
        "or RF demultiplexers sort and route each carrier directly into its aligned HoldGate carry bucket (110, 116) without serializing wide "
        "512/1024-bit strings. First-order modeling across 4 / 8 / 16 parallel carriers indicates a 68.0% / 82.5% / 91.0% serialization-cycle cut "
        "and 3.1x / 5.7x / 11.1x effective throughput proxy (0.7-1.8 ns demux overhead; 0.0 drift across 2,000 verified trials), subject to physical "
        "optical/RF dispersion, crosstalk, and demux latency limits."
    ))
    story.append(P(
        "First-Order Modeled Delta Results (Software-Modeled, Not Silicon-Measured; No 100.000% Claim): Adding sealed-container recalibration/takeover, "
        "active live/temp color control, Cloud-Temp active profile isolation, and power-jump shielded Multi-CUDA hopping on top of Section 8C.8B "
        "(99.9043% / 99.9777% / 99.9965% overall; 99.9323% / 99.9848% / 99.9975% write, worst / middle / best) lifts modeled overall containment to "
        "99.9283% / 99.9856% / 99.9981% (cutting remaining residual risk by 25.05% / 35.16% / 45.02%, leaving 717.29 / 144.36 / 19.00 ppm) and "
        "write/corruption containment to 99.9507% / 99.9906% / 99.9987% (27.14% / 38.46% / 48.70% residual cut). Calibration-poisoning residual is "
        "cut by 45.0% / 58.0% / 65.0%, temporary-takeover continuity reaches 99.72% / 99.91% / 99.98%, color-spoof rejection reaches 99.65% / "
        "99.92% / 99.98%, and attacker plane-pinning probability drops to 18.5% / 8.2% / 3.1%. Honest residual gaps remain non-zero: physical "
        "sensor SNR noise floors, authorized insiders matching signed profiles, irreversible external side-effects, and simultaneous multi-domain "
        "power/cooling failure."
    ))
    story.append(P("Listing 1: Verified Non-Secret NCC Reference Algorithmic Implementation (Python 3, Civilian Part VI)", S_H2))
    ncc_listing = """def power_jump_index(step, base, jump_pow, modulus, offset=0):
    if modulus <= 1: return 0
    return (offset + pow(base, max(1, (step + 1) * max(1, jump_pow)), modulus)) % modulus

def holdgate_exact_add(terms):  # terms: list of (mantissa_int, base_b, exp_k)
    acc, max_e = 0, 0
    for mant, b, k in terms:
        acc += mant * pow(b, k)
        if k > max_e: max_e = k
    return acc, max_e

def carrier_bk_parallel_demux_add(carrier_packets, carrier_to_bk):
    # Distinct WDM laser wavelengths / EM bands physically encode b^k tiers -> HoldGate buckets
    buckets, total = {}, 0
    for cid, mant, _color_tag in carrier_packets:
        b, k = carrier_to_bk[cid]
        scaled = mant * pow(b, k)
        buckets[cid] = buckets.get(cid, 0) + scaled
        total += scaled
    return total, buckets

class SealedContainerBackup:
    def __init__(self, cid, baseline):
        self.cid, self.baseline, self.sealed, self.temp_role = cid, dict(baseline), True, None
    def open_recalibrate(self): self.sealed = False; return dict(self.baseline)
    def assume_temp_role(self, plane_id): self.sealed = False; self.temp_role = plane_id; return dict(self.baseline)
    def reseal(self): self.temp_role = None; self.sealed = True

class NCCReferenceRuntime:
    def __init__(self, n_planes=8, n_colors=16, base=3, jpow=2):
        self.n_planes, self.n_colors, self.base, self.jpow = n_planes, n_colors, base, jpow
        self.step, self.plane, self.downed, self.cloud_temps = 0, 0, set, {}
        ref = {"heat_c": 62.0, "efreq_ghz": 1.85, "em_dbm": -42.0, "wdm_dbm": -6.0}
        self.backups = [SealedContainerBackup(i, ref) for i in range(4)]

    def color_tags(self):
        live_c = power_jump_index(self.step, self.base, self.jpow, self.n_colors, 1)
        temp_c = (live_c + power_jump_index(self.step, 5, self.jpow, self.n_colors - 1, 1) + 1) % self.n_colors
        return live_c, (temp_c if temp_c != live_c else (live_c + 1) % self.n_colors)

    def hop_plane(self):
        self.step += 1
        for a in range(self.n_planes):
            c = power_jump_index(self.step + a, self.base, self.jpow, self.n_planes, a)
            if c not in self.downed: self.plane = c; return c
        return self.open_backup_takeover(self.plane)

    def open_backup_takeover(self, bad_plane):
        idx = power_jump_index(self.step, self.base, self.jpow, len(self.backups), bad_plane)
        self.cloud_temps[f"temp_plane_{bad_plane}"] = self.backups[idx].assume_temp_role(bad_plane)
        return -(idx + 1)

    def check_4mod_and_execute(self, prof_key, color_tag, is_temp, telem, terms):
        live_c, temp_c = self.color_tags
        if color_tag != (temp_c if is_temp else live_c): return {"status": "REJECT_COLOR_MISMATCH"}
        if prof_key not in self.cloud_temps:
            b = self.backups[power_jump_index(self.step, self.base, self.jpow, len(self.backups), 2)]
            self.cloud_temps[prof_key] = b.open_recalibrate; b.reseal
        ref = self.cloud_temps[prof_key]
        anom = (int(abs(telem["heat_c"] - ref["heat_c"]) > 4.0) + int(abs(telem["efreq_ghz"] - ref["efreq_ghz"]) > 0.12)
              + int(abs(telem["em_dbm"] - ref["em_dbm"]) > 5.0) + int(abs(telem["wdm_dbm"] - ref["wdm_dbm"]) > 1.8))
        if anom >= 2:
            bad = self.plane; self.downed.add(bad)
            return {"status": "FAILOVER_AND_RECALIBRATE", "temp_role": self.open_backup_takeover(bad), "next": self.hop_plane}
        exact_sum, max_e = holdgate_exact_add(terms)
        return {"status": "COMMIT_OK", "exact_sum": exact_sum, "max_exp": max_e, "next": self.hop_plane}"""
    story.append(Preformatted(ncc_listing, S_CODE))

    # 8D. Detailed Description - Standalone Part VII (Syldrun Non-Secret Architecture)
    story.append(PageBreak)


    story.append(P("8D. STANDALONE PART VII: SYLDRUN NON-SECRET ARCHITECTURE -- MULTI-CUDA INDEPENDENT CUT-OFF FALLBACK, CONTROL-LAYER ORCHESTRATION, AND FORMALLY ENFORCED DECEPTION & QUARANTINE (FIGS. 17-18)", S_H1))
    story.append(P(
        "Commercial Separation and Non-Secret Scope Boundary: Parts I through VI above are independently deployable, "
        "general-purpose commercial compute, routing, hardware security, and substrate inventions free of Syldrun branding. "
        "Standalone Part VII discloses non-secret architectural, runtime fallback, control-layer, deception, and formal-safety "
        "upgrades of the Syldrun platform, building upon the prior U.S. Provisional Patent Applications "
        "Nos. 64/205,094 (CUDA-replacement hybrid translator) and 64/205,101 (Syldrun safety and containment), both filed "
        "November 23, 2026. All private operational keys, secret parameter thresholds, and unfiled trade secrets remain "
        "strictly excluded from this disclosure."
    ))

    story.append(P("8D.1 Syldrun Direct Native CUDA, Hybrid Translator & Scalable N-Plane Independent Cut-Off Multi-CUDA Fallback (FIG. 17)", S_H2))
    story.append(P(
        "Referring to FIG. 17, the Syldrun multi-CUDA runtime and fallback architecture (1700) expands beyond single-translator "
        "operation by coupling a Syldrun control-layer orchestrator (1702) to BOTH a direct native CUDA dispatch plane (1704) "
        "(native warp and kernel execution without mandatory translation latency) AND a CUDA-to-TPU/GPU/XPU hybrid translator "
        "plane (1706) (PTX/IR retargeting compatible with U.S. Provisional App. No. 64/205,094). To ensure that Syldrun security "
        "monitors and mission-critical workloads always retain an uncompromised, deterministic execution substrate even if both "
        "the standard host vendor CUDA stack and the primary replacement/translated CUDA stack experience compromise, stall, "
        "or hardware fault, a hardware HoldGate physical and logical cut-off isolation bar (1708) completely severs a scalable "
        "N-plane independent cut-off multi-CUDA fallback fabric (1710) from both primary stacks."
    ))
    story.append(P(
        "The scalable fallback fabric (1710) scales upward to any coverage depth N >= 2 (e.g., N = 2, 3, 4, 5, 6, or higher), "
        "comprising independent cut-off CUDA plane #1 (1712) and mutually severed sibling cut-off CUDA planes #2 through #N "
        "(1714). Each independent fallback plane maintains power-gated standby state, zero shared mutable memory with either "
        "the host vendor CUDA stack or the primary replacement CUDA stack, and full mutual severance from all sibling planes. "
        "Upon fault, integrity violation, or anomaly trigger, an O(log N) HoldGate failover multiplexer and attestation switch "
        "(1716) executes deterministic fail-closed cutover in 3 to 5 clock cycles onto a clean fallback plane. First-order "
        "software modeling (Table 10) identifies N = 3 independent cut-off planes as the Tier C/M balance sweet spot (99.8452% "
        "modeled survival probability, 1,548.3 ppm total loss risk, 53x risk reduction vs. N = 1, 4-cycle failover) and N = 4 "
        "planes as the Tier M/P high-assurance sweet spot (99.9213% survival, 787.4 ppm loss risk, 104x risk reduction vs. N = 1), "
        "scaling smoothly to N = 6+ for ultra-high-coverage deployments."
    ))

    story.append(P("8D.2 Syldrun Control-Layer Scheduler & Cross-Stack Integration with Parts I-VI (FIG. 17)", S_H2))
    story.append(P(
        "The Syldrun control-layer orchestrator (1702) communicates through a cross-stack target interface (1718) to coordinate "
        "physical execution across the Parts I-VI hardware stack without inventing unverified bandwidth numbers. Specifically, "
        "the control-layer orchestrator (1702) governs: (a) thermal and cooling scheduling across the 3D compute cube cooling "
        "channels (308), ceramic-hex structural thermal frames (400, 1310), and Gem-Silicon passive heat-spreading cores (1610); "
        "(b) fault and thermal-hotspot quarantine via power-gated D/P bypass loops (1112, 1114); (c) zero-cycle lookahead "
        "power-gated lane morphing across universal exits (1200) and sub-level rounding underlanes beneath sandwiched triads "
        "(700); and (d) deterministic HoldGate synchronization across per-lane T=1 residual-carry engines (100), 3D conical "
        "spread-entry and scaled 2-level intersecting-X hubs (1000), W-overlay delay matchers (1014, 1016), and the 8-door "
        "HoldGate rapid-fire exit bay (1314). Where adaptive-stiffness harden-or-soften substrates (1612) are deployed, the "
        "control layer further monitors flex-state telemetry and locks critical compute windows into rigid-state operation."
    ))

    story.append(P("8D.3 Syldrun Non-Secret Safety, Deception, Moving-Target & Formally Verified Fail-Closed Architecture (FIG. 18)", S_H2))
    story.append(P(
        "Referring to FIG. 18, the Syldrun non-secret safety, deception, formal-policy, and hardware quarantine architecture "
        "(1800) layers seven complementary structural and protocol defenses directly over the 3D conical, intersecting-X hub, "
        "and hollow-hex compute and thermal envelope (1818): "
        "(1) High-salience entry/exit integrity trap markers (1802) stamp inbound and outbound kernel, memory, and packet "
        "boundaries so tampering or anomalous egress is immediately flagged; "
        "(2) A bidirectional upstream-and-downstream adaptive audit trace and trail density sampler (1804) concentrates forensic "
        "telemetry both at ingress and upstream branch junctions before payloads fan out across 3D hubs, AND at downstream "
        "egress, exit-bay, and outbound hops, adapting sample density independently in each direction so that movement "
        "upstream or downstream is logged and bounded; "
        "(3) A zero-legitimate-use decoy doors, canary lanes, and tarpit array (1806) presents rotating and fading non-production "
        "honey-ports while routing allow-listed normal workloads exclusively along clean direct paths (0.00% allow-listed false "
        "positives in first-order modeling); "
        "(4) A remainder-switched generalized Collatz state-transition verifier (1808) provides deterministic, low-overhead "
        "runtime sequence integrity checks at branch boundaries; "
        "(5) A Hilbert's Hotel dynamic O(1) slot-remapping moving-target defense engine (1810) shifts active compute and buffer "
        "slot assignments per keyed epoch with bounded anti-exhaustion caps to frustrate spatial probing and replay; "
        "(6) A formally verified fail-closed safety policy enforcer (1812) evaluates machine-checked safety invariants (for "
        "example, invariants formally verified in a proof assistant such as Lean) before committing privileged state transitions "
        "or runtime cutovers, incorporating an owner-authorized hardware-assisted control link for safe human-side stop/recovery "
        "and strictly prohibiting any unauthorized self-propagation or third-party host modification; and "
        "(7) An unneeded-bit bounce-back, diversion, and zero-leakage register scrubber (1814) coupled to a one-way hardware "
        "HoldGate quarantine and power-gated D/P bypass isolation loop (1816) immediately zeroizes stale residue and diverts "
        "flagged probes or tampers into sealed one-way containment without stalling healthy compute lanes."
    ))
    story.append(P(
        "In first-order software modeling of the integrated stack (Table 9), layering these non-secret Syldrun mechanisms over "
        "the 3D conical X-hub and HoldGate fabric lifts modeled probe detection from 12.32% to 99.48%, tamper detection from "
        "17.66% to 98.94%, and containment from 1.37% to 98.85% with 0.00% false positives on allow-listed workloads, at a "
        "modest modeled overhead of +2.9% latency and +3.8% energy while preserving full-speed direct paths and sub-level "
        "rounding underlanes for healthy traffic."
    ))

    story.append(P("8D.3A Bidirectional Upstream and Downstream Adaptive Trace Density, and Owner-Perimeter Defensive Clones, Shadow-Mirror Instances, Local Sentinel Bots, and Synthetic Decoy Replicas (FIG. 18)", S_H2))
    story.append(P(
        "Bidirectional adaptive trace density (1804): The audit trace and trail density sampler (1804) is bidirectional. "
        "In addition to the upstream-heavy sampling of ingress hops and upstream branch junctions, the same sampler places "
        "adaptive trace and audit markers along downstream egress hops, exit-bay departures (1314), outbound packet and "
        "kernel boundaries stamped by the entry/exit integrity trap markers (1802), and any later downstream hop that remains "
        "inside the owner's authorized hardware and software boundary. Sample density is adapted independently for the "
        "upstream direction and the downstream direction according to observed anomaly rate, lane load, and HoldGate epoch, "
        "so that movement in either direction is logged and bounded. A downstream hop that leaves the owner's authorized "
        "boundary is recorded at the boundary marker and is not followed by any defensive agent onto a third-party system."
    ))
    story.append(P(
        "Owner-perimeter defensive clones, shadows, and bots: the Syldrun safety architecture, including the "
        "shadow copies, shadow riders, trail copies left behind on forward and back actions, and clone bubbles running both "
        "ways described in U.S. Provisional App. No. 64/205,101, and the companion bots described for owner-registered units, "
        "is extended here as a non-secret owner-perimeter defensive set. As activity moves forward or back through the "
        "protected envelope (1818), the Syldrun control-layer orchestrator (1702), under the formally verified fail-closed "
        "safety policy enforcer (1812) and HoldGate synchronization, may leave behind or spawn, strictly inside the owner's "
        "authorized hardware and software boundary: (a) authorized defensive clones, including redundant clone instances that "
        "run in both directions and can continue a reversal, containment, or retrieval if another clone is removed; "
        "(b) shadow-mirror instances, including temporary shadow copies and shadow-mirror execution views that observe or "
        "mirror a suspect stream without granting it access to production state; (c) local sentinel or watcher bots, including "
        "companion watcher agents that monitor marked activity and may request in-system diversion of a flagged object into "
        "the one-way hardware HoldGate quarantine loop (1816); and (d) synthetic decoy replicas and trail copies left along "
        "the path, coordinated with the zero-legitimate-use decoy doors, canary lanes, and tarpit array (1806), plus further "
        "owner-authorized defensive replicas of the same class. Each such clone, shadow-mirror instance, sentinel bot, or "
        "decoy replica is spawned only by the owner-authorized control link, is confined to the owner's authorized perimeter, "
        "and is subject to fail-closed formal policy enforcement. None of them performs unauthorized external self-propagation, "
        "and none modifies, deletes from, or plants itself on a third-party host."
    ))

    story.append(P("8D.3B Syldrun Control-Layer Scheduling and Multi-Domain Physical Isolation Across Copper-Hybrid, Optical Prism-Crystal, and Wireless EM Hop-Past Planes", S_H2))
    story.append(P(
        "In a further non-secret embodiment, the Syldrun control-layer orchestrator (1702) schedules traffic of the three-tier hybrid interconnect of "
        "Section 8C.7 across physically distinct channel domains: copper with Gem-Silicon or hybrid cladding for micron-scale local hops, laser-prism-crystal "
        "optical waveguides for medium and long hops, and selective wireless electromagnetic hop-past links for broadcast, synchronization, and congestion "
        "or fault bypass, with micron-scale acoustic sensing feeding thermal and tamper alerts. Each channel domain is isolated physically and logically, "
        "so a fault, congestion event, or compromise detected in one domain is contained there by HoldGate isolation, and traffic is rerouted onto another "
        "domain. The scalable N-plane independent cut-off multi-CUDA fallback fabric (1710) keeps a safe fallback runtime if the active native CUDA or "
        "replacement-CUDA plane or its channel domain fails, and unused thermal, energy, or bit returns are recaptured with conversion losses counted. "
        "Scheduling raises utilization only toward physical path limits."
    ))

    story.append(P("8D.3C SSC (Syldrun Security CUDA) Redundant Multi-Key Upstream/Downstream Streams, Multiple Door Copy Keys, and Hardware-Enforced Path-Cut and Energy-Absorption Lock", S_H2))
    story.append(P(
        "In a further non-secret embodiment, SSC (Syldrun Security CUDA) maintains redundant upstream and downstream streams, each protected by its own "
        "key, together with multiple door copy keys, so that the owner can always get in and out when one or more channels or keys are jammed or "
        "compromised. The streams and door keys are spread across the copper-hybrid, optical prism-crystal, and wireless electromagnetic channel domains "
        "of Section 8D.3B. The door copy keys and stream controllers can also command the physical hardware path-cut switches and the four-mode "
        "neutralization hardware of Section 8C.8, so SSC can reflect, divert, absorb, or counter-phase neutralize a contaminated AI, bot, or hacker signal "
        "and cut the hardware path itself, locking the contaminated workload in an isolated hardware island on the owner's own perimeter. Destruction of "
        "the hostile signal is performed by energy absorption or by path cut. All actions remain on owner-perimeter hardware. First-order modeled owner "
        "ingress/egress availability with domain-diverse keys, worst / middle / best: K=1 key 89.82% / 96.95% / 98.99%; K=2 98.90% / 99.89% / 99.985%; "
        "K=3 99.83% / 99.98% / 99.997%; K=4 99.92% / 99.98% / 99.997%. Availability is limited by common-cause failures such as shared power loss or "
        "compromise of a shared key store, so it does not reach 100%. SSC works with or without the previously filed Syldrun safety and security subject matter."
    ))

    story.append(P("8D.3D SSC Continuous-Operation Ephemeral Temp-Cloud Ingress with Compromised-Key Action Undo and Live-Core Separation", S_H2))
    story.append(P(
        "In a further non-secret embodiment, SSC (Syldrun Security CUDA) keeps operating in temp-cloud mode. Every inbound signal, including one carrying "
        "a valid or stolen valid key, passes only through disposable temporary sandbox instances and never enters the actual live Syldrun core, while the "
        "live core handles the legitimate actions. SSC stages the actions produced in the Temps, commits only verified legitimate actions, and, when a "
        "stolen good key produces an action that fails behavioral, quorum, or policy verification, atomically undoes or rolls back that action, discards "
        "the Temp, and revokes the compromised key. The security part keeps going throughout, with the live core separated from inbound signals and "
        "continuing operation without downtime. SSC may combine this with the redundant multi-key streams, door copy keys, and hardware path-cut lock of "
        "Section 8D.3C. First-order modeled results are those stated in Section 8C.8A, and the same residual gaps remain, so containment does not reach 100%."
    ))

    story.append(P("8D.3E SSC Four-Modality Physical Telemetry Archive-Baseline Guard (Heat, Energy-Frequency, EM Waves, and Multi-Color WDM Laser/Optical) Integrated with Temp-Cloud Undo and Hardware Path-Cut (FIGS. 17-18)", S_H2))
    story.append(P(
        "In a further non-secret embodiment, SSC (Syldrun Security CUDA) integrates all four physical telemetry modalities of Section 8C.8B -- "
        "(1) heat and thermal integration, (2) power-rail energy-frequency switching harmonic spectra, (3) near-field and RF electromagnetic wave "
        "emission signatures, and (4) multi-color multi-wavelength WDM laser and optical tap power and color-bin parity -- continuously cross-checked "
        "against known-device archives, signed kernel libraries, and temperature-normalized baseline logs. Even when inbound or internal packets carry "
        "syntactically valid headers or a stolen valid key, wrong-sized bit transfers, spoofed devices, hidden implants, or optical color-lane taps "
        "diverge from the signed archive profile. Upon corroborated multi-modal divergence or a fast-path optical-tap trigger, SSC quarantines the "
        "affected flow inside disposable temp-cloud instances (Section 8D.3D), executes atomic undo and key revocation, engages hardware path-cut "
        "and energy-absorption neutralization (Section 8D.3C), or fails over critical workloads across N mutually severed Multi-CUDA planes (1710) "
        "without live-core downtime. First-order modeled containment follows Section 8C.8B (99.904% / 99.978% / 99.996% overall; 99.932% / 99.985% / "
        "99.998% write/corruption), with the same honest residual limits (ultra-low-duty stealth implants below sensor noise floors, authorized "
        "profile-matching insider readouts, and calibration-library poisoning), so containment does not reach 100%."
    ))


    story.append(P("8D.3F SSC Sealed-Container Library Backup Takeover, Rotatable Live/Temp Signal Color Control, Cloud-Temp Active Profile Isolation, Power-Jump Shielded Multi-CUDA Hopping with Decoy-Lure Redirection, and Verified SSC Reference Code (FIGS. 17-18)", S_H2))
    story.append(P(
        "In a further non-secret embodiment of Standalone Part VII, SSC (Syldrun Security CUDA) incorporates all four resilient control mechanisms "
        "of Section 8C.8D across its mutually severed N-plane Multi-CUDA fabric (1710) and HoldGate isolation architecture (1708, 1800): "
        "(1) golden calibration, kernel, and device-signature library backups stay sealed in closed containers that open solely to recalibrate "
        "drifted profiles or to assume the temporary live role of a downed SSC unit until restoration; "
        "(2) active rotatable signal color control assigns distinct ephemeral live-core versus temp-cloud WDM color tags so spoofed, replayed, "
        "or cross-domain packets fail color-identity gating before touching live state; "
        "(3) every active runtime profile executes strictly inside ephemeral Cloud-Temp sandboxes while the sealed core remains untouched until "
        "staged verification completes (executing atomic undo, compromised-key revocation, and sealed-container recalibration upon post-compromise "
        "detection); and "
        "(4) arbitrary-base power-jump / repeated-squaring schedules (b^k / b^(+/-2^m) mod N) drive timed non-linear execution hopping across "
        "independent shielded Multi-CUDA planes (1710), rotatable color-slot pairs, and backup container selection while routing hostile or "
        "mismatched signals onto an isolated decoy-lure plane. First-order modeled containment follows Section 8C.8D (99.9283% / 99.9856% / "
        "99.9981% overall; 99.9507% / 99.9906% / 99.9987% write/corruption, worst / middle / best), with the same honest physical and insider "
        "residual gaps keeping containment strictly below 100.000%."
    ))
    story.append(P("Listing 2: Verified Non-Secret SSC Control-Flow Reference Implementation (Python 3, Standalone Part VII)", S_H2))
    ssc_listing = """class SSCReferenceGuard:
    def __init__(self, n_planes=8, n_colors=16, base=5, jpow=2):
        self.n_planes, self.n_colors, self.base, self.jpow = n_planes, n_colors, base, jpow
        self.step, self.active_plane, self.decoy_plane = 0, 0, n_planes - 1
        self.core_ledger, self.cloud_temps, self.revoked = [], {}, set
        ref = {"heat_c": 58.0, "efreq_ghz": 1.90, "em_dbm": -45.0, "wdm_dbm": -5.5}
        self.sealed_backups = [SealedContainerBackup(i, ref) for i in range(4)]

    def color_pair(self):
        live_c = power_jump_index(self.step, self.base, self.jpow, self.n_colors, 2)
        temp_c = (live_c + power_jump_index(self.step, 3, self.jpow, self.n_colors - 1, 1) + 1) % self.n_colors
        return live_c, (temp_c if temp_c != live_c else (live_c + 1) % self.n_colors)

    def timed_hop(self):
        self.step += 1
        self.active_plane = power_jump_index(self.step, self.base, self.jpow, self.n_planes, 0)
        decoy = (self.active_plane + 1 + power_jump_index(self.step, 3, 1, self.n_planes - 1, 0)) % self.n_planes
        self.decoy_plane = decoy if decoy != self.active_plane else (self.active_plane + 1) % self.n_planes
        return self.active_plane, self.decoy_plane

    def process_inbound(self, sid, cred_id, sig_color, telem_ok, payload, post_compromise=False):
        live_c, temp_c = self.color_pair
        if cred_id in self.revoked or sig_color != temp_c or not telem_ok:
            p, d = self.timed_hop
            return {"status": "REDIRECTED_TO_DECOY_LURE", "decoy_plane": d, "active_plane": p, "core_touched": False}
        self.cloud_temps[sid] = {"cred": cred_id, "payload": payload, "live_c": live_c, "plane": self.active_plane}
        if post_compromise:
            self.revoked.add(cred_id); self.cloud_temps.pop(sid, None)
            b = self.sealed_backups[power_jump_index(self.step, self.base, self.jpow, len(self.sealed_backups), 1)]
            b.open_recalibrate; b.reseal; self.timed_hop
            return {"status": "ATOMIC_UNDO_AND_RECALIBRATED", "core_touched": False}
        self.core_ledger.append(f"{live_c}:{payload}"); self.cloud_temps.pop(sid, None)
        p, d = self.timed_hop
        return {"status": "PROMOTED_TO_CORE", "live_color": live_c, "next_plane": p, "decoy_plane": d, "core_touched": True}"""
    story.append(Preformatted(ssc_listing, S_CODE))

    story.append(P("8D.4 Multi-Option Tier C, Tier M, and Tier P Configurations for Standalone Part VII (Table 13D)", S_H2))
    t13_rows = [
        ["Build Tier & Option", "Syldrun Multi-CUDA Fallback (1710)", "Control-Layer & Cross-Stack Scope (1702, 1718)", "Non-Secret Safety, Deception & Formal Policy (1800)", "Target Deployment Profile"],
        ["Tier C - Option C1 (Commercial Baseline)", "Native CUDA (1704) + Hybrid Translator (1706) + N=2 Cut-Off Planes", "Basic thermal/fault scheduler + HoldGate sync on 2D/3D lanes", "Entry/exit markers (1802) + static decoy doors (1806) + zero-leakage scrub (1814)", "Commercial workstations, workstation GPUs & edge inference nodes"],
        ["Tier C - Option C2 (Commercial Sweet Spot)", "N=3 Independent Cut-Off Planes (99.845% modeled survival, 4-cycle cutover)", "Full thermal + zero-cycle morphing exits (1200) + sub-level rounding underlanes", "Option C1 + upstream-heavy trace (1804) + Collatz gate (1808) + D/P quarantine (1816)", "Enterprise AI clusters, multi-tenant data-center accelerators"],
        ["Tier C - Option C3 (Commercial High-Density)", "N=3 Cut-Off Planes + dual native/hybrid dynamic load balancing", "Option C2 + 3D conical scaled X-hub (1000) + 4H-SiC/Si Gem-Silicon core", "Option C2 + Hilbert's Hotel O(1) slot remapping (1810) + fail-closed checks", "High-density cloud racks & hyperscale training/inference pods"],
        ["Tier M - Option M1 (Industrial/Mid-Tier Hardened)", "N=3 Independent Cut-Off Planes w/ hardware HoldGate cut-off bar (1708)", "Full 3D conical X-hub + hollow-hex ceramic frame (1300) + thermal governor", "Full 7-layer stack (1802-1816) + Lean-verified core invariants (1812)", "Industrial robotics, autonomous fleets, critical infrastructure"],
        ["Tier M - Option M2 (High-Assurance Sweet Spot)", "N=4 Independent Cut-Off Planes (99.921% modeled survival, 104x risk drop)", "Option M1 + synthetic diamond-core Gem-Silicon spreader (1602, -45.2% dT)", "Full 7-layer stack + rotating/fading decoys + owner-authorized control link", "High-assurance enterprise, aerospace/orbital & hardened edge"],
        ["Tier M - Option M3 (Adaptive Field-Flex)", "N=4 Independent Cut-Off Planes w/ rapid 4-cycle attestation mux (1716)", "Option M2 + adaptive-stiffness vitrimer/LMPA chiplet package (1612)", "Full 7-layer stack + flex-state rigid-lock policy invariants (1812)", "Conformal, mobile, ruggedized & field-reconfigurable compute"],
        ["Tier P - Option P1 (Private Top-End Multi-Plane)", "N=5 Independent Cut-Off Planes (99.946% modeled survival, 5-cycle mux)", "Full Parts I-VI stack + 8-door HoldGate rapid-fire bay (1314) + underlanes", "Full 7-layer stack + extended Lean-verified state-transition proofs (1812)", "Top-end sovereign / private research & flagship compute pods"],
        ["Tier P - Option P2 (Ultra-Coverage N=6+ Fabric)", "N=6+ Mutually Severed Cut-Off Planes (99.961% modeled survival)", "Full Parts I-VI + diamond/SiC/optical-crystal hybrid + 2-level X-hub", "Full 7-layer stack + multi-epoch Hilbert MTD + strict one-way containment", "Ultra-high-availability mission-critical AI safety infrastructure"],
        ["Tier P - Option P3 (Full-Envelope Adaptive Sovereign)", "Scalable N=6+ Independent Cut-Off Planes + custom native/hybrid bridges", "Full Parts I-VI + Gem-Silicon + adaptive Ga-In/LMPA variable-stiffness ribs", "Complete formally verified fail-closed Syldrun safety & quarantine envelope", "Maximum-coverage private flagship deployment (non-secret spec)"],
    ]
    story.append(make_table(t13_rows, [1.15*inch, 1.35*inch, 1.40*inch, 1.45*inch, 1.15*inch]))
    story.append(Spacer(1, 8))

    # 8E. Standalone Part VIII (strictly civilian)
    story.append(PageBreak)
    for _kind, _val in PART8_BODY:
        if _kind == "H1":
            story.append(P(_val, S_H1))
        elif _kind == "H2":
            story.append(P(_val, S_H2))
        elif _kind == "B":
            story.append(B(_val))
        elif _kind == "TABLE":
            story.append(make_table(_val, [0.85*inch, 2.75*inch, 2.9*inch]))
        else:
            story.append(P(_val, S_BODY))

    # 8F. Consolidated parts lists, assembly sequences, BOMs, and tier matrices (BOM audit)
    for _kind, _val in APPX:
        if _kind == "H1":
            story.append(P(_val, S_H1))
        elif _kind == "H2":
            story.append(P(_val, S_H2))
        elif _kind == "B":
            story.append(B(_val))
        elif _kind == "TABLE":
            story.append(make_table(_val, [0.8*inch, 2.9*inch, 2.8*inch]))
        else:
            story.append(P(_val, S_BODY))

    # 9. Claims (91 Claims - Parts I-VI plus Standalone Part VII)
    story.append(P("9. CLAIMS", S_H1))
    story.append(P("What is claimed is:", S_BODY))

    claims = [
        "1. A low-bit tensor arithmetic engine (100) comprising: a dynamic block scale-down gate (104) configured to extract per-block scaling factors (202) and compress input tile values (200) into a normalized low-bit numerical range; a plurality of parallel fused multiply-add (MAC) streaming lanes (106) configured to accumulate dot products in low-bit accumulator registers (108); an independent per-lane digital residual-carry bucket (110) assigned to each lane to accumulate dropped quantization remainders (206) and release a signed quantum via feedback path (112) when a stored remainder magnitude reaches a configurable threshold T (208); and a HoldGate flush and boost unit (116) configured to flush held digital remainders from each bucket and multiply outputs by the extracted scaling factors (214) to restore full dynamic range.",
        "2. The tensor arithmetic engine of claim 1, wherein the configurable threshold is T = 1 quantization step and the HoldGate flush unit executes an exact digital flush summing accumulator and bucket registers (212) to achieve zero accumulator drift relative to an exact product of quantized inputs.",
        "3. The tensor arithmetic engine of claim 1, further comprising an early-exit HoldGate branch (114) coupled to a depth trigger (210) configured to dynamically flush residual-carry buckets and apply block scale boosting upon early termination of a streaming chain at an intermediate depth.",
        "4. The tensor arithmetic engine of claim 1, wherein the HoldGate flush unit is selectable between an exact residual flush mode and a strictly low-bit grid-flush mode rounding held remainders onto a low-bit slot boundary.",
        "5. The tensor arithmetic engine of claim 1, further comprising a reciprocal-multiply and signed-add gate (118) outside the fast streaming lanes so that fast lanes execute fused multiply and add operations without in-lane iterative division.",
        "6. The tensor arithmetic engine of claim 1, further comprising a compatibility-bridging GPU software front-door interface (102) configured to dispatch existing GPU workloads across heterogeneous hardware lanes without day-one application rewrites.",
        "7. The tensor arithmetic engine of claim 1, further comprising a selectable secondary residual-collection mode (216) chosen from a pooled cross-lane largest-remainder bucket, a rotating multi-scale ring-buffer collector tray, or a mixed-precision 1-to-64x-to-1 pyramid cluster.",
        "8. A method of executing low-bit matrix multiplication comprising: extracting per-block max-abs scaling factors (202); streaming scaled fused MAC operations through parallel low-bit lanes (204); storing each lane's dropped quantization remainder in an independent per-lane digital carry bucket (110); releasing a signed quantum back into that lane's accumulator whenever the bucket reaches threshold T=1 (208); and executing a HoldGate residual flush (212) and dynamic scale boost (214) at an early-exit or terminal gate.",
        "9. A three-dimensional compute cube architecture (300) implementing the tensor engine of claim 1, wherein parallel streaming lanes are mapped along an X-axis (302), sequential fused math tolls are mapped along a Y-axis (304), and precision or wavelength layers are mapped along a Z-axis (306) to reduce mean Manhattan hop distance by at least 24% and up to 59% compared to a flat two-dimensional grid of equivalent node count.",
        "10. The three-dimensional compute cube of claim 9, further comprising distributed inter-layer cooling channels (308) routed across Z-layers and a deterministic hardware-routed identity and color-binning switching fabric (314).",
        "11. A hybrid photonic-electronic tensor engine comprising an optical-crystal core array (310) utilizing prism reflective coatings for linear matrix-vector routing coupled across an optical-electrical-optical edge to a bonded-silicon-edge HoldGate and per-lane T=1 carry register strip (312).",
        "12. A curved ceramic-composite sandwich panel (400) comprising: an outer skin of hexagonal ceramic tiles (402) having a radius of approximately 10 mm and flat-to-flat width of approximately 20 mm (502) separated by compliant elastomeric or resin seams (404, 504) and factory pre-mounted onto a flexible braided carrier sheet (406); a varying inner core comprising roll-packed braided basalt or high-silica tubes (408) infused with resin and closed-cell structural foam (410); a galvanic-isolation barrier layer (412); and a thin ductile backing sheet (414) configured to arrest behind-tile point-hit cracking and spread impact loads (510).",
        "13. The sandwich panel of claim 12, wherein the thin ductile backing sheet (414) is selected from 1.0 to 1.5 mm mild steel sealed from moisture by the outer skin, 1.5 to 2.0 mm 5083 or 5052 marine aluminum isolated by the galvanic barrier layer, or 4.0 mm E-glass/vinyl-ester laminate.",
        "14. The sandwich panel of claim 12, wherein the panel exhibits a net slab density below 1025 kg/m3 for positive seawater buoyancy and a mass reduction of 36% to 62% relative to 6 mm mild steel plate.",
        "15. The sandwich panel of claim 12, wherein articulation of the compliant elastomeric seams (508) permits convex bending to a minimum radius R_min of 1.29 m to 1.83 m without fracturing individual ceramic hex tiles (506).",
        "16. The sandwich panel of claim 12, further comprising an integrated diagnostic or deterministic identity sensor tie-in module (416) mounted to the backing layer.",
        "17. A civilian structural enclosure or marine hull (512) formed from the curved sandwich panel of claim 12, configured as a curved boat or ship hull, an electric-vehicle battery containment pan, or a fire- and impact-resistant housing for modular compute racks.",
        "18. A method of manufacturing the curved sandwich panel of claim 12 comprising pre-mounting 10 mm-radius hexagonal ceramic tiles onto a flexible braided carrier sheet with compliant seams, roll-packing braided basalt/silica tubes with closed-cell foam and resin into a varying core, interposing a galvanic-isolation barrier, and bonding a thin mild-steel, marine-aluminum, or fiber-composite ductile backing sheet.",
        "19. A power-gated congestion-triggered compute and data highway (600) comprising: a plurality of always-active primary straight lanes (602) sized for nominal traffic; one or more segmented outward-widening overflow shoulder lanes (610) flanking the primary lanes; an input queue and congestion monitor (604); a hysteresis watermark controller (606) coupled to a power-gating supply switch (608) configured to keep the overflow shoulder lanes power-gated OFF under nominal load, wake the overflow shoulder lanes when queue depth reaches a high watermark, and return the overflow shoulder lanes to power-gated OFF when queue depth drains to a low watermark; and a congestion diverter gate (612) routing burst traffic onto active shoulder lanes and re-merging outputs at a combined drain stage (614).",
        "20. The compute and data highway of claim 19, wherein the congestion monitor (604) is coupled directly to the HoldGate tensor engine of claim 1 so that burst tensor operations drain through active overflow shoulder lanes into the HoldGate exact flush unit (116) with zero dropped operations.",
        "21. The compute and data highway of claim 19, wherein hysteresis power gating of the outward-widening shoulder lanes reduces average static power by 11% to 27% relative to an always-on wide lane array of identical peak throughput.",
        "22. The compute and data highway of claim 19, wherein the overflow shoulder lanes are segmented into multiple independently power-gated widening stages triggered by stepped congestion watermarks.",
        "23. An integrated civilian compute node combining the HoldGate per-lane carry tensor engine and 3D compute cube of claim 9, the power-gated congestion-triggered overflow lanes of claim 19, and a fire- and impact-resistant structural enclosure constructed from the ceramic-hex tube-foam sandwich panel of claim 12.",
        "24. A tiered commercial, industrial, or top-end deployment kit comprising selectable Tier C, Tier M, or Tier P configurations of the tensor engine of claim 1, the curved ceramic-hex sandwich panel of claim 12, and the power-gated overflow lane highway of claim 19.",
        "25. A standalone heterogeneous compute lane architecture (700) comprising: a repeating physical sandwiched lane triad having a fast narrow lane (712), a dedicated sub-1 fractional lane (714) operating on values strictly below unit magnitude via shift, addition, and multiplication without in-lane hardware division, and a wide-bit lane (716) of at least 512 bits, wherein each sub-1 fractional lane (714) is physically positioned immediately adjacent to both one fast narrow lane (712) and one wide-bit lane (716) to bound lateral operand escalation to a single hop; a Y-split lane filter and router (708) directing incoming mixed-scale operands (702) into the triad; and at least one HoldGate residual register (710, 718) configured to conserve fractional rounding leftovers across split and merge boundaries.",
        "26. The heterogeneous compute lane architecture of claim 25, wherein physical interconnect routing enforces inverse path-length balancing in which wide-bit lanes (716) of 512 bits or greater traverse shorter physical routing paths than sub-1 fractional lanes (714) and fast narrow lanes (712) traverse longer physical routing paths to equalize cross-lane arrival skew and reduce wide-bus switching energy.",
        "27. The heterogeneous compute lane architecture of claim 25, further comprising an in-road inline magnitude and leading-zero sensor (704) embedded directly along lane wiring and coupled to a whole-lane dynamic mode-switch fabric (706) configured to switch an entire lane's active width or numerical mode on the fly without halting packets at a separate tollbooth checkpoint.",
        "28. The heterogeneous compute lane architecture of claim 25, wherein the at least one HoldGate residual register comprises a split-side HoldGate (710) coupled to the Y-split router (708) and a doubled merge-side HoldGate reconciler (718) configured to flush held remainders to achieve zero accumulated sum drift.",
        "29. A standalone Collatz-guided arithmetic scale-folding and exact recovery pipeline (800) comprising: a chunk splitter (804) configured to partition a wide-bit integer or left-shift-boosted sub-1 fractional word (802) into a k-bit least-significant chunk r and upper quotient q, where k is 8 or 16 bits; a chunked prefix lookup table SRAM (806) indexed by chunk r and storing precomputed k-step compressed Collatz affine parameters; a shift-add and multiply-only affine fold engine (808) executing k compressed Collatz steps per lookup without hardware division; a compact 1-bit-per-step parity trace buffer (810) and HoldGate residual side-channel (812) recording fold branch parity and fractional remainders; and an exact bidirectional unfold reconstructor (814) replaying the parity trace in reverse to reconstruct the original word with zero bit error.",
        "30. The scale-folding pipeline of claim 29, wherein the chunked prefix lookup table SRAM (806) comprises a 256-entry 8-bit table or a 65,536-entry 16-bit table chained sequentially across words of 512 bits, 1024 bits, or greater.",
        "31. The scale-folding pipeline of claim 29, wherein sub-1 fractional operands are boosted into integer form strictly via binary left-shifts prior to folding and restored via right-shifts after unfolding without invoking a hardware divider.",
        "32. A method of processing mixed-scale tensor and wide-bit operands comprising: sensing operand magnitude or leading zeros inline along a lane wire via an in-road sensor (704); dynamically switching whole-lane mode (706) without tollbooth stalls; steering operands via a Y-split router (708) into a sandwiched triad comprising a long-path fast narrow lane (712), a division-free sub-1 fractional lane (714), and a short-path 512-bit or wider lane (716); optionally scale-folding wide words through a chunked 8-bit or 16-bit Collatz prefix lookup table (806) while logging a 1-bit-per-step parity trace (810); and reconciling outputs through a doubled merge-side HoldGate (718) and exact inverse reconstructor (814).",
        "33. The heterogeneous compute lane architecture of claim 25 integrated with at least one of the low-bit tensor arithmetic engine of claim 1, the 3D compute cube of claim 9, the curved ceramic-hex sandwich enclosure of claim 17, the power-gated congestion-triggered overflow lane highway of claim 19, or a compatibility-bridging GPU software platform.",
        "34. A tiered civilian deployment kit (816) comprising selectable Tier C commercial, Tier M industrial, or Tier P top-end configurations of the standalone sandwiched heterogeneous lane architecture of claim 25 and the Collatz-guided chunked scale-folding pipeline of claim 29.",
        "35. The heterogeneous compute lane architecture of claim 25, further comprising an every-lane interleaved layout (902) in which a sub-1 rounding lane with a Y-split (904) is positioned between every pair of adjacent primary lanes, so that each primary lane is adjacent to a sub-1 rounding lane.",
        "36. The heterogeneous compute lane architecture of claim 35, wherein the layout is selectable between the sandwiched triad having one sub-1 fractional lane per fast and wide lane pair and the every-lane interleaved layout having one sub-1 rounding lane per primary lane.",
        "37. The heterogeneous compute lane architecture of claim 35, wherein each Y-split (904) routes sub-1 operands and rounding leftovers from an adjacent primary lane to a neighboring sub-1 rounding lane, and a HoldGate releases held leftovers exactly at a merge.",
        "38. The scale-folding pipeline of claim 29, further comprising a cluster packer (910) grouping folded words with their parity traces and a bank array (912) having a prime number of banks, such as 17, 31, or 61 banks, addressed by modulo mapping to reduce bank conflicts for strided cluster packing, followed by a HoldGate exact release stage (914).",
        "39. The scale-folding pipeline of claim 38, further comprising an optional multiple-of-4 alignment stage (916) that pads a value by a left shift or by rounding up to a multiple of 4 and stores the pad so that the original value is restored exactly.",
        "40. The scale-folding pipeline of claim 29, further comprising a chunk window scheduler (918) selectable between fixed 8-bit or 16-bit chunks and Fibonacci-sized chunk windows.",
        # Standalone Part V Claims (Claims 41-56)
        "41. A three-dimensional (3D) compute interconnect architecture (1000) comprising: a logical front-door interface (1002) feeding an outward-and-forward 3D conical spread-entry fan-out (1004); a scaled 2-level 3D intersecting-X omnidirectional hub hierarchy having a Level-1 intersecting-X hub (1006) uniting a flat 45-degree X routing plane with at least one orthogonal upright intersecting X-plane (1010) to feed a plurality of Level-2 local balanced 45-degree X-hub clusters (1008) across a diagonal-capable routing layer (1018); endpoint-column vertical via landings (1012) disposed at destination endpoint columns rather than concentrated at a central hub keepout; and a serpentine W-overlay delay matcher (1014, 1016) configured to equalize signal arrival skew across the 3D conical spread-entry and intersecting-X hubs.",
        "42. The 3D compute interconnect architecture of claim 41, wherein the Level-1 intersecting-X hub (1006) comprises two orthogonal intersecting X-planes providing 8 diagonal exit directions or three orthogonal intersecting X-planes providing 12 diagonal exit directions, and scales center fan-out from 128 flat spokes down to 8 top spokes.",
        "43. The 3D compute interconnect architecture of claim 41, wherein the serpentine W-overlay delay matcher is selectable between a Global W-Overlay (1014) maintaining substantially 0.0 ps global arrival skew across all endpoints and a 2-Zone W-Overlay (1016) producing two staggered zero-in-zone-skew synchronization waves.",
        "44. The 3D compute interconnect architecture of claim 41, further comprising a modular geometric routing library (1100) selectable per branch inside the 3D conical spread-entry, the library comprising: X and mini-H zero-skew local hub cells (1102), V-slice forward conical direct branches (1104), K-tap straight fast trunks with angled side taps (1106) feeding sub-1 fractional and wide 512-bit+ lanes, Y-split 120-degree hex branches (1108), and F/E multi-tap parallel lane combs (1110) paired with optional W-meander or HoldGate arrival alignment.",
        "45. The 3D compute interconnect architecture of claim 44, further comprising a direct normal-traffic fast path (1118), a fault, thermal-hotspot, or stall detector and sleep-gate controller (1116), and at least one power-gated bypass loop selected from a dual-path fault-bypass D-loop ring (1112) and a stem-plus-HoldGate-retry P-loop (1114), wherein the bypass loop remains power-gated off during healthy normal traffic and is selectively awakened solely upon detection of a lane fault, stall, or thermal hotspot.",
        "46. A morphing universal hub exit apparatus (1200) for a multi-lane compute interconnect, comprising: a fine-grained bank of narrow programmable micro-slices (1206) disposed at a branch or hub exit; a local pass-gate ganging switch fabric (1208) configured to selectively gang subsets of the narrow micro-slices into variable physical lane widths; an upstream packet header or HoldGate width-tag extractor (1202) configured to read an incoming transfer width tag at least one clock cycle ahead of payload arrival; and a zero-cycle lookahead pre-switch controller (1204) configured to pre-configure the pass-gate ganging switch fabric prior to payload arrival so that width transitions occur with zero regroup stall cycles.",
        "47. The morphing universal hub exit apparatus of claim 46, wherein the pre-switch controller (1204) dynamically morphs the exit among: a sub-1 fractional active mode (1210) powering a single narrow micro-slice while power-gating remaining slices off; a standard 1x/2x active mode (1212) ganging an intermediate subset of micro-slices; and a wide 512-bit+ burst active mode (1214) ganging the full micro-slice bank into a universal wide exit feeding a downstream adaptive lane interface (1216).",
        "48. The morphing universal hub exit apparatus of claim 46, integrated at exits of the 3D conical intersecting-X hub architecture (1000) of claim 41.",
        "49. A three-dimensional (3D) stacked compute module (1300) comprising: a plurality of 3D stacked lane clusters arranged in a hollow-hex cluster geometry (1302) surrounding a central hollow thermal or optical core cavity (1304), or an optional solid hex or cube geometry, with explicit door-to-door inter-cluster pairings (1306); stacked logic dies (1308) implemented as pure silicon TSV-stacked dies or an optical-crystal core with bonded silicon edge logic; a thin ceramic side/edge thermal and structural interposer frame (1310) encircling the stacked logic dies and providing a lateral heat-spreading and CTE-matching edge contact interface (1312); and an 8-door HoldGate rapid-fire exit bay (1314) fenced by a synchronized HoldGate exit fence (1316) feeding a burst output bus (1318).",
        "50. The 3D stacked compute module of claim 49, wherein the thin ceramic side/edge thermal and structural interposer frame (1310) is fabricated from aluminum nitride (AlN), silicon carbide (SiC), silicon nitride (Si3N4), or a ceramic-silicon composite.",
        "51. The 3D stacked compute module of claim 49, wherein the synchronized HoldGate exit fence (1316) selectively operates the 8-door exit bay (1314) as 8 parallel rapid-fire burst exit doors or aggregates the doors into a single unified wide exit door.",
        "52. A method of zero-skew, low-energy signal distribution and adaptive exit switching in a 3D compute stack, comprising: receiving a workload through a logical software front door (1002); fanning signals outward and forward through a 3D conical spread-entry (1004) into a scaled 2-level 3D intersecting-X omnidirectional hub (1006, 1008) having orthogonal intersecting X-planes (1010) routed over a diagonal-capable metal layer (1018); routing vertical interconnects to endpoint-column via landings (1012) rather than a central hub keepout; matching arrival timing via a selectable Global W-Overlay (1014) or 2-Zone W-Overlay (1016); reading an upstream packet header or HoldGate width tag one cycle ahead (1202) to pre-switch ganged narrow micro-slices (1206, 1208) with zero regroup stall cycles; and releasing synchronized burst outputs through an 8-door HoldGate rapid-fire exit bay (1314, 1316).",
        "53. The method of claim 52, further comprising maintaining power-gated D-loop (1112) and P-loop (1114) fault-bypass structures off during healthy normal traffic along direct path (1118) and waking a D-loop or P-loop via controller (1116) upon detecting a lane fault, stall, or thermal hotspot.",
        "54. The 3D compute interconnect architecture of claim 41, integrated with the low-bit streaming tensor arithmetic engine (100) of claim 1, the 3D compute cube (300) of claim 5, and the power-gated congestion-triggered overflow shoulder lanes (600) of claim 17.",
        "55. The 3D compute interconnect architecture of claim 41, integrated with the sandwiched heterogeneous lane system (700) of claim 25, the in-road inline mode-switching sensor (704) of claim 25, the Collatz chunked prefix lookup table scale-folding pipeline (800) of claim 29, and the every-lane interleaved sub-1 rounding lanes (902) of claim 37.",
        "56. A multi-tier civilian compute system combining the 3D stacked compute module (1300) of claim 49 with the curved ceramic-hex tube-foam structural enclosure panel (400) of claim 9 and a compatibility-bridging GPU software platform, configurable across Tier C commercial, Tier M middle/industrial, and Tier P private/top-end build options.",
        "57. A hardware-assisted compute security architecture (1400) comprising: high-salience entry and exit integrity markers (1402) stamped on inbound and outbound transaction boundaries; an upstream-heavy trace engine (1404) configured to apply denser audit sampling on hops closer to a suspected source and lighter sampling downstream; one or more decoy doors, canary lanes, or tarpits (1406) having zero legitimate traffic while legitimate paths are registered on a deterministic allow-list; and a power-gated HoldGate quarantine loop (1416) configured to divert and contain transactions triggering a decoy door or marker mismatch without stalling verified compute fabric (1414).",
        "58. The security architecture of claim 57, further comprising a remainder-switched generalized Collatz state-transition gate (1408) configured to execute remainder-dependent multiplier and offset transitions for hardware or firmware challenge-response authentication, control-flow verification, and tamper state-trapping.",
        "59. The security architecture of claim 57, further comprising an O(1) moving-target slot and lane remapper (1410) configured to rotate logical-to-physical memory slots or lane identifiers per epoch via a keyed indirection table while enforcing finite anti-exhaustion caps, integer wraparound guards, and a reserved isolated quarantine intake slot.",
        "60. The security architecture of claim 57, further comprising a zero-cycle lookahead morphing-exit permission and width enforcer (1412) configured to read a one-cycle-ahead packet header or HoldGate security tag and simultaneously enforce allow-list permissions, domain isolation, and micro-slice exit ganging before payload arrival.",
        "61. The security architecture of claim 57, further comprising an unneeded-bit bounce-back, diversion, and zero-leakage register scrubber (1418) configured to return or divert leftover non-sensitive bits to a reuse or prefetch buffer while deterministically zeroing quarantined or cross-domain registers upon anomaly exit or domain cutover.",
        "62. The security architecture of claim 57, wherein the decoy doors, canary lanes, or tarpits (1406) periodically rotate and fade across epochs while maintaining verified legitimate traffic on the allow-list, and wherein the HoldGate quarantine loop (1416) reuses power-gated D-loop (1112) or P-loop (1114) bypass structures.",
        "63. A dual-path accelerator execution and fallback system (1500) comprising: a direct native CUDA kernel execution path (1502); a CUDA-to-TPU/GPU/XPU hybrid translator execution path (1504); a unified runtime dispatch and security integrity bridge (1506) mapping kernels from both paths onto a multi-lane HoldGate tensor compute stack (1518); a hardware HoldGate cut-off isolation bar (1508); and a scalable N-plane independent cut-off runtime fallback domain array (1510) comprising N >= 2 mutually independent fallback planes (1512, 1514, 1516) physically and logically severed from both a host vendor CUDA runtime and a primary translated runtime.",
        "64. The dual-path execution and fallback system of claim 63, wherein each fallback plane (1512, 1514, 1516) is maintained in independent power-gated standby with zero shared mutable state with sibling fallback planes, and wherein the HoldGate cut-off isolation bar (1508) executes failover to an uncompromised fallback plane in O(log N) cycles upon host runtime or primary translator fault, stall, or intrusion detection.",
        "65. The dual-path execution and fallback system of claim 63, wherein N is selected from N = 3 or N = 4 independent cut-off fallback planes for balanced area and survival coverage, or scaled to N >= 5 independent planes for ultra-high-assurance coverage.",
        "66. A Gem-Silicon hybrid compute substrate stack (1602) comprising: one or more thinned active CMOS, SiC, or GaN logic chiplets (1604) having a thickness between 20 um and 50 um; a CTE-matched buffer and low-thermal-resistance bonding interface layer (1608); and a passive crystalline gem or optical-crystal heat-spreading substrate or interposer core (1610) selected from synthetic diamond-on-silicon, diamond-core, 4H-SiC, sapphire (Al2O3), or an optical-crystal/quartz core having bonded active silicon chiplets arranged along a logic edge with a side or top cold-plate and ceramic edge frame spreader (1606).",
        "67. The Gem-Silicon hybrid compute substrate stack of claim 66, wherein the passive core (1610) is synthetic diamond or 4H-SiC bonded to thinned active tensor-engine chiplets (1604) implementing the HoldGate per-lane carry engine (100) and 3D conical intersecting-X hub (1000).",
        "68. An adaptive-stiffness flexible-to-rigid compute package (1612) comprising: a plurality of thinned rigid silicon or Gem-Silicon chiplet islands (1614) having a thickness of 20-50 um positioned near a neutral mechanical plane; serpentine or W-overlay flexible interconnects (1616) bridging adjacent chiplet islands; and a switchable-modulus variable-stiffness interposer frame or structural ribs (1618) reversibly switchable between a softened conformable state having an elastic modulus of 2-18 MPa and a hardened vibration-locked state having an elastic modulus of 2.4-9.2 GPa.",
        "69. The adaptive-stiffness compute package of claim 68, wherein the switchable-modulus interposer frame or ribs (1618) comprises one of: a shape-memory polymer (SMP), a self-healing dynamic-covalent vitrimer, a thermoplastic elastomer (TPE) embedded with low-melting-point alloy (LMPA) Bi-In-Sn Field's metal ribs, or a TPE containing Ga-In eutectic microchannel stiffeners.",
        "70. A 3D sub-level rounding underlane interconnect architecture for a heterogeneous compute highway (700, 1000), comprising: a primary routing layer carrying fast 1x/2x lanes (712) and wide 512-bit+ lanes (716) packed laterally without sideways rounding-lane tracks; a dedicated lower-metal or sub-level rounding plane positioned vertically beneath the primary routing layer carrying narrow sub-1 fractional and rounding lanes (714, 902); and compact vertical drop-ducts routing narrow sub-1 rounding payloads downward from primary-layer branch junctions into the sub-level rounding plane and upward to a synchronized HoldGate merge interface (718).",
        "71. The 3D sub-level rounding underlane architecture of claim 70, wherein the compact vertical drop-ducts are fabricated as stepped-via staircases across adjacent CMOS back-end-of-line (BEOL) metal layers, or as tapered micro-vias or plated drop-ducts within a glass, organic, or silicon interposer.",
        "72. A method for operating a secure, fault-tolerant accelerator system (1400, 1500), comprising: stamping inbound and outbound kernels with high-salience entry/exit markers (1402); sampling audit trails with upstream-heavy density (1404); authenticating state transitions with a remainder-switched generalized Collatz gate (1408) and O(1) epoch slot remapping (1410); dispatching verified native CUDA (1502) and translated CUDA (1504) kernels into HoldGate tensor lanes (1518); diverting detected probes or tampers into a power-gated HoldGate quarantine loop (1416) with zero-leakage register scrubbing (1418); and cutting over via hardware HoldGate isolation bar (1508) to an independent cut-off fallback plane (1512, 1514, 1516) upon primary runtime compromise.",
        "73. A multi-tier civilian compute platform integrating the security architecture (1400) of claim 57, the dual-path native/translated CUDA and N-plane cut-off fallback system (1500) of claim 63, the Gem-Silicon hybrid stack (1602) of claim 66 or adaptive-stiffness package (1612) of claim 68, and the sub-level rounding underlanes of claim 70, configurable across multiple options within each of Tier C commercial, Tier M middle/industrial, and Tier P private/top-end build configurations.",
        "74. A Syldrun multi-CUDA scalable fallback and control-layer compute architecture (1700) comprising: a Syldrun control-layer orchestrator (1702); a direct native CUDA dispatch plane (1704) configured to execute native CUDA kernels without mandatory translation overhead; a CUDA-to-TPU/GPU/XPU hybrid translator plane (1706) configured to retarget kernels across heterogeneous accelerators; a hardware HoldGate physical and logical cut-off isolation bar (1708); a scalable N-plane independent cut-off multi-CUDA fallback fabric (1710) comprising at least N >= 2 mutually severed independent cut-off CUDA execution planes (1712, 1714) physically and logically cut off from both a host vendor CUDA runtime and a primary replacement CUDA runtime with zero shared mutable memory; and an O(log N) HoldGate failover multiplexer and attestation switch (1716) coupled to a cross-stack target compute interface (1718).",
        "75. The Syldrun multi-CUDA architecture of claim 74, wherein the scalable N-plane independent cut-off multi-CUDA fallback fabric (1710) is scaled to N = 3 independent cut-off planes for balanced commercial/industrial coverage, N = 4 independent cut-off planes for high-assurance coverage, or N >= 5 independent cut-off planes for ultra-coverage deployments, executing deterministic fail-closed cutover in 3 to 5 clock cycles.",
        "76. The Syldrun multi-CUDA architecture of claim 74, wherein the Syldrun control-layer orchestrator (1702) governs thermal and cooling scheduling, fault and stall quarantine, zero-cycle lookahead power-gated lane morphing, and HoldGate synchronization across the cross-stack target interface (1718) comprising HoldGate per-lane carry tensor lanes (100), sandwiched and sub-level rounding underlanes (700), 3D conical spread-entry and scaled 2-level intersecting-X hubs (1000), and zero-cycle morphing exits (1200).",
        "77. The Syldrun multi-CUDA architecture of claim 74, wherein each independent cut-off CUDA plane (1712, 1714) maintains power-gated standby state and mutual isolation from all sibling fallback planes so that compromise or fault of both the host vendor CUDA stack and the primary translated CUDA stack leaves at least one clean fallback plane operational for Syldrun security enforcement.",
        "78. A Syldrun non-secret hardware and software safety, deception, formal-policy, and quarantine system (1800) protecting a 3D conical, intersecting-X hub, and hollow-hex compute envelope (1818), comprising: high-salience entry and exit integrity trap markers (1802); an upstream-heavy audit trace and trail density sampler (1804); a zero-legitimate-use decoy doors, canary lanes, and tarpit array (1806) operating alongside allow-listed normal compute paths; a remainder-switched generalized Collatz state-transition verifier (1808); a Hilbert's Hotel dynamic O(1) slot-remapping moving-target defense engine (1810); a formally verified fail-closed safety policy enforcer (1812); an unneeded-bit bounce-back, diversion, and zero-leakage register scrubber (1814); and a one-way hardware HoldGate quarantine and power-gated D/P bypass isolation loop (1816).",
        "79. The Syldrun safety system of claim 78, wherein the zero-legitimate-use decoy doors, canary lanes, and tarpit array (1806) rotates and fades decoy endpoints across epochs while keeping allow-listed normal workloads on direct fast paths with substantially zero allow-listed false positives.",
        "80. The Syldrun safety system of claim 78, wherein the high-salience entry and exit integrity trap markers (1802) stamp inbound and outbound kernel and packet boundaries while the upstream-heavy audit trace sampler (1804) concentrates forensic telemetry density at ingress and upstream 3D hub branch points.",
        "81. The Syldrun safety system of claim 78, wherein the remainder-switched generalized Collatz state-transition verifier (1808) authenticates branch transitions in hardware while the Hilbert's Hotel dynamic O(1) slot-remapping engine (1810) permutes active buffer and lane slot assignments per keyed epoch under bounded anti-exhaustion caps.",
        "82. The Syldrun safety system of claim 78, wherein the formally verified fail-closed safety policy enforcer (1812) enforces machine-checked safety invariants verified in a formal proof assistant prior to privileged state transitions or cutovers, includes an owner-authorized hardware-assisted control link for human-side stop and recovery, and strictly prohibits unauthorized self-propagation or modification of third-party hosts.",
        "83. The Syldrun safety system of claim 78, wherein upon detection of a probe, tamper, or invariant violation, the unneeded-bit bounce-back and zero-leakage register scrubber (1814) immediately zeroizes stale register residue and the one-way hardware HoldGate quarantine loop (1816) diverts the flagged stream into isolated containment without stalling healthy compute lanes.",
        "84. The Syldrun safety system of claim 78, integrated with a 3D conical spread-entry and scaled 2-level intersecting-X hub (1000), sub-level rounding underlanes via vertical stepped-via or tapered drop-ducts, and a hollow-hex ceramic-framed compute stack with an 8-door HoldGate rapid-fire exit bay (1300).",
        "85. The Syldrun safety system of claim 78, packaged on a Gem-Silicon hybrid compute substrate (1602) keeping active CMOS/SiC/GaN transistors in thinned 20-50 um active chiplets bonded to a passive synthetic diamond, 4H-SiC, sapphire, or optical-crystal interposer core, or on an adaptive-stiffness harden-or-soften chiplet package (1612) whose flex-state transitions are policy-gated by the formally verified safety enforcer (1812).",
        "86. A method of operating a Syldrun multi-plane hardware-enforced safety and fallback compute system (1700, 1800), comprising: stamping inbound and outbound kernels with high-salience entry/exit integrity trap markers (1802) and sampling upstream-heavy audit traces (1804); presenting rotating zero-legitimate-use decoy doors and canary lanes (1806) alongside allow-listed direct compute lanes; authenticating runtime transitions via a remainder-switched generalized Collatz verifier (1808), Hilbert's Hotel O(1) epoch slot remapping (1810), and formally verified fail-closed safety invariants (1812); dispatching verified workloads across direct native CUDA (1704) or hybrid translated CUDA (1706) planes into a 3D conical X-hub and HoldGate tensor fabric (1718, 1818); and scrubbing stale bits (1814) while diverting anomalous streams into one-way HoldGate quarantine (1816).",
        "87. The method of claim 86, further comprising detecting compromise, deadlock, or fault of either or both of a host vendor CUDA stack and a primary replacement CUDA stack, severing the compromised stack at a hardware HoldGate physical and logical cut-off isolation bar (1708), and cutting over within 3 to 5 clock cycles via an O(log N) HoldGate failover multiplexer (1716) to an independent cut-off fallback CUDA plane (1712, 1714) having zero shared mutable state.",
        "88. A multi-tier Syldrun compute and security platform combining the multi-CUDA scalable N-plane independent cut-off fallback and control-layer architecture (1700) of claim 74, the non-secret safety, deception, formal-policy, and hardware quarantine system (1800) of claim 78, and the Parts I-VI compute, routing, and substrate systems, configurable across multiple concrete build options within each of Tier C commercial (C1-C3), Tier M middle/industrial (M1-M3), and Tier P private/top-end (P1-P3) configurations.",
        "89. The Syldrun safety system of claim 78, wherein the audit trace and trail density sampler (1804) is a bidirectional upstream-and-downstream adaptive trace-density sampler that places adaptive trace and audit markers across both upstream ingress hops and downstream egress, exit-bay, and outbound hops, and adapts sample density independently in each direction so that movement in either direction is logged and bounded.",
        "90. The Syldrun safety system of claim 78, further comprising an owner-perimeter defensive set, spawned under the Syldrun control-layer orchestrator (1702), HoldGate synchronization, and the formally verified fail-closed safety policy enforcer (1812), the set comprising authorized defensive clones, shadow-mirror instances, local sentinel or watcher bots, and synthetic decoy replicas left or spawned as activity moves forward or back through the protected envelope (1818), wherein each member of the set is confined strictly inside the owner's authorized hardware and software boundary and performs no unauthorized external self-propagation and no third-party host modification.",
        "91. The Syldrun safety system of claim 90, wherein the authorized defensive clones include redundant clone instances running in both directions, the shadow-mirror instances include temporary shadow copies that mirror a suspect stream without granting access to production state, the local sentinel or watcher bots may request in-system diversion of a flagged object into the one-way hardware HoldGate quarantine loop (1816), and the synthetic decoy replicas are coordinated with the zero-legitimate-use decoy doors, canary lanes, and tarpit array (1806), and wherein a downstream hop that leaves the owner's authorized boundary is recorded by the bidirectional sampler (1804) at the boundary marker and is not followed by any defensive clone, shadow-mirror instance, sentinel bot, or decoy replica onto a third-party system.",
        "92. A tiny signed negative-exponent multiplicative scaling architecture for tensor and compute lanes (100, 700, 714), comprising: a lane mode in which each transported value is carried as a compact signed mantissa having a magnitude strictly within the open interval (-1, 1), a separate signed scale exponent, and a 1-bit sign, so that a giant magnitude is transported as a compact mantissa paired with a large negative or signed scale exponent, including a 2^-512 scale transport and any configurable smaller scale; a narrow-lane multiplier configured to multiply compact mantissas while an exponent adder adds the corresponding scale exponents and a sign-parity tracker sets the result sign as the exclusive-or of the operand signs, the product of two mantissas of magnitude below 1 remaining below 1 so that the mantissa multiply does not overflow the narrow lane; a scale-exponent counter and renormalizer configured to left-shift a mantissa product that falls below a normalization threshold and to decrement the scale exponent by the same shift, thereby preventing underflow and loss of significant bits, with bits beyond the mantissa width held by a HoldGate residual register (710, 718) or a sub-level rounding underlane; and a HoldGate exit rescale stage configured to apply a single exact scale-up multiply, or an equivalent exact binary shift, using the accumulated scale exponent to inflate the compact mantissa to the target magnitude at exit.",
        "93. The tiny signed negative-exponent multiplicative scaling architecture of claim 92, wherein the negative scale exponent is arbitrary and configurable with no -512 cap and is selectable from -1, -2, -512, -1024, -4096, -65536, and any smaller value needed so that values are scaled as tiny as wanted and inflated as large as needed, and wherein the scale exponent is held in a configurable E-bit signed exponent field selected from a 16-bit field, a 32-bit field, and a variable-length exponent field, wherein a mantissa may be multiplied by another compact mantissa or by a small factor such as 1 or 2, wherein rare additions are performed only after the mantissas of the operands are aligned to a common scale exponent and the aligned additions and their rounding remainders are routed through the sub-level rounding underlanes beneath the lanes for exact HoldGate release at the merge (718), wherein the negative-exponent mode is selectable per lane by an in-road sensor (704) alongside the sandwiched sub-1 lanes (714) and the Collatz scale-folding pipeline (800), and wherein the exit inflation is exact when the retained mantissa together with the held HoldGate remainder contains every significant bit, and is otherwise a bounded approximation set by the retained mantissa width.",
        "94. A tapered root-and-vein distribution network for a compute interconnect, power, or cooling system, comprising: a trunk that divides in all directions into branches and micro-leaves reaching a plurality of endpoints; wherein branch widths follow a Murray-law-style taper in which a cube of a parent branch width is approximately a sum of cubes of widths of its child branches; and wherein, when the network carries compact-mantissa data payloads, each branch width is bounded below by a compact payload width of the data carried on that branch.",
        "95. An unequal-length direct-to-exit path architecture for compact negative-exponent transit, comprising: a plurality of direct any-direction paths from a distribution root to respective exits, the paths carrying compact signed mantissas paired with scale exponents and having unequal lengths, wherein shorter paths reach their exits directly and longer paths carry the compact payload; a HoldGate release stage configured to hold earlier arrivals from shorter paths until a synchronized release epoch so that released outputs have substantially zero release skew; and power-gated D or P capillary cross-links between neighboring branches that remain dormant during normal traffic and open upon a fault, stall, or hot spot.",
        "96. A Flashpoint conversion architecture for negative-exponent compact values, comprising: a compact transit path carrying a signed mantissa paired with a negative scale exponent; and a Flashpoint converter configured to convert the compact value into a large positive output value, wherein the Flashpoint converter is placed at an exit pad or pin so that no on-chip wide-wire hop carrying the full-width output remains before the exit, or is staged mid-path so that only a remaining segment carries the full-width output, and wherein the Flashpoint converter is coupled to a HoldGate release that releases held residual bits with the converted output.",
        "97. A three-tier hybrid interconnect for a compute system, comprising: a first tier of copper local interconnects for micron-scale hops, the copper local interconnects being surrounded by a Gem-Silicon, high-thermal-conductivity hybrid, or other cladding material; a second tier of laser-prism-crystal optical waveguides for hops beyond a crossover distance at which optical transport, including electrical-to-optical and optical-to-electrical conversion overhead, uses less energy than copper; and a third tier of selective wireless electromagnetic, mmWave, or THz hop-past links used for broadcast, synchronization, or congestion or fault bypass; and a hop selector configured to assign each hop to a tier based on hop distance and link condition.",
        "98. The three-tier hybrid interconnect of claim 97, wherein the second tier stacks a plurality of wavelengths on one waveguide by wavelength-division multiplexing, and wherein the optical waveguides carry compact signed mantissas paired with negative scale exponents to Flashpoint converters placed at exit pads or pins.",
        "99. The three-tier hybrid interconnect of claim 97, further comprising micron-scale acoustic or vibration wave sensors configured to carry local thermal or tamper sensing and alert signals, the acoustic or vibration waves being excluded from clock-speed data transport, and wherein the tiers follow a tapered root-and-vein distribution and are scheduled by a native CUDA or replacement-CUDA runtime with physical isolation between channel domains.",
        "100. The Syldrun multi-CUDA architecture of claim 74, wherein the Syldrun control-layer orchestrator (1702) schedules traffic across physically distinct channel domains comprising copper interconnects with Gem-Silicon or hybrid cladding for local hops, laser-prism-crystal optical waveguides for medium and long hops, and selective wireless electromagnetic hop-past links for broadcast, synchronization, and congestion or fault bypass, and wherein a fault, congestion event, or compromise detected in one channel domain is contained in that domain by HoldGate isolation and traffic is rerouted onto another channel domain.",
        "101. The Syldrun multi-CUDA architecture of claim 100, wherein the scalable N-plane independent cut-off multi-CUDA fallback fabric (1710) provides a fallback runtime when an active native CUDA or replacement-CUDA plane or its channel domain fails, wherein micron-scale acoustic sensing feeds thermal and tamper alerts to the orchestrator (1702), and wherein unused thermal, energy, or bit returns are recaptured with conversion losses counted.",
        "102. A crystal-wrapped rack-chain enclosure comprising: a rack-level compute build chain including compute, interconnect, and security hardware; and a crystal or optical-hybrid shell wrapping or embedding the rack-level compute build chain, the shell comprising a physical containment layer, an optical sensing mesh configured to detect drilling, probing, or opening, an electromagnetic shield, and a monitored thermal path.",
        "103. A physical hardware path-cut security apparatus for an owner-perimeter compute system, comprising: a plurality of channels crossing an owner perimeter, the channels including copper, optical, and RF channels; and a physical path-cut switch in each channel configured to sever the hardware path of that channel and isolate a connected segment into a hardware island on owner equipment.",
        "104. The physical hardware path-cut security apparatus of claim 103, further comprising a four-mode owner-perimeter signal neutralization stage configured, upon detection of a contaminated or hostile signal at the owner perimeter, to select one or more of: a reflect mode using an impedance mismatch or optical mirror to return the signal along an ingress stub; a divert mode shunting the signal to a HoldGate quarantine island or decoy sandbox; an absorb mode routing the signal into a grounded resistive or optical energy-absorption sink; and a counter-phase neutralize mode applying destructive counter-phase cancellation followed by severing the path with the physical path-cut switch, wherein all modes act only on owner-perimeter hardware and signals entering or leaving it.",
        "105. The Syldrun multi-CUDA architecture of claim 74, wherein an SSC (Syldrun Security CUDA) security runtime maintains redundant upstream and downstream streams each protected by its own key and a plurality of door copy keys, the streams and door copy keys being spread across copper-hybrid, optical prism-crystal, and wireless electromagnetic channel domains, so that owner ingress and egress remain available when one or more channels or keys are jammed or compromised.",
        "106. The Syldrun multi-CUDA architecture of claim 105, wherein the door copy keys and stream controllers are configured to command physical hardware path-cut switches and a signal neutralization stage to reflect, divert, absorb, or counter-phase neutralize a contaminated AI, bot, or hacker signal and to cut the hardware path itself, locking the contaminated workload in an isolated hardware island on the owner perimeter.",
        "107. The Syldrun multi-CUDA architecture of claim 106, wherein destruction of the contaminated signal is performed by energy absorption in a grounded sink or by the hardware path cut, and wherein absorbed energy is optionally recaptured with conversion losses counted.",
        "108. A temp-cloud ingress isolation apparatus for an owner compute system, comprising: a live production core; and a plurality of disposable temporary sandbox instances, wherein every inbound signal, including an inbound signal carrying a valid or stolen valid key, is executed only inside one of the disposable temporary sandbox instances and is not executed directly on the live production core, and wherein the live production core handles only actions verified as legitimate.",
        "109. The temp-cloud ingress isolation apparatus of claim 108, further comprising a staged-commit verifier configured to stage actions produced inside the disposable temporary sandbox instances and to check the staged actions by behavioral, quorum, or policy verification, wherein a verified legitimate action is committed to the live production core, and wherein, when a stolen valid key produces a staged action that fails verification, the staged action is atomically rolled back or the temporary sandbox instance is discarded and the stolen valid key is revoked while the live production core continues operating.",
        "110. The Syldrun multi-CUDA architecture of claim 105, wherein SSC operates in a temp-cloud mode in which every inbound signal, including a signal carrying a valid or stolen valid key, passes only through disposable temporary sandbox instances and does not enter the live Syldrun core, while the live Syldrun core handles legitimate actions.",
        "111. The Syldrun multi-CUDA architecture of claim 110, wherein SSC stages actions produced in the disposable temporary sandbox instances, commits only verified legitimate actions, and, when a stolen valid key produces an action that fails behavioral, quorum, or policy verification, atomically undoes the action, discards the temporary sandbox instance, and revokes the stolen valid key while the live Syldrun core continues operating.",
        "112. A compute and hardware security verification system comprising: four physical telemetry sensing channels monitoring a compute assembly across (a) heat and thermal integration, (b) power-rail energy-frequency switching harmonic spectra, (c) near-field or RF electromagnetic wave emissions, and (d) multi-color multi-wavelength WDM laser and optical tap power and color-bin parity; a comparator configured to evaluate live readings from the four sensing channels against temperature-normalized baseline logs indexed by known-device archives and signed kernel libraries; and a response controller configured, upon physical divergence indicating wrong-sized bit payloads, spoofed hardware, optical tapping, or unauthorized execution on syntactically valid traffic, to trigger ephemeral temporary-sandbox quarantine, atomic rollback, or physical hardware path-cut isolation.",
        "113. The system of claim 112, wherein the multi-color WDM optical sensing channel monitors per-wavelength optical power taps, optical signal-to-noise ratio, and color-bin parity across 4 to 32 or more wavelength channels to detect optical fiber or crystal tapping, wrong-sized optical payloads, and color-lane spoofing with sub-50-nanosecond fast-path quarantine.",
        "114. The system of claim 112, further comprising a closed-loop compute runtime scheduler configured to: detect mid-run silent data corruption, stuck lanes, or voltage and cooling drift from physical telemetry divergence against signed kernel baselines and trigger multi-plane CUDA failover; and steer kernels around emerging hotspots ahead of thermal throttling while dynamically selecting among local copper hops, multi-color WDM optical lanes, and compact-mantissa bit widths.",
        "115. A bidirectional numerical scaling and arithmetic circuit comprising: an exponent-jump counter configured to apply both positive scale-up and negative scale-down jumps across a selectable jump-count base and exponent ladder -- including arbitrary base b^k, binary, hexadecimal, byte-aligned, decimal, repeated-squaring b^(+/-2^m), power-tower, or workload-adaptive jump bases -- without hardware division; and a HoldGate per-lane digital residual-carry bucket (110, 116) coupled to the exponent-jump counter and configured to align cross-scale additions without precision loss whenever an operand exponent difference lies within a configured guard-bucket bit span.",
        "116. The bidirectional numerical scaling and arithmetic circuit of claim 115, wherein the selectable jump-count base defaults to binary repeated-squaring 2^(+/-2^m) with byte-aligned or hex-aligned coarse ticks for zero-multiplier shift alignment while supporting lookup-table selection of decimal or workload-adaptive bases, and wherein when the operand exponent difference exceeds the single-bucket guard-bucket bit span, the HoldGate routes overflow remainders to a multi-word residual carry bucket or applies bounded sticky-bit rounding, unified with negative-exponent compact-mantissa transit.",
        "117. A Syldrun Security CUDA (SSC) multi-plane compute security system incorporating four physical telemetry sensing channels for heat and thermal integration, power-rail energy-frequency switching spectra, near-field or RF electromagnetic wave emissions, and multi-color multi-wavelength WDM laser and optical tap parity, continuously compared against known-device archives, signed kernel libraries, and temperature-normalized baseline logs to detect wrong-sized bit payloads, spoofed devices, and hidden implants even when inbound or internal packets appear syntactically valid.",
        "118. The Syldrun Security CUDA (SSC) system of claim 117, wherein upon corroborated multi-modal physical divergence or a fast-path optical-tap alert, SSC isolates affected traffic inside disposable temporary sandbox instances, executes atomic undo and compromised-key revocation, and engages physical hardware path-cut and energy-absorption neutralization while maintaining continuous live-core operation.",
        "119. The Syldrun Security CUDA (SSC) system of claim 117, wherein baseline profiles are indexed by signed kernel build hash and normalized for ambient and coolant temperature with multi-modal corroboration to suppress false alarms during legitimate software updates while triggering failover across N mutually severed Multi-CUDA planes (1710) upon detected silent hardware faults.",
        "120. A resilient compute and security runtime system comprising: a plurality of sealed backup containers storing golden calibration, kernel, and device-signature baseline libraries that remain sealed during normal operation and open on demand either to recalibrate a drifted live library or to assume a temporary operational role of a downed compute or library unit until restoration; an active signal color-control gate assigning rotatable wavelength or color-bin tags that distinguish live-core signals from temporary-sandbox signals; and an ephemeral Cloud-Temp execution layer confining all active runtime profiles outside a sealed core.",
        "121. The resilient compute and security runtime system of claim 120, further comprising a non-linear modular scheduler computing arbitrary-base power-jump or repeated-squaring indices (b^k or b^(+/-2^m) mod M) to govern timed execution hopping across N independent shielded Multi-CUDA planes, rotatable live-versus-temp color-slot pairs, and sealed-container backup selection while redirecting color-mismatched or telemetry-divergent traffic to an isolated decoy-lure plane.",
        "122. A physical carrier-encoded parallel arithmetic interconnect and HoldGate system comprising: a plurality of physical signal carriers selected from distinct multi-color WDM laser wavelengths and electromagnetic frequency bands, each carrier physically assigned to a distinct arbitrary-base b^k exponent scale tier; a parallel transmitter dispatching compact mantissas simultaneously across the assigned carriers without serializing wide fixed-width bit-strings; and an optical prism or RF demultiplexer sorting each arriving carrier directly into a scale-aligned HoldGate digital residual-carry bucket (110, 116) for exact cross-scale accumulation.",
        "123. The physical carrier-encoded parallel arithmetic interconnect and HoldGate system of claim 122, wherein the physical WDM optical and EM carriers simultaneously carry rotatable live-versus-temp color-identity tags and four-modality physical telemetry baselines to verify payload integrity and trigger Multi-CUDA failover during parallel b^k execution.",
        "124. A Syldrun Security CUDA (SSC) multi-plane compute security system comprising: sealed backup containers holding golden calibration and device-archive libraries that open on demand to recalibrate drifted profiles or assume a temporary operational role for a downed SSC unit; an active rotatable signal color-control gate separating live-core and temp-cloud signal tags; and an ephemeral Cloud-Temp isolation layer holding all active runtime profiles outside a sealed core.",
        "125. The Syldrun Security CUDA (SSC) system of claim 124, wherein an arbitrary-base power-jump or repeated-squaring modular schedule governs timed non-linear execution hopping across N mutually severed shielded Multi-CUDA planes (1710), rotatable live-versus-temp color-slot pairs, and sealed-container backup indexing while routing color-mismatched, revoked-key, or telemetry-divergent signals to an isolated decoy-lure plane.",
        "126. The Syldrun Security CUDA (SSC) system of claim 124, wherein upon post-compromise detection of a legitimate credential during staged Cloud-Temp verification, SSC executes atomic undo of the staged action, revokes the compromised credential, opens a power-jump-indexed sealed backup container to recalibrate baselines cleanly, and promotes only verified staged actions to the core ledger under the active rotatable live color tag.",

    ]
    for cl in claims:
        story.append(P(cl, S_CLAIM))
    story.append(P("Standalone Part VIII Claims (Strictly Civilian Cable-Free Levitating Console, Dock, and Bundle 09 Materials and Non-Solid Substance Cross-Application)", S_H2))
    for cl in PART8_CLAIMS:
        story.append(P(cl, S_CLAIM))

    # Abstract on final page
    story.append(PageBreak)
    story.append(P("ABSTRACT OF THE DISCLOSURE", S_H1))
    story.append(P(
        "Disclosed are modular civilian compute, security, runtime, and structural substrate systems comprising: "
        "(1) a low-bit streaming tensor math engine (100) uniting fused multiply-add lanes (106), dynamic block HoldGates "
        "(104, 114, 116), and per-lane T=1 digital residual-carry buckets (110) on a 3D compute cube (300); "
        "(2) a buoyant curve-conforming ceramic-hex tube-foam composite panel (400); "
        "(3) power-gated congestion-triggered overflow shoulder lanes (600); "
        "(4) sandwiched heterogeneous sub-1/wide lanes (700) with in-road switching (704) and chunked Collatz scale-folding (800); "
        "(5) a 3D conical spread-entry and scaled 2-level 3D intersecting-X hub (1000) with W-overlay delay matching (1014), "
        "power-gated D/P fault-bypass loops (1112, 1114), zero-cycle lookahead morphing universal exits (1200), hollow-hex ceramic-framed "
        "stacks (1300), and an 8-door HoldGate rapid-fire exit bay (1314); and "
        "(6) a standalone Part VI suite uniting hardware/software decoy doors (1406), entry/exit markers (1402), upstream-heavy tracing "
        "(1404), remainder-switched Collatz gates (1408), O(1) moving-target slot remapping (1410), HoldGate quarantine and zero-leakage "
        "scrubbing (1416, 1418), a unified native and translated CUDA bridge with scalable N-plane independent cut-off fallback (1500), "
        "Gem-Silicon hybrid and adaptive-stiffness harden/soften chiplet packages (1600), and sub-level rounding underlanes; and "
        "(7) a standalone Part VII Syldrun non-secret architecture uniting a Syldrun control-layer orchestrator (1702), direct native "
        "and hybrid translated CUDA paths (1704, 1706), a scalable N-plane independent cut-off multi-CUDA fallback fabric (1710) severed "
        "via a hardware HoldGate isolation bar (1708), and a 7-layer non-secret safety, deception, Hilbert's Hotel O(1) moving-target, "
        "formally verified fail-closed policy, zero-leakage scrubbing, and one-way HoldGate quarantine architecture (1800)."
    ))

    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    os.chmod(OUT_PDF, 0o600)
    print("Generated Specification PDF:", OUT_PDF)

if __name__ == "__main__":
    build
