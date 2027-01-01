#!/usr/bin/env python3
"""Figure builders for Phase 3 draft sheets."""
from __future__ import annotations
from patent_sheet import Sheet

def _wrap(s, n):
    s = str(s)
    words = s.split
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip
        if len(t) > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    return "\n".join(lines)

def fig_list_sheet(sh, items):
    sh.title_line("Brief description of the drawings (draft)")
    sh.text(sh.x0, sh.y1 - 0.28,
            "Each figure is a new draft sheet for later nonprovisional use after the review.\n"
            "It does not amend a filed packet. Inventorship: the owner must understand and approve every figure.",
            size=7, va="top")
    y = sh.y1 - 0.7
    for fid, brief in items:
        sh.text(sh.x0, y, fid, size=8, weight="bold", va="top")
        sh.text(sh.x0 + 0.85, y, _wrap(brief, 92), size=7, va="top")
        y -= 0.32 if len(brief) < 90 else 0.42
        if y < sh.y0 + 0.2:
            break
    sh.footnote("Figure list continues in the family PARTS-AND-ASSEMBLY-LIST if needed.")

def fig_overall(sh, parts, caption):
    sh.title_line(caption)
    usable_w = sh.x1 - sh.x0
    usable_h = sh.y1 - sh.y0 - 0.65
    n = min(len(parts), 15)
    show = parts[:n]
    cols = 3 if n > 6 else (2 if n > 3 else 1)
    rows = (n + cols - 1) // cols
    gw = usable_w / cols
    gh = usable_h / max(rows, 1)
    bw = min(1.55, gw - 0.85)
    bh = min(0.72, gh - 0.18)
    for i, p in enumerate(show):
        r, c = i // cols, i % cols
        x = sh.x0 + c * gw + 0.15
        y = sh.y1 - 0.45 - (r + 1) * gh + (gh - bh) / 2
        side = "right" if c < cols - 1 or cols == 1 else "left"
        box_x = x if side == "right" else x + 0.55
        sh.rect(box_x, y, bw, bh)
        sh.text(box_x + bw / 2, y + bh / 2, _wrap(p["part"], 20), size=6, ha="center", va="center")
        if side == "right":
            sh.callout(box_x + bw, y + bh * 0.6, p["ref"], "right", length=max(0.25, gw - bw - 0.55))
        else:
            sh.callout(box_x, y + bh * 0.6, p["ref"], "left", length=0.4)
    if len(parts) > n:
        sh.footnote(f"Showing {n} of {len(parts)} numbered parts. The full list is in this family's PARTS-AND-ASSEMBLY-LIST (draft).")
    else:
        sh.footnote("Full numbered parts also appear in this family's PARTS-AND-ASSEMBLY-LIST (draft).")

def fig_sections(sh, groups, note):
    sh.title_line("Little sections, then joined (). Tests choose order (/).")
    n = len(groups)
    usable_w = sh.x1 - sh.x0
    bw = min(1.7, (usable_w - 0.4 * max(n - 1, 0)) / max(n, 1) - 0.15)
    bw = max(1.15, min(bw, 1.8))
    total = n * bw + (n - 1) * 0.45
    x = sh.x0 + max(0, (usable_w - total) / 2)
    y = (sh.y0 + sh.y1) / 2 - 0.2
    h = 2.2
    for i, (name, refs) in enumerate(groups):
        sh.rect(x, y, bw, h)
        sh.text(x + bw / 2, y + h - 0.25, _wrap(name, 16), size=7, ha="center", va="top", weight="bold")
        sh.text(x + bw / 2, y + h / 2, _wrap(refs, 18), size=6.5, ha="center", va="center")
        if i < n - 1:
            sh.arrow(x + bw + 0.04, y + h / 2, x + bw + 0.40, y + h / 2)
        x += bw + 0.45
    sh.text((sh.x0 + sh.x1) / 2, y - 0.35,
            _wrap("Join by fusing or welding or the appropriate method (). Exact join and order: TBD by tests/bench.", 90),
            size=7, ha="center", va="top")
    if note:
        sh.footnote(str(note))

def fig_steps(sh, steps, note=""):
    sh.title_line("Assembly / making order (draft). Tests may choose a different order that still uses these sections.")
    y = sh.y1 - 0.4
    for i, step in enumerate(steps, 1):
        sh.rect(sh.x0, y - 0.48, 0.42, 0.42)
        sh.text(sh.x0 + 0.21, y - 0.27, str(i), size=9, ha="center", va="center", weight="bold")
        sh.text(sh.x0 + 0.55, y - 0.27, _wrap(step, 100), size=7, va="center")
        if i < len(steps):
            sh.arrow(sh.x0 + 0.21, y - 0.50, sh.x0 + 0.21, y - 0.62)
        y -= 0.70
        if y < sh.y0 + 0.55:
            sh.footnote("Remaining steps continue in the PARTS-AND-ASSEMBLY-LIST.")
            break
    if note:
        sh.footnote(note)

def fig_modes(sh, modes, title="Alternative embodiments / lesser versions (). All kept."):
    sh.title_line(title)
    n = len(modes)
    cols = 2 if n > 2 else max(n, 1)
    rows = (n + cols - 1) // cols
    usable_w = sh.x1 - sh.x0
    usable_h = sh.y1 - sh.y0 - 0.4
    gw, gh = usable_w / max(cols, 1), usable_h / max(rows, 1)
    bw, bh = gw - 0.2, gh - 0.2
    for i, (label, desc, tier) in enumerate(modes):
        r, c = i // cols, i % cols
        x = sh.x0 + c * gw + 0.08
        y = sh.y1 - 0.3 - (r + 1) * gh + 0.08
        sh.rect(x, y, bw, bh)
        sh.text(x + 0.1, y + bh - 0.18, label, size=8, weight="bold", va="top")
        if tier:
            sh.text(x + bw - 0.1, y + bh - 0.18, tier, size=6.5, ha="right", va="top")
        sh.text(x + 0.1, y + bh - 0.45, _wrap(desc, 48 if bw < 3.2 else 70), size=7, va="top")
    sh.footnote("Lesser / lower-tier versions that are better than, equal to, or just under today's market stay as buyer options (). Not pruned as dominated.")

def fig_legend_marks(sh, rows, title, note):
    sh.title_line(title)
    y = sh.y1 - 0.4
    sh.text(sh.x0, y, "Draft mark", size=7, weight="bold")
    sh.text(sh.x0 + 1.4, y, "Part / meaning", size=7, weight="bold")
    sh.text(sh.x0 + 5.0, y, "Source / note", size=7, weight="bold")
    y -= 0.15
    sh.line(sh.x0, y, sh.x1, y, lw=0.6)
    y -= 0.28
    for mark, meaning, src in rows:
        sh.text(sh.x0, y, str(mark), size=8, weight="bold")
        sh.text(sh.x0 + 1.4, y, _wrap(meaning, 48), size=7)
        sh.text(sh.x0 + 5.0, y, _wrap(src, 36), size=6.5)
        y -= 0.38
        if y < sh.y0 + 0.35:
            break
    sh.footnote(note)

def fig_held(sh, text):
    sh.title_line("Held item — not drawn as a closed embodiment")
    sh.rect(sh.x0 + 1.2, (sh.y0 + sh.y1) / 2 - 1.0, 4.9, 2.0)
    sh.text(sh.x0 + 3.65, (sh.y0 + sh.y1) / 2, _wrap(text, 60), size=9, ha="center", va="center")

def fig_ice_above(sh):
    sh.title_line("Building section: ice above, fire (heat source) below; wall channels; loop (, ).")
    bx, by, bw, bh = 2.2, 2.65, 3.6, 5.7
    sh.rect(bx, by, bw, bh, lw=1.3)
    # floors relative to the building so they stay above the fire / heat-pump zone
    for fy in (by + 1.55, by + 2.85, by + 4.15):
        sh.line(bx, fy, bx + bw, fy, lw=0.7)
        sh.text(bx + 0.55, fy + 0.18, "occupied level (generic)", size=6, va="bottom")
    sh.rect(bx + 0.3, by + bh - 1.15, bw - 0.6, 0.9)
    sh.text(bx + bw / 2, by + bh - 0.7, "ice store", size=7, ha="center")
    sh.callout(bx + bw - 0.3, by + bh - 0.5, "1010", "right", 0.55)
    sh.rect(bx + 0.15, by + 0.3, 0.28, bh - 1.6)
    sh.callout(bx + 0.15, by + 3.5, "1012", "left", 0.5)
    sh.text(bx - 1.15, by + 4.0, "wall\nchannels", size=6, ha="center")
    sh.arrow(bx + bw - 0.5, by + 0.5, bx + bw - 0.5, by + bh - 1.2)
    sh.callout(bx + bw - 0.5, by + 1.2, "1014", "right", 0.55)
    sh.text(bx + bw + 0.15, by + 1.5, "Roman-style\nloop mixed with\nhis materials", size=6, ha="left")
    sh.rect(bx + 1.1, by + 0.5, 1.5, 0.7)
    sh.text(bx + 1.85, by + 0.85, "in-apartment\nheat-pump loop", size=6, ha="center")
    sh.callout(bx + 2.6, by + 0.7, "1016", "right", 0.45)
    # fire / heat source BELOW (, ): ice above, fire below
    sh.rect(bx + 0.5, by + 0.15, 1.2, 0.32)
    sh.text(bx + 1.1, by + 0.31, "fire / heat\nsource below", size=5.5, ha="center")
    sh.callout(bx + 0.5, by + 0.3, "1026", "left", 0.45)
    sh.footnote("Ice above, fire (heat source) below (, ). Sides remain a placement mode; tests find optimal placement. Needs bench. PN-7 draft basement/crawl wording flagged for Phase 4; draft file not edited.")

def fig_tunnels(sh):
    sh.title_line("Utility tunnel: sectional lock doors, per-section drains, access, master flush.")
    y, h = 5.2, 2.0
    for i, x in enumerate((0.9, 2.7, 4.5)):
        sh.rect(x, y, 1.6, h)
        sh.text(x + 0.8, y + h / 2 + 0.15, f"section {i+1}", size=7, ha="center")
        sh.line(x + 1.6, y, x + 1.6, y + h, lw=1.6)
        sh.callout(x + 1.6, y + h - 0.15, "912", "up", 0.35)
        sh.rect(x + 0.55, y + 0.15, 0.5, 0.28)
        sh.callout(x + 0.8, y + 0.15, "914", "down", 0.35)
        sh.rect(x + 0.15, y + h - 0.35, 0.35, 0.35)
        sh.callout(x + 0.15, y + h - 0.2, "916", "left", 0.35)
    sh.rect(2.4, 3.2, 3.2, 0.8)
    sh.text(4.0, 3.6, "master flush (auto and manual;\npump / gravity / plumbing modes kept)", size=7, ha="center")
    sh.callout(5.6, 3.6, "918", "right", 0.4)
    sh.footnote("Generic flood door standing alone is public art (Phase 2). Combo drawn from the words. Sizes TBD by tests/bench. Pressure-handling needs bench (Q11).")

def fig_heliomesh(sh):
    sh.title_line("HelioMesh chain (civil): nodes, ground hub, on-board coordination comms. Sun ring is a hedged mode.")
    sh.rect(3.1, 2.0, 2.2, 0.9)
    sh.text(4.2, 2.45, "ground hub", size=8, ha="center")
    sh.callout(5.3, 2.55, "812", "right", 0.45)
    pts = [(1.4, 5.0), (3.0, 6.4), (5.0, 6.8), (6.8, 5.6)]
    for i, (x, y) in enumerate(pts):
        sh.circle(x, y, 0.38)
        sh.text(x, y, "node", size=6, ha="center")
        if i == 0:
            sh.callout(x - 0.38, y, "810", "left", 0.35)
        if i < len(pts) - 1:
            sh.arrow(x + 0.4, y + 0.15, pts[i + 1][0] - 0.4, pts[i + 1][1] - 0.1)
    sh.arrow(3.0, 6.0, 4.0, 2.95)
    sh.text(2.3, 4.0, "beamed power\n(civil)", size=6, ha="center")
    sh.rrect(1.15, 7.4, 1.9, 0.85)
    sh.text(2.10, 7.82, "on-board\ncoordination comms", size=6, ha="center")
    sh.callout(1.15, 7.8, "814", "left", 0.35)
    sh.text(2.10, 7.15, "not a standalone relay ()", size=5.5, ha="center")
    sh.circle(6.6, 8.3, 0.7, lw=0.8)
    sh.text(6.6, 8.3, "sun ring\n(hedged mode)", size=6, ha="center")
    sh.callout(7.3, 8.5, "820", "right", 0.3)
    sh.footnote("Orbits / which bodies merit a node: test-chosen from design rule (earth, moon, bodies that merit a node). Mercury/Venus/L1 are not the named picks. #322/#323 counsel-gated. Civil only. No invented kW.")

def fig_steam(sh):
    sh.title_line("Isolated-riser leftover / pressure-dropped steam hookup (PN-6). Credits are modes.")
    sh.rect(1.2, 5.4, 2.0, 2.2)
    sh.text(2.2, 6.5, "building\nriser", size=8, ha="center")
    sh.callout(1.2, 7.2, "1020", "left", 0.4)
    sh.arrow(3.25, 6.5, 4.1, 6.5)
    sh.rect(4.2, 5.4, 2.2, 2.2)
    sh.text(5.3, 6.5, "isolated\nhookup", size=8, ha="center")
    for i, (lab, num) in enumerate((("tenant credit", "1022A"), ("owner credit", "1022B"), ("tools/hydraulics", "1022C"))):
        x = 1.2 + i * 2.1
        sh.rect(x, 3.4, 1.9, 0.8)
        sh.text(x + 0.95, 3.8, lab, size=7, ha="center")
        sh.callout(x + 1.9, 3.8, num, "right", 0.3)
    sh.text(4.2, 2.8, "Optional worker warmth and a tenant vote if the saving is small — kept as modes.\nA lesser just-make-power-from-leftover-steam option stays () and is not distinct as a claim.\nSim kW never goes on a drawing as a claim figure. Hookup details TBD by tests/bench.",
            size=7, ha="center", va="top")

def fig_p19(sh):
    sh.title_line("P19 store-and-fill: spare fuel not already on or in the equipment; safe enclosure near arms/tools storage.")
    sh.rect(1.0, 4.8, 2.4, 2.4)
    sh.text(2.2, 6.0, "arms / tools\nstorage", size=8, ha="center")
    sh.rect(4.0, 4.8, 2.6, 2.4)
    sh.text(5.3, 6.15, "safe enclosure\nfor spare fuel", size=8, ha="center")
    sh.callout(6.6, 6.4, "710", "right", 0.35)
    sh.rect(4.4, 5.05, 1.8, 0.7)
    sh.text(5.3, 5.4, "fill when needed", size=7, ha="center")
    sh.callout(6.2, 5.2, "714", "down", 0.35)
    sh.footnote("Company-from-depot restock is the hedged default (). Flown resupply and later restocks stay as modes. Enclosure type/size: TBD by tests/bench. P20 held — not drawn here.")

def fig_p41(sh):
    sh.title_line("P41 line-unit replacement logistics (). All modes kept.")
    for i, x in enumerate((1.0, 2.3, 3.6, 4.9)):
        sh.rect(x, 6.2, 1.0, 0.9)
        sh.text(x + 0.5, 6.65, "unit", size=7, ha="center")
        if i < 3:
            sh.arrow(x + 1.05, 6.65, x + 1.25, 6.65)
    sh.callout(1.0, 7.1, "616", "up", 0.3)
    sh.callout(2.3, 7.1, "618", "up", 0.3)
    sh.text(3.0, 7.55, "spider-family replacement chain (if the spider family is running)", size=7, ha="center")
    sh.rect(1.0, 4.4, 2.2, 0.9)
    sh.text(2.1, 4.85, "cart-off by another\nunit if available", size=7, ha="center")
    sh.callout(3.2, 4.85, "620", "right", 0.35)
    sh.rect(4.0, 4.4, 2.4, 0.9)
    sh.text(5.2, 4.85, "or ground leader\ndecides", size=7, ha="center")
    sh.callout(6.4, 4.85, "622", "right", 0.3)
    sh.rect(1.0, 3.0, 2.2, 0.9)
    sh.text(2.1, 3.45, "otherwise\npeople move it", size=7, ha="center")
    sh.callout(3.2, 3.45, "626", "right", 0.35)
    sh.rect(4.0, 3.0, 2.4, 0.9)
    sh.text(5.2, 3.45, "backup-unit store\n(buyer option; the owner would)", size=7, ha="center")
    sh.callout(6.4, 3.45, "624", "right", 0.3)
    sh.footnote("Not a repair or sharpening method. Repair vs swap may be tested as a mode if wanted, without inventing a repair method. Needs bench.")

def fig_p27(sh):
    sh.title_line("P27 methods as modes (hedged). Baseline remains standard government practice.")
    modes = [
        ("1110", "Baseline: standard government practice\n(no specific regulation is the)"),
        ("1112+1114", "Hedged: cellular breakdown with cleaners\nmixed with a vortex bath (, might)"),
        ("1116", "Hedged: ions ()"),
    ]
    for i, (num, lab) in enumerate(modes):
        x = 0.8 + i * 2.4
        sh.rect(x, 4.4, 2.2, 2.6)
        sh.text(x + 1.1, 6.4, lab, size=7, ha="center", va="center")
        sh.callout(x + 1.1, 4.4, num, "down", 0.35)
    sh.footnote("Each of vortex, cleaners/enzymes, and ions/ECA standing alone is public (Phase 2). No kill-rate. No distinguishing decon claim is closed. Better-and-more-stringent if possible without affecting cost stays hedged. Needs bench.")

def fig_cooling_block(sh):
    sh.title_line("Liquid-cooling fin block (PN-3 / P01-P04, P08). Shapes are modes. No invented sizes.")
    sh.rect(2.2, 4.6, 3.6, 2.4, lw=1.3)
    sh.callout(2.2, 6.8, "312", "left", 0.55)
    sh.text(1.15, 7.15, "cold plate\n/ block", size=6, ha="center")
    for i in range(9):
        x = 2.4 + i * 0.35
        sh.line(x, 4.85, x, 6.75, lw=0.8)
    sh.callout(5.8, 6.2, "314", "right", 0.4)
    sh.text(6.5, 6.6, "fins (mode:\nplain / wavy /\npin / hybrid)", size=6, ha="left")
    sh.rect(2.2, 4.15, 3.6, 0.4)
    sh.callout(2.2, 4.35, "316", "left", 0.45)
    sh.text(1.4, 3.85, "header", size=6, ha="center")
    for i, num in enumerate(("318", "320", "322")):
        x = 2.3 + i * 1.2
        sh.circle(x + 0.3, 3.4, 0.28)
        sh.text(x + 0.3, 3.4, "P", size=7, ha="center")
        sh.callout(x + 0.3, 3.12, num, "down", 0.28)
    sh.text(4.0, 2.55, "three pump groups (P04) — all kept as modes; which group runs is TBD by tests/bench", size=7, ha="center")
    sh.footnote("Both-sides / wrapped fins (P08) are a mode, shown on the next sheet if present. Header width (P02): tests — no edge size drawn. Needs bench.")

def fig_fins_wrapped(sh):
    sh.title_line("Alternative embodiment: fins on both sides, wrapped (P08).")
    sh.rect(2.6, 4.8, 3.0, 0.5, lw=1.3)
    sh.text(4.1, 5.05, "block", size=7, ha="center")
    for i in range(8):
        x = 2.8 + i * 0.32
        sh.line(x, 5.3, x, 6.5)
        sh.line(x, 4.8, x, 3.6)
    sh.rrect(2.4, 3.4, 3.4, 3.3, lw=1.0, rad=0.15)
    sh.callout(5.8, 6.4, "314", "right", 0.4)
    sh.callout(5.8, 3.7, "324", "right", 0.4)
    sh.text(6.5, 3.7, "wrap (mode)", size=6, va="center")
    sh.footnote("Lesser one-sided / unwrapped plates stay as buyer options () even if they sit nearer public fin/plate art.")

def fig_latch(sh):
    sh.title_line("Latch stack for flood, seal, and release (P09). Per-use winners; all kept as modes.")
    items = [
        ("412", "double latch (was best in a 2-of-3 test; not exclusive)"),
        ("414", "single snap-gate (sausage-neck use: the owner would now use this)"),
        ("416", "HoldGate (energy-path placement winner at receiving end + hub tile)"),
        ("418", "outage / stored-energy box (battery box or generator-cable modes)"),
        ("isolator", "physical isolator / by-hand — buyer/licensee compliance unless the owner builds"),
    ]
    y = 7.4
    for num, lab in items:
        sh.rect(2.0, y - 0.7, 3.4, 0.7)
        sh.text(3.7, y - 0.35, lab, size=7, ha="center")
        sh.callout(5.4, y - 0.35, num, "right", 0.45)
        y -= 0.95
    sh.footnote("Syldrun controls what it can (). If Syldrun is not in the unit, use the stored-energy click. Exact latch identity for each use: TBD by tests/bench. No invented thresholds.")

def fig_level(sh):
    sh.title_line("P57 / PN-4: knowing the vehicle is level enough. Measuring method is test-chosen.")
    sh.rect(2.0, 4.2, 4.2, 1.6)
    sh.text(4.1, 5.0, "vehicle body (generic)", size=8, ha="center")
    sh.rect(3.5, 6.0, 1.2, 0.6)
    sh.text(4.1, 6.3, "level /\nmeasuring part", size=6, ha="center")
    sh.callout(4.7, 6.45, "426", "right", 0.45)
    sh.text(4.1, 3.6, "Modes (all kept): gyro / upright / other of the measuring methods / nose or eye sensors.\nSyldrun may run the check. Filed level sensor stays a named part.\nNo numeric threshold is invented or drawn.",
            size=7, ha="center", va="top")
    sh.footnote("FIG. 12 / measuring-part drawings for the PN-4 ledger are a separate sheet in family A-PN4-FIG12.")

def fig_dot_ledger(sh):
    sh.title_line("PN-4 FIG. 12 (new draft): dot ledger / tally (P13). Measuring method whichever fits.")
    sh.rect(2.0, 5.2, 4.2, 2.0)
    sh.text(4.1, 6.85, "dot ledger / tally (generic count marks)", size=7, ha="center")
    for i in range(8):
        sh.circle(2.5 + i * 0.45, 6.15, 0.08)
    sh.callout(6.2, 6.15, "1210", "right", 0.35)
    sh.rect(1.2, 3.4, 2.0, 1.1)
    sh.text(2.2, 3.95, "measuring method\n(whichever of the fits)", size=7, ha="center")
    sh.callout(1.2, 3.95, "1212", "left", 0.3)
    sh.rect(3.5, 3.4, 2.0, 1.1)
    sh.text(4.5, 3.95, "Syldrun software\nruns the count", size=7, ha="center")
    sh.callout(5.5, 3.95, "1214", "right", 0.3)
    sh.rect(5.8, 3.4, 1.6, 1.1)
    sh.text(6.6, 3.95, "display of\nthe count", size=7, ha="center")
    sh.callout(7.4, 3.95, "1218", "right", 0.2)
    sh.footnote("/:  (hedged as to diodes). Perhaps Syldrun could  — stays hedged, optional, not required. No invented counts.")

def fig_split_body(sh):
    sh.title_line("Split-body service vehicle: sides and roof are the shells (P56/, P66/).")
    sh.rect(1.5, 3.6, 1.1, 3.2)
    sh.text(2.05, 5.2, "side\nshell", size=7, ha="center")
    sh.callout(1.5, 6.6, "420", "left", 0.35)
    sh.rect(5.8, 3.6, 1.1, 3.2)
    sh.text(6.35, 5.2, "side\nshell", size=7, ha="center")
    sh.callout(6.9, 6.6, "420", "right", 0.35)
    sh.rect(1.5, 6.85, 5.4, 0.7)
    sh.text(4.2, 7.2, "roof shell", size=8, ha="center")
    sh.callout(6.9, 7.2, "422", "right", 0.35)
    sh.rect(3.3, 3.8, 1.8, 1.2)
    sh.text(4.2, 4.4, "lift and\nwhatnot", size=7, ha="center")
    sh.callout(4.2, 3.8, "424", "down", 0.3)
    sh.footnote("Material and joining of the shells were not stated (P56). Those go to tests (Q7) — TBD by tests/bench. Do not invent a shell material on this sheet.")

def fig_capture(sh):
    sh.title_line("Civil orbiting capture vehicle (P16 / Q24). Toss only the empty pod after people are inside ().")
    sh.rect(2.4, 4.8, 3.4, 2.0)
    sh.text(4.1, 6.2, "capture vehicle /\ndocking bay", size=8, ha="center")
    sh.callout(5.8, 6.5, "822", "right", 0.4)
    sh.rect(1.0, 5.2, 1.1, 1.2)
    sh.text(1.55, 5.8, "arms", size=7, ha="center")
    sh.arrow(2.15, 5.8, 2.38, 5.8)
    sh.rect(3.0, 5.15, 1.2, 0.7)
    sh.text(3.6, 5.5, "people\ninside", size=6, ha="center")
    sh.rect(6.2, 5.2, 1.1, 0.9)
    sh.text(6.75, 5.65, "empty pod\n(toss only\nthis)", size=6, ha="center")
    sh.callout(7.3, 5.65, "824", "right", 0.25)
    sh.arrow(5.8, 5.6, 6.15, 5.6)
    sh.footnote("Generic capture/dock is public (Phase 2). People-then-empty-toss order is the narrower story. Counsel on people-capture and debris-release. Civil only.")

def fig_control_general(sh):
    sh.title_line("Control layer (FS-F): general box only. Syldrun is a named control-layer mode. No sealed internals.")
    sh.rect(2.2, 4.6, 4.0, 2.2)
    sh.text(4.2, 5.7, "control layer coordinating\nthe foregoing apparatus", size=8, ha="center")
    sh.callout(6.2, 6.4, "CL-1", "right", 0.4)
    sh.rect(2.5, 3.2, 3.4, 0.9)
    sh.text(4.2, 3.65, "Syldrun (control-layer mode,\nnamed generally)", size=7, ha="center")
    sh.footnote("Military / sealed / owner-only stop: named only — not drawn with keys, codes, timings, or other secret detail.")

def fig_stop_named(sh):
    sh.title_line("PPA-15 / later safety: owner-controlled stop, named only.")
    sh.rect(2.2, 4.8, 4.0, 2.0)
    sh.text(4.2, 5.8, "owner-controlled stop\n(named only; no secret detail drawn)", size=8, ha="center")
    sh.footnote("Marking, one-way containment, and sealed-bubble hand-off stay as named functions in the parts list. This sheet does not add structure the owner did not name.")



def fig_p56_materials(sh):
    sh.title_line("P56 / Q7 shell material and joining (model-only). All modes kept ().")
    # winners
    winners = [
        ("C", "428A", "Common steel frame and skin", "model winner, Commercial", "Q7 common; lesser option also kept"),
        ("M", "428B", "Common aluminum extrusion frame and aluminum skin", "model winner, Military general", "Q7 common; no sealed specifics"),
        ("P", "428C", "Common metal frame with the CFRP skin (MS-14)", "model winner, Private", "the MS-14 + common frame"),
    ]
    y = 8.0
    sh.text(sh.x0, y, "Test-chosen placement (model-only, assumed weights; needs bench). Not claim figures.", size=7, va="top")
    y = 7.55
    for tier, num, name, tag, src in winners:
        sh.rect(1.0, y - 0.7, 5.4, 0.65)
        sh.text(1.15, y - 0.38, f"{tier}: {name}", size=7.5, weight="bold")
        sh.text(1.15, y - 0.58, tag + " — " + src, size=6)
        sh.callout(6.4, y - 0.38, num, "right", 0.35)
        y -= 0.85
    # other kept modes
    sh.rect(1.0, 3.55, 5.4, 1.35)
    sh.text(1.15, 4.7, "Also kept as modes (not dropped as dominated, ):", size=7, weight="bold", va="top")
    sh.text(1.15, 4.35, "428D  The CFRP shell standing alone (MS-14; did not win a tier in this model).", size=7, va="top")
    sh.text(1.15, 4.12, "428E  Ordinary bought body panels ( build-or-buy; lesser).", size=7, va="top")
    sh.text(1.15, 3.89, "Joining modes, all kept: welding; fusing; the appropriate method ().", size=7, va="top")
    sh.footnote("Secret/reserved material recipes are not used and are not drawn. Company may build or buy (). Material class and join method remain test-chosen per use. Model-only / assumed / needs bench.")


def fig_optical_combo(sh):
    sh.text((sh.x0 + sh.x1) / 2, sh.y1 - 0.05, "Whole-combo optical is the ().", size=8, ha="center", va="top", weight="bold")
    sh.text((sh.x0 + sh.x1) / 2, sh.y1 - 0.28, "Steered layer: optional older/public mode only ().", size=8, ha="center", va="top")
    # core combo
    sh.rect(1.3, 4.4, 5.2, 3.2, lw=1.4)
    sh.text(3.9, 7.35, "the whole combo (core)", size=8, ha="center", weight="bold")
    boxes = [
        (1.5, 6.2, 2.2, 0.85, "510", "optical memory package"),
        (3.9, 6.2, 2.4, 0.85, "512", "hold-until-change"),
        (1.5, 4.8, 1.5, 0.85, "514", "light path A"),
        (3.15, 4.8, 1.5, 0.85, "516", "light path B"),
        (4.8, 4.8, 1.5, 0.85, "518", "prism / shutter / switch"),
    ]
    for x, y, w, h, num, lab in boxes:
        sh.rect(x, y, w, h)
        sh.text(x + w / 2, y + h / 2, lab, size=6, ha="center")
        if num == "510":
            sh.callout(x, y + h * 0.7, num, "left", 0.22)
        elif num in ("514", "516"):
            sh.callout(x + w / 2, y, num, "down", 0.22)
        else:
            sh.callout(x + w, y + h * 0.7, num, "right", 0.22)
    # older/public optional mode — dashed by using a light rect + label, off to the side below, not inside core
    sh.rrect(1.3, 2.7, 5.2, 1.25, lw=0.9, rad=0.08)
    sh.text(3.9, 3.65, "Optional lesser / older mode only — not core (, )", size=6.5, ha="center")
    sh.text(3.9, 3.25, "signal-steered layer (P62)  ·  older/public class  ·  520", size=7, ha="center")
    sh.footnote("Whole combo is the (). P62 closed (, , , ): tests place the layer; Syldrun may run it. Older/public optional mode only, not core. No inventorship claim on the steered layer.")


SPECIAL = {
    "split_body": fig_split_body,
    "level": fig_level,
    "cooling": fig_cooling_block,
    "wrapped": fig_fins_wrapped,
    "latch": fig_latch,
    "dot_ledger": fig_dot_ledger,
    "heliomesh": fig_heliomesh,
    "capture": fig_capture,
    "p19": fig_p19,
    "p41": fig_p41,
    "p27": fig_p27,
    "ice": fig_ice_above,
    "steam": fig_steam,
    "tunnels": fig_tunnels,
    "control": fig_control_general,
    "stop": fig_stop_named,
    "p56_materials": fig_p56_materials,
    "optical_combo": fig_optical_combo,
}
