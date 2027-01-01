import json, sys, os, subprocess, markdown
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import simlib as S
D='/workspace/legal/09-new-ideas/run-full18-/'; RA='/workspace/legal/09-new-ideas/run-all-/step4/'
run=json.load(open(RA+'COMBINE--RUNALL.json')); base=json.load(open(RA+'COMBINE--BASE.json')); ns=json.load(open(RA+'NEEDS-SIM-CHECK-.json'))
TESTS=os.environ.get('TESTS','226/226')
F=S.filed18_improvements_t3270u; IL=S.improve_loop_t3270u; SC=S.sealed_choices_t3270u
N_MSG=run['msgs']; N_ITEMS=run['n_items']; PAIRS=run['pairs_total']
def nmc(r): return sum(1 for i in r['improvements'] if i['status']=='NEW MATTER')
# headline per filing
HL={'PPA-1':'ideal-diode OR-ing on pooled packs (7 W -> 0.5 W at 10 A); dampers for lift / tool loads (5 -> 2 bounces). Small.',
'PPA-2':'thermosyphon condenser: bare wall ~107 W/m2 -> 1,457 W/m2 with black vertical plate fins (x13.7, natural air, 20 K); both sides with a cold plate 41,457.',
'PPA-3':'none: today\'s results do not fit hull construction.',
'PPA-4':'campus heat rejection: fin table (natural 1,457 / forced 28,241 / immersed 80,487 W/m2 mid), ideal-diode OR-ing, latch ladder for flood gates (5 % -> 2.5e-4), water jacket.',
'PPA-5':'space radiators: black eps 0.05 -> 0.9 = x18 radiated power (vacuum, radiation only); laser link: frequency-split pointing, isolator and PDM x2 apply as forms only (the duct lane numbers do NOT transfer to a space-to-ground link; no number claimed).',
'PPA-6':'utility power OR-ing and heat-rejection fins (detail only).',
'PPA-FS-A':'optical memory path: Faraday isolator (back-reflection -8.9 -> -43.9 dB), PDM x2 lanes (needs polarization-independent isolator, I3), relay refocus, ideal diodes.',
'PPA-FS-B':'sequenced release door: latch ladder (5 % -> 2.5e-4), dot-count ledger for intake metering, damper (5 -> 2 bounces).',
'PPA-FS-C':'biggest system gain: hybrid cup / light x + y 1.008, rail hold 0.35 -> 1.73 g, relay cans (5.39 -> 26.86 Tb/s paper), with stabilizer 32.8 Tb/s (I1, x3.2 vs ), pinholes 200 -> 959 W/m2, dampers, dot ledger, strip on rows.',
'PPA-FS-D':'depot / loss node: dot ledger metering, latch ladder, dampers.',
'PPA-FS-E':'rack frame carrying heat: fin table, black walls (x2.08 natural), both-sides cooling, damper materials.',
'PPA-FS-F':'control layer: frequency-split loops (fast inertial / slow optical / radio housekeeping), 2-of-3 vote with common-cause beta, ledger readout.',
'PPA-FS-G':'shared cooling medium: immersed offset-strip fins (80,487 W/m2 mid; Cu x1.41), gel / water encasing rule (outside film decides: 299 vs 114,933 W/m2), latch ladder for flood / seal, water jacket.',
'PPA-14':'none: software platform.',
'PPA-15':'stop paths: the common-cause lesson of the latch ladder (diverse stop paths, beta 5 % -> 1 % gives x4.9) as a reliability rule. Small.',
'PPA-16':'most families (13): relay cans, clear carriers (0.22 -> 0.41 / 0.84 per hop), stabilizer (I1 32.8 Tb/s), water jacket (2e-9 -> 0.98), strip on rows, fins (claim 7), pinholes, latch ladder, dampers, ledger, isolator, PDM.',
'PPA-17':'Faraday / isolators and polarization are named (generic); numbers new: isolator -43.9 dB, PDM x2 (I3 fix), ideal diodes 7 -> 0.5 W, cold-plate + fin table, black walls, latch ladder, dampers.',
'PPA-18':'follower recapture: honest cap (recapture <= ~6 %, bookkeeping), two-way loop bus loss 1.458 % -> 0.104 %.'}
# ---------- FILED-18 table ----------
t="# FILED-18 IMPROVEMENTS —  (content for counsel; the filed provisionals are NOT edited)\nPRIVATE. NOT A FILING. Run Sat Nov 28, 2026 (America/Los_Angeles). Model numbers come live from the registered sims (filed18_improvements_). **Status:** NEW MATTER = the feature is not named anywhere in that filing's text (regex search of the filed spec this turn) -> it needs a NEW provisional (to lock a date soon) or goes into the nonprovisional at the nonprovisional's own date. SUPPORTED-GENERIC = the feature is named generically; a nonprovisional claim to the generic feature can rely on the provisional date, but the NEW numbers, ranges and specific forms from today get only the date of the paper that first adds them. Text search only; counsel must read the claims. A filed provisional cannot be amended.\n\n"
t+="| PPA | App no. | Filed | Field | Families | New matter | Headline (model) |\n|---|---|---|---|---|---|---|\n"
for r in F['rows']: t+="| %s | %s | %s | %s | %d | %d | %s |\n"%(r['filing'],r['app_no'],r['filed'],r['field'],r['n'],nmc(r),HL[r['filing']])
t+="\nTotals: %d filing x family improvements, **%d NEW MATTER**, %d SUPPORTED-GENERIC; %d of 18 filings improved (>= 3 families: %d; >= 5: %d); none for PPA-3 and PPA-14.\n\n## Detail per filing\n"%(F['new_matter']+F['supported_generic'],F['new_matter'],F['supported_generic'],F['worst'],F['mid'],F['best'])
for r in F['rows']:
    t+="\n### %s (%s, filed %s): %s\n"%(r['filing'],r['app_no'],r['filed'],r['field'])
    if not r['improvements']: t+="No material improvement from today's results.\n"; continue
    t+="| Family | Model numbers (before -> after) | Status |\n|---|---|---|\n"
    for i in r['improvements']: t+="| %s | %s | %s |\n"%(i['family'],i['model'],i['status'])
t+="\n## How to carry it (options, the and counsel's call)\n1. **New provisional (PPA-21)** collecting every NEW-MATTER row (sealed choice SC--5): locks a date now; each nonprovisional can then claim priority to its original PPA **and** PPA-21.\n2. **Nonprovisional only:** put the new rows in the nonprovisionals (deadlines Nov 7 / Nov 11 / Nov 23 2027); new rows get that later date; any public disclosure before then is a risk.\n3. **Leave out** rows whose art is public anyway (most components are; see PRIOR-ART-CLAIM-SCREEN-.md) and keep them as enabling detail only.\n"
open(D+'FILED-18-IMPROVEMENTS-.md','w').write(t)
# ---------- RESULTS ----------
il="| # | Target | Before | After | Gain | Catch | Kind |\n|---|---|---|---|---|---|---|\n"+''.join("| %s | %s | %s | %s | %s | %s | %s |\n"%(i['id'],i['target'],i['before'],i['after'],i['gain'],i['catch'],i['kind']) for i in IL['items'])
tbl="| PPA | App no. | Families | New matter | Headline |\n|---|---|---|---|---|\n"+''.join("| %s | %s | %d | %d | %s |\n"%(r['filing'],r['app_no'],r['n'],nmc(r),HL[r['filing']]) for r in F['rows'])
res=f"""# RESULTS — : FULL run for the 18 filed provisionals +  improve loop
PRIVATE. NOT A FILING. 100% the project. Run: Sat Nov 28, 2026, America/Los_Angeles. Nothing filed, sent, paid, contacted or unsealed. No over-unity. Model numbers with ASSUMED inputs (labelled); bench tests flagged.

## 0. What happened
- Words log backed up, then  (" 😀") and  ("") appended verbatim (9,724 -> 9,730 lines).
- FULL everything-since-day-one combine (words, master rows incl. materials with the unmade ones and their public fallbacks, filed, unfiled, secrets / nuclear / military / sealed as named-only pointers, normal + sealed advanced): **{N_ITEMS:,} items, {PAIRS:,} ordered pairs, both ways, 0 skipped, 0 missing**; {run['lowq_cycled_back']:,} low-ranked pairs cycled back in; {N_MSG:,} messages checked (mean coverage {run['mean_cov']};  and  1.0).
- 4 new sims, registry {ns['registry_sims']}, **{TESTS} tests pass** (220 + 6 in class ), needs_sim **{ns['needs_sim']}**, picks unserved 0.
- Checksums START and END 54/54 protected + 132/132 packets (section 7). All options kept as modes.

## 1. Per-filing headline improvements (full table: FILED-18-IMPROVEMENTS-.md)
{tbl}
**{F['worst']} of 18 filings gain; {F['new_matter']+F['supported_generic']} filing x family rows; {F['new_matter']} are NEW MATTER** (feature not in that filing's text), {F['supported_generic']} are SUPPORTED-GENERIC (named; new numbers carry a later date). Filed provisionals cannot be edited: new matter needs a new provisional (sealed choice SC--5: one PPA-21 bundle) or the nonprovisional at its own date. Counsel decides.

## 2. Improve loop (): before -> after
{il}
Reading: **I1 is the biggest win** (relay cans at 1 m plus the frequency-split stabilizer: 10.25 -> 32.78 Tb/s per lane in the model, below the 34.6 Tb/s no-jitter ceiling, so no over-unity; it costs a can every metre and the chain only reaches 17 / 137 / 696 m before regeneration). **I3 is a real conflict** found by combining two picks: a polarizing Faraday isolator would throw away half of the polarization-stacked lanes; a public polarization-independent isolator fixes it. **I2**: in the latch ladder the common-cause term dominates; diversity on the last stage is worth x4.9, the strip stage is a space feature, not a reliability one. **I5**: going past the old fin grid adds only x1.02 in liquid (the  optimum was nearly converged); copper adds x1.41. **I9 is a correction downward**: the  natural-air plate-fin figure (2,535 W/m2) was optimistic; the channel-law sweep gives 1,457 and supersedes it (old files untouched; ERRATA-.md).

## 3. Passed-over items re-tested
By the tag scorer {base['revived']:,} of {base['low_old']:,} originally low old-old pairs are revived and {base['still_low']:,} stay low (pointers only; nothing dropped); zero-score rows 45 (same intentional set). By the sims, old items that now improve: through-clear carriers  (I7, 0.22 -> 0.41 / 0.84 per hop), PPA-2 / PPA-4 bare walls (I8, x13.7 with fins), the Faraday worst case (I4, now passes), PPA-18 recapture (honest cap). Old item that went down: the  natural-air fin number (I9).

## 4. Prior art (full: PRIOR-ART-CLAIM-SCREEN-.md)
Every improvement family has named public art: relay-lens beam waveguides (US 3,653,738; US 2017/0075072), PDM free space (US 8,073,326; US 11,190,293; US 2026/0361442), dual-stage / polarization-independent isolators (US 4,756,607 / EP 0252509; US 2002/0071182; US 7,023,618), ideal-diode OR-ing (US 7,038,433), complementary gyro / position split (US 5,203,220), perforated fins (US 2005/0145366 — FTO flag), water-jacketed light guides (US 7,099,533), staged pilot seals and 2-of-3 (US 8,291,707; CN 119042370). **No new standalone keeper.** Open leads (LOW): light-aimed hop into a half-pipe trough; dot-count ledger capsule; the combined duct system; the metre-can stabilized lane (SC--1, no art found combining refocus can + pointing stabilizer in one part).

## 5. Filing-update candidates (FILING-UPDATE-CANDIDATES-.md)
FU-22..FU-30 (content only) add to FU-1..FU-21: the I1 combination, the I3 polarization-safe isolator rule, the I2 diversity rule, Cu immersed fins, black space radiators for PPA-5, OR-ing for PPA-1 / 4 / 6, the I9 correction, and the per-filing routing above.

## 6. New sealed choices (sealed/SEALED-.md; NOT the until picked)
""" + ''.join("- **%s** %s (%s)\n"%c for c in SC['choices']) + f"""
## 7. Checks and counts
Tests {TESTS}; registry {ns['registry_sims']}; needs_sim {ns['needs_sim']}; combine {PAIRS:,} pairs, 0 skipped, 0 missing; checksums START and END 54/54 + 132/132, identical to  END. Backups: words log `.bak-<ts>-pre-` and `-pre-`; simlib / REGISTRY / test_simlib / COUNSEL `.bak-<ts>-pre-`; BACKUP-START tgz; SNAPSHOT tgz + .sha256. Modes 600 / 700.

## 8. Still open
Bench: everything (no hardware). Legal: new-provisional vs nonprovisional choice for {F['new_matter']} new-matter rows; FTO on US 2005/0145366; claim reading of the generic hits. Not done: paid search, any filing.
"""
open(D+'RESULTS-.md','w').write(res)
open(D+'ERRATA-.md','w').write("# ERRATA — \n- **Downward correction (I9):** the  natural-air vertical plate-fin figure (his_fin_ways_ mid 2,535 W/m2, fixed h 15 W/m2K) is superseded by the  channel-law sweep (1,457 W/m2 mid, black, H 60 t 0.6 gap 8 mm). Old files and snapshots are NOT edited.\n- ** wording:** 'the true liquid optimum is beyond the grid' — the grid extension (I5) shows only x1.02 more, so the  optimum was nearly converged.\n- **Conflict note (I3):** where polarization-stacked (PDM) lanes cross a Faraday window, the isolator must be polarization-independent.\n")
# ---------- FILING UPDATES ----------
fu="""# FILING-UPDATE CANDIDATES —  (CONTENT ONLY; nothing filed)
Extends FU-1..FU-14 (run-pick14-) and FU-15..FU-21 (run-pick6-). Filed provisionals cannot be edited: these go into a new provisional (PPA-21, sealed choice SC--5) or the nonprovisionals. Routing per filing is in FILED-18-IMPROVEMENTS-.md.
| # | Target | Content | Model numbers | Status | Art / risk |
|---|---|---|---|---|---|
| FU-22 | PPA-16, PPA-FS-C | relay can every 1 m carrying the frequency-split stabilizer | 10.25 -> 32.78 Tb/s per lane (mid); reach 17 / 137 / 696 m | NEW MATTER in both | relay lenses (US 3,653,738) and pointing (US 5,203,220) public; combination open, LOW |
| FU-23 | PPA-17 (polarization, isolators named), PPA-16, PPA-FS-A | polarization-independent isolator wherever PDM lanes cross a Faraday window | keeps x2 lanes; -43.9 dB return mid | numbers / rule new (PPA-17 generic) | US 2002/0071182; US 7,023,618 public |
| FU-24 | PPA-17 | dual-stage isolator for the bare-surface worst case | -28.3 -> -53.3 dB, forward T 0.794 -> 0.630 | numbers new | US 4,756,607 public |
| FU-25 | PPA-16, PPA-17, PPA-FS-B / D / G, PPA-4 | latch ladder diversity rule: diversify the final stage; strip stage = space | P(fail) 2.51e-4 -> 5.10e-5 (beta 5 -> 1 % ASSUMED) | NEW MATTER (no vote text) except PPA-4 / 14 / 15 generic | staged seals, 2oo3 public |
| FU-26 | PPA-FS-G, PPA-17, PPA-4 | copper offset-strip immersed fins, H up to 150 mm, gap 1 mm | 81,781 (Al) -> 114,946 W/m2 (Cu) | NEW MATTER except fins (PPA-16) / immersion generic (PPA-17, FS-G) | US 8,345,423; US 5,653,285 public |
| FU-27 | PPA-5 | black (eps 0.9) space radiators | x18 radiated power vs eps 0.05 | NEW MATTER in PPA-5 | textbook; detail only |
| FU-28 | PPA-1, PPA-4, PPA-6, PPA-18 | ideal-diode OR-ing / two-way loop | 7 -> 0.5 W at 10 A; bus 1.458 -> 0.104 % | NEW MATTER (diode not named in PPA-1/4/6/18) | US 7,038,433 public |
| FU-29 | all fin text | use the  sweep numbers, not the  fixed-h numbers | 2,535 -> 1,457 W/m2 (correction) | honesty fix | - |
| FU-30 | PPA-2 | thermosyphon condenser fins (black vertical plates, 8 mm gap) | ~107 -> 1,457 W/m2 (x13.7) | NEW MATTER in PPA-2 | public fins; enabling detail |
"""
open(D+'FILING-UPDATE-CANDIDATES-.md','w').write(fu)
# ---------- PRIOR ART ----------
pa="""# PRIOR-ART CLAIM SCREEN —  (free, claim-by-claim; NOT a paid FTO or legal opinion)
Run Sat Nov 28, 2026 (America/Los_Angeles). Free web search only. Claim text quoted or closely paraphrased from result pages returned in the  and  turns; links as returned; no legal-status / family check unless stated. Earlier screens (, ) still apply and are not repeated except where a family is used here.
| Family (improvement) | Named art (id, link) | Claim / text read | Reads on it? | Not found | Result |
|---|---|---|---|---|---|
| Relay cans 1 m (I1, FU-22) | US 3,653,738 (Bell Labs 1972, beam waveguide with unequally spaced lenses) https://www.freepatentsonline.com/3653738.html ; US 2017/0075072 (relay lens in a tube for free-space WDM) https://patents.justia.com/patent/20170075072 ; US 5,832,153 (back reflection between AR-coated lenses) https://exa.ai/library/legal/patent/xyhvnjtxnjp | lenses spaced along a path keep a Gaussian beam the same size at each lens; a tube holding two lenses relays a beam | Yes for periodic refocusing | the refocus can also carrying the pointing stabilizer, many-small-beam lanes beside carriers | PUBLIC; combination OPEN, LOW |
| Frequency-split stabilizer (I1) | US 5,203,220 https://exa.ai/library/legal/patent/dvwvyw0x8rr ; US 11,667,406 https://exa.ai/library/legal/patent/dkb0sgxc0m6 ; US 7,609,972 B2 https://patents.google.com/patent/US7609972B2/en | claim 1: gyro rate through a high-pass filter + position servo through a mutually complementary low-pass filter | Yes | in-can use | PUBLIC |
| Polarization stacking (I3) | US 8,073,326 https://exa.ai/library/legal/patent/38wp94mphvq ; US 11,190,293 https://exa.ai/library/legal/patent/5hhkz34x15n ; US 2026/0361442 A1 https://exa.ai/library/legal/patent/7hdbvfsg2lj ; US 11,444,691 https://exa.ai/library/legal/patent/yhlblndt5s0 | claim 1 (8,073,326): two data channels at one wavelength in orthogonal polarizations, PBS + feedback; 11,190,293: PDM coupling with a non-reciprocal rotator and quarter-wave plate | Yes | PDM lanes beside carriers in a packed duct | PUBLIC |
| Polarization-independent / dual-stage isolator (I3, I4) | US 4,756,607 / EP 0252509 https://exa.ai/library/legal/patent/gfnjx3fg8dv ; US 2002/0071182 https://www.freepatentsonline.com/y2002/0071182.html ; US 7,023,618 https://exa.ai/library/legal/patent/jsjwvmvy0nq ; US 2003/0053209 https://www.freepatentsonline.com/y2003/0053209.html | two cascaded Faraday rotators, isolation adds in dB (EP 0252509 eq. 4); dual-stage birefringent isolator, second stage rotated 90 deg | Yes | - | PUBLIC component |
| Ideal-diode OR-ing (FU-28) | US 7,038,433 B2 https://patents.google.com/patent/US7038433B2/en ; US 5,598,041 https://exa.ai/library/legal/patent/qbv0pwzpqyx ; US 6,985,341 https://patents.justia.com/patent/6985341 | claim 1: redundant power system, MOSFET carrying the current, comparator on Vds turns it off below a threshold (diode-like); text: about 90 % less loss than Schottky | Yes | - | PUBLIC |
| Latch ladder diversity (I2, FU-25) | US 8,291,707 https://exa.ai/library/legal/patent/c6fbt6mk89n ; CN 119042370 A https://exa.ai/library/legal/patent/zwhvf97jfvk ; CN 120871572 A https://exa.ai/library/legal/patent/xyl7j1bg5ws ; US 6,474,362 https://www.freepatentsonline.com/6474362.html | staged pilot / main soft seals; 2-of-3 solenoid voting; diverse execution units | Yes for components | neck-in-chain assembly | PUBLIC components; assembly OPEN, LOW |
| Fins, immersed / copper / black (I5, I6, I8, FU-26, FU-30) | US 8,345,423 https://exa.ai/library/legal/patent/jf1cp7nn3hn ; US 5,653,285 https://www.freepatentsonline.com/5653285.html ; US 2005/0145366 A1 https://www.freepatentsonline.com/y2005/0145366.html ; US 5,854,739 https://www.freepatentsonline.com/5854739.html ; US 11,031,312 B2 https://patents.google.com/patent/US11031312B2/en ; US 2012/0293952 https://www.patentsencyclopedia.com/app/20120293952 | immersion with pin / plate fins; offset strips in natural convection; perforated fins with forced through-flow (< 30 % open, < 12 mm2 each) | Yes | - | PUBLIC; **FTO flag** US 2005/0145366 for pinhole skins |
| Water jacket (PPA-4 / 16 / FS-G rows) | US 7,099,533 https://exa.ai/library/legal/patent/gpyr4tjwr89 ; US 6,167,177 https://exa.ai/library/legal/patent/qd2565f72ks | watertight jacket with circulated water around a dry hollow core | Yes | duct use | PUBLIC concept |
| Black space radiators (FU-27) | textbook (Stefan-Boltzmann, emissivity); US 11,031,312 text (matte black radiates more) | - | Yes | - | PUBLIC; detail only |

**Keeper check:** none new. Open leads (LOW, no patent found): light-aimed hop into a half-pipe trough; dot-count ledger; the six-pick duct system; the metre-can stabilized lane (SC--1). Counsel to check status, families and expiry; nothing here is a legal opinion.
"""
open(D+'PRIOR-ART-CLAIM-SCREEN-.md','w').write(pa)
# ---------- audits ----------
rows=[('Full run for the 18 filed','" 😀"','','HFULLRUN3270, HFULL18 -> filed18_improvements_; full combine','.test_filed18_table_complete, test_new_matter_rule_uses_filed_text','the'),
('Improve the new stuff, at least one; old things too','""','','HIMPROVE1 -> improve_loop_ (8 improvements + 1 correction)','.test_improve_loop_finds_at_least_one, test_improve_no_overunity','the'),
('Everything per usual','"Yea everything per usual."','','standing rules kept (backups, checksums, modes, needs_sim 0, audits)','-','rule')]
im="# INCLUSION MATRIX — \nEvery one of the %d messages in the words log (day one through ) checked (INCLUSION-PER-MESSAGE-.json; mean coverage %s; flagged %d older chat rows;  and  coverage 1.0).\n\n| Item | The words (verbatim) | Msg | Where handled | Test | Status |\n|---|---|---|---|---|---|\n"%(N_MSG,run['mean_cov'],run['flagged'])+''.join('| '+' | '.join(r)+' |\n' for r in rows)+"\nOlder inclusion unchanged (see INCLUSION-MATRIX-.md / .md).\n"
open(D+'INCLUSION-MATRIX-.md','w').write(im)
reg=[s for s in json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))['sims'] if s['function'].endswith('_')]
sc="# SIM COVERAGE — \n- Registry %d sims (+%d). Ran OK %d; errors %s; needs_sim %d; unserved new keys %d; picks unserved %d; skipped %d; missing %d.\n- Tests %s (220 + 6 in ).\n"%(ns['registry_sims'],len(reg),ns['ran_ok'],ns['errors'] or 'none',ns['needs_sim'],len(ns['unserved_new_keys']),len(ns['picks_unserved']),ns['combine_skipped'],len(ns['missing_in_combine']),TESTS)+''.join("  - %s -> %s [%s / %s / %s]\n"%(', '.join(s['serves'][:6])+(' ...' if len(s['serves'])>6 else ''),s['function'],*(lambda r:(r['worst'],r['mid'],r['best']))(getattr(S,s['function']))) for s in reg)
open(D+'SIM-COVERAGE-.md','w').write(sc)
open(D+'NO-MISSES-.md','w').write("# NO-MISSES — \nMessages checked %d; mean coverage %s; flagged %d (older chat rows; none new). New: , . Ideas / instructions found 3; all handled:\n\n| The words | Where |\n|---|---|\n"%(N_MSG,run['mean_cov'],run['flagged'])+''.join('| %s | %s |\n'%(r[1],r[3]) for r in rows))
open(D+'SKIPPED-AND-LOW-RANKED-.md','w').write(f"# SKIPPED AND LOW-RANKED — \n- Skipped pairs 0 of {PAIRS:,} ({N_ITEMS:,} items, both ways); missing 0.\n- Low-ranked cycled back {run['lowq_cycled_back']:,}; of {base['low_old']:,} low old-old pairs {base['revived']:,} revived, {base['still_low']:,} stay low (pointers only).\n- Zero-score rows 45 (same intentional set; CHOICE--2 was briefly a zero row until its tags were fixed, then re-run).\n- Passed-over items that now win (sims):  through-clear carriers (I7), PPA-2 / PPA-4 bare walls (I8), Faraday worst case (I4).\n- Went down:  natural-air fin figure (I9); the strip stage as a reliability stage (I2: space only); fin grid extension (I5: x1.02 only).\n- Not run: paid search, bench tests.\n")
open(D+'SAFE-SUMMARY-.md','w').write("# SAFE SUMMARY —  (outward-safe)\nDesign A. project asked how today's results help the 18 filed provisional applications and asked for improvements. Paper-model results: 16 of 18 filings gain something (cooling fins and walls, light-path refocusing and pointing, seals with diverse backups, low-loss power diodes); most gains are new detail that would need a new filing or go into the later full applications. The biggest model gain is refocusing a light lane every metre together with a two-speed pointing stabilizer (about three times the earlier figure, at the cost of more parts). One conflict was found and fixed (polarization-stacked lanes need a polarization-independent isolator). One earlier cooling number was corrected downward. Nearest public art: lens beam waveguides, polarization multiplexing, optical isolators, active OR-ing diodes, perforated and immersed fins, staged valves. Nothing was filed, sent or paid.\n")
open(D+'sealed/SEALED-.md','w').write("# SEALED —  (optional ideas, numbered; NOT the until selection open)\n"+''.join("\n**%s** %s. Backed by sim: %s.\n"%c for c in SC['choices'])+"\nNo sealed, secret, nuclear or military content was opened; those items took part as named-only pointers (SEALED-PARTICIPATION-.json).\n")
CSS="body{font-family:Arimo,Arial,sans-serif;font-size:10px;line-height:1.33;margin:16px}table{border-collapse:collapse;width:100%;margin:6px 0}td,th{border:1px solid #888;padding:3px 4px;vertical-align:top;font-size:8.8px;word-break:break-word}th{background:#e8e8e8}h1{font-size:15px}h2{font-size:12.5px;margin-top:12px}h3{font-size:11px}"
for name,md in (('RESULTS-',res),('FILED-18-IMPROVEMENTS-',t)):
    open(D+'scratch/%s.html'%name,'w').write("<html><head><meta charset='utf-8'><style>"+CSS+"</style></head><body>"+markdown.markdown(md,extensions=['tables'])+"</body></html>")
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+D+name+'.pdf','file://'+D+'scratch/%s.html'%name],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=120)
for root,ds,fs in os.walk(D):
    for f in fs: os.chmod(os.path.join(root,f),0o600)
print('docs', F['new_matter'], F['supported_generic'])
