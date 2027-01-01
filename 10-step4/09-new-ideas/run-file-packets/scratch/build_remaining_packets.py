#!/usr/bin/env python3
"""Build remaining new-provisional packets. Nothing is filed or paid."""
from __future__ import annotations
import html, re, shutil, subprocess, csv
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import HexColor, black

ROOT = Path("/workspace/legal/09-new-ideas/run-file-packets-")
OUTR = ROOT / "packets"
SCR = ROOT / "scratch"
FEE_URL = "https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule"
FEE_NOTE = "USPTO fee schedule, Effective January 19, 2025 (Last revised November 1, 2026)"
FEE_PROV = "65.00"
FEE_SIZE = "90.00"
DRAW_ROOT = Path("/workspace/legal/09-new-ideas/run-drawings-phase3-/families")

# Existing 20C row will be merged later
RESULTS = []


def inline_html(s: str) -> str:
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", s)
    return s


def table_html(rows: list[str]) -> str:
    body, header_done = [], False
    for r in rows:
        cells = [c.strip for c in r.strip.strip("|").split("|")]
        if all(re.match(r"^:?-+:?$", c.replace(" ", "")) for c in cells):
            continue
        tag = "th" if not header_done else "td"
        header_done = True
        body.append("<tr>" + "".join(f"<{tag}>{inline_html(c)}</{tag}>" for c in cells) + "</tr>")
    return "<table>" + "".join(body) + "</table>"


def md_to_html(md: str) -> str:
    lines = md.splitlines
    parts, i = [], 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i]); i += 1
            parts.append(table_html(rows)); continue
        if l.startswith("### "):
            parts.append(f"<h3>{inline_html(l[4:])}</h3>")
        elif l.startswith("## "):
            parts.append(f"<h2>{inline_html(l[3:])}</h2>")
        elif l.startswith("# "):
            parts.append(f"<h1>{inline_html(l[2:])}</h1>")
        elif l.startswith("---"):
            parts.append("<hr/>")
        elif l.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline_html(lines[i][2:])}</li>"); i += 1
            parts.append("<ul>" + "".join(items) + "</ul>"); continue
        elif l.strip == "":
            parts.append("")
        else:
            parts.append(f"<p>{inline_html(l)}</p>")
        i += 1
    return "\n".join(parts)


BANNER_RE = re.compile(
    r"(?i)(\*\*PRIVATE\.\s*DRAFT\b.*?$)|(\*\*DRAFT FOR the REVIEW\b.*?$)|"
    r"(Docket JX-PPA-[0-9A-Z]+ \(proposed\)\..*?$)|"
    r"(Status:\s*DRAFT\b.*?$)|"
    r"(content ready; drawings.*?$)|"
    r"(Nothing is filed, sent, paid, or contacted\..*?$)|"
    r"(Nothing was filed, sent or paid\..*?$)|"
    r"(PPA-21 stays HELD\.)"
)


def clean_working_banners(md: str) -> str:
    out = []
    for l in md.splitlines:
        if l.startswith("**PRIVATE. DRAFT") or l.startswith("**DRAFT FOR the REVIEW"):
            continue
        if "Nothing is filed, sent" in l and "PRIVATE" in l:
            continue
        if "was **not edited**" in l or "was **not overwritten**" in l:
            # keep optional design choice sentences if present in same para — drop whole working para
            continue
        if l.startswith("Built because noted") or l.startswith("Built under the same "):
            continue
        if "drawing production HELD until" in l:
            l = re.sub(r" \(drawing production HELD until \"get all ready to file\"\)", "", l)
        out.append(l)
    text = "\n".join(out)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip + "\n"


def write_spec_html(title: str, docket: str, front_extra: str, body_md: str, abstract: str | None, html_path: Path) -> None:
    body = md_to_html(body_md)
    # If body already starts with the title as h1, keep it; else prepend
    front = f"""
<p class="kicker">PROVISIONAL APPLICATION FOR PATENT</p>
<p class="meta"><strong>Inventor:</strong> the project &nbsp;|&nbsp;
<strong>Residence:</strong> California &nbsp;|&nbsp;
<strong>Attorney docket number:</strong> {html.escape(docket)}</p>
{front_extra}
"""
    abs_html = f"<h2>Abstract</h2><p>{html.escape(abstract)}</p>" if abstract else ""
    # avoid double abstract if body already has one
    if abstract and re.search(r"<h2>Abstract</h2>", body, re.I):
        abs_html = ""
    css = """
@page { size: letter; margin: 0.7in 0.7in 0.8in 0.7in;
  @bottom-center { content: "%s  ·  Page " counter(page); font-family: "Times New Roman", Times, serif; font-size: 9pt; } }
html, body { font-family: "Times New Roman", Times, serif; font-size: 10.5pt; line-height: 1.28; color: #000; }
h1 { font-size: 13pt; line-height: 1.25; margin: 0 0 10pt 0; }
h2 { font-size: 12pt; margin: 14pt 0 6pt 0; page-break-after: avoid; }
h3 { font-size: 11pt; margin: 10pt 0 4pt 0; page-break-after: avoid; }
p { margin: 0 0 6pt 0; text-align: justify; }
p.kicker { text-align: center; font-weight: bold; letter-spacing: 0.04em; margin: 0 0 8pt 0; }
p.meta { text-align: left; font-size: 10pt; margin: 0 0 7pt 0; }
ul { margin: 0 0 8pt 1.1em; padding: 0; }
li { margin: 0 0 3pt 0; }
table { border-collapse: collapse; width: 100%%; margin: 0 0 10pt 0; font-size: 8pt; line-height: 1.2; }
tr { page-break-inside: avoid; }
th, td { border: 0.4pt solid #000; padding: 2pt 3pt; vertical-align: top; text-align: left; }
th { font-weight: bold; background: #f3f3f3; }
hr { border: none; border-top: 0.6pt solid #000; margin: 10pt 0; }
""" % html.escape(docket)
    html_path.write_text(
        f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/>
<title>{html.escape(title)}</title><style>{css}</style></head>
<body>{front}{body}{abs_html}</body></html>""",
        encoding="utf-8",
    )
    html_path.chmod(0o600)


def chrome_pdf(html_path: Path, pdf_path: Path) -> None:
    tmp = SCR / (pdf_path.stem + "-chrome.pdf")
    cmd = [
        "google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox",
        "--no-pdf-header-footer", f"--print-to-pdf={tmp}", "--print-to-pdf-no-header",
        f"file://{html_path}",
    ]
    subprocess.run(cmd, check=True, capture_output=True, text=True, timeout=240)
    shutil.move(str(tmp), str(pdf_path))
    pdf_path.chmod(0o600)


def merge_drawings(sources: list[Path], dest: Path) -> tuple[int, int]:
    """Skip leading review-cover pages. Return (sheets, approx figures)."""
    w = PdfWriter
    skipped = 0
    for src in sources:
        r = PdfReader(str(src))
        for i, page in enumerate(r.pages):
            txt = (page.extract_text or "").strip
            if i == 0 and "DRAFT — FOR the REVIEW" in txt and "NEW SHEETS" in txt:
                skipped += 1
                continue
            w.add_page(page)
    n = len(w.pages)
    if n == 0:
        raise SystemExit(f"no drawing pages after skipping covers: {sources}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("wb") as f:
        w.write(f)
    dest.chmod(0o600)
    return n, n  # figure count ≈ sheet count for these draft sets


def size_fee(spec_pages: int, drawing_sheets: int):
    total = spec_pages + drawing_sheets
    if total <= 100:
        return total, False, 0, f"{total} sheets (specification {spec_pages} + drawings {drawing_sheets}), not more than 100, so no size fee."
    extra = total - 100
    blocks = (extra + 49) // 50
    return total, True, blocks, (
        f"{total} sheets (specification {spec_pages} + drawings {drawing_sheets}), "
        f"which is more than 100, so a provisional size fee applies for {blocks} additional 50-sheet block(s)."
    )


def write_card(out: Path, docket: str, family: str, title: str, spec_name: str, draw_name: str | None,
               spec_pages: int, drawing_sheets: int, figures: int, notes: list[str], flags: list[str]) -> tuple[int, bool, int, str]:
    total, applies, blocks, explain = size_fee(spec_pages, drawing_sheets)
    size_line = (
        f"Yes. Add fee code 3085, ${FEE_SIZE} micro × {blocks} = ${blocks*90:.2f} micro, in addition to the basic filing fee."
        if applies else
        f"No. {explain} Do not select fee 3085 unless the live count at filing is over 100."
    )
    flag_txt = ""
    if flags:
        flag_txt = "\n".join(f"**{f}**" for f in flags) + "\n\n"
    notes_md = "\n".join(f"- {n}" for n in notes) if notes else "- None beyond the standing rules."
    uploads = [f"1. **{spec_name}** — choose **Specification** (specification, and claims and abstract if they are in this file)."]
    n = 2
    if draw_name and drawing_sheets:
        uploads.append(f"{n}. **{draw_name}** — choose **Drawings-only black and white line drawings**.")
        n += 1
    else:
        uploads.append(f"{n}. No drawings PDF in this packet. If Patent Center asks for drawings, leave that upload empty unless counsel says otherwise.")
        n += 1
    uploads.append(f"{n}. **PTO/SB/15A** (micro-entity certification) — attach if you certify micro. You must sign it yourself.")
    n += 1
    uploads.append(f"{n}. Fill the web ADS with the same title, docket, inventor, residence and correspondence. Do not upload private notes.")

    md = f"""# Patent Center filing card — {docket} ({family})

Monday, November 30, 2026, America/Los_Angeles. **Draft packet only. Nothing has been filed, sent, or paid.** You decide whether to file.

{flag_txt}## Totals to say in the chat box
- Drawings PDF: **{drawing_sheets} sheets**, **{figures} figures**
- Specification PDF: **{spec_pages} pages**
- Together for the size-fee count (specification + drawings): **{total} sheets**
- Size fee: **{"YES — " + str(blocks) + " block(s) at $" + FEE_SIZE + " micro each" if applies else "NO"}**
- Basic filing fee (if you certify micro): **${FEE_PROV} micro (fee code 3005, 37 CFR 1.16(d))**

{explain}

## What to type in each box (Patent Center, new provisional)

| Box | Type this |
|---|---|
| Application type | Provisional application for patent (35 U.S.C. 111(b)) |
| Title of invention | {title} |
| Attorney docket number | {docket} |
| Inventor name | the project |
| Inventor residence | California |
| Applicant | the project (inventor-applicant) |
| Entity status | Micro — only if you certify on form PTO/SB/15A. Micro is not automatic. |
| Correspondence address | Use counsel's office when you are matched with counsel. Until then, use your PO box. Do not type your home address. |
| Benefit / priority | None. A provisional cannot claim the benefit of another provisional. This case takes its own filing date. |
| First fee | Fee code 3005, ${FEE_PROV} micro (37 CFR 1.16(d)). Confirm the live amount on the USPTO fee schedule at the moment of filing. |
| Size fee | {size_line} |

## Document descriptions to pick for each upload
{chr(10).join(uploads)}

## Fees (live, confirmed this morning)
Source: {FEE_URL}
{FEE_NOTE}

| Code | Rule | Description | Micro amount |
|---|---|---|---|
| 3005 | 37 CFR 1.16(d) | Provisional application filing fee | ${FEE_PROV} |
| 3085 | 37 CFR 1.16(s) | Provisional application size fee, for each additional 50 sheets that exceeds 100 sheets | ${FEE_SIZE} |

Confirm both amounts on that page at the moment of filing. Do not invent a fee figure.

## Notes that must stay in view before anyone files this
{notes_md}
"""
    (out / f"{family}-filing-card.md").write_text(md, encoding="utf-8")
    (out / f"{family}-filing-card.md").chmod(0o600)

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
        P(f"Patent Center filing card — {docket} ({family})", "H"),
        P("Monday, November 30, 2026, Pacific Time. Draft packet only. Nothing has been filed, sent, or paid. You decide whether to file.", "Warn"),
    ]
    if flags:
        story.append(P("  |  ".join(flags), "Warn"))
    story += [
        P("Totals", "H2"),
        P(f"Drawings: {drawing_sheets} sheets, {figures} figures.  Specification: {spec_pages} pages.  Size-fee count: {total} sheets.  Size fee: {'YES, '+str(blocks)+' block(s)' if applies else 'NO'}.  Basic micro filing fee: ${FEE_PROV} (code 3005), confirm live.", "B"),
        P(explain, "Tiny"),
        P("What to type in each box", "H2"),
    ]
    box_rows = [
        [cell("Box"), cell("Type this")],
        [cell("Application type"), cell("Provisional application for patent (35 U.S.C. 111(b))")],
        [cell("Title of invention"), cell(title)],
        [cell("Attorney docket number"), cell(docket)],
        [cell("Inventor name"), cell("the project")],
        [cell("Inventor residence"), cell("California")],
        [cell("Applicant"), cell("the project (inventor-applicant)")],
        [cell("Entity status"), cell("Micro — only if you certify on form PTO/SB/15A. Micro is not automatic.")],
        [cell("Correspondence address"), cell("Use counsel's office when you are matched with counsel. Until then, use your PO box. Do not type your home address.")],
        [cell("Benefit / priority"), cell("None. A provisional cannot claim the benefit of another provisional. This case takes its own filing date.")],
        [cell("First fee"), cell(f"Fee code 3005, ${FEE_PROV} micro (37 CFR 1.16(d)). Confirm the live amount at filing.")],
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
    story += [t, P("Uploads and document descriptions", "H2"),
              P(" ".join(u.replace("**", "") for u in uploads), "B"),
              P("Live fees (confirm at filing)", "H2"),
              P(f"Source: {FEE_URL}  —  {FEE_NOTE}.  3005 provisional filing fee micro ${FEE_PROV}.  3085 provisional size fee micro ${FEE_SIZE} for each additional 50 sheets over 100.", "Tiny"),
              P("Notes that must stay in view", "H2"),
              P(" ".join(notes), "Tiny")]
    def footer(canv, doc):
        canv.saveState
        canv.setFont("Times-Roman", 7)
        canv.drawString(0.55*inch, 0.38*inch, f"Draft filing card  ·  not filed  ·  not a legal opinion  ·  {docket}")
        canv.drawRightString(letter[0]-0.55*inch, 0.38*inch, f"Page {doc.page}")
        canv.restoreState
    pdf = out / f"{family}-filing-card.pdf"
    doc = SimpleDocTemplate(str(pdf), pagesize=letter,
                            leftMargin=0.5*inch, rightMargin=0.5*inch,
                            topMargin=0.45*inch, bottomMargin=0.5*inch,
                            title=f"Filing card {docket}",
                            author="the project work product (draft)")
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    pdf.chmod(0o600)
    return total, applies, blocks, explain


def pages(p: Path) -> int:
    return len(PdfReader(str(p)).pages)


def default_front(extra: str = "") -> str:
    base = ("<p class='meta'>No benefit or priority is claimed under 35 U.S.C. 111(b)(7). "
            "This application takes its own filing date.</p>")
    return base + (f"<p class='meta'>{extra}</p>" if extra else "")


def build_from_md(family: str, docket: str, title: str, md_text: str, drawing_pdfs: list[Path],
                  notes: list[str], flags: list[str], front_extra: str = "", abstract: str | None = None) -> dict:
    out = OUTR / f"{docket}-{family}"
    out.mkdir(parents=True, exist_ok=True)
    out.chmod(0o700)
    md = clean_working_banners(md_text)
    # ensure title heading
    if not md.lstrip.startswith("# "):
        md = "# " + title + "\n\n" + md
    html_path = SCR / f"{family}-spec.html"
    write_spec_html(title, docket, default_front(front_extra), md, abstract, html_path)
    spec = out / f"{family}-specification.pdf"
    chrome_pdf(html_path, spec)
    sp = pages(spec)
    ds = fg = 0
    draw_name = None
    if drawing_pdfs:
        draw = out / f"{family}-drawings.pdf"
        ds, fg = merge_drawings(drawing_pdfs, draw)
        draw_name = f"{family}-drawings.pdf"
        notes = notes + [
            "Some drawing sheets may still show a draft review line at the top. A draftsperson should clean format for the later nonprovisional. Provisionals may use informal drawings."
        ]
    total, applies, blocks, explain = write_card(
        out, docket, family, title, f"{family}-specification.pdf", draw_name,
        sp, ds, fg, notes, flags)
    (out / "README.md").write_text(
        f"# {family} packet ({docket})\n\nMonday, November 30, 2026, America/Los_Angeles. "
        f"Draft packet for the review. **Nothing filed, sent, or paid.**\n\n"
        f"- Specification: {family}-specification.pdf ({sp} pages)\n"
        f"- Drawings: {draw_name or 'none'} ({ds} sheets)\n"
        f"- Size-fee count: {total} sheets. {explain}\n",
        encoding="utf-8")
    (out / "README.md").chmod(0o600)
    rec = dict(family=family, docket=docket, title=title, spec_pages=sp,
               drawing_sheets=ds, figures=fg, total_sheets=total,
               size_fee="YES" if applies else "NO", size_blocks=blocks,
               path=str(out), flags="; ".join(flags))
    RESULTS.append(rec)
    print(f"BUILT {docket} {family} spec={sp} draw={ds} total={total} size={rec['size_fee']}")
    return rec


# ---------- family-specific source prep ----------

def strip_pn7_sewage(raw: str) -> str:
    """Omit the held sewage combination from the filing specification."""
    lines = raw.splitlines
    out = []
    skip_table_row_keys = (
        "sewage-rated", "sewage pit", "sewage ride-through",
        "solar trickle input", "solids haul", "pit docking",
        "DI-7-1", "DI-7-2",
    )
    # skip certain whole sections' sewage-only bullets; keep vault/ice
    for i, l in enumerate(lines):
        low = l.lower
        # drop hold banners meant for the working file
        if l.startswith("> **PHASE 4 UPDATE") or l.startswith("> **HELD —") or l.startswith("> **"):
            continue
        if l.startswith("**PRIVATE. DRAFT"):
            continue
        # drop sewage-only table rows
        if l.startswith("|") and any(k in low for k in skip_table_row_keys):
            continue
        if l.startswith("- **Pit**:") or l.startswith("- **Sewage-rated pump**"):
            continue
        if "SA-1 Pit and pump" in l or "SA-2 Ride-through" in l or "SA-3 Spider dock set" in l:
            continue
        # keep a short hold pointer once, not the sewage description
        out.append(l)
    text = "\n".join(out)
    # remove leftover working 'do not file sewage' paragraphs that repeat the combo as description
    # add a single front pointer
    pointer = (
        "The sewage-rated ride-through with a solar trickle and a solids-removing spider dock "
        "is not part of this application. It is a held, unclaimed option only and is not filed as the claimed invention.\n\n"
    )
    # cut illustrative sewage hours row already handled if table key matched
    text = re.sub(r"\n{3,}", "\n\n", text)
    return pointer + text


def first_h1_or(title_fallback: str, md: str) -> str:
    for l in md.splitlines:
        if l.startswith("# "):
            t = l[2:].strip
            # strip leading "PN-x — " informal but keep descriptive title
            return t
    return title_fallback


def load(p: str) -> str:
    return Path(p).read_text(encoding="utf-8")


def main:
    OUTR.mkdir(parents=True, exist_ok=True)
    OUTR.chmod(0o700)

    export = "EXPORT-CONTROL CHECK BEFORE FILING (counsel)"
    civlic = "civilian-only license terms to raise with counsel"
    mil_notes = [
        "This packet is written at a general, civil level. It is the civilian twin of systems in this group, including not-super-advanced military-tier uses that other nations already have at a general level.",
        "More advanced or dangerous military items, nuclear specifics, sealed keys, and the five sealed Syldrun options are not in this packet and stay sealed trade secrets.",
        "US provisional only for now. Counsel should review export-control and secrecy-order risk before filing and before any foreign filing.",
        "Raise civilian-only license terms with counsel before any military or government offer.",
    ]

    # PPA-19: copy existing PDFs, new card only
    src19 = Path("/workspace/legal/ppa-19-packet-2026-11-27")
    docket, family = "JX-PPA-019", "PPA-19"
    out = OUTR / f"{docket}-{family}"
    out.mkdir(parents=True, exist_ok=True); out.chmod(0o700)
    shutil.copy2(src19 / "PPA-19-specification-and-claims.pdf", out / "PPA-19-specification.pdf")
    shutil.copy2(src19 / "PPA-19-drawings.pdf", out / "PPA-19-drawings.pdf")
    (out / "PPA-19-specification.pdf").chmod(0o600)
    (out / "PPA-19-drawings.pdf").chmod(0o600)
    title19 = ("MODULAR SELF-BUILDING FACTORY SYSTEM WITH ROAD-LEGAL SPLIT SECTIONS, "
               "ADDITIVE CONSTRUCTION OF FACILITY STRUCTURES, MULTI-SIZE WORK UNITS, "
               "AERIAL CARRIER, AND COASTAL PROTECTION ARRANGEMENTS")
    sp, ds = pages(out / "PPA-19-specification.pdf"), pages(out / "PPA-19-drawings.pdf")
    notes19 = [
        "This copy is taken from the existing unfiled PPA-19 packet. The checksummed original packet was not edited.",
        "File this before any public showing or pitch of this subject matter.",
        "counsel-gated items that were deferred stay out of any later add-on; do not add sealed or gated content at filing.",
        "Counsel should still review inventorship, new matter, and consolidating families.",
        "A spider garbage-loop and other v2–v4 additions are already in this specification. Confirm with counsel before filing.",
    ]
    total, applies, blocks, explain = write_card(
        out, docket, family, title19, "PPA-19-specification.pdf", "PPA-19-drawings.pdf",
        sp, ds, ds, notes19, [])
    (out / "README.md").write_text(
        f"# PPA-19 packet ({docket})\n\nCopied from the existing unfiled packet (original not edited). "
        f"Spec+claims {sp} pages, drawings {ds} sheets, size-fee count {total}. Nothing filed or paid.\n",
        encoding="utf-8"); (out / "README.md").chmod(0o600)
    RESULTS.append(dict(family=family, docket=docket, title=title19, spec_pages=sp,
                        drawing_sheets=ds, figures=ds, total_sheets=total,
                        size_fee="YES" if applies else "NO", size_blocks=blocks,
                        path=str(out), flags=""))
    print(f"BUILT {docket} {family} spec={sp} draw={ds} total={total}")

    # 20A
    md20a = load("/workspace/legal/09-new-ideas/run-pn2-fix-/drafts/PPA-20A-SPEC-BODY-.md")
    claims20a = load("/workspace/legal/ppa-20-build-detail-draft/src/claims.md")
    md20a = md20a + "\n\n" + claims20a
    title20a = ("BUILD DETAIL, PARTS LISTS AND ASSEMBLY ORDER FOR SERVICE AND CARE VEHICLES, "
                "FLOATING MODULES AND HULLS, POWER AND COMPUTE CAMPUSES, ORBITAL COMPUTE BLOCKS "
                "AND MULTI-FAB PARKS, AND OPTICAL MEMORY COMPUTING PACKAGES")
    build_from_md(
        "PPA-20A", "JX-PPA-020A", title20a, md20a, [],
        notes=[
            "Dated  specification body, plus the optional claims from the earlier unfiled 20A draft. The checksummed 20A packet was not edited.",
            "Assembly order, sub-assembly grouping and some names are proposed / optional design choices, labelled in the text.",
            "No drawings PDF: this is a build-detail text package that refers to numerals of earlier filings. Counsel should still review the incorporation-by-reference question for unpublished provisionals; the parts text is set out in this specification.",
            "This application takes its own filing date. counsel's question about filing 20A / 20B / 20C as one combined provisional or as three is still open.",
        ],
        flags=[],
        front_extra="The build detail in this specification is set out in full here. Related earlier provisionals of the same inventor are identified by application number. No benefit is claimed.",
    )

    # 20B
    md20b = load("/workspace/legal/09-new-ideas/run-pn2-fix-/drafts/PPA-20B-SPEC-BODY-.md")
    claims20b = load("/workspace/legal/ppa-20b-build-detail-draft/src/claims.md")
    md20b = md20b + "\n\n" + claims20b
    title20b = ("BUILD DETAIL, PARTS LISTS AND ASSEMBLY ORDER FOR INTAKE AND RELEASE, PATH FAMILIES, "
                "EDGE STORES AND RECYCLE, FUNCTION-PLACED REGIONS AND FUNCTIONAL RACK FRAMES, "
                "CONTROL LAYERS, AND CONTAINER AND RACK ENCLOSURES")
    build_from_md(
        "PPA-20B", "JX-PPA-020B", title20b, md20b, [],
        notes=[
            "Dated  specification body, plus the optional claims from the earlier unfiled 20B draft. The checksummed 20B packet was not edited.",
            "Assembly order, sub-assembly grouping and some names are proposed / optional design choices, labelled in the text.",
            "No drawings PDF in this packet. Counsel should still review the incorporation-by-reference question; the parts text is set out in this specification.",
            "This application takes its own filing date. counsel's question about combining 20A / 20B / 20C is still open.",
        ],
        flags=[],
        front_extra="The build detail in this specification is set out in full here. Related earlier provisionals of the same inventor are identified by application number. No benefit is claimed.",
    )

    # PN-4 / PPA-21
    md4 = load("/workspace/legal/09-new-ideas/run-pick5-/ppa21/PPA-21-IMPROVEMENTS-PROVISIONAL-DRAFT-.md")
    add4 = load("/workspace/legal/09-new-ideas/run-claims-phase4-/updated-drafts/PN-4-LICENSE-CHAIN-MODES-ADDENDUM-.md")
    md4 = md4 + "\n\n## License-chain modes addendum ( / )\n\n" + clean_working_banners(add4)
    title4 = first_h1_or("PN-4 (PPA-21) improvements applied to eighteen filed provisionals", md4)
    build_from_md(
        "PN-4", "JX-PPA-021", title4, md4,
        [DRAW_ROOT / "A-PN4-FIG12" / "A-PN4-FIG12-DRAWINGS-DRAFT.pdf"],
        notes=[
            "Also known as PPA-21. FIG. 12 and the measuring-part sheets go in this application and take this filing date, not the dates of the 18 already filed.",
            "The license-chain modes from  (cup stack, halfpipe, fully stacked with open at the top, best light-only fewer parts) are included as modes.",
            "The  blanket approval covers the v4 claim items in this family. Counsel should still confirm human inventive contribution before a nonprovisional.",
            "Many improvement families listed as FIG. 1–16 in the brief description are not all drawn yet; this drawings PDF is the FIG. 12 / measuring-part set.",
        ],
        flags=[],
    )

    # PN-3
    md3 = load("/workspace/legal/09-new-ideas/run-pick5-/pn3/PN-3-FIN-BLOCK-PROVISIONAL-DRAFT-.md")
    title3 = first_h1_or("Pumped thin-fin liquid cooling block", md3)
    build_from_md(
        "PN-3", "JX-PPA-022", title3, md3,
        [DRAW_ROOT / "B-A1-cooling" / "B-A1-cooling-DRAWINGS-DRAFT.pdf"],
        notes=[
            "The Phase 3 extras cooling drawings (B-A1) are used here as the drawing set for this cooling-block family.",
            "If you also consider a separate extras cooling filing, do not file the same idea twice unless counsel agrees.",
        ],
        flags=[],
    )

    # PN-5A
    md5a = load("/workspace/legal/09-new-ideas/run-pick5-/split/PN-5A-WATER-WASTE-AND-PROTECTIVE-WORKS-DRAFT-.md")
    title5a = first_h1_or("Civilian twins, group A (Water, waste and protective works)", md5a)
    build_from_md(
        "PN-5A", "JX-PPA-024A", title5a, md5a,
        [DRAW_ROOT / "B-A7-water" / "B-A7-water-DRAWINGS-DRAFT.pdf",
         DRAW_ROOT / "B-A9-hazmat" / "B-A9-hazmat-DRAWINGS-DRAFT.pdf"],
        notes=mil_notes + [
            "Hazmat / decontamination methods stay hedged as modes, not a distinguishing core claim.",
            "This is group A of the 28 civilian twins (not-super-advanced / general-level). The more advanced sealed military lines are not in this packet.",
        ],
        flags=[export, civlic],
        front_extra="Written at a general, civil level. Export-control check before filing (counsel). Civilian-only license terms to raise with counsel.",
    )

    # PN-5B
    md5b = load("/workspace/legal/09-new-ideas/run-pick5-/split/PN-5B-REMOTE-POWER-AND-FUEL-DRAFT-.md")
    title5b = first_h1_or("Civilian twins, group B (Remote power and fuel)", md5b)
    build_from_md(
        "PN-5B", "JX-PPA-024B", title5b, md5b,
        [DRAW_ROOT / "B-A5-fuel-depot" / "B-A5-fuel-depot-DRAWINGS-DRAFT.pdf"],
        notes=mil_notes + [
            "Card P20 remains held by the owner and is omitted from the claim set.",
            "This is group B of the 28 civilian twins. Beamed-power and fuel items are written generally. Sealed military lines are not in this packet.",
        ],
        flags=[export, civlic],
        front_extra="Written at a general, civil level. Export-control check before filing (counsel). Civilian-only license terms to raise with counsel.",
    )

    # PN-5C
    md5c = load("/workspace/legal/09-new-ideas/run-pick5-/split/PN-5C-SPACE-SERVICES-DRAFT-.md")
    title5c = first_h1_or("Civilian twins, group C (Space services)", md5c)
    build_from_md(
        "PN-5C", "JX-PPA-024C", title5c, md5c,
        [DRAW_ROOT / "B-A6-heliomesh" / "B-A6-heliomesh-DRAWINGS-DRAFT.pdf"],
        notes=mil_notes + [
            "HelioMesh civil content is included at a general level. counsel-gated items stay out.",
            "A public X post about HelioMesh (Sep 26, 2026) starts a US grace period that runs to about Sep 26, 2027. File covering improvements before that date and before any further public showing. Foreign rights on the disclosed v1 text may already be barred. Counsel should review.",
            "This is group C of the 28 civilian twins (space services, general / civil).",
        ],
        flags=[export, civlic],
        front_extra="Written at a general, civil level. Export-control check before filing (counsel). Civilian-only license terms to raise with counsel.",
    )

    # PN-5D
    md5d = load("/workspace/legal/09-new-ideas/run-pick5-/split/PN-5D-LOGISTICS-VEHICLES-AND-METHODS-DRAFT-.md")
    title5d = first_h1_or("Civilian twins, group D (Logistics, vehicles and methods)", md5d)
    build_from_md(
        "PN-5D", "JX-PPA-024D", title5d, md5d,
        [DRAW_ROOT / "B-A4-hive-line" / "B-A4-hive-line-DRAWINGS-DRAFT.pdf"],
        notes=mil_notes + [
            "This is group D of the 28 civilian twins (logistics, vehicles and methods, general / civil).",
        ],
        flags=[export, civlic],
        front_extra="Written at a general, civil level. Export-control check before filing (counsel). Civilian-only license terms to raise with counsel.",
    )

    # PN-6
    md6 = load("/workspace/legal/09-new-ideas/run-pick5-/b1/PN-6-STEAM-RISER-RETROFIT-PROVISIONAL-DRAFT-.md")
    title6 = first_h1_or("Steam-riser-preserving heating retrofit", md6)
    build_from_md(
        "PN-6", "JX-PPA-028", title6, md6,
        [DRAW_ROOT / "B-A8-ice-steam" / "B-A8-ice-steam-DRAWINGS-DRAFT.pdf"],
        notes=[
            "The Phase 3 B-A8 drawing set includes both the isolated-riser steam hookup and the ice-above / fire-below placement. The same drawing set is also used in the PN-7 packet. Do not file both as if they were unrelated if counsel would rather keep steam and ice together or split the sheets.",
            "The wall loop standing alone remains crowded prior art and is not promoted to an independent claim.",
        ],
        flags=[],
    )

    # PN-7 without sewage
    md7 = strip_pn7_sewage(load("/workspace/legal/09-new-ideas/run-claims-phase4-/updated-drafts/PN-7-WATER-SIDE-RETROFITS-PROVISIONAL-DRAFT-.md"))
    title7 = first_h1_or(
        "Water-side building retrofits: a flood-water heat sink with protective mats; an isolated in-unit heat-pump loop rejecting into a fibre-ice store (ice always above, fire / heat below); and a managed passive wall loop",
        md7,
    )
    build_from_md(
        "PN-7", "JX-PPA-029", title7, md7,
        [DRAW_ROOT / "B-A8-ice-steam" / "B-A8-ice-steam-DRAWINGS-DRAFT.pdf"],
        notes=[
            "The sewage-rated ride-through with a solar trickle and a solids-removing spider dock is NOT in this packet. It is held unclaimed only (: “2 not sure”). Do not file it as the.",
            "Ice is always above; fire / heat source is below; sides are a test-placed mode.",
            "The Phase 3 B-A8 drawing set is also used in the PN-6 packet (steam + ice). Counsel may split or keep them together. At filing, use one number scheme for the ice store (1668 vs 1010); 1026 is already shared.",
            "Vault claims that mention a spider service unit only as vault service remain; the spider family itself is still an open description gap. Flag for counsel.",
        ],
        flags=[],
    )

    # write a partial counts csv; 20C added by a later merge
    csvp = ROOT / "PACKET-COUNTS-.csv"
    fields = ["family","docket","title","spec_pages","drawing_sheets","figures","total_sheets","size_fee","size_blocks","flags","path"]
    with csvp.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader
        for r in RESULTS:
            w.writerow({k: r.get(k, "") for k in fields})
    csvp.chmod(0o600)
    print("CSV", csvp, "rows", len(RESULTS))


if __name__ == "__main__":
    main
