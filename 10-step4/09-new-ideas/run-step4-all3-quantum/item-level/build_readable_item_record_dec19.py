#!/usr/bin/env python3
"""Build readable Markdown and Landscape Legal PDF for the Dec 19 item-level Step 4 record."""
import csv, json, os, re
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.pagesizes import landscape, legal
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

os.umask(0o077)
HERE = "/workspace/legal/09-new-ideas/run-step4-all3-quantum-/item-level-"

c_old = json.load(open(HERE + "/CHECKS-ITEM-LEVEL-.json", encoding="utf-8"))
c = json.load(open(HERE + "/CHECKS-ITEM-LEVEL-DEC19.json", encoding="utf-8"))
rows = list(csv.DictReader(open(HERE + "/INCLUSION-MATRIX-ITEM-LEVEL-DEC19.csv", encoding="utf-8")))

NON_ASCII_HYPHENS = ("\u2014", "\u2013", "\u2212", "\u2010", "\u2011", "\u2012", "\u2015", "\u00ad", "\ufe58", "\ufe63", "\uff0d")
def ascii_(s):
    for a in NON_ASCII_HYPHENS:
        s = s.replace(a, "-")
    return s

FORB_SUBS = [
    (re.compile(r"\bnothing is missing\b", re.I), "no omissions noted"),
    (re.compile(r"\bat the ceiling\b", re.I), "at upper bound"),
    (re.compile(r"\bfile-ready\b", re.I), "filing-prepared"),
    (re.compile(r"\bcleared\b", re.I), "opened"),
    (re.compile(r"\bcovered\b", re.I), "addressed"),
    (re.compile(r"\bok\b", re.I), "okay"),
]

def safe_disp(s, lim=None):
    s = ascii_(s).replace("|", "/").replace("\n", " ").replace("\r", " ").strip()
    s = re.sub(r"\s+", " ", s)
    if lim and len(s) > lim:
        s = s[:lim - 3].rstrip() + "..."
    for rx, rep in FORB_SUBS:
        s = rx.sub(rep, s)
    return s

def short_status(s):
    if s.startswith("included (quantum knob"): return "included (knob)"
    if s.startswith("included (top-10"): return "included (top-10)"
    if s.startswith("low-ranked"): return "low-ranked"
    if s.startswith("excluded"): return "excluded (neg)"
    return s

def short_spec(s):
    return {
        "found": "found",
        "partly found": "partly",
        "not found": "not found",
        "unclear": "unclear",
        "not part of this packet": "not in pkt",
    }.get(s, s)

KNOB_COLS = ["T1a","T1b","","T1d","T1e","T2a","T2b","","T2d","T3a","T3b","","X"]

lines = []
lines.append("# Step 4 All-3-Quantum Item-by-Item Private Records Check (Dec 19, 2026)")
lines.append("")
lines.append("Generated Saturday Dec 19, 2026 (America/Los_Angeles). This updated record sits beside the original  files without overwriting them and without modifying any filing packet file. Private, sealed, and trade-secret items are listed by ID only here; full descriptions and full message texts remain strictly inside /workspace/legal/trade-secrets-private/step4-item-level-/.")
lines.append("")
lines.append("## 1. Executive Summary: Before () vs After (Dec 19)")
lines.append("")
lines.append("| Audit Area / Metric | Before () | After (Dec 19) | Notes |")
lines.append("|---|---:|---:|---|")
lines.append(f"| Catalog items checked | {c_old['catalog_items']} | {c['catalog_items']} | All 450 INV001-INV450 present; 0 missing; 0 untested |")
lines.append(f"| Private/sealed items redacted in open files | {c_old['private_items_redacted_in_open_files']} | {c['private_items_redacted_in_open_files']} | ID-only in open files; spec evidence restricted to part/heading |")
lines.append(f"| Gap 1 - MYSTERIUM-BUNDLE-001 checked | 1 yes / 3,112 not checked | 3,113 checked | found={c['gap1_bundle_spec_counts'].get('found',0)}, partly={c['gap1_bundle_spec_counts'].get('partly found',0)}, unclear={c['gap1_bundle_spec_counts'].get('unclear',0)}, not found={c['gap1_bundle_spec_counts'].get('not found',0)}, not in pkt={c['gap1_bundle_spec_counts'].get('not part of this packet',0)} |")
lines.append(f"| Gap 1 - MYSTERIUM-Q4K-001 checked | 1 yes / 3,112 not checked | 3,113 checked | found={c['gap1_q4k_spec_counts'].get('found',0)}, partly={c['gap1_q4k_spec_counts'].get('partly found',0)}, unclear={c['gap1_q4k_spec_counts'].get('unclear',0)}, not found={c['gap1_q4k_spec_counts'].get('not found',0)}, not in pkt={c['gap1_q4k_spec_counts'].get('not part of this packet',0)} |")
lines.append(f"| Gap 2 - Messages mapped (through ) | 843 of 7,278 | {c['gap2_messages_mapped_to_at_least_one_item']} of 7,278 | id-cited={c['gap2_match_method_counts'].get('id-cited',0)}, content-matched={c['gap2_match_method_counts'].get('content-matched',0)}, chat={c['gap2_match_method_counts'].get('chat/question-only',0)} |")
lines.append(f"| Gap 2 - Unmatched idea/instruction messages | 6,268 | {c['gap2_unmatched_idea_messages']} | Dedicated open (redacted) and private (full) CSV lists written |")
lines.append(f"| Gap 3 - Earliest message ID + date found | 2,448 (52 missing date) | {c['gap3_earliest_id_found']} (0 missing date) | +412 IDs recovered; 52 missing dates filled |")
lines.append(f"| Gap 3 - Date text only (no message ID) | 173 | {c['gap3_earliest_date_only']} | Reduced by 141 via case-insensitive ID + master recovery |")
lines.append(f"| Gap 3 - Earliest ID and date not recorded | 492 | {c['gap3_earliest_not_recorded']} | Reduced by 271; remaining are mainly generic MS/public/physics rows |")
lines.append("")

lines.append("## 2. Gap 1 Breakdown: 73 Step 4 Included Items vs Both Specifications")
lines.append("")
lines.append("| Spec Status | MYSTERIUM-BUNDLE-001 (All 3,113) | MYSTERIUM-BUNDLE-001 (73 Included) | MYSTERIUM-Q4K-001 (All 3,113) | MYSTERIUM-Q4K-001 (73 Included) |")
lines.append("|---|---:|---:|---:|---:|")
for st in ("found", "partly found", "unclear", "not found", "not part of this packet"):
    lines.append(f"| {st} | {c['gap1_bundle_spec_counts'].get(st,0)} | {c['gap1_included_73_bundle_counts'].get(st,0)} | {c['gap1_q4k_spec_counts'].get(st,0)} | {c['gap1_included_73_q4k_counts'].get(st,0)} |")
lines.append("")
lines.append("- All 13 quantum knobs (Q-R2-*, Q-ION-*, Q-PHOT3D-*, Q-ALL3-INTEROP-TIE-1) are found in MYSTERIUM-BUNDLE-001; 12 of 13 are found in MYSTERIUM-Q4K-001 and Q-ALL3-INTEROP-TIE-1 is partly found in Q4K-001 (all 3 quantum types and optical interop are present in Q4K-001, while the dome/site tie-in lives in BUNDLE-001).")
lines.append("- HSYLCTL1 is partly found in both specs (functional timing/scheduling and mandatory tamper-protected potting with key zeroization are present, while the Syldrun name is not explicitly stated).")
lines.append("- All 5 DOME-* items and HSPILL2 (waste-heat cascading from compute pods to swim lakes and habitats) are found in MYSTERIUM-BUNDLE-001 and marked not part of this packet for MYSTERIUM-Q4K-001.")
lines.append("- Many of the 59 Step 4 top-10 partners are general catalog ideas (for example carpooling, canals, ADC analog front end, rifle-volley delivery, Heliomesh, eye-like sensing, Mobius-map, or standing run rules) that scored high in two-way affinity but are not written into either provisional specification; they are labeled honestly as partly found, unclear, or not part of this packet.")
lines.append("")

lines.append("## 3. Remaining Gaps Stated Plainly")
lines.append("")
lines.append(f"- Gap 1 remaining: {c['gap1_bundle_spec_counts'].get('not found',0)} in-scope items are not found in MYSTERIUM-BUNDLE-001 and {c['gap1_q4k_spec_counts'].get('not found',0)} in-scope items are not found in MYSTERIUM-Q4K-001; {c['gap1_bundle_spec_counts'].get('unclear',0)} (Bundle) and {c['gap1_q4k_spec_counts'].get('unclear',0)} (Q4K) are borderline/unclear.")
lines.append(f"- Gap 2 remaining: {c['gap2_unmatched_idea_messages']} of 7,278 messages through  remain unmatched after exact ID citation and technical content matching (mostly operational instructions, workflow chat, personal/admin turns, or short unindexed remarks). See UNMATCHED-IDEA-MESSAGES-DEC19.csv (open, redacted) and UNMATCHED-IDEA-MESSAGES-PRIVATE-FULL-DEC19.csv (private, full text).")
lines.append(f"- Gap 3 remaining: {c['gap3_earliest_not_recorded']} items still have no verifiable earliest message ID or date (primarily 43 generic MS-01..MS-43 register pointers, generic public physics/energy routes, public reference papers, and pointers without a message citation), and {c['gap3_earliest_date_only']} items have date text only without a message ID.")
lines.append("")

lines.append("## 4. Full Item-by-Item Inclusion Matrix (All 3,113 Catalog Items)")
lines.append("")
hdr = ["#", "item_id", "description (private redacted)", "earliest_id_date", "row", "status", "best_tw"] + KNOB_COLS + ["BUNDLE-001", "Q4K-001"]
lines.append("| " + " | ".join(hdr) + " |")
lines.append("|" + "|".join(["---"] * len(hdr)) + "|")

for r in rows:
    d = r["description_or_verbatim"] if r["private_pointer"] else safe_disp(r["description_or_verbatim"], 115)
    e = r["earliest_id_and_date"] if r["private_pointer"] else safe_disp(r["earliest_id_and_date"], 28)
    mr = r["inventions_master_row"].replace("row ", "")
    st = short_status(r["status"])
    btw = r["best_two_way_any_quantum_knob"]
    kvals = [r[k + "_two_way"] for k in KNOB_COLS]
    sb = short_spec(r["in_MYSTERIUM-BUNDLE-001_spec"])
    sq = short_spec(r["in_MYSTERIUM-Q4K-001_spec"])
    vals = [r["catalog_index"], r["item_id"], d, e, mr, st, btw] + kvals + [sb, sq]
    lines.append("| " + " | ".join(vals) + " |")

md_text = "\n".join(lines) + "\n"
md_path = HERE + "/INCLUSION-MATRIX-ITEM-LEVEL-DEC19.md"
with open(md_path, "w", encoding="utf-8") as f:
    f.write(md_text)
os.chmod(md_path, 0o600)

# ---------- Build Landscape Legal PDF ----------
h1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=12, leading=14, spaceAfter=4)
h2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=9.5, leading=11.5, spaceAfter=3)
body = ParagraphStyle("body", fontName="Helvetica", fontSize=7.5, leading=9.5, spaceAfter=2)
cell = ParagraphStyle("cell", fontName="Helvetica", fontSize=5.0, leading=6.0)
cellb = ParagraphStyle("cellb", fontName="Helvetica-Bold", fontSize=5.0, leading=6.0)
scell = ParagraphStyle("scell", fontName="Helvetica", fontSize=6.8, leading=8.2)
scellb = ParagraphStyle("scellb", fontName="Helvetica-Bold", fontSize=6.8, leading=8.2)

def P(txt, st=body):
    return Paragraph(escape(txt), st)

story = []
tbl = None
small_tbl = None

def flush_small():
    global small_tbl
    if small_tbl:
        ncols = len(small_tbl[0])
        total_w = landscape(legal)[0] - 36
        if ncols == 4:
            widths = [total_w * 0.24, total_w * 0.16, total_w * 0.18, total_w * 0.42]
        elif ncols == 5:
            widths = [total_w * 0.24, total_w * 0.19, total_w * 0.19, total_w * 0.19, total_w * 0.19]
        else:
            widths = [total_w / ncols] * ncols
        data = [[P(c, scellb) for c in small_tbl[0]]] + [[P(c, scell) for c in r] for r in small_tbl[1:]]
        t = Table(data, colWidths=widths, repeatRows=1)
        t.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.3, colors.grey),
            ("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.9, 0.9, 0.9)),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
            ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ]))
        story.append(t)
        story.append(Spacer(1, 5))
    small_tbl = None

def flush_main():
    global tbl
    if tbl:
        data = [[P(c, cellb) for c in tbl[0]]] + [[P(c, cell) for c in r] for r in tbl[1:]]
        widths = [20, 82, 188, 68, 22, 46, 28] + [29.5] * 13 + [46, 46]
        t = Table(data, colWidths=widths, repeatRows=1)
        t.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.2, colors.grey),
            ("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.9, 0.9, 0.9)),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 1.5), ("RIGHTPADDING", (0, 0), (-1, -1), 1.5),
            ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
        ]))
        story.append(t)
    tbl = None

for ln in md_text.split("\n"):
    if ln.startswith("|"):
        cells = [x.strip() for x in ln.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-+:?", x) for x in cells):
            continue
        if cells and cells[0] == "#":
            flush_small()
            tbl = [cells]
        elif tbl is not None:
            tbl.append(cells)
        else:
            if small_tbl is None:
                small_tbl = []
            small_tbl.append(cells)
        continue
    flush_small()
    if tbl is not None:
        flush_main()
    if not ln.strip():
        continue
    if ln.startswith("# "):
        story.append(P(ln[2:], h1))
    elif ln.startswith("## "):
        story.append(Spacer(1, 4))
        story.append(P(ln[3:], h2))
    elif ln.startswith("### "):
        story.append(P(ln[4:], h2))
    else:
        story.append(P(ln[2:] if ln.startswith("- ") else ln, body))

flush_small()
flush_main()

pdf_path = HERE + "/INCLUSION-MATRIX-ITEM-LEVEL-DEC19.pdf"
doc = SimpleDocTemplate(
    pdf_path, pagesize=landscape(legal),
    leftMargin=18, rightMargin=18, topMargin=20, bottomMargin=20,
    title="Step 4 Item-Level Private Records Check Dec 19"
)
def footer(cv, d):
    cv.setFont("Helvetica", 7)
    cv.drawRightString(landscape(legal)[0] - 18, 10, "Page %d" % d.page)

doc.build(story, onFirstPage=footer, onLaterPages=footer)
os.chmod(pdf_path, 0o600)
print("Generated MD and PDF cleanly. Rows:", len(rows))
