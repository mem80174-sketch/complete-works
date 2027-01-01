
import os
os.umask(0o077)
from pathlib import Path
p=Path('00-MYSTERIUM-HELIOMESH-001-FILING-CHECKLIST-AND-SUMMARY.md')
t=p.read_text(encoding='utf-8')
def rep(a,b,n=1):
    global t
    c=t.count(a); assert c==n,(c,a)
    t=t.replace(a,b)
rep('Tier P (prime / top-end best)','Tier P (private / top-end best)')
rep('PRIME / TOP-END BEST.','PRIVATE / TOP-END BEST.')
rep('263b4a41c076ff4c3fad532d566fb00c39d8b4a6703bf3d0f704fcc09bb3da01','cc077d08beed957c4e64ff9d3357516c24ff3d7c5f73d5799ac1e0deae747505')
rep('bd5523b1dfaedef9863c717464101d206f181069c3e78f81c75f88dc63c4e2de','ee7fec1407297dce5801bce2022864cdf10000a5952c651d2d9a697dcef8d70a')
rep('f9fc0c7be129f8dcea70f146a4b798325a6d295215da62c9b473386e7f37597c','3ac84a87065548c3a2d76a0b9b8b896ae8c1761dc5dd05e6464be50ff869c848')
note = """
## 0A. TIER P WORDING CORRECTION (project, DEC 20, 2026, : "P is private.")

- **Backup before changes:** BACKUPDIR (specification markdown and PDF, drawings PDF, and this checklist and summary; folder mode 700, files mode 600).
- **Change:** Tier P wording changed from "prime / top-end best" to "private / top-end best" in the specification (5 places: paragraphs [0030], [0061] twice, [XII-C], and Bill of Parts row 2106) and in this summary. FIG. 21 Tier P label changed from PRIME / TOP-END BEST to PRIVATE / TOP-END BEST, re-centered in the Tier P box.
- **Unchanged:** "HelioMesh Prime" (the store-and-forward chain-link architecture name, including the FIG. 21 architecture box "HELIOMESH PRIME STORE-AND-FORWARD CHAIN 2110") and the quoted words "the prime chain link one" were left as they were. Tiers C (commercial), M (middle / military), and P (private / top-end best) stay on equal footing; no lead tier is locked in.
- **Rebuild:** specification PDF rebuilt from the markdown with the same ReportLab layout as before (0.85 inch margins, Helvetica); text differs from the prior PDF only in the 5 Tier P wording places. Drawings PDF changed only in the FIG. 21 Tier P label stream.
- **Verified after rebuild:** specification 25 pages, drawings 22 sheets (1/22 through 22/22), combined 47 sheets, under 100. Bi-directional reference-numeral match 161 / 161 (0 mismatches). pdftotext reported 0 errors on both PDFs. Em dashes / en dashes: 0. Forbidden words and draft labels: 0. FIG. 21 rendered with pdftoppm (150 and 300 dpi): "PRIVATE / TOP-END BEST" renders cleanly and centered inside the Tier P (2106) box, black-and-white only, no leftover "PRIME" text under the Tier P label.
- **Status:** Review draft only. Nothing uploaded, submitted, signed, paid, or sent.
"""
note = note.replace('BACKUPDIR', chr(96)+'backup-before-tierp-private-20261220-170945/'+chr(96))
anchor = '\n## 1. EXACT PATENT CENTER UPLOAD SET'
assert t.count(anchor)==1
t=t.replace(anchor, note+anchor)
p.write_text(t,encoding='utf-8')
print('ok')
