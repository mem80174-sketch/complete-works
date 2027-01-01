#!/usr/bin/env python3
"""Render Phase 4 claim drafts, review sheets, traces, index, and PDFs. . Drafts only."""
from __future__ import annotations
import csv, html, json, sys
from pathlib import Path
from datetime import datetime

sys.path.insert(0, str(Path(__file__).resolve.parent))
from phase4_catalog import FAMILIES

ROOT = Path("/workspace/legal/09-new-ideas/run-claims-phase4-")
FAMDIR = ROOT / "families"
WHEN = " (America/Los_Angeles / Pacific Time)"
BANNER = (
    "**DRAFT FOR the REVIEW. optional PROPOSAL — not filed, not sent, not a legal opinion.** "
    "Inventorship / claim scope / legal effect are for counsel. Every optional wording or narrowing is labelled for the approval. "
    f"{WHEN}."
)

KIND_LABEL = {
    "unfiled-update": "Unfiled draft — claim update / amendment proposal",
    "extras": "Closed extras family — claim set (Phase 2 screen applied)",
    "filed-np": "Filed family — later nonprovisional claim outline (filed packet not edited)",
}

def box:
    return (
        "\n### The decision (check one per item below, or write a change)\n"
        "| Item | Approve | Change (write how) | Drop |\n"
        "|---|---|---|---|\n"
    )

def render_family(fam: dict) -> tuple[Path, Path, list[dict]]:
    d = FAMDIR / fam["id"]
    d.mkdir(parents=True, exist_ok=True)
    traces = []
    # claims draft
    lines = [
        f"# CLAIMS DRAFT — {fam['id']}",
        "",
        BANNER,
        "",
        f"**Title:** {fam['title']}",
        f"**Kind:** {KIND_LABEL[fam['kind']]}",
        f"**Destination draft / filing:** {fam['dest']}",
        f"**Source tags:** {fam['traces']}",
        "",
        "## Phase 2 finding (free screen, not a clearance)",
        fam["phase2"],
        "",
        "Lesser / lower-tier versions that are better than, equal to, or just under today's market stay as buyer options () and are never pruned as dominated. If they overlap named prior art they are **not** used as core independents.",
        "",
        "Tests choose specifics. No sim kW/MW and no invented or assumed numeric figures are claimed. Military, sealed, nuclear, and trade-secret details stay named-only or general.",
        "",
        "## Independent claims / outlines (optional proposals unless marked as carried from an existing unfiled draft)",
    ]
    for ind in fam["independents"]:
        lines += [
            f"### {ind['n']}. {ind['plain']}",
            "",
            ind["text"],
            "",
            f"- Parts: {ind.get('parts','')}",
            f"- Drawings: {ind.get('figs','')}",
            f"- Source tags: {ind.get('sources','')}",
            "",
        ]
        traces.append(dict(
            family_id=fam["id"], family_title=fam["title"], kind=fam["kind"],
            claim=f"IND {ind['n']}", role="independent", plain=ind["plain"],
            parts=ind.get("parts",""), figs=ind.get("figs",""),
            sources=ind.get("sources", fam["traces"]),
            lesser="no", optional="proposal",
            notes=fam.get("held","") and f"held:{fam['held']}" or "",
        ))
    lines += ["## Dependent claims / modes (including lesser buyer options)"]
    if not fam.get("dependents"):
        lines += ["(none beyond the text above.)", ""]
    for dep in fam.get("dependents") or []:
        flags = []
        if dep.get("lesser"):
            flags.append("lesser / buyer option (); not a core claim if it overlaps named prior art")
        if dep.get("optional"):
            flags.append("optional wording — for the approval")
        flag = (" (" + "; ".join(flags) + ")") if flags else ""
        lines += [
            f"### {dep['n']} (depends on {dep.get('of','')}){flag}",
            "",
            dep["text"],
            "",
            f"- Parts: {dep.get('parts') or '—'}  ·  Source tags: {dep.get('sources','')}",
            "",
        ]
        traces.append(dict(
            family_id=fam["id"], family_title=fam["title"], kind=fam["kind"],
            claim=f"DEP {dep['n']}", role="dependent", plain=dep["text"][:200],
            parts=dep.get("parts",""), figs="",
            sources=dep.get("sources",""),
            lesser="yes" if dep.get("lesser") else "no",
            optional="yes" if dep.get("optional") else "no",
            notes="",
        ))
    if fam.get("changes"):
        lines += ["## Proposed changes to existing drafts", ""]
        for c in fam["changes"]:
            lines.append(f"- {c}")
        lines.append("")
    if fam.get("notes"):
        lines += ["## Notes", fam["notes"], ""]
    lines += [
        "Nothing in this file is filed, sent, paid, or unsealed. Filed packets were not edited.",
        "",
    ]
    cp = d / f"CLAIMS-DRAFT-{fam['id']}.md"
    cp.write_text("\n".join(lines), encoding="utf-8")
    cp.chmod(0o600)

    # review sheet
    r = [
        f"# PLAIN-LANGUAGE CLAIM REVIEW — {fam['id']}",
        "",
        BANNER,
        "",
        f"**Title:** {fam['title']}",
        f"**Kind:** {KIND_LABEL[fam['kind']]}",
        f"**Destination:** {fam['dest']}",
        f"**Source tags:** {fam['traces']}",
        "",
        "## What each independent / outline covers (plain language)",
    ]
    for ind in fam["independents"]:
        r += [
            f"### {ind['n']}",
            f"- **Covers:** {ind['plain']}",
            f"- **The source tags:** {ind.get('sources','')}",
            f"- **Parts / drawings:** {ind.get('parts','')} / {ind.get('figs','')}",
            f"- **Risk note:** {fam['phase2']}",
            "",
        ]
    r += ["## Risk notes (Phase 2 free screen, not a clearance)", fam["phase2"], ""]
    if fam.get("counsel"):
        r += ["## Counsel flags (questions, not decisions)", ""]
        for c in fam["counsel"]:
            r.append(f"- {c}")
        r.append("")
    r += [box]
    for a in fam.get("approvals") or ["Approve this family's proposed independents as drafted?"]:
        r.append(f"| {a} | ☐ |  | ☐ |")
    r += [
        "",
        "The owner may approve, change, or drop any claim or mode. Tests still choose specifics. Lesser versions stay available as buyer options even if not used as core claims ().",
        "",
    ]
    rp = d / f"REVIEW-SHEET-{fam['id']}.md"
    rp.write_text("\n".join(r), encoding="utf-8")
    rp.chmod(0o600)
    return cp, rp, traces

def write_pdfs(index_md: Path, review_md: Path):
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Preformatted
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_LEFT, TA_CENTER
    from reportlab.lib.colors import HexColor

    styles = getSampleStyleSheet
    styles.add(ParagraphStyle(name="H1", fontName="Times-Bold", fontSize=13, leading=16, alignment=TA_CENTER, spaceAfter=8))
    styles.add(ParagraphStyle(name="H2", fontName="Times-Bold", fontSize=11, leading=14, spaceBefore=8, spaceAfter=4))
    styles.add(ParagraphStyle(name="H3", fontName="Times-Bold", fontSize=10, leading=13, spaceBefore=6, spaceAfter=3))
    styles.add(ParagraphStyle(name="B", fontName="Times-Roman", fontSize=8.5, leading=11, spaceAfter=3))
    styles.add(ParagraphStyle(name="C", fontName="Times-Italic", fontSize=8, leading=10, alignment=TA_CENTER, spaceAfter=8))

    def md_to_flow(text: str, max_pages_soft=None):
        story = []
        for raw in text.splitlines:
            line = raw.rstrip
            if line.startswith("# "):
                story.append(Paragraph(html.escape(line[2:]), styles["H1"]))
            elif line.startswith("## "):
                story.append(Paragraph(html.escape(line[3:]), styles["H2"]))
            elif line.startswith("### "):
                story.append(Paragraph(html.escape(line[4:]), styles["H3"]))
            elif line.startswith("|") and "---" not in line:
                story.append(Paragraph(html.escape(line), styles["B"]))
            elif line.startswith("- "):
                story.append(Paragraph("• " + html.escape(line[2:]), styles["B"]))
            elif line.strip == "":
                story.append(Spacer(1, 4))
            elif line.startswith(">"):
                story.append(Paragraph(html.escape(line.lstrip("> ")), styles["C"]))
            else:
                story.append(Paragraph(html.escape(line), styles["B"]))
        return story

    def build(path: Path, title: str, md_path: Path):
        doc = SimpleDocTemplate(
            str(path), pagesize=letter,
            leftMargin=0.6*inch, rightMargin=0.6*inch,
            topMargin=0.45*inch, bottomMargin=0.45*inch,
            title=title, author="the project work product (draft; for the review)",
        )
        story = md_to_flow(md_path.read_text(encoding="utf-8"))
        doc.build(story)
        path.chmod(0o600)

    # combined review: concatenate review sheets with page breaks
    reviews = []
    for fam in FAMILIES:
        rp = FAMDIR / fam["id"] / f"REVIEW-SHEET-{fam['id']}.md"
        reviews.append(rp.read_text(encoding="utf-8"))
    combined = (ROOT / "CLAIM-REVIEW-SHEETS-.md")
    combined.write_text("\n\n---\n\n".join(reviews), encoding="utf-8")
    combined.chmod(0o600)

    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    styles = getSampleStyleSheet
    if "H1" not in styles.byName:
        pass
    # rebuild styles safely
    styles = getSampleStyleSheet
    for name, kw in [
        ("H1", dict(fontName="Times-Bold", fontSize=13, leading=16, alignment=TA_CENTER, spaceAfter=8)),
        ("H2", dict(fontName="Times-Bold", fontSize=11, leading=14, spaceBefore=8, spaceAfter=4)),
        ("H3", dict(fontName="Times-Bold", fontSize=10, leading=13, spaceBefore=6, spaceAfter=3)),
        ("B", dict(fontName="Times-Roman", fontSize=8.5, leading=11, spaceAfter=3)),
        ("C", dict(fontName="Times-Italic", fontSize=8, leading=10, alignment=TA_CENTER, spaceAfter=8)),
    ]:
        if name not in styles.byName:
            styles.add(ParagraphStyle(name=name, **kw))

    def flows_from(md: str):
        story = []
        for raw in md.splitlines:
            line = raw.rstrip
            if line.startswith("# "):
                story.append(Paragraph(html.escape(line[2:]), styles["H1"]))
            elif line.startswith("## "):
                story.append(Paragraph(html.escape(line[3:]), styles["H2"]))
            elif line.startswith("### "):
                story.append(Paragraph(html.escape(line[4:]), styles["H3"]))
            elif line.startswith("|") and "---" not in line:
                story.append(Paragraph(html.escape(line), styles["B"]))
            elif line.startswith("- "):
                story.append(Paragraph("• " + html.escape(line[2:]), styles["B"]))
            elif line.strip == "":
                story.append(Spacer(1, 4))
            else:
                story.append(Paragraph(html.escape(line), styles["B"]))
        return story

    def build2(path: Path, title: str, chunks: list[str]):
        doc = SimpleDocTemplate(
            str(path), pagesize=letter,
            leftMargin=0.6*inch, rightMargin=0.6*inch,
            topMargin=0.45*inch, bottomMargin=0.45*inch,
            title=title, author="the project work product (draft; for the review)",
        )
        story = []
        for i, ch in enumerate(chunks):
            if i:
                story.append(PageBreak)
            story.extend(flows_from(ch))
        doc.build(story)
        path.chmod(0o600)
        from pypdf import PdfReader
        return len(PdfReader(str(path)).pages)

    n1 = build2(ROOT / "CLAIMS-INDEX-.pdf", "Phase 4 claims index ", [index_md.read_text(encoding="utf-8")])
    n2 = build2(ROOT / "CLAIM-REVIEW-SHEETS-.pdf", "Phase 4 claim review sheets ", reviews)
    # also a claims-text combined pdf (independents only could be huge; include all drafts)
    drafts = [(FAMDIR / fam["id"] / f"CLAIMS-DRAFT-{fam['id']}.md").read_text(encoding="utf-8") for fam in FAMILIES]
    (ROOT / "CLAIMS-DRAFTS-.md").write_text("\n\n---\n\n".join(drafts), encoding="utf-8")
    (ROOT / "CLAIMS-DRAFTS-.md").chmod(0o600)
    n3 = build2(ROOT / "CLAIMS-DRAFTS-.pdf", "Phase 4 claim drafts ", drafts)
    return n1, n2, n3

def main:
    FAMDIR.mkdir(parents=True, exist_ok=True)
    all_tr = []
    index_rows = []
    for fam in FAMILIES:
        cp, rp, tr = render_family(fam)
        all_tr.extend(tr)
        n_ind = len(fam["independents"])
        n_dep = len(fam.get("dependents") or [])
        index_rows.append((fam, n_ind, n_dep, cp, rp))
        print(f"OK {fam['id']}  ind={n_ind} dep={n_dep}")

    trp = ROOT / "CLAIM-TRACE-.csv"
    with trp.open("w", encoding="utf-8", newline="") as f:
        fields = ["family_id","family_title","kind","claim","role","plain","parts","figs","sources","lesser","optional","notes"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader; w.writerows(all_tr)
    trp.chmod(0o600)

    # index md
    lines = [
        "# CLAIMS INDEX — Phase 4 of 5 (, under  sequence)",
        "",
        BANNER,
        "",
        "Scope: claim drafts and updates for unfiled PN-4 (PPA-21, including FIG. 12), PN-5A–D, PN-6, PN-7, PPA-19, PPA-20A/20B; claim sets for the closed extras families screened in Phase 2; and later-nonprovisional claim outlines for the 18 filed families, tied to Phase 3 drawings and parts lists.",
        "",
        "Filed packets were not edited. Checksummed PPA-19 / PPA-20A / PPA-20B packet files were not edited. The original  PN-7 file was not overwritten; the updated PN-7 draft is in `updated-drafts/`. P20 remains held and is not claimed. P62 steered layer is only an optional older/public mode, with no inventorship claim on the layer. Phases 5 was not started. Nothing was filed, sent, paid, or unsealed.",
        "",
        "This package is **not file-ready**. It needs the approval, a Phase 5 file-ready check, and counsel review.",
        "",
        f"Families in this pack: {len(FAMILIES)}. Trace: `CLAIM-TRACE-.csv`. Review sheets: `CLAIM-REVIEW-SHEETS-.pdf`.",
        "",
        "| Family | Kind | Independents / outlines | Dependents / modes | Claims draft | Review sheet |",
        "|---|---|---|---|---|---|",
    ]
    for fam, n_ind, n_dep, cp, rp in index_rows:
        lines.append(
            f"| {fam['id']} | {fam['kind']} | {n_ind} | {n_dep} | `{cp.relative_to(ROOT)}` | `{rp.relative_to(ROOT)}` |"
        )
    lines += [
        "",
        "## Top independent-claim themes",
        "",
        "- Optical: the whole combination is the core (); steered layer only as an older/public optional mode.",
        "- Ice / heat: ice always above, fire / heat source below, sides a test-placed mode (, ).",
        "- Steam: isolated-riser hookup with credit modes; not leftover-steam-to-electricity standing alone.",
        "- Vehicle: split side/roof shells plus latch stack; material classes are modes, not the invention.",
        "- Fuel: spare-fuel store-and-fill near arms/tools; P20 held, omitted.",
        "- Logistics: spider-chain + ground-leader replacement chain; not a repair method.",
        "- HelioMesh (civil): nodes + ground hub + on-board coordination; counsel-gated items stay out.",
        "- Water / flood: sectional locks + drains + access + master flush; vacuum-seal + leak sense. Generic flood doors are not core claims.",
        "- PN-4 FIG. 12: ledger + the measuring methods + Syldrun display; takes PN-4's date, not the dates of the 18 filed.",
        "- Hazmat / P27: no distinguishing decon independent is proposed; hedged methods stay modes only.",
        "- 18 filed families: later NP outlines rely on the already-filed embodiment; lesser public-class versions stay buyer options, not core claims.",
        "",
        "## PN-7 wording fix",
        "",
        "Updated draft: `updated-drafts/PN-7-WATER-SIDE-RETROFITS-PROVISIONAL-DRAFT-.md`. Ice store always above; fire / heat source below; sides a test-placed mode. Assumed hour and cubic-metre figures removed from claims 3 and 26.",
        "",
    ]
    idx = ROOT / "CLAIMS-INDEX-.md"
    idx.write_text("\n".join(lines), encoding="utf-8")
    idx.chmod(0o600)

    n1, n2, n3 = write_pdfs(idx, ROOT / "CLAIM-REVIEW-SHEETS-.md")
    print("PDF pages: index", n1, "reviews", n2, "drafts", n3)
    print("TRACE rows", len(all_tr))
    (ROOT / "scratch" / "phase4-counts.json").write_text(json.dumps({
        "families": len(FAMILIES),
        "by_kind": {k: sum(1 for f in FAMILIES if f["kind"]==k) for k in ("unfiled-update","extras","filed-np")},
        "independents": sum(len(f["independents"]) for f in FAMILIES),
        "dependents": sum(len(f.get("dependents") or []) for f in FAMILIES),
        "trace_rows": len(all_tr),
        "pdf_pages": {"index": n1, "reviews": n2, "drafts": n3},
    }, indent=2), encoding="utf-8")

if __name__ == "__main__":
    main
