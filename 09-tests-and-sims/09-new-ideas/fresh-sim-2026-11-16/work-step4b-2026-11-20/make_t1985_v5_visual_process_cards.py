#!/usr/bin/env python3
""" v5 remaining max-theory-best cards with visual process examples.

Leftover idea cards (CARD1, CARD2, SYL-S1, SYL-S2) are hint-free for new answers.
Teaching/theory cards (known limit, after-the-fact stack) are clear and concrete.
No invented ev numbers. Nothing filed.
"""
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
CATCH = (24, 48, 40)
LIMIT = (52, 32, 32)
STEP = (36, 32, 58)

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

def textbox(draw, x, y, text, fnt, fill, max_w, leading=1.28):
    lines = wrap(draw, text, fnt, max_w)
    h = 0
    for line in lines:
        draw.text((x, y + h), line, font=fnt, fill=fill)
        h += int(fnt.size * leading)
    return h

def measure(draw, text, fnt, max_w, leading=1.28):
    lines = wrap(draw, text, fnt, max_w)
    return len(lines) * int(fnt.size * leading), lines

def rounded(draw, box, r, fill, outline=None, width=2):
    draw.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

def arrow_right(draw, x1, y, x2, color=GOLD, w=3):
    if x2 - x1 < 14:
        return
    draw.line((x1, y, x2 - 8, y), fill=color, width=w)
    draw.polygon([(x2, y), (x2 - 12, y - 7), (x2 - 12, y + 7)], fill=color)

def arrow_down(draw, x, y1, y2, color=GOLD, w=3):
    draw.line((x, y1, x, y2 - 8), fill=color, width=w)
    draw.polygon([(x, y2), (x - 7, y2 - 12), (x + 7, y2 - 12)], fill=color)

def footer(draw, y, page):
    f = font(False, 16)
    draw.line((48, y, W - 48, y), fill=LINE, width=1)
    draw.text((48, y + 12), "Private. For project only. Not a filing.  v5 visual-process cards.", font=f, fill=MUTED)
    draw.text((48, y + 32), f"Inventorship of any new answer: 100% the project  ·  {page}", font=f, fill=MUTED)
    return y + 70

class Page:
    def __init__(self, path, kicker, title, subtitle, page):
        self.path = path
        self.page = page
        self.img = Image.new("RGB", (W, 4200), BG)
        self.d = ImageDraw.Draw(self.img)
        self.x = 48
        self.max_w = W - 96
        self.y = 40
        self.y += textbox(self.d, self.x, self.y, kicker, font(True, 16), GOLD, self.max_w, 1.2) + 6
        self.y += textbox(self.d, self.x, self.y, title, font(True, 34), INK, self.max_w, 1.15) + 6
        self.y += textbox(self.d, self.x, self.y, subtitle, font(False, 20, italic=True), MUTED, self.max_w, 1.25) + 16

    def p(self, text, size=21, color=INK, leading=1.28):
        self.y += textbox(self.d, self.x, self.y, text, font(False, size), color, self.max_w, leading) + 10

    def h(self, text, size=22, color=INK):
        self.y += 4
        self.y += textbox(self.d, self.x, self.y, text, font(True, size), color, self.max_w, 1.2) + 8

    def panel(self, title, body, outline=GOLD, fill=PANEL, title_color=GOLD, fsize=20):
        f_t, f_b = font(True, 16), font(False, fsize)
        bh, _ = measure(self.d, body, f_b, self.max_w - 40, 1.28)
        h = bh + 52
        rounded(self.d, (self.x, self.y, self.x + self.max_w, self.y + h), 14, fill, outline=outline, width=2)
        self.d.text((self.x + 18, self.y + 12), title, font=f_t, fill=title_color)
        textbox(self.d, self.x + 18, self.y + 34, body, f_b, INK, self.max_w - 40, 1.28)
        self.y += h + 12

    def steps_row(self, steps, box_h=108):
        """steps: list of (num, title, body). One row, wrapping to two if needed."""
        n = len(steps)
        gap = 12
        if n > 4:
            mid = (n + 1) // 2
            h1 = self._steps_row(steps[:mid], box_h)
            arrow_down(self.d, self.x + self.max_w // 2, self.y, self.y + 22)
            self.y += 26
            self._steps_row(steps[mid:], box_h)
            return
        self._steps_row(steps, box_h)

    def _steps_row(self, steps, box_h=108):
        n = len(steps)
        gap = 12
        bw = int((self.max_w - gap * (n - 1)) / n)
        f_n, f_t, f_b = font(True, 18), font(True, 15), font(False, 14)
        yy = self.y
        for i, (num, title, body) in enumerate(steps):
            bx = self.x + i * (bw + gap)
            rounded(self.d, (bx, yy, bx + bw, yy + box_h), 12, STEP, outline=GOLD, width=2)
            self.d.text((bx + 10, yy + 8), str(num), font=f_n, fill=GOLD)
            # title may wrap
            tlines = wrap(self.d, title, f_t, bw - 20)
            ty = yy + 30
            for j, line in enumerate(tlines[:2]):
                self.d.text((bx + 10, ty + j * 18), line, font=f_t, fill=INK)
            by = ty + len(tlines[:2]) * 18 + 2
            blines = wrap(self.d, body, f_b, bw - 20)
            for j, line in enumerate(blines[:3]):
                self.d.text((bx + 10, by + j * 16), line, font=f_b, fill=MUTED)
            if i < n - 1:
                arrow_right(self.d, bx + bw, yy + box_h // 2, bx + bw + gap)
        self.y = yy + box_h + 12
        return box_h

    def two_col(self, left_title, left_body, right_title, right_body, lfill=CATCH, rfill=LIMIT, lout=GREEN, rout=ORANGE):
        gap = 14
        col_w = (self.max_w - gap) // 2
        f_t, f_b = font(True, 16), font(False, 18)
        lh, _ = measure(self.d, left_body, f_b, col_w - 28, 1.28)
        rh, _ = measure(self.d, right_body, f_b, col_w - 28, 1.28)
        h = max(lh, rh) + 50
        rounded(self.d, (self.x, self.y, self.x + col_w, self.y + h), 12, lfill, outline=lout, width=2)
        rounded(self.d, (self.x + col_w + gap, self.y, self.x + self.max_w, self.y + h), 12, rfill, outline=rout, width=2)
        self.d.text((self.x + 14, self.y + 10), left_title, font=f_t, fill=lout)
        self.d.text((self.x + col_w + gap + 14, self.y + 10), right_title, font=f_t, fill=rout)
        textbox(self.d, self.x + 14, self.y + 32, left_body, f_b, INK, col_w - 28, 1.28)
        textbox(self.d, self.x + col_w + gap + 14, self.y + 32, right_body, f_b, INK, col_w - 28, 1.28)
        self.y += h + 12

    def bars(self, rows):
        """rows: (label, frac 0-1, value_label, color)"""
        f_l, f_v = font(True, 17), font(True, 17)
        bar_x = self.x + 260
        bar_w = self.max_w - 260 - 8
        for label, frac, value, color in rows:
            rounded(self.d, (self.x, self.y, self.x + self.max_w, self.y + 36), 8, PANEL, outline=LINE, width=1)
            self.d.text((self.x + 12, self.y + 8), label, font=f_l, fill=INK)
            inner = max(8, int(bar_w * min(max(frac, 0), 1)))
            rounded(self.d, (bar_x, self.y + 8, bar_x + inner, self.y + 28), 6, color)
            tw = self.d.textlength(value, font=f_v)
            self.d.text((self.x + self.max_w - 12 - tw, self.y + 8), value, font=f_v, fill=color)
            self.y += 42
        self.y += 4

    def save(self):
        self.y += 4
        self.y = footer(self.d, self.y, self.page)
        H = self.y + 16
        final = self.img.crop((0, 0, W, H))
        final.save(self.path, "PNG")
        Path(self.path).chmod(0o600)
        return self.path, final.size

def card2:
    p = Page(
        str(OUT / "v5-01-CARD2-visual-process.png"),
        "CARD 2  ·  OPEN LEFTOVER  ·  HINT-FREE FOR NEW ANSWERS  ·  VISUAL PROCESS",
        "How a store hands out a bit",
        "The leftover is a physics-door problem. 2.8 is a homework bar, not the law of physics. No new invented numbers.",
        "1 of 6",
    )
    p.p("A store is like a warehouse of bits. To use a bit, the store has to hand it out through a door, send it down a path, and pay energy for the move. Today's adopted tough result is 1.167. That is path-capped. Two doors sit in front of the 2.8 bar: the store-feed door (1.198, or 1.258 if already-modeled extra access is counted) and the energy door (1.875). Nothing filed.")
    p.h("Visual process — one bit leaving the store")
    p.steps_row([
        ("1", "Store", "Bits wait in the warehouse."),
        ("2", "Feed door", "The dock hands them out. Door 1.198 / 1.258."),
        ("3", "Path", "They travel. Today's tough result 1.167 is capped here."),
        ("4", "Energy", "The move must be paid for. Energy door 1.875."),
        ("5", "2.8 bar", "A homework target, past both doors. Not a physical proof."),
    ], box_h=124)
    p.h("Honest leftover (adopted, unchanged)")
    # 2.8 is the scale max for the bars
    p.bars([
        ("Tough result (path-capped)", 1.167 / 2.8, "1.167", ORANGE),
        ("Store-feed door", 1.198 / 2.8, "1.198", GOLD),
        ("Generous feed door", 1.258 / 2.8, "1.258", GOLD),
        ("Energy door", 1.875 / 2.8, "1.875", BLUE),
        ("Homework bar", 1.0, "2.8", MUTED),
    ])
    p.panel(
        "PUBLIC EXAMPLE, NOT A HINT",
        "Think of a loading dock. You can add better carts, better packing, or better scheduling. If the dock itself is the door, you do not beat the dock. If the trucks also have a fuel limit, that is a second door. Software control can raise utilization toward those limits; it cannot exceed the store-feed door or the path limits. No invented TB/s.",
        outline=BLUE,
        fill=PANEL2,
        title_color=BLUE,
    )
    p.panel(
        "ALREADY ON THE RECORD — NOT RE-ASKED",
        "The store, warehouse, vehicle, reuse, recapture, pixel-store, cooling, converter, and Syldrun-control answers were tested on this leftover. Headlines are unchanged. needs_sim items stay in the run and are not dropped. This card does not ask those again, and it does not hint a new device.",
        outline=LINE,
    )
    p.p("If you have a new idea, in your own words, it stays yours. The question is still: what, if anything, honestly moves this leftover, and how would we prove it — without inventing a number.", size=19, color=MUTED)
    return p.save

def card1:
    p = Page(
        str(OUT / "v5-02-CARD1-visual-process.png"),
        "CARD 1  ·  OPEN LEFTOVER  ·  HINT-FREE FOR NEW ANSWERS  ·  VISUAL PROCESS",
        "What limits a data path",
        "Wires, heat, power, and the store door. 5.000 and 21.238 are homework bars, not the laws of physics. The-only leftovers remain.",
        "2 of 6",
    )
    p.p("Card 1 is the path leftover when only the already-scored ideas are counted. A bit still has to travel a real path: it costs energy, makes heat, and at some point must be fed from a store. Today's adopted results sit just short of today's doors in all three cases.")
    p.h("Visual process — one bit on the path")
    p.steps_row([
        ("1", "Start", "Work is ready to move."),
        ("2", "Path", "Wires, links, or light. Heat and power count here."),
        ("3", "Store door", "If the path needs a new bit, the store must feed it."),
        ("4", "Arrive", "Useful work only after the bit gets there."),
    ], box_h=116)
    p.h("Honest leftover — three cases (adopted, unchanged)")
    p.bars([
        ("Tough  1.167  vs door 1.198", 1.167 / 1.198, "1.167 / 1.198", ORANGE),
        ("Mid  4.888  vs door 5.000", 4.888 / 5.000, "4.888 / 5.000", GOLD),
        ("Best  18.476  vs door 21.238", 18.476 / 21.238, "18.476 / 21.238", BLUE),
    ])
    p.panel(
        "PUBLIC EXAMPLE, NOT A HINT",
        "Think of three roads: a jammed city street (tough), a normal highway (mid), and a wide open freeway (best). Each road still has a posted limit from heat, power, or the on-ramp from the warehouse. Coming close to the posted limit is not the same as clearing it. Clearing it needs a real change that can be proved, not an invented number.",
        outline=BLUE,
        fill=PANEL2,
        title_color=BLUE,
    )
    p.panel(
        "ALREADY ON THE RECORD — NOT RE-ASKED",
        "The path, cooling, store, recapture, and Syldrun-control answers were tested. Headlines are unchanged. This card does not re-ask those answers and does not hint a new device. If you have a new idea, in your own words, it stays yours.",
        outline=LINE,
    )
    return p.save

def syl_s1:
    p = Page(
        str(OUT / "v5-03-SYL-S1-visual-process.png"),
        "SYL-S1  ·  OPEN LEFTOVER  ·  HINT-FREE FOR NEW ANSWERS  ·  VISUAL PROCESS",
        "A coordinated swarm that looks ordinary",
        "How close can we get, and how can we prove it? Not “solve it.” The 99.9983% figure is a different leftover (translator match), not this catch rate.",
        "3 of 6",
    )
    p.p("SYL-S1 is a swarm of many accounts. Each one, by itself, can look like a normal allowed use. The homework bar was 99–100% catch at 10, 100, and 1,000 accounts, worst and mid, with false alarms no worse than about 3–4%. Adopted small-size results stay far below that, especially at 1,000. Real-world catch is needs_sim. No invented catch rate.")
    p.h("Visual process — one coordinated swarm")
    p.steps_row([
        ("1", "10 accounts", "Each looks like a normal login or request."),
        ("2", "100 accounts", "Still ordinary one-by-one. Coordination is the threat."),
        ("3", "1,000 accounts", "The hard size. Today's adopted leftover is especially weak here."),
        ("4", "First act", "If a request looks allowed and registered, it can still land."),
    ], box_h=124)
    p.two_col(
        "WHAT the STACK CAN CATCH",
        "Fakes, malformed or hidden extras, unregistered destinations, wrong names, breakout, and many stolen-credential cases that fail the fingerprint. Wrong-destination is conditionally closed if registration is complete and required.",
        "WHAT REMAINS (KNOWN LIMIT)",
        "An authorized requester — genuine owner, insider, or a session that already matched — asking for a cataloged allowed action to a valid registered destination. The first irreversible act can still happen.",
    )
    p.panel(
        "ALREADY ON THE RECORD — NOT RE-ASKED",
        "The locked #127–#136 containment stack, plus #137 shadow riders, #141 reverse-time retrieval, #142 re-entry keys, and #143 camouflaged clone bubbles, are on the record. #137–#143 are after-the-fact. They do not prevent the first act. This card does not re-ask those answers and does not hint a new first-act close.",
        outline=LINE,
    )
    p.p("If you give a bound or a proof method, in your own words, it stays yours. The question is how close we can get, and how we can prove it.", size=19, color=MUTED)
    return p.save

def syl_s2:
    p = Page(
        str(OUT / "v5-04-SYL-S2-visual-process.png"),
        "SYL-S2  ·  OPEN LEFTOVER  ·  HINT-FREE FOR NEW ANSWERS  ·  VISUAL PROCESS",
        "A job split into ordinary-looking pieces",
        "Added first-act catch is still 0 when the join looks ordinary. How close can we get, and how can we prove it?",
        "4 of 6",
    )
    p.p("SYL-S2 is one job broken into pieces that each look allowed. The homework bar was 99–100% added catch, with false alarms no worse than about 3–4% for a swarm or about 1–3% per item. Adopted added first-act catch is still 0 when the assembled job looks like an ordinary allowed act. No invented catch rate.")
    p.h("Visual process — one split job")
    p.steps_row([
        ("1", "One job", "A harmful goal is split up."),
        ("2", "Piece A", "Looks like an allowed, ordinary request."),
        ("3", "Piece B", "Also looks ordinary, on its own."),
        ("4", "Piece C", "Same. Nothing malformed has to show."),
        ("5", "The join", "If the put-together job still looks allowed and registered, it can be sent on. Added catch: 0."),
    ], box_h=128)
    p.two_col(
        "WHAT CAN BE HELD",
        "Split pieces that are recognized as harmful in the in-bubble dream can be held. Hidden or malformed extras can be stripped by the rebuild stack.",
        "WHAT STILL GETS THROUGH",
        "Pieces that look like a valid registered-destination act can still be sent on. Force-assemble still added 0 catch when the join looks ordinary.",
    )
    p.panel(
        "ALREADY ON THE RECORD — NOT RE-ASKED",
        "The locked #127–#136 stack and later #137–#143 are on the record. After-the-fact riders, reverse-time retrieval, keys, and camouflaged clones can help later. They do not add first-act catch. This card does not re-ask those answers and does not hint a new first-act close.",
        outline=LINE,
    )
    p.p("If you give a bound or a proof method, in your own words, it stays yours.", size=19, color=MUTED)
    return p.save

def known_limit:
    p = Page(
        str(OUT / "v5-05-KNOWN-LIMIT-visual-process.png"),
        "TEACHING CARD  ·  CLEAR AND CONCRETE  ·  VISUAL PROCESS",
        "The action itself is the harm",
        "Yes — like pressing a button. This is the known general limit, not a new puzzle to invent around, and not a claimed 99–100% close.",
        "5 of 6",
    )
    p.p("The hard case is not someone sneaking in through a fake or a malformed packet. It is an authorized requester asking for a cataloged allowed action to a valid registered destination. Every check passes. The press is the damage.")
    p.h("Visual process — the bank-button example")
    p.steps_row([
        ("1", "You log in", "The real owner, or a session that already matched."),
        ("2", "Allowed action", "“Transfer $5,000” is in the catalog."),
        ("3", "Registered payee", "A real account already on the list."),
        ("4", "You press", "Nothing is hidden, fake, or malformed."),
        ("5", "Every check passes", "The press itself is the first harm."),
    ], box_h=124)
    p.two_col(
        "YOUR STACK CATCHES THIS",
        "Unregistered or wrong-name payee. Hidden extra instructions. Stolen login that fails the fingerprint. Breakout or unmarked leftovers.",
        "THIS IS THE KNOWN LIMIT",
        "You (or a matched session) transfer to a payee already validly registered. Clean, allowed, cataloged. The press is the damage.",
    )
    p.panel(
        "WHY THE MACHINE CANNOT STOP THIS FIRST PRESS",
        "Bubbles, rebuild, dream world, and stamps trigger on something fake, malformed, hiding, unregistered, or wrong-destination. Here nothing is wrong by any rule. Only intent is wrong, and no in-machine “harm judge” exists that can read intent. After-the-fact tools can shrink the window later. They do not undo that the first act already happened.",
        outline=ORANGE,
        fill=LIMIT,
        title_color=ORANGE,
    )
    return p.save

def after_fact:
    p = Page(
        str(OUT / "v5-06-AFTER-THE-FACT-STACK-visual-process.png"),
        "TEACHING CARD  ·  CLEAR AND CONCRETE  ·  VISUAL PROCESS",
        "What happens after the first press",
        "The later rows #137–#143 mitigate after the fact. They do not prevent the first authorized act. Aggressive or covert versions are Military or Private, not Commercial.",
        "6 of 6",
    )
    p.p("Once the allowed button has already been pressed, these already-the layers can still help — if a trail survives, a report is accepted, and the law allows it. “Always retrieve” and “always execute” are aims, not guarantees.")
    p.h("Visual process — after the first act")
    p.steps_row([
        ("1", "The press", "The first irreversible act may already have happened."),
        ("2", "What rides along", "Attached bubbles, trail copies, keys, and camouflaged clones — if they survived."),
        ("3", "A human reports", "The user, a victim, or authorities call the company."),
        ("4", "Reverse / return", "“Reverse time” can send things back with the copied correct information, with cooperation or legal process."),
        ("5", "Or contained stop", "A kill-stamp style disable plus alarm, on the bubble or assets by default."),
    ], box_h=128)
    p.h("The already-the after-the-fact family (not re-invented here)")
    p.panel("#137  Shadow riders", "Persistent hidden copies ride along. After a report, the company can help shut down, track, or erase through lawful process.", outline=BLUE, fill=PANEL2, title_color=BLUE, fsize=18)
    p.panel("#141  Reverse-time trail bubbles", "Spare / trail bubbles carry many copies of the data up to that point so a reversal can be reissued. Perfect and guaranteed is an aim.", outline=BLUE, fill=PANEL2, title_color=BLUE, fsize=18)
    p.panel("#142  Carried key / link", "A link that follows external ↔ internal so the company can try to get back in and give things back. Last-resort destructive fry is lawful-use-only, not Commercial, and not unilateral.", outline=ORANGE, fill=PANEL2, title_color=ORANGE, fsize=18)
    p.panel("#143  Camouflaged clone bubbles", "Multiple copies run both ways and hide by mimicking surroundings. If one is deleted or detected, others may still act — an aim, not a guarantee. Covert termination clones are Military or Private, legally gated.", outline=GOLD, fill=PANEL2, title_color=GOLD, fsize=18)
    p.panel(
        "LEGAL AND TIER RULE (ALREADY ON THE RECORD)",
        "Cross-system reverse, erase, or terminate needs consent or legal process, not a unilateral reach-in. Destructive or covert versions belong in Military or Private, not Commercial. Final classification is for counsel. This stack can shrink the irreversibility window. It does not stop the first authorized press.",
        outline=LINE,
    )
    return p.save

if __name__ == "__main__":
    results = [
        card2,
        card1,
        syl_s1,
        syl_s2,
        known_limit,
        after_fact,
    ]
    for path, size in results:
        print(path, size)
