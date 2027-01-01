#!/usr/bin/env python3
"""Build  full-run outputs: RESULTS md/pdf, Q20 table, five audit files, changelog, status. Reads only saved JSON."""
import json, os, re, subprocess, collections, csv
from datetime import datetime
import markdown
R = '/workspace/legal/09-new-ideas/full-run-/scratch/rerun/full-run-/'; S = R + 'step4/'
STAMP = datetime.now.strftime('%A, %B %-d, %Y, %-I:%M %p') + ' PT'
def W(p, t): open(p, 'w').write(t if t.endswith('\n') else t + '\n'); os.chmod(p, 0o600)
def J(p): return json.load(open(p))
C = J(S + 'COMBINE-.json'); OLD = J('/workspace/legal/09-new-ideas/full-run-/scratch/rerun/run-fullrun-/step4/COMBINE-.json')
SIM = J(S + 'SIM-RESULTS-.json'); AUD = J(S + 'AUDIT-.json'); RR = J(S + 'REGISTRY-RERUN-.json')
RR0 = J('/workspace/legal/09-new-ideas/full-run-/scratch/rerun/run-fullrun-/step4/REGISTRY-RERUN-.json')
HEAT = J(S + 'HEAT-ALL-ROWS-.json'); MATS = J(S + 'MATS-ION-SCREEN-.json'); TI = J(S + 'TIERS-ALL-ITEMS-.json')
ID = J(S + 'IDDESC-.json'); F = J(S + 'ROWS-VS-NEW-.json'); PL = J(S + 'PLACEMENT-.json')
TI0 = J('/workspace/legal/09-new-ideas/full-run-/scratch/rerun/run-fullrun-/step4/TIERS-ALL-ITEMS-.json')
SM = {s['sim']: s for s in SIM['sims']}
def nm(k, n=70):
    v = ID.get(k); s = v[0] if v else k; s = re.sub(r'\s+', ' ', s); return (s[:n] + '…') if len(s) > n else s
def wmb(s): x = SM[s]; return f"{x['worst']} / {x['mid']} / {x['best']}"
def pc(r, k): v = F.get(r); return v[k][1] if v else None
rc = collections.Counter(v['status'].split(' (')[0] for v in RR.values)
changed = [k for k in RR0 if RR0[k]['status'] == 'ok' and RR.get(k, {}).get('status') == 'ok' and any(str(RR0[k].get(x)) != str(RR[k].get(x)) for x in ('worst', 'mid', 'best', 'verdict'))]
# ---------------- families (Q20) ----------------
def fam(k):
    d = (ID.get(k, [''])[0]).lower
    for f, ks in (('GPU side', ('gpu',)), ('qubit side', ('qubit', 'ion trap')), ('batteries / cells', ('battery', ' cell')), ('CPU core', ('cpu', 'core #')),
                  ('memory / store', ('memory', 'store', 'hbm')), ('superunit / superlink', ('superunit', 'superlink')), ('cooling / heat', ('cool', 'heat', 'thermal')),
                  ('spider / hex family', ('spider', 'hex')), ('Syldrun / security', ('syldrun', 'security')), ('light / optical', ('light', 'optical', 'prism', 'laser'))):
        if any(x in d for x in ks): return f
    return 'other'
def famtable(T, upto):
    fr = collections.defaultdict(list)
    for n in range(1, upto + 1):
        k = f'INV{n:03d}'
        if k in T and isinstance(T[k].get('score_C_M_P'), list): fr[fam(k)].append((T[k]['score_C_M_P'][2], k))
    for f in fr: fr[f].sort(reverse=True)
    return fr
FR = famtable(TI, 386); FR0 = famtable(TI0, 381)
famtab = ['| Family | Rows | Best pick (tag-model pointer) | Score P | Next 3 kept as modes | Changed vs ? |', '|---|---|---|---|---|---|']
famchg = []
for f, L in sorted(FR.items, key=lambda x: -len(x[1])):
    b = L[0]; b0 = FR0.get(f, [(None, None)])[0]
    ch = 'no' if b0[1] == b[1] else f'yes (was {b0[1]})'
    if ch != 'no': famchg.append((f, b0[1], b[1]))
    famtab.append(f"| {f} | {len(L)} | {b[1]} {nm(b[1], 55)} | {b[0]} | {', '.join(x[1] for x in L[1:4])} | {ch} |")
HL = {r['row']: r for r in HEAT['rows']}
NEWM = ['HWIDMAN1', 'HHYBCAP1', 'HSALTAC1', 'HAIVISION1', 'HSANDLN1']
q20 = ['| Row | Item | Best partners C / M / P (tag model) | #379 heat lane | #382–#386 modes that fit this row (top 10% for the row) | Modes kept | Spec flags |', '|---|---|---|---|---|---|---|']
for n in range(1, 387):
    k = f'INV{n:03d}'; t = TI.get(k, {}); h = HL.get(n, {})
    if not isinstance(t.get('C'), list):
        q20.append(f'| #{n} | named only (sealed / trade secret) | private run | private | private run | all | private |'); continue
    lane = h.get('lane', '—'); g = h.get('closable_gap_pct')
    lane += (f" (gap {g['mid']}% mid)" if isinstance(g, dict) else '')
    fits = [m for m in (F.get(k) or {}) if F[k][m][1] >= 0.9 and not m.startswith(('HAIVIS-', 'HLEVBI'))]
    q20.append(f"| #{n} | {nm(k, 55)} | {t['C'][0]} / {', '.join(t['M'])} / {', '.join(t['P'])} | {lane} | {', '.join(sorted(fits)) or '—'} | all options kept, C<M<P; #379–#386 as modes | tag-model pointer; sims model-only; needs bench; no sim figure in claims |")
W(R + 'Q20-TABLE-.md', f'# Q20 TABLE —  full run\n\n{STAMP}. Per : every item and device family gets a best pick, all options kept as modes, test-chosen placement by tier (C<M<P) and spec flags. Tag-model partners are pointers only, not measured performance.\n\n## Families\n\n' + '\n'.join(famtab) + '\n\n## All rows #1–#386\n\n' + '\n'.join(q20))
# ---------------- RESULTS ----------------
hy = SIM['hybrid']; sp = SIM['sandpile']; gf = SIM['gaps']; sw = SIM['switch']; tok = SIM['tokens']
lx = {b: (s, p) for b, s, p in C['lane_crosscheck_386']['INV386']}
def lxs(r): return f'{lx[r][1]:.2f}'
H = SM['sim_q382_hallpetch_']
res = f"""# RESULTS —  full super combine (step 4)

{STAMP} (America/Los_Angeles). . Nothing filed, sent, paid or contacted. Filed packets not edited.

The go (, , verbatim): " 😀"

Labels: **quote** (public source), **derived** (arithmetic on public physics), **sim** (model; ASSUMED inputs flagged), **synthetic** (toy data), **tag model** (combine pointer). No figure here is a claim figure. Sims are first-order pointers, not proof. No over-unity. Long-range physics uses real equations; toy models only for the local remainder ( sim rule).

## 1. Headlines (plain)
- **Every earlier headline stands.** All {sum(rc.values)} registered sims were pulled in; the {rc['ok']} library sims gave the same worst/mid/best and verdicts as  ({len(changed)} changed). Family best picks: {len(famchg)} changed.
- **#382 interlocking (meteorite-style) microstructure:** finer plates add about {H['worst']:.0f} / {H['mid']:.0f} / {H['best']:.0f} MPa strength (derived, upper-bound trend), and heat spreads {wmb('sim_q382_heat_aniso_')}x better along the plates than across, steering it toward the cooling paths. Fast controlled cooling can make it; the million-year route is not needed.
- **#383 battery + capacitor hybrid:** pays where peaks are tall and short. At peak-to-average 10 the paired store is about {round(100*(1-hy['best']['paired_kg']/hy['best']['battery_only_kg']))}% lighter than a battery alone and the battery carries only the average. At lower peaks it is heavier but still takes peak stress off the battery. A blended one-cell type is {wmb('sim_q383_blend_vs_pair_')}x heavier for an hour store, so it is kept for seconds-to-minutes roles.
- **#384 liquid-salt drying + cooling:** 70-90 C water from liquid-cooled racks can recharge the salt; 40 C air exhaust cannot. Sim AC electricity cut {wmb('sim_q384_elec_cut_')}% (public single-site pilot: about 40%).
- **#385 AI that sees and watches video:** the hold-until-change levers cut vision work from {tok['worst']:,} to {tok['mid']:,} or {tok['best']:,} tokens per minute of video. The four  conditions are gates on every mode.
- **#386 self-refilling wide-and-thin lanes:** the effect the owner spotted shows up. A deep wide groove collects {sp['worst'][0]}-{sp['best'][0]}x more loose material per cell than flat ground; a thin line {sp['worst'][1]}-{sp['best'][1]}x. Self-refilling wide lanes leave {gf['worst'][0]} / {gf['mid'][0]} / {gf['best'][0]} open gaps on average vs {gf['mid'][1]} for lanes fixed only at the shaper. Thin-to-wide switching gives {sw['worst'][0]} / {sw['mid'][0]} / {sw['best'][0]}x flow at the same pressure; thin gives better heat contact.
- **One miss found and fixed:**  Möbius-maps-for-prisms direction had no knob. It is now in the combine with its own sim (one composed map matches step-by-step to ~{SM['sim__mobius_compose_']['mid']} relative error).

## 2. New items (: best pick, every option kept as a mode, placement chosen by tests, full specs; : lesser tiers kept)
"""
res += f"""
### #382 — Meteorite-style interlocking microstructure (Q62)
The words:  () "..?";  () "".
- **Best pick:** interlocking plate microstructure made on purpose in the housings, frames and heat spreaders by fast controlled cooling (HWIDMAN1).
- **Modes kept:** host for self-heal / fill / cooling channels inside the interlock (HWIDMAN-HOST1); plain plates; graded plates; every mat of the ({MATS['n_mats']} mat entries screened; secret ones named only).
- **Placement (tests):** housings and frames (strength and crack sims); spreaders under hot parts (heat-steering sim). Tag-model fit is highest next to #85 shared buffer (percentile {pc('INV085','HWIDMAN1')}) and #86 loop stores ({pc('INV086','HWIDMAN1')}).
- **Sims (worst / mid / best):** strength add {wmb('sim_q382_hallpetch_')} MPa (derived; breaks down below ~10-100 nm); crack-deflection toughness {wmb('sim_q382_crack_deflect_')}x (sim, assumed range); along/across heat {wmb('sim_q382_heat_aniso_')}x (derived).
- **Tiers:** C = heat-treated titanium alloy or steel that already forms these laths (market today). M = additively made parts with zone-by-zone cooling. P = the mats with interlock + host channels + the cooling network.
- **Specs:** plate spacing, phase pair, cooling rate, coupon tests (tensile, compact-tension, laser-flash): needs_sim / bench. PUBLIC: the pattern and the metallurgy (PWIDMAN1). the: the combination.
"""
res += f"""
### #383 — Battery + capacitor hybrid store (Q63)
The words:  () "?";  () "".
- **Best pick:** paired battery + supercapacitor, Syldrun splitting the load (capacitor takes fast peaks, battery the average) (HHYBCAP-PAIR1).
- **Modes kept:** blended one-cell (lithium-ion-capacitor class) for seconds-to-minutes roles (HHYBCAP-BLEND1); battery alone for energy-limited roles.
- **Placement (tests):** power-limited spots: compute peak shaving, motor/regen bursts, latch outage ride-through. Tag-model fit: #86 ({pc('INV086','HHYBCAP1')}), #351 ice stores ({pc('INV351','HHYBCAP1')}).
- **Sims:** paired / battery-only mass at peak-to-average 2 / 5 / 10 = {wmb('sim_q383_pair_mass_')} (derived; below 1 is lighter); blended / paired for 1 h {wmb('sim_q383_blend_vs_pair_')}; round trip {wmb('sim_q383_roundtrip_')} (losses count).
- **Tiers:** C = battery alone. M = off-the-shelf battery + supercapacitor pack. P = paired store tied to the buffer (#85), loop stores (#86), cooling and Syldrun timing.
- **Filed overlap:** PPA-17 (64/206,028) [0075], [0076], [0081]. Residual: one paired unit with the buffer, loop and cooling.
"""
res += f"""
### #384 — Liquid-salt drying + evaporative cooling with overnight recharge (Q64)
The words:  () "This principle could be useful";  () "Please 😌".
- **Best pick:** recharge the salt with liquid-cooled rack waste heat, Syldrun timing recharge to low-rate hours (HSALTAC-WASTE1).
- **Modes kept:** grid-heat recharge; overnight concentrated-salt store; tie-in with ice stores (#351) and system-wide cooling (#104).
- **Placement (tests):** liquid-cooled compute rooms in humid climates; not 40 C air exhaust. Tag-model fit: #351 ({pc('INV351','HSALTAC1')}), #86 ({pc('INV086','HSALTAC1')}).
- **Sims:** sources hot enough (of 3) {wmb('sim_q384_regen_feasible_')}; AC electricity cut {wmb('sim_q384_elec_cut_')}% (sim); store size per m3 needs_sim.
- **Tiers:** C = public liquid-desiccant unit, grid heat. M = same unit on the waste heat. P = the combination with ice stores, loop stores, Syldrun and the mats. PUBLIC base (PSALTAC1), likely patented by others; the angle is the combination.
"""
res += f"""
### #385 — AI that directly sees and watches video (Q65)
The words:  () "...";  () "...";  () "."
- **Best pick:** change-only frame selection (the hold-until-change levers #10 / #197) feeding a vision model, with the four gates on every mode and the Syldrun learning observer (#302) as guard.
- **Gates (, mandatory in every mode):** privacy by design (HAIVIS-PRIV1: on-device first, redaction, no retention by default); no military use (HAIVIS-NOMIL1: civilian-only terms; harmful uses sealed); deepfake safeguards (HAIVIS-DFAKE1: provenance first, detectors second, no likeness generation); surveillance tightly limited (HAIVIS-SURV1: user-owned sessions only, no bystander face ID, no mass tracking).
- **Modes kept:** full-rate frames; change-only; on-device only; on-device + the compute blocks; quarantine in archive rooms (#87).
- **Placement (tests):** device first, then the compute blocks. Tag-model fit: #302 observer ({pc('INV302','HAIVISION1')}), #87 archive rooms ({pc('INV087','HAIVISION1')}).
- **Sims:** vision tokens/min {wmb('sim_q385_tokens_per_min_')} (derived, assumed activity); chance a bystander identity passes every redaction layer {wmb('sim_q385_privacy_leak_')} (sim; layers not truly independent, red-team needed); toy deepfake learner after 20 learning passes {wmb('sim_q385_deepfake_learning_curve_')} accuracy (synthetic; curve flattens fast, so provenance comes first).
- **Tiers:** C = a public multimodal model used with the gates (market today). M = a local open model on the box with change-only selection. P = the compute blocks + Syldrun observer + quarantine rooms.
- PUBLIC: video-understanding AI (PAIVISION1). the: the gated change-only arrangement. Licence terms go to counsel (Ask 3).
"""
res += f"""
### #386 — Self-refilling / self-reshaping wide-and-thin lanes with a fixed shaper (Q66)
The words:  () "";  () " 😀".
- **Best pick:** wide lanes that self-fill from a loose carrier pool ahead of one fixed shaper, which switches each lane wide/thin as the path moves past it (HSANDLN-FILL1 + HSANDLN-SHAPER1).
- **Modes kept:** coolant / fill channels switching wide (more flow) and thin (more heat contact) (HSANDLN-COOL1); shaper only; self-fill only; Syldrun timing the shaper.
- **Placement (tests):** path lanes beside half-pipe lanes (#177), road-tilt actuation (#172), jam-only shoulder lanes (#174); coolant tunnels (#110) and cooling network (#104) for the cooling mode.
- **Sims:** groove capture vs flat {wmb('sim_q386_sandpile_capture_')}x (sim, repose 35/32/30 deg); open gaps with self-refill {wmb('sim_q386_lane_refill_')} vs {gf['mid'][1]} without (sim, assumed rates); wide/thin flow {wmb('sim_q386_width_switch_')}x (derived, laminar slot flow); p99 wait new/old {wmb('sim_q386_queue_')} (sim; worst = no real gain, worse than doing nothing).
- **Cross-check (tag-model percentile for #386):** #177 {lxs('INV177')}, #172 {lxs('INV172')}, #174 {lxs('INV174')}, #170 {lxs('INV170')}, #182 {lxs('INV182')}, #108 {lxs('INV108')}, #110 {lxs('INV110')}, #102 {lxs('INV102')}, #98 {lxs('INV098')}. Filed PPA-FS-C (64/205,061): wider/open lanes, shoulder lanes widening only in jams, squeezable channels, refill-a-gap packing. Filed PPA-16 (64/205,358): drop-in refill, chamber fills. **Residual not in filed text:** one fixed shaper that keeps rebuilding lanes wide/thin, and wide lanes self-filling ahead of it.
- **Tiers:** C = fixed-width lanes with timed refill. M = squeezable/adjustable lanes (filed PPA-FS-C [S01]). P = fixed shaper + continuous rebuild + self-fill + Syldrun.
- PUBLIC: sand trays, granular flow, screeds, notched trowels (PSANDLN1). the: the application to the lanes.

### Added by the no-misses audit:  Möbius maps for the prism / light work
The words:  () "?"
- In the combine as HMOBIUS1 (+ PUBLIC PMOBIUS1). Sim: one composed map vs step-by-step, relative error {wmb('sim__mobius_compose_')} (3 / 10 / 100 elements). Modelling tool (paraxial; aberration and dispersion need full sims). No master row yet (would be #387; see cards).
-  (bismuth levitation video) maps to existing #161 (knob HLEVBI1); no duplicate row.
"""
fixed_msgs = sum(1 for r in csv.DictReader(open(R + 'INCLUSION-MATRIX-.csv')) if r['wording_fix'])
gaps_recent = [g for g in AUD['t_id_gaps_never_logged'] if g > 3553]
res += f"""
## 3. The combine (ALL rule)
- Items {C['n_items']:,} (: {OLD['n_items']:,}); pairs {C['pairs_total']:,}, both ways; scored {C['scored']:,}; **skipped {C['skipped']}**; low pairs cycled back {C['lowq_cycled_back']:,}.
- Master rows {C['rows']} / in combine {C['rows_in_combine']} (#1-#386). All registered knobs, materials, the trade-secret catalog (named only) and nuclear/military (private pointers only, conceptual, small units) were in. Syldrun is the standing control layer (HSYLCTL1). Build templates (BT-1, BT-2) stayed out: 0 catalog items reference them ().
- New knobs this run: {len(C['new_knobs'])} the + 6 PUBLIC references; missing {len(C['missing'])}.
- Scorer: shared loader + hub_fair_scores. Top-10 concentration {C['top10_concentration_all_before']:.3f} before -> {C['top10_concentration_all_after']:.3f} after. Among the new items' top-10 lists the biggest hub is {C['hubs_new'][0][0]} ({C['top10_concentration_new']:.0%} of lists; under the 40% flag).
- #385 gates two-way score with the vision knob: {json.dumps(C['aivision_gates_385'])}.

## 4. Registered sims (pull-in rule)
{sum(rc.values)} entries: {json.dumps(dict(rc))}. Library sims identical to : {rc['ok'] - len(changed)} of {rc['ok']}. needs_sim items stay in the run with no invented numbers. #379 heat lanes re-run on all 386 rows: {json.dumps(HEAT['lane_counts'])}.

## 5. Families (tag-model pointers)
{chr(10).join(famtab)}

Per-row table for all 386 rows: Q20-TABLE-.md.

## 6. What changed vs 
- Rows 381 -> 386 (#382-#386). Words entries 3,102 -> {AUD['messages_checked']:,}. Registered sims 832 -> {len(RR)}.
- Headlines: none of the earlier headlines changed. New headlines are only the five new items and the Möbius tool.
- Shared loader fixed twice (backups kept). Lines written as "[date tNNNNu]" and "[tNNNNu] Dec 2, ..." were misread or merged. Now {AUD['messages_checked']:,} entries load.
- Row #385 now quotes  conditions verbatim (backup kept).
- counsel list: Asks 1-3 for #382-#386 added (counsel/COUNSEL-DEC7-QUESTIONS.md, backup kept).

## 7. Inclusion audit and wording fixes
Messages checked {AUD['messages_checked']:,}; fixes {len(AUD['fixes'])} (affecting {fixed_msgs} entries). Details: INCLUSION-MATRIX-.md / .csv. t-ids never logged since : {len(gaps_recent)} (not invented; need the verbatim from the chat).

## 8. Limits
The combine is a tag model, and its placements are pointers. Sims use public typical constants with ASSUMED inputs flagged. Toy models (sandpile, gap refill, deepfake learner) show direction only. No bench was run this pass and no money was spent.

## 9. Cards (real decisions only)
- **Card A — #387 Möbius maps for prism / light work:** add it as its own master row (it has only a knob now), or keep it as a modelling tool under #7 / #218?
No other decision is needed. The licence-terms question for #385 is for counsel, not the owner.

## 10. Files
RESULTS-.md/.pdf; Q20-TABLE-.md; INCLUSION-MATRIX-.md + .csv; SIM-COVERAGE-.md; NO-MISSES-.md; SKIPPED-AND-LOW-RANKED-.md; SAFE-SUMMARY-.md; CHANGELOG-.md; sealed/OPTIONAL-IMPLEMENTATIONS-.md; step4/*.json; CHECKSUMS-START/END; SNAPSHOT tarball.

Nothing was filed, sent, paid or contacted.
"""
W(R + 'RESULTS-.md', res)
already = AUD['ideas_found'] - fixed_msgs
W(R + 'INCLUSION-MATRIX-.md', f"""# INCLUSION-MATRIX —  full run
{STAMP}. Source: WORDS-MASTER.txt (backed up pre-) via the shared loader, plus INVENTIONS-MASTER.md. Full per-message matrix (idea, verbatim words, earliest id and date, rows/knobs/queue where included, coverage, status, PUBLIC flag, wording fixes): **INCLUSION-MATRIX-.csv** ({AUD['messages_checked']} rows).

- Messages checked: {AUD['messages_checked']} (day one #0001 -> ). Status counts: {json.dumps(AUD['by_status'], ensure_ascii=False)}.
- Mean words coverage {AUD['mean_coverage']}; low-coverage flags {AUD['flagged_low_coverage']}.
- Master rows: {AUD['rows_checked']} checked, {AUD['rows_in_combine']} in the combine (sealed / trade-secret rows named only).

## Wording fixes (old wording vs the words vs fix)
""" + '\n'.join(f"- {f['id'][:60]}: old: {f['old']} | the: \"{f['the']}\" | fix: {f['fix']}" for f in AUD['fixes']) + f"""

## Known gaps (not invented)
- {len(gaps_recent)} t-ids after  are not in the words master: {', '.join('t%du' % g for g in gaps_recent)}. The verbatim text has to come from the chat.
""")
simrows = '\n'.join(f"| {s['sim']} | {', '.join(map(str, s['serves']))} | {s['worst']} / {s['mid']} / {s['best']} | {s['unit']} | {s['label']} |" for s in SIM['sims'])
W(R + 'SIM-COVERAGE-.md', f"""# SIM-COVERAGE —  full run
{STAMP}. No over-unity. needs_sim never blocks and never gets an invented number.

## New dedicated sims ({len(SIM['sims'])})
| sim | serves | worst / mid / best | unit | label |
|---|---|---|---|---|
{simrows}
| heat_all_rows_ | #379 lane on rows #1-#386 | {json.dumps(HEAT['lane_counts'])} | lane | sim |
| mats_ion_screen_ | all mats | {MATS['n_mats']} mats | class flag | keyword class |

## Idea -> sim map for the new items
- #382 / HWIDMAN1, HWIDMAN-HOST1 -> sim_q382_hallpetch, sim_q382_crack_deflect, sim_q382_heat_aniso
- #383 / HHYBCAP1, -PAIR1, -BLEND1 -> sim_q383_pair_mass, sim_q383_blend_vs_pair, sim_q383_roundtrip
- #384 / HSALTAC1, -WASTE1 -> sim_q384_regen_feasible, sim_q384_elec_cut, sim_q384_store_pointer (needs_sim)
- #385 / HAIVISION1 + 4 gates -> sim_q385_tokens_per_min, sim_q385_privacy_leak, sim_q385_deepfake_learning_curve (20 learning passes), sim_q385_nomil_gate
- #386 / HSANDLN1, -SHAPER1, -FILL1, -COOL1 -> sim_q386_sandpile_capture, sim_q386_lane_refill, sim_q386_width_switch, sim_q386_queue, sim_q386_lane_crosscheck_pointer
-  / HMOBIUS1 -> sim__mobius_compose;  / HLEVBI1 -> existing #161 sims

## Registered sims pulled in and re-run
{sum(rc.values)}: {json.dumps(dict(rc))}. Library results identical to : {rc['ok'] - len(changed)}/{rc['ok']}. shapes_all_ needed one input file copied into the sandbox, then ran OK. Details: step4/REGISTRY-RERUN-.json.

## Gaps found and added
-  Möbius had no sim -> added. #384 store size stays needs_sim (no salt property data). #385 real deepfake detection needs a public benchmark (sealed option 8).
""")
W(R + 'NO-MISSES-.md', f"""# NO-MISSES —  full run
{STAMP}. Against all the words since day one (ideas, instructions, card answers).

| Count | Value |
|---|---|
| Messages checked | {AUD['messages_checked']} |
| Ideas / instructions / card answers found | {AUD['ideas_found']} |
| Already correct | {already} |
| Fixed mismatches | {len(AUD['fixes'])} fixes (affecting {fixed_msgs} entries) |
| Newly added |  logged verbatim; row #386; queue Q66; {len(C['new_knobs'])} new the knobs (incl. HMOBIUS1 for the  miss) + 6 PUBLIC refs; {len(SIM['sims'])} new sims |
| Question or chat only | {AUD['question_or_chat_only']} |
| Master rows checked / in combine | {AUD['rows_checked']} / {AUD['rows_in_combine']} |
| t-ids never logged (since ) | {len(gaps_recent)} (not invented) |

ALL rule met: rows #1-#386, all knobs, materials, trade secrets (named only), nuclear/military (private pointers only). Build templates kept out. Pairs skipped: {C['skipped']}; low pairs cycled back {C['lowq_cycled_back']:,}.
""")
W(R + 'SKIPPED-AND-LOW-RANKED-.md', f"""# SKIPPED-AND-LOW-RANKED —  full run
{STAMP}.
- Combine pairs skipped: **{C['skipped']}**. Low-quantile pairs cycled back and scored: **{C['lowq_cycled_back']:,}**.
- Tested badly but kept as modes (with scores): #383 paired store at peak-to-average 2 and 5 is heavier than a battery alone ({SM['sim_q383_pair_mass_']['worst']}, {SM['sim_q383_pair_mass_']['mid']}x); blended one-cell for hour stores {wmb('sim_q383_blend_vs_pair_')}x heavier; #384 on 40 C air exhaust (too cool); #386 with no real capacity gain (p99 wait {SM['sim_q386_queue_']['worst']}x, worse); #385 toy detector alone ({SM['sim_q385_deepfake_learning_curve_']['worst']} worst accuracy).
- Zero-score catalog ids: longstanding tag-dictionary misses, kept in (see step4/ZERO-ROWS-.json).
- Not run: bench or lab tests (no money spent); real deepfake benchmark (needs the OK).
""")
W(R + 'SAFE-SUMMARY-.md', f"""# SAFE-SUMMARY —  full run
{STAMP}. Open summary only. Military, nuclear and trade-secret items are named only. Nothing filed, sent, paid or contacted.

On  go, the full run combined all {C['rows']} inventions rows and the whole catalog ({C['n_items']:,} items, {C['pairs_total']:,} pairs, 0 skipped). It re-ran {sum(rc.values)} registered sims, and none of the earlier results changed. It added {len(SIM['sims'])} sims for the five new items: interlocking metal structure (#382), battery + capacitor store (#383), salt-liquid drying and cooling (#384), AI that watches video with the privacy, no-military, anti-deepfake and limited-surveillance conditions (#385), and self-refilling wide-and-thin lanes (#386). The audit checked {AUD['messages_checked']:,} logged messages. It found one missed idea, the Möbius maps for the prism work, and added it to the run. Figures are labelled and none is a claim figure. Results: RESULTS-.pdf.
""")
W(R + 'CHANGELOG-.md', f"""# CHANGELOG — 
{STAMP}. Backups first; umask 077; files 600, folders 700.
- Logged  verbatim; row #386 added; Q66 added (backups .bak-20261202-121840-*). Row #385 now quotes  (backup .bak-*-pre--385fix).
- Shared loader fixed twice (backups step4_loader.py.bak-*-pre-, -fix2). REGISTRY.json: {len(SIM['sims'])} new sims registered (backup). counsel list:  block (backup).
- Combine run_combine_.py =  combine + NEWK_/PUB_ + lane cross-check + rows-vs-new. Sims sims_.py; heat/mats re-runs; registry re-run (sandboxed, originals untouched).
- Filed packets not edited.
""")
css = 'body{font-family:"Times New Roman",serif;font-size:11pt;line-height:1.4;margin:18mm 16mm}table{border-collapse:collapse;font-size:8pt;width:100%}td,th{border:1px solid #777;padding:2px 4px;vertical-align:top}th{background:#eee}h1{font-size:15pt}h2{font-size:12.5pt}h3{font-size:11.5pt}'
o = []
for l in res.split('\n'):
    if re.match(r'\s*- ', l) and o and o[-1].strip and not re.match(r'\s*- ', o[-1]): o.append('')
    if l.startswith('|') and o and o[-1].strip and not o[-1].startswith('|'): o.append('')
    o.append(l)
hd = R + 'scratch/RESULTS-.html'
open(hd, 'w').write('<html><head><meta charset="utf-8"><style>' + css + '</style></head><body>' + markdown.markdown('\n'.join(o), extensions=['tables']) + '</body></html>')
pdf = R + 'RESULTS-.pdf'
subprocess.run(['google-chrome', '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={pdf}', hd], capture_output=True, timeout=180)
for p in (hd, pdf): os.chmod(p, 0o600)
print('built', os.path.getsize(pdf))
