import csv,sys,os
sys.path.insert(0,'parent-pass')
exec(open('parent-pass/perfiling.py').read)
old={r['filing']:r for r in csv.DictReader(open('FILED-CHECK-.csv'))}
order=list(old.keys)
assert set(order)==set(F), (set(order)^set(F))
H=(f"""# FILED-CHECK--PARENT: the 34 filed provisionals, read against the words

Written Thursday, Dec 3, 2026 (America/Los_Angeles, PT). Draft for the parent to check on disk before anything goes to project. Nothing was filed, unheld, sent or opened in Patent Center for this. No filed PDF was moved, rewritten or chmodded. The earlier FILED-CHECK-.md and .csv are unchanged.

## How to read this

- **Local filed PDF only.** Every spec finding below comes from the local spec PDF named in the CSV (pdftotext of that file, page = PDF page). The parent checked that the sha256 and page counts match the 34 local spec PDFs. The USPTO-stored copies (IFW) were not opened, so a finding here is about the local filed PDF, not a confirmed reading of the USPTO copy.
- **Receipt list.** The parent checked that Patent Center Receipt History shows exactly these 34 application numbers. PN-8H, PN-9C and JX-PPA-040 are not on it.
- **Each filing stands on its own date.** Under 37 CFR 1.53(c), a provisional application cannot be amended after filing except to comply with the statute and regulations. A later provisional is a new application with its own filing date and does not change the earlier PDFs. Where an item first appears in a later filing, this file names that filing and its date only. It does not treat the later filing as changing the earlier one.
- **Max records.** "At its limit", "max improve", "full combine", "step 4" and "max to ceiling" are treated as one thing here. For each filing or group, the record on disk before filing is quoted with its file and date, and its kind is stated. Real-world measurement is not required for maxed. An ASSUMED paper input is still listed as a gap.
- **Numbers.** A number is listed as ASSUMED only where the local spec or its run record labels it assumed and the words search found no source for it in the words, the drawing notes or the packet approved. A string trace of every number-with-unit in each spec against the words and saved Project-tooling shares is in parent-pass/numtrace.tsv. A string match there does not prove the source, and a miss does not make a number assumed. None of those misses is called ASSUMED here.
- **Hand reads.** Every not_found_rows item and the worker-flagged items are in parent-pass/items-notes.tsv (filing, item, the words, message id and date, in this spec, not in this spec, in a later filed spec, how it was read). On disk there is no single list titled "28 worker-flagged items". This pass used the earlier pass's hand_items, its words-after-filing items (PPA-5 #354 and #370, PPA-15 #302 and #336, PPA-17 #347) and its rows moved to held PN-8H before filing (PN-8A #58 and #341, PN-8BC #322, #323, #365, #369 and #375, PN-8D #36, #318, #354 and #370). With PN-8BC #366, PN-9A #380/#381/wafer and PN-9B #378, that is about 28.
- **Labels.** Searched in every local spec: UNFILED DRAFT, optional design choice, optional PROPOSAL, ASSUMPTION FLAG, PROPOSED, NOT FILED, DRAFT, TODO/TBD, "not stated in filed text". They are listed with pages, as they appear in the local PDFs.
- **Upload-file uncertainty.** PPA-16 and PPA-18 folders also hold a COMBINED-upload-set.pdf. For PPA-20C, v1 and v2 are both on disk and no record says which was uploaded. This file names the spec PDF the CSV used and does not call any one of them the filed file.
- **Quotes.** Text in quotes after a message id is the, verbatim from WORDS-MASTER.txt or the saved share. Text marked "record's words" is from a run record, not already on record and not a finding of this check.

## PPA-5: the fact about power to Earth

The local PPA-5 spec (64/205,008, filed ) says no electric power is beamed: p.2 [0006] and claim 1 (p.5) "wherein no electric power is transmitted from the spacecraft to the ground"; p.4 [0018] "Only data crosses the atmosphere; no electric power is beamed from the compute block 100 to the ground"; the abstract (p.6) says the same. Energy reaches the ground only in return packs ([0007], [0019], claims 7-16). The words HelioMesh, Sunreach, Texas, hub, rectenna and receiver are not in it.

The words say HelioMesh and Sunreach beam power to Earth and a Texas hub catches it:  () "";  "";  "...Sunreach was the new name for HelioMesh ... ." Before the filing written #0085 () "." The Aug 18, 2026 Project-tooling share "HelioMesh: Texas Beam Constellation Utility" (saved on the box Nov 27) has in the turn "Start with one beam into Texas" and "One receiver in West Texas".

No filed spec has HelioMesh or Texas. PN-8E1 p.39 part 5923 (receiver strips at solar farms) and PN-8E2 p.25 part 6143 (beacon-locked beams) are generic parts with their own date (USPTO Dec 1). The HelioMesh rows were moved to held PN-8H, which was not filed. That is a different kind of thing from the leftover labels in the Nov 30 specs, and it is reported separately.

## PN-9A and PN-9B

PN-9A was filed as 64/210,233 () and PN-9B as 64/210,235 (), as recorded tonight. PN-9C (JX-PPA-039, held for counsel), PN-8H (JX-PPA-036, held), JX-PPA-040, PN-5A-5D, #385 and NP-1 to NP-6 were not filed.

## Records before filing, by group

**Group A: the 15 Nov 23 filings.** {C23}

**Group A extra for PPA-1 to PPA-6.** {C6.strip}

**Group B: the nine Nov 30 filings (4:27-).** {C30}

**Group C: the five PN-8 filings (Nov 30, 9:06-; USPTO date Dec 1).** {C8}

PPA-16, PPA-17, PPA-18, PN-9A and PN-9B each have their own record, given under the filing.

## Per filing

Each filing lists: (a) what noted that is in the local spec; (b) what noted that is not in it, and where it was filed, if anywhere; (c) the record before filing; (d) assumed inputs still not from the design after the words search; (e) labels with pages; (f) held-out items; (g) questions (see QUESTIONS-HINT-FREE-.md).

""")
L=[H]
for k in order:
    o=old[k]; f=F[k]
    L.append(f"### {k}: {o['app_no']}, filed {o['filed_PT']}\n")
    L.append(f"Local spec PDF: {o['spec_pdf']} ({o['spec_pages']} pages). Upload file: {UP.get(k,o['upload_file_status'])}\n")
    for t,key in [("a","a"),("b","b"),("c","c"),("d","d"),("e","e"),("f","f"),("g","g")]:
        v=f[key]
        if key=="c":
            v=v.replace(C23+C6,"Group A plus the PPA-1 to PPA-6 extra (above).").replace(C23,"Group A (above).").replace(C30,"Group B (above).").replace(C8,"Group C (above).")
        L.append(f"- **({t})** {v}")
    L.append("")
open('FILED-CHECK--PARENT.md','w').write('\n'.join(L))
cols=['filing','app_no','filed_PT','spec_pdf','spec_pages','spec_sha256','upload_file_status','a_his_words_in_local_spec','b_his_words_not_in_local_spec_and_where_filed','c_record_before_filing','d_assumed_inputs_after_words_search','e_labels_local_pages','f_held_out','g_questions']
with open('FILED-CHECK--PARENT.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(cols)
    for k in order:
        o=old[k]; f=F[k]
        w.writerow([k,o['app_no'],o['filed_PT'],o['spec_pdf'],o['spec_pages'],o['spec_sha256'],UP.get(k,o['upload_file_status']),f['a'],f['b'],f['c'],f['d'],f['e'],f['f'],f['g']])
print('written')
