#!/usr/bin/env python3
# Day-1 audit markdown writer (Dec 11, 2026). Writes only into the two audit folders.
import json, os, re, collections, subprocess
B='/workspace/legal/09-new-ideas/'; L='/workspace/legal/'
PRIV=L+'trade-secrets-private/DAY1-PRIVATE-AUDIT-DEC11/'; PUB=B+'DAY1-FULL-AUDIT-DEC11/'
G=json.load(open(PRIV+'gen-data.json')); rows=G['rows']; inv=G['inv']
PX=json.load(open(PRIV+'private-crosscheck.json')); PK=json.load(open(PRIV+'packet-flag-detail.json')); SC=json.load(open(PRIV+'serial-crosscheck.json'))
R={r['docket']:r for r in rows}
tp=sum(r['total_pages'] for r in rows); tc=sum(r['claims_in_pdf'] for r in rows)
ti=sum(int(r['independent']) for r in rows)
smin=min(rows,key=lambda r:r['total_pages']); smax=max(r['total_pages'] for r in rows)
maxp=[r['docket'] for r in rows if r['total_pages']==smax]
stale=[r for r in rows if r['filing_card_current']!='yes']
sermen=sum(SC[d]['serial_mentions'] for d in SC); pairs=sum(SC[d]['name_pairs_checked'] for d in SC); mis=sum(len(SC[d]['mismatches']) for d in SC)
SEALNAME=re.compile(r'syldrun|holdgate|capsule|light-being|switchoff',re.I)
seal_files={d:[s[0] for s in v['support'] if any(SEALNAME.search(h) for h in s[1])] for d,v in PK.items()}
seal_files={d:v for d,v in seal_files.items() if v}
nseal=sum(len(v) for v in seal_files.values())
vault_files={d:[s[0] for s in v['support'] if s[2]] for d,v in PK.items()}; vault_files={d:v for d,v in vault_files.items() if v}
u050=PK['JX-PPA-050']['upload']; u050s=len(u050['PPA-B2-DC-specification.pdf']['strict']); u050d=len(u050['PPA-B2-DC-drawings.pdf']['strict'])
md050=[l for l in open(B+'packet-B2-earth-sheltered-data-center/src/PPA-B2-DC-spec.md') if re.search(r'fallout|nuclear|kearny|ORNL',l,re.I)]
dl=collections.OrderedDict()
for x in inv: dl.setdefault((x['twelve_month_nonprovisional_pct_deadline'],x['deadline_weekday']),[]).append(x)
def mon(s):
    import datetime; d=datetime.date.fromisoformat(s); return d.strftime('%a %b ')+str(d.day)+d.strftime(', %Y')
ais=[x for x in inv if x['aia122_cnREDACTED']=='submitted']; ain=[x for x in inv if x['aia122_cnREDACTED']!='submitted']
ai_first=min(ais,key=lambda x:x['aia122_receipt_pt'] if 'Dec 3' in x['aia122_receipt_pt'] else 'Z')['aia122_receipt_pt']
cites=[(r['docket'],r['claims_citing_filed_numbers']) for r in rows if r['claims_citing_filed_numbers']!='none']
P=[]
a=P.append
a('# Day-1 Full Audit - Friday, Dec 11, 2026 (America/Los_Angeles)')
a('')
a('Phase 4 of the Dec 11 overnight pipeline. Strictly read-only: no packet, spec, drawing, filing card, filed record or private file was edited, moved or re-permissioned. Nothing was filed, signed, emailed, posted, uploaded or paid. The master words file was not opened. Every count below was read from disk this morning (pdfinfo, pdftotext, sha256sum -c, direct text scans).')
a('')
a('## Bucket 1 - The 21 unfiled public packets')
a('')
a('Packets: JX-PPA-039 to 051 (040 is #386), 053 to 057, 062 (#385), 063 (#450), 064. Full per-packet table: UNFILED-21-AUDIT.csv.')
a('')
a('**What was checked directly on disk**')
a('- Spec PDF and drawings PDF: 21 of 21 exist and open in pdfinfo and pdftotext.')
a('- Pages: %d pages across all 21 (spec plus drawings). Smallest %s at %d; largest %s at %d. All 21 are under 100 pages, so no size fee applies.'%(tp,smin['docket'],smin['total_pages'],' and '.join(maxp),smax))
a('- Claims: the claim count in each rebuilt spec PDF equals PACKET-BUILD-SUMMARY.csv and the spec source in 21 of 21 (%d claims in total, %d independent). Spec pages, drawing pages and the spec PDF SHA-256 also equal the summary in 21 of 21.'%(tc,ti))
a('- Long dashes: 0 em or en dashes in all 21 spec sources, all 21 spec PDFs and all 21 drawings PDFs.')
a('- Checksums: the current manifest passes sha256sum -c in 21 of 21. JX-PPA-040: SHA256SUMS-DEC11-v8.txt passes 183 of 183; its legacy SHA256SUMS.txt still fails on FILING-CARD.pdf, FILING-CARD.md and README.md, and its 6 older Dec 10 manifests also fail on FILING-CARD.pdf (plus RUNS-DEC10.md and PRIOR-ART-CHECK-JX-PPA-040.md in SHA256SUMS-DEC10.txt).')
a('- Backups: backups/pre-phase3-claims-20261211/ exists in 21 of 21 (4 or 5 files each).')
a('- Upload files (spec PDF plus drawings PDF) scanned for sealed or private terms and personal data: 0 in 20 of 21, and 0 personal data in all 21. JX-PPA-050 is the one exception, and it is public text (see decision 1).')
a('- Private files copied into public folders: 0. None of the %d public files in the 21 packets and the 3 Phase 1 to 3 report folders is byte-identical to any of the %d private files, and no public file name carries a sealed word.'%(PX['public_files_hashed'],PX['private_files_hashed']))
a('- Filed-number cross-check: every packet lists all 34 filed applications. %d filed-number mentions in the 21 spec sources; 0 point to a number outside the 34-application inventory; %d name-to-number pairs (for example "PN-8A: U.S. Provisional Application No. 64/209,401") checked, 0 mismatched. The only odd number seen anywhere, 64/210,285, is an OCR misreading of 64/210,235 inside a screenshot text file in aia122-/look-; it is in no packet.'%(sermen,pairs))
a('')
a('**USPTO fee if all are filed as micro entity provisionals ($65 each, no size fees):**')
a('- 21 x $65 = **$1,365**')
a('- 20 x $65 = **$1,300** if 047 merges into 045')
a('')
a('**Decisions waiting for project (nothing was changed)**')
a('1. JX-PPA-050 civil-defense shelter text. Phase 3 called it 3 lines. The disk shows more: %d lines of the spec source (%d lines in the spec PDF, %d label in drawing FIG-12) carry this public shelter material: the Kearny ORNL-5037 citation and its halving-thickness figures, the FEMA TR-87 citation and its protection-factor figures, the second-use shelter sentence, and the matching background and summary sentences. It is public civil-defense science, not sealed work. Keep it, or reword it.'%(len(md050),u050s,u050d))
a('2. Merge JX-PPA-047 into JX-PPA-045, or keep both ($65 difference).')
a('3. JX-PPA-064 width: the spec table says about 37.95 m (source row marked LISTING, not opened); the Phase 2 Engineering page shows 38 m. Cite the source or change to about 38 m.')
a('4. JX-PPA-050 thin stand-alone independents: claim 32 (building a city upward with existing buildings as struts) and claim 35 (stand-alone elevator-bin waste-to-fuel factory). Counsel to weigh.')
a('5. Claims that name filed applications by number (fine in a provisional; counsel may turn them into structural wording later): ' + '; '.join('%s %s'%(d,c.replace('c','claim ',1) if False else c) for d,c in cites) + '. JX-PPA-062 claim 22 refers to "the incorporated applications" without a number.')
a('')
a('**Polish items found (not changed)**')
a('6. Stale filing cards: %d of 21 filing cards still show pre-Phase-3 numbers (%s). Only %s match today. READMEs still describe claims as "rough placeholders".'%(len(stale),', '.join('%s card %s vs now %d pages / %d claims'%(r['docket'],r['filing_card_pages_claims'],r['spec_pages'],r['claims_in_pdf']) for r in stale),', '.join(r['docket'] for r in rows if r['filing_card_current']=='yes')))
a('7. JX-PPA-040 upload risk: FILING-CARD.md "Upload 1" still names JX-PPA-040-specification-v5-dec10.pdf (25 pages, 80 claims); the current spec is v8 (27 pages, 85 claims) and the drawings are v5. The folder also holds an unversioned JX-PPA-040-specification.pdf and JX-PPA-040-drawings.pdf whose SHA-256 differ from v8 and v5, specs v2 to v7, 8 REVIEW-COMBINED PDFs and CLAIM-REVIEW.pdf. The folder has no blank PTO-SB-15A (the other 20 have one).')
a('8. Stale "placeholder" wording: JX-PPA-048 section 6.15.7 heading and one sentence still say the claims are placeholders (2 mentions). JX-PPA-043: the only "placeholder" line on disk is about ASSUMED load inputs in a margin template, not the claims (the Phase 3 binder note on 043 does not match the disk).')
a('9. Non-upload support files inside packet folders carry sealed term lists or a sealed project name in plain text: %d files in %d packets (%s). They are scan scripts, scan logs and older review PDFs, never upload files. Exact paths are in the private audit. project decides whether to move them to the private folder or swap the lists for encoded ones.'%(nseal,len(seal_files),', '.join('%s %d'%(d,len(v)) for d,v in seal_files.items())))
a('10. The JX-PPA-052 vaulted name appears in 3 shared build files in each of JX-PPA-051 and JX-PPA-053 (runs/tiers_b2.py, runs/build_b2.py, runs/TIERS-B2.json). Not upload files.')
a('')
a('**Vaulted items (JX-PPA-052 and master rows 325 and 326)**')
a('- JX-PPA-052 is absent from PACKET-BUILD-SUMMARY.csv and the Phase 3 claim sets; the Phase 1 scoreboard and the Phase 2 sweep name it only as excluded. VAULT-ONLY decision recorded 2026-12-11  in PRE-CLAIMS-GAP-AUDIT-DEC11/VAULT-ONLY-DECISIONS-DEC11.md.')
a('- Rows 325 and 326: VAULT-ONLY, recorded in the same file (project, Dec 11, ""). No packet exists for either.')
a('- Polish: the 052 packet folder README.md and FILING-CARD.md carry no vault marker and still read as an upload-ready draft ("YES, as Specification"). Adding a vault note is project\'s call.')
a('')
a('## Bucket 2 - Already-filed applications')
a('')
a('Source: Patent Center Receipt History export (filed-check-/PATENT-CENTER-RECEIPT-HISTORY-.csv), cross-read with FILED-CHECK-.md and the AIA/122 records. Full table: FILED-APPS-INVENTORY.csv.')
a('')
a('- **34 filed U.S. provisional applications**, all micro entity, first named inventor the project.')
c=collections.Counter(x['receipt_date_patent_center'] for x in inv)
a('- Patent Center receipt dates: ' + '; '.join('%s: %d'%(k,v) for k,v in sorted(c.items())) + '.')
a('')
a('**12-month deadlines (nonprovisional conversion and PCT/foreign priority), earliest first**')
for (d,w),xs in dl.items():
    a('- **%s**: %d applications (%s)'%(mon(d),len(xs),', '.join('%s %s'%(x['filing'] or x['docket_as_filed'],x['application_number']) for x in xs)))
a('- None of these dates falls on a weekend or a federal holiday.')
a('- Date notes on disk: PPA-18 (64/206,175) receipt text reads 11/25/2026 12:18:24 AM with no zone while Patent Center lists 11/24/2026, so the earlier Nov 24, 2027 is used. PN-8A to PN-8E2 were sent Nov 30, 2026 9:06 to , which is Dec 1 Eastern; Patent Center lists Dec 1. The dates come from Receipt History, not official filing receipts; counsel to confirm.')
a('- Earlier dates on record (00-CHECKLIST.md): the SPLITBAY page was public by at least Nov 7, 2026 (U.S. grace deadline before Nov 7, 2027 for those vehicle features, earlier if the page went up earlier), and X posts of Nov 11 to 12, 2026 (about Nov 11, 2027). The two vaulted master rows were public on Aug 26, 2026 (about Aug 26, 2027, only if reopened).')
a('')
a('**Customer number REDACTED_CUSTOMER_NUMBER and AIA/122**')
a('- 34 AIA/122 forms were filled; **33 were submitted** between %s and %s (receipts 12/04/2026 2:48:44 to 3:56:35 AM ET), each with a saved confirmation screenshot.'%(ai_first,max(ais,key=lambda x:x['aia122_receipt_pt'] if 'Dec 4' in x['aia122_receipt_pt'] else '')['aia122_receipt_pt']))
a('- **Open: JX-PPA-FS-B (64/205,050) was not submitted**: skipped because no Electronic Payment Receipt PDF or verified confirmation number is on disk. It still points at the old correspondence address.')
a('- Last recorded Patent Center look (look-/NOTES-round2.txt): Receipt History showed 40 submissions (32 rows dated 12/04/2026 plus 8 dated 12/01/2026), which is one fewer 12/04 row than the 33 logged submissions; Workbench Applications under the customer-number filter showed "No data available"; application-number searches returned "not available". The association is not yet shown on disk as visible in Patent Center. Recheck when convenient.')
a('- Docket strings as filed (informational, from Receipt History): JK-PPA-FS-A (typed JK, not JX), JX-PPA-2 to JX-PPA-6, JX-PPA-14, JX-PPA-15, JX-PPA-20D.')
a('- No USPTO-issued office action, Notice to File Missing Parts, fee notice or Licensing and Review decision record was found in 02-patents, 03-nonprovisionals, 08-uspto-accounts, 10-filing-packet, 00-CHECKLIST.md, filed-check- or aia122-. The phrases that do appear there are general guidance inside the November drafts.')
a('- Local filed copies: 10-filing-packet/SHA256SUMS.txt passes 30 of 30 (spec and drawings for PPA-1 to 6, FS-A to G, 14 and 15).')
a('- Not filed, on record: NP-1 to NP-6 nonprovisional drafts (03-nonprovisionals; NP-7 archived), PN-8H / JX-PPA-036 (held), PN-5A to 5D / JX-PPA-024A to D (packets exist, export check first). 00-CHECKLIST.md still opens with the Nov 12 line "Nothing has been filed or submitted", which the 34 filings have since overtaken.')
a('- Cross-check with Bucket 1: 0 broken or mistyped filed numbers in the 21 packets (%d mentions, %d name-to-number pairs, %d mismatches).'%(sermen,pairs,mis))
a('')
a('## Bucket 3 - Private and sealed items (pointer only)')
pl=PX['perm_summary']; loose=sum(v['loose'] for v in pl.values())+PX['venv_loose']
a('- Full private audit saved in the private folder (folder 700, files 600). Private checksum manifests: 8 of 8 pass in full; 2 pre-run baselines differ on 1 later-updated notes file each, as expected, and 1 November snapshot differs on 1 file.')
a('- Permissions: loose modes were found in the private folders (details and exact chmod commands in the private audit). Nothing was re-permissioned by this audit.')
a('- Cross-contamination: 0 private files copied into the 21 packets or the 3 report folders; the only boundary items are the non-upload support files in item 9 and the 050 public shelter text in decision 1.')
a('')
a('## Files in this folder')
a('- DAY1-AUDIT-SUMMARY.md (this briefing), UNFILED-21-AUDIT.csv, FILED-APPS-INVENTORY.csv, LEAK-CHECK.txt, CHECKSUMS.txt (verify with: sha256sum -c CHECKSUMS.txt).')
open(PUB+'DAY1-AUDIT-SUMMARY.md','w').write('\n'.join(P)+'\n')
print('\n'.join(P)[:200])
