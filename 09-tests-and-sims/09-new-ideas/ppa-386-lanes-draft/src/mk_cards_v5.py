
import re,subprocess,datetime
now=subprocess.run(['date','+%-I:%M %p'],capture_output=True,text=True).stdout.strip()
v5card=f"""## v5 revision (Dec 10, 2026, about {now} PT)
- **New specification:** JX-PPA-040-specification-v5-dec10.pdf, **25 pages, 80 claims**. v4 (22 pages, 75 claims) is kept beside it.
- **New drawings:** JX-PPA-040-drawings-v5-dec10.pdf, **18 sheets** (FIG. 1-16 unchanged, plus FIG. 17 and FIG. 18). The v4 drawings file, JX-PPA-040-drawings.pdf (16 sheets), is kept for the record.
- **the words:** "Yes add" the 6-arm shaper at 60 degrees (); "Yes add hybrids ... " (); and, , to place the locked steel-core / UHMW-PE-face hybrid as the pick in the 9 cells where it leads on physics, with the condition stated.
- **Added in 6.11:** a six-arm shaper at 60 degrees (FIG. 17; worst-direction coverage 0.8660 against 0.7071 for a plus and 0.9239 for a plus with an X, geometry only, with an assumed measure), and hybrid shaper material (FIG. 18): core and facing (locked, bolted or bonded), zoned shaper, body with inserts.
- **Added in 6.14:** "Tiers and the choice of material": Commercial, Military, Private in that order; the six standing run tiers; the run outcome; and the table of break-even weights for the hybrid. Hybrids are included for breadth. They did **not** lead any tier when their extra made parts were counted in full; the locked steel-core / UHMW-PE-face hybrid leads only in the 9 cells (worst-case tiers 1-6, mid-case tiers 1-3) when those extra parts cost little or nothing, break-even weights 0.0035 to 0.1928.
- **Also touched:** summary, brief description of drawings (FIG. 17, 18), 6.9 (making a hybrid; six arms), 6.12 step 2, numerals 9613-9617, abstract (two phrases). Both versions (today's equipment and spider units) and the staged build chain stay in 6.12 and 6.9.
- **New claims 76-80** (claims 1-75 unchanged, including 71): 76 core and facing; 77 facing thickness (locked about 2 mm, bolted 10 mm); 78 zoned steel / UHMW-PE; 79 UHMW-PE body with steel edge, tip, tooth or pin; 80 six arms at 60 degrees (from claim 23).
- **Approval:** the wording of claims 76-80 and of the tier paragraph is not yet approved by project. The word "military" now appears once in the specification (in the tier grades, no details); decide before filing whether to keep it.
- **Scans:** 0 em dashes, 0 en dashes; none of the sealed words; no address, phone or birth date; 7-word overlap audit against the sealed folders: 0 hits.

"""
c=open('FILING-CARD.md').read()
c=c.replace('revision v4 of Dec 10, 2026','revision v5 of Dec 10, 2026',1)
c=c.replace('## What changed on Dec 10, 2026', v5card+'## What changed on Dec 10, 2026 (v2, earlier)',1)
c=c.replace("- Specification PDF: **22 pages**: spec, 75 claims, abstract.\n- Drawings PDF: **16 sheets**.\n- Size-fee count: **38 sheets**.","- Specification PDF: **25 pages**: spec, 80 claims, abstract.\n- Drawings PDF: **18 sheets**.\n- Size-fee count: **43 sheets**.")
c=c.replace("New claims add no fee on a provisional, and 71 claims is under","New claims add no fee on a provisional, and 80 claims is under")
c=c.replace("File: `JX-PPA-040-specification-v4-dec10.pdf` (22 pages, 75 claims).","File: `JX-PPA-040-specification-v5-dec10.pdf` (25 pages, 80 claims).")
c=c.replace("File: `JX-PPA-040-drawings.pdf` (16 sheets).","File: `JX-PPA-040-drawings-v5-dec10.pdf` (18 sheets).")
c=c.replace("22 + 16 = 38","25 + 18 = 43")
c=c.replace("- JX-PPA-040-specification.pdf, JX-PPA-040-specification-v2-dec10.pdf and JX-PPA-040-specification-v3-dec10.pdf (older revisions).","- JX-PPA-040-specification.pdf, -v2-dec10.pdf, -v3-dec10.pdf and -v4-dec10.pdf (older revisions), and JX-PPA-040-drawings.pdf (16 sheets, v4 drawings).")
open('FILING-CARD.md','w').write(c)
import markdown
css=open('src/FILING-CARD-v4-dec10.html').read().split('<style>')[1].split('</style>')[0]
body=markdown.markdown(re.sub(r'([^\n-][^\n]*)\n(- )',r'\1\n\n\2',c),extensions=['tables','fenced_code'])
open('src/FILING-CARD-v5-dec10.html','w').write(f'<html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>')
r=open('README.md').read()
r=r.replace("","Thursday, December 10, 2026, about "+now+" PT",1)
v5r=f"""**v5 revision (latest).** The upload specification is now JX-PPA-040-specification-v5-dec10.pdf: 25 pages and 80 claims. The upload drawings are JX-PPA-040-drawings-v5-dec10.pdf: 18 sheets. Total 43 sheets; fee $65 micro (code 3005).
- Adds the six-arm shaper at 60 degrees (6.11, FIG. 17) and hybrid shaper material (6.11, FIG. 18), a tier paragraph with a break-even table (6.14), numerals 9613-9617, and claims 76-80. Claims 1-75 are unchanged.
- Hybrids are for breadth. They led no tier when their extra made parts were counted in full; see 6.14 and FILING-CARD.md.
- Built with src/mk_v5.py (from the v4 source), src/figs_v5.py, and headless Chrome.

"""
r=r.replace("**v3 revision (earlier today).**", v5r+"**v3 revision (earlier today).**",1)
r=r.replace("**v4 revision (latest).**","**v4 revision (earlier today).**",1)
r=r.replace("| JX-PPA-040-specification-v4-dec10.pdf (22 pages, 75 claims) | YES, \"Specification\" |","| JX-PPA-040-specification-v5-dec10.pdf (25 pages, 80 claims) | YES, \"Specification\" |")
r=r.replace("| JX-PPA-040-drawings.pdf (16 sheets) | YES, \"Drawings-only black and white line drawings\" |","| JX-PPA-040-drawings-v5-dec10.pdf (18 sheets) | YES, \"Drawings-only black and white line drawings\" |")
r=r.replace("| JX-PPA-040-specification-v3-dec10.pdf (22 pages, 71 claims),","| JX-PPA-040-specification-v4-dec10.pdf (22 pages, 75 claims), JX-PPA-040-drawings.pdf (16 sheets), JX-PPA-040-specification-v3-dec10.pdf (22 pages, 71 claims),")
r=r.replace("| JX-PPA-040-REVIEW-COMBINED-v4-dec10.pdf (claim review + v4 spec + drawings) |","| JX-PPA-040-REVIEW-COMBINED-v5-dec10.pdf (claim review + v5 spec + v5 drawings), and -v4-dec10.pdf |")
r=r.replace("**Backups.**\n","**Backups.**\n- Before v5: backups/pre-dec10-v5-20261210-170943/.\n",1)
r=r.replace("- Sources: src/PPA-386-spec-v4-dec10.md,","- Sources: src/PPA-386-spec-v5-dec10.md, src/PPA-386-spec-v4-dec10.md,",1)
open('README.md','w').write(r)
