# Private check of specification texts used for the attorney filing list

Created 2026-12-31T16:57:38-08:00. This checks the 61 text files in which the December 31 filing list for the January 13, 2027 attorney call used (09-tests-and-sims/day-one-rebuild-audit/FILING-LIST-2026-12-31.md). Earlier this afternoon checked drawing files.

## Results

- All 61 saved text files are exactly identical to a fresh extraction from the corresponding specification PDF listed in 02-filed/FILINGS.csv, using the same method (pdftotext -layout, replacing form feeds with newlines).
- The SHA-512 digest of each of the 61 PDFs agrees between Python and sha512sum.
- 21 of the 61 specification PDFs matched a SHA-512 digest on a saved USPTO acknowledgement receipt for the same application in this check. These were all among the 24 previously recorded as matching on December 28. No additional filing gained a receipt match.
- A blank receipt match in VERIFICATION.csv is not evidence that a file differs from the filed document. Receipt-name filtering, payment-only receipts, scanned receipts, and extraction limits all affect this check. Filings 35, 37 and 53 were previously recorded as matching USPTO digests and were not confirmed by this pass.
- This does not assess whether every described feature was included in a filing. No original filing, earlier audit or delivered report was changed.
