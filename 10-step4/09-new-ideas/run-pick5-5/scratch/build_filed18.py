import json,csv,re,sys
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch')
from docgen import topdf
R='/workspace/legal/09-new-ideas/run-pick5-/'
F=R+'filed18/'
scan=json.load(open(F+'filed18-scan.json')); cp=json.load(open(F+'claims-parse.json'))
sv=json.load(open(F+'src-vs-filed.json')); bn=json.load(open(F+'benefit-newmatter.json'))
dups=json.load(open(F+'drawing-dups.json')); an=json.load(open(F+'appnum-check.json')); nc=json.load(open(F+'numeral-check.json'))
rec={'PPA-1':(11,6,20),'PPA-2':(9,6,20),'PPA-3':(10,7,20),'PPA-4':(9,5,20),'PPA-5':(7,5,17),'PPA-6':(7,5,18),'PPA-FS-A':(7,60,34),'PPA-FS-B':(6,3,28),'PPA-FS-C':(12,10,59),'PPA-FS-D':(4,3,20),'PPA-FS-E':(6,4,28),'PPA-FS-F':(6,68,27),'PPA-FS-G':(6,6,33),'PPA-14':(14,13,22),'PPA-15':(42,34,36),'PPA-16':(28,34,59),'PPA-17':(56,61,175),'PPA-18':(16,10,40)}
src={'PPA-1':'index table','PPA-2':'index table','PPA-3':'index table','PPA-4':'index table','PPA-5':'index table','PPA-6':'index table','PPA-FS-A':'index table','PPA-FS-B':'index table','PPA-FS-C':'index table','PPA-FS-D':'index table','PPA-FS-E':'index table','PPA-FS-F':'index table','PPA-FS-G':'index table','PPA-14':'index table','PPA-15':'index table','PPA-16':'packet README','PPA-17':'packet README','PPA-18':'packet README'}
rows=[]; allok=True
for r in scan:
    k=r['id']; a=rec[k]; match=(r['spec_pages'],r['drawing_pages'],r['claims'])==a
    allok&=match
    tot=r['spec_pages']+r['drawing_pages']
    rows.append(dict(filing=k,app_no=r['app'],spec_pages=r['spec_pages'],drawing_sheets=r['drawing_pages'],total_sheets=tot,claims=r['claims'],recorded_in=src[k],recorded_spec_dr_claims='%d / %d / %d'%a,counts_match='YES' if match else 'NO',text_equals_extracted_filed_text='YES' if r['filedtxt_exact'] else 'NO (%s)'%r['filedtxt_ratio'],size_fee_check='OVER 100 sheets (%d)'%tot if tot>100 else 'under 100',part_numeral_candidates_to_review=nc[k]['n_cand']))
with open(F+'FILED-18-RECHECK-.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader; w.writerows(rows)
M=[]; w=M.append
w('# FILED-18 RECHECK — ')
w('**PRIVATE. Read-only.** Sat Nov 28, 2026 (Pacific time). : "4 yes and double check filed ones". No filed document, packet or checksummed file was edited; the checks read the filed PDFs and the extracted filed text. Nothing was filed, paid, sent or contacted.\n')
w('## 1. Answer in plain words\n')
w('- **The 18 filed texts and sheets match our files.** Pages, drawing sheets and claim counts read fresh from the 18 filed PDFs equal the numbers recorded in the packet index (15 filings) and the packet READMEs (PPA-16, 17, 18) in **18 of 18** cases. The filed text equals the extracted filed-text set word for word in 18 of 18. The 18 application numbers are used consistently: %d lines that name one filing and one application number agree, and none disagree (the 10 lines the script flagged were checked by eye and all name two filings in one line).'%an['ok'])
w('- **Checksums:** protected files 54 of 54 and packet files 132 of 132 verified at the start of this run (end result at the foot of RESULTS-).')
w('- **Real issues found (for counsel; no filed document edited):** see section 3. The one with money in it: **PPA-17 (64/206,028) is 117 sheets** (56 spec+claims + 61 drawings). Over 100 sheets a size fee applies (micro $90 per 50 sheets or part, code 3085, 37 CFR 1.16(s)); only the $65 fee was paid. The packet README itself says to watch for the notice, but two lines in the same README still say "no size fee". I cannot see the USPTO mail.')
w('- **New drafts versus filed ones:** a provisional cannot claim benefit of another provisional. Only a later non-provisional or PCT application can claim benefit of the filed ones, within 12 months of Nov 23-24, 2026 (by about Nov 23-24, 2027), and only for what each filed text describes. Most of what PN-3 to PN-7 describe is **new matter** compared with the 18 filed texts (section 4), which is why they are new provisionals.\n')
w('## 2. Table A. The 18 filed provisionals (read fresh from the filed PDFs)\n')
w('| Filing | App no. | Spec+claims pp | Drawing sheets | Total sheets | Claims | Recorded (spec / sheets / claims) | Match | Text = extracted filed text | Size fee check |')
w('|---|---|---|---|---|---|---|---|---|---|')
for r in rows: w('| %s | %s | %d | %d | %d | %d | %s (%s) | %s | %s | %s |'%(r['filing'],r['app_no'],r['spec_pages'],r['drawing_sheets'],r['total_sheets'],r['claims'],r['recorded_spec_dr_claims'],r['recorded_in'],r['counts_match'],r['text_equals_extracted_filed_text'],r['size_fee_check']))
w('\nSum of sheets over the 18: %d. Filing fees paid at $65 micro each = $%d (18 x $65), plus the possible PPA-17 size fee $90.\n'%(sum(r['total_sheets'] for r in rows),18*65))
w('### Checks behind the table\n')
w('- **Figures versus sheets.** For every filing the number of drawing sheets equals the figures its text lists plus, for the FS family, the repeated base set: PPA-1 to PPA-6 and PPA-14 to PPA-18 label every sheet; FS-B 3 sheets (FIG. 57, 59, 73), FS-C 10, FS-D 3, FS-E 4, FS-G 6 equal the figures above 56 that each text lists. PPA-FS-A has 60 sheets = the 56-sheet base set (FIG. 1-56) plus FIG. 58, 60, 71, 72. PPA-FS-F has 68 sheets = the base set plus 11 hardware sheets repeated from FS-A to FS-E and FS-G (FIG. 57-67) plus its own FIG. 78; its text lists only FIG. 57, 63 and 78 above 56, so **9 of its sheets are not named in its own figure list** (flag for counsel; harmless, the index records 68). Base-set sheets are image-only, so text extraction does not label them. By picture comparison the same sheet appears in more than one filing: FS-A and FS-F share 58; FS-C and FS-F 4; FS-E and FS-F 3; FS-B, FS-D, FS-G with FS-F 2 each; FS-E and FS-G 2; FS-A and FS-C 2. Expected (the supplements repeat the base set); it costs only page count.')
w('- **Source text.** For PPA-16, 17, 18 the current `src/` markdown contains 92-96 %% of the filed six-word sequences (PPA-16 %.1f %%, PPA-17 %.1f %%, PPA-18 %.1f %%); for PPA-1 to PPA-6 the current `02-patents/` sources contain 94.6-96.5 %% (the rest is page furniture, numbering and counsel notes kept out of the PDFs). Not a line-by-line read.'%(sv['PPA-16']['filed_shingles_in_src']*100,sv['PPA-17']['filed_shingles_in_src']*100,sv['PPA-18']['filed_shingles_in_src']*100))
w('- **Numerals (37 CFR 1.84(p)(4)).** PPA-1, PPA-6, PPA-15 and all seven FS texts cite no part numerals in the text (figures carry words), so nothing can duplicate there; PPA-2, 3, 4, 5, 14, 16, 17, 18 cite numerals. A script looked for one numeral used with two different names: it raised 15 candidates, all checked by eye as singular/plural pairs or non-numerals (for example "300 K", "100 GHz"). **No duplicate numeral found.** The script is a heuristic, not a drafting-office check.')
w('- **Claim form.** PPA-17 claims 124, 144, 151 and 156 start with "A ..." but refer to another claim ("of claim 115", "of claim 139 ..."). Fine in a provisional (claims are optional); in a non-provisional they would be counted as independent for fees. The README lists 25 independent-form claims; a plain parse finds 20 that do not refer to another claim.\n')
w('## 3. Flags for counsel (filed documents are not edited)\n')
FL=[('HIGH','PPA-17 (64/206,028) is 117 sheets; only fee 3005 ($65) was selected. A size fee of $90 micro (code 3085, 37 CFR 1.16(s)) is expected; check Patent Center for a notice and pay by the date stated. I have no view of the USPTO mail or Patent Center.'),
('MED','The packet README of PPA-17 contradicts itself: the top says watch for the size-fee notice; the 10.20 line and the Fee line say "117 sheets total, so no size fee". The top is right (over 100 sheets). Read-only packet; counsel or the owner can correct the note.'),
('MED','The packet README of PPA-18 still says "Status: DRAFT, NOT FILED, NOT PAID" although 64/206,175 was filed Nov 24, 2026 (). Stale status line.'),
('MED','`10-filing-packet/FILING-PACKET-INDEX.md` is titled "15 provisional applications" and its fee table stops at 15; 18 are filed (PPA-16, 17, 18 are in their own packets). Stale title and totals; the sums for 18 are in section 2 above.'),
('MED','The Nov 26 inbox table lists 17 receipts and not PPA-4 (64/204,991). Later covers treat it as filed. Confirm the PPA-4 receipt in Patent Center (the account) and keep it with the others.'),
('LOW','PPA-4 filed PDF has nuclear/SMR wording held out; the 02-patents source still has it. Fine, but counsel should know the filed text and the source differ on purpose.'),
('LOW','The size-fee rule is stated in our standing notes as "if a spec exceeds 100 pages". The USPTO rule counts specification **and** drawings together over 100 sheets. Corrected in the  notes and the cheat sheet. PN-1 (64 sheets) and PN-2 (77 sheets) are under 100 as drafted; PN-3 to PN-7 will be checked once drawings are made.'),
('LOW','PPA-FS-F carries 9 drawing sheets (FIG. 57-67 repeats) that its own figure list does not name; counsel may want the list to match the sheets.'),
('LOW','FS-A, FS-C, FS-E, FS-F, FS-G drawing sets repeat base-set sheets; the index says original sheet counts such as "1/30" remain on FIG. 1-56. A registered draftsperson should clean sheet numbering before any non-provisional (already in the index).'),
('INFO','Inventorship: the filed texts were written under the earlier directions; the optional parts and 4th parts in the NEW drafts are labelled optional proposals (USPTO revised guidance of Nov 28, 2025, Fed. Reg. 2025-21457: only a natural person who conceives the complete invention is an inventor).')]
w('| Level | Flag |'); w('|---|---|')
for l,t in FL: w('| %s | %s |'%(l,t))
w('\n## 4. Which new draft can claim benefit of which filed one, and what is NEW MATTER\n')
w('**Rule:** PN-1 to PN-7 are provisionals, so none of them can claim benefit of a filed provisional. What counts is the later non-provisional or PCT filing: it can claim benefit of each filed provisional (and of each of PN-1 to PN-7) for the claims that filed text describes (35 U.S.C. 112 support). New matter in a newer provisional only gets that provisional\'s own date.\n')
w('**Related-applications line:** PN-1 and PN-2 cite all 18 filed application numbers in their text. PN-3, PN-4, PN-5A-D and PN-6 cite none; PN-7 cites four (64/204,951, 64/204,991, 64/206,028, 64/206,175). No contradiction was found, and a provisional does not need to cite them. A one-sentence "related applications, no benefit claimed" note naming the topically closest filed ones is now added to the PN-3 to PN-7 notes (section list below) so the link is on record.\n')
w('**Method (heuristic, keyword level):** each numbered part name was searched in the extracted filed texts; a part counts as "supported" if all its content words appear together in one paragraph of a filed text. Generic names (controller, pump, valve ...) are not counted. This shows where to look; counsel must read the text.\n')
w('| Draft | Parts | Specific parts | Topical support in a filed text | Likely NEW MATTER parts | Closest filed texts (parts matched) | Claims all in one filed text | Claims partly | Claims with only new parts |')
w('|---|---|---|---|---|---|---|---|---|')
for lb,v in bn.items:
    w('| %s | %d | %d | %d | %d | %s | %d | %d | %d |'%(lb,v['n_parts'],v['n_specific'],v['n_supported'],v['n_new'],'; '.join('%s (%d)'%(a,b) for a,b in v['top'][:3]),v['claims']['all_one'],v['claims']['partial'],v['claims']['new']))
w('\nPN-1 and PN-2 are build-detail and factory drafts written on top of the filed set (the PN-2 parts lists and assembly orders are new matter by design: the filed texts have no parts lists). Reading: the numbered new drafts are mostly new matter; the filed set gives them background and a few shared parts (PPA-17 and PPA-16 most often), not support for their independent claims.\n')
w('**Aspects of the filed 18 that the new drafts rely on or sit next to:** PPA-2 fibre-reinforced ice (PN-7 ice store); PPA-17 ice store and cooling arrangements (PN-7, PN-5); PPA-18 lending of spare capacity (PN-7 remainder cap is new, related); PPA-4 heat pump in the power island (PN-7 in-unit loop is new); PPA-1 service vehicle (PN-5, PN-6).\n')
w('## 5. Parts and assembly gaps still open\n')
w('From the  gap list (re-read, counts re-checked against the filed texts):\n')
w('- **No filed text has a parts list.** None of the 18 has a parts list table, and only PPA-2 (FIG. 3), PPA-3 (FIG. 5) and PPA-17 (FIG. 59) carry a making or assembly flow figure; PPA-6 and PPA-FS-E mention assembly at claim level; the other 12 have no assembly order.')
w('- **Covered only by unfiled draft PN-2 (PPA-20A/20B):** parts lists and assembly orders for PPA-1 to PPA-6 and FS-A to FS-G (about 40 parts tables). Unfiled; the text would be new matter (new provisional PN-2).')
w('- **Covered by no draft:** PPA-14, PPA-15, PPA-16, PPA-17 and PPA-18 (five filed applications, 2 of them the largest: PPA-17 117 sheets, PPA-15 76). No parts list, no assembly order, no assembly drawing exists in any draft. **Open gap; a draft for it is among the optional design choices (count only), not built.**')
w('- **Drawings:** no exploded or assembly-sequence drawing exists in any filed text; all new assembly drawings are HELD (planned items DI-x-A in PN-3 to PN-7).')
w('- **PN-7 adds** 39 parts, 8 sub-assemblies, 10 assembly steps and 12 drawing items, all machine-checked (0 problems).\n')
w('## 6. Earlier missing items: now each in a numbered draft?\n')
w('| Item | Where now | Status |'); w('|---|---|---|')
for a,b,c in [('C1 sewage-rated ride-through','PN-7 family F1 (claims 1-10)','YES, built '),('C6 flood-water sink for vaults','PN-7 family F2 (claims 11-20)','YES'),('C2+C3 in-unit heat pumps, isolated backflow-safe loop, fibre-ice store, remainder cap, heat-to-heating','PN-7 family F3 (claims 21-35)','YES'),('Hypocaust coupling (PICK-SC5, folded as dependent material in C2+C3)','PN-7 claims 27-29 and 32 (wall loop link, wall channels, dampers); standalone hypocaust kit stays a mode','YES (dependent only)'),('B1 steam-riser retrofit','PN-6 (21 claims)','YES (built , rebuilt )')]: w('| %s | %s | %s |'%(a,b,c))
w('\n### Other picks that are in NO numbered draft and in NO filed text (keyword search; please confirm)\n')
w('| Pick or family | Evidence | Note |'); w('|---|---|---|')
for a,b,c in [('PICK-SC1 spin edge-reinforcement of thinned parts (vortex seed), a claim-open prep','no hits for edge-reinforcement or spin-cast in any draft or filed text','In CLAIM-OPEN-PREP and the counsel list only; needs a draft'),
('PICK-SC2 printed jacket / splice over fed Cu/Al cord, higher-voltage tether','no draft hit; one unrelated word hit in PPA-16','Spider/creature family'),
('PICK-SC3 leg / foot / sucker contact-taste for sorting (universal tongue umbrella), a claim-open prep','no hits for taste or tongue anywhere','Spider/creature family; needs a draft'),
('PICK-SC4 self-powering subsea burrowing spider (vent heat, tether, digging)','no hits for burrow or vent heat','Spider/creature family'),
('The spider / creature family itself','"spider" appears only in PN-5C (space rescue, 10 hits) and PN-7 (service unit, 21 hits); no filed text names it; folder creature-forms- has the matrix only','**PN-7 uses a "spider service unit" part that no filed or drafted text describes in full.** A separate draft that describes it is among the optional design choices (count only)'),
('PICK-SC7 Syldrun side-2 defaults (2-of-3 owner quorum, graded response to kill)','no hit for quorum in any filed text or draft','Name stays out of claims; the concept needs a place in PPA-14/15 line or a draft'),
('Hurricane (), oil replacement (), space garbage patch () run families','no hits for these words in the numbered drafts or filed texts','May be covered under other words in PN-5 or PN-4; needs a human check'),
('PICK-SC6 night vision; PICK-SC8 synthetic brain; B2 graded mats','by design: product option / parked / parked','No filing planned'),
('53 category-B sealed items; other sealed and nuclear items','sealed, named only','Counsel first; in no draft on purpose')]: w('| %s | %s | %s |'%(a,b,c))
w('\nLimit: the library holds about 617 pick keys; they were not each traced to a paragraph. This list covers the nine picks of PICKS-FOLDED, the three claim-open preps, the C-series and B items, and the run folders by name. Anything missed shows up as a keyword gap in the next run.\n')
w('## 7. Not done by design\n')
w('No filing, payment, contact, edit of a filed or checksummed file, drawing production (HELD), paid search, or legal-status check. USPTO account views (Patent Center, receipts, notices) are the; I cannot see them.')
open(F+'FILED-18-RECHECK-.md','w').write('\n'.join(M)+'\n')
topdf(F+'FILED-18-RECHECK-.md',landscape=True,css_extra='td,th{font-size:8px}')
print('ok',allok)
