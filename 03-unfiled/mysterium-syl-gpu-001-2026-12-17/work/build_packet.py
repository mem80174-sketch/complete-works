#!/usr/bin/env python3
import os, re, csv, math, hashlib, subprocess
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from pypdf import PdfReader, PdfWriter

OUT = '/workspace/legal/mysterium-syl-gpu-001-2026-12-17'
PRIV = os.path.join(OUT, 'private-claims-and-counsel')
WORK = os.path.join(OUT, 'work')
DOCKET = 'MYSTERIUM-SYL-GPU-001'
TITLE = 'HYBRID LEGACY-TO-NATIVE PARALLEL COMPUTE RUNTIME WITH ZERO-PERSISTENCE STAGING BOUNDARY, TIERED CAPABILITY UNLOCK, DEFENSIVE VERIFICATION INTERFACE, AND MANDATORY TAMPER-ZEROIZING HARDWARE MODULE'
INVENTOR = 'the project'
CUSTOMER_NO = 'REDACTED_CUSTOMER_NUMBER'

PARTS = [
    ('100', 'Hybrid Parallel Compute System', 'Overall system integrating dual-path kernel dispatch, zero-persistence staging, tiered unlock, defensive verification, and tamper-protected hardware', 'Integrated software-hardware compute platform', '1 system'),
    ('102', 'Host Application Layer', 'Issues parallel compute workload requests using legacy or native programming interfaces', 'Executable user-space compute software', '1 per host node'),
    ('104', 'Dual-Path Runtime Selector', 'Inspects workload kernels at run time and routes execution to legacy path, native path, or simultaneous dual-path mode', 'Deterministic policy and dispatch engine', '1 per compute node'),
    ('106', 'Legacy Parallel Compute Interface Path', 'Maintains backward compatibility with existing parallel hardware compute calls without modifying host applications', 'Compatibility runtime and command-buffer adapter', '1 logical path'),
    ('108', 'Native Parallel Compute Runtime Path', 'Compiles and schedules parallel kernels directly onto hardware execution units without legacy translation stalls', 'Native compiler, graph optimizer, and queue scheduler', '1 logical path'),
    ('110', 'Zero-Persistence Staging Boundary', 'Encrypted intermediate zone separating untrusted host memory from protected compute execution memory', 'Isolated memory-mapped boundary with hardware crypto engine', '1 per node boundary'),
    ('112', 'Tiered Capability Unlock Controller', 'Authenticates signed owner entitlement tokens and enables Entry, Mid, or Top execution tiers', 'Cryptographic policy controller', '1 per system'),
    ('114', 'Outward Defensive Verification Interface', 'Coordinates independent checking, building, quarantine gating, two-way handshakes, and observer telemetry', 'Hardware-assisted defensive control plane', '1 per system'),
    ('116', 'Tamper-Zeroizing Compute Hardware Module', 'Physically encapsulated compute assembly with continuous tamper detection and immediate stored-key erasure', 'Potted metal-polymer enclosure with silicon compute die', '1 or more per node'),
    ('118', 'High-Speed Interconnect Fabric', 'Transfers encrypted command queues and memory pages between host, staging boundary, and hardware module', 'High-speed parallel expansion bus or optical link', '1 fabric bus'),
    ('200', 'Workload Ingestion Queue', 'Receives incoming parallel kernel graphs and memory descriptors from the host application layer', 'Lock-free ring buffer in host memory', '1 per selector'),
    ('202', 'Kernel Compatibility Classifier', 'Evaluates operator set, precision profile, and latency budget to classify legacy, native, or hybrid eligibility', 'Static and dynamic graph analyzer', '1 per selector'),
    ('204', 'Mode Selection Gate', 'Selects legacy-only mode, native-only mode, or concurrent dual-path hybrid mode per kernel graph', 'Configurable routing switch', '1 per selector'),
    ('206', 'Legacy Translation Adapter', 'Maps legacy parallel compute descriptors into encrypted staging packets for compatibility execution', 'Command-stream wrapper module', '1 per legacy path'),
    ('208', 'Native Intermediate Representation Optimizer', 'Fuses operators, allocates local scratchpad memory, and schedules hardware-native parallel execution blocks', 'Native optimizing compiler stage', '1 per native path'),
    ('210', 'Concurrent Dual-Path Synchronizer', 'Coordinates barrier events and deterministic result merging when legacy and native paths execute simultaneously', 'Hardware event-fence coordinator', '1 per selector'),
    ('212', 'Deterministic Numerical Rounding Unit', 'Enforces reproducible whole-difference rounding bounds across legacy and native output buffers', 'Fixed-policy floating-point verification unit', '1 per output path'),
    ('214', 'Verified Result Return Channel', 'Delivers authenticated output tensors back through the staging boundary to the host application', 'Encrypted DMA completion channel', '1 per node'),
    ('300', 'Ingress Ciphertext Buffer', 'Holds encrypted input tensors and signed kernel descriptors entering the staging boundary', 'Volatile SRAM or isolated DRAM partition', '1 or more buffers'),
    ('302', 'Hardware Boundary Encryption Engine', 'Performs authenticated encryption and decryption across the host-to-module boundary using ephemeral session keys', 'Dedicated symmetric-cipher silicon block', '1 per staging zone'),
    ('304', 'One-Way Wipe-to-Placeholder Relay', 'Transfers validated payload pointers forward while overwriting source slots with deterministic placeholder tokens', 'Unidirectional hardware state machine', '1 per staging zone'),
    ('306', 'Deterministic Memory Zeroization Engine', 'Immediately overwrites transient staging buffers with zero patterns and verifies erasure before slot reuse', 'Hardware memory-scrubbing controller', '1 per staging zone'),
    ('308', 'Isolated Matching Zone', 'Verifies cryptographic integrity tags and execution permits inside protected memory before native dispatch', 'Hardware-isolated verification enclave', '1 per staging zone'),
    ('310', 'Egress Ciphertext Buffer', 'Stores authenticated encrypted output results prior to release to host memory', 'Volatile isolated SRAM or DRAM partition', '1 or more buffers'),
    ('312', 'Erasure Proof Register', 'Records monotonic hardware completion counters confirming deterministic zeroization of completed staging slots', 'Read-only hardware status register', '1 per staging zone'),
    ('314', 'Session Key Rotation Timer', 'Triggers periodic replacement and destruction of ephemeral staging boundary session keys', 'Hardware monotonic counter', '1 per staging zone'),
    ('400', 'Owner Authorization Authority', 'Issues cryptographically signed capability tokens bound to specific hardware module identities', 'Offline or owner-controlled signing service', '1 per fleet'),
    ('402', 'Hardware Identity Root', 'Stores immutable per-unit device identity credentials burned during manufacturing commissioning', 'One-time-programmable fuse array', '1 per hardware module'),
    ('404', 'Entitlement Verification Engine', 'Validates owner token signatures against the hardware identity root before enabling tier gates', 'Asymmetric signature verification block', '1 per module'),
    ('406', 'Entry-Tier Capability Gate', 'Enables baseline single-module compatibility and native compute within mobile or edge thermal limits', 'Hardware privilege mask register', '1 per module'),
    ('408', 'Mid-Tier Capability Gate', 'Unlocks concurrent dual-path hybrid scheduling, docked accelerator expansion, and elevated memory bandwidth', 'Hardware privilege mask register', '1 per module'),
    ('410', 'Top-Tier Capability Gate', 'Unlocks full rack-scale multi-module fabric aggregation, optical pool coupling, and maximum native concurrency', 'Hardware privilege mask register', '1 per module'),
    ('412', 'Per-Unit Cryptographic Keyed Box', 'Isolated hardware key container storing distinct decryption keys for individual functional blocks or tiers', 'Segmented volatile key-RAM cell array', 'Multiple per module'),
    ('414', 'Fail-Closed Default Lock', 'Holds all elevated capability gates disabled whenever attestation fails or power resets', 'Hardware pull-down interlock logic', '1 per module'),
    ('500', 'Independent Builder Subsystem', 'Constructs executable kernel schedules and configuration bundles without self-approval authority', 'Isolated build and scheduling execution partition', '1 per node'),
    ('502', 'Independent Checker Subsystem', 'Independently audits built schedules, memory bounds, and cryptographic hashes before execution release', 'Separate hardware-enforced verification partition', '1 per node'),
    ('504', 'Quarantine Hold Gate', 'Fail-closed execution barrier that halts unverified or anomalous workloads pending explicit policy resolution', 'Hardware command-queue interrupter', '1 per compute path'),
    ('506', 'Two-Way Verification Handshake Unit', 'Exchanges mutual cryptographic nonces between host controller and hardware module prior to work dispatch', 'Bidirectional challenge-response engine', '1 per boundary'),
    ('508', 'Continuous Observer Telemetry Unit', 'Monitors runtime timing, memory access patterns, and thermal-power anomalies across repeated execution passes', 'Non-intrusive hardware performance monitor', '1 per node'),
    ('510', 'Policy Rule Store', 'Holds signed immutable operational constraints governing memory boundaries and defensive quarantine thresholds', 'Write-protected nonvolatile memory region', '1 per node'),
    ('512', 'Owner Emergency Halt Switch', 'Provides a physical or authenticated owner-only override that immediately suspends compute dispatch', 'Dedicated hardware interrupt line', '1 per system'),
    ('514', 'Audit Log Append Buffer', 'Records signed hashes of verification passes, quarantine events, and halt assertions for owner inspection', 'Tamper-evident circular log memory', '1 per node'),
    ('600', 'Rigid Outer Shield Enclosure', 'Provides mechanical protection and electromagnetic shielding around the encapsulated compute assembly', 'Anodized aluminum alloy or stainless steel housing', '1 enclosure (2 halves)'),
    ('602', 'Continuous Potting Encapsulant', 'Opaque thermoset compound filling internal voids to block physical probing, decapsulation, and optical inspection', 'Silica-filled epoxy or urethane potting resin', 'Continuous fill'),
    ('604', 'Active Tamper-Sense Mesh', 'Fine-pitch serpentine conductive trace grid embedded inside the potting layer to detect drilling, cutting, or solvent attack', 'Flexible polyimide circuit with copper-nickel traces', '1 full-wrap mesh'),
    ('606', 'Multi-Layer Compute Substrate', 'Carries power planes, high-speed signal routing, compute silicon, and security components', 'High-Tg fiberglass-epoxy printed circuit board', '1 main board'),
    ('608', 'Parallel Compute Silicon Die', 'Executes native and legacy-adapted parallel arithmetic workloads and local memory operations', 'Semiconductor parallel processor integrated circuit', '1 or more dies'),
    ('610', 'Volatile Cryptographic Key-Store Vault', 'Retains active module decryption keys and per-unit keyed-box secrets in battery-backed volatile memory', 'Low-leakage battery-backed SRAM vault', '1 per module'),
    ('612', 'Tamper Detection and Zeroization Controller', 'Continuously monitors mesh continuity, voltage, temperature, and light sensors, triggering instant key erasure on breach', 'Ultra-low-power mixed-signal supervisor IC', '1 per module'),
    ('614', 'Backup Retention Energy Cell', 'Powers tamper monitoring and active key-zeroization circuitry even when main facility power is disconnected', 'Long-life lithium primary cell or supercapacitor', '1 per module'),
    ('616', 'Sealed Owner Service Port', 'Physically shrouded authenticated interface allowing only the verified owner to re-key or recommission a zeroized module', 'Tamper-evident recessed wired serial data port', '1 per module'),
    ('618', 'Thermal Conduction Baseplate', 'Extracts heat from the compute die through the potting boundary to external heatsinks or liquid cold plates', 'Copper or aluminum-silicon-carbide thermal spreader', '1 per module'),
    ('800', 'Entry-Tier Edge and Handheld Compute Unit', 'Compact battery-powered or portable unit running Stage 1 compatibility and Entry-Tier native scheduling', 'Portable chassis with potted security module', '1 or more units'),
    ('802', 'Mid-Tier Console and Docked Accelerator Unit', 'Desktop or living-room compute unit coupling portable modules to docked power, cooling, and display pipelines', 'Docked enclosure with high-speed expansion link', '1 or more units'),
    ('804', 'Top-Tier Rack-Scale Compute Node', 'Data-center node aggregating multiple tamper-potted compute modules with unified native scheduling', 'Standard rack-mount server chassis', '1 or more racks'),
    ('806', 'Four-Mode Pooled Memory Subsystem', 'Dynamically allocates shared memory across key-value cache, storage, compute scratchpad, or mixed modes', 'High-bandwidth pooled memory fabric', '1 per cluster'),
    ('808', 'Optical Isolation and Light-Coupling Stage', 'Provides one-way optical isolation and low-loss photonic data transport between compute nodes', 'Passive prism and waveguide optical interface', '1 per optical link'),
    ('810', 'Thermal and Power Co-Scheduler Link', 'Aligns native compute bursts with facility cooling capacity and hybrid energy storage states', 'Low-latency telemetry and control bus', '1 per facility'),
    ('812', 'Three-Stage Build Progression Bus', 'Logical upgrade pathway migrating workloads from Stage 1 off-the-shelf hardware through Stage 2 hybrid to Stage 3 full native', 'Unified software-hardware abstraction layer', 'Across all tiers'),
]
assert len(PARTS) == len(set(p[0] for p in PARTS))
PART_MAP = {p[0]: p for p in PARTS}

# 1. DRAWINGS PDF (8 USPTO B&W VECTOR SHEETS)
DRAW_PDF = os.path.join(OUT, f'{DOCKET}-drawings.pdf')
c = canvas.Canvas(DRAW_PDF, pagesize=letter)
W, H = letter

def sheet_header(sn, tot, fig_lbl):
    c.setStrokeColor(colors.black); c.setFillColor(colors.black); c.setLineWidth(1.0)
    c.setFont('Helvetica', 9)
    c.drawString(1.0*inch, H - 0.65*inch, f'Attorney Docket No.: {DOCKET}')
    c.drawRightString(W - 0.65*inch, H - 0.65*inch, f'SHEET {sn} OF {tot}')
    c.setFont('Helvetica-Bold', 11)
    c.drawCentredString(W / 2.0, 0.55*inch, fig_lbl)

def box(x, y, w, h, lines, num=None, dash=False, lw=1.1):
    c.saveState(); c.setStrokeColor(colors.black); c.setFillColor(colors.white); c.setLineWidth(lw)
    if dash: c.setDash(4, 3)
    c.rect(x, y, w, h, stroke=1, fill=1); c.restoreState(); c.setFillColor(colors.black)
    lh = 11.2; tot_h = len(lines) * lh; sy = y + h/2.0 + tot_h/2.0 - 8.8
    for i, ln in enumerate(lines):
        c.setFont('Helvetica-Bold' if i == 0 else 'Helvetica', 8.4 if i == 0 else 7.6)
        c.drawCentredString(x + w/2.0, sy - i*lh, ln)
    if num is not None:
        c.setFont('Helvetica-Bold', 8.5)
        c.drawString(x + w + 4, y + h - 9, str(num))

def arrow(x1, y1, x2, y2, lw=1.0, bidir=False):
    c.saveState(); c.setStrokeColor(colors.black); c.setFillColor(colors.black); c.setLineWidth(lw)
    c.line(x1, y1, x2, y2)
    def head(xa, ya, xb, yb):
        ang = math.atan2(yb - ya, xb - xa); L = 6.5
        p = c.beginPath(); p.moveTo(xb, yb)
        p.lineTo(xb + L*math.cos(ang + math.pi*0.84), yb + L*math.sin(ang + math.pi*0.84))
        p.lineTo(xb + L*math.cos(ang - math.pi*0.84), yb + L*math.sin(ang - math.pi*0.84))
        p.close(); c.drawPath(p, stroke=0, fill=1)
    head(x1, y1, x2, y2)
    if bidir: head(x2, y2, x1, y1)
    c.restoreState()

# SHEET 1: FIG. 1
sheet_header(1, 8, 'FIG. 1')
c.saveState(); c.setLineWidth(1.2); c.setDash(6, 4); c.rect(0.95*inch, 1.05*inch, 6.45*inch, 8.95*inch, stroke=1, fill=0); c.restoreState()
c.setFont('Helvetica-Bold', 9.2); c.drawString(1.05*inch, 9.78*inch, '100  HYBRID PARALLEL COMPUTE SYSTEM')
box(2.35*inch, 8.65*inch, 3.55*inch, 0.72*inch, ['HOST APPLICATION LAYER', '(Legacy & Native Workload Requests)'], '102')
box(2.35*inch, 7.45*inch, 3.55*inch, 0.75*inch, ['DUAL-PATH RUNTIME SELECTOR', '(Runtime Policy & Kernel Routing)'], '104')
arrow(4.12*inch, 8.65*inch, 4.12*inch, 8.20*inch)
box(1.15*inch, 6.00*inch, 2.55*inch, 0.85*inch, ['LEGACY PARALLEL COMPUTE', 'INTERFACE PATH', '(Backward-Compatible Adapter)'], '106')
box(4.45*inch, 6.00*inch, 2.55*inch, 0.85*inch, ['NATIVE PARALLEL COMPUTE', 'RUNTIME PATH', '(Direct Hardware Execution)'], '108')
arrow(3.30*inch, 7.45*inch, 2.42*inch, 6.85*inch); arrow(4.95*inch, 7.45*inch, 5.72*inch, 6.85*inch)
box(1.40*inch, 4.55*inch, 5.30*inch, 0.82*inch, ['ZERO-PERSISTENCE STAGING BOUNDARY (DMZ)', '(Encrypted Staging, One-Way Relay, Deterministic Wipe)'], '110', lw=1.4)
arrow(2.42*inch, 6.00*inch, 2.90*inch, 5.37*inch); arrow(5.72*inch, 6.00*inch, 5.30*inch, 5.37*inch)
box(1.15*inch, 3.05*inch, 2.55*inch, 0.85*inch, ['TIERED CAPABILITY UNLOCK', 'CONTROLLER', '(Entry / Mid / Top Entitlements)'], '112')
box(4.45*inch, 3.05*inch, 2.55*inch, 0.85*inch, ['OUTWARD DEFENSIVE', 'VERIFICATION INTERFACE', '(Checker-Builder & Hold Gate)'], '114')
arrow(2.90*inch, 4.55*inch, 2.42*inch, 3.90*inch, bidir=True); arrow(5.30*inch, 4.55*inch, 5.72*inch, 3.90*inch, bidir=True)
box(1.40*inch, 2.15*inch, 5.30*inch, 0.48*inch, ['HIGH-SPEED INTERCONNECT FABRIC (Expansion Bus / Optical Link)'], '118')
arrow(2.42*inch, 3.05*inch, 2.90*inch, 2.63*inch, bidir=True); arrow(5.72*inch, 3.05*inch, 5.30*inch, 2.63*inch, bidir=True)
box(1.60*inch, 1.20*inch, 4.90*inch, 0.68*inch, ['TAMPER-ZEROIZING COMPUTE HARDWARE MODULE', '(Continuous Potting + Tamper Mesh + Instant Key Erasure)'], '116', lw=1.6)
arrow(4.05*inch, 2.15*inch, 4.05*inch, 1.88*inch, bidir=True)
c.showPage()

# SHEET 2: FIG. 2
sheet_header(2, 8, 'FIG. 2')
box(2.15*inch, 8.80*inch, 3.90*inch, 0.68*inch, ['WORKLOAD INGESTION QUEUE', '(Parallel Kernel Graphs & Memory Descriptors)'], '200')
box(2.15*inch, 7.65*inch, 3.90*inch, 0.72*inch, ['KERNEL COMPATIBILITY CLASSIFIER', '(Operator Set, Precision Profile, Latency Budget)'], '202')
arrow(4.10*inch, 8.80*inch, 4.10*inch, 8.37*inch)
box(2.15*inch, 6.45*inch, 3.90*inch, 0.72*inch, ['MODE SELECTION GATE', '(Legacy-Only / Native-Only / Concurrent Hybrid)'], '204', lw=1.4)
arrow(4.10*inch, 7.65*inch, 4.10*inch, 7.17*inch)
box(1.05*inch, 4.80*inch, 2.65*inch, 0.92*inch, ['LEGACY TRANSLATION', 'ADAPTER', '(Compatibility Descriptor', 'Packetization)'], '206')
box(4.45*inch, 4.80*inch, 2.65*inch, 0.92*inch, ['NATIVE INTERMEDIATE REP.', 'OPTIMIZER', '(Operator Fusion & Native', 'Block Scheduling)'], '208')
arrow(3.10*inch, 6.45*inch, 2.37*inch, 5.72*inch); arrow(5.10*inch, 6.45*inch, 5.77*inch, 5.72*inch)
box(2.15*inch, 3.45*inch, 3.90*inch, 0.75*inch, ['CONCURRENT DUAL-PATH SYNCHRONIZER', '(Hardware Event Fences & Deterministic Merge)'], '210')
arrow(2.37*inch, 4.80*inch, 3.10*inch, 4.20*inch); arrow(5.77*inch, 4.80*inch, 5.10*inch, 4.20*inch)
box(2.15*inch, 2.25*inch, 3.90*inch, 0.72*inch, ['DETERMINISTIC NUMERICAL ROUNDING UNIT', '(Whole-Difference Rounding Policy Enforcement)'], '212')
arrow(4.10*inch, 3.45*inch, 4.10*inch, 2.97*inch)
box(2.15*inch, 1.15*inch, 3.90*inch, 0.68*inch, ['VERIFIED RESULT RETURN CHANNEL', '(Authenticated Encrypted DMA Completion)'], '214')
arrow(4.10*inch, 2.25*inch, 4.10*inch, 1.83*inch)
c.showPage()

# SHEET 3: FIG. 3
sheet_header(3, 8, 'FIG. 3')
c.saveState(); c.setLineWidth(1.3); c.setDash(5, 3); c.rect(1.00*inch, 1.15*inch, 6.35*inch, 8.70*inch, stroke=1, fill=0); c.restoreState()
c.setFont('Helvetica-Bold', 9); c.drawString(1.12*inch, 9.62*inch, 'ZERO-PERSISTENCE STAGING BOUNDARY (DMZ) DETAIL')
box(1.30*inch, 8.55*inch, 3.05*inch, 0.72*inch, ['INGRESS CIPHERTEXT BUFFER', '(Encrypted Input Tensors)'], '300')
box(4.80*inch, 8.55*inch, 2.10*inch, 0.72*inch, ['SESSION KEY ROTATION', 'TIMER'], '314')
arrow(4.80*inch, 8.91*inch, 4.35*inch, 8.91*inch)
box(1.30*inch, 7.25*inch, 5.60*inch, 0.78*inch, ['HARDWARE BOUNDARY ENCRYPTION ENGINE', '(Authenticated Cipher / Ephemeral Session Key Decryption)'], '302', lw=1.4)
arrow(2.82*inch, 8.55*inch, 2.82*inch, 8.03*inch); arrow(5.85*inch, 8.55*inch, 5.85*inch, 8.03*inch)
box(1.30*inch, 5.85*inch, 2.60*inch, 0.85*inch, ['ONE-WAY WIPE-TO-', 'PLACEHOLDER RELAY', '(Forward Pointer + Overwrite)'], '304')
box(4.30*inch, 5.85*inch, 2.60*inch, 0.85*inch, ['DETERMINISTIC MEMORY', 'ZEROIZATION ENGINE', '(Zero Scrub + Readback Check)'], '306')
arrow(2.60*inch, 7.25*inch, 2.60*inch, 6.70*inch); arrow(3.90*inch, 6.27*inch, 4.30*inch, 6.27*inch)
box(1.30*inch, 4.35*inch, 5.60*inch, 0.85*inch, ['ISOLATED MATCHING ZONE', '(Integrity Tag & Execution Permit Verification Before Dispatch)'], '308', lw=1.4)
arrow(2.60*inch, 5.85*inch, 2.60*inch, 5.20*inch); arrow(5.60*inch, 5.85*inch, 5.60*inch, 5.20*inch)
box(1.30*inch, 2.85*inch, 5.60*inch, 0.80*inch, ['EGRESS CIPHERTEXT BUFFER', '(Authenticated Encrypted Output Release to Host)'], '310')
arrow(4.10*inch, 4.35*inch, 4.10*inch, 3.65*inch)
box(1.95*inch, 1.45*inch, 4.20*inch, 0.78*inch, ['ERASURE PROOF REGISTER', '(Monotonic Hardware Completion Counter for Verified Wipe)'], '312')
c.line(6.90*inch, 6.10*inch, 7.15*inch, 6.10*inch); c.line(7.15*inch, 6.10*inch, 7.15*inch, 1.84*inch); arrow(7.15*inch, 1.84*inch, 6.15*inch, 1.84*inch)
c.showPage()

# SHEET 4: FIG. 4
sheet_header(4, 8, 'FIG. 4')
box(1.15*inch, 8.65*inch, 2.65*inch, 0.78*inch, ['OWNER AUTHORIZATION', 'AUTHORITY', '(Signed Capability Tokens)'], '400')
box(4.35*inch, 8.65*inch, 2.65*inch, 0.78*inch, ['HARDWARE IDENTITY ROOT', '(OTP Fuse Per-Unit ID)'], '402')
box(1.85*inch, 7.20*inch, 4.50*inch, 0.82*inch, ['ENTITLEMENT VERIFICATION ENGINE', '(Asymmetric Signature Check Against Identity Root)'], '404', lw=1.4)
arrow(2.47*inch, 8.65*inch, 3.20*inch, 8.02*inch); arrow(5.67*inch, 8.65*inch, 5.00*inch, 8.02*inch)
box(1.00*inch, 5.30*inch, 1.82*inch, 1.05*inch, ['ENTRY-TIER', 'CAPABILITY GATE', '(Edge/Mobile', 'Baseline)'], '406')
box(3.15*inch, 5.30*inch, 1.82*inch, 1.05*inch, ['MID-TIER', 'CAPABILITY GATE', '(Hybrid Dual-Path', '& Dock)'], '408')
box(5.30*inch, 5.30*inch, 1.82*inch, 1.05*inch, ['TOP-TIER', 'CAPABILITY GATE', '(Rack Fabric &', 'Optical Pool)'], '410')
arrow(2.80*inch, 7.20*inch, 1.91*inch, 6.35*inch); arrow(4.10*inch, 7.20*inch, 4.06*inch, 6.35*inch); arrow(5.40*inch, 7.20*inch, 6.21*inch, 6.35*inch)
box(1.40*inch, 3.30*inch, 5.30*inch, 1.05*inch, ['PER-UNIT CRYPTOGRAPHIC KEYED BOXES', '(Segmented Volatile Key-RAM Cells Per Functional Block & Tier)'], '412', lw=1.4)
arrow(1.91*inch, 5.30*inch, 2.30*inch, 4.35*inch); arrow(4.06*inch, 5.30*inch, 4.06*inch, 4.35*inch); arrow(6.21*inch, 5.30*inch, 5.85*inch, 4.35*inch)
box(1.90*inch, 1.50*inch, 4.30*inch, 0.90*inch, ['FAIL-CLOSED DEFAULT LOCK', '(Hardware Pull-Down Interlock on Reset or Failed Check)'], '414', dash=True, lw=1.3)
arrow(4.05*inch, 2.40*inch, 4.05*inch, 3.30*inch)
c.showPage()

# SHEET 5: FIG. 5
sheet_header(5, 8, 'FIG. 5')
box(1.10*inch, 8.35*inch, 2.60*inch, 0.92*inch, ['INDEPENDENT BUILDER', 'SUBSYSTEM', '(Schedule Construction Only;', 'No Self-Approval)'], '500')
box(4.45*inch, 8.35*inch, 2.60*inch, 0.92*inch, ['INDEPENDENT CHECKER', 'SUBSYSTEM', '(Bounds, Hash & Policy', 'Verification Partition)'], '502')
arrow(3.70*inch, 8.81*inch, 4.45*inch, 8.81*inch)
box(1.10*inch, 6.65*inch, 2.60*inch, 0.85*inch, ['POLICY RULE STORE', '(Signed Immutable Bounds', '& Quarantine Rules)'], '510')
box(4.45*inch, 6.65*inch, 2.60*inch, 0.85*inch, ['QUARANTINE HOLD GATE', '(Fail-Closed Command', 'Queue Interrupter)'], '504', lw=1.5)
arrow(2.40*inch, 7.50*inch, 5.20*inch, 8.35*inch); arrow(5.75*inch, 8.35*inch, 5.75*inch, 7.50*inch)
box(1.10*inch, 4.85*inch, 2.60*inch, 0.90*inch, ['TWO-WAY VERIFICATION', 'HANDSHAKE UNIT', '(Mutual Nonce Challenge-', 'Response Engine)'], '506')
box(4.45*inch, 4.85*inch, 2.60*inch, 0.90*inch, ['CONTINUOUS OBSERVER', 'TELEMETRY UNIT', '(Multi-Pass Anomaly', '& Timing Monitor)'], '508')
c.line(3.70*inch, 5.15*inch, 4.02*inch, 5.15*inch); c.line(4.02*inch, 5.15*inch, 4.02*inch, 7.10*inch); arrow(4.02*inch, 7.10*inch, 4.45*inch, 7.10*inch); arrow(5.75*inch, 6.65*inch, 5.75*inch, 5.75*inch, bidir=True)
box(1.10*inch, 2.85*inch, 2.60*inch, 0.85*inch, ['OWNER EMERGENCY HALT', 'SWITCH', '(Dedicated Owner-Only', 'Hardware Interrupt)'], '512', lw=1.4)
box(4.45*inch, 2.85*inch, 2.60*inch, 0.85*inch, ['AUDIT LOG APPEND', 'BUFFER', '(Tamper-Evident Signed', 'Event Circular Log)'], '514')
c.line(3.70*inch, 3.27*inch, 4.18*inch, 3.27*inch); c.line(4.18*inch, 3.27*inch, 4.18*inch, 6.85*inch); arrow(4.18*inch, 6.85*inch, 4.45*inch, 6.85*inch); arrow(5.75*inch, 4.85*inch, 5.75*inch, 3.70*inch)
c.showPage()

# SHEET 6: FIG. 6 - CROSS-SECTIONAL PHYSICAL VIEW (600..618)
sheet_header(6, 8, 'FIG. 6')
c.setFont('Helvetica-Bold', 9.2); c.drawCentredString(W/2.0, 9.75*inch, 'MANDATORY HARDWARE TAMPER-ZEROIZING MODULE (CROSS-SECTIONAL VIEW)')
c.saveState(); c.setLineWidth(2.2); c.rect(1.30*inch, 2.40*inch, 4.95*inch, 6.50*inch, stroke=1, fill=0)
c.setLineWidth(0.45)
for yy in range(int(2.55*inch), int(8.75*inch), 12): c.line(1.35*inch, yy, 6.20*inch, yy)
c.setLineWidth(1.4); c.setDash(6, 3); c.rect(1.58*inch, 2.75*inch, 4.40*inch, 5.80*inch, stroke=1, fill=0); c.restoreState()
box(1.85*inch, 4.95*inch, 3.85*inch, 0.45*inch, ['MULTI-LAYER COMPUTE SUBSTRATE'], None, lw=1.5)
box(2.05*inch, 5.40*inch, 1.75*inch, 0.92*inch, ['PARALLEL COMPUTE', 'SILICON DIE'], None, lw=1.4)
box(4.10*inch, 5.40*inch, 1.40*inch, 0.92*inch, ['KEY-STORE', 'VAULT'], None, lw=1.4)
box(2.05*inch, 3.60*inch, 1.80*inch, 0.85*inch, ['TAMPER DETECTOR &', 'ZEROIZATION CTRL'], None, lw=1.4)
box(4.10*inch, 3.60*inch, 1.40*inch, 0.85*inch, ['BACKUP', 'ENERGY CELL'], None, lw=1.4)
box(1.85*inch, 6.80*inch, 3.85*inch, 0.48*inch, ['THERMAL CONDUCTION BASEPLATE'], None, lw=1.5)
box(1.02*inch, 4.05*inch, 0.62*inch, 0.68*inch, ['SVC', 'PORT'], None, lw=1.4)
arrow(2.92*inch, 6.32*inch, 2.92*inch, 6.80*inch, bidir=True)
arrow(3.85*inch, 4.02*inch, 4.10*inch, 4.02*inch, bidir=True)
c.line(3.85*inch, 4.30*inch, 3.96*inch, 4.30*inch); c.line(3.96*inch, 4.30*inch, 3.96*inch, 5.86*inch); arrow(3.96*inch, 5.86*inch, 4.10*inch, 5.86*inch)
def leader(x0, y0, x1, y1, num, txt):
    c.saveState(); c.setLineWidth(0.8); c.line(x0, y0, x1, y1); c.restoreState()
    c.setFont('Helvetica-Bold', 8.2); c.drawString(x1 + 4, y1 - 3, f'{num}  {txt}')
leader(6.25*inch, 8.65*inch, 6.50*inch, 8.65*inch, '600', 'Outer Shell')
leader(6.10*inch, 8.10*inch, 6.50*inch, 8.10*inch, '602', 'Potting')
leader(5.98*inch, 7.55*inch, 6.50*inch, 7.55*inch, '604', 'Tamper Mesh')
leader(5.70*inch, 7.04*inch, 6.50*inch, 7.04*inch, '618', 'Baseplate')
leader(5.50*inch, 5.86*inch, 6.50*inch, 5.86*inch, '610', 'Key Vault')
leader(5.70*inch, 5.17*inch, 6.50*inch, 5.17*inch, '606', 'Substrate')
leader(5.50*inch, 4.02*inch, 6.50*inch, 4.02*inch, '614', 'Energy Cell')
c.setFont('Helvetica-Bold', 8.2)
c.line(2.05*inch, 6.00*inch, 1.15*inch, 6.00*inch); c.line(1.15*inch, 6.00*inch, 1.15*inch, 9.22*inch); c.drawString(1.22*inch, 9.18*inch, '608  Parallel Compute Silicon Die')
c.line(2.95*inch, 3.60*inch, 2.95*inch, 1.85*inch); c.drawString(3.02*inch, 1.80*inch, '612  Tamper Detection & Zeroization Controller')
c.line(1.33*inch, 4.05*inch, 1.33*inch, 1.35*inch); c.drawString(1.40*inch, 1.30*inch, '616  Sealed Owner Service Port')
c.showPage()

# SHEET 7: FIG. 7 - EXPLODED ASSEMBLY VIEW (600..618)
sheet_header(7, 8, 'FIG. 7')
c.setFont('Helvetica-Bold', 9.2); c.drawCentredString(W/2.0, 9.70*inch, 'TAMPER-ZEROIZING COMPUTE MODULE (EXPLODED ASSEMBLY VIEW)')
layers = [
    (8.65, '600', 'RIGID OUTER SHIELD ENCLOSURE (UPPER SHELL)'),
    (7.70, '618', 'THERMAL CONDUCTION BASEPLATE / HEAT SPREADER'),
    (6.75, '604', 'ACTIVE TAMPER-SENSE MESH (UPPER & SIDE WRAP)'),
    (5.80, '602', 'CONTINUOUS POTTING ENCAPSULANT LAYER (VACUUM FILL)'),
    (4.85, '608', 'PARALLEL COMPUTE SILICON DIE + KEY-STORE VAULT (610)'),
    (3.90, '606', 'MULTI-LAYER COMPUTE SUBSTRATE (MAIN PCB)'),
    (2.95, '612', 'TAMPER DETECTOR & ZEROIZATION CTRL + BACKUP CELL (614)'),
    (2.00, '616', 'LOWER SHIELD SHELL (600) & SEALED OWNER SERVICE PORT'),
]
for idx, (yy, num, label) in enumerate(layers):
    box(1.45*inch, yy*inch, 4.75*inch, 0.56*inch, [label], num, lw=1.2)
    if idx < len(layers) - 1:
        c.saveState(); c.setDash(3, 3); c.setLineWidth(0.9)
        c.line(3.82*inch, yy*inch, 3.82*inch, (layers[idx+1][0] + 0.56)*inch); c.restoreState()
c.setFont('Helvetica-Bold', 8.3)
c.drawCentredString(W/2.0, 1.42*inch, 'Assembly Order: 606 - 608/610/612/614 - 604 - 602 (vacuum pot) - 618 - 600 + 616')
c.showPage()

# SHEET 8: FIG. 8 - MULTI-TIER DEPLOYMENT & 3-STAGE BUILD CHAIN
sheet_header(8, 8, 'FIG. 8')
c.setFont('Helvetica-Bold', 9.2); c.drawCentredString(W/2.0, 9.70*inch, 'MULTI-TIER DEPLOYMENT TOPOLOGY & THREE-STAGE BUILD CHAIN')
box(1.00*inch, 7.65*inch, 1.82*inch, 1.35*inch, ['ENTRY TIER', 'EDGE / HANDHELD', 'COMPUTE UNIT', '(Stage 1 Ready)'], '800')
box(3.15*inch, 7.65*inch, 1.82*inch, 1.35*inch, ['MID TIER', 'CONSOLE & DOCKED', 'ACCELERATOR', '(Stage 2 Hybrid)'], '802')
box(5.30*inch, 7.65*inch, 1.82*inch, 1.35*inch, ['TOP TIER', 'RACK-SCALE', 'COMPUTE NODE', '(Stage 3 Full Native)'], '804')
box(1.40*inch, 6.20*inch, 5.30*inch, 0.72*inch, ['THREE-STAGE BUILD PROGRESSION BUS', '(Stage 1 Existing Hardware - Stage 2 Hybrid Upgrade - Stage 3 Full Native)'], '812', lw=1.4)
arrow(1.91*inch, 7.65*inch, 2.30*inch, 6.92*inch, bidir=True); arrow(4.06*inch, 7.65*inch, 4.06*inch, 6.92*inch, bidir=True); arrow(6.21*inch, 7.65*inch, 5.85*inch, 6.92*inch, bidir=True)
box(1.15*inch, 4.45*inch, 2.65*inch, 1.00*inch, ['FOUR-MODE POOLED', 'MEMORY SUBSYSTEM', '(KV / Storage / Compute', '/ Mixed Modes)'], '806')
box(4.35*inch, 4.45*inch, 2.65*inch, 1.00*inch, ['OPTICAL ISOLATION &', 'LIGHT-COUPLING STAGE', '(One-Way Prism &', 'Photonic Transport)'], '808')
arrow(2.85*inch, 6.20*inch, 2.47*inch, 5.45*inch, bidir=True); arrow(5.35*inch, 6.20*inch, 5.67*inch, 5.45*inch, bidir=True)
box(1.60*inch, 2.55*inch, 4.90*inch, 0.95*inch, ['THERMAL AND POWER CO-SCHEDULER LINK', '(Burst Alignment with Facility Cooling & Hybrid Energy Storage)'], '810', lw=1.3)
arrow(2.47*inch, 4.45*inch, 3.10*inch, 3.50*inch, bidir=True); arrow(5.67*inch, 4.45*inch, 5.10*inch, 3.50*inch, bidir=True)
c.setFont('Helvetica', 8.0)
c.drawCentredString(W/2.0, 1.75*inch, 'All tiers integrate Mandatory Tamper-Zeroizing Hardware Module (116 / 600-618) and Zero-Persistence Staging (110 / 300-314).')
c.showPage()
c.save()

# 2. SPECIFICATION PDF
SPEC_PDF = os.path.join(OUT, f'{DOCKET}-specification.pdf')
doc = SimpleDocTemplate(SPEC_PDF, pagesize=letter, leftMargin=1.0*inch, rightMargin=0.85*inch, topMargin=0.85*inch, bottomMargin=0.85*inch)
styles = getSampleStyleSheet()
s_title = ParagraphStyle('T', parent=styles['Title'], fontSize=13.0, leading=16.5, spaceAfter=10, alignment=1, fontName='Helvetica-Bold')
s_h1 = ParagraphStyle('H1', parent=styles['Heading1'], fontSize=11.2, leading=14.5, spaceBefore=11, spaceAfter=5, fontName='Helvetica-Bold')
s_body = ParagraphStyle('B', parent=styles['Normal'], fontSize=9.4, leading=13.2, spaceAfter=5.5, fontName='Helvetica')
s_cell = ParagraphStyle('C', parent=styles['Normal'], fontSize=7.4, leading=9.6, fontName='Helvetica')
s_cell_b = ParagraphStyle('CB', parent=styles['Normal'], fontSize=7.5, leading=9.6, fontName='Helvetica-Bold')

def p(text, st=s_body):
    safe = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    safe = safe.replace('&lt;b&gt;', '<b>').replace('&lt;/b&gt;', '</b>')
    return Paragraph(safe, st)

def add_page_number(canv, doc_obj):
    canv.saveState(); canv.setFont('Helvetica', 8.5)
    canv.drawString(1.0*inch, H - 0.50*inch, f'Attorney Docket No.: {DOCKET}')
    canv.drawRightString(W - 0.85*inch, H - 0.50*inch, f'Page {doc_obj.page}')
    canv.restoreState()

story = [
    p('PROVISIONAL PATENT APPLICATION SPECIFICATION', s_h1),
    p(TITLE, s_title),
    Spacer(1, 5),
    p(f'<b>Sole Inventor:</b> {INVENTOR} (California, United States of America)'),
    p(f'<b>Customer Number:</b> {CUSTOMER_NO} | <b>Attorney Docket Number:</b> {DOCKET} | <b>Entity Status:</b> Micro Entity (Gross Income Basis)'),
    p('<b>Filing Note:</b> Provisional application filed under 35 U.S.C. 111(b). No claims are included in this provisional specification; full enabling disclosure, product scaling tiers, three-stage build chain, drawings, bi-directionally matched bill of parts, and step-by-step assembly sequence are provided herein.'),
    Spacer(1, 6),
    p('1. FIELD OF THE INVENTION', s_h1),
    p('The present invention relates generally to parallel computing architectures, heterogeneous hardware-accelerated execution runtimes, encrypted cross-boundary memory staging, tiered hardware capability attestation, outward defensive verification control planes, and physically tamper-protected compute hardware modules with active stored-key zeroization.'),
    p('2. BRIEF BACKGROUND', s_h1),
    p('Modern parallel computing workloads rely heavily on legacy parallel compute interfaces that bind host applications to fixed driver stacks, introduce command-translation latency, and expose plaintext data across host-to-accelerator memory boundaries. Organizations migrating to higher-efficiency native parallel compute runtimes face a dual obstacle: existing applications cannot be rewritten overnight, and high-value workloads require verifiable memory zeroization, independent runtime verification, tiered deployment scaling from portable edge units to rack-scale clusters, and physical tamper protection against probing or key extraction. A unified outward-facing architecture that bridges legacy and native execution at run time while enforcing zero-persistence staging, independent checker-builder verification, and mandatory hardware tamper zeroization addresses these needs.'),
    p('3. BRIEF SUMMARY OF THE INVENTION', s_h1),
    p('Disclosed herein is a hybrid parallel compute system (100) comprising a host application layer (102), a dual-path runtime selector (104), a legacy parallel compute interface path (106), a native parallel compute runtime path (108), a zero-persistence staging boundary (110), a tiered capability unlock controller (112), an outward defensive verification interface (114), a high-speed interconnect fabric (118), and at least one mandatory tamper-zeroizing compute hardware module (116).'),
    p('At run time, the dual-path runtime selector (104) classifies incoming parallel kernel graphs and dynamically routes each kernel to the legacy parallel compute interface path (106), the native parallel compute runtime path (108), or simultaneous concurrent dual-path execution with deterministic whole-difference numerical rounding. Every host-to-module transfer traverses the zero-persistence staging boundary (110), where authenticated hardware encryption, a one-way wipe-to-placeholder relay (304), and a deterministic memory zeroization engine (306) eliminate residual plaintext across transient buffers. Hardware capabilities unlock progressively across Entry (406), Mid (408), and Top (410) tiers using owner-signed tokens validated against a hardware identity root (402) and stored in per-unit cryptographic keyed boxes (412) behind a fail-closed default lock (414).'),
    p('An outward defensive verification interface (114) separates an independent builder subsystem (500) from an independent checker subsystem (502) governing a fail-closed quarantine hold gate (504), supported by a two-way verification handshake unit (506), a continuous observer telemetry unit (508), a policy rule store (510), an owner emergency halt switch (512), and a tamper-evident audit log append buffer (514). Every critical compute unit is housed in a tamper-zeroizing compute hardware module (116) combining a rigid outer shield enclosure (600), continuous potting encapsulant (602), an active tamper-sense mesh (604), a volatile cryptographic key-store vault (610), a tamper detection and zeroization controller (612), a backup retention energy cell (614), a thermal conduction baseplate (618), and a sealed owner service port (616).'),
    p('4. PRODUCT AND SCALING TIERS (ENTRY, MID, AND TOP TIERS)', s_h1),
    p('All embodiments scale cleanly across three hardware-enforced product tiers unlocked via the tiered capability unlock controller (112):'),
    p('<b>Entry Tier (Edge and Handheld Compute Unit 800):</b> Configured via entry-tier capability gate (406). Targets portable, battery-powered, or compact edge enclosures operating within a 15 W to 25 W [NOMINAL] sustained thermal envelope. Supports Stage 1 legacy compatibility and native single-module scheduling, zero-persistence staging boundary (110), outward defensive checker-builder verification (114), and mandatory tamper-zeroizing hardware encapsulation (116). Modeled effective work-per-watt multiplier versus conventional legacy air-cooled baseline: 1.636576153846154x [MODELED, worst/entry tier after 6.0% potting and staging overhead].'),
    p('<b>Mid Tier (Console and Docked Accelerator Unit 802):</b> Configured via mid-tier capability gate (408). Targets living-room consoles, desktop workstations, and docked portable units operating within a 45 W to 120 W [NOMINAL] thermal envelope. Unlocks concurrent dual-path legacy-plus-native hybrid execution via synchronizer (210), elevated interconnect fabric (118) bandwidth, and docked display-pipeline acceleration. Modeled effective work-per-watt multiplier versus conventional baseline: 2.145594012474012x [MODELED, middle tier after 4.0% overhead].'),
    p('<b>Top Tier (Rack-Scale Compute Node 804):</b> Configured via top-tier capability gate (410). Targets enterprise and data-center clusters integrating multiple tamper-zeroizing modules (116) with a four-mode pooled memory subsystem (806), an optical isolation and light-coupling stage (808), and a thermal and power co-scheduler link (810). Modeled effective node compute-feed throughput strictly bounded below a 3.20 TB/s [ASSUMED] physical store-feed door: 2.304 TB/s (worst), 2.7144 TB/s (middle), and 3.0351 TB/s (best) [MODELED, zero invented bandwidth]. Modeled end-to-end work-per-watt multiplier at top tier: 2.6262562499999995x [MODELED, after 2.5% overhead].'),
    p('5. THREE-STAGE BUILD CHAIN (EXISTING EQUIPMENT TO FULL NATIVE)', s_h1),
    p('The three-stage build progression bus (812) enables deployment today and incremental hardware migration without rewriting host applications:'),
    p('<b>Stage 1 - Commercial Off-the-Shelf Existing Equipment (Works Today):</b> Deploys the dual-path runtime selector (104), legacy translation adapter (206), software-assisted zero-persistence staging boundary (110) with explicit buffer zeroization, separate checker (502) and builder (500) partitions, and an add-on potted hardware key-store module (116) coupled over a standard high-speed parallel expansion bus (118) on existing workstation or server accelerators.'),
    p('<b>Stage 2 - Intermediate Hybrid Upgrade:</b> Integrates dedicated hardware boundary encryption (302), hardware one-way wipe-to-placeholder relay (304), hardware deterministic memory zeroization engine (306), per-unit cryptographic keyed boxes (412), and coupling to a four-mode pooled memory subsystem (806) and docked mid-tier expansion chassis (802).'),
    p('<b>Stage 3 - Full Native Sovereign Architecture (Best Mode):</b> Integrates native parallel compute silicon dies (608), direct native intermediate representation optimization (208), full optical isolation and light-coupling stage (808), thermal and power co-scheduler link (810), and fully potted tamper-zeroizing modules (600-618) across rack-scale nodes (804).'),
    p('6. BRIEF DESCRIPTION OF THE DRAWINGS', s_h1),
    p('<b>FIG. 1</b> (Sheet 1 of 8) is a top-level system block diagram of the hybrid parallel compute system (100) showing elements (102) through (118).'),
    p('<b>FIG. 2</b> (Sheet 2 of 8) is a functional flowchart of the dual-path runtime selector (104) showing elements (200) through (214).'),
    p('<b>FIG. 3</b> (Sheet 3 of 8) is a block diagram of the zero-persistence staging boundary (110) showing elements (300) through (314).'),
    p('<b>FIG. 4</b> (Sheet 4 of 8) is a block diagram of the tiered capability unlock architecture showing elements (400) through (414).'),
    p('<b>FIG. 5</b> (Sheet 5 of 8) is a block diagram of the outward defensive verification interface (114) showing elements (500) through (514).'),
    p('<b>FIG. 6</b> (Sheet 6 of 8) is a cross-sectional physical view of the mandatory tamper-zeroizing compute hardware module (116) showing elements (600) through (618).'),
    p('<b>FIG. 7</b> (Sheet 7 of 8) is an exploded mechanical assembly view of the tamper-zeroizing compute hardware module (116) showing the vertical stacking sequence of elements (600) through (618).'),
    p('<b>FIG. 8</b> (Sheet 8 of 8) is a system deployment topology diagram showing elements (800) through (812).'),
    p('7. DETAILED DESCRIPTION OF THE EMBODIMENTS', s_h1),
    p('<b>7.1 Dual-Path Runtime Selection and Hybrid Execution (FIG. 1 and FIG. 2):</b> When the host application layer (102) submits a parallel compute workload, descriptors enter the workload ingestion queue (200) over a lock-free ring buffer. The kernel compatibility classifier (202) inspects each kernel graph for operator scope, numerical precision requirements, memory footprint, and deadline constraints. The mode selection gate (204) preserves all execution modes as selectable options without dropping either side of any legacy-versus-native choice: (a) legacy-only mode via legacy translation adapter (206) along the legacy parallel compute interface path (106); (b) native-only mode via native intermediate representation optimizer (208) along the native parallel compute runtime path (108); or (c) concurrent dual-path hybrid mode in which legacy and native sub-graphs run in parallel and converge at the concurrent dual-path synchronizer (210). Before returning tensors over the verified result return channel (214), the deterministic numerical rounding unit (212) applies whole-difference rounding bounds so that outputs remain numerically consistent regardless of which execution path was selected. Modeled kernel throughput ratio versus a legacy-only interface path after encrypted staging and deterministic wipe overhead is 1.1392x (worst), 1.4985000000000002x (middle), and 1.9482x (best) [MODELED].'),
    p('<b>7.2 Zero-Persistence Staging Boundary and Deterministic Erasure (FIG. 3):</b> To prevent plaintext kernel payloads or intermediate state from persisting in untrusted host memory, all payloads enter the zero-persistence staging boundary (110) through the ingress ciphertext buffer (300). The hardware boundary encryption engine (302) decrypts and verifies authentication tags using ephemeral session keys refreshed by the session key rotation timer (314). Once authenticated, the one-way wipe-to-placeholder relay (304) forwards validated payload pointers into the isolated matching zone (308) while immediately invoking the deterministic memory zeroization engine (306) to overwrite every consumed ingress slot with deterministic zero-and-placeholder patterns and verify erasure via hardware readback. Completed erasure cycles increment the monotonic erasure proof register (312). Outputs exit exclusively through the egress ciphertext buffer (310). Modeled zero-persistence containment fraction against cross-boundary state recovery is 0.999952 (worst), 0.99999296 (middle), and 0.9999994 (best) [MODELED, strictly sub-unity].'),
    p('<b>7.3 Tiered Capability Unlock and Per-Unit Keyed Boxes (FIG. 4):</b> At power-on or hardware reset, the fail-closed default lock (414) holds all elevated capability gates disabled. The entitlement verification engine (404) reads the immutable per-unit identifier from the hardware identity root (402) and validates cryptographically signed capability tokens issued by the owner authorization authority (400). Upon successful verification, the engine releases the corresponding hardware privilege mask for the entry-tier capability gate (406), mid-tier capability gate (408), or top-tier capability gate (410), exposing only the authorized subset of per-unit cryptographic keyed boxes (412). Each keyed box holds isolated volatile keys bound to a specific functional unit, preventing lateral key reuse across modules.'),
    p('<b>7.4 Outward Defensive Verification Interface (FIG. 5):</b> Defensive control is enforced architecturally by strict separation of duties. The independent builder subsystem (500) constructs kernel schedules and dispatch descriptors but holds zero authority to release them to execution hardware. The independent checker subsystem (502) audits every schedule against immutable constraints stored in the policy rule store (510) and controls the fail-closed quarantine hold gate (504). Prior to dispatch, the two-way verification handshake unit (506) completes a mutual nonce challenge-response between host and hardware module. During execution, the continuous observer telemetry unit (508) evaluates timing, memory-access, and thermal telemetry across repeated passes, logging signed event hashes into the audit log append buffer (514) and triggering quarantine hold gate (504) if an anomaly exceeds policy bounds. At any instant, the owner emergency halt switch (512) asserts a dedicated hardware interrupt that suspends all compute dispatch independently of host software.'),
    p('<b>7.5 Mandatory Hardware Tamper Protection (FIG. 6 and FIG. 7):</b> Physical tamper protection is a required core element of every hardware embodiment and is never optional. The multi-layer compute substrate (606), parallel compute silicon die (608), volatile cryptographic key-store vault (610), tamper detection and zeroization controller (612), and backup retention energy cell (614) are enclosed within a six-sided active tamper-sense mesh (604) having trace width and spacing of 0.10 mm to 0.25 mm [NOMINAL]. The entire sub-assembly is vacuum-potted in an opaque silica-filled epoxy or urethane continuous potting encapsulant (602) of Shore D hardness 75 to 90 [NOMINAL] and housed inside a rigid outer shield enclosure (600) machined from 2.0 mm to 4.0 mm [NOMINAL] aluminum alloy or stainless steel. A copper or aluminum-silicon-carbide thermal conduction baseplate (618) extracts heat from the compute die (608) through a controlled thermal interface while preserving continuous tamper-mesh layout. If the tamper detection and zeroization controller (612) detects an open circuit, short circuit, resistance drift exceeding 5% [NOMINAL], abnormal enclosure opening, out-of-range temperature (below -40 C or above 105 C [NOMINAL]), or voltage glitching, it immediately asserts an active hardware zeroization pulse powered by the backup retention energy cell (614) to overwrite and crowbar-discharge the volatile cryptographic key-store vault (610) in under 10 microseconds [NOMINAL]. After a zeroization event, only an authenticated owner connecting to the physically shrouded sealed owner service port (616) can inspect diagnostics and provision fresh keys.'),
    p('<b>7.6 Multi-Tier Integration and Best Mode (FIG. 8):</b> In the best mode known to the inventor, Stage 3 top-tier rack-scale compute nodes (804) pair native parallel compute silicon dies (608) inside potted tamper-zeroizing modules (116) with the four-mode pooled memory subsystem (806), optical isolation and light-coupling stage (808), and thermal and power co-scheduler link (810) over the three-stage build progression bus (812). Alternative embodiments support Stage 1 off-the-shelf accelerators and Stage 2 mid-tier docked consoles (802) or entry-tier handhelds (800). Core required parts across all embodiments are elements (104), (110), (114), and mandatory tamper-zeroizing hardware module (116 / 600-618). Optional selectable add-ons include optical coupling stage (808), four-mode memory pool (806), and facility thermal-power co-scheduler link (810).'),
    PageBreak(),
    p('8. COMPLETE BILL OF PARTS AND REFERENCE-NUMERAL TABLE', s_h1),
    p('Every reference numeral in the table below matches the specification prose and FIGS. 1 through 8 bi-directionally with zero unreferenced or duplicate numerals.'),
]
bop_rows = [[p(h, s_cell_b) for h in ['Ref. No.', 'Part Name', 'Function', 'Material / Generic Type', 'Qty / Placement']]]
for num, name, fn, mat, qty in PARTS:
    bop_rows.append([p(num, s_cell_b), p(name, s_cell), p(fn, s_cell), p(mat, s_cell), p(qty, s_cell)])
bop_tbl = Table(bop_rows, colWidths=[0.50*inch, 1.45*inch, 2.30*inch, 1.45*inch, 0.95*inch], repeatRows=1)
bop_tbl.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#E5E7EB')),
    ('GRID', (0, 0), (-1, -1), 0.4, colors.black),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('LEFTPADDING', (0, 0), (-1, -1), 3), ('RIGHTPADDING', (0, 0), (-1, -1), 3),
    ('TOPPADDING', (0, 0), (-1, -1), 2.4), ('BOTTOMPADDING', (0, 0), (-1, -1), 2.4),
]))
story.append(bop_tbl)
story += [
    PageBreak(),
    p('9. STEP-BY-STEP PHYSICAL ASSEMBLY, MANUFACTURING, AND COMMISSIONING SEQUENCE', s_h1),
    p('A person of ordinary skill in the art can fabricate, assemble, test, and commission each tamper-zeroizing compute hardware module (116) and integrated hybrid parallel compute system (100) by following Steps 1 through 10 in order:'),
    p('<b>Step 1 - Enclosure and Substrate Preparation:</b> Machine the upper and lower halves of the rigid outer shield enclosure (600) with recessed gasket grooves and a shrouded cutout for the sealed owner service port (616). Fabricate the multi-layer compute substrate (606) using high-Tg fiberglass-epoxy with impedance-controlled differential pairs for the high-speed interconnect fabric (118) and isolated power islands for the volatile cryptographic key-store vault (610) and tamper detection and zeroization controller (612).'),
    p('<b>Step 2 - Surface-Mount Component Placement and Reflow:</b> Populate and solder the parallel compute silicon die (608), hardware boundary encryption engine (302), deterministic memory zeroization engine (306), hardware identity root (402), volatile cryptographic key-store vault (610), tamper detection and zeroization controller (612), and backup retention energy cell (614) holders onto substrate (606). Verify solder joints by automated optical and X-ray inspection.'),
    p('<b>Step 3 - Thermal Baseplate Coupling:</b> Apply thermally conductive interface material (1.0 W/m-K to 8.0 W/m-K [NOMINAL]) between the top surface of parallel compute silicon die (608) and the thermal conduction baseplate (618). Torque mounting fasteners evenly to 0.4 N-m to 0.6 N-m [NOMINAL] to maintain flatness within 0.05 mm [NOMINAL].'),
    p('<b>Step 4 - Interconnect and Optical/Sensor Attachment:</b> Terminate the high-speed interconnect fabric (118) connector, owner emergency halt switch (512) interrupt header, sealed owner service port (616) recessed wired serial data port, and, for Top-Tier Stage 3 assemblies, the optical isolation and light-coupling stage (808) passive prism ferrule.'),
    p('<b>Step 5 - Pre-Potting Functional and Zeroization Bench Test:</b> Power the open substrate assembly on a cleanroom test fixture. Verify dual-path runtime selector (104) dispatch across legacy (106) and native (108) paths, confirm deterministic memory zeroization engine (306) readback erasure and erasure proof register (312) increments, and inject a simulated tamper fault to confirm key-store vault (610) zeroization completes in under 10 microseconds [NOMINAL].'),
    p('<b>Step 6 - Active Tamper-Sense Mesh Wrapping:</b> Install backup retention energy cell (614). Wrap the six-sided active tamper-sense mesh (604) around substrate (606), compute die (608), key-store vault (610), and controller (612), soldering mesh termination pads directly to the tamper sense inputs of controller (612). Verify baseline mesh resistance and continuity.'),
    p('<b>Step 7 - Vacuum Potting Encapsulation:</b> Place the mesh-wrapped assembly inside the lower half of rigid outer shield enclosure (600) with temporary silicone masks over the external mating faces of thermal baseplate (618), interconnect connector (118), and sealed owner service port (616). Degas opaque silica-filled thermoset continuous potting encapsulant (602) under vacuum (1 kPa to 5 kPa [NOMINAL]), pour until all internal voids are filled, and cure at 60 C to 85 C [NOMINAL] for 4 to 8 hours [NOMINAL].'),
    p('<b>Step 8 - Final Mechanical Sealing:</b> Remove temporary masks, install conductive environmental gaskets, mate the upper half of rigid outer shield enclosure (600), fasten perimeter tamper-resistant screws, and apply a serialized tamper-evident seal over sealed owner service port (616).'),
    p('<b>Step 9 - Burn-In and Environmental Verification:</b> Execute a 24-hour thermal-cycling burn-in (-10 C to +70 C [NOMINAL]) while monitoring continuous observer telemetry unit (508), verifying zero false tamper triggers, confirming fail-closed default lock (414) engagement across power cycles, and confirming separate builder (500) and checker (502) quarantine hold gate (504) operation.'),
    p('<b>Step 10 - Commissioning and Owner Service-Port Key Provisioning:</b> Connect the authenticated owner provisioning fixture to sealed owner service port (616). Burn the immutable per-unit identifier into hardware identity root (402), load initial signed operational rules into policy rule store (510), provision per-unit cryptographic keyed boxes (412) into volatile key-store vault (610), and install the signed owner capability token from owner authorization authority (400) for the target Entry (406), Mid (408), or Top (410) tier. Disconnect the fixture and reseal port (616). The same step sequence supports owner re-keying after any field zeroization event.'),
]
doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)

# 3. UNSIGNED PRE-FILLED PTO/SB/15A
SB_SRC = '/workspace/legal/legacy-topic-bundles-2026-12-17/MYSTERIUM-LEG-001-optics-photonic-relays-and-isolation/PTO-SB-15A-Micro-Entity.pdf'
SB_OUT = os.path.join(OUT, 'PTO-SB-15A-Micro-Entity.pdf')
reader = PdfReader(SB_SRC); writer = PdfWriter(); writer.append(reader)
for page in writer.pages:
    writer.update_page_form_field_values(page, {'First Named Inventor': INVENTOR, 'Title of Invention': TITLE, 'Name': INVENTOR, 'Signature': '', 'Date': ''})
with open(SB_OUT, 'wb') as f: writer.write(f)

# 4. PRIVATE DRAFT CLAIMS
claims_md = '''# PRIVATE DRAFT CLAIMS FOR PATENT COUNSEL ONLY - MYSTERIUM-SYL-GPU-001

DO NOT UPLOAD THIS FILE WITH THE PROVISIONAL APPLICATION.
Saved privately per inventor instruction (Dec 16, 2026): claims are not filed with USPTO provisionals; they are maintained privately for patent counsel and future nonprovisional conversion.
Every element recited below is enabled in MYSTERIUM-SYL-GPU-001-specification.pdf and illustrated in MYSTERIUM-SYL-GPU-001-drawings.pdf.

## Independent Claims

**Claim 1 (System).** A hybrid parallel compute system (100) comprising:
- a dual-path runtime selector (104) receiving parallel kernel graphs from a host application layer (102) and dynamically routing execution among a legacy parallel compute interface path (106), a native parallel compute runtime path (108), and a concurrent dual-path hybrid mode synchronized by a concurrent dual-path synchronizer (210) and a deterministic numerical rounding unit (212);
- a zero-persistence staging boundary (110) comprising an ingress ciphertext buffer (300), a hardware boundary encryption engine (302), a one-way wipe-to-placeholder relay (304), a deterministic memory zeroization engine (306), an isolated matching zone (308), an egress ciphertext buffer (310), and a monotonic erasure proof register (312);
- a tiered capability unlock controller (112) comprising a hardware identity root (402), an entitlement verification engine (404), Entry (406), Mid (408), and Top (410) capability gates, per-unit cryptographic keyed boxes (412), and a fail-closed default lock (414);
- an outward defensive verification interface (114) comprising an independent builder subsystem (500) without self-approval authority, an independent checker subsystem (502) controlling a fail-closed quarantine hold gate (504), a two-way verification handshake unit (506), a continuous observer telemetry unit (508), a policy rule store (510), an owner emergency halt switch (512), and an audit log append buffer (514); and
- a mandatory tamper-zeroizing compute hardware module (116) comprising a rigid outer shield enclosure (600), continuous opaque potting encapsulant (602), a six-sided active tamper-sense mesh (604) surrounding a multi-layer compute substrate (606) and parallel compute silicon die (608), a volatile cryptographic key-store vault (610), a tamper detection and zeroization controller (612) powered by a backup retention energy cell (614) to zeroize stored keys on tamper detection, a thermal conduction baseplate (618), and a sealed owner service port (616).

**Claim 2 (Method).** A method of executing parallel compute workloads comprising: ingesting kernel graphs into a workload ingestion queue (200); classifying compatibility via a kernel compatibility classifier (202); selecting legacy-only, native-only, or concurrent dual-path hybrid execution via a mode selection gate (204); building schedules in an independent builder subsystem (500) and auditing them in an independent checker subsystem (502) before releasing a quarantine hold gate (504); staging encrypted payloads across a zero-persistence staging boundary (110) through a one-way wipe-to-placeholder relay (304) with verified zeroization logged in an erasure proof register (312); executing on a tamper-potted parallel compute silicon die (608) with active key-zeroization monitoring (612); and returning results through a deterministic numerical rounding unit (212).

**Claim 3 (Apparatus - Mandatory Tamper-Zeroizing Compute Module).** A tamper-protected compute module (116) comprising a rigid outer shield enclosure (600), a thermal conduction baseplate (618), a multi-layer compute substrate (606) carrying a parallel compute silicon die (608), a hardware identity root (402), a volatile cryptographic key-store vault (610) holding per-unit cryptographic keyed boxes (412), a backup retention energy cell (614), a tamper detection and zeroization controller (612), a six-sided active tamper-sense mesh (604), continuous opaque potting encapsulant (602) filling internal voids, and a physically shrouded sealed owner service port (616) for authenticated owner re-keying.

## Dependent Claims
**Claim 4.** The system of Claim 1, wherein the deterministic memory zeroization engine (306) performs hardware readback verification before incrementing the erasure proof register (312) and rotating ephemeral session keys via a session key rotation timer (314).
**Claim 5.** The system of Claim 1, wherein the tamper detection and zeroization controller (612) discharges the volatile cryptographic key-store vault (610) in under 10 microseconds upon detecting mesh open/short, resistance drift over 5%, enclosure opening, temperature excursion, or voltage glitching, even without external power.
**Claim 6.** The system of Claim 1, scaling across an Entry-Tier edge or handheld unit (800), a Mid-Tier console or docked accelerator unit (802), and a Top-Tier rack-scale compute node (804) over a three-stage build progression bus (812).
**Claim 7.** The system of Claim 6, wherein the Top-Tier rack-scale compute node (804) couples to a four-mode pooled memory subsystem (806), an optical isolation and light-coupling stage (808), and a thermal and power co-scheduler link (810).
**Claim 8.** The system of Claim 1, wherein the outward defensive verification interface (114) appends signed hashes of verification passes, quarantine events, and owner emergency halt switch (512) assertions to an audit log append buffer (514).
**Claim 9.** The method of Claim 2, further comprising executing a mutual nonce exchange in a two-way verification handshake unit (506) prior to releasing workloads from the quarantine hold gate (504).
**Claim 10.** The apparatus of Claim 3, wherein the continuous potting encapsulant (602) is vacuum-degassed silica-filled thermoset resin of Shore D hardness 75 to 90 and the active tamper-sense mesh (604) has trace width and spacing of 0.10 mm to 0.25 mm.
'''
open(os.path.join(PRIV, 'DRAFT-CLAIMS-PRIVATE.md'), 'w', encoding='utf-8').write(claims_md)

# 5. REAL PRIOR-ART SCREEN
prior_art_md = '''# REAL PRIOR-ART SCREEN (PRIVATE FOR PATENT COUNSEL ONLY) - MYSTERIUM-SYL-GPU-001

Date: Thursday, December 17, 2026 (America/Los_Angeles)
DO NOT UPLOAD THIS FILE WITH THE PROVISIONAL APPLICATION (Checklist Items 13a and 16).
Prepared via live Google Patents search on December 17, 2026 across all four technical pillars of MYSTERIUM-SYL-GPU-001.

## Pillar 1 - Legacy-to-Native Parallel Compute API Translation & Dynamic Dispatch
1. **US8584106B2** - Systems and methods for compiling an application for a parallel-processing computer system (https://patents.google.com/patent/US8584106, pub. 2013-11-12). Discloses runtime execution scheduler dispatching compiled programs across heterogeneous executors. Distinction: lacks simultaneous concurrent legacy-plus-native dual-path execution with deterministic whole-difference rounding (212), zero-persistence wipe-to-placeholder staging (110/304), and mandatory potted tamper-zeroizing hardware (116).
2. **US10942716B1** - Dynamic computational acceleration using a heterogeneous hardware infrastructure (https://patents.google.com/patent/US10942716B1/en). Discloses converting platform-independent instructions to target-specific code. Distinction: lacks independent builder (500) / checker (502) separation over a fail-closed quarantine hold gate (504), per-unit cryptographic keyed boxes (412), and physical potting-plus-zeroization hardware.
3. **US20260259716A1** - Dynamic compiler techniques (https://patents.google.com/patent/US20260259716A1/en). Discloses runtime JIT compilation and automatic fallback. Distinction: does not combine simultaneous dual-path synchronization (210) with hardware-enforced ephemeral staging erasure proofs (312) and tiered owner-signed hardware unlock gates (406-410).

## Pillar 2 - Confidential GPU Execution, Encrypted Staging & Zero-Persistence Memory Wipe
4. **US20230297696A1** - Confidential computing using parallel processors with code and data protection (https://patents.google.com/patent/US20230297696A1/en). Discloses encrypted VM TEE accessing a parallel processor via encrypted staging buffers. Distinction: relies on hypervisor/VM TEE orchestration without a hardware one-way wipe-to-placeholder relay (304) paired with a dual-path legacy/native selector (104), builder/checker quarantine gating (500-504), and physical potting+mesh zeroization (600-618).
5. **US20260228352A1** - Ephemeral Virtualized Execution and Memory Confinement Platform for CPU/GPU Data Zeroization and Immutable Proof-of-Erasure (https://patents.google.com/patent/US20260228352A1/en). Discloses ephemeral virtualized CPU/GPU confinement with teardown zeroization and proof-of-erasure. Distinction: closest single-pillar reference on zeroization; nonprovisional claims should anchor on the integrated combination of hardware one-way wipe-to-placeholder relay (304) + isolated matching zone (308) + concurrent legacy/native dual-path selector (104/210) + fail-closed Entry/Mid/Top per-unit keyed boxes (406-414) + physical potting/mesh zeroization (600-618).
6. **US20200257794A1** - Graphics processing unit accelerated trusted execution environment (https://patents.google.com/patent/US20200257794A1/en). Discloses GPU-accelerated TEE. Distinction: lacks dual-path legacy-to-native runtime selection with whole-difference rounding, independent checker-builder quarantine hold gating, and physical potting with owner-only service-port re-keying (616).

## Pillar 3 - Hardware Tamper Potting & Stored-Key Zeroization
7. **US10007811B2** - Anti-tamper system (https://patents.google.com/patent/US10007811B2/en). Discloses enclosing layers, tamper sensors, crypto module, and zeroization logic. Distinction: general anti-tamper enclosure not coupled to a tiered parallel compute runtime capability unlock controller (112/412) and dual-path compute staging boundary (110).
8. **US11604901B2** - Systems and methods for using extended hardware security modules (https://patents.google.com/patent/US11604901B2/en) and **US9071446B2** - Tamper-protected hardware and method for using same (https://patents.google.com/patent/US9071446B2/en). Disclose HSM-grade physical tamper detection, potting, and key zeroization. Distinction: standalone HSMs rather than high-thermal-density parallel compute silicon dies (608) with thermal conduction baseplate (618) scaling across Entry/Mid/Top multi-tier compute units (800-804).

## Pillar 4 - Separate Verifier, Quarantine Gate & Tiered Attestation Unlock
9. **WO2015171478A1** - Attestation of a host containing a trusted execution environment (https://patents.google.com/patent/WO2015171478A1/en). Discloses remote attestation validating host TEE quotes before key release. Distinction: lacks local architectural separation between an independent kernel-schedule builder (500) and independent checker (502) controlling a hardware quarantine hold gate (504) with continuous observer telemetry (508) and a hardware owner emergency halt switch (512).
10. **US11838841B2** - System, apparatus and method for scalable internet of things (IOT) device on-boarding with quarantine capabilities (https://patents.google.com/patent/US11838841) and **US20220329585A1** - Utilizing endpoint security posture, identification, and remote attestation for restricting private application access (https://patents.google.com/patent/US20220329585A1/en). Disclose network onboarding quarantine and posture-gated access. Distinction: operate at network access layers rather than hardware command-queue quarantine inside a hybrid legacy-to-native parallel compute runtime with per-unit keyed boxes and potted key zeroization.
'''
open(os.path.join(PRIV, 'PRIOR-ART-SCREEN.md'), 'w', encoding='utf-8').write(prior_art_md)

# 6. AUTOMATED VERIFICATION SUITE
def pdf_text(path): return subprocess.check_output(['pdftotext', path, '-'], text=True)
def pdf_pages(path):
    m = re.search(r'Pages:\s+(\d+)', subprocess.check_output(['pdfinfo', path], text=True))
    return int(m.group(1)) if m else -1

spec_txt = pdf_text(SPEC_PDF); draw_txt = pdf_text(DRAW_PDF)
spec_pages = pdf_pages(SPEC_PDF); draw_pages = pdf_pages(DRAW_PDF); total_sheets = spec_pages + draw_pages
spec_no_docket = spec_txt.replace(DOCKET, ''); draw_no_docket = draw_txt.replace(DOCKET, '')

all_reg = set(PART_MAP.keys())
draw_nums = set(re.findall(r'\b([1-8]\d{2})\b', draw_no_docket))
sec8 = spec_no_docket.find('8. COMPLETE BILL OF PARTS')
sec9 = spec_no_docket.find('9. STEP-BY-STEP PHYSICAL ASSEMBLY')
prose_nums = set(re.findall(r'\b([1-8]\d{2})\b', spec_no_docket[:sec8] + '\n' + spec_no_docket[sec9:])) & all_reg
bop_nums = set(re.findall(r'\b([1-8]\d{2})\b', spec_no_docket[sec8:sec9])) & all_reg
draw_in_reg = draw_nums & all_reg
missing_in_draw = sorted(all_reg - draw_in_reg)
missing_in_prose = sorted(all_reg - prose_nums)
missing_in_bop = sorted(all_reg - bop_nums)
extra_in_draw = sorted(n for n in draw_nums if n not in all_reg)

BRANDS = ['nvidia', 'cuda', 'amd', 'intel', 'rocm', 'opencl', 'vulkan', 'directx', 'pytorch', 'tensorflow', 'sony', 'microsoft', 'nintendo', 'usb', 'hdmi', 'wi-fi', 'wifi', 'bluetooth', 'pcie', 'syldrun', 'apple', 'google', 'arm']
brand_hits = [b for b in BRANDS if re.search(r'\b' + re.escape(b) + r'\b', spec_no_docket + '\n' + draw_no_docket, re.I)]
bad_chars = [nm for ch, nm in [('\u2014', 'em-dash'), ('\u2013', 'en-dash'), ('\u2192', 'unicode-arrow')] if ch in spec_txt or ch in draw_txt]
turn_tags = re.findall(r'\bt\d{3,5}[us]\b', spec_txt + '\n' + draw_txt)
pick_hits = re.findall(r'\b(?:PICK\d+|HSYLCTL1|HRECAP1|HTAMP1)\b', spec_txt + '\n' + draw_txt)
forb_hits = [w for w in ['file-ready', 'nothing is missing', 'at the ceiling', 'covered', 'cleared', 'ok'] if re.search(r'\b' + re.escape(w) + r'\b', spec_no_docket + '\n' + draw_no_docket, re.I)]

TS_CATALOG = '/workspace/legal/trade-secrets-private/TIER-CATALOG-TRADE-SECRETS-PRIVATE-2026-11-20.csv'
sealed_hits = []
if os.path.exists(TS_CATALOG):
    with open(TS_CATALOG, encoding='utf-8', errors='replace') as f:
        for row in csv.reader(f):
            if row:
                code = row[0].strip()
                if len(code) >= 5 and re.match(r'^[A-Z]{2,}-[A-Z0-9-]+$', code):
                    if re.search(r'\b' + re.escape(code) + r'\b', spec_no_docket + '\n' + draw_no_docket):
                        sealed_hits.append(code)
for s in ['TS-MC1', 'ISO3FAB', 'Switchoff', 'making-cascade', 'inflated bait', 'two-way trace', 'strike-arm']:
    if re.search(re.escape(s), spec_no_docket + '\n' + draw_no_docket, re.I):
        sealed_hits.append(s)

fc = f'''# Patent Center Filing Card - {DOCKET}

Prepared: December 17, 2026 (America/Los_Angeles). project files this submission the owner in USPTO Patent Center. Nothing has been filed, signed, paid, or submitted.

## Application Metadata
- **Title of Invention:** {TITLE}
- **Inventor:** {INVENTOR} (Sole Inventor)
- **Customer Number:** {CUSTOMER_NO}
- **Attorney Docket Number:** {DOCKET}
- **Entity Status:** Micro Entity (Gross Income Basis)

## Upload Files (Upload ONLY These 3 PDFs)
1. {DOCKET}-specification.pdf - {spec_pages} pages (Specification; zero claims)
2. {DOCKET}-drawings.pdf - {draw_pages} sheets (Drawings-only black and white line drawings, FIGS. 1-8)
3. PTO-SB-15A-Micro-Entity.pdf - Unsigned pre-filled Micro Entity Certification (project e-signs /the project/ and adds date before upload)

Do NOT upload anything from private-claims-and-counsel/.

## Sheet Count & Fee Math
- Specification pages: {spec_pages}
- Drawing sheets: {draw_pages}
- Combined total sheets: {total_sheets} (under 100-sheet limit; $0.00 size fee)
- Base Micro Entity Provisional Fee: $65.00

## Automated Compliance Verification (Dec 17, 2026)
- Reference numerals registered: {len(all_reg)}
- Bi-directional match: missing_in_draw={len(missing_in_draw)}, missing_in_bop={len(missing_in_bop)}, missing_in_prose={len(missing_in_prose)}, extra_in_draw={len(extra_in_draw)}
- Brand names in prose/drawings (Checklist 13a): {len(brand_hits)} hits
- Em-dash/en-dash/arrow hits (Checklist 14): {len(bad_chars)} hits
- Chat turn tags / internal pick codes (Checklist 15a): {len(turn_tags) + len(pick_hits)} hits
- Forbidden words hits: {len(forb_hits)} hits
- Sealed catalog check against {TS_CATALOG} (Checklist 15b): {len(sealed_hits)} hits
- Real prior-art screen (Checklist 16): private-claims-and-counsel/PRIOR-ART-SCREEN.md (10 cited patents/publications)
- Private draft claims (Checklist 9): private-claims-and-counsel/DRAFT-CLAIMS-PRIVATE.md (3 independent + 7 dependent)
'''
open(os.path.join(OUT, 'FILING-CARD.md'), 'w', encoding='utf-8').write(fc)
open(os.path.join(OUT, 'README.md'), 'w', encoding='utf-8').write(f'# {DOCKET} Provisional Patent Packet\n\nTotal Sheets: {total_sheets} ({spec_pages} spec + {draw_pages} drawings) | Micro Entity Fee: $65.00 ($0.00 size fee)\n')

subprocess.check_call(['pdftoppm', '-png', '-r', '130', DRAW_PDF, os.path.join(WORK, 'sheet')])

sha_lines = []
for rel in sorted([f'{DOCKET}-specification.pdf', f'{DOCKET}-drawings.pdf', 'PTO-SB-15A-Micro-Entity.pdf', 'FILING-CARD.md', 'README.md', 'private-claims-and-counsel/DRAFT-CLAIMS-PRIVATE.md', 'private-claims-and-counsel/PRIOR-ART-SCREEN.md']):
    h = hashlib.sha256(open(os.path.join(OUT, rel), 'rb').read()).hexdigest()
    sha_lines.append(f'{h}  {rel}')
open(os.path.join(OUT, 'SHA256SUMS.txt'), 'w', encoding='utf-8').write('\n'.join(sha_lines) + '\n')

print('PACKET_BUILD_COMPLETE')
print(f'spec_pages={spec_pages}, draw_pages={draw_pages}, total_sheets={total_sheets}')
print(f'total_parts={len(all_reg)}')
print(f'missing_in_draw={missing_in_draw}')
print(f'missing_in_prose={missing_in_prose}')
print(f'missing_in_bop={missing_in_bop}')
print(f'extra_in_draw={extra_in_draw}')
print(f'brand_hits={brand_hits}')
print(f'bad_chars={bad_chars}')
print(f'turn_tags={turn_tags}, pick_hits={pick_hits}, forb_hits={forb_hits}')
print(f'sealed_hits={sealed_hits}')
