#!/usr/bin/env python3
"""/ v2 teaching cards. PUBLIC primers and examples. No new-solution hints."""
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
    words = text.split
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip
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
        y += textbox(d, x, y, "Your own answers carry the inventorship. Once you solve it, that solution is fully yours. Public pages only teach how today's public machines work.", font(False, 21), MUTED, max_w, 1.25) + 12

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
    "Cards produced only. Nothing filed. Inventorship of any solution you give: 100% the project."
)


import sys
sys.path.insert(0, "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
from s4b_function_map import check_card_issue
from s4b_softcheck import require_fresh_softcheck, card_allowed

def issue(card_id, path, title, kicker):
    # : fail if no fresh soft check against the updated step-4 master exists
    require_fresh_softcheck
    allow = card_allowed(card_id)
    if not allow.get("ok"):
        raise SystemExit(f"CARD ISSUE BLOCKED {card_id}: {allow.get('action')} — {allow.get('reason')}")
    chk = check_card_issue(card_id)
    if not chk.get("ok"):
        raise SystemExit(f"CARD ISSUE BLOCKED {card_id}: unapplied functions {chk.get('missing')}")
    print(f"SOFTCHECK {card_id}: {allow.get('action')} — {allow.get('reason')}")
    return Page(path, title, kicker)

# ========== CARD 2 ==========
p = issue(
    "CARD2",
    str(OUT / "v3-01a-CARD2-physics-ceiling-primer.png"),
    "How a store hands out a bit — and what actually caps the rate",
    "CARD 2  ·  PUBLIC PRIMER  ·  PHYSICS CEILING, NOT ONLY TODAY'S HOMEWORK BAR",
)
p.p("A store is a place that keeps bits and later hands them out. Today's homework bar for this leftover is 2.8. That is a comparison number, not the laws of physics. The real ceiling is whatever a measured energy per useful unique bit, plus the path that carries it, will allow.")
p.h("Where the energy goes (PUBLIC)")
p.boxes(["Store holds a bit", "Energy to read / move it", "Path to the processor", "Useful unique bit out"],
        "If every outgoing bit is needed, you still pay the store and the path. Metering does not erase that cost.")
p.p("Published figures, not a private recipe: Horowitz (ISSCC 2014) broke a digital operation into memory access, wires, and logic, with memory and wires often dominating. O'Connor and Chatterjee (MICRO 2017) reported about 3.97 pJ/bit for an HBM2 access (about 2.24 move, 1.21 activation, 0.30 I/O). On-chip wires are often cited around 100–200 fJ/bit/mm (ITRS / DOE Exascale as cited by Chiang 2011).")
p.p("Light does not sit still. A beam in empty space is gone at the speed of light. A public optical store has to hold the state in a medium, a cavity or loop (with loss and usually re-amplification), or a delay line whose stored bits equal data rate times delay. Source and detector energy, conversion loss, crosstalk, and the diffraction limit on how small a hole or pixel can be all count.")
p.tags(["energy per bit", "store + path", "optical delay / cavity (PUBLIC)", "diffraction limit (PUBLIC)", "no free lunch"])
p.footer(FOOT)
p.render

p = issue(
    "CARD2",
    str(OUT / "v3-01b-CARD2-examples-questions.png"),
    "Card 2 leftover — public examples, questions, and a blank",
    "CARD 2  ·  EXAMPLES, QUESTIONS, PLUG-IN  ·  HINT-FREE FOR NEW ANSWERS",
)
p.h("Today's leftover (already scored; not raised by later ideas in the adopted model)")
p.bars("Tough-case doors vs the 2.8 homework bar", [
    ("Path result (today)", 1.167, "1.167  — still the result", ORANGE),
    ("Connection door", 1.198, "1.198  (~1.258 generous)", GOLD),
    ("Energy-budget door", 1.875, "1.875  if connections suffice", GOLD),
    ("Homework bar", 2.8, "2.8  — not the physical ceiling", GREEN),
], "Getting to 1.198, 1.258, or 1.875 is not max. A real close needs the result to reach or pass 2.8, and the true ceiling is measured energy per useful unique bit.", xmax=3.2)
p.examples([
    ("HBM2 energy split (PUBLIC)", "O'Connor and Chatterjee, MICRO 2017: most of an HBM2 bit's energy is in moving and activating it, not only the I/O pin. A lower bill needs a measured cut in those parts, not a hope."),
    ("Delay-line memory (PUBLIC)", "A delay line stores bits only for as long as the wave is still travelling: bits stored = data rate × delay. A longer line holds more bits and also costs more length, loss, and dispersion."),
    ("Clock gating vs leaving a clock running (PUBLIC)", "Gating a clock off cuts clock-tree activity; leaving it on burns leakage plus clock-tree power as heat. That heat is not a stored battery you can later spend. Other useful work in that time is a net win only if it would have cost more elsewhere, after heat and wake-up delay are counted."),
])
p.questions([
    "After a needed bit is already being moved, what would have to be true of the energy spent in the store and on the way out for the useful unique rate to rise, and how would you measure that without assuming a free cut?",
    "Light does not sit still. If you try to keep a bit in light, what holding method are you actually using (a medium, a loop, a delay, a latch), and which energies and losses must be counted?",
    "If a loop or cavity re-amplifies circulating light, how is that different from a refresh, and when would a true hold (no refresh) still cost energy to write or convert?",
    "For a delay line, bits stored equal data rate times delay. What happens to length, loss, and timing accuracy as you try to hold more bits?",
    "The homework bar is 2.8. The physical ceiling is whatever a measured energy per useful unique bit allows. How would you tell those two apart?",
])
p.plugin([
    ("Needed unique bits leave the store", False),
    ("Your holding method, energy, and losses are counted here", False),
    ("YOUR IDEA plugs in here", True),
    ("Useful unique bits on the path, at a measured energy per bit", False),
])
p.record("Already on the record, not re-asked as a new question, and not a claimed close: Syldrun may manage tokens and can be turned on only when that pays (adaptive on/off is yours). Materials may be redesigned softer or harder, conductive or insulating, heat-resistant and power-efficient, and may stretch, expand, breathe, or tighten, applied to all things directly and conceptually. Instead of clock-gating off, units may be left on (or some on) for other useful tasks; idle-on power is leakage plus clock-tree heat, not stored energy. Instead of tiny cells, the store may be reinvented like a prism or camera with light, pixels, and colors, with optional tiny pinholes (walls, webs, veins, trees, tubes), space empty or filled. Light may bounce on paths set by complex math, use a hold rather than a DRAM-like fade, travel short and long split channels so things arrive at different times, and combine with the tree ideas. Light catchers may pool, cycle in a ring or loop, spiral, or screw to keep light moving until needed, or convert light into another form (and the reverse), at the entry, exit, middle, or combos, in any size or shape. Each conversion's loss counts (two conversions compound); loop loss and re-amplification count; the best placement is needs_sim. In the adopted model these were tested alone and together and did not move 1.875 or the 1.167 result. Residuals stay needs_sim.")
p.footer(FOOT)
p.render

# ========== CARD 1 ==========
p = issue(
    "CARD1",
    str(OUT / "v3-02a-CARD1-physics-ceiling-primer.png"),
    "What limits a data path — wires, heat, power, and the store door",
    "CARD 1  ·  PUBLIC PRIMER  ·  PHYSICS CEILING, NOT ONLY TODAY'S HOMEWORK BAR",
)
p.p("A path carries bits from a store to where they are used. Today's homework leftovers are mid 5.000 and best 21.238. Those are comparison bars, not the laws of physics. The real ceiling is the measured path power and heat, and it can never exceed what the store can honestly hand out.")
p.h("PUBLIC limits on a path")
p.boxes(["Link / wire loss", "Distance and pitch", "Heat that must be removed", "Power that can be delivered", "Store-feed door"],
        "More lanes or colors help only if power, heat, and the store can support them. Software control can improve use of a limit; it cannot walk past the limit.")
p.p("Published figures: on-chip wires often 100–200 fJ/bit/mm; Horowitz ISSCC 2014 on why wires and memory dominate; a metal's electrical and thermal conductivity often rise together (Wiedemann–Franz). Soft or stretchy bodies often conduct heat less well than hard metals or some ceramics, and they can fatigue. A path that 'expands' under load still has to dump its heat.")
p.tags(["link power", "heat removal", "store-feed door", "Wiedemann–Franz (PUBLIC)", "no over-unity"])
p.footer(FOOT)
p.render

p = issue(
    "CARD1",
    str(OUT / "v3-02b-CARD1-examples-questions.png"),
    "Card 1 leftover — public examples, questions, and a blank",
    "CARD 1  ·  EXAMPLES, QUESTIONS, PLUG-IN  ·  HINT-FREE FOR NEW ANSWERS",
)
p.h("Today's leftover (already scored; later ideas did not move these headlines in the adopted model)")
p.bars("The-only path result vs today's doors", [
    ("Tough result", 1.167, "1.167  vs door 1.198", ORANGE),
    ("Mid result", 4.888, "4.888  vs door 5.000", GOLD),
    ("Best result", 18.476, "18.476  vs door 21.238", GOLD),
], "All-ideas mid already sits at the 5.000 door; all-ideas best is about 20.993 vs 21.238. Clearing a door is not automatically the physical maximum.", xmax=24)
p.examples([
    ("Wire energy vs length (PUBLIC)", "A longer or narrower on-chip wire generally costs more energy per bit (often cited 100–200 fJ/bit/mm). Shortening or widening can help, and also changes area, crosstalk, and heat."),
    ("Heat and conductivity (PUBLIC)", "In metals, electrical and thermal conductivity often rise together. An electrical insulator can still be a good or poor heat path depending on the class (public examples include diamond and some ceramics)."),
    ("Utilization vs a hard cap (PUBLIC)", "A scheduler can keep a path busier, closer to its physical cap. It cannot make the cap itself larger without a measured change in power, heat, or the store door."),
])
p.questions([
    "On a path already limited by link power, what measured change in energy per bit, heat, or usable power would be needed to raise the sustained unique rate, and how would you tell a real change from a burst?",
    "If materials are made softer, harder, more or less conductive, or able to stretch or tighten, which tradeoffs (including wear and the energy to actuate) would you measure before claiming a better path?",
    "Idle hardware left clocked adds leakage and clock-tree heat. When would useful other work in that time help this path, and when would it steal from the same heat or power budget?",
    "The mid and best homework bars are 5.000 and 21.238. How would you describe the true physical ceiling without treating those bars as the laws of nature?",
])
p.plugin([
    ("Bits leave the store at its honest door", False),
    ("Path power, heat, and materials are counted here", False),
    ("YOUR IDEA plugs in here", True),
    ("Sustained unique bits at the far end", False),
])
p.record("Already on the record, not re-asked, and not a claimed close: your road and cooling ideas, Syldrun management including adaptive on/off, materials redesign and stretch/expand/breathe/tighten applied to all things, idle-on backfill vs gating, and the optical/pixel store with bounce, hold, short-long timing, trees, light catchers, and converters at entry, exit, or middle. In the adopted model the headlines above did not move. Residuals stay needs_sim.")
p.footer(FOOT)
p.render

# ========== SYL-S1 ==========
p = issue(
    "SYL-S1",
    str(OUT / "v3-03a-SYL-S1-physics-ceiling-primer.png"),
    "How a coordinated swarm can look normal one account at a time",
    "SYL-S1  ·  PUBLIC PRIMER  ·  PHYSICS / DETECTION CEILING, NOT ONLY TODAY'S BAR",
)
p.p("The leftover is catching a coordinated swarm at small sizes (especially around 1,000 accounts and below) at 99–100% in the worst and mid cases, without making false alarms worse than about 3–4%. Today's scored rows at small size are far under that bar. The real ceiling is not the homework percentage itself. It is how much joint structure you can actually see without punishing ordinary independent users.")
p.h("PUBLIC idea")
p.boxes(["One account looks ordinary", "Many accounts act together", "A detector looks for joint structure", "False alarms can hurt real users"],
        "A rule that tightens may catch more and also flag more innocents. A rule that loosens does the reverse. The tradeoff is the ceiling, not a free 100%.")
p.p("Public fields you may use as background only: anomaly detection, graph clustering, rate limits, and hypothesis tests. Those standing alone are not your invention. Real-world catch rates stay needs_sim.")
p.tags(["swarm vs independent", "false alarms", "tighten / loosen a rule", "needs_sim in the real world"])
p.footer(FOOT)
p.render

p = issue(
    "SYL-S1",
    str(OUT / "v3-03b-SYL-S1-examples-questions.png"),
    "SYL-S1 leftover — public examples, questions, and a blank",
    "SYL-S1  ·  EXAMPLES, QUESTIONS, PLUG-IN  ·  HINT-FREE FOR NEW ANSWERS",
)
p.h("Today's leftover (model catch; real-world is needs_sim)")
p.bars("Catch at 1,000 accounts (approx., already scored)", [
    ("Worst today", 1, "about 0–1%  (bar is 99–100%)", ORANGE),
    ("Mid today", 2, "about 2%  (bar is 99–100%)", ORANGE),
    ("Homework bar", 100, "99–100%, FA no worse than ~3–4%", GREEN),
], "At much larger sizes, mid/best in the existing model already sit near the bar. Small sizes do not. Do not invent a new catch number.", xmax=100)
p.examples([
    ("Rate limits (PUBLIC)", "A public site may cap how often one account may act. A swarm can stay under each cap and still add up. Tightening the cap catches more and also blocks more ordinary bursts."),
    ("Clustering (PUBLIC)", "Grouping accounts by similar timing or partners can highlight a swarm, and can also cluster friends, families, or a shared office. The false-alarm cost is part of the ceiling."),
])
p.questions([
    "At a small number of accounts, what joint structure would still be visible after each account looks ordinary, and how would you measure it without inventing a catch rate?",
    "If a control layer tightens or loosens its rules under load, how do you count extra catches against extra false alarms, including the controller's own cost?",
    "The homework bar is 99–100% at 10, 100, and 1,000 in worst and mid, with false alarms no worse than about 3–4%. What would a true detection ceiling look like in the real world, where those exact percentages are not guaranteed?",
])
p.plugin([
    ("Ordinary-looking accounts arrive", False),
    ("Joint structure, if any, is measured here", False),
    ("YOUR IDEA plugs in here", True),
    ("Catch vs false alarms, both counted", False),
])
p.record("Already on the record, not re-asked, and not a claimed close of THIS leftover: Syldrun management, adjustment, tiers, and rules that can loosen or tighten; materials and stretch ideas applied conceptually; idle-on backfill as a control choice. A result you already have from 18 Nov 2026, about 99.998%, is the translator / key-mesh plus shielded-volleys match rate (and related layered-check and DMZ tests). That is a different leftover. It is yours, and it is not a catch rate for this swarm card. In the adopted swarm model the small-size catch leftover did not move. Residuals stay needs_sim.")
p.footer(FOOT)
p.render

# ========== SYL-S2 ==========
p = issue(
    "SYL-S2",
    str(OUT / "v3-04a-SYL-S2-physics-ceiling-primer.png"),
    "A bad job split into ordinary-looking pieces",
    "SYL-S2  ·  PUBLIC PRIMER  ·  PHYSICS / DETECTION CEILING, NOT ONLY TODAY'S BAR",
)
p.p("The leftover is added catch of a job that has been split into pieces that each look ordinary. Today's scored added catch is 0 against a 99–100% bar, with false alarms no worse than about 3–4% for a swarm or about 1–3% per item. The real ceiling is whether split pieces still share a measurable joint signature, not the homework percentage alone.")
p.h("PUBLIC idea")
p.boxes(["One job is split", "Each piece looks ordinary", "A detector tries to reassemble intent", "False alarms if ordinary splits are common"],
        "Public cousins include splitting a download, sharded work, and steganographic-style splitting as a concept only — not a method for harm. Standing alone they are not your invention.")
p.tags(["split job", "reassembly", "added catch", "false alarms", "needs_sim"])
p.footer(FOOT)
p.render

p = issue(
    "SYL-S2",
    str(OUT / "v3-04b-SYL-S2-examples-questions.png"),
    "SYL-S2 leftover — public examples, questions, and a blank",
    "SYL-S2  ·  EXAMPLES, QUESTIONS, PLUG-IN  ·  HINT-FREE FOR NEW ANSWERS",
)
p.h("Today's leftover (already scored)")
p.bars("Added catch vs the homework bar", [
    ("Added catch today", 0, "0  (stacks with SYL-S1; no invented raise)", ORANGE),
    ("Homework bar", 100, "99–100% added catch, FA no worse than ~3–4% / ~1–3%", GREEN),
], "Zero added catch is the honest scored result today. Do not invent a new number.", xmax=100)
p.examples([
    ("Sharded work (PUBLIC)", "Ordinary systems split a large job across many workers so no one piece looks huge. A detector that flags every split will also flag honest parallel work. The false-alarm cost is part of the ceiling."),
    ("Reassembly from logs (PUBLIC)", "Public security tools sometimes try to join related events after the fact. Join quality depends on shared identifiers, timing, and missing pieces — none of which is a free 100% catch."),
])
p.questions([
    "If each piece is ordinary, what shared property would still tie them to one job, and how would you measure added catch without also raising false alarms on honest splits?",
    "When a controller tightens or loosens rules, or turns work on or off, how should that change added catch and false alarms, including the controller's own cost?",
    "The homework bar is 99–100% added catch. What would a true ceiling look like if some honest work is also split?",
])
p.plugin([
    ("Split, ordinary-looking pieces arrive", False),
    ("Any joint signature is measured here", False),
    ("YOUR IDEA plugs in here", True),
    ("Added catch vs false alarms, both counted", False),
])
p.record("Already on the record, not re-asked, and not a claimed close of THIS leftover: Syldrun management and rules that can loosen or tighten; materials and stretch ideas applied conceptually; idle-on vs gating as a control choice. The about 99.998% figure from 18 Nov 2026 is the translator / DMZ match rate, a different leftover, not added catch of a split job. In the adopted model added catch stayed 0. Residuals stay needs_sim.")
p.footer(FOOT)
p.render

print("ALL CARDS DONE")
