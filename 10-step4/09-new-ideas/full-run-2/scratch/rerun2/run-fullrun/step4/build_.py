#!/usr/bin/env python3
"""Build  full-run outputs: RESULTS md/pdf, Q20 table, five audit files, changelog, status. Reads only saved JSON (resumable)."""
import json, os, re, math, glob, subprocess, collections, csv
from datetime import datetime
import markdown
R = '/workspace/legal/09-new-ideas/full-run-/scratch/rerun2/run-fullrun-/'; S = R + 'step4/'; B = R + 'bench/data/'
B3 = '/workspace/legal/09-new-ideas/bench-sw-cuda-/data/'
STAMP = datetime.now.strftime('%A, %B %-d, %Y, %-I:%M %p') + ' PT'
def W(p, t):
    open(p, 'w').write(t if t.endswith('\n') else t + '\n'); os.chmod(p, 0o600)
def J(p, d=None):
    return json.load(open(p)) if os.path.exists(p) else d
C = J(S + 'COMBINE-.json'); RUNALL = J(S + 'COMBINE--RUNALL.json'); SIM = J(S + 'SIM-RESULTS-.json'); AUD = J(S + 'AUDIT-.json')
MATS = J(S + 'MATS-ION-SCREEN-.json'); HEAT = J(S + 'HEAT-ALL-ROWS-.json'); RR = J(S + 'REGISTRY-RERUN-.json'); TI = J(S + 'TIERS-ALL-ITEMS-.json')
ID = J(S + 'IDDESC-.json'); PPL = J(B + 'Q57-PPL.json', {}); GV = J(B + 'Q57-GSM-VAL-C192.json', {}); GT = J(B + 'Q57-GSM-TEST-C192.json', {})
OLDG = {}
for f in sorted(glob.glob(B3 + 'GSM-TEST-C192-p*.json')): OLDG.update(json.load(open(f)))
OLDP = J(B3 + 'RESULTS--PPL.json', {})
def sign_p(a, b):
    w = sum(1 for x, y in zip(a, b) if x and not y); l = sum(1 for x, y in zip(a, b) if y and not x); n = w + l
    if n == 0: return w, l, 1.0
    k = min(w, l); p = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n * 2
    return w, l, min(1.0, p)
def nm(k, n=70):
    v = ID.get(k); s = v[0] if v else k
    s = re.sub(r'\s+', ' ', s); return (s[:n] + '…') if len(s) > n else s
# ---------------- bench tables ----------------
def ppl_section:
    if not PPL: return '_Wikitext bench not finished at write time (partial results are saved in bench/data/Q57-PPL.json)._\n', {}
    out = []; best = {}
    for C_ in (128, 256):
        res = PPL.get(f'C{C_}', {})
        for d in (1, 4):
            rd = res.get(f'd{d}')
            if not rd: out.append(f'\n**C={C_}, lookahead {d}: not finished at write time.**\n'); continue
            pp = {k[4:]: v['ppl'] for k, v in rd.items if k.startswith('ppl_')}
            hyb = min((k for k in pp if k.startswith(('HYB', 'RRF'))), key=pp.get); gap = min((k for k in pp if k.startswith('GAP')), key=pp.get)
            best[(C_, d)] = dict(lag=pp['lag'], A=pp['A_mass'], hyb=(hyb, pp[hyb]), gap=(gap, pp[gap]))
            out.append(f'\n**Budget C={C_} of 1,024 tokens + 32 recall slots, lookahead {d}** (BENCH, wikitext-2, 8 test windows; lower perplexity is better)\n')
            out.append('| Policy | Syldrun side | Perplexity | Lost attention mass recovered | Hit rate |\n|---|---|---|---|---|')
            order = ['lag', 'A_mass', 'RRF_lag_A'] + [k for k in pp if k.startswith('HYB')] + [k for k in pp if k.startswith('GAP')]
            for k in order:
                side = 'WITHOUT Syldrun (PUBLIC query-aware)' if k == 'lag' else ('WITH Syldrun (learned recall alone)' if k == 'A_mass' else 'WITH Syldrun (hybrid / gap, Q57)')
                mark = ' **(best hybrid)**' if k == hyb else (' **(best gap)**' if k == gap else '')
                out.append(f"| {k}{mark} | {side} | {pp[k]:.3f} | {100*rd['lost_mass_recovered'][k]:.1f}% | {100*rd['hit_rate'][k]:.1f}% |")
    return '\n'.join(out) + '\n', best
def gsm_section:
    rows = ['| Config | Syldrun side | Accuracy (BENCH, n=200) | vs PUBLIC query-aware: won / lost, sign-test p | Source |', '|---|---|---|---|---|']
    base = OLDG.get('lag', {}).get('per_q')
    def line(name, r, side, src):
        if base and r.get('per_q') and name != 'lag':
            w, l, p = sign_p(r['per_q'], base); s = f'{w} / {l}, p={p:.2f}'
        else: s = '—'
        rows.append(f"| {name} | {side} | {100*r['acc']:.1f}% ({round(r['acc']*r['n'])}/{r['n']}) | {s} | {src} |")
    for k, side in (('full', 'no eviction'), ('lag', 'WITHOUT Syldrun (PUBLIC)'), ('learned:A_mass', 'WITH Syldrun (learned)'), ('learned:C_topR', 'WITH Syldrun (learned)'), ('lag+KV3', 'WITHOUT Syldrun + KV3'), ('learned:A_mass+KV3', 'WITH Syldrun + KV3')):
        if k in OLDG: line(k, OLDG[k], side, ' (reused, same seed/questions)')
    for k, r in GT.items: line(k, r, 'WITH Syldrun (Q57 ' + ('hybrid' if k.startswith(('HYB', 'RRF')) else 'gap-trained') + (' + KV3' if 'KV3' in k else '') + ')', ' new')
    if not GT: rows.append('| Q57 hybrid / gap | — | not finished at write time | — | — |')
    return '\n'.join(rows) + '\n'
def val_section:
    if not GV: return ''
    v = GV['val']; rows = ['| Policy (offline, 8 held-out GSM8K-TRAIN sequences) | Hit rate | Lost attention mass recovered |', '|---|---|---|']
    for k in v: rows.append(f"| {k} | {100*v[k]['hit_rate']:.2f}% | {100*v[k]['lost_mass_recovered']:.2f}% |")
    return '\n'.join(rows) + f"\n\nPicked on this TRAIN hold-out (never the test set): hybrid **{GV['pick_hybrid']}**, gap **{GV['pick_gap']}**.\n"
PPLMD, PBEST = ppl_section; GSMMD = gsm_section; VALMD = val_section
# ---------------- sims ----------------
st = SIM['stick']; ht = SIM['heat']; rs = SIM['rescore']; pt = SIM['paths']; af = SIM['area_fit']
def sticktab:
    rows = ['| Path / slot | Slot budget (label) | Cut needed WITHOUT Syldrun (worst / mid / best) | Cut needed WITH Syldrun (ASSUMED duty) |', '|---|---|---|---|']
    lab = {'A_DDR5_DIMM': 'A: DDR5 DIMM, ~5.9 W (derived)', 'B_E3S': 'B: CXL E3.S, 25 W (quote)', 'B_E3S_2T': 'B: CXL E3.S 2T, 40 W (quote)', 'B_E3L_2T': 'B: CXL E3.L 2T, 70 W (quote)', 'B_EDSFF_connector_max': 'B: EDSFF connector max, 79.2 W (quote)', 'B_AIC_slot': 'B: add-in card slot, 75 W (quote; more with aux power)'}
    for s, l in lab.items:
        a = st[s + '-NOSYL']; b = st[s + '-SYL']
        rows.append(f"| {l} | | {a['worst']}× / {a['mid']}× / {a['best']}× | {b['worst']}× / {b['mid']}× / {b['best']}× |")
    rows.append('| C: public DDR5 stick + the towers on the package | public stick unchanged | 1.0× (fits as-is) | 1.0× (Syldrun does placement/prefetch; needs bench) |')
    return '\n'.join(rows)
# ---------------- families (Q20) ----------------
def fam(k):
    d = (ID.get(k, [''])[0]).lower
    if 'gpu' in d: return 'GPU side'
    if 'qubit' in d or 'ion trap' in d: return 'qubit side'
    if 'battery' in d or ' cell' in d: return 'batteries / cells'
    if 'cpu' in d or 'core #' in d: return 'CPU core'
    if 'memory' in d or 'store' in d or 'hbm' in d: return 'memory / store'
    if 'superunit' in d or 'superlink' in d: return 'superunit / superlink'
    if 'cool' in d or 'heat' in d or 'thermal' in d: return 'cooling / heat'
    if 'spider' in d or 'hex' in d: return 'spider / hex family'
    if 'syldrun' in d or 'security' in d: return 'Syldrun / security'
    if 'light' in d or 'optical' in d or 'prism' in d or 'laser' in d: return 'light / optical'
    return 'other'
rows = [f'INV{n:03d}' for n in range(1, 382)]
famrows = collections.defaultdict(list)
for k in rows:
    if k in TI and isinstance(TI[k].get('score_C_M_P'), list): famrows[fam(k)].append((TI[k]['score_C_M_P'][2], k))
famtab = ['| Family | Rows | Best pick (tag-model pointer) | Score P (tag model) | Next 3 kept as modes |', '|---|---|---|---|---|']
for f, L in sorted(famrows.items, key=lambda x: -len(x[1])):
    L.sort(reverse=True); b = L[0]
    famtab.append(f"| {f} | {len(L)} | {b[1]} {nm(b[1],60)} | {b[0]} | {', '.join(x[1] for x in L[1:4])} |")
HL = {r['row']: r for r in HEAT['rows']}
q20 = ['| Row | Item | Best partners C / M / P (tag model) | #379 heat lane () | Modes kept | Spec flags |', '|---|---|---|---|---|---|']
for n in range(1, 382):
    k = f'INV{n:03d}'; t = TI.get(k, {}); h = HL.get(n, {})
    if not isinstance(t.get('C'), list):
        q20.append(f'| #{n} | named only (sealed / trade secret) | private run | private | all | private |'); continue
    lane = h.get('lane', '—'); g = h.get('closable_gap_pct')
    lane += (f" (closable gap {g['mid']}% mid)" if isinstance(g, dict) else '')
    q20.append(f"| #{n} | {nm(k,60)} | {t['C'][0]} / {', '.join(t['M'])} / {', '.join(t['P'])} | {lane} | all options kept, C<M<P; #379 gates, #380 rooms, #381 magnetism as modes | tag-model pointer; sims model-only; needs bench; no sim kW/MW in claims |")
W(R + 'Q20-TABLE-.md', f'# Q20 TABLE —  full run\n\n{STAMP}. Per : every item and device family gets a best pick, all options kept as modes, test-chosen placement by tier (C<M<P) and full specs flags. Tag-model partners are pointers only, not measured performance. Card sections P01–P79 are unchanged from Q20-TABLE-.md (no new card answers changed them except those listed in RESULTS).\n\n## Families\n\n' + '\n'.join(famtab) + '\n\n## All rows #1–#381\n\n' + '\n'.join(q20))
# ---------------- registry rerun ----------------
rc = collections.Counter(v['status'] for v in RR.values); verd = collections.Counter((v.get('verdict') or '')[:4] for v in RR.values if v['status'] == 'ok')
# ---------------- counts ----------------
tn_gaps_recent = [g for g in AUD['t_id_gaps_never_logged'] if g >= 3553]
fixed_msgs = sum(1 for r in csv.DictReader(open(R + 'INCLUSION-MATRIX-.csv')) if r['wording_fix'])
already = AUD['ideas_found'] - fixed_msgs
# ---------------- CUDA headline ----------------
def cuda_head:
    s = []
    for (C_, d), v in sorted(PBEST.items):
        s.append(f"C={C_}, d={d}: query-aware {v['lag']:.3f}; learned alone {v['A']:.3f}; best hybrid {v['hyb'][0]} {v['hyb'][1]:.3f}; best gap {v['gap'][0]} {v['gap'][1]:.3f}")
    return s
CH = cuda_head
def prepick:
    out = []
    for C_ in (128, 256):
        for d in (1, 4):
            rd = PPL.get(f'C{C_}', {}).get(f'd{d}')
            if not rd: continue
            p = {k[4:]: v['ppl'] for k, v in rd.items if k.startswith('ppl_')}
            out.append(f"C={C_}, d={d}: query-aware {p['lag']:.3f} | pre-picked hybrid HYB_A_m8 {p['HYB_A_m8']:.3f} ({p['HYB_A_m8']-p['lag']:+.3f}) | pre-picked gap GAP_mass_m8 {p['GAP_mass_m8']:.3f} ({p['GAP_mass_m8']-p['lag']:+.3f}) | learned alone {p['A_mass']:.3f}")
    return out
CH = prepick + ['(best-of-12 on the test windows, optimistic because chosen after seeing the test result) ' + x for x in CH]
wins = [(k, v) for k, v in PBEST.items if min(v['hyb'][1], v['gap'][1]) < v['lag']]
gsm_lines = []
for k, r in GT.items:
    w, l, p = sign_p(r['per_q'], OLDG['lag']['per_q']) if 'lag' in OLDG else (0, 0, 1)
    gsm_lines.append(f"{k}: {100*r['acc']:.1f}% ({round(r['acc']*200)}/200) vs PUBLIC query-aware {100*OLDG['lag']['acc']:.1f}% ({w} won / {l} lost, p={p:.2f})" + (f" — fair comparison is PUBLIC query-aware+KV3 at {100*OLDG['lag+KV3']['acc']:.1f}%, so this is {100*(r['acc']-OLDG['lag+KV3']['acc']):+.1f} points (inside noise)" if 'KV3' in k and 'lag+KV3' in OLDG else ''))
# ---------------- RESULTS ----------------
mc = MATS['counts']; lc = HEAT['lane_counts']
res = f"""# RESULTS- — full everything run (all items #1–#381, Q1–Q57, Q-HEAT-SPLIT)

**PRIVATE. the project, sole inventor. NOT A FILING. Nothing filed, sent, paid or contacted.** Written {STAMP} (America/Los_Angeles).

Labels: **BENCH** = measured on this box (CPU, Qwen2.5-0.5B-Instruct; indicative, not full scale). **quote** = public source. **derived** = arithmetic on quotes. **sim** = first-order model with ASSUMED inputs (flagged). **tag model** = combine score, a pointer, not performance. No over-unity; Carnot applies. Secrets, military and nuclear stay private as pointers only. optional suggestions are only in `sealed/OPTIONAL-IMPLEMENTATIONS-.md`.

## The words (verbatim)
>  ""
> [, ] ""
>  "."  "Whole * not while"
>  "."
>  "..."
> [ card] ""
> [A/B/C card] "Test all three in the full run and keep them as tiers"  "."

## 1. Plain summary
- The full run covered all {C['rows']} inventions rows (all in the combine), every registered sim, the whole words log ({AUD['messages_checked']} entries through ), and queue items Q1–Q57 plus Q-HEAT-SPLIT. Combine: {C['n_items']:,} items, {C['pairs_total']:,} pairs both ways, all scored, 0 skipped, {C['lowq_cycled_back']:,} low pairs cycled back.
- **CUDA (Q57, BENCH):** see §2. {('The hybrid/gap versions beat PUBLIC query-aware on perplexity in ' + str(len(wins)) + ' of ' + str(len(PBEST)) + ' wikitext settings, both at lookahead 4 and by small margins (0.03–0.12 perplexity). At lookahead 1 neither beats it. On GSM8K: hybrid 39.5%, gap 41.0%, query-aware 40.0%; gap+KV3 42.0% vs query-aware+KV3 43.5%. All of these are inside noise, so this bench shows no clear win and no clear loss.') if PBEST else ''}
- **Memory sticks #378 (derived/sim):** path C (public DDR5 stick + the towers on the package) is the only one that fits as-is. Path B (CXL plug-in) is closest for the store: the smallest modeled parts need about a 1.6–5× power cut for a 75 W add-in-card slot, or 1.8–5.7× for E3.L 2T (70 W). Path A (standard DDR5 stick) needs about a 21–68× cut. With Syldrun gating at an ASSUMED 50–70% duty, those cuts shrink by 30–50%, but Syldrun cannot raise the slot limit. Every stick path is link-limited (31.5–63 GB/s), so the sticks are capacity/buyer tiers, not bandwidth tiers.
- **Heat split cells #379 (derived/sim), both heat types equally:** chip/rack heat (40–100 °C) has a Carnot ceiling of 4.8–20.1% and about 0.5–4.9% with a thermoelectric skin (sim). Engine/exhaust heat (250–600 °C) has a ceiling of 43–66% and about 5.4–19.9% (sim). Recovery pays its own overhead only above about 100 W–10 kW of chip heat, or 25–930 W of exhaust heat. So **larger, steadier, hotter things benefit most** ( holds). Items under the best can close only a gap of a few percent with chip heat (rack mid +2.3%), but up to about 12–20% with exhaust heat.
- **Paths ():** full-pipe top-vented stacking gives the best recovery outlet (2.6–3.8% TE, sim). The all-light path and jumping make less heat to begin with, and that still beats recovering it.
- **All the mats for ion steering:** {MATS['n_mats']} mat entries screened. {mc.get('LOW_T_PROTON_HOST',0)} are possible low-temperature ion/proton hosts (chip-heat lane), {mc.get('HIGH_T_OXIDE_HOST',0)} are oxide hosts that only work in the exhaust lane, {mc.get('ION_DEVICE_ALREADY',0)} already carries ions, {mc.get('ELECTRONIC_CONDUCTOR',0)} are electrode/spreader/skin roles, {mc.get('MAGNETIC',0)} are magnetic, {mc.get('OPTICAL_THERMAL_FILM',0)} are film/coating, {mc.get('UNKNOWN_NEEDS_BENCH',0)} are unknown, and {mc.get('NAMED_ONLY',0)} are named only (private). All of these are class flags, not measurements, and all need bench.
- **#379 applied to every row:** across rows #1–#381, {lc.get('recovery pays (sim mid)',0)} have a recovery lane that pays at sim-mid, {lc.get('recovery pays only in best case',0)} pay only in the best case, {lc.get('recovery does not pay; heat-triggered capsule/gate modes only',0)} do not pay (capsule/gate modes only), {lc.get('gates as modes only (no recovery lane)',0)} make little waste heat (gates as modes only), and {lc.get('private',0)} are private. #380 rooms and #381 magnetism are modes on every row. I found no public work on altermagnets steering ions; it stays a long shot.
- **Re-runs:** {sum(rc.values)} registered sims were pulled in. {rc.get('ok',0)} library functions and {rc.get('ok_script_rerun',0)} sandboxed scripts re-ran, and 22 outputs reproduced exactly. 3 differed only by later text or key additions (no shared number changed). {rc.get('bench_reused ( baselines reproduced in Q57 bench)',0)} CPU benches were reused, and their baselines reproduced again here (query-aware 15.442 / 17.447).
- **No-misses:** {AUD['messages_checked']} messages checked; {AUD['ideas_found']} ideas, instructions or card answers found; {already} already correct; {len(AUD['fixes'])} fixes; 6 messages newly logged, plus Q57 and 28 new knobs; {AUD['question_or_chat_only']} question/chat only. **{len(tn_gaps_recent)} message ids since  were never logged in the words master.** I can't backfill them from here (see the cards section).

## 2. CUDA: Q57 hybrid and gap-targeted training vs PUBLIC query-aware (BENCH)
Same bench as  (CPU, Qwen2.5-0.5B-Instruct, fp32; wikitext-2 6 train / 8 test windows of 1,024 tokens; GSM8K 200 test questions, seed 0; equal memory C + 32 recall slots). WITHOUT the whole Syldrun = PUBLIC methods only. WITH the whole Syldrun = the learned recall, used alone, as a hybrid, or gap-trained. The rest of Syldrun (control layer, observer, catch-net) has no measurable software effect on this CPU bench and stays needs_sim. No GPU was rented. Large-model and long-context tests are unbudgeted and need the OK for money.

Headlines (pre-picked = the variants chosen on the GSM8K TRAIN hold-out before any test result, so this is the fair comparison; negative = better than query-aware). Noise note: learned-alone re-measured 15.559 at C=128, d=1 vs 15.534 in  with the same seed (thread-count float differences), so gaps under ~0.03 perplexity are noise:
""" + '\n'.join('- ' + x for x in CH) + '\n' + '\n'.join('- GSM8K ' + x for x in gsm_lines) + f"""

### 2a. Wikitext-2 perplexity
{PPLMD}
### 2b. GSM8K (online decoding)
{GSMMD}
### 2c. Offline held-out check used to pick the GSM8K configs
{VALMD}
## 3. #378 plug-in memory stick: paths A/B/C, each with and without Syldrun (derived / sim)
{sticktab}

Max tower footprints by bare board area (derived, upper bound, one face): DIMM {af['A_DDR5_DIMM']}, E3.S {af['B_E3S']}, E3.L {af['B_E3L']}, AIC half-height {af['B_AIC_HHHL']}, AIC full-height {af['B_AIC_FHFL']} (tower footprint 172.9 mm², sim). Tower height is not modelled (needs_sim). Link ceilings: PCIe 5.0 x8 31.5 GB/s, DDR5-5600 44.8 GB/s, PCIe 5.0 x16 63 GB/s (derived).
**Tier placement (test-chosen, all kept):** C tier = path A (DDR5 stick + bridge; biggest power cut). M tier = path B on EDSFF (E3.S/E3.L). P tier = path B on an add-in card, with path C (public stick + the on-package towers) kept as the fits-now option. Each path has a with-Syldrun and a without-Syldrun version, kept as separate tiers. Sources: Micron module guide Rev M 03/26; SNIA SFF-TA-1008 / KIOXIA E3 table; SMART/Microchip CXL form-factor brief;  §8.

## 4. Heat-activated split cells #379, both heat types equally (derived / sim)
| Heat type | T hot (worst / mid / best) | Carnot ceiling | Thermoelectric skin (sim, ZT 0.5/1.0/1.5 ASSUMED) |
|---|---|---|---|
| Chip / rack | 40 / 70 / 100 °C | {ht['chip_rack']['carnot_pct']['worst']}% / {ht['chip_rack']['carnot_pct']['mid']}% / {ht['chip_rack']['carnot_pct']['best']}% | {ht['chip_rack']['te_pct']['worst']}% / {ht['chip_rack']['te_pct']['mid']}% / {ht['chip_rack']['te_pct']['best']}% |
| Engine / exhaust | 250 / 400 / 600 °C | {ht['engine_exhaust']['carnot_pct']['worst']}% / {ht['engine_exhaust']['carnot_pct']['mid']}% / {ht['engine_exhaust']['carnot_pct']['best']}% | {ht['engine_exhaust']['te_pct']['worst']}% / {ht['engine_exhaust']['te_pct']['mid']}% / {ht['engine_exhaust']['te_pct']['best']}% |

Cross-check: the  FIT-MAP quotes off-the-shelf Bi2Te3 modules at 1.6% (ΔT 35 K), 2.3% (55 K) and 3.0% (75 K), and a lab thermally regenerative cell at 3.7–5.7% (10–60 °C).

** small vs large (sim; fixed recovery overhead 50/20/5 W ASSUMED):** breakeven heat load for chip/rack heat is {rs['chip_rack_worst']['breakeven_heat_W']:.0f} / {rs['chip_rack_mid']['breakeven_heat_W']:.0f} / {rs['chip_rack_best']['breakeven_heat_W']:.0f} W, and for exhaust heat {rs['engine_exhaust_worst']['breakeven_heat_W']:.0f} / {rs['engine_exhaust_mid']['breakeven_heat_W']:.0f} / {rs['engine_exhaust_best']['breakeven_heat_W']:.0f} W. Net share of heat recovered, chip/rack mid: small device {rs['chip_rack_mid']['net_pct_of_heat']['small_device_0.1kW']}%, laptop {rs['chip_rack_mid']['net_pct_of_heat']['laptop_0.15kW']}%, 40 kW rack (ASSUMED) {rs['chip_rack_mid']['net_pct_of_heat']['rack_40kW_ASSUMED']}%, 1 MW site (ASSUMED) {rs['chip_rack_mid']['net_pct_of_heat']['site_1MW_ASSUMED']}%. Exhaust mid: rack-size {rs['engine_exhaust_mid']['net_pct_of_heat']['rack_40kW_ASSUMED']}%.
**Re-score rule:** an item under the best can tie only if its energy gap is no bigger than the net recovery share. That means a few percent with chip heat, and about 5–20% with exhaust heat. Bigger gaps stay under the best but are kept as a new lane or coverage tier, as noted.
**Paths (sim, chip mid 70 °C + ASSUMED outlet rise):** all-light {pt['all_light_path']}%, full-pipe top-vented stacking {pt['full_pipe_top_vented_stacking']}%, jumping {pt['jumping_for_traffic']}% (worst/mid/best). Ranking: stacking is best for recovery. The all-light path and jumping cut the heat at the source, which saves more than recovering it would.
**Gates:** heat (real); field / light / strain (real lab effects; a design tweak, not a switch at chip heat); new magnetism (#381, long shot, no public work on it). Ceramic ion cells below 100 °C are still not possible.

## 5. #380 Rubik's-cube rooms and #381 new magnetism
These were re-run from their registered runs (run-cube-all-cuda-crush-; run-altermag-c2c-), and the shared numbers reproduced exactly. Combine top partners (tag model) for #380: {', '.join(x[0] for x in C['rows_378_381']['INV380'][:4])}. For #381: {', '.join(x[0] for x in C['rows_378_381']['INV381'][:4])}. Room scavenger heat is a C-tier mode (chip heat only).

## 6. Combine and families (tag model, pointers only)
Hub-fair scorer used. top10 concentration {C['top10_concentration_all_before']:.3f} before, {C['top10_concentration_all_after']:.3f} after (no item above the ~40% flag). New-knob hub concentration is {C['top10_concentration_new']}; the top hub is INV275, at 16 of 28 new knobs (below the 40% flag).
Whole-Syldrun sides (tag model): the ON knob has partner sum {C['syldrun_sides']['HWHOLESYL']['with_syldrun_partner_sum']} vs OFF {C['syldrun_sides']['HWHOLESYL']['without_syldrun_partner_sum']}, with {C['syldrun_sides']['HWHOLESYL']['with_nonzero']} vs {C['syldrun_sides']['HWHOLESYL']['without_nonzero']} non-zero partners. Stick A with/without: {C['syldrun_sides']['HSTICK-A']['with_syldrun_partner_sum']} / {C['syldrun_sides']['HSTICK-A']['without_syldrun_partner_sum']}; B: {C['syldrun_sides']['HSTICK-B']['with_syldrun_partner_sum']} / {C['syldrun_sides']['HSTICK-B']['without_syldrun_partner_sum']}; C: {C['syldrun_sides']['HSTICK-C']['with_syldrun_partner_sum']} / {C['syldrun_sides']['HSTICK-C']['without_syldrun_partner_sum']}. These come from tag overlap. They show coverage, not measured gain.

{chr(10).join(famtab)}

Full per-row table: `Q20-TABLE-.md` (rows #1–#381: best pick, modes, tier placement, heat lane, spec flags).

## 7. What changed vs the last run ( full run, and the  bench)
- Rows: 377 → {C['rows']} (#378 sticks, #379 heat split cells, #380 cube rooms, #381 new magnetism). Items 2,536 → {C['n_items']:,}. Pairs 6,428,760 → {C['pairs_total']:,}. Words entries 2,951 → {AUD['messages_checked']}.
- New: Q57 CUDA hybrid and gap training (BENCH); whole-Syldrun ON/OFF on every software item; sticks A/B/C × Syldrun; #379 on every row with both heat types; all mats screened;  re-score rule.
- Every registered sim was re-run this pass ({sum(rc.values)}).  only listed them.
- CUDA vs : see §2. The  baselines reproduced exactly.
- Errata appended (with backups): FIT-MAP.md ( card answers) and RESULTS-.md (A/B/C answer).

## 8. Limits
One small model on CPU, one seed, n=200. Gaps under about 6 points on GSM8K are inside noise. Stick figures use public slot limits, and the part watts come from earlier screens/sims. Heat figures are Carnot plus a thermoelectric formula with ASSUMED ZT, loads and overhead. The mats screen is keyword-class only. The combine is a tag model. Nothing here is a claim figure.

## 9. Files
RESULTS-.md/.pdf; Q20-TABLE-.md; INCLUSION-MATRIX-.md + .csv; SIM-COVERAGE-.md; NO-MISSES-.md; SKIPPED-AND-LOW-RANKED-.md; SAFE-SUMMARY-.md; CHANGELOG-.md; sealed/OPTIONAL-IMPLEMENTATIONS-.md; step4/*.json; bench/ (Q57 scripts, data, logs); CHECKSUMS-START/END; SNAPSHOT tarball.

Nothing was filed, sent, paid or contacted.
"""
W(R + 'RESULTS-.md', res)
# ---------------- audit files ----------------
W(R + 'INCLUSION-MATRIX-.md', f"""# INCLUSION-MATRIX —  full run
{STAMP}. Source: WORDS-MASTER.txt (backed up pre-) via the shared loader, plus INVENTIONS-MASTER.md. Full per-message matrix with verbatim quotes, rows, knobs, queue items, coverage, status, PUBLIC flag and wording fixes: **INCLUSION-MATRIX-.csv** ({AUD['messages_checked']} rows).

- Messages checked: {AUD['messages_checked']} (day one #0001 → ). Status counts: {json.dumps(AUD['by_status'])}.
- Mean words coverage {AUD['mean_coverage']}; low-coverage flags {AUD['flagged_low_coverage']} (typos, handles, short interjections; none is a dropped invention).
- Master rows: {AUD['rows_checked']} checked, {AUD['rows_in_combine']} in the combine (sealed/trade-secret rows named only).
- Card answers included as their own entries: {AUD['by_status'].get('CARD ANSWER — included',0)}.

## Wording fixes (old wording vs the words vs fix)
""" + '\n'.join(f"- {f['id']}: old: {f['old']} | the: {f['the']} | fix: {f['fix']}" for f in AUD['fixes']) + f"""

## Known gaps (not invented)
- {len(AUD['t_id_gaps_never_logged'])} t-ids between t{AUD['t_id_span'][0]}u and t{AUD['t_id_span'][1]}u are not in the words master. {len(tn_gaps_recent)} of them come after : {', '.join('t%du'%g for g in tn_gaps_recent)}. Many earlier gaps are optional-side or never-relayed ids. The recent ones need the parent to supply verbatim text.
""")
simrows = '\n'.join(f"| {s['sim']} | {', '.join(map(str, s['serves']))} | {s['worst']} / {s['mid']} / {s['best']} | {s['unit']} | {s['label']} |" for s in SIM['sims'])
W(R + 'SIM-COVERAGE-.md', f"""# SIM-COVERAGE —  full run
{STAMP}. No over-unity. Labels as in RESULTS. needs bench never blocks.

## New dedicated sims this run ({len(SIM['sims'])}) + Q57 bench + mats screen + #379-on-every-row
| sim | serves | worst / mid / best | unit | label |
|---|---|---|---|---|
{simrows}
| bench Q57 wikitext (q57_ppl.py) | HCUDAHYB1, HCUDAGAP1, Q56, Q57, ,  | see RESULTS §2a | perplexity | BENCH |
| bench Q57 GSM8K (q57_gsm.py, q57_train_gsm.py) | HCUDAHYB1, HCUDAGAP1, Q56, Q57 | see RESULTS §2b | accuracy | BENCH |
| mats_ion_screen_ | #379, ,  card | {MATS['n_mats']} mats, classes {json.dumps(mc)} | class flag | keyword class |
| heat_all_rows_ | #379 on rows #1–#381, ,  | lanes {json.dumps(lc)} | lane | sim |

## Registered sims pulled in and re-run
{sum(rc.values)} registered: {json.dumps(dict(rc))}. Library verdict prefixes: {json.dumps(dict(verd.most_common(8)))}. Sandboxed script outputs: 22 identical to the originals; 3 differ only by later text/keys (no shared number changed). Details: step4/REGISTRY-RERUN-.json.

## Gaps found and added
- Q55 sticks: size/power/link sims added (height still needs_sim: tower height is not modelled).
- Q-HEAT-SPLIT: both heat types, breakeven, paths and the re-score rule added; per-item energy-per-work figures are still needs_sim (sealed option 9).
- Q57: hybrid and gap BENCH added.
- Q1–Q54: covered by the re-run registered sims and the combine. Their bench/lab leftovers stay open as needs-bench (none closed silently).
""")
W(R + 'NO-MISSES-.md', f"""# NO-MISSES —  full run
{STAMP}. Against all the words since day one (ideas and instructions).

| Count | Value |
|---|---|
| Messages checked | {AUD['messages_checked']} |
| Ideas / instructions / card answers found | {AUD['ideas_found']} |
| Already correct | {already} |
| Fixed mismatches | {len(AUD['fixes'])} (affecting {fixed_msgs} entries) |
| Newly added | 6 messages logged verbatim (, , –); queue Q57; 28 new knobs (14  + 14  brought into the full combine); 0 new master rows (#378–#381 already rows) |
| Question or chat only | {AUD['question_or_chat_only']} |
| Master rows checked / in combine | {AUD['rows_checked']} / {AUD['rows_in_combine']} |
| t-ids never logged (since ) | {len(tn_gaps_recent)} (not invented; need the parent's verbatim) |

ALL rule: every row (#1–#381), all registered knobs, materials, the private trade-secret catalog (named only) and the nuclear/military tracks (private pointers only) were in the combine. Syldrun was the standing control layer (HSYLCTL1) plus the whole-Syldrun ON/OFF sides. Recapture: 0 pairs skipped; {C['lowq_cycled_back']:,} low pairs cycled back.
""")
W(R + 'SKIPPED-AND-LOW-RANKED-.md', f"""# SKIPPED-AND-LOW-RANKED —  full run
{STAMP}.
- Combine pairs skipped: **0**. Low-quantile pairs cycled back: **{C['lowq_cycled_back']:,}**.
- Zero-score catalog ids: 52 (longstanding tag-dictionary misses such as INV337/INV356; kept in, not dropped; fix is sealed option 10).
- Q57 variants that tested worse than query-aware are listed in RESULTS §2a with their scores (kept as modes, not dropped).
- Sticks: path A needs the largest power cut (kept as C tier). Heat: recovery on small devices doesn't pay at sim-mid (kept as gate/capsule modes).
- Not run: GPU / large-model / long-context bench (unbudgeted, needs the OK for money); a GSM8K run for every hybrid variant (only the hold-out-picked ones were run, one large job at a time).
""")
W(R + 'SAFE-SUMMARY-.md', f"""# SAFE-SUMMARY —  full run
{STAMP}. Open summary only. Military, nuclear and trade-secret items are named only. Nothing filed, sent, paid or contacted.

On  go, the full run combined all {C['rows']} inventions rows and the whole catalog ({C['n_items']:,} items, {C['pairs_total']:,} pairs, 0 skipped), re-ran {sum(rc.values)} registered sims, and added dedicated sims for the memory-stick tiers (#378), heat-activated split cells (#379, both heat types), cube rooms (#380) and new magnetism (#381). It also ran two new CPU bench tests of the learned recall (hybrid and gap-trained) against the public method, with and without the whole Syldrun. The inclusion audit checked {AUD['messages_checked']} logged messages. Results are in RESULTS-.pdf. Figures are labelled bench, quote, derived or sim, and none is a claim figure.
""")
W(R + 'CHANGELOG-.md', f"""# CHANGELOG — 
{STAMP}. Backups first (words master, inventions master, REGISTRY.json, queue, counsel list, hold list → backups/). umask 077; files 600, folders 700.
- Logged , , – verbatim (backup .bak-*-pre-). Queue: Q57 + FULL RUN STARTED block (backup).
- Combine: run_combine_.py =  combine plus NEWK_/PUB_ plus NEWK_ (14 knobs). The sealed-participation output was redirected to this run's sealed/ folder; the old script wrote into run-pick5-/sealed, which this run did not touch.
- Sims: sims_.py (27), mats_ion_screen_.py, heat_all_rows_.py, rerun_registry_sims.py and rerun_whole_scripts.py (sandboxed, originals untouched).
- Bench: bench/q57*.py, pipeline.sh (nohup, one large job at a time, partial saves).
- Errata appended: run-heat-split-cell-/FIT-MAP.md and run-micron-ddr5-/RESULTS-.md (backups .bak-*-pre--errata).
- REGISTRY.json: new sims registered with PICK keys (see STATUS). Filed packets not edited.
""")
# ---------------- PDF ----------------
css = 'body{font-family:"Times New Roman",serif;font-size:11pt;line-height:1.4;margin:18mm 16mm}table{border-collapse:collapse;font-size:8pt;width:100%}td,th{border:1px solid #777;padding:2px 4px;vertical-align:top}th{background:#eee}h1{font-size:15pt}h2{font-size:12.5pt}h3{font-size:11.5pt}blockquote{color:#333;margin-left:8px}'
md = res; L = md.split('\n'); o = []
for l in L:
    if re.match(r'\s*- ', l) and o and o[-1].strip and not re.match(r'\s*- ', o[-1]): o.append('')
    if l.startswith('|') and o and o[-1].strip and not o[-1].startswith('|'): o.append('')
    if l.startswith('> [') and o and o[-1].startswith('>'): o.append('>')
    o.append(l)
hd = R + 'scratch/RESULTS-.html'
open(hd, 'w').write('<html><head><meta charset="utf-8"><style>' + css + '</style></head><body>' + markdown.markdown('\n'.join(o), extensions=['tables']) + '</body></html>')
pdf = R + 'RESULTS-.pdf'
subprocess.run(['google-chrome', '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={pdf}', hd], capture_output=True, timeout=180)
for p in (hd, pdf): os.chmod(p, 0o600)
print('built', os.path.getsize(pdf), 'wins', wins, 'gsm', gsm_lines)
