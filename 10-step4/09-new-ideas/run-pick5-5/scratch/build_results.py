import sys,os
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch')
from docgen import topdf
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
R='/workspace/legal/09-new-ideas/run-pick5-/'
# chart 1 drafts
names=['PN-3','PN-4','PN-5A','PN-5B','PN-5C','PN-5D','PN-6','PN-7']
cl=[23,96,43,43,23,43,21,35]; ind=[5,30,25,25,13,25,5,10]; pt=[20,58,37,37,21,37,27,39]
fig,ax=plt.subplots(figsize=(8,3.6)); x=range(len(names)); w=.27
ax.bar([i-w for i in x],cl,w,label='claims'); ax.bar(x,ind,w,label='independent'); ax.bar([i+w for i in x],pt,w,label='numbered parts')
ax.set_xticks(list(x)); ax.set_xticklabels(names); ax.set_title('Ten provisional drafts (PN-1 and PN-2 are protected texts): counts, '); ax.legend; plt.tight_layout; plt.savefig(R+'chart-drafts-.png',dpi=130); plt.close
# chart 2 header
fig,ax=plt.subplots(figsize=(7,3.2))
lab=['1.5 mm only','1-2 mm','>2-4.5','>2-5','>2-6 (kept)','>2-7','>2-10']; v=[0,0.8,50.3,61.4,79.8,87.6,96.0]
ax.barh(lab,v,color=['#c55']*2+['#58a']*5); ax.set_xlabel('% of 792 modes where the best header width falls inside the range'); ax.invert_yaxis; ax.set_title('PN-3 thin-header width: where the best width sits'); plt.tight_layout; plt.savefig(R+'chart-header-.png',dpi=130); plt.close
def w(name,txt,land=False,pdf=True):
    p=R+name+'.md'; open(p,'w').write(txt)
    if pdf: topdf(p,landscape=land)
STAMP='Sat Nov 28, 2026 (America/Los_Angeles)'
w('INCLUSION-MATRIX-','''# INCLUSION MATRIX — 
All 2,690 messages in the words log (day one through ) checked (`run-all-/step4/INCLUSION-PER-MESSAGE-.json`; 2,431 items, 5,907,330 ordered pairs; mean coverage 0.982; 36 older flagged rows; ,  and  coverage 1.0).

| Item | The words (verbatim) | Msg | Where | Owner |
|---|---|---|---|---|
| Ladder | "1 ok" |  | decisions/DECISIONS-; PN-3 notes; cheat sheet; HLADDEROK | the (accepts the corrected wording) |
| Header | "" |  | header/HEADER-DECISION-; PN-3 rebuilt; HHEADER | the question; decision = optional choice on the instruction |
| Restated | "?" |  | sheet/PARTS-AND-PROBLEMS-SHEET-; HRESTATED | the (question answered: no typing) |
| PN-7 | "4 yes" |  | pn7/ PN-7 draft; screen/DEEP-SCREEN-PN7; map; HPN7YES | the (go-ahead); the 4th parts in it are the optional |
| Filed check | "and double check filed ones" |  | filed18/FILED-18-RECHECK-; HFILED18 | the |
| Re-screen | "two days before claims" (, still in force) |  | reminders R2; applies to PN-7 | the |
''',pdf=True)
w('NO-MISSES-','''# NO-MISSES — 
Messages checked 2,690; mean coverage 0.982; flagged 36 (older chat rows; none new). New: .

| The words | Where |
|---|---|
| "1 ok" | ladder correction logged as accepted; C<M 264/264, M<P 239/264 |
| "" | 1.5 mm is not a header width in the files; scanned 792 modes; claim 6 kept at over 2 mm to 6 mm; 2.5-4.5 mm stays claim 7 |
| "?" | answered: no typing; 55-row one-box sheet |
| "4 yes" | PN-7: 35 claims, 10 independent, 39 parts, 0 problems |
| "double check filed ones" | all 18 filed rechecked; flags for counsel listed; no filed document edited |

Also confirmed: C1, C6, C2+C3 and the hypocaust coupling are now in PN-7; B1 in PN-6. Picks in no draft are listed in `filed18/FILED-18-RECHECK-`.
''',pdf=True)
w('SIM-COVERAGE-','''# SIM COVERAGE — 
- Registry 697 sims (+10). Needs-sim check: unserved new keys 0; picks unserved 0; skipped 0; missing 0; **needs_sim 0**.
- Tests: **314/314 OK** (299 + 15 in ).
- Combine: 2,431 items, 5,907,330 ordered pairs, 0 skipped, 542 new knobs, 2,690 messages checked. ADOPT 168 zero-partner rows []; ZERO rows 48 (carried; the new zero row CHOICE--4 is a optional design choice that has no partner yet, not an error).
- Mapping: HHEADER -> header_width_; HLADDEROK -> ladder_accepted_; HPN7YES -> pn7_draft_; HRESTATED -> problem_sheet_; HFILED18 -> filed18_recheck_; HMAP7 -> claim_map_; HFEES10 -> fees_ten_; HDEC86 -> decisions_; CHOICE--1..5 -> sealed_choices_; all -> adopt_everywhere_.
- Results: header 0 problems / 59.6 % / 79.8 %; PN-7 0 / 35 claims / 39 parts; sheet 55 rows; filed-18 18/18; map 421 rows; fees 650 / 1,300 / 3,250.
''',pdf=False)
w('SKIPPED-AND-LOW-RANKED-','''# SKIPPED AND LOW-RANKED — 
- Skipped pairs 0 of 5,907,330; missing 0.
- Went down: 1.5 mm as a header width (best in 0 of 792 modes; about 60 % of best flux); standalone hypocaust kit as a claim (crowded; dependent and mode only); PN-7 hydro wheel as an independent (tens of watts; dependent only).
- Not run: paid search, bench tests B1-B15, any filing, purchase or contact, legal-status or expiry check of any cited patent, foreign search, drawings (HELD), separate drafts for the spider unit or other optional design choices (not built), tracing each of about 617 pick keys to a draft.
''',pdf=False)
w('SAFE-SUMMARY-','''# SAFE SUMMARY —  (outward-safe)
the project accepted a correction, asked for the best thin-header width to be chosen, asked what "restated" meant, said yes to one more private filing draft and asked for a recheck of the filed applications. Ten private drafts now exist as content for the US only; none is new-filed. Eighteen provisionals filed earlier were rechecked against the records; issues are listed for the lawyer. Nothing was sent, paid or contacted. Secrets, military and nuclear items are named only; sealed items are counts only.
''',pdf=False)
w('ERRATA-','''# ERRATA LOG ()

---
## ERRATA (added Sat Nov 28, 2026, run )
1. **Draft and fee counts:** earlier text saying "nine provisionals" and "$585 micro" is stale. Now ten (PN-1, PN-2, PN-3, PN-4, PN-5A-D, PN-6, PN-7) = **$650 micro, $1,300 small, $3,250 undiscounted**. Fixed in the live `COUNSEL-INTAKE-CHEAT-SHEET.md` (backup `.bak-20261128-235158-pre-`) and decision item 19 reading.
2. **Size fee rule:** earlier notes said "spec over 100 pages". Correct rule (37 CFR 1.16(s), code 3085): specification AND drawings together over 100 sheets; micro $90 per 50 sheets or part. Cheat sheet corrected. This matters for filed PPA-17 (117 sheets).
3. **Wrong citation:** an earlier research memo cited "US 12,196,448" for a sewage or sump idea. The patent is actually "Sink drain devices and methods". Not used in PN-7. EO-4095 dropped (link unreachable); EP 0 291 619 and US 12,316,129 B2 returned 404 and were dropped. US 6,189,811 B1 is a portable pump with a PV-charged battery, not a sump backup.
4. **1.5 mm:** an earlier unverified summary line said "1.5 mm = pin-fin spacing or gyroid cell". Not supported by any file; removed. 1.5 mm is not a header width in the words or the files; as a header width it is best in 0 of 792 modes.
5. **Ladder:**  correction kept and accepted ("1 ok").
6. **Filed-doc notes for counsel (filed documents NOT edited):** PPA-17 README contradicts itself on the size fee; PPA-18 README still says "DRAFT, NOT FILED"; FILING-PACKET-INDEX titled "15 provisionals"; PPA-4 receipt missing from the Nov 26 table.

Backups: `.bak-20261128-235158-pre-` beside each edited live file; start backup `BACKUP-START--20261128-235158.tgz`.
''',pdf=False)
w('FILING-UPDATE-CANDIDATES-','''# FILING UPDATE CANDIDATES —  (content only; nothing filed)
Sat Nov 28, 2026 (Pacific). US only, civilian. Drawings HELD until "get all ready to file". Micro status is the certification.

| Draft | File () | Claims (indep) | Parts | Status | Needs on record |
|---|---|---|---|---|---|
| PN-1 | `ppa-19-packet-2026-11-27/` (protected) + narrowing addendum | 80 (10) | text only | review; claim 22 NEAR | review; re-screen 2 days before |
| PN-2 | `pn2/` combined upload set (77 sheets) | 14 | text only | ready; 20B-2A CROWDED/NEAR | review |
| PN-3 | `pn3/PN-3-FIN-BLOCK-...-.pdf` | 23 (5) | 20 | rebuilt; header decided (over 2 to 6 mm) | answer sheet rows |
| PN-4 | `ppa21/PPA-21-...-.pdf` | 96 (30) | 58 | rebuilt | sheet rows (10 4th parts) |
| PN-5A | `split/PN-5A-...-.pdf` | 43 (25) | 37 | rebuilt | export review first |
| PN-5B | `split/PN-5B-...-.pdf` | 43 (25) | 37 | rebuilt | export review first |
| PN-5C | `split/PN-5C-...-.pdf` | 23 (13) | 21 | rebuilt | export review first |
| PN-5D | `split/PN-5D-...-.pdf` | 43 (25) | 37 | rebuilt | sheet rows |
| PN-6 | `b1/PN-6-...-.pdf` | 21 (5) | 27 | rebuilt; art NEAR | design OK |
| **PN-7 (new)** | `pn7/PN-7-WATER-SIDE-RETROFITS-...-.pdf` | 35 (10) | 39 | new; F1 NEAR/CROWDED, F2 CROWDED/NEAR, F3 NEAR/CROWDED | design OK; open gap: spider unit |

**Fee:** ten x $65 = **$650** micro ($1,300 small; $3,250 undiscounted). Size fee only if specification plus drawings exceed 100 sheets (none of the drafts has drawings yet).

**Gaps:** spider service unit (PN-7 part 1616) has no full description in any text; PPA-14 to 18 build detail is in no draft; 28 + 10 fourth parts await the answers; PN-7 may draw a restriction (three families), a split into three drafts is a counsel question.

**Not done by design:** no filing, no payment, no contact, no drawings, no unsealing.
''',pdf=True)
w('RESULTS-','''# RESULTS — : ladder accepted; PN-3 header decided; "restated" sheet; PN-7 built; filed 18 rechecked

%s. **Nothing was filed, sent, paid or contacted.** Drawings stay HELD. US only, civilian. All performance numbers are model-only with ASSUMED inputs. Sealed items are counts only (A 28 / B 53 / C 3).

## 0. What you said and what was done
**:** ""

## 1. "1 ok" — ladder
Logged as accepted. C below M in 264 of 264 modes; M below P in 239 of 264 (lowest P/M 0.883; 237 in the recorder's flat-header baseline). Tier order is by size, by definition, not guaranteed performance.

## 2. "wasn't 1.5mm best?" — PN-3 thin header
1.5 mm is **not a header width** in your words or any file; the number appears only in your message. I tested it as one: across 792 modes (widths 1 to 20 mm) it is best in **0** and gives about 60 %% of best flux; the 1 to 2 mm band overlaps US 7,353,859 (0.5 to 2 mm). Best width falls over 2 to 6 mm in 79.8 %% of modes (96 %% up to 10 mm).
**Decision (as you asked): independent claim 6 stays wider than 2 mm and not wider than 6 mm; your 2.5 to 4.5 mm stays dependent claim 7.** Narrow modes are listed as alternatives. PN-3 rebuilt: 23 claims, 5 independent, 20 parts, 0 problems. You can change it.
![header](chart-header-.png)
`header/HEADER-DECISION-.pdf`

## 3. "what do you mean restated?"
No typing. It meant you had not yet said the 28 PN-5 and 10 PN-4 fourth parts in your own words one by one, and those parts are the optional proposals (inventorship matters: USPTO revised guidance of Nov 28, 2025, Fed. Reg. 2025-21457: AI is a tool; only a person who conceives the complete invention is an inventor). `sheet/PARTS-AND-PROBLEMS-SHEET-.pdf`: 55 rows (PN-3 4, PN-4 10, PN-5 28, PN-6 6, PN-7 7), each a problem, labelled "optional OPTION", with Yes / No / My own idea boxes. A reply like "accept 1-10, reject 14, own idea on 33" is enough.

## 4. "yes" — PN-7 water-side retrofits
New provisional (docket JX-PPA-029, proposed): C1 sewage ride-through, C6 flood-water sink for vaults, C2+C3 in-unit heat pumps with isolated backflow-safe loop, fibre-ice store, remainder cap, heat-to-heating, hypocaust coupling as dependents.
35 claims, 10 independent, 39 parts (1600-1692), 8 sub-assemblies, 10 steps, 12 drawing items (HELD), 0 problems on the machine check. Model numbers (ASSUMED): ride-through 0/16/60 h; vault sink about 0/3/10 kW; ice store 0/9.3/23.2 h; hypocaust 50/342/2051 W/m.
![drafts](chart-drafts-.png)
**Deep screen (free search; not an FTO opinion):** 27 patent documents and one product page opened. F1 NEAR/CROWDED; F2 CROWDED/NEAR; F3 NEAR/CROWDED; hypocaust CROWDED (dependent only). Only the combinations look open; professional search needed. `screen/DEEP-SCREEN-PN7-.pdf`.
**Open gap:** the spider service unit (part 1616) is not fully described in any filed or numbered draft; the definition is softened.

## 5. "double check filed ones"
`filed18/FILED-18-RECHECK-.pdf` (and CSV). All 18 match: spec pages, drawing sheets, claim counts (18/18); filed text equals extracted text (18/18); app numbers consistent; no duplicate numeral found. **Flags for counsel (filed documents not edited):**
- **HIGH:** PPA-17 (64/206,028) is 117 sheets (56 + 61), only $65 paid, so a $90 micro size fee (code 3085) is expected; I cannot see the USPTO mail.
- MED: PPA-17 README contradicts itself; PPA-18 README still says "DRAFT, NOT FILED"; index titled "15 provisionals"; PPA-4 receipt (64/204,991) not in the Nov 26 table.
- LOW: FS-F figure list is short 9 sheets; PPA-4 filed vs source differ on purpose (nuclear/SMR held out); PPA-17 claims 124, 144, 151, 156 cross-reference other claims.
- **New matter:** most PN-3 to PN-7 parts are new against the 18 filed texts (keyword-level, heuristic). A later non-provisional may claim benefit of each filed provisional only for what it supports; deadline about Nov 23-24, 2027.
**Now in numbered drafts:** C1, C6, C2+C3, hypocaust (PN-7); B1 (PN-6). **In no draft or filed text:** SC1, SC2, SC3, SC4, the spider/creature family, SC7, hurricane / oil replacement / space garbage-patch families (need a human check); parked or by design: SC6, SC8, B2 and the 53 sealed category-B items. About 617 pick keys were not each traced.

## 6. Fees
Ten provisionals x $65 = **$650** micro ($1,300 small; $3,250 undiscounted). Size fee: specification plus drawings over 100 sheets ($90 per 50 sheets, micro). Micro status is your own certification.

## 7. Full run
2,431 items, 5,907,330 ordered pairs, 0 skipped; 2,690 messages checked; registry 697 sims (+10); tests **314/314**; needs_sim **0**. Claim-part-drawing map: 421 rows, 0 unmapped. Checksums: see `scratch/verify-end-.log`.

## 8. Open items
- Answer the sheet (fourth parts, PN-3/6/7 choices); counsel on inventorship.
- PPA-17 size fee and PPA-4 receipt: check USPTO mail.
- Export review before any foreign filing (PN-5A/B/C first).
- Bench tests B1-B15 not run; professional search for PN-6 and PN-7; drawings HELD; counsel intake call Mon Dec 7, 2026 (intake only); grace period about Sep 29, 2027.
- **Re-screen TWO DAYS before claims are filed or finalized** (includes PN-7).
- PPA-14 to 18 build detail has no draft; planner not built.
'''%STAMP,pdf=True)
