#!/usr/bin/env python3
# Dec 11, 2026 fold-in (ACIS-144): spec additions, claim guardrails, Day-1 cleanups, card refresh, rebuilds, manifests.
import sys, os, re, json, shutil, hashlib, subprocess, importlib, datetime
B = '/workspace/legal/09-new-ideas/'
PRIV_BK = '/workspace/legal/trade-secrets-private/FOLDIN-BACKUPS-DEC11/'
sys.path.insert(0, B + 'released-four-dec10'); import build_common as bc
cfg = json.load(open(B + 'COMBINED-CLAIMS-REVIEW-DEC11/scripts/phase3-claims.json'))
ACTIVE = [k for k in cfg if k != 'JX-PPA-056']
assert len(ACTIVE) == 20
BK = 'backups/pre-dec11-foldin-20261211/'
NOW = datetime.datetime.now().strftime('%-I:%M %p')
os.makedirs(PRIV_BK, exist_ok=True)
STATE = PRIV_BK + 'foldin-state.json'
st = json.load(open(STATE)) if os.path.exists(STATE) else {}
CR = B + 'COMBINED-CLAIMS-REVIEW-DEC11/'
cbk = CR + 'backups/pre-dec11-foldin-20261211/'
if not os.path.exists(cbk):
    for f in ['scripts/phase3-claims.json', 'COMBINED-CLAIMS-MASTER-BINDER.md', 'CHECKSUMS.txt'] + ['claims-by-packet/%s.md' % k for k in cfg]:
        os.makedirs(os.path.dirname(cbk + f), exist_ok=True); shutil.copy2(CR + f, cbk + f)
    lock_later = True
FWHEAD = 'Firmware, embedded control, non-volatile memory and signed update path'
def number(add, start):
    out = []; n = start
    for ch in add.strip('\n').split('\n\n'):
        ls = ch.split('\n')
        if ls[0].startswith('###'):
            if len(ls) > 1: ls[1] = '[%04d] ' % n + ls[1]; n += 1
        elif ls[0].startswith('- '): ls = ['[%04d]' % n] + ls; n += 1
        else: ls[0] = '[%04d] ' % n + ls[0]; n += 1
        out.append('\n'.join(ls))
    return '\n\n'.join(out) + '\n\n'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def lock(p):
    for root, ds, fs in os.walk(p):
        os.chmod(root, 0o700)
        for x in fs: os.chmod(os.path.join(root, x), 0o600)
changed = st.get('changed', {k: [] for k in ACTIVE})
notes = st.get('notes', {k: [] for k in ACTIVE})
# ---------------- texts ----------------
EX = {
'JX-PPA-039': ('the control layer that routes waste heat and released energy, and the temperature sensing along the jacket', 'cell circuits opened, valves and flaps at rest'),
'JX-PPA-040': ('the shaper controllers, the lane sensors and the photodiode readouts', 'drives stopped and held'),
'JX-PPA-041': ('the pulse-and-peak selector controller and the cell monitoring', 'store contactors opened'),
'JX-PPA-042': ('the controller that picks the salt by recharge-heat temperature, and the humidity and temperature sensors', 'pumps and fans at rest, valves closed'),
'JX-PPA-043': ('any load, strain or cell-content controller fitted to the layers', 'cell circuits opened'),
'JX-PPA-044': ('the drive of the shared entry tip, the drive that tunes the gel layer, and the light detectors', 'tip drive off, light source off'),
'JX-PPA-045': ('the haul-energy dispatcher and the hub and unit controllers', 'conversion units stopped, valves closed'),
'JX-PPA-046': ('the anode-pin grid drive and the sensing electronics', 'pin drive off'),
'JX-PPA-047': ('the drop-line energy ledger and the hopper and harvester controllers', 'hopper gates closed, drives braked'),
'JX-PPA-048': ('the spin drive, the light-source controller and the optical transceivers of the modules', 'spin drive braked, light source at a low hold level'),
'JX-PPA-049': ('the unit processors, the light-source clock and the power controller', 'light source at a low safe output'),
'JX-PPA-050': ('the hall cooling, condensing-zone, pool and store controllers and the building sensors', 'pumps and fans at a fixed safe speed, valves at their fail-safe position'),
'JX-PPA-051': ('the gate controller of the gyroscopic stabilizer, the wave sensors and the damper converters', 'gyroscopic torque off, dampers passive'),
'JX-PPA-053': ('the latch-switch harvester controller and the fin-field sensors', 'latch held at its default setting'),
'JX-PPA-054': ('the readout of the hearing strips, fringe screen, reversing inlet and finger pads', 'inlet at rest, outputs withheld'),
'JX-PPA-055': ('the driver of the transparent emissive layer and the light sensors', 'emissive layer off while the passive relay keeps working'),
'JX-PPA-057': ('the detector nodes, the counter-pulse surge path and the dual-branch timing electronics', 'surge path in its passive state, nodes logging only'),
'JX-PPA-062': ('the change-detection, frame-selection and safeguard stages and the controllers of the shell of 6.15', 'visual input paused and the scene representation withheld from the control layer'),
'JX-PPA-063': ('the receive-only detector readout and the computing unit inside the enclosure', 'detector readout paused'),
'JX-PPA-064': ('the docking-bay jacks, clamps and dewatering pumps, the trim-cell valves, and the thrusters or crawler legs with their seal-force limit', 'trim-cell valves closed, thrusters stopped, clamps held'),
}
def fw(k, n):
    ex, safe = EX[k]
    if k == 'JX-PPA-063':
        readout = 'by hands-on service with the enclosure opened, so that no data path leaves the enclosure'
        upd = ' In the isolated assembly of this application an update reaches the computing unit only inward, through the one-way light entry or by hands-on service with the enclosure opened.'
    else:
        readout = 'over a wired service port or the normal data link'
        upd = ''
    return (f'### 6.{n} Firmware, embedded control, non-volatile memory and signed update path\n'
        f'Where an embodiment of this application uses electronic control, sensing or computation (here, for example, {ex}), the control functions may be carried out by firmware on one or more embedded microcontrollers, by a configuration of a field-programmable gate array (FPGA), or by an application-specific integrated circuit (ASIC) with microcode, alone or together with a general-purpose processor.\n\n'
        '- Non-volatile memory: firmware images, calibration tables, set points and logs are held in non-volatile memory such as flash, EEPROM, ferroelectric RAM, one-time-programmable memory or mask ROM; a small boot stage held in read-only memory starts first and is not rewritten in the field.\n'
        '- Signed update path: a new firmware image or FPGA configuration is accepted only after the device checks a cryptographic signature over a hash of the image (for example an ECDSA P-256 or Ed25519 signature over a SHA-256 hash) against a public key held in read-only or one-time-programmable memory; a version counter that only counts up blocks a return to an older, superseded image.' + upd + '\n'
        f'- Rollback and safe mode: the memory holds two image slots (A and B); a new image is written to the idle slot, started on trial and kept only if its self-test passes, and otherwise the device returns to the last image that passed. If a self-test fails, a watchdog timer expires or a reading leaves its set range, the device enters a safe mode that puts its actuators in a defined rest state ({safe}) and keeps logging.\n'
        f'- Diagnostics logging: timestamped records of sensor readings, control decisions, faults, resets, update attempts and their signature results are kept in non-volatile memory in a ring buffer and are read out by the owner {readout}.\n'
        '- Build chain: Stage F0 (today\'s equipment): off-the-shelf microcontroller or programmable-logic boards using the maker\'s own secure-boot and signed-update features; Stage F1: a dedicated control board with a secure element, A/B image slots and the logging above; Stage F2: an FPGA or ASIC with the control logic and microcode built in and the boot key fused at manufacture; Stage F3 (most advanced): the same firmware functions run on computing units of the incorporated applications. Each stage stays selectable and every lower stage remains available.\n\n')
TAGS = 'Every figure in this section is a paper value from a seeded, deterministic model run of Dec 11, 2026: [MODELED] is model output, [DERIVED] is arithmetic on published or textbook relations, [ASSUMED] is an input chosen for the sweep and [PUBLISHED] is a figure printed by a named source. No figure is asserted as measured performance; a prototype is needed before any performance statement. Published figures are reference bars only.'
SEC = {}
SEC['JX-PPA-062'] = ('Dec 11, 2026 public combine: radial diamond-shell eye, inner eyes, power, recorders, two-way projection and zoom', [
'This section adds a hardware visual input for the system of 6.1 to 6.8 (the "shell") and the results of a full public combine and chaos-search sweep. ' + TAGS,
'**Shell layout.** The visual input may be a shell of small faceted optical units ("diamonds") around a set of inner eyes. In the preferred layout a radial ring of 8 [MODELED] small uncapped diamonds sits on a golden-angle (Fibonacci) sphere: 7 [MODELED] point their cone tips outward to the wall and 1 [MODELED] points its cone inward to relay light to the inner eyes. The faces come in two sizes in the golden ratio (phi^0.5 and phi^-0.5, phi = 1.618033988749895 [DERIVED]), and the placement is tuned by a logistic chaos map (r = 3.99 [ASSUMED]); the settings found were a cone-out ring tilt of 33.7548 deg, a cone-in ring tilt of 36.8565 deg and a chaos tip jitter of 3.17477 deg [MODELED]. Against the prior single capped diamond with one cone tip: 7 cone tips instead of 1; a share of all directions reachable by a cone tip with +/-10 [ASSUMED] deg tilt of 0.08135 instead of 0.0137 (5.93796x [DERIVED]); depth error 0.000537404 m instead of 0.00084787 m at 1 m and 0.0134351 m instead of 0.0211968 m at 5 m; and 11.2113 instead of 9.83115 eyes seeing each direction on average, with every test direction seen [MODELED]. The logistic-chaos search scored 0.836851 against 0.825083 for a plain grid search, with 36 evaluations against 270 [MODELED]; uncapped sharp-apex diamonds scored 0.807868 against 0.802045 for capped ones [MODELED]. Up-down double diamonds (one above the other, capped or uncapped ends, centred or spaced) and alternating cone-in and cone-out rings of other unit counts remain selectable layouts; the spaced double lowers depth error at 5 m from 0.0220701 m to 0.0177049 m [MODELED].',
'**Inner eyes.** Six inner eyes in two triads, 3 normal and 3 flipped (the flipped view is an index remap costing 0.0 ms [DERIVED]), spaced on the axes of an octahedron, still see 0.9983 of the inner screens after a whole triad fails, against 0.0 for three eyes [MODELED], and let the two triads run on separate hardware. One, three or six inner eyes, centred, spaced or stacked, remain selectable.',
'**Monochrome faces, prisms and screens.** Some faces may be monochrome (no colour filter). With the sentinel tier monochrome the median brightness signal-to-noise gain is 1.16775x, and with every third wide face monochrome it is 1.29099x, while colour is still seen in every direction [MODELED]. The sentinel faces that stay awake may feed a reverse prism that funnels several faces into one sensor (up to 9 faces per sensor at 4.90874 mrad per pixel against a 5.0 mrad [ASSUMED] limit), while a normal three-way colour-splitting prism sits only on the woken cone tips (2.7x light per colour against a Bayer filter [MODELED]). This hybrid draws 149.25 mW quiet against 618.75 mW with no funnel, and the funnel alone draws 138.75 mW [MODELED]. Thin front screen layers of 0.1 mm [ASSUMED] pass 0.941575 of the light to the back layer with 0.707107 px crosstalk, against 0.711627 and 10.6066 px for 1.5 mm layers [MODELED]; virtual (software) inner screens remain the fastest path.',
'**Penetrating channel.** An optional radar layer in the 60 to 64 GHz band with a 4.0 GHz sweep [PUBLISHED, TI IWR6843] gives 0.0374741 m range resolution [DERIVED] and keeps range through smoke, dust and fog where light fails [ASSUMED general radar behaviour]; it does not see through metal. Under the limited-surveillance safeguard of 6.6 it is used for scenes, objects and materials and is not used to image persons through clothing. X-ray (a chest X-ray is about 0.1 mSv [PUBLISHED, RadiologyInfo.org]) and MRI need their own licensed sources or magnets; they stay optional medical or industrial bays whose data are imported and registered to the depth map.',
'**Change lanes and shared scene log.** In a 100,000-frame adversarial paper test, the six inner eyes together with slow-creep lanes (a long-baseline cumulative-sum branch per tile, as in the dual-branch timing of JX-PPA-057), neighbour lanes that follow slow movers across tile edges (as in the multi-lane shaping of JX-PPA-040) and a repaired shared scene log gave, at the prior 3.66896x token savings, false memory 0.249933 against 0.375438, slow-creep misses 0.02378 against 0.0363636 and missed events 0.00503841 against 0.00771605 [MODELED]. The shared scene log keeps a snapshot of the last quiet frame, pushes it on every scene change (de-duplicated, 4 kept [ASSUMED]) and recalls a logged tile set when 30 percent of tiles match [ASSUMED]; it recalled 2076 tile-frames at precision 0.987958 and served returning backgrounds on 0.325694 of tiles, against 0 recalls before the repair [MODELED]. A recalled tile set supplies the carried-forward unchanged regions of 6.3.',
'**Power.** With all faces always on, the prior shell draws 3480.0 mW [MODELED]. Tiered wake-up (a small sentinel tier awake, the rest woken by change) gives 684.9 mW, the reverse-prism sentinel funnel 226.358 mW, and a 3+3 power controller (two triads of wake votes, waking if either triad votes wake) with a quiet tuner 206.468 mW; tip prisms, blink cleaners and a micro-lane cooling pump add back image quality for a net average of 253.802 mW, 13.7115x lower than 3480.0 mW [MODELED]. With the six inner eyes as physical cameras the full system averages 890.883 mW [MODELED]. Heat reuse is small: at a 5.0 K [ASSUMED] usable gradient the Carnot limit returns at most 4.07797 mW [DERIVED] and a Bi2Te3 thermoelectric module 0.17612 mW [MODELED]. The battery plus supercapacitor store of JX-PPA-041 lets the supply be rated 271.972 mW instead of the 617.158 mW busy peak [MODELED].',
'**Recorders and playback.** The system may include a recorder that keeps the changed tiles, the depth map, the shared scene log and a timestamp for every event and tile update in non-volatile memory, so that a scene can be played back in three dimensions over time (3D/4D playback) from the stored changes rather than from full video, together with an event log of what changed, where and when. Recording runs under the privacy-by-design safeguard of 6.6: redaction before storage, no raw frames kept by default, and retention limits set by the user.',
'**Two-way streaming and projection.** The link to the control layer may run both ways. Inbound, the system streams the changed-tile feed, the depth map and the scene log to an artificial-intelligence control layer. Outbound, the control layer sends images back to be shown in the room by one or more projectors at the units of the shell or around the room, from one angle or from several angles in combination: playback of recorded scenes, overlays registered to the depth map, structured-light patterns that sharpen depth, and images the control layer generates to show what it has found or made. Projected material generated by the control layer is labelled as generated, and the deepfake safeguard of 6.6 blocks generated or altered likenesses of real people.',
'**Zoom.** The outward cone tips may carry zoom optics, either moving-lens optical zoom or electrically tunable liquid lenses, so that a woken tip closes in on a fine spot while the wide faces stay at low power; zoom is woken by the same change gate.',
'**Build chain for this section.** Stage V0 (today\'s equipment): bought cameras or event sensors on a printed or machined faceted mount, a bought 60 to 64 GHz radar module, bought electrically tunable liquid lenses, an ordinary projector and an ordinary computer running the change gate, recorder and safeguards. Stage V1: the radial ring with golden-angle placement, the reverse-prism sentinel funnel and tip prisms, thin screen layers, and the six inner eyes as software views. Stage V2: physical inner eyes in two triads on separate boards, the 3+3 power controller and the store of JX-PPA-041, multi-angle projectors and structured light. Stage V3 (most advanced): the shell built and serviced with computing units of the incorporated applications. Each stage stays selectable and every lower stage remains available.'])
SEC['JX-PPA-050'] = ('Dec 11, 2026 ceiling-upgrade results: hybrid store, salt-liquid drying and heat reuse', [
'Upgrades walked: the battery plus capacitor hybrid store of JX-PPA-041 in place of a plain backup-power stage, and the salt-liquid drying of JX-PPA-042 ahead of the evaporative coolers, recharged with exhaust heat as in JX-PPA-039. ' + TAGS,
'- Best case (cold, dry site): PUE 1.04355 [MODELED] (store alone 1.04297, drying alone 1.0488; prior 1.04821 [MODELED]). Reference bars: Google best campus 1.04, Microsoft Natick 1.07, Google fleet 1.09 [PUBLISHED].\n- Mid case: PUE 1.10043 [MODELED] (store alone 1.10567, drying alone 1.12292; prior 1.12825 [MODELED]). Reference bar: Lefdal 1.08 to 1.15 [PUBLISHED].\n- Worst case: PUE 1.23726 [MODELED] (store alone 1.25958, drying alone 1.28258; prior 1.30573 [MODELED]). Reference bar: Uptime Institute 2025 average 1.54 [PUBLISHED].\n- No backup-power stage, best case: 1.03836 with drying against 1.03778 without [MODELED]; in a cold, dry climate the drying-loop pump costs 0.00058 more than it saves [DERIVED].\n- Monte Carlo, 100000 draws: P50 1.11409, P05 1.08742, P95 1.1455 [MODELED] (prior P50 1.14987 [MODELED]).\n- Heat exported off site lowers ERE, not PUE (The Green Grid definition [PUBLISHED]): with 0.3 of IT energy exported [ASSUMED], mid-case ERE is 0.80043 [MODELED].\n- The store also trims grid peaks: at a peak-to-average ratio of 1.5 with the store sized at 0.3 of average [ASSUMED], the peak share falls by 0.2 [DERIVED].',
'**Build chain for this section.** Stage U0 (today\'s equipment): bought backup batteries with bought supercapacitor modules, and a bought liquid-desiccant unit ahead of standard adiabatic coolers. Stage U1: the pulse-and-peak selector rule of JX-PPA-041 and the salt picked by recharge-heat temperature of JX-PPA-042. Stage U2: hall exhaust heat into the recharge loop, and heat export off site. Stage U3 (most advanced): the store cells and contactors placed in the earth cover and serviced by the work units of 64/209,179. Each stage stays selectable and every lower stage remains available.'])
SEC['JX-PPA-048'] = ('Dec 11, 2026 ceiling-upgrade results for the diode media and the gel body', [
TAGS,
'- D1, diode-network gel: with chain spacing at 0.25 of the prior value [ASSUMED], transit-limited speed (f proportional to mobility / spacing^2) rises to 29.6296x (mid low) through 2962.96x (mid high) the 60 kHz of the Flex-RV flexible processor [PUBLISHED]; with mobility x2 and spacing x0.5, 14.8148x to 1481.48x; with a 20-stage clock, 0.740741x to 74.074x [MODELED]. The top stays under the prior 1 GHz device bound (177.778 MHz at mid high, spacing x0.25) [MODELED].\n- D2, micro-diode fluid: the RC cutoff is 1182.77 GHz at a series resistance of 30 ohm, 3548.31 GHz at 10 ohm and 35483.1 GHz at 1 ohm, against 354.831 GHz at 100 ohm; 17.7416 ohm reaches 2 THz at a junction capacitance of 4.48537 fF; halving the capacitance at 30 ohm gives 2365.54 GHz [MODELED]. These are RC limits only; the transit and plasma limits of real diodes come first.\n- D3, superconducting fabric in a cold stage: NbN/AlN/NbN junctions on Si with IcRn of 3.8, 2.9 and 2.6 mV at 4.2 K [PUBLISHED] give 1837.67, 1402.43 and 1257.35 GHz, that is 2.38659x, 1.82134x and 1.63293x the 770 GHz of a published RSFQ toggle flip-flop [PUBLISHED, listing]; MgB2/AlOx/MgB2 junctions with IcRn of 0.4 to 1.3 mV at 4.2 K give 0.25122x to 0.816464x, and 1.2561x at 2.0 mV and 50 mK [DERIVED].\n- Cooling loop: the loop must take 0.995217 of the heat to match the heavy carrier; a water loop needs 2.8667 mL/min per W at a 5 K coolant rise (7.16675 at 2 K, 1.43335 at 10 K) [DERIVED; water cp 4186 J/kgK ASSUMED].\n- Gel body with a heat-triggered hardening skin: with a thermal trigger (diffusivity 1.4e-7 m2/s [ASSUMED]) a 1 mm skin switches in 7.14286 s against 248.4 s before (34.776x faster), a 0.5 mm skin in 1.78571 s and a 0.25 mm skin in 0.446429 s (556.416x); an ionic trigger (1e-9 m2/s) takes 1000 s at 1 mm and 62.5 s at 0.25 mm [MODELED]. Published thermal-stiffening gels harden 1800-fold (PAA-Ca) and 760-fold with 28 s recovery (a high-entropy version) [PUBLISHED]; no head-to-head stiffness ratio is stated here because the gel chemistry is not fixed.\n- Gel power body: the gel carries no energy itself. With LFP cells of 108.553 Wh/kg [DERIVED from 2.5 Ah, 3.3 V and 76 g, PUBLISHED, A123 ANR26650M1-B] and 2600 W/kg [PUBLISHED], plus supercapacitors of 6.4 Wh/kg and 8.0 kW/kg [PUBLISHED, Maxwell BCAP3000, lower printed values], a battery share of 0.8 and a cell mass share of 0.7 [ASSUMED] give 61.6855 Wh/kg at 2576 W/kg; a battery share of 0.5 gives 40.2334 Wh/kg at 3710 W/kg (1.42692x the power of the LFP cell) [MODELED].\n- Gel heat ceiling: with gel conductivity 0.6 W/mK and a 35 K allowed rise [ASSUMED], an uncooled soft core (h 10) carries 0.0672, 0.172131 and 0.347107 W/cm3 at 5, 2 and 1 mm half-thickness; with cooled walls, 1.68, 10.5 and 42 W/cm3 [MODELED].',
'**Build chain for this section.** Stage G0 (today\'s equipment): bought hydrogel or thermoplastic gel with bought LFP cells, supercapacitors and a bought water loop. Stage G1: the heat-triggered hardening skin and cooled walls. Stage G2: the diode-network gel and micro-diode fluid stages. Stage G3 (most advanced): the superconducting fabric in a cold stage and modules. Each stage stays selectable and every lower stage remains available.'])
SEC['JX-PPA-044'] = ('Dec 11, 2026 ceiling-upgrade results: cavity-assisted hold and cascaded gates', [
TAGS,
'- Cavity-assisted hold: with the gel as a tunable cladding layer on a Si3N4 ring resonator and gel fill of 0.1, 0.01 and 0.001 [ASSUMED], the hold rises from 2.02811 ns for one gate to 19.2805, 129.11 and 300.003 ns (9.50666x, 63.6602x and 147.922x) [MODELED]; 100 ns needs a fill of 0.0145992 [MODELED]; the energy kept at 3.5 ps is 0.999818 to 0.999988 [MODELED]; a loss-compensated loop at 0.9 and 0.99 gives 20.2811 and 202.811 ns [MODELED]. Reference bar: Si3N4 ring Q of 4.22e8 [PUBLISHED], a hold of 351.732 ns [DERIVED]; 1 us is not reachable below that ring limit.\n- Cascaded gates: 2, 3 and 6 stages give 60, 90 and 180 dB extinction (30 dB per stage) with 0.549541, 0.40738 and 0.165959 of the energy passed (1.3 dB per stage), while the hold stays 2.02811 ns [MODELED]. Reference bars: thin-film lithium niobate 30 dB extinction, and a thin-film lithium niobate on Si3N4 switch with 1.3 dB loss under 3 ns [PUBLISHED].',
'**Build chain for this section.** Stage L0 (today\'s equipment): bought Si3N4 ring chips with a bought thermo-optic or electro-optic tuner. Stage L1: the gel as a cladding layer over the ring, fill set per hold time. Stage L2: cascaded gates and the loss-compensated loop. Stage L3 (most advanced): gel mat and shared entry tip. Each stage stays selectable and every lower stage remains available.'])
SEC['JX-PPA-049'] = ('Dec 11, 2026 ceiling-upgrade results: close-coupled light and link efficiency', [
TAGS,
'- Flux: a published converter bar is 21 W/cm2 at 66.5 percent [PUBLISHED]; the prior 0.31831 W/cm2 is 0.0151576 of it [DERIVED]. Sixteen tiled emitters at 0.9 coupling [ASSUMED] give 3.04814 W/cm2 (0.145149 of the bar); a 66x micro-lens gives 12.5736 W/cm2 (0.598741); 99.2082x concentration reaches 21 W/cm2; direct-facet VCSEL coupling at 924 W/cm2 continuous [DERIVED from 231 W over 5 x 5 mm, PUBLISHED] gives 21 W/cm2 out, limited by the converter [MODELED], which then sheds 10.5789 W/cm2 of heat [DERIVED].\n- Link efficiency: 0.471276 (76 percent laser, 0.9 coupling, 68.9 percent converter) to 0.556367 (85 percent laser, 0.95 coupling, 68.9 percent converter) [MODELED]. Reference bars: laser 76 percent at 10 C and 85 percent at -50 C [PUBLISHED]. Cooling to -50 C pays only if the cooler runs above 0.425723 of Carnot [DERIVED]: at 0.5 the net laser efficiency is 0.772145, at 0.3 it is 0.72771 and at 0.2 it is 0.678874 [MODELED].',
'**Build chain for this section.** Stage E0 (today\'s equipment): bought VCSEL arrays and bought laser-power converters with micro-lens arrays. Stage E1: tiled emitters close-coupled to the converters. Stage E2: direct-facet coupling with converter cooling. Stage E3 (most advanced): shell units. Each stage stays selectable and every lower stage remains available.'])
SEC['JX-PPA-064'] = ('Refloatable, self-propelled service of the sections', [
'The section of this application is not sunk and joined for good. Its trim cells refloat it, its re-openable joints release it, and its thrusters 13070 or crawler legs 13071 move it, so that it is self-propelled between docking bays during its service life, or towed where thrusters are not fitted. This differs from immersed-tube methods in which floated sections are lowered once and coupled watertight for good (for example DE 4434527 A1, 1994, where sections serve as ferries while the tunnel is built and are then lowered and coupled permanently).'])
SEC['JX-PPA-063'] = ('The deformed loop of the gate', [
'The deformed loop of the gate is a non-circular light path (for example an oval, a C-shape closed by the gate, or a path with one or more bends) that stores entering light and releases it only inward, toward the receive-only detector; it has no release path back toward the entry.'])
# ---------------- claim guardrails ----------------
CL = {
'JX-PPA-039': [(1, 'and not by a heater dedicated to the split cells.', 'and not by a heater dedicated to the split cells; and wherein each split cell is located inside the jacket within the exhaust path.')],
'JX-PPA-048': [(22, 'a fluid or slurry of micro-diode elements,', 'a fluid or slurry of micro-diode elements whose diode junctions form paths that carry or switch signals within the medium,')],
'JX-PPA-062': [(1, 'to select frames or regions of the visual data that changed;', 'to select frames or regions of the visual data that changed, the frame-selection stage forwarding to the perception model only the changed frames or regions and carrying unchanged regions forward from the held scene representation;'),
               (1, ', wherein the system is configured to withhold', ', the safeguard stage acting on the selected frames or regions before they reach the perception model or before data leaves control of a user, wherein the system is configured to withhold'),
               (8, None, 'The system of claim 1, wherein the visual data are divided into tiles, the carried-forward unchanged regions are tiles kept in a shared scene log, and the frame-selection stage recalls a logged tile set when a returning background matches it.'),
               (18, 'selecting changed frames or regions;', 'selecting changed frames or regions and carrying unchanged regions forward from the held scene representation;'),
               (18, 'and a limited-surveillance safeguard;', 'and a limited-surveillance safeguard to the selected frames or regions before they reach a perception model or before data leaves control of a user;'),
               (18, 'updating the scene representation with a perception model', 'updating the scene representation with the perception model')],
'JX-PPA-063': [(5, 'a deformed loop that stores entering light and releases it inward only.', 'a deformed loop, being a non-circular light path, that stores entering light and releases it inward only, toward the receive-only detector.')],
'JX-PPA-064': [(1, 'wherein the section is held down by fixed ballast or by tethers.', 'wherein the section is held down by fixed ballast or by tethers; and wherein the section is not permanently sunk or joined in place but is refloatable by its trim cells and movable during its service life, under its own thrusters or crawler legs or under tow, between docking bays.')],
}
# ---------------- other text fixes ----------------
FIX = {
'JX-PPA-050': [('natural disasters and fallout from a nuclear event', 'natural disasters and other emergencies'),
               ('natural disasters and fallout', 'natural disasters and other emergencies'),
               ('disasters and fallout', 'disasters and other emergencies'),
               ('from public civil-defense and structural guidance', 'from public storm-shelter and structural guidance'),
               ('water-covered', 'under-water'), ('soil-covered roof', 'soil-topped roof'),
               ('set into the ground and covered with earth 10720', 'set into the ground under earth 10720'),
               ('half underground and half covered', 'half underground and half under cover'),
               ('lets the covered parts skip impact testing', 'lets the parts under the soil skip impact testing')],
'JX-PPA-063': [('covered indicators', 'shrouded indicators'), ('covered indicator', 'shrouded indicator'), ('indicators are covered', 'indicators are shrouded')],
'JX-PPA-048': [('#### 6.15.7 Placeholder claims and versions\nThe claims of section 7 are unchanged rough placeholders (one word swapped in claim 9 to meet the wording rule). Final claims are written after the max-ceiling runs and the big all-against-all run. Every stage', '#### 6.15.7 Versions\nEvery stage')],
'JX-PPA-064': [('| Hong Kong-Zhuhai-Macao element | about 180 m x 37.95 m x 11.4 m, about 74,000 to 76,000 t [PUBLISHED] | 411.11 to 422.22 t/m [DERIVED] | LISTING |',
                '| Hong Kong-Zhuhai-Macao element | about 180 m long, 38 m wide and 11.4 m high, about 76,000 t [PUBLISHED, Lin and Lin, Engineering (2017), doi:10.1016/j.eng.2017.11.003, OPENED]; other listings give the width as 37.95 m and the mass as about 74,000 to 76,000 t [PUBLISHED, LISTING] | 411.11 to 422.22 t/m [DERIVED] | OPENED (width 38 m); LISTING (37.95 m) |')],
}
def apply050_lines(s):
    out = []
    drop = 0
    for line in s.split('\n'):
        if line.startswith('- S8: Cresson H. Kearny') or line.startswith('- S9: Federal Emergency Management Agency, Standards for Fallout'): drop += 1; continue
        if line.startswith('**Public civil-defense shielding figures'):
            out.append('**Public storm-shelter figures (civilian protection only).** These are published figures, quoted without rounding and marked PUBLISHED, with the sources S10 and S11 of 6.13.'); drop += 1; continue
        if line.startswith('- PUBLISHED (S8') or line.startswith('- PUBLISHED (S9') or line.startswith('- DERIVED from the S8 halving'): drop += 1; continue
        if line.startswith('**Kept distinct from 6.14.**'):
            line = line.replace('The shielding figures above are published gamma-attenuation and storm-cover figures.', 'The figures above are published storm-cover figures.')
            line = line.replace('the thermal figures of 6.3 and 6.14 are not shielding figures', 'the thermal figures of 6.3 and 6.14 are not protection figures')
        line = line.replace('the thermal figures of 6.3 and 6.14 are not shielding figures and are not used as such', 'the thermal figures of 6.3 and 6.14 are not protection figures and are not used as such')
        out.append(line)
    return '\n'.join(out), drop
# ---------------- run ----------------
claims_changed = st.get('claims_changed', {})
for k in ACTIVE:
    if k in st.get('done', []): print(k, 'already done'); continue
    c = cfg[k]; P = B + c['folder'] + '/'; md = B + c['spec_md']; md_rel = os.path.relpath(md, P)
    html_rel = 'src/' + c['spec_pdf'][:-4] + '.html'
    cardmd = 'PN-9C-filing-card.md' if k == 'JX-PPA-039' else 'FILING-CARD.md'
    files = [md_rel, html_rel, c['spec_pdf'], c['draw_pdf'], cardmd, cardmd[:-3] + '.pdf', 'src/' + cardmd[:-3] + '.html', 'README.md', 'PRIOR-ART-CHECK.md', 'PRIOR-ART-CHECK.pdf', 'src/PRIOR-ART-CHECK.html', 'RUNS-DEC10-B2.md', 'src/figs/drawings.html', 'src/figs/FIG-11.svg', 'src/figs/FIG-12.svg'] + [f for f in os.listdir(P) if re.match(r'(SHA256SUMS.*|CHECKSUMS)\.txt$', f)]
    bk = (PRIV_BK + k + '/') if k == 'JX-PPA-050' else (P + BK)
    if not os.path.exists(bk):
        for f in files:
            if os.path.exists(P + f): os.makedirs(os.path.dirname(bk + f), exist_ok=True); shutil.copy2(P + f, bk + f)
        lock(bk); 
        if k != 'JX-PPA-050': os.chmod(P + 'backups', 0o700)
    s = open(md).read()
    # fixes
    for a, b in FIX.get(k, []):
        if a in s: s = s.replace(a, b); notes[k].append('wording fix')
    if k == 'JX-PPA-050':
        s, nd = apply050_lines(s); notes[k].append(f'civil-defense lines removed or reworded: {nd}')
    # claims
    cl = list(c['claims'])
    for n, old, new in CL.get(k, []):
        t = cl[n - 1]
        if old is None: cl[n - 1] = new
        else:
            assert old in t, (k, n, old); cl[n - 1] = t.replace(old, new, 1)
    if cl != c['claims']:
        claims_changed[k] = [i + 1 for i in range(len(cl)) if cl[i] != c['claims'][i]]
        a = s.index('## 7. CLAIMS'); b2 = s.index('## 8. ABSTRACT')
        for i in claims_changed[k]:
            old = '%d. %s' % (i, c['claims'][i - 1]); assert old in s[a:b2], (k, i)
        sec7 = s[a:b2]
        for i in claims_changed[k]: sec7 = sec7.replace('%d. %s' % (i, c['claims'][i - 1]), '%d. %s' % (i, cl[i - 1]), 1)
        s = s[:a] + sec7 + s[b2:]
        cfg[k]['claims'] = cl
    # new sections before claims
    a = s.index('## 7. CLAIMS')
    nmax = max(int(x) for x in re.findall(r'^### 6\.(\d+)', s[:a], re.M))
    add = ''
    if k in SEC:
        nmax += 1; title, paras = SEC[k]
        add += f'### 6.{nmax} {title}\n' + '\n\n'.join(paras) + '\n\n'
    nmax += 1; add += fw(k, nmax)
    pn = [int(x) for x in re.findall(r'\[(\d{4})\]', s[:a])]
    if pn: add = number(add, max(pn) + 1)
    nfix = notes[k].count('wording fix'); notes[k] = [x for x in notes[k] if x != 'wording fix'] + ([f'{nfix} wording fixes applied (see the fold-in log)'] if nfix else [])
    s = s[:a] + add + s[a:]
    open(md, 'w').write(s); os.chmod(md, 0o600)
    # rebuild spec
    if c['lib'] == 'gap':
        sys.path.insert(0, P + 'src'); gc = importlib.import_module('gap_common'); importlib.reload(gc)
        n_spec = gc.md_pdf(md, P + c['spec_pdf'], k + ' specification'); sys.path.pop(0)
    else:
        bc.md_html(s, k + ' specification', P + html_rel); bc.pdf(P + html_rel, P + c['spec_pdf']); n_spec = bc.pages(P + c['spec_pdf'])
    changed[k] += [md_rel, html_rel, c['spec_pdf']]
    # drawings for 050 and 063
    if k in ('JX-PPA-050', 'JX-PPA-063'):
        dh = P + 'src/figs/drawings.html'; t = open(dh).read(); t0 = t
        reps = [('storm, debris, flood, fallout', 'storm, debris, flood'), ('water-covered', 'under-water')] if k == 'JX-PPA-050' else [('covered indicators', 'shrouded indicators'), ('covered indicator', 'shrouded indicator'), ('indicators are covered', 'indicators are shrouded')]
        for x, y in reps: t = t.replace(x, y)
        if t != t0:
            open(dh, 'w').write(t); changed[k].append('src/figs/drawings.html')
            for fsv in sorted(os.listdir(P + 'src/figs')):
                if fsv.endswith('.svg'):
                    u = open(P + 'src/figs/' + fsv).read(); u0 = u
                    for x, y in reps: u = u.replace(x, y)
                    if u != u0: open(P + 'src/figs/' + fsv, 'w').write(u); changed[k].append('src/figs/' + fsv)
            bc.pdf(dh, P + c['draw_pdf']); changed[k].append(c['draw_pdf'])
    n_draw = bc.pages(P + c['draw_pdf'])
    # support files for 050 and 064
    if k == 'JX-PPA-050':
        pa = open(P + 'PRIOR-ART-CHECK.md').read().split('\n')
        pa2 = [l for l in pa if not (re.match(r'^\| 3[34] \| (Cresson H. Kearny|FEMA, Standards for Fallout)', l))]
        if len(pa2) != len(pa):
            pa2.append('\nDec 11, 2026 fold-in: rows 33 and 34 (civil-defense shielding sources) were removed from this public file with the matching specification lines; the earlier copy is kept outside the public packet.')
            open(P + 'PRIOR-ART-CHECK.md', 'w').write('\n'.join(pa2)); changed[k].append('PRIOR-ART-CHECK.md')
            bc.md_html('\n'.join(pa2), k + ' prior-art check', P + 'src/PRIOR-ART-CHECK.html'); bc.pdf(P + 'src/PRIOR-ART-CHECK.html', P + 'PRIOR-ART-CHECK.pdf'); changed[k] += ['src/PRIOR-ART-CHECK.html', 'PRIOR-ART-CHECK.pdf']
        ru = open(P + 'RUNS-DEC10-B2.md').read().split('\n')
        ru2 = [l for l in ru if not (l.startswith('- Section 6.15: PUBLISHED shielding figures') or l.startswith('- Leftover to watch: the AFNA digest'))]
        if len(ru2) != len(ru):
            ru2.append('- Dec 11, 2026 fold-in: the section 6.15 civil-defense shielding figures and their two run notes were removed from the public packet; section 6.15 keeps the storm-shelter figures (S10, S11).')
            open(P + 'RUNS-DEC10-B2.md', 'w').write('\n'.join(ru2)); changed[k].append('RUNS-DEC10-B2.md')
    if k == 'JX-PPA-064':
        pa = open(P + 'PRIOR-ART-CHECK.md').read()
        o = '| 11 | Hong Kong-Zhuhai-Macao element, about 180 m x 37.95 m x 11.4 m, about 74,000 to 76,000 t | LISTING (Haskoning; Engineering journal) |'
        if o in pa:
            pa = pa.replace(o, '| 11 | Hong Kong-Zhuhai-Macao element, about 180 m long, 38 m wide, 11.4 m high, about 76,000 t (Lin and Lin, Engineering 2017, doi:10.1016/j.eng.2017.11.003, OPENED); 37.95 m wide and 74,000 to 76,000 t in other listings | OPENED (Engineering journal, width 38 m); LISTING (Haskoning, 37.95 m) |')
            open(P + 'PRIOR-ART-CHECK.md', 'w').write(pa); changed[k].append('PRIOR-ART-CHECK.md')
            bc.md_html(pa, k + ' prior-art check', P + 'src/PRIOR-ART-CHECK.html'); bc.pdf(P + 'src/PRIOR-ART-CHECK.html', P + 'PRIOR-ART-CHECK.pdf'); changed[k] += ['src/PRIOR-ART-CHECK.html', 'PRIOR-ART-CHECK.pdf']
    # 040 SB-15A
    if k == 'JX-PPA-040' and not os.path.exists(P + 'PTO-SB-15A-blank-unsigned.pdf'):
        shutil.copy2(B + 'packet-383-hybrid-store/PTO-SB-15A-blank-unsigned.pdf', P + 'PTO-SB-15A-blank-unsigned.pdf'); os.chmod(P + 'PTO-SB-15A-blank-unsigned.pdf', 0o600); changed[k].append('PTO-SB-15A-blank-unsigned.pdf')
    # filing card
    nc = len(cfg[k]['claims']); tot = n_spec + n_draw
    card = open(P + cardmd).read()
    card = re.sub(r'Specification PDF: \*\*\d+ pages\*\*, \d+ claims', f'Specification PDF: **{n_spec} pages**, {nc} claims', card)
    card = re.sub(r'(Drawings PDF: \*\*)\d+( sheets\*\*)', lambda m: m.group(1) + str(n_draw) + m.group(2), card)
    card = re.sub(r'(Size-fee count: \*\*)\d+( sheets\*\*)', lambda m: m.group(1) + str(tot) + m.group(2), card)
    if k == 'JX-PPA-040':
        BQ = chr(96)
        card = card.replace('File: ' + BQ + 'JX-PPA-040-specification-v5-dec10.pdf' + BQ + ' (25 pages, 80 claims).', 'File: ' + BQ + c['spec_pdf'] + BQ + f' ({n_spec} pages, {nc} claims).')
        card = card.replace('File: the SB/15A, **left unsigned in this packet**.', 'File: ' + BQ + 'PTO-SB-15A-blank-unsigned.pdf' + BQ + ', **left unsigned in this packet**.')
        card = re.sub(r'Total sheets for the size fee:\*\* \d+ \+ \d+ = \d+\.', f'Total sheets for the size fee:** {n_spec} + {n_draw} = {tot}.', card)
        card = re.sub(r'Specification PDF: \*\*\d+ pages\*\*: spec, \d+ claims, abstract\.', f'Specification PDF: **{n_spec} pages**: spec, {nc} claims, abstract.', card)
        card = re.sub(r'(Size-fee count: \*\*)\d+( sheets\*\*\.)', lambda m: m.group(1) + str(tot) + m.group(2), card)
        card = card.replace('and 80 claims is under the 100 examined-claim count', f'and {nc} claims is under the 100 examined-claim count')
        card = card.replace('- JX-PPA-040-specification.pdf, -v2-dec10.pdf, -v3-dec10.pdf and -v4-dec10.pdf (older revisions)', '- JX-PPA-040-specification.pdf, -v2-dec10.pdf, -v3-dec10.pdf, -v4-dec10.pdf, -v5-dec10.pdf, -v6-dec10.pdf and -v7-dec10.pdf (older revisions)')
    stamp = (f'**Dec 11, 2026 fold-in (Fri Dec 11, 2026, about {NOW} PT (America/Los_Angeles)):** totals refreshed for the 20 active public packets (JX-PPA-056 was moved to the private folder and is not in this set). '
             f'Upload 1 is {c["spec_pdf"]} ({n_spec} pages, {nc} claims); upload 2 is {c["draw_pdf"]} ({n_draw} sheets); total {tot} sheets, under 100, so no size fee; fee $65.00 micro (code 3005). '
             'This update added a firmware, embedded control and signed update section' + ((' and the Dec 11 results section' if k in SEC else '')) + (', with claim wording updates (claims ' + ', '.join(map(str, claims_changed[k])) + ')' if k in claims_changed else '') + '. Nothing has been filed, signed, uploaded or paid.\n\n')
    lines = card.split('\n', 1)
    card = lines[0] + '\n\n' + stamp + lines[1].lstrip('\n')
    open(P + cardmd, 'w').write(card); os.chmod(P + cardmd, 0o600)
    bc.md_html(card, k + ' filing card', P + 'src/' + cardmd[:-3] + '.html'); bc.pdf(P + 'src/' + cardmd[:-3] + '.html', P + cardmd[:-3] + '.pdf')
    changed[k] += [cardmd, 'src/' + cardmd[:-3] + '.html', cardmd[:-3] + '.pdf']
    # README
    rd = open(P + 'README.md').read()
    rd += (f'\n\n## Dec 11, 2026 fold-in (Fri Dec 11, 2026, about {NOW} PT (America/Los_Angeles))\n'
           f'- Backup before this change: {"kept outside the public packet" if k == "JX-PPA-050" else BK}.\n'
           + (f'- Specification: new section with the Dec 11 results ({SEC[k][0]}).\n' if k in SEC else '')
           + '- Specification: new section on firmware, embedded control, non-volatile memory and the signed update path.\n'
           + (f'- Claim wording updated in claims {", ".join(map(str, claims_changed[k]))} (claim count unchanged).\n' if k in claims_changed else '')
           + ''.join(f'- {x}\n' for x in notes[k])
           + f'- PDFs rebuilt: specification {n_spec} pages, drawings {n_draw} sheets (total {tot}, under 100). Filing card refreshed.\n')
    open(P + 'README.md', 'w').write(rd); os.chmod(P + 'README.md', 0o600); changed[k].append('README.md')
    for f in set(changed[k]):
        if os.path.exists(P + f): os.chmod(P + f, 0o600)
    # manifests
    ck = {}
    mans = [f for f in os.listdir(P) if re.match(r'(SHA256SUMS.*|CHECKSUMS)\.txt$', f)]
    cur = ['SHA256SUMS-DEC11-v8.txt'] if k == 'JX-PPA-040' else [f for f in mans if f in ('SHA256SUMS.txt', 'CHECKSUMS.txt')]
    for f in cur:
        out = []; seen = set()
        for line in open(P + f).read().splitlines():
            m = re.match(r'^([0-9a-f]{64})  (\S.*)$', line)
            if m:
                path = m.group(2); rp = path[2:] if path.startswith('./') else path
                seen.add(rp)
                if rp in changed[k] and os.path.exists(P + rp): line = sha(P + rp) + '  ' + path
            out.append(line)
        for rp in sorted(set(changed[k])):
            if rp not in seen and os.path.exists(P + rp): out.append(sha(P + rp) + '  ' + rp)
        open(P + f, 'w').write('\n'.join(out) + '\n'); os.chmod(P + f, 0o600)
        r = subprocess.run(['sha256sum', '-c', '--quiet', f], cwd=P, capture_output=True, text=True); ck[f] = r.returncode
    changed[k] = sorted(set(changed[k]))
    print(k, json.dumps(dict(spec_pages=n_spec, draw_pages=n_draw, total=tot, claims=nc, claims_changed=claims_changed.get(k, []), manifests=ck, n_changed=len(changed[k]))), flush=True)
    json.dump(cfg, open(CR + 'scripts/phase3-claims.json', 'w'), indent=1)
    st['done'] = st.get('done', []) + [k]; st.update(changed=changed, claims_changed=claims_changed, notes=notes, pages=st.get('pages', {}))
    st['pages'][k] = dict(spec=n_spec, draw=n_draw, total=tot, claims=nc)
    json.dump(st, open(STATE, 'w'), indent=1)
lock(CR + 'backups')
orig = json.load(open(cbk + 'scripts/phase3-claims.json'))
for k, ns in claims_changed.items():
    p = CR + 'claims-by-packet/%s.md' % k; t = open(p).read()
    for i in ns:
        o = '%d. %s' % (i, orig[k]['claims'][i - 1]); nw = '%d. %s' % (i, cfg[k]['claims'][i - 1])
        if nw in t: continue
        assert o in t, (k, i); t = t.replace(o, nw, 1)
    open(p, 'w').write(t)
lock(PRIV_BK)
print('DONE', json.dumps(claims_changed))
