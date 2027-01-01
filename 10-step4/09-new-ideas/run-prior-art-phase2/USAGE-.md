# USAGE — Phase 2 prior-art screen (/)

 (America/Los_Angeles / Pacific Time).

This is a tool-use and retrieval count for the free screen only. It is not a billing statement.

- WebSearch calls this Phase 2 job: 16
- Official USPTO image-PDF downloads: 83/83 succeeded (HTTP 200) from image-ppubs.uspto.gov; FAIL=0 in that batch
- OCR: 83/83 PDFs (Tesseract on title and claims pages; image-only scans had no usable pdftotext layer)
- Google Patents HTML successfully read this turn (before later bot-wall): US 11,988,467 B2; US 12,133,357 B2; US 11,864,357 B2 (status/expiry lines as seen on those pages)
- US 2026/0052645 A1 claims and application-status lines: official USPTO PDF plus Patents-Review.com (citing USPTO). USPTO Patent Center itself returned a script shell and did not independently confirm status
- Product pages actually retrieved: CALMAC IceBank official Model A page and official specs PDF (200); Cooler Master MasterLiquid Atmos II Pro official page (200). Amtrol product URLs: HTTP 403 (not cited as specs)
- Alternate claim hosts that failed or were blocked this turn (not treated as read): later Google Patents fetches, Espacenet, FreePatentsOnline, Justia, Lens, and WikiPatents (WikiPatents “published” was not used as application status)
- Foreign-only documents from search hits were not successfully downloaded as official readable PDFs this turn and are not cited as read
- Unique named documents in ALL-PATENTS-REVIEWED-.csv: 86 (83 USPTO PDFs + 3 Google Patents HTML grants)
- Families screened: 9 extras families (Set A) + 18 filed provisionals + unfiled drafts PN-3..PN-7 (folded) + PPA-19 / 20A / 20B
- Report: PRIOR-ART-RESULTS-.md and.pdf (7 pages); one risk-flag chart (PRIOR-ART-RISK-CHART-.png)
- No paid search. No claim text or secrets in public queries. Nothing filed, sent, paid, or unsealed
