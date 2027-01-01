#!/usr/bin/env python3
"""Build PPA-20C v2 specification and filing card. Keep v1 files. Nothing filed or paid."""
from __future__ import annotations
import html, json, re, shutil, sys
from pathlib import Path

ROOT = Path("/workspace/legal/09-new-ideas/run-file-packets-")
SCR = ROOT / "scratch"
OUT = ROOT / "packets" / "JX-PPA-020C-PPA-20C"
sys.path.insert(0, str(SCR))
import build_ppa20c_packet as v1  # noqa: E402

CAT = json.loads((SCR / "ppa20c-v2-figure-catalog.json").read_text)
MAP = {(str(it["fam"]), it["list_id"]): it for it in CAT}
FAM_ORDER = ["14", "15", "16", "17", "18"]
KIND_LABEL = {
    "order": "assembly sequence chart",
    "assembled": "assembled view of every sub-assembly",
    "exploded": "exploded or sub-assembly view",
    "interconnect": "interconnection map of the sub-assemblies",
}


def brief_section -> str:
    rows = [
        "## Brief description of the drawings",
        "",
        "The drawings of this application are black-and-white line drawings. "
        "FIG. 1 through FIG. 5 are the five proposed assembly-order charts, one for each of "
        "PPA-14, PPA-15, PPA-16, PPA-17 and PPA-18, in that order. Those charts keep the same "
        "step content as the earlier draft order charts. FIG. 6 through FIG. 57 are the proposed "
        "assembled views, sub-assembly views and interconnection maps, in the same family order. "
        "Every listed sub-assembly has a view. Remaining numerals on PPA-16 and PPA-17 (SA-X) "
        "are noted on the assembled view of that family and do not have a separate exploded view, "
        "because they are not in the 57-item drawing list. The figure numbers of this application "
        "are not the figure numbers of the earlier filings. A reference in a parts table to a "
        "figure is a reference to a figure of the earlier filing named in that section, unless "
        "this application is expressly named. Sub-assembly grouping and assembly order are proposed.",
        "",
        "| FIG. | Drawing | What it shows |",
        "|---|---|---|",
    ]
    for it in CAT:
        extra = ""
        if it["kind"] == "exploded":
            extra = f" of {it['sa_id']}, {it['sa_name']}"
        what = it["title"].rstrip(".")
        rows.append(
            f"| FIG. {it['fig']} | {it['list_id']} (PPA-{it['fam']}) | {what} |"
        )
    rows.append("")
    return "\n".join(rows)


def update_status_cell(fam: str, list_id: str, old: str) -> str:
    it = MAP[(fam, list_id)]
    fig = it["fig"]
    if list_id == "A-3":
        return (
            f"this application, FIG. {fig} "
            "(same step content as the earlier draft order chart, drawn as a black-and-white line drawing)"
        )
    if list_id == "A-1" or list_id == "A-4":
        return f"this application, FIG. {fig}"
    # A-2.x: keep the earlier-filing diagram note, replace the to-draw clause
    earlier = old
    earlier = re.sub(r";?\s*exploded view NEW, to draw\s*$", "", earlier)
    earlier = re.sub(r";?\s*NEW, to draw\s*$", "", earlier)
    earlier = earlier.strip.rstrip(";")
    if earlier.lower.startswith("existing fig"):
        return (
            f"{earlier}; exploded or sub-assembly view in this application, FIG. {fig}"
        )
    return f"this application, FIG. {fig}"


def patch_drawing_lists(md: str) -> str:
    # Split on family H2 headings, patch only Assembly drawing list tables
    parts = re.split(r"(?=^## 1[4-8]\. )", md, flags=re.M)
    out = []
    for part in parts:
        m = re.match(r"^## (1[4-8])\.", part)
        if not m:
            out.append(part)
            continue
        fam = m.group(1)
        # replace status in rows that start with | A-1 |, | A-2.n |, | A-3 |, | A-4 |

        def repl(row_m: re.Match) -> str:
            list_id = row_m.group(1)
            mid = row_m.group(2)
            old_status = row_m.group(3).strip
            new_status = update_status_cell(fam, list_id, old_status)
            return f"| {list_id} | {mid} | {new_status} |"

        part2 = re.sub(
            r"^\| (A-(?:1|2\.\d+|3|4)) \| ([^|]+) \| ([^|]+) \|\s*$",
            repl,
            part,
            flags=re.M,
        )
        out.append(part2)
    return "".join(out)


def write_spec_html_v2(md: str) -> Path:
    # reuse v1 converter; write a v2 html path so the v1 scratch html is left alone
    body = v1.md_to_html(md)
    front = f"""
<p class="kicker">PROVISIONAL APPLICATION FOR PATENT</p>
<p class="meta"><strong>Inventor:</strong> the project &nbsp;|&nbsp;
<strong>Residence:</strong> California &nbsp;|&nbsp;
<strong>Attorney docket number:</strong> {html.escape(v1.DOCKET)}</p>
<p class="meta">This application is related to United States provisional applications
64/205,094; 64/205,101; 64/205,358; 64/206,028; and 64/206,175, of the same inventor.
No benefit or priority is claimed under 35 U.S.C. 111(b)(7). This application takes
its own filing date. The build detail in this specification is set out in full here
and does not depend on those earlier applications for essential disclosure.</p>
<p class="meta"><strong>Notice.</strong> The assembly order, sub-assembly grouping and
tier labels in this specification are proposed. They are not stated in the five earlier
filings. Sealed, secret, nuclear and military items, including key material and the
owner-only stop, stay named only: no keys, codes, timings or parameters are given.</p>
"""
    abstract = f"<h2>Abstract</h2><p>{html.escape(v1.ABSTRACT)}</p>"
    # same CSS as v1
    raw_html = v1.write_spec_html.__code__.co_consts
    # copy CSS by calling a tiny local clone of write_spec_html with a different path
    # Easier: call write_spec_html then move
    tmp = v1.write_spec_html(md)
    # rewrite path
    html_doc = tmp.read_text(encoding="utf-8")
    path = SCR / "ppa20c-spec-v2.html"
    path.write_text(html_doc, encoding="utf-8")
    path.chmod(0o600)
    return path


def build_v2_card(spec_pages, drawing_sheets, total, size_applies, blocks, explain):
    size_line = (
        f"Yes. Add fee code 3085, ${v1.FEE_SIZE_MICRO} micro × {blocks} = "
        f"${blocks * 90:.2f} micro, in addition to the basic filing fee."
        if size_applies else
        f"No. {explain} Do not select fee 3085 unless the live count at filing is over 100."
    )
    size_yes = (
        f"YES — {blocks} block(s) at ${v1.FEE_SIZE_MICRO} micro each"
        if size_applies else "NO"
    )
    basic = f"${v1.FEE_PROV_MICRO} micro (fee code 3005, 37 CFR 1.16(d))"
    md = f"""# Patent Center filing card — {v1.DOCKET} (PPA-20C) — v2

Monday, November 30, 2026, America/Los_Angeles. **Draft packet only. Nothing has been filed, sent, or paid.** project decides whether to file. This application takes its **own filing date**. This is the **v2** packet. The v1 specification, drawings and filing card in this same folder are kept and should not be uploaded if the owner files this version.

## Totals to say in the chat box
- Drawings PDF: **{drawing_sheets} sheets**, **{drawing_sheets} figures** (FIG. 1 to FIG. {drawing_sheets})
- FIG. 1–5 are the five proposed assembly-order charts (same step content as the earlier charts, drawn as black-and-white line drawings). FIG. 6–57 are the proposed assembled views, sub-assembly views and interconnection maps.
- Specification PDF: **{spec_pages} pages**
- Together for the size-fee count (specification + drawings): **{total} sheets**
- Claims: none in this packet (claims are optional in a provisional; they were held on this draft)
- Size fee: **{size_yes}**
- Basic filing fee (if the owner certifies micro): **{basic}**

{explain}

## What to type in each box (Patent Center, new provisional)

| Box | Type this |
|---|---|
| Application type | Provisional application for patent (35 U.S.C. 111(b)) |
| Title of invention | {v1.TITLE} |
| Attorney docket number | {v1.DOCKET} |
| Inventor name | the project |
| Inventor residence | California |
| Applicant | the project (inventor-applicant) |
| Entity status | Micro — only if you certify on form PTO/SB/15A. Micro is not automatic. |
| Correspondence address | Use counsel's office when you are matched with counsel. Until then, use your PO box. Do not type your home address. |
| Benefit / priority | None. A provisional cannot claim the benefit of another provisional. This case takes its own filing date. |
| First fee | Fee code 3005, {basic}. Confirm the live amount on the USPTO fee schedule at the moment of filing. |
| Size fee | {size_line} |

## Document descriptions to pick for each upload
1. **PPA-20C-specification-v2.pdf** — choose **Specification** (this file is the specification and the abstract; there are no claims in this packet).
2. **PPA-20C-drawings-v2.pdf** — choose **Drawings-only black and white line drawings**.
3. **PTO/SB/15A** (micro-entity certification) — attach if you are certifying micro. You must sign it yourself.
4. If Patent Center asks for an Application Data Sheet, fill the web ADS with the same title, docket, inventor, residence and correspondence as above. Do not upload private notes.

Do not upload the v1 files (PPA-20C-specification.pdf, PPA-20C-drawings.pdf) if you are filing this v2 set.

## Fees (live, confirmed this morning)
Source: {v1.FEE_URL}
{v1.FEE_NOTE}

| Code | Rule | Description | Micro amount |
|---|---|---|---|
| 3005 | 37 CFR 1.16(d) | Provisional application filing fee | ${v1.FEE_PROV_MICRO} |
| 3085 | 37 CFR 1.16(s) | Provisional application size fee, for each additional 50 sheets that exceeds 100 sheets | ${v1.FEE_SIZE_MICRO} |

Confirm both amounts on that page at the moment of filing. Do not invent a fee figure. Confirmed live today: Effective January 19, 2025 (last revised November 1, 2026); 3005 micro $65.00; 3085 micro $90.00.

## Notes that must stay in view before anyone files this
- This packet takes its **own filing date**. It does not get the dates of PPA-14 to PPA-18.
- The **assembly order is PROPOSED**. It is not stated in the five earlier filings. Sub-assembly grouping and tier labels are also proposed / optional design choices.
- counsel's question is still open: file PPA-20C as a **separate** build-detail provisional, or **fold** this detail into the later nonprovisional drafting? This packet is ready if you decide to file it separately. Nothing is filed until you say so.
- The drawings PDF has all **57** listed views. FIG. 1–5 are the order charts. FIG. 6–57 are the assembled, sub-assembly and interconnection views. Look at the drawings before filing.
- PPA-15's already-filed case has 34 drawing sheets; those stay in that filed case and are not re-filed here. Parts-table figure numbers still refer to those earlier filings unless this application is named.
- Sealed matching-zone keys (PPA-14 SA-3, FIG. 9) and the owner-only stop (PPA-15 SA-7, FIG. 23) stay **named only**: no keys, codes, timings or parameters are shown.
- Remaining numerals (SA-X) on PPA-16 and PPA-17 are noted on the assembled views only; they have no separate exploded view.
- Counsel should still review incorporation-by-reference of unpublished provisionals; this specification is written to carry its own parts text.
- Counsel should still review export and secrecy-order risk before any foreign filing.
"""
    out_md = OUT / "PPA-20C-filing-card-v2.md"
    out_pdf = OUT / "PPA-20C-filing-card-v2.pdf"
    out_md.write_text(md, encoding="utf-8")
    out_md.chmod(0o600)

    # compact PDF, adapted from v1 with v2 notes and filenames
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_CENTER
    from reportlab.lib.colors import HexColor, black

    styles = getSampleStyleSheet
    styles.add(ParagraphStyle(name="H", fontName="Times-Bold", fontSize=11, leading=13, spaceAfter=4, alignment=TA_CENTER))
    styles.add(ParagraphStyle(name="H2", fontName="Times-Bold", fontSize=9, leading=11, spaceBefore=5, spaceAfter=2))
    styles.add(ParagraphStyle(name="B", fontName="Times-Roman", fontSize=8, leading=10, spaceAfter=2))
    styles.add(ParagraphStyle(name="Tiny", fontName="Times-Roman", fontSize=7.5, leading=9.5, spaceAfter=1))
    styles.add(ParagraphStyle(name="Warn", fontName="Times-Bold", fontSize=8, leading=10, spaceAfter=3))

    def P(text, st="B"):
        return Paragraph(html.escape(text).replace("\n", "<br/>"), styles[st])

    def cell(text, st="Tiny"):
        return Paragraph(html.escape(text), styles[st])

    story = [
        P("Patent Center filing card — JX-PPA-020C (PPA-20C) — v2", "H"),
        P("Monday, November 30, 2026, Pacific Time. Draft packet only. Nothing has been filed, sent, or paid. You decide whether to file. This application takes its own filing date. Use the v2 files, not the v1 files kept in the same folder.", "Warn"),
        P("Totals", "H2"),
        P(
            f"Drawings: {drawing_sheets} sheets, {drawing_sheets} figures (FIG. 1–{drawing_sheets}). "
            f"FIG. 1–5 are the five proposed assembly-order charts. FIG. 6–57 are the proposed assembled, "
            f"sub-assembly and interconnection views.  Specification: {spec_pages} pages.  "
            f"Size-fee count (spec + drawings): {total} sheets.  Claims: none in this packet.  "
            f"Size fee: {'YES, '+str(blocks)+' block(s) at $'+v1.FEE_SIZE_MICRO+' micro each' if size_applies else 'NO'}.  "
            f"Basic micro filing fee: ${v1.FEE_PROV_MICRO} (code 3005), confirm live.",
            "B",
        ),
        P(explain, "Tiny"),
        P("What to type in each box", "H2"),
    ]
    box_rows = [
        [cell("Box"), cell("Type this")],
        [cell("Application type"), cell("Provisional application for patent (35 U.S.C. 111(b))")],
        [cell("Title of invention"), cell(v1.TITLE)],
        [cell("Attorney docket number"), cell(v1.DOCKET)],
        [cell("Inventor name"), cell("the project")],
        [cell("Inventor residence"), cell("California")],
        [cell("Applicant"), cell("the project (inventor-applicant)")],
        [cell("Entity status"), cell("Micro — only if you certify on form PTO/SB/15A. Micro is not automatic.")],
        [cell("Correspondence address"), cell("Use counsel's office when you are matched with counsel. Until then, use your PO box. Do not type your home address.")],
        [cell("Benefit / priority"), cell("None. A provisional cannot claim the benefit of another provisional. This case takes its own filing date.")],
        [cell("First fee"), cell(f"Fee code 3005, ${v1.FEE_PROV_MICRO} micro (37 CFR 1.16(d)). Confirm the live amount at filing.")],
        [cell("Size fee"), cell(size_line)],
    ]
    t = Table(box_rows, colWidths=[1.4*inch, 5.7*inch])
    t.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, 0), "Times-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 7.5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.3, black),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#eeeeee")),
    ]))
    story += [
        t,
        P("Uploads and document descriptions", "H2"),
        P(
            "1) PPA-20C-specification-v2.pdf — Specification (specification and abstract; no claims in this packet).  "
            "2) PPA-20C-drawings-v2.pdf — Drawings-only black and white line drawings.  "
            "3) PTO/SB/15A micro-entity certification, if you certify micro; you must sign it.  "
            "4) Fill the web ADS with the same title, docket, inventor, residence and correspondence. "
            "Do not upload private notes. Do not upload the v1 files if you are filing this v2 set.",
            "B",
        ),
        P("Live fees (confirm at filing)", "H2"),
        P(
            f"Source: {v1.FEE_URL}  —  {v1.FEE_NOTE}.  "
            f"3005 provisional filing fee micro ${v1.FEE_PROV_MICRO}.  "
            f"3085 provisional size fee micro ${v1.FEE_SIZE_MICRO} for each additional 50 sheets over 100. "
            "Confirmed live today.",
            "Tiny",
        ),
        P("Notes that must stay in view", "H2"),
        P(
            "Own filing date (not the dates of PPA-14 to PPA-18). Assembly order, sub-assembly grouping and "
            "tier labels are PROPOSED and are not stated in the earlier filings. counsel's question is still open: "
            "file this as a separate provisional, or fold it into the later nonprovisional? All 57 listed views "
            "are in the drawings: FIG. 1–5 are the order charts; FIG. 6–57 are the assembled, sub-assembly and "
            "interconnection views. Look at the drawings before filing. PPA-15’s already-filed 34 drawing sheets "
            "are not re-filed here. Sealed keys (FIG. 9) and the owner-only stop (FIG. 23) stay named only. "
            "Counsel should still review export / secrecy-order risk and the earlier incorporation-by-reference question.",
            "Tiny",
        ),
    ]

    def footer(canv, doc):
        canv.saveState
        canv.setFont("Times-Roman", 7)
        canv.drawString(0.55*inch, 0.38*inch, "Draft filing card v2  ·  not filed  ·  not a legal opinion  ·  PPA-20C")
        canv.drawRightString(letter[0]-0.55*inch, 0.38*inch, f"Page {doc.page}")
        canv.restoreState

    doc = SimpleDocTemplate(
        str(out_pdf), pagesize=letter,
        leftMargin=0.5*inch, rightMargin=0.5*inch,
        topMargin=0.45*inch, bottomMargin=0.5*inch,
        title="Filing card JX-PPA-020C v2",
        author="the project work product (draft)",
    )
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    out_pdf.chmod(0o600)
    return out_md, out_pdf


def main:
    src = (SCR / "ppa20c-spec-cleaned.md").read_text(encoding="utf-8")
    if "to draw" not in src:
        raise SystemExit("expected 'to draw' markers in the v1 cleaned spec")
    combo = (
        "All five sections together also carry **Combinations**: each part, kind and step above "
        "may be combined with any part, kind or step of any other section, as in PPA-20.\n"
    )
    if combo not in src:
        raise SystemExit("combinations paragraph not found")
    md = src.replace(combo, combo + "\n" + brief_section, 1)
    md = patch_drawing_lists(md)
    leftover = [ln for ln in md.splitlines if re.search(r"to draw", ln, re.I)]
    if leftover:
        raise SystemExit("leftover to-draw rows:\n" + "\n".join(leftover))
    # sanity: every FIG. 1-57 mentioned in brief table
    for i in range(1, 58):
        if f"| FIG. {i} |" not in md:
            raise SystemExit(f"missing brief row FIG. {i}")
    # drawing-list should mention this application, FIG. for each catalog item
    # (brief table also has it; check family lists have 57 'this application, FIG.')
    n_this = len(re.findall(r"this application, FIG\. \d+", md))
    if n_this < 57:
        raise SystemExit(f"only {n_this} 'this application, FIG.' mentions")
    v2md = SCR / "ppa20c-spec-v2.md"
    v2md.write_text(md, encoding="utf-8")
    v2md.chmod(0o600)
    html_path = write_spec_html_v2(md)
    spec_pdf = OUT / "PPA-20C-specification-v2.pdf"
    # do not overwrite v1
    for keep in [
        OUT / "PPA-20C-specification.pdf",
        OUT / "PPA-20C-drawings.pdf",
        OUT / "PPA-20C-filing-card.pdf",
        OUT / "PPA-20C-filing-card.md",
        OUT / "README.md",
    ]:
        if not keep.exists:
            raise SystemExit(f"v1 missing: {keep}")
    v1.chrome_pdf(html_path, spec_pdf)
    drawings_pdf = OUT / "PPA-20C-drawings-v2.pdf"
    sp = v1.page_count(spec_pdf)
    ds = v1.page_count(drawings_pdf)
    if ds != 57:
        raise SystemExit(f"drawings pages {ds}, expected 57")
    total, applies, blocks, explain = v1.size_fee_sheets(sp, ds)
    build_v2_card(sp, ds, total, applies, blocks, explain)
    (OUT / "README-v2.md").write_text(
        f"# PPA-20C packet v2 ({v1.DOCKET})\n\n"
        f"Monday, November 30, 2026, America/Los_Angeles. Draft packet for the review. "
        f"**Nothing filed, sent, or paid.** The v1 files in this folder are kept and were not overwritten.\n\n"
        f"- Specification: PPA-20C-specification-v2.pdf ({sp} pages)\n"
        f"- Drawings: PPA-20C-drawings-v2.pdf ({ds} sheets, 57 figures). "
        f"FIG. 1–5 are the order charts; FIG. 6–57 are assembled, sub-assembly and interconnection views.\n"
        f"- Filing card: PPA-20C-filing-card-v2.pdf and .md\n"
        f"- Size-fee count: {total} sheets. {explain}\n"
        f"- Source draft: . Assembly order is PROPOSED. Own filing date. "
        f"counsel's separate-vs-fold question is still open.\n",
        encoding="utf-8",
    )
    (OUT / "README-v2.md").chmod(0o600)
    print(f"SPEC_PAGES={sp}")
    print(f"DRAWING_SHEETS={ds}")
    print(f"FIGURES=57")
    print(f"TOTAL_SHEETS={total}")
    print(f"SIZE_FEE_APPLIES={applies}")
    print(f"SIZE_FEE_BLOCKS={blocks}")
    print(f"EXPLAIN={explain}")
    print(f"OUT={OUT}")


if __name__ == "__main__":
    main
