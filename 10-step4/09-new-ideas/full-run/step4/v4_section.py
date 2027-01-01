import json, sys
RUN='/workspace/legal/09-new-ideas/full-run-/'
sys.path[:0]=[RUN+'sims']
import q69_tests as T
V=json.load(open(RUN+'step4/MAX-V4.json'))
fm,ft=T.fm,T.ft
S=V['shift']; ST=V['shift_T']; P=V['planck']; C=V['catch']; X=V['struct']
def knobs(st): return 'hold %s, arm %s, circulating %s W total (all colors / beams share it), %d color(s), %g dB squeeze, eta %.2f, mirror %g kg, signal at %g Hz'%(ft(st['tau']),fm(st['L']),('%g'%st['Pc']),st['ncol'],st['sq'],st['eta'],st['m'],st['f'])
rows='\n'.join('| %s | %s | %s | %s | %s | %s |'%(k,S[k]['name'],fm(ST[k]['1 s']),fm(ST[k]['1 h']),fm(ST[k]['1 yr']),S[k]['res']['lim']) for k in ('worst','mid','best'))
hist='\n'.join('- %s: '%k+'; '.join('loop %d: %s'%(h['iter'],', '.join(h['changes'])) for h in S[k]['hist']) for k in ('worst','mid','best'))
why='\n'.join('- %s: %s'%(kk,vv) for kk,vv in S['best']['why'].items)
srow='\n'.join('| %s | %s | %s | %s | %s |'%(s['tier'],s['config'],s['probe'],fm(s['scale']),s['limit']) for s in X)
prow='\n'.join('| %s | %s | %g W, %g dB, %d instruments (%d pairs) | %s | %s | %s |'%(k,P[k]['config'],P[k]['Pc'],P[k]['sq'],P[k]['N'],P[k]['pairs'],ft(P[k]['t_model']),ft(P[k]['t_1pct']),P[k]['limit']) for k in ('worst','mid','best'))
crow='\n'.join('| %s | %s | %.4f | %.2f | %.2f | %.2fx | %s |'%(k,' + '.join(C[k]['used']),C[k]['catch'],C[k]['mat_alone'],C[k]['tongue_alone'],C[k]['snr_x'],', '.join('%d beams %.1fx'%(n,g) for n,g in C[k]['fanout_sqrtN'])) for k in ('worst','mid','best'))
win='\n'.join('| %d | %s | %s | %s | %s | %s |'%(w['rank'],w['name'],w['headline'],w['result'],w['limit'],w['pieces']) for w in V['winners'])
tl='\n'.join('- %s: %s'%(a,'PASS' if b else 'FAIL') for a,b in V['test_loop'])
cc=V['comb_counts']; pp=V['pp_counts']
learn='\n'.join('- %s: in-lock %.3f after 20 passes (gain %.3f)'%(k,v['curve'][-1],v['gain']) for k,v in V['learn'].items)
SEC=f'''
## V4 — MAX-CEILING LOOPS (the words 4:30 PM: "")

Every knob was walked in repeated loops (one knob at a time, then two knobs together, because shot noise and the quantum limit trade off against each other) until a loop changed nothing. Each number below says what stopped it. Caps come from cited builds; unknowns stay needs_measurement. First-order sims, pointers not proof.

### What changed from V3 (corrections first)

1. **Light-power cap added.** V1-V3's best echo case fed 70 W into finesse ~2.3 million, which means ~50 MW circulating — far beyond anything built. V4 caps total circulating power at 2 kW (Holometer) for chip and tabletop tiers and 239 kW (LIGO O3, Buikema 2020) for the facility tier. All colors and fan-out beams share that one total.
2. **One convention for structure:** V4 uses hbar / momentum transfer (hbar c / 2pc at backscatter; hbar c / sqrt(s) for colliders). V3 mixed wavelength (h c / E) and hbar / q; e.g. "LHC ~0.1 am" in V3 becomes {fm(X[2]['scale'])} here. Same physics, ~2 pi smaller number.
3. **Mirror mass and signal frequency now walked** (V3 held them fixed): heavier mirrors and a higher signal frequency lower the quantum limit; the loop balanced them against shot noise.
4. **Many-instrument cross-correlation added** for the Planck-model test: N instruments give N(N-1)/2 pairs; the optimal combination is all pairs (Cella 2006; Thrane & Romano 2013), so time to a given SNR falls ~1/pairs.

### Headline 1 — smallest SHIFT (displacement), loops run to where they stopped

| tier | build class | 1 s | 1 h | 1 yr | stopped improving because |
|---|---|---|---|---|---|
{rows}

V3 for comparison: worst 73 am (1 s), mid 1.22 zm (1 h), best 1.3e-25 m (1 yr). V4 best at 1 yr is {fm(ST['best']['1 yr'])} ({1.3e-25/ST['best']['1 yr']:.1f}x smaller than V3, from 40 kg mirrors + signal frequency walk, even after the power cap). Against an attometer: {1e-18/ST['best']['1 yr']:.2g}x smaller. Against the Planck length: still {ST['best']['1 yr']/T.LP:.2g}x bigger.

Settings where each tier stopped:
- worst: {knobs(S['worst']['state'])}
- mid: {knobs(S['mid']['state'])}
- best: {knobs(S['best']['state'])}

Loop record:
{hist}

Why each knob stopped (best tier):
{why}

**Real-hardware check:** the model floor in the best tier ({S['best']['res']['asd']:.3g} m/rtHz) is ~{1.6e-20/S['best']['res']['asd']:.0f}x below the aLIGO design noise (1.6e-20 m/rtHz), where mirror-coating thermal noise and other technical noise dominate. Using LIGO's real noise level as the floor instead, one year gives {fm(V['ligo_real_1yr'])}. So the next real stopping point past the quantum limit is **thermal noise (needs_measurement for any build of the)**, then drift / systematics over long averaging (Test 5). In the mid tier, 2 kW circulating in a 1 mm cavity is an intensity / mirror-damage question (needs_measurement).

### Headline 2 — smallest STRUCTURE (imaging / resolution)

| tier | configuration | probe | smallest structure | stopped improving because |
|---|---|---|---|---|
{srow}

- Lab microscope reference: {V['struct_extra']['microscope_best']}. {V['struct_extra']['tabletop_TEM']}.
- Planck: {V['struct_extra']['planck']}.
- {V['struct_extra']['no_change']}.

### Headline 3 — Planck-model test time (holographic-noise model, already excluded by the Holometer; used as the yardstick)

| tier | configuration | best knobs | time to model level | time to 1% of model | stopped improving because |
|---|---|---|---|---|---|
{prow}

Calibration: the same formula gives {ft(V['holo_check'])} for the real Holometer (2 x 39 m, 2 kW, no squeezing); it ran 145 h for a 5.1-sigma exclusion. Caveats: below about a second the time is set by setup and systematics, not by noise; whether N instruments packed around one focus all see the same correlated signal is model-dependent (needs_measurement); squeezing at MHz bands at 15 dB is a cited record level, not a demonstrated Planck-test level.

### Headline 4 — catch fraction / SNR (tongue-in-mat hybrid recorder)

| tier | channels kept by the loop | catch | mat alone | tongue alone | fused SNR | fan-out averaging |
|---|---|---|---|---|---|---|
{crow}

Stopped improving because: {C['best']['limit']}. Channels whose added catch was < 0.0001 were dropped by the loop (nose in all tiers at these sweep values). Channel efficiencies other than the pixel anchor (ALPIDE > 99%) are sweeps, not measurements.

### Ranked winners (the pieces vs PUBLIC)

| rank | configuration | headline | V4 result | what stops it | pieces |
|---|---|---|---|---|---|
{win}

The "winner" in the words 4:30 PM is strongest as W1 + W3 together: the same echo-chamber stack, the mat as the brain, used both as a displacement meter (W1) and, cross-correlated across the enclosing stack, as a Planck-noise test (W3). W2 is the only route to small STRUCTURE and is energy-limited. W4 adds catch and recording, not resolution.

### Full two-way combine (V4)

- 18 test pieces x {V['n_items']} items (all the items, filed or not) = {18*V['n_items']} rows, both directions (item -> piece, piece -> item): {cc}. File: COMBINE-TWO-WAY--V4.csv. Gains on PAIRED rows stay needs_measurement unless a test computes them.
- Pieces x pieces, both orders (18 x 17 = 306): {pp}. File: COMBINE-PIECES--V4.csv.
- HSYLCTL1 (Syldrun, control only) standing knob in every tier. Learning passes (20 each):
{learn}

### V4 test loop (pass {V['tl_passes']})

{tl}

### Possibly new after the V4 generic-term scan (short scan, not a full search)

- **Enclosing stack of N cavities around one focus, cross-correlated across all N(N-1)/2 pairs, with the mat as the correlator:** the scan found pairs of co-located interferometers (Holometer; QUEST 2025, 1.83 m arms) and the theory of combining n detectors (Cella 2006; Thrane & Romano 2013), plus cavity arrays for stability (no Planck test). No single reference found with an enclosing many-cavity stack around one focus for this purpose.
- **Cone bridge + fan-out emitter array + in-mat reconstruction in one unit:** tapered-tip emitter arrays (US 5,363,021, < 20 nm tips, up to 250,000 emitters), multibeam SEMs and multi-GPU tomography reconstruction exist separately; the scan found none combining them with a power-in-only computing mat that also triggers and records.
- **Echo pull-up + hybrid senses + microscope recorder inside the self-contained mat** (carried from V1-V3; nothing new found against it in this scan).
'''
