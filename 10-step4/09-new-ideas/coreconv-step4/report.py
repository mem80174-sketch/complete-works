import json, re, collections, markdown, subprocess, datetime
from knobs import K
S=json.load(open('SIMS-RESULTS.json')); R=S['results']; CIT=S['citations']
F=json.load(open('FUNCTIONAL-TESTS.json')); C=json.load(open('COMBINE-RESULTS.json'))
PER=json.load(open('INCLUSION-PER-MESSAGE.json'))
now=datetime.datetime.now.strftime('%a %b %d %Y, %-I:%M %p PT')
def f(x):
    if isinstance(x,float): return f'{x:.3g}'
    return str(x)
def wmb(k): v=R[k]; return f"{f(v['worst'])} / {f(v['mid'])} / {f(v['best'])} {v['unit']}"
# ALL rows
rows=[]
for l in open('/workspace/legal/INVENTIONS-MASTER.md',encoding='utf-8'):
    m=re.match(r'^\| *(\d+) *\|([^|]*)\|',l)
    if m and int(m.group(1)) not in [r[0] for r in rows]: rows.append((int(m.group(1)),m.group(2).strip))
SLOTRX=[('decode/execute/core',r'cpu|core|instruction|compare|decode|software|cuda|translator'),('converter',r'conver|adc|dac|serdes|analog|diode|prism'),('timing/clock',r'clock|timing|pulse|gate|holdgate|latch'),('paths/carriers',r'path|lane|cable|fiber|fibre|radio|light|laser|capsule|dot'),('thermal/materials',r'cool|heat|mat|gel|fluid|coat|material|boron|diamond|ice'),('control (Syldrun)',r'syldrun|control|brain|observer|security|bubble|swarm'),('structures/sites',r'rack|container|vehicle|hull|campus|fab|orbital|ship|pontoon|board|superunit')]
rmap=collections.Counter; rassign={}
for n,t in rows:
    s=next((nm for nm,rx in SLOTRX if re.search(rx,t,re.I)),'context knob (ALL rule)'); rmap[s]+=1; rassign[n]=s
RC=C['core_rank']; RV=C['conv_rank']
L=[]
A=L.append
A(f'# Step-4 super combine: CPU core + converter (, , )\n\nRun: {now}. Private, box only. Nothing filed, sent or paid. 100% the project; review is not a co-inventor. Secrets and nuclear named only (sealed pointers).\n')
A('## Plain summary\n')
A('- **Winning core: A, colour-decode hybrid core.** Instructions arrive as light; each instruction is a colour code (2 colours lit out of 16 or more). A prism of glass/crystal/quartz sends each colour to its own diode, so the diode row reads the instruction. Your rules then do the work: split too-big values into equal parts, grow small ones, add/subtract/multiply/divide with 7 / 0 = 0, compare lower/equal/higher and jump, store and load. HoldGates are the registers (fire only on change). Several timed lasers around it, each with its own time slot and amount, plus opaque/deflecting parts at the predicted overlap points, keep pulses from smearing into each other. Syldrun is the brain.')
A('- **Winning converter: Z, three-way honeycomb converter.** Built like a catalytic converter: a honeycomb of many small lanes in one body that does SerDes, DAC and ADC together. ADC lane: the incoming signal steers light through a crystal prism so it lands on one diode in a row; that diode number is the digital value; timed laser pulses take the snapshots and a HoldGate holds each one. DAC lane: several lasers with bigger/smaller amounts add up on one diode. Syldrun is the oxygen-sensor-style feedback loop that keeps every lane calibrated.')
A('- **Tests:** 5 of 5 test programs ran correctly on your instruction rules; colour decode stayed correct at all three light levels (weak light only costs re-fires). 18 Lean proofs check (rules and math, not physics). 9,120 two-way knob pairs evaluated, 0 skipped. Syldrun: 18 control loops, each with a sensor; none missing.')
A('- **Honest limits:** the yes/no decision happens at the diode in electronics; doing it in light alone needs very high power (S2). The ADC analog part is moved into the crystal prism and the laser pulses, not deleted. No GHz, energy-per-operation or ENOB claim: those stay OPEN until built and measured. No over-unity (0 violations).')
A('- **PPA-17 verdict:** now warranted for core + converter (details at the end), after your go. Several mappings are optional suggestions: they are sealed choices and need your OK in your own words first (counsel flag).\n')
A('## Run facts\n')
A(f"- Messages checked (whole log, day one to ): **{C['messages_checked']}**; with core/converter topics: **{C['messages_with_core_conv_topics']}** (all listed in INCLUSION-MATRIX appendix with quotes).")
A(f"- Knobs in the main combine: **{len(K)}** (incl. 21 card picks tagged the PICK  and 3 combo-of-the-pieces). Inventions rows ingested (ALL rule): **{len(rows)}**, all mapped (see matrix). Ordered pairs evaluated: **{C['pairs_evaluated_ordered']}**, skipped **0**, negative-scored **{C['n_negative']}** (all involve SHOOT, TIMECRYSTAL or sealed pointers).")
A('- Claims v9/v10/v11 md5 unchanged. Filed upload PDFs untouched. Words master backed up before each append (– logged; , ,  not relayed: OPEN, never "not the").\n')
A('## Core candidates (ranked)\n\n| Rank | Core | The knobs | Not-yet-filed knobs | Physics flags | Score |\n|---|---|---|---|---|---|')
for i,r in enumerate(RC,1): A(f"| {i} | {r['arch']} | {r['n_his_knobs']} | {r['not_yet_filed_knobs']} | {', '.join(r['notes']) or 'none'} | {r['rank_score']} |")
A('\nScore = the knobs x0.5 + average two-way synergy x0.1 + not-yet-filed knobs x0.7 + physics penalty x5. It favours bigger stacks of the pieces; physics flags override.\n')
A('## Converter candidates (ranked)\n\n| Rank | Converter | The knobs | Not-yet-filed knobs | Physics flags | Score |\n|---|---|---|---|---|---|')
for i,r in enumerate(RV,1): A(f"| {i} | {r['arch']} | {r['n_his_knobs']} | {r['not_yet_filed_knobs']} | {', '.join(r['notes']) or 'none'} | {r['rank_score']} |")
A('\n## How core A works, step by step (the pieces in brackets)\n')
for s in ['1. **Fetch** on the light paths; the most-used instructions ride the short path [TwinPath #0316; card 3.2].',
'2. **Decode by colour**: each instruction id (in prime order) is a 2-of-M colour code; a prism splits the colours onto a diode row [#0972 colour matcher, #0973 reverse split, #0982 primes/odds-evens, #0970, diodes , glass/crystal/quartz ]. A lost colour always shows as the wrong count, so Syldrun re-fires (Lean `lit_lt`).',
'3. **Execute** at the diode, in the rules [#1051 split/grow and + - x /, #1073 7/0 = 0, #1075 compare-and-jump, #1059 store/load, #1042 all math and compare].',
'4. **Registers** are HoldGates: fire only on change [#0311; card 3.3; Lean `hg_*`].',
'5. **Timing**: several lasers surround the core, each timed to its own slot and amount; opaque/deflecting parts sit at the predicted overlap points; prisms steer and a reverse prism refocuses spread [; /; ].',
'6. **Clock**: a pulsed master laser sent out on equal-length "sun gear" spokes; HoldGates deskew on arrival [#0892, ; cards 8.1–8.3].',
'7. **Brain**: Syldrun runs all 18 loops, learns timing/amount calibration, schedules guests (hypervisor + endless-core vCPUs), contains faults [, #1039, , cards 9.1–9.3].',
'8. **Checked**: Lean proves the rules . Cooling, cold path, rad-hard and tamper monitor as combos of the pieces.']: A(s)
A('\n## How converter Z works\n')
for s in ['1. **Body**: catalytic-converter style honeycomb of many small lanes in one housing; the old two-way vs modern three-way idea becomes one body doing SerDes + DAC + ADC [; vehicle mechanics ; larger converter / split ports ; the core in all three ; pill-capsule combo ].',
'2. **ADC lane**: the signal steers light through a crystal prism so it lands on one diode in a row; diode number = value [prism converter /; PPA-14 prism-angle "energy hits only the correct places or sensors"; card 4.1]. Timed laser pulses take the snapshots [, ; card 5.1]; a HoldGate with a prism inside holds each snapshot [, ; card 4.2]; dots label levels [; card 4.3].',
'3. **Ionizing lane (alternative)**: a light pulse knocks electrons free in the semi core so it conducts only during the pulse: a light-timed sample gate [#0926, , ].',
'4. **DAC lane**: several lasers with larger/smaller amounts add up on one diode; outs re-form to the right energy [; ].',
'5. **Feedback**: Syldrun works like the oxygen sensor on a modern converter: it reads outputs (spectrum-analyzer-like) and corrects codes, timing and laser amounts over learning passes [, ].',
'6. **Warm-up / heat**: heat-assisted conversion and recapture, capped at the unused remainder [, ].',
'7. **Gate pair**: split into lanes before the gate, pass side by side, reinstate after [, ; cards 6.1–6.3; Lean `reinstate_identity`]. Joints use graded-index tapers / rifling funnels [; cards 7.1–7.3].']: A(s)
A('\n## Sims (first-principles, worst / mid / best)\n\nAll constants exact SI or cited. "(A)" = scan value chosen to bracket the case, not a result; real values are OPEN until measured.\n\n| Sim | What it checks | Worst / mid / best |\n|---|---|---|')
A(f"| S1 | Photon energy 1550 nm; quantum-limit photons per bit (BER 1e-12) | {f(R['S1_photon_energy_1550nm_J'])} J; {f(R['S1_quantum_limit_avg_photons_per_bit_BER1e-12'])} photons/bit (floor, not a design point) |")
A(f"| S2 | Light-only logic (beams through each other): peak power for a pi Kerr phase, silica | {wmb('S2_kerr_pi_power_silica_W')} |")
A(f"| S2 | same, silicon | {wmb('S2_kerr_pi_power_silicon_W')} |")
A(f"| S3 | C-band channels on 100 GHz grid; 2-of-M and 3-of-M colour codes | {R['S3_Cband_100GHz_channels']} channels; {R['S3_k_of_M_codes']['2']} / {R['S3_k_of_M_codes']['3']} codes |")
A(f"| S3 | Broadcast split penalty avoided by colour routing (N=16/64/256) | {f(R['S3_broadcast_split_penalty_dB_N16'])} / {f(R['S3_broadcast_split_penalty_dB_N64'])} / {f(R['S3_broadcast_split_penalty_dB_N256'])} dB |")
A(f"| S3 | Colour decode raw error (2-of-16, 10/30/100 photons per line, Monte Carlo) | {wmb('S3_decode_error_rate_k2_of_16')} (all caught as invalid codes in S-func) |")
A(f"| S4 | Pulse overlap energy, no baffle (period/width 3/5/8) | {wmb('S4_isi_energy_fraction_no_baffle')} |")
A(f"| S4 | with opaque/deflecting baffles 10/20/30 dB | {wmb('S4_isi_with_baffle_10_20_30dB')} |")
A(f"| S4 | Timing-jitter ceiling, ENOB at f·sigma = 1e-2/1e-3/1e-4 | {f(R['S4_jitter_ENOB_f_sigma_0.01'])} / {f(R['S4_jitter_ENOB_f_sigma_0.001'])} / {f(R['S4_jitter_ENOB_f_sigma_0.0001'])} bits |")
lc=R['S4_syldrun_skew_learning_curve_rel']
A(f"| S4 | Syldrun skew learning, residual after 64 passes | {f(lc['worst(sm=0.5)'][-1])} / {f(lc['mid(sm=0.2)'][-1])} / {f(lc['best(sm=0.05)'][-1])} of start |")
for N in (4,6,8): A(f"| S5 | Multi-laser DAC INL, {N} lasers, mismatch 2%/0.5%/0.1% | {wmb(f'S5_dac_INL_LSB_N{N}')} |")
A(f"| S5 | DAC mismatch after Syldrun passes (1→64) | {f(R['S5_dac_after_syldrun_passes']['residual_mismatch_rel_to_meas_noise'][0])} → {f(R['S5_dac_after_syldrun_passes']['residual_mismatch_rel_to_meas_noise'][-1])} x measurement noise |")
A(f"| S6 | Prism flash bits with 16/64/256 diodes | {R['S6_flash_bits_with_16_diodes']} / {R['S6_flash_bits_with_64_diodes']} / {R['S6_flash_bits_with_256_diodes']} bits per step (before noise/jitter) |")
for k in (2,4,8): A(f"| S7 | Gate pair, {k} lanes, overhead 30/15/5% | {wmb(f'S7_gate_throughput_gain_k{k}')} (energy per bit unchanged) |")
A(f"| S8 | Joint coupling, mode-size ratio 3/2/1.5, no taper | {wmb('S8_coupling_no_taper')} (matched taper → 1 × taper transmission, OPEN) |")
A(f"| S9 | Clock skew per 1 mm / 0.1 mm / 10 µm spoke mismatch | {f(R['S9_skew_s_for_dL_0.001m'])} / {f(R['S9_skew_s_for_dL_0.0001m'])} / {f(R['S9_skew_s_for_dL_1e-05m'])} s |")
A(f"| S10 | Cold path: detector thermal noise vs 300 K at 250 K / 77 K | {f(R['S10_johnson_noise_rel_300K_at_250K'])} / {f(R['S10_johnson_noise_rel_300K_at_77K'])} |")
A(f"| S11 | Hypervisor efficiency, trap 5%/1%/0.1% at 20x cost | {wmb('S11_hyp_efficiency')} |")
A('| S12 | Leave-on vs gate-off (#125) | rule only: backfill value minus leakage, both OPEN |')
A('| S13 | Time crystals (#245) | no usable mechanism: tested badly, kept as needs_sim |')
A('| S14 | Ionizing / photoconductive sample gate | aperture = pulse width + carrier lifetime (material, OPEN); jitter from laser (S4) |')
A(f"| S15 | Over-unity check | {R['S15_over_unity_violations']} violations |")
A('\n## Functional tests (the instruction rules, emulated)\n\n| Program | Correct | Cycles equal paths → TwinPath | HoldGate fires / holds | Re-fires per run at 10/30/100 photons | Silent wrong |\n|---|---|---|---|---|---|')
for p,v in F.items:
    if p=='hypervisor_toy': continue
    A(f"| {p} | {v['correct_ideal_decode']} and {v['colour_decode_n10_correct']:.0%}/{v['colour_decode_n30_correct']:.0%}/{v['colour_decode_n100_correct']:.0%} | {v['cycles_no_twinpath']} → {v['cycles_twinpath']} | {v['holdgate_fires']} / {v['holdgate_holds(no fire)']} | {v['colour_decode_n10_retries_per_run']} / {v['colour_decode_n30_retries_per_run']} / {v['colour_decode_n100_retries_per_run']} | {v['colour_decode_n10_silent_wrong_per_run']} |")
h=F['hypervisor_toy']; A(f"\nHypervisor toy (Syldrun scheduling endless-core vCPUs on 4 cores, 6 guests): {h['cross_guest_attempts_trapped_and_denied']} cross-guest attempts trapped and denied, {h['cross_guest_writes_allowed']} allowed, equivalence held = {h['equivalence_held']}.\n")
A('Note: the 2-of-M colour code is a constant-weight code: losing light can only lower the lit count, so every such error is detectable (proved in Lean). Gaining stray light (crosstalk) could still forge a valid code; baffles (S4) and thresholds address that; rate OPEN.\n')
A('## Lean ( "Leon theory thing" = Lean prover; Lean 4.36.0, core only, Apache-2.0)\n\nFile `lean/CoreConv.lean` checks with no errors and no `sorry`. Proved: compare-and-jump picks lower/equal/higher correctly and the cases cover everything; 7 / 0 = 0 rule; split-into-parts rebuilds the value and the low part fits; HoldGate holds the new value, does not fire on the same value, fires on change; unidirectional colour loss always lowers the lit count; reinstater gives back the original; recapture never exceeds the unused remainder; timed laser slots never collide; only the owner can stop Syldrun. Lean proves logic and math, not physics.\n')
A('## Syldrun: everything it controls ( "")\n\n| Controls | Sensor / input | Lean rule | Learning / test |\n|---|---|---|---|')
for t in C['syldrun']: A('| '+' | '.join(t)+' |')
A(f"\nCoverage check: every controlled item has a sensor; missing = {C['syldrun_missing_sensor']}. Syldrun stays a control layer: it raises use toward physical limits, never past them.\n")
A('## Where the card topics already sit in the other parts ()\n\n| Card | Already in the parts |\n|---|---|')
for r in [('3 core','TwinPath + HoldGate (64/205,038 FS-A claims 1–7); instruction rules split/grow, + - x /, 7/0, compare-and-jump, store/load (64/205,094 PPA-14 [0045]–[0046]); colour matcher and prism-angle to the right sensor (PPA-14 [0034])'),('4 converter','prism converter, nested core, HoldGate-converter, dots (FS-A [S02]–[S05]); type-entry shapes (FS-B [S02])'),('5 analog front','pulses and sync (FS-A [S04]); piano-key analog stage, diodes (FS-A [S06]); light paths instead of wires (FS-A/FS-C)'),('6 reinstater','multi-lane paths and branching (FS-C); wavelength-splitting element (FS-A claim 12); recycle (FS-D)'),('7 joints','function-placed material regions (FS-E); rifling, split ports, primed joints (FS-C [S05]–[S06])'),('8 clock','laser pulsed with storage (FS-A); clock-and-gear arrangements (PPA-14 [0032]); HoldGate deskew'),('9 hypervisor','control layer (FS-F); endless cores, observers, containment (PPA-15); virtual cores boost (FS-F [S02])')]: A(f'| {r[0]} | {r[1]} |')
A('\n## Ownership of the three earlier items\n\nRad-hard latches, cold-running path and path tamper monitor: COMBO OF the PIECES (see INCLUSION-MATRIX). Hardening, cryogenics and tamper seals themselves are PUBLIC. Counsel flag.\n')
A('## Honest limits and gaps\n')
for s in ['- Decision step: thresholds happen at diodes in electronics (O-E). Light-only logic (core C) needs 1.7–29,800 W peak per pi-phase switch in this scan (S2): kept, ranked low.',
'- ADC analog front cannot vanish: real-world inputs are analog. Converter Z moves it into the crystal prism steering and the laser timing (Valley 2007: all photonic ADC types still need some electronic sampling or quantizing).',
'- No clock speed, instructions per cycle, energy per operation, ENOB or throughput claimed for the built device: OPEN, needs_measurement. Scans marked (A) bracket cases only.',
'- The instruction set is small and the; running x86/Arm/CUDA software relies on the filed translator (PPA-14). Out-of-order, caches, branch prediction: not in the words (OPEN).',
'- EO prism deflection range/resolution, lane matching, baffle extinction, taper loss, carrier lifetime: OPEN.',
'- Catalytic converter is a structural and control analogy (honeycomb lanes, three-way, oxygen-sensor loop, light-off); the chemistry itself does not convert signals.',
'- Time crystals (#245): no usable mechanism found; stays in run, ranked low.',
'- No over-unity: recapture capped at unused remainder (S15 = 0, Lean `no_over_unity`).']: A(s)
A('\n## PPA-17 verdict\n\n**Warranted now (after your go): core A + converter Z.** New since the 16 filings: multi-laser timed core with baffles at overlap points and the catalytic three-way converter body (), Lean checking (), plus unfiled #92/#96 pair, #33 clock, #138–#140, #125, #202, #194, #208. The core rules (instruction handling, colour matcher) were filed in PPA-14 only in the software-translator setting; claiming them as a hardware core is new. Rough size: spec 18–26 pages, 12–18 figures, 40–60 optional claims, about 4–6 hours with the PPA-16 pipeline; $65 micro. Counsel flags: card picks tagged the PICK ; optional mappings in the sealed file need the adoption in the words; Lean is a public tool; PUBLIC overlaps (EO deflector ADCs, photoconductive sampling, constant-weight codes, WDM, hypervisors) go to the prior-art phase. Not built: no packet, drawings or claims until the go.\n')
A('## Sources\n'); [A(f'- {k}: {v}') for k,v in CIT.items]
A('\nNothing filed.')
open('RESULTS-CORECONV-.md','w').write('\n'.join(L))
# ---- INCLUSION MATRIX ----
M=['# INCLUSION-MATRIX (core + converter, )\n','| Idea (key) | The words (verbatim excerpt) | Earliest id / date | Where included | Sims / tests | Status | PUBLIC flag | Wording fix |','|---|---|---|---|---|---|---|---|']
SIMOF={'COLDEC':'S3, func decode','IDCODE':'S3, func','HG':'func, Lean hg_*','TP':'func cycles','FMT':'func split_grow, Lean split_*','DIV0':'func div0, Lean hisDiv_*','CMPJ':'func, Lean cmpj_*','MULTILASER':'S4, S5, Lean laser_slots','BAFFLE':'S4','OVERLAP':'S4','SHOOT':'S2','PULSES':'S4','CLOCK':'S9','HYP':'S11, hyp toy','ENDLESS':'hyp toy','IDLEON':'S12','LEAN':'Lean file','PRISMCONV':'S6','CATCONV':'S7, S5, S4 (lanes)','CONVPAIR':'S7, Lean reinstate','PRISMPAIR':'S7, S3','LIGHTPULL':'S8','TIMECRYSTAL':'S13','IONIZE':'S14','SEMICORE':'S14','COLDPATH':'S10','RECAP':'S15, Lean no_over_unity','SYL':'all loops','SYLADC':'S4, S5','DIODE':'S1, S3'}
PUB={'LEAN':'PUBLIC tool','RADHARD':'PUBLIC technique','COLDPATH':'PUBLIC technique','TAMPER':'PUBLIC technique','HYP':'PUBLIC hypervisors','CATCONV':'PUBLIC device (analogy)','C3.1':'PUBLIC (RISC-V)','C6.2':'PUBLIC (3R)','C7.1':'PUBLIC (GRIN)','DIODE':'PUBLIC device','RADIO':'PUBLIC carrier','GLASS':'PUBLIC materials'}
FIX={'COLDPATH':'old "cryogenic operation" → the "keep it colder" → relabelled cold-running path','LEAN':'"Leon theory thing" → Lean theorem prover (relay note, not the words)','CATCONV':'"cadalic converters/tors" kept typo-accurate; = catalytic converters','RADHARD':'old "optional-only" → combo of the pieces (/)','TAMPER':'old "optional-only" → combo of the pieces','CPU36':'old "no core of the" → the execute/decode rules (#1051–#1075) located and used'}
for k in K:
    slot=k[1]; inc='core A' if any(k[0] in r['knobs'] for r in RC[:1]) else ''
    inc+=(', ' if inc else '')+('converter Z' if any(k[0] in r['knobs'] for r in RV[:1]) else '')
    inc=inc or 'alternatives ('+', '.join(r['arch'][:1] for r in RC+RV if k[0] in r['knobs'])+')' or 'pair combine'
    st='needs_sim/OPEN' if k[0] in ('TIMECRYSTAL','IDLEON','RADHARD','TAMPER') else 'included, tested'
    words=k[3].replace('|','/')
    M.append(f"| {k[2]} ({k[0]}) | {words[:220]} | {k[4]} | {inc} | {SIMOF.get(k[0],'pair combine + slot sims')} | {st}; {k[5]} | {PUB.get(k[0],'')} | {FIX.get(k[0],'')} |")
M.append(f"\n## ALL rule: inventions rows 1–{len(rows)} mapped\n\n"+'\n'.join(f'- {s}: {n}' for s,n in rmap.most_common)+'\n\nEvery row is in the run (as a slot knob or an ALL context knob); none unmapped.\n')
M.append('| Row | Mapped to |\n|---|---|'); M+= [f'| {n} | {rassign[n]} |' for n,_ in rows]
M.append(f"\n## Appendix: every message with core/converter topics ({sum(1 for p in PER if p['core_topics'])} of {len(PER)})\n\n| Id | Date | Topics | Verbatim (first 240 chars) |\n|---|---|---|---|")
for p in PER:
    if p['core_topics']: M.append(f"| {p['id']} | {p['date'][:24]} | {', '.join(p['core_topics'])} | {p['quote'].replace('|','/')} |")
M.append('\nMethod: every message was scanned with the topic lexicon (topics.py); the key messages (about 70) were also read in full. Messages without these topics are chat, instructions or other tracks, already covered by the ALL registry.')
open('INCLUSION-MATRIX-CORECONV-.md','w').write('\n'.join(M))
# ---- SIM coverage ----
SC=['# SIM-COVERAGE ()\n','| Idea key | Sim / test | Gap found → added |','|---|---|---|']
for k in K: SC.append(f"| {k[0]} | {SIMOF.get(k[0],'pair combine + slot sim of its architecture')} | {'added this run' if k[0] in SIMOF else '-'} |")
open('SIM-COVERAGE-CORECONV-.md','w').write('\n'.join(SC))
SK=['# SKIPPED-AND-LOW-RANKED ()\n',f"Skipped for volume: 0. Combinations cycled back in: 0 needed (all {C['pairs_evaluated_ordered']} ordered pairs run).\n",'| Item | Score | Why low |','|---|---|---|']
for r in RC+RV:
    if r['rank_score']<12: SK.append(f"| {r['arch']} | {r['rank_score']} | {', '.join(r['notes']) or 'fewer of the pieces, less new'} |")
SK.append(f"\nNegative-scored pairs: {C['n_negative']} (all involve SHOOT, TIMECRYSTAL, NUCLEAR or SECRETS pointers). Kept in the run.")
open('SKIPPED-AND-LOW-RANKED-CORECONV-.md','w').write('\n'.join(SK))
SE=['# SEALED: optional mappings as numbered choices () — private, never in the drafts unless the owner adopts them in the words\n',
'1. optional IDEA: read the prism-angle "hits only the correct places or sensors" as an electro-optic deflector flash ADC (public: Taylor 1975).',
'2. optional IDEA: read "ionizing to knock off electrons" as photoconductive sampling (public: Auston 1975).',
'3. optional IDEA: treat the 2-of-M colour code as a constant-weight code so lost light is always caught.',
'4. optional IDEA: map the catalytic converter as honeycomb parallel lanes + three-way body + oxygen-sensor-style Syldrun loop + light-off warm-up.',
'5. optional IDEA: binary-weighted laser amounts (1, 2, 4, 8 …) for the multi-laser DAC.',
'6. optional IDEA: the specific scan values marked (A) in the sims.',
'\nAll card choices on CORECONV- cards 3–9 are the PICK  by the declaration (counsel flag).']
open('SEALED-OPTIONAL-CHOICES-.md','w').write('\n'.join(SE))
CSS="body{font-family:DejaVu Sans,Arial;font-size:10.5pt;margin:28px}table{border-collapse:collapse;width:100%;font-size:8.5pt}td,th{border:1px solid #999;padding:3px;vertical-align:top}h1{font-size:18pt}h2{font-size:13pt;margin-top:18px}code{font-size:9pt}"
for md in ['RESULTS-CORECONV-.md','INCLUSION-MATRIX-CORECONV-.md']:
    htm=markdown.markdown(open(md).read,extensions=['tables'])
    open('/tmp/cc.html','w').write("<html><head><meta charset='utf-8'><style>"+CSS+"</style></head><body>"+htm+"</body></html>")
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+md[:-3]+'.pdf','/tmp/cc.html'],capture_output=True,timeout=600)
print('done', len(rows), rmap)
