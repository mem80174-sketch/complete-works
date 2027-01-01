#!/usr/bin/env python3
""" v4 SYL-S1 / SYL-S2 best-provable-bound cards. Hint-free. How close can we get and prove it."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path("/workspace/cards")
OUT.mkdir(parents=True, exist_ok=True)

W = 1080
FONT_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"

BG = (14, 17, 24)
INK = (244, 241, 234)
MUTED = (176, 172, 162)
GOLD = (232, 184, 74)
ORANGE = (224, 122, 95)
GREEN = (125, 206, 160)
BLUE = (110, 168, 216)
PANEL = (26, 32, 46)
PANEL2 = (32, 40, 58)
LINE = (48, 56, 74)
BOX = (28, 44, 70)
WHITE = (255, 255, 255)
PUB = (110, 168, 216)

def font(bold=False, size=28, italic=False):
    path = FONT_I if italic and not bold else (FONT_B if bold else FONT_R)
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]

def textbox(draw, x, y, text, fnt, fill, max_w, leading=1.25):
    lines = wrap(draw, text, fnt, max_w)
    h = 0
    for line in lines:
        draw.text((x, y + h), line, font=fnt, fill=fill)
        h += int(fnt.size * leading)
    return h

def rounded(draw, box, r, fill, outline=None, width=2):
    draw.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

def arrow_right(draw, x1, y, x2, color=GOLD, w=3):
    draw.line((x1, y, x2 - 8, y), fill=color, width=w)
    draw.polygon([(x2, y), (x2 - 12, y - 7), (x2 - 12, y + 7)], fill=color)

def arrow_down(draw, x, y1, y2, color=GOLD, w=3):
    draw.line((x, y1, x, y2 - 8), fill=color, width=w)
    draw.polygon([(x, y2), (x - 7, y2 - 12), (x + 7, y2 - 12)], fill=color)

def chip_row(draw, x, y, max_w, tags, fill=PUB):
    fchip = font(True, 20)
    cx, cy = x, y
    chip_h = 40
    for tag in tags:
        tw = int(draw.textlength(tag, font=fchip)) + 24
        if cx + tw > x + max_w:
            cx = x
            cy += chip_h + 8
        rounded(draw, (cx, cy, cx + tw, cy + chip_h), 20, (22, 36, 56), outline=fill, width=2)
        draw.text((cx + 12, cy + 9), tag, font=fchip, fill=fill)
        cx += tw + 8
    return cy + chip_h + 10

def flow_boxes(draw, x, y, max_w, labels, caption=None):
    n = len(labels)
    gap = 16
    # two-row if many
    f = font(True, 20)
    box_h = 64
    # compute width per box
    usable = max_w
    bw = int((usable - gap * (n - 1)) / n)
    if bw < 140 and n > 3:
        # wrap to 2 rows
        mid = (n + 1) // 2
        h1 = flow_boxes(draw, x, y, max_w, labels[:mid])
        # down arrow center
        arrow_down(draw, x + max_w // 2, y + 64, y + 64 + 28)
        h2 = flow_boxes(draw, x, y + 64 + 30, max_w, labels[mid:])
        return 64 + 30 + h2
    yy = y
    for i, lab in enumerate(labels):
        bx = x + i * (bw + gap)
        rounded(draw, (bx, yy, bx + bw, yy + box_h), 12, BOX, outline=GOLD, width=2)
        lines = wrap(draw, lab, f, bw - 12)
        th = len(lines) * int(f.size * 1.15)
        ty = yy + (box_h - th) // 2
        for j, line in enumerate(lines):
            tw = draw.textlength(line, font=f)
            draw.text((bx + (bw - tw) / 2, ty + j * int(f.size * 1.15)), line, font=f, fill=INK)
        if i < n - 1:
            arrow_right(draw, bx + bw, yy + box_h // 2, bx + bw + gap)
    h = box_h
    if caption:
        h += 8 + textbox(draw, x, yy + box_h + 8, caption, font(False, 20), MUTED, max_w, 1.2)
    return h + 8

def bucket_bars(draw, x, y, max_w, title, rows, source, xmax=None):
    """rows: (label, value_or_None, value_label, color)"""
    f_t = font(True, 22)
    f_l = font(True, 20)
    f_s = font(False, 18)
    row_h = 44
    pad = 14
    inner_h = 36 + len(rows) * row_h + (40 if source else 8)
    rounded(draw, (x - 4, y, x + max_w + 4, y + inner_h), 16, PANEL)
    draw.text((x + pad, y + 8), title, font=f_t, fill=GOLD)
    if xmax is None:
        nums = [r[1] for r in rows if r[1] is not None]
        xmax = max(nums) * 1.15 if nums else 1
    label_w = 280
    bar_x = x + pad + label_w
    bar_w = max_w - 2 * pad - label_w - 8
    yy = y + 40
    for lab, val, vlab, color in rows:
        draw.text((x + pad, yy + 8), lab, font=f_l, fill=INK)
        track = (bar_x, yy + 10, bar_x + bar_w, yy + 30)
        rounded(draw, track, 7, (20, 24, 34), outline=LINE, width=1)
        if val is not None and xmax > 0:
            bw = max(4, int(bar_w * (val / xmax)))
            rounded(draw, (bar_x, yy + 10, bar_x + bw, yy + 30), 7, color)
        draw.text((bar_x + 8, yy + 8), vlab, font=f_l, fill=WHITE)
        yy += row_h
    if source:
        textbox(draw, x + pad, yy, source, f_s, MUTED, max_w - 2 * pad, 1.2)
    return inner_h + 10

def plug_in(draw, x, y, max_w, stages):
    """stages: list of (text, highlight bool)"""
    f = font(True, 22)
    box_h = 52
    gap = 22
    total = len(stages) * box_h + (len(stages) - 1) * gap
    rounded(draw, (x - 4, y, x + max_w + 4, y + total + 54), 16, PANEL)
    draw.text((x + 14, y + 8), "WHERE YOUR ANSWER PLUGS IN   (a blank, not a solution)", font(font(True, 18) and font(True, 18)), fill=BLUE)
    # fix font call
    return _plug(draw, x, y, max_w, stages, box_h, gap)

def _plug(draw, x, y, max_w, stages, box_h=52, gap=22):
    f = font(True, 22)
    draw.text((x + 14, y + 8), "WHERE YOUR ANSWER PLUGS IN    (a blank, not a solution)", font(True and font(True, 18) or font(True, 18)), fill=BLUE)
    # I'll just use font(True, 18)
    return 0  # overwritten below

# rewrite plug more carefully in build loop instead

class Page:
    def __init__(self, path, title, kicker):
        self.path = path
        self.title = title
        self.kicker = kicker
        self.ops = []

    def h(self, t): self.ops.append(("h", t))
    def p(self, t, size=26): self.ops.append(("p", t, size))
    def note(self, t): self.ops.append(("note", t))
    def pub(self, t): self.ops.append(("pub", t))
    def boxes(self, labels, caption=None): self.ops.append(("boxes", labels, caption))
    def bars(self, title, rows, source, xmax=None): self.ops.append(("bars", title, rows, source, xmax))
    def questions(self, items): self.ops.append(("qs", items))
    def examples(self, items): self.ops.append(("ex", items))
    def plugin(self, stages): self.ops.append(("plugin", stages))
    def tags(self, tags): self.ops.append(("tags", tags))
    def record(self, t): self.ops.append(("record", t))
    def footer(self, t): self.ops.append(("footer", t))

    def render(self):
        H = 3200
        im = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(im)
        x, y = 44, 36
        max_w = W - 88
        d.rectangle((0, 0, W, 8), fill=GOLD)
        d.text((x, y), self.kicker, font=font(True, 17), fill=GOLD)
        y += 30
        y += textbox(d, x, y, self.title, font(True, 38), INK, max_w, 1.12) + 8
        y += textbox(d, x, y, "HINT-FREE FOR NEW ANSWERS   ·   PUBLIC primers and examples are NOT yours standing alone   ·   NOT A FILING   ·   PRIVATE, FOR project ONLY", font(True, 16), MUTED, max_w, 1.2) + 6
        y += textbox(d, x, y, "Your own answers carry the inventorship. These cards ask how close we can get and how we can prove it — not only whether a homework bar is met. Public pages only teach how today's public machines work.", font(False, 21), MUTED, max_w, 1.25) + 12

        for op in self.ops:
            kind = op[0]
            if kind == "h":
                y += 4
                y += textbox(d, x, y, op[1], font(True, 24), GOLD, max_w) + 6
            elif kind == "p":
                y += textbox(d, x, y, op[1], font(False, op[2]), INK, max_w, 1.28) + 10
            elif kind == "note":
                y += textbox(d, x, y, op[1], font(False, 22), MUTED, max_w, 1.28) + 10
            elif kind == "pub":
                y += textbox(d, x, y, "PUBLIC  " + op[1], font(True, 22), BLUE, max_w, 1.25) + 8
            elif kind == "boxes":
                y += flow_boxes(d, x, y, max_w, op[1], op[2]) + 8
            elif kind == "bars":
                y += bucket_bars(d, x, y, max_w, op[1], op[2], op[3], op[4]) + 8
            elif kind == "qs":
                pad = 14
                # measure
                qf = font(False, 24)
                hf = font(True, 18)
                lines_h = 36
                wrapped = []
                for i, q in enumerate(op[1], 1):
                    ls = wrap(d, f"{i}.  {q}", qf, max_w - 2 * pad)
                    wrapped.append(ls)
                    lines_h += int(len(ls) * qf.size * 1.28) + 10
                rounded(d, (x - 6, y, x + max_w + 6, y + lines_h), 16, PANEL2, outline=GOLD, width=3)
                d.text((x + pad, y + 10), "REAL QUESTIONS  (ask only — not answers, not methods)", font=hf, fill=GOLD)
                yy = y + 36
                for ls in wrapped:
                    for line in ls:
                        d.text((x + pad, yy), line, font=qf, fill=WHITE)
                        yy += int(qf.size * 1.28)
                    yy += 10
                y += lines_h + 14
            elif kind == "ex":
                pad = 14
                hf = font(True, 18)
                bf = font(False, 23)
                # each item is (title, body)
                blocks = []
                h = 40
                for title, body in op[1]:
                    tlines = wrap(d, "PUBLIC example — " + title, font(True, 22), max_w - 2 * pad)
                    blines = wrap(d, body, bf, max_w - 2 * pad)
                    blocks.append((tlines, blines))
                    h += int(len(tlines) * 26 + len(blines) * 28 + 16)
                rounded(d, (x - 6, y, x + max_w + 6, y + h), 16, PANEL, outline=LINE, width=2)
                d.text((x + pad, y + 10), "PUBLIC EXAMPLES  (prior art, not your answers, not a new solution)", font=hf, fill=BLUE)
                yy = y + 36
                for tlines, blines in blocks:
                    for line in tlines:
                        d.text((x + pad, yy), line, font=font(True, 22), fill=BLUE)
                        yy += 26
                    for line in blines:
                        d.text((x + pad, yy), line, font=bf, fill=INK)
                        yy += 28
                    yy += 12
                y += h + 12
            elif kind == "plugin":
                stages = op[1]
                f = font(True, 22)
                box_h = 50
                gap = 18
                h = 40 + len(stages) * box_h + (len(stages) - 1) * gap + 12
                rounded(d, (x - 6, y, x + max_w + 6, y + h), 16, PANEL, outline=LINE, width=2)
                d.text((x + 14, y + 8), "WHERE YOUR ANSWER PLUGS IN    (a blank — not a solution)", font=font(True, 18), fill=BLUE)
                yy = y + 38
                cx = x + max_w // 2
                for i, (lab, hi) in enumerate(stages):
                    bw = min(max_w - 80, 820)
                    bx = x + (max_w - bw) // 2
                    fill = (64, 52, 22) if hi else BOX
                    outline = GOLD if hi else LINE
                    rounded(d, (bx, yy, bx + bw, yy + box_h), 12, fill, outline=outline, width=3 if hi else 2)
                    lines = wrap(d, lab, f, bw - 16)
                    th = len(lines) * int(f.size * 1.1)
                    ty = yy + (box_h - th) // 2
                    for j, line in enumerate(lines):
                        tw = d.textlength(line, font=f)
                        d.text((bx + (bw - tw) / 2, ty + j * int(f.size * 1.1)), line, font=f, fill=GOLD if hi else INK)
                    if i < len(stages) - 1:
                        arrow_down(d, cx, yy + box_h, yy + box_h + gap)
                    yy += box_h + gap
                y += h + 12
            elif kind == "tags":
                y += textbox(d, x, y, "PUBLIC topic labels only — fields you are allowed to know, not answers:", font(True, 20), BLUE, max_w) + 6
                y = chip_row(d, x, y, max_w, op[1]) + 6
            elif kind == "record":
                pad = 14
                bf = font(False, 22)
                lines = wrap(d, op[1], bf, max_w - 2 * pad)
                h = 36 + int(len(lines) * bf.size * 1.28) + 10
                rounded(d, (x - 6, y, x + max_w + 6, y + h), 16, (40, 36, 22), outline=GOLD, width=2)
                d.text((x + pad, y + 8), "ALREADY ON THE RECORD  (not re-asked as a new question)", font=font(True, 18), fill=GOLD)
                yy = y + 34
                for line in lines:
                    d.text((x + pad, yy), line, font=bf, fill=INK)
                    yy += int(bf.size * 1.28)
                y += h + 12
            elif kind == "footer":
                d.line((x, y, x + max_w, y), fill=LINE, width=2)
                y += 10
                y += textbox(d, x, y, op[1], font(False, 18), MUTED, max_w, 1.28) + 6

        y += 18
        d.rectangle((0, y, W, y + 8), fill=GOLD)
        y += 8
        im = im.crop((0, 0, W, y))
        im.save(self.path, "PNG", optimize=True)
        Path(self.path).chmod(0o600)
        print("WROTE", self.path, im.size)

WRITTEN = " · America/Los_Angeles"
FOOT = (
    "Public pages teach older, published knowledge only. They are not a hint toward a new private solution. "
    "Your private items may be used, but are not shown here. Written " + WRITTEN + ". "
    "Cards produced only. Nothing filed. Inventorship of any bound or method you give: 100% the project."
)


import sys
sys.path.insert(0, "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
from s4b_function_map import check_card_issue
from s4b_softcheck import require_fresh_softcheck, card_allowed

def issue(card_id, path, title, kicker):
    # : fail if no fresh soft check against the updated step-4 master exists
    require_fresh_softcheck()
    allow = card_allowed(card_id)
    if not allow.get("ok"):
        raise SystemExit(f"CARD ISSUE BLOCKED {card_id}: {allow.get('action')} — {allow.get('reason')}")
    chk = check_card_issue(card_id)
    if not chk.get("ok"):
        raise SystemExit(f"CARD ISSUE BLOCKED {card_id}: unapplied functions {chk.get('missing')}")
    print(f"SOFTCHECK {card_id}: {allow.get('action')} — {allow.get('reason')}")
    return Page(path, title, kicker)


# ========== SYL-S1 v4 (best-provable-bound; not a "solve it" card) ==========
p = issue(
    "SYL-S1",
    str(OUT / "v4-03a-SYL-S1-best-provable-bound-primer.png"),
    "How close can we get, and how can we prove it, on a coordinated swarm",
    "SYL-S1  ·  PUBLIC PRIMER  ·  BEST PROVABLE BOUND, NOT A SOLVE-IT CARD",
)
p.p("The homework bar was 99–100% catch at 10, 100, and 1,000 in the worst and mid cases, with false alarms no worse than about 3–4%. These cards no longer ask you to close that bar by invention. They ask: how close can we get on the leftover that remains, and how would we prove that bound honestly, without inventing a catch rate.")
p.p("Known general limit of the locked-in layered containment stack (not a claimed 99–100% close): a genuine owner, insider, or stolen-credential session that also matches registration, names, and other on-record checks, who requests a cataloged allowed action to a valid registered destination, which runs successfully to its trigger in the in-bubble replica so that it is not recognized as harmful, and is then replayed through the real process-world entry points, can still commit the first irreversible outside effect. That residual is already documented. It is not a new puzzle to invent around.")
p.h("PUBLIC idea")
p.boxes(["One account looks ordinary", "Many accounts act together", "A detector looks for joint structure", "False alarms can hurt real users"],
        "A rule that tightens may catch more and also flag more innocents. A rule that loosens does the reverse. The honest ceiling is a proven catch / false-alarm tradeoff, not a free 100%.")
p.p("Public fields you may use as background only: anomaly detection, graph clustering, rate limits, and hypothesis tests. Those standing alone are not your invention. Real-world catch rates stay needs_sim.")
p.tags(["best provable bound", "swarm vs independent", "false alarms", "needs_sim in the real world"])
p.footer(FOOT)
p.render()

p = issue(
    "SYL-S1",
    str(OUT / "v4-03b-SYL-S1-examples-questions.png"),
    "SYL-S1  —  how close can we get, and how can we prove it",
    "SYL-S1  ·  EXAMPLES, QUESTIONS, PLUG-IN  ·  HINT-FREE  ·  BEST PROVABLE BOUND",
)
p.h("Honest scored leftover today (model catch; real-world is needs_sim)")
p.bars("Catch at 1,000 accounts (approx., already scored; do not invent a new number)", [
    ("Worst today", 1, "about 0–1%  (old homework bar was 99–100%)", ORANGE),
    ("Mid today", 2, "about 2%  (old homework bar was 99–100%)", ORANGE),
    ("Old homework bar", 100, "99–100%, FA no worse than ~3–4%", GREEN),
], "At much larger sizes, mid/best in the existing model already sit near the old bar. Small sizes do not. The question now is the best bound we can actually prove.", xmax=100)
p.examples([
    ("Rate limits (PUBLIC)", "A public site may cap how often one account may act. A swarm can stay under each cap and still add up. Tightening the cap catches more and also blocks more ordinary bursts. That tradeoff is part of any honest bound."),
    ("Clustering (PUBLIC)", "Grouping accounts by similar timing or partners can highlight a swarm, and can also cluster friends, families, or a shared office. The false-alarm cost belongs in the proof, not only the catch number."),
])
p.questions([
    "On the leftover that remains after the locked-in stack, what catch and false-alarm numbers can actually be proven at 10, 100, and 1,000 in worst and mid, and what measurement would support them?",
    "If a claimed bound is only a model result, what still has to be simulated or measured in the real world before that bound can be called proven?",
    "How should a proven bound be stated so it does not invent a close of the known general limit, and so it still counts false alarms?",
])
p.plugin([
    ("Ordinary-looking accounts arrive", False),
    ("Joint structure, if any, is measured here", False),
    ("YOUR PROVABLE BOUND plugs in here", True),
    ("Catch vs false alarms, both counted and sourced", False),
])
p.record("Already on the record, not re-asked, and not a claimed 99–100% close of THIS leftover: the Syldrun layered containment security stack, locked in at  as the combination of #127–#136 (permanent bubble, marked lists and partner codes, decompose-and-rebuild, task-specific code, per-device catalog, behavioral fingerprint and step-up, dream-world replica with real-chain replay, kill-switch stamp with marked-code friend/foe, prior registration and archives, and the in-bubble dream). #137 /  persistent non-vanishing hidden shadow-copy riders and a company-assisted lawful response after a human report is also on the record: it is after-the-fact escalation, not first-act prevention, and is stacked with the locked set but not itself locked in. The wrong-destination / unregistered / wrong-name slice is closed if registration and the archives are complete and required before use. The known general limit is the authorized-requester, valid-registered-destination first act described on the primer. A result from 18 Nov 2026, about 99.998%, is the translator / key-mesh plus shielded-volleys match rate, a different leftover, not a catch rate for this swarm card. Residuals stay needs_sim.")
p.footer(FOOT)
p.render()

# ========== SYL-S2 v4 ==========
p = issue(
    "SYL-S2",
    str(OUT / "v4-04a-SYL-S2-best-provable-bound-primer.png"),
    "How close can we get, and how can we prove it, on a split job",
    "SYL-S2  ·  PUBLIC PRIMER  ·  BEST PROVABLE BOUND, NOT A SOLVE-IT CARD",
)
p.p("The homework bar was 99–100% added catch of a job split into ordinary-looking pieces, with false alarms no worse than about 3–4% for a swarm or about 1–3% per item. Today's scored added catch is still 0. These cards no longer ask you to close that bar by invention. They ask: how close can we get on the leftover that remains, and how would we prove that bound honestly, without inventing an added-catch number.")
p.p("The same known general limit applies: if each piece looks like a cataloged allowed action to a valid registered destination, and the joined job is not recognized as harmful in the in-bubble replica, the pieces can still be sent on. That residual is already documented. It is not a new puzzle to invent around.")
p.h("PUBLIC idea")
p.boxes(["One job is split", "Each piece looks ordinary", "A detector tries to reassemble intent", "False alarms if ordinary splits are common"],
        "Public cousins include splitting a download, sharded work, and steganographic-style splitting as a concept only — not a method for harm. Standing alone they are not your invention.")
p.tags(["best provable bound", "split job", "added catch", "false alarms", "needs_sim"])
p.footer(FOOT)
p.render()

p = issue(
    "SYL-S2",
    str(OUT / "v4-04b-SYL-S2-examples-questions.png"),
    "SYL-S2  —  how close can we get, and how can we prove it",
    "SYL-S2  ·  EXAMPLES, QUESTIONS, PLUG-IN  ·  HINT-FREE  ·  BEST PROVABLE BOUND",
)
p.h("Honest scored leftover today")
p.bars("Added catch vs the old homework bar (do not invent a new number)", [
    ("Added catch today", 0, "0  (stacks with SYL-S1; no invented raise)", ORANGE),
    ("Old homework bar", 100, "99–100% added catch, FA no worse than ~3–4% / ~1–3%", GREEN),
], "Zero added catch is the honest scored result today. The question now is the best bound we can actually prove.", xmax=100)
p.examples([
    ("Sharded work (PUBLIC)", "Ordinary systems split a large job across many workers so no one piece looks huge. A detector that flags every split will also flag honest parallel work. The false-alarm cost is part of any honest bound."),
    ("Reassembly from logs (PUBLIC)", "Public security tools sometimes try to join related events after the fact. Join quality depends on shared identifiers, timing, and missing pieces — none of which is a free 100% catch."),
])
p.questions([
    "On the leftover that remains after the locked-in stack, what added catch and false-alarm numbers can actually be proven, and what measurement would support them?",
    "If a claimed added-catch bound is only a model result, what still has to be simulated or measured before that bound can be called proven?",
    "How should a proven bound be stated so it does not invent a close of the known general limit, and so it still counts false alarms on honest splits?",
])
p.plugin([
    ("Split, ordinary-looking pieces arrive", False),
    ("Any joint signature is measured here", False),
    ("YOUR PROVABLE BOUND plugs in here", True),
    ("Added catch vs false alarms, both counted and sourced", False),
])
p.record("Already on the record, not re-asked, and not a claimed 99–100% close of THIS leftover: the Syldrun layered containment security stack, locked in at  as the combination of #127–#136. #137 /  persistent non-vanishing hidden shadow-copy riders and a company-assisted lawful response after a human report is also on the record: it is after-the-fact escalation, not first-act prevention, and is stacked with the locked set but not itself locked in. Split pieces recognized as harmful in the in-bubble dream can be held; pieces that look like a valid registered-destination act can still be sent on. Force-assemble added catch in the adopted model stayed 0 when the join looks ordinary. The about 99.998% figure from 18 Nov 2026 is the translator / DMZ match rate, a different leftover, not added catch of a split job. Residuals stay needs_sim.")
p.footer(FOOT)
p.render()

print("ALL v4 SYL CARDS DONE")
