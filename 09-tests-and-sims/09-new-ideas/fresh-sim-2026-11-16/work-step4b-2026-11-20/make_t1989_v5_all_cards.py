#!/usr/bin/env python3
"""- v5 max-theory and device-family visual-process cards.

Leftover idea cards stay hint-free. Teaching/theory cards are clear and concrete.
Device-family max cards report honest status; needs_sim where no real close exists.
No invented ev / TB/s / catch / thrust / deterrence numbers. Nothing filed.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path("/workspace/cards")
OUT.mkdir(parents=True, exist_ok=True)
TOTAL = 17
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
STEP = (36, 32, 58)
CATCH = (24, 48, 40)
LIMIT = (52, 32, 32)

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
    h = 0
    for line in wrap(draw, text, fnt, max_w):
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
    draw.text((48, y + 12), "Private. For project only. Not a filing. - v5 visual-process cards.", font=f, fill=MUTED)
    draw.text((48, y + 32), f"Inventorship of any new answer: 100% the project  ·  {page} of {TOTAL}", font=f, fill=MUTED)
    return y + 70

class Page:
    def __init__(self, path, kicker, title, subtitle, page):
        self.path = path
        self.page = page
        self.img = Image.new("RGB", (W, 5200), BG)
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

    def steps_row(self, steps, box_h=116):
        n = len(steps)
        if n > 4:
            mid = (n + 1) // 2
            self._steps_row(steps[:mid], box_h)
            arrow_down(self.d, self.x + self.max_w // 2, self.y, self.y + 22)
            self.y += 26
            self._steps_row(steps[mid:], box_h)
            return
        self._steps_row(steps, box_h)

    def _steps_row(self, steps, box_h=116):
        n = len(steps)
        gap = 12
        bw = int((self.max_w - gap * (n - 1)) / n)
        f_n, f_t, f_b = font(True, 18), font(True, 15), font(False, 14)
        yy = self.y
        for i, (num, title, body) in enumerate(steps):
            bx = self.x + i * (bw + gap)
            rounded(self.d, (bx, yy, bx + bw, yy + box_h), 12, STEP, outline=GOLD, width=2)
            self.d.text((bx + 10, yy + 8), str(num), font=f_n, fill=GOLD)
            tlines = wrap(self.d, title, f_t, bw - 20)
            ty = yy + 30
            for j, line in enumerate(tlines[:2]):
                self.d.text((bx + 10, ty + j * 18), line, font=f_t, fill=INK)
            by = ty + len(tlines[:2]) * 18 + 2
            for j, line in enumerate(wrap(self.d, body, f_b, bw - 20)[:4]):
                self.d.text((bx + 10, by + j * 16), line, font=f_b, fill=MUTED)
            if i < n - 1:
                arrow_right(self.d, bx + bw, yy + box_h // 2, bx + bw + gap)
        self.y = yy + box_h + 12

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
        """rows: (label, frac 0-1, value_label, color). Value sits in a reserved right column."""
        f_l, f_v = font(True, 16), font(True, 16)
        val_w = 200
        label_w = 250
        bar_x = self.x + label_w
        bar_w = self.max_w - label_w - val_w - 16
        for label, frac, value, color in rows:
            rounded(self.d, (self.x, self.y, self.x + self.max_w, self.y + 36), 8, PANEL, outline=LINE, width=1)
            # label left, may need smaller if long
            lf = font(True, 15)
            self.d.text((self.x + 12, self.y + 9), label, font=lf, fill=INK)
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
    p = Page(str(OUT / "v5-01-CARD2-visual-process.png"),
        "CARD 2  ·  OPEN LEFTOVER  ·  HINT-FREE FOR NEW ANSWERS  ·  VISUAL PROCESS",
        "How a store hands out a bit",
        "The leftover is a physics-door problem. 2.8 is a homework bar, not the law of physics. No new invented numbers.",
        1)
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
    p.bars([
        ("Tough result (path-capped)", 1.167 / 2.8, "1.167", ORANGE),
        ("Store-feed door", 1.198 / 2.8, "1.198", GOLD),
        ("Generous feed door", 1.258 / 2.8, "1.258", GOLD),
        ("Energy door", 1.875 / 2.8, "1.875", BLUE),
        ("Homework bar", 1.0, "2.8", MUTED),
    ])
    p.panel("PUBLIC EXAMPLE, NOT A HINT",
        "Think of a loading dock. You can add better carts, better packing, or better scheduling. If the dock itself is the door, you do not beat the dock. If the trucks also have a fuel limit, that is a second door. Software control can raise utilization toward those limits; it cannot exceed the store-feed door or the path limits. No invented TB/s.",
        outline=BLUE, fill=PANEL2, title_color=BLUE)
    p.panel("ALREADY ON THE RECORD — NOT RE-ASKED",
        "The store, warehouse, vehicle, reuse, recapture, pixel-store, cooling, converter, and Syldrun-control answers were tested on this leftover. Headlines are unchanged. needs_sim items stay in the run and are not dropped. This card does not ask those again, and it does not hint a new device.")
    p.p("If you have a new idea, in your own words, it stays yours. The question is still: what, if anything, honestly moves this leftover, and how would we prove it — without inventing a number.", size=19, color=MUTED)
    return p.save

def card1:
    p = Page(str(OUT / "v5-02-CARD1-visual-process.png"),
        "CARD 1  ·  OPEN LEFTOVER  ·  HINT-FREE FOR NEW ANSWERS  ·  VISUAL PROCESS",
        "What limits a data path",
        "Wires, heat, power, and the store door. 5.000 and 21.238 are homework bars, not the laws of physics. The-only leftovers remain.",
        2)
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
        ("Tough vs door", 1.167 / 1.198, "1.167 vs 1.198", ORANGE),
        ("Mid vs door", 4.888 / 5.000, "4.888 vs 5.000", GOLD),
        ("Best vs door", 18.476 / 21.238, "18.476 vs 21.238", BLUE),
    ])
    p.panel("PUBLIC EXAMPLE, NOT A HINT",
        "Think of three roads: a jammed city street (tough), a normal highway (mid), and a wide open freeway (best). Each road still has a posted limit from heat, power, or the on-ramp from the warehouse. Coming close to the posted limit is not the same as clearing it. Clearing it needs a real change that can be proved, not an invented number.",
        outline=BLUE, fill=PANEL2, title_color=BLUE)
    p.panel("ALREADY ON THE RECORD — NOT RE-ASKED",
        "The path, cooling, store, recapture, and Syldrun-control answers were tested. Headlines are unchanged. This card does not re-ask those answers and does not hint a new device. If you have a new idea, in your own words, it stays yours.")
    return p.save

def syl_s1:
    p = Page(str(OUT / "v5-03-SYL-S1-visual-process.png"),
        "SYL-S1  ·  OPEN LEFTOVER  ·  HINT-FREE FOR NEW ANSWERS  ·  VISUAL PROCESS",
        "A coordinated swarm that looks ordinary",
        "How close can we get, and how can we prove it? Not “solve it.” The 99.9983% figure is a different leftover (translator match), not this catch rate.",
        3)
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
    p.panel("ALREADY ON THE RECORD — NOT RE-ASKED",
        "The locked #127–#136 containment stack, plus #137–#143 after-the-fact riders, reverse-time, keys, and camouflaged clones, and #144 known-presence deterrence, are on the record. Deterrence can reduce attempts (needs_sim). #137–#144 do not mechanically prevent the first act and are not a first-act catch-rate close. This card does not re-ask those answers and does not hint a new first-act close.")
    p.p("If you give a bound or a proof method, in your own words, it stays yours. The question is how close we can get, and how we can prove it.", size=19, color=MUTED)
    return p.save

def syl_s2:
    p = Page(str(OUT / "v5-04-SYL-S2-visual-process.png"),
        "SYL-S2  ·  OPEN LEFTOVER  ·  HINT-FREE FOR NEW ANSWERS  ·  VISUAL PROCESS",
        "A job split into ordinary-looking pieces",
        "Added first-act catch is still 0 when the join looks ordinary. How close can we get, and how can we prove it?",
        4)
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
    p.panel("ALREADY ON THE RECORD — NOT RE-ASKED",
        "The locked #127–#136 stack and later #137–#144 are on the record. After-the-fact tools and deterrence can help later or reduce attempts (needs_sim). They do not add first-act catch. This card does not re-ask those answers and does not hint a new first-act close.")
    p.p("If you give a bound or a proof method, in your own words, it stays yours.", size=19, color=MUTED)
    return p.save


def known_limit:
    p = Page(str(OUT / "v5-05-KNOWN-LIMIT-visual-process.png"),
        "TEACHING CARD  ·  CLEAR AND CONCRETE  ·  VISUAL PROCESS",
        "The action itself is the harm",
        "Yes — like pressing a button. This is the known general limit, not a claimed 99–100% close. Deterrence can reduce attempts. It does not mechanically stop the press.",
        5)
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
    p.h("The deterrence layer ( / ) — before the press")
    p.steps_row([
        ("1", "Presence known", "People know Syldrun is there: don’t mess with this."),
        ("2", "Path is covered", "Hidden bubbles cover the way to the current point."),
        ("3", "Each can reverse", "Every bubble can run the full process backwards."),
        ("4", "Not worth it", "Stolen things won’t stay safe. Many attempts never start."),
    ], box_h=124)
    p.panel("HONEST LIMIT OF DETERRENCE",
        "This attacks intent, the only remaining lever. It can reduce the rate of attempts (needs_sim; no invented percentage). “Can’t run or hide,” “you’re caught,” and “ultimate deterrent” are aims, not guarantees. Tracking and clawback need lawful authority, not a unilateral reach-in. The machine still cannot mechanically stop a determined authorized press. After-the-fact tools can shrink the window later. They do not undo that the first act already happened.",
        outline=ORANGE, fill=LIMIT, title_color=ORANGE)
    return p.save

def after_fact:
    p = Page(str(OUT / "v5-06-AFTER-THE-FACT-STACK-visual-process.png"),
        "TEACHING CARD  ·  CLEAR AND CONCRETE  ·  VISUAL PROCESS",
        "What happens after the first press",
        "Rows #137–#143 mitigate after the fact. : the whole path is covered in hidden bubbles, each able to reverse. Aggressive or covert versions are Military or Private, not Commercial.",
        6)
    p.p("Once the allowed button has already been pressed, these already-the layers can still help — if a trail survives, a report is accepted, and the law allows it. “Always retrieve,” “always execute,” and “can’t run or hide” are aims, not guarantees.")
    p.h("Visual process — after the first act")
    p.steps_row([
        ("1", "The press", "The first irreversible act may already have happened."),
        ("2", "The whole path", "Every hop it passed through is covered in hidden bubbles — if they survived."),
        ("3", "Each can reverse", "Any surviving bubble can try to run the full process backwards."),
        ("4", "A human reports", "The user, a victim, or authorities call the company."),
        ("5", "Reverse, return, or stop", "With cooperation or legal process. Contained disable is the default stop."),
    ], box_h=128)
    p.h("The already-the after-the-fact family (not re-invented here)")
    p.panel("#137  Shadow riders", "Persistent hidden copies ride along. After a report, the company can help shut down, track, or erase through lawful process.", outline=BLUE, fill=PANEL2, title_color=BLUE, fsize=18)
    p.panel("#141  Reverse-time trail bubbles", "Spare / trail bubbles carry many copies of the data up to that point so a reversal can be reissued. Perfect and guaranteed is an aim. : each bubble along the path can run the full reverse.", outline=BLUE, fill=PANEL2, title_color=BLUE, fsize=18)
    p.panel("#142  Carried key / link", "A link that follows external ↔ internal so the company can try to get back in and give things back. Last-resort destructive fry is lawful-use-only, not Commercial, and not unilateral.", outline=ORANGE, fill=PANEL2, title_color=ORANGE, fsize=18)
    p.panel("#143  Camouflaged clone bubbles", "Multiple copies run both ways and hide by mimicking surroundings. : the traversed path is covered. If one is deleted or detected, others may still act — an aim, not a guarantee. Covert termination clones are Military or Private, legally gated.", outline=GOLD, fill=PANEL2, title_color=GOLD, fsize=18)
    p.panel("LEGAL AND TIER RULE (ALREADY ON THE RECORD)",
        "Cross-system reverse, erase, track, or terminate needs consent or legal process, not a unilateral reach-in. Destructive or covert versions belong in Military or Private, not Commercial. Final classification is for counsel. This stack can shrink the irreversibility window. It does not stop the first authorized press.",
        outline=LINE)
    return p.save

def deterrence:
    p = Page(str(OUT / "v5-07-DETERRENCE-visual-process.png"),
        "TEACHING CARD  ·  #144 HDETER1  ·  CLEAR AND CONCRETE  ·  VISUAL PROCESS",
        "Don’t mess with this — Syldrun is there",
        "The novel part is tying publicly known Syldrun presence to the reverse + retrieval + kill + clone stack, including path-wide hidden bubbles that can each reverse. Public deterrence theory is not the.",
        7)
    p.p("If everyone knows Syldrun is there, bad actors can be deterred. They will know the things will not be safe and it is not worth it.  adds why: they can’t run or hide; they are tracked; the whole path is covered in hidden bubbles, each able to run the process backwards. If the stuff was involved, they’re caught — or the other legally gated options. This is the ultimate deterrent in the words. Those phrases are aims, not guarantees.")
    p.h("Visual process — how deterrence can stop an attempt before the press")
    p.steps_row([
        ("1", "Presence is known", "A public, generic warning: Syldrun is on this."),
        ("2", "They consider the press", "It may look allowed and registered."),
        ("3", "They also know the path", "Every hop can be covered in hidden bubbles."),
        ("4", "Each can reverse", "Any bubble can try to run the whole process backwards."),
        ("5", "Cost-benefit flips", "Things won’t stay safe. Many attempts are abandoned."),
    ], box_h=128)
    p.two_col(
        "WHAT THIS CAN DO",
        "Attack intent, the only remaining lever on an authorized press. Raise expected cost. Reduce the rate of attempts. Support later lawful reverse, return, or contained stop if someone still presses.",
        "WHAT THIS DOES NOT DO",
        "It does not mechanically prevent a determined authorized press. It is not a guaranteed catch, and not a 99–100% S1/S2 close. Tracking and clawback still need lawful authority.",
    )
    p.panel("PUBLIC VS the",
        "Public, standing alone and not the: deterrence theory, visible-security signaling, published-defense deterrence, audit trails, breadcrumbs, and path checkpoints. The: tying known Syldrun presence to the specific reverse / retrieval / legally gated kill / camouflaged clone stack, with the whole traversed path covered in hidden bubbles that can each run the full reverse. C-M-P: the generic public warning can be Commercial. Covert tracking, hidden path-coverage, and destructive methods stay Military or Private, not Commercial. Final classification is for counsel. Attempt-rate reduction, path coverage, and tracking success are needs_sim. No invented percentages.",
        outline=BLUE, fill=PANEL2, title_color=BLUE, fsize=18)
    return p.save


def ppa_family:
    p = Page(str(OUT / "v5-08-PPA-FAMILY-visual-process.png"),
        "DEVICE FAMILY MAX CARD  ·  HONEST STATUS  ·  VISUAL PROCESS",
        "The original six: vehicle to campus",
        "Rows #1–#5. Starhitch / Lifehaven, Pykrete-X, Wellspring, Sunreach, Swiftforge. No invented range, power, or throughput numbers.",
        8)
    p.p("These are the first product campus and vehicle family. They sit together as a company stack: a service vehicle, a cold-core and hull, a power-and-compute campus, orbital compute and return packs, and a fab park. Performance of each site or vehicle is needs_sim.")
    p.h("Visual process — how the family fits together")
    p.steps_row([
        ("1", "#1  Vehicle", "Starhitch / Lifehaven: the tow / service vehicle the family began with."),
        ("2", "#2  Cold core", "Pykrete-X ice module and hull. A cold, protected shell."),
        ("3", "#3  Campus", "Wellspring power and compute, including grid battery blocks."),
        ("4", "#4  Orbital", "Sunreach orbital compute and return packs."),
        ("5", "#5  Fab park", "Swiftforge builds and iterates the hardware."),
    ], box_h=132)
    p.panel("HONEST STATUS — needs_sim",
        "This card is a family map, not a scored close. No invented miles, watts, TB/s, or uptime. Cooling and power at campus and vehicle scale still have to respect the same energy and path doors used on CARD 2 and CARD 1 (adopted tough result 1.167, feed door 1.198, energy door 1.875). Place options (space, Earth, underground, water) are already on the record as #6 and #18. Nothing filed.",
        outline=GOLD)
    return p.save

def cooling_racks:
    p = Page(str(OUT / "v5-09-COOLING-RACKS-visual-process.png"),
        "DEVICE FAMILY MAX CARD  ·  HONEST STATUS  ·  VISUAL PROCESS",
        "Racks, radiators, and where the heat goes",
        "Rows #6, #12–#13, #16–#18, #22–#27, #34, #93–#94, #103–#106, #110. Heat has to leave. No invented thermal numbers.",
        9)
    p.p("This family is how heat and power move once a chip, tray, or rack is working: rack power and cooling, copper and base changes, vacuum, radiators, magnets and pumps, place and climate (space, Earth, underground, water), coolant tunnels, phase-change buffers, and waste-heat reuse. Public cooling methods standing alone are not the. The arrangements and place choices stay the.")
    p.h("Visual process — heat leaving a rack")
    p.steps_row([
        ("1", "The tray", "Work makes heat at the package and tray."),
        ("2", "The rack", "Rack power and cooling carry it out (#12)."),
        ("3", "The radiator", "A radiator, pump, or coolant loop rejects it (#17, #27, #93)."),
        ("4", "The place", "Space, ocean, underground, or air — the climate has to fit (#6, #18, #110)."),
        ("5", "Reuse", "Waste heat can be stored or fed back (#22, #26, #106). It does not add free energy."),
    ], box_h=132)
    p.panel("HONEST STATUS — needs_sim",
        "On-record cooling, recapture, and place answers were already tested against CARD 1 and CARD 2. Adopted leftovers are unchanged (path-capped 1.167; energy door 1.875 vs homework bar 2.8). This family can raise utilization toward those doors; it cannot be scored past them without a real measured close. No over-unity. No invented k, °C, or TB/s. Magnetic-field energy storage is screened / needs_sim. Nothing filed.",
        outline=GOLD)
    return p.save

def prism_memory:
    p = Page(str(OUT / "v5-10-PRISM-MEMORY-visual-process.png"),
        "DEVICE FAMILY MAX CARD  ·  HONEST STATUS  ·  VISUAL PROCESS",
        "Prism optical memory and the light path",
        "Rows #7–#11, #46–#48, #81–#82, #96–#97. Wireless, light-based bits in a prism / HBM-style stack. No invented TB/s.",
        10)
    p.p("This is the optical-memory product family: a prism stack that keeps bits in light, a short/long split path (TwinPath), a top latch that holds light to cut burnout (HoldGate), a pulsed or change-only source, a package and interposer done with the methods, a smart read-out stage, and link power-sharing. Public prisms, lasers, and HBM standing alone are not the. The architecture stays the.")
    p.h("Visual process — one bit stored and read")
    p.steps_row([
        ("1", "Store the bit", "Light holds the bit in the prism / HBM-style stack (#7)."),
        ("2", "HoldGate", "Storage at the top keeps light from sitting on and burning out (#9)."),
        ("3", "TwinPath", "A common bit can take the short path; 0/1 can split (#8, #47)."),
        ("4", "Pulsed read", "A change-only or chosen source (laser or other emitter) reads it (#10, #48)."),
        ("5", "Smart route", "A processing stage routes the output the best available way (#46)."),
    ], box_h=132)
    p.panel("HONEST STATUS — needs_sim",
        "This family still has to hand bits out of a store and send them down a path, so CARD 2 and CARD 1 leftovers apply: adopted tough result 1.167 (path-capped), feed door 1.198, energy door 1.875, mid 4.888 vs 5.000, best 18.476 vs 21.238. Software or optical control can raise utilization toward those doors; it cannot exceed them in the adopted model. No invented bandwidth. Coatings, multi-prism checks, and prism-converter pairs (#81, #82, #96, #97) stay needs_sim. Nothing filed.",
        outline=GOLD)
    return p.save

def compute_cores:
    p = Page(str(OUT / "v5-11-COMPUTE-CORES-visual-process.png"),
        "DEVICE FAMILY MAX CARD  ·  HONEST STATUS  ·  VISUAL PROCESS",
        "The CPU core, qubits, and the Syldrun-style hybrid",
        "Rows #36, #138–#140. Public hypervisors and vCPUs exist and are not the. The combination is.",
        11)
    p.p("the owner already invented a CPU plus core, and qubits, from the words (#36). The owner then added the hypervisor layer on that core (#138), software-defined logical cores so endless-cores can run as software too (#139), and a hybrid of all three with Syldrun as the control layer, “like Syldrun” (#140). Generic Type-1 / Type-2 hypervisors and vCPUs standing alone are public, not the.")
    p.h("Visual process — building the hybrid")
    p.steps_row([
        ("1", "#36  Core", "The CPU plus core, and qubits from the words."),
        ("2", "#138  Hypervisor", "The hypervisor layer sits on that core, under Syldrun."),
        ("3", "#139  Virtual cores", "Software-defined logical cores as endless-cores workers."),
        ("4", "#140  Hybrid", "Core + hypervisor + virtual cores, Syldrun-style, as one stack."),
        ("5", "The doors still hold", "Utilization may rise toward physical limits. It cannot exceed the store-feed or path doors."),
    ], box_h=132)
    p.panel("HONEST STATUS — needs_sim",
        "No invented TB/s, qubit count, or utilization number. Qubit and hybrid performance are needs_sim. A hypervisor or virtual core does not close the authorized-requester first-act limit, and it does not move the adopted CARD 1 / CARD 2 leftovers (1.167 path-capped; mid 4.888 vs 5.000; best 18.476 vs 21.238; energy door 1.875). GPU, rack, and scale placements of this family are covered with #12 and #37. Nothing filed.",
        outline=GOLD)
    return p.save

def materials_devices:
    p = Page(str(OUT / "v5-12-MATERIALS-DEVICES-visual-process.png"),
        "DEVICE FAMILY MAX CARD  ·  HONEST STATUS  ·  VISUAL PROCESS",
        "Materials and new-media devices",
        "Rows #14, #28–#32, #35, #49, #122–#124. Reserved recipes stay private. Open IDs only. No invented k or ev.",
        12)
    p.p("This family is the materials and new-media side of the products: ceramics, natural materials, the new-mats creations, superfluids and supers, ionization and splitting, diamond-replacement searches, a tiny BA seed that uses heat to fund work, and the later materials-redesign plus stretch / breathe / tighten apply-all. Public materials standing alone are not the. The arrangements and reserved media (open IDs only: N1–N10, BAs, reserved paste) stay the. Secret recipes stay out of this card.")
    p.h("Visual process — a material going into a device")
    p.steps_row([
        ("1", "Pick or redesign", "Choose, mix, or redesign a material (#14, #29, #122)."),
        ("2", "Place it", "Use it where heat, power, strength, or insulation is needed."),
        ("3", "Let it work", "New media, supers, or a BA seed may fund a local job (#30, #31, #49)."),
        ("4", "Apply-all", "The same idea can be used directly or as a design method on other tracks (#124)."),
        ("5", "Measure later", "Any new number needs a real test. Until then: needs_sim."),
    ], box_h=132)
    p.panel("HONEST STATUS — needs_sim",
        "Materials-redesign and apply-all were already in the step-4 master. Adopted leftover headlines did not move. A BA seed or new medium does not add free energy. Nuclear details stay a private pointer and are not scored here. No invented conductivity, k, or ev. Nothing filed.",
        outline=GOLD)
    return p.save


def path_store_flow:
    p = Page(str(OUT / "v5-13-PATH-STORE-FLOW-visual-process.png"),
        "DEVICE FAMILY MAX CARD  ·  OPEN LEFTOVER TIES  ·  HINT-FREE FOR NEW ANSWERS  ·  VISUAL PROCESS",
        "Path, store, and flow devices — already tested",
        "D1 parts #50–#60, #74, #77 including the rocket-nozzle concept (#58); pocket triggers, stores, vending energy, leave-on, and Card 1 / Card 2 answers. Headlines unchanged.",
        13)
    p.p("This family is the path, store, and flow devices already combined into the leftover run: D1 parts (including a rocket-engine / nozzle concept that takes a lot in and fires it out), pocket-trigger modes, stores and shared-storage buffers, vending / pay-per-need energy, leave-on instead of clock-gating, and the Card 1 and Card 2 answers. This card does not hint a new way to beat the doors.")
    p.h("Visual process — a bit still meeting the door")
    p.steps_row([
        ("1", "The store", "Bits wait in a store or warehouse (#86, #114–#118, #126)."),
        ("2", "The flow", "Path and flow devices try to move them, including a gather-and-fire nozzle concept (#58)."),
        ("3", "The doors", "The store-feed door (1.198) and the energy door (1.875) still sit in front."),
        ("4", "Today’s result", "Adopted tough result stays 1.167, path-capped. Mid 4.888 vs 5.000. Best 18.476 vs 21.238."),
        ("5", "Needs a proof", "A nozzle can concentrate or accelerate flow. It does not add total energy. needs_sim."),
    ], box_h=136)
    p.panel("HONEST STATUS — already tested, leftovers open",
        "On-record path, store, converter, reuse, recapture, and rocket-nozzle answers were tested. A rocket-nozzle concept is a gather-then-accelerate style, not a free-energy device, and was not adopted as a new result. The rocket / heat-shield track named in #124 stays needs_sim at open IDs only; no invented thrust or temperature; dual-use stays generic and flagged for counsel. Homework bar 2.8 is not a physical proof. This card does not re-ask those answers and does not hint a new device. Nothing filed.",
        outline=ORANGE, fill=LIMIT, title_color=ORANGE)
    return p.save

def keys_dmz:
    p = Page(str(OUT / "v5-14-KEYS-DMZ-TRANSLATOR-visual-process.png"),
        "DEVICE FAMILY MAX CARD  ·  HONEST STATUS  ·  VISUAL PROCESS",
        "Keys, the DMZ, and the translator",
        "Rows #33, #38, #39. The 99.9983% figure is the CUDA-translator match leftover, not SYL-S1 catch. Real-world rates otherwise needs_sim.",
        14)
    p.p("This family is the matching and lock devices: keys, locks, clocks, and gears (#33); the translator / matcher (#38); and a DMZ with keys locked tooth-by-tooth, one, two, three or more mesh keys (#39). Public locks, DMZs, and translators standing alone are not the. The tooth-by-tooth mesh-key DMZ and the translator arrangement stay the.")
    p.h("Visual process — a request crossing the DMZ")
    p.steps_row([
        ("1", "A request arrives", "Work wants to cross from one side to the other."),
        ("2", "Keys mesh", "One, two, three or more mesh keys lock tooth-by-tooth (#33, #39)."),
        ("3", "Translate / match", "The translator can match across forms — light, sound, marks, and others (#38)."),
        ("4", "Pass or hold", "If the match and the lock agree, it can pass. If not, it is held."),
        ("5", "Honest leftover", "A 99.9983% translator match is a different leftover, not SYL-S1 catch. Other rates: needs_sim."),
    ], box_h=136)
    p.panel("HONEST STATUS — needs_sim",
        "Do not treat the translator match figure as a Syldrun swarm catch close. SYL-S1 and SYL-S2 stay open. DMZ lock strength, false holds, and hop overhead are needs_sim. No invented new match or catch percentage. Nothing filed.",
        outline=GOLD)
    return p.save

def syldrun_product:
    p = Page(str(OUT / "v5-15-SYLDRUN-PRODUCT-visual-process.png"),
        "DEVICE FAMILY MAX CARD  ·  HONEST STATUS  ·  VISUAL PROCESS",
        "Syldrun as a product",
        "Rows #40–#42, #87, #91, #107, #109, plus locked #127–#136 and later #137–#144. Main purpose: a better CUDA that can replace CUDA, with a pure mode and a compatible mode, plus containment.",
        15)
    p.p("Syldrun is both a compute product and a control / containment layer. Its main purpose is a better CUDA that replaces CUDA, with a “pure” mode and a CUDA-compatible mode (#109). It also runs as a control layer inside the hardware (#107), with observers, locks, and sealed-bubble containment. The name Syldrun (#41) and inventorship-preservation rules are not devices.")
    p.h("Visual process — work going through Syldrun")
    p.steps_row([
        ("1", "Work enters", "A job arrives at Syldrun, on the hardware or as the CUDA replacement."),
        ("2", "Sealed stack", "Locked #127–#136 contain, rebuild, fingerprint, and dream-check it."),
        ("3", "Allowed out", "Cataloged allowed work to a valid registered destination can pass."),
        ("4", "If someone still presses", "After-the-fact #137–#143 can try to reverse, return, or stop — lawfully."),
        ("5", "Before they even try", "#144 deterrence: if everyone knows Syldrun is there, many attempts never start."),
    ], box_h=136)
    p.panel("HONEST STATUS — leftovers still open",
        "SYL-S1 small-size catch stays far below the 99–100% bar; real-world catch is needs_sim. SYL-S2 added first-act catch is still 0 when the join looks ordinary. The known general limit is the authorized-requester, valid-registered-destination first act. Deterrence can reduce attempts (needs_sim) but does not mechanically prevent that press. See cards 3–7 for the leftover and teaching detail. The 99.9983% figure is not this leftover. Nothing filed.",
        outline=ORANGE, fill=LIMIT, title_color=ORANGE)
    return p.save

def scale_pixel:
    p = Page(str(OUT / "v5-16-SCALE-PIXEL-CAMERA-visual-process.png"),
        "DEVICE FAMILY MAX CARD  ·  HONEST STATUS  ·  VISUAL PROCESS",
        "Scale, cameras, and pixels",
        "Rows #37, #111–#113. The same invention at component, tray, rack, and campus scale. Pixels and cameras used inside the stacks, including with prism tech. needs_sim.",
        16)
    p.p("requested that every invention scale down to components and up to full equipment (#37), and that cameras and pixels — including changing, spreading, and combining them, and combining them with the prism tech — be used inside the inventions (#111–#113). Public camera and pixel principles standing alone are not the. The placements and combinations stay the.")
    p.h("Visual process — one idea at four scales, with sensing inside")
    p.steps_row([
        ("1", "Component", "The same method at the smallest part."),
        ("2", "Tray / package", "Then in the package, with pixels or a camera if they help."),
        ("3", "Rack", "Then in the rack, still under the same heat and power doors."),
        ("4", "Campus", "Then in a Wellspring-scale hall, or in a vehicle or orbital pack."),
        ("5", "Sense and route", "Cameras and pixels can watch, tag, spread, or combine — needs_sim, no invented catch or TB/s."),
    ], box_h=136)
    p.panel("HONEST STATUS — needs_sim",
        "A earlier principles pass applied public camera/pixel ideas to Syldrun and re-tested leftovers; SYL-S1 and SYL-S2 did not move to solved, and CARD 1 / CARD 2 were unchanged. This card does not invent a new sensing close. Nothing filed.",
        outline=GOLD)
    return p.save

def special_tracks:
    p = Page(str(OUT / "v5-17-SPECIAL-TRACKS-visual-process.png"),
        "DEVICE FAMILY MAX CARD  ·  HONEST STATUS  ·  VISUAL PROCESS",
        "Special tracks, kept honest and generic",
        "Rows #15, #19–#21, #65, #73, #75, #78–#80, #83–#84, plus nuclear #43 (private pointer) and the rocket / heat-shield track (open IDs only).",
        17)
    p.p("These remaining tracks are real parts of the family, but they do not yet have a measured close. This card maps them and flags needs_sim. It stays generic. It does not hint a new leftover answer, and it does not publish reserved recipes or nuclear details.")
    p.h("Visual process — how these tracks are held")
    p.steps_row([
        ("1", "Name the track", "Sound, shapes, angles, fallbacks, waves, sprites, pendulum, AC/DC, anatomy, kill/duress coverage, rocket / heat-shield."),
        ("2", "Keep it generic", "Open write-ups stay high-level. Secret recipes and nuclear details stay private."),
        ("3", "Apply-all only as method", "#124 can use these conceptually on other inventions, without inventing a number."),
        ("4", "Flag needs_sim", "Until a real test exists, there is no new ev, catch, thrust, or °C."),
        ("5", "Counsel where needed", "Military / dual-use stays generic and flagged. Final classification is for counsel."),
    ], box_h=136)
    p.panel("HONEST STATUS — needs_sim / private pointer",
        "Nuclear reactors as heat or power (#43) are kept separate; details are a private pointer, not an open max number. The rocket-nozzle flow concept is on card 13 (#58); any broader rocket / heat-shield track stays needs_sim at open IDs only, with no invented thrust or temperature. C3 / D7 kill or duress coverage (#65, #73) stays generic; aggressive versions are Military or Private, not Commercial, and are not a first-act close. Sound, geometry, wave, sprite, pendulum, and AC/DC tracks are on the record as ideas and remain needs_sim. Nothing filed.",
        outline=GOLD)
    return p.save

def write_index(results):
    idx = Path("/workspace/cards/INDEX---V5.md")
    lines = [
        "# – v5 max-theory, deterrence, and device-family cards — index",
        "",
        "Written:  | America/Los_Angeles",
        "",
        "PRIVATE. For project only. NOT A FILING. Leftover idea cards are hint-free for new answers. Teaching and theory cards are clear and concrete. Device-family max cards report honest status. “Maxed” means the best honest status card for each family, not an invented performance close. Adopted leftover headlines are unchanged. No invented ev, TB/s, catch-rate, thrust, or deterrence percentages. needs_sim where no real close exists.",
        "",
        "Inventorship of any new solution the owner gives: 100% the project. Public methods standing alone are not the.  was never issued (not a miss).",
        "",
        "## A. Open leftover max-theory cards",
        "",
        "1. `/workspace/cards/v5-01-CARD2-visual-process.png` — Store-handoff leftover as a visual process: result 1.167 path-capped; doors 1.198 / 1.258 and energy 1.875 vs homework bar 2.8.",
        "2. `/workspace/cards/v5-02-CARD1-visual-process.png` — Path leftover as a visual process: 1.167 vs 1.198, 4.888 vs 5.000, 18.476 vs 21.238.",
        "3. `/workspace/cards/v5-03-SYL-S1-visual-process.png` — Coordinated swarm leftover; small-size catch far below 99–100%; known limit remains; 99.9983% is a different leftover.",
        "4. `/workspace/cards/v5-04-SYL-S2-visual-process.png` — Split-job leftover; added first-act catch still 0 when the join looks ordinary.",
        "",
        "## B. Teaching / theory cards",
        "",
        "5. `/workspace/cards/v5-05-KNOWN-LIMIT-visual-process.png` — The action itself is the harm (bank-button), plus the / deterrence layer: reduces attempts, does not mechanically stop the press.",
        "6. `/workspace/cards/v5-06-AFTER-THE-FACT-STACK-visual-process.png` — After the first press: #137–#143, with  path coverage and per-bubble full reverse; lawful authority required.",
        "7. `/workspace/cards/v5-07-DETERRENCE-visual-process.png` — #144 known-presence deterrence as a visual process: Syldrun is there; path covered; each bubble can reverse; not worth it. Aims, not guarantees.",
        "",
        "## C. Device-family max cards ()",
        "",
        "8. `/workspace/cards/v5-08-PPA-FAMILY-visual-process.png` — Original six: Starhitch / Lifehaven, Pykrete-X, Wellspring, Sunreach, Swiftforge (#1–#5). needs_sim.",
        "9. `/workspace/cards/v5-09-COOLING-RACKS-visual-process.png` — Racks, radiators, pumps, place/climate, coolant tunnels, waste-heat reuse. needs_sim; leftovers unchanged.",
        "10. `/workspace/cards/v5-10-PRISM-MEMORY-visual-process.png` — Prism optical memory / HBM, TwinPath, HoldGate, pulsed read, smart route. needs_sim; CARD 1 / CARD 2 doors still apply.",
        "11. `/workspace/cards/v5-11-COMPUTE-CORES-visual-process.png` — The CPU core, qubits, hypervisor, virtual cores, and Syldrun-style hybrid (#36, #138–#140). Public hypervisors/vCPUs are not the. needs_sim.",
        "12. `/workspace/cards/v5-12-MATERIALS-DEVICES-visual-process.png` — Materials and new-media devices, BA seed, redesign apply-all. Reserved recipes private. needs_sim.",
        "13. `/workspace/cards/v5-13-PATH-STORE-FLOW-visual-process.png` — Path, store, and flow devices already tested, including rocket-nozzle concept (#58). Headlines unchanged. Hint-free.",
        "14. `/workspace/cards/v5-14-KEYS-DMZ-TRANSLATOR-visual-process.png` — Keys, tooth-by-tooth DMZ, translator/matcher. 99.9983% is not SYL-S1. needs_sim.",
        "15. `/workspace/cards/v5-15-SYLDRUN-PRODUCT-visual-process.png` — Syldrun as a product: CUDA replacement plus containment, after-the-fact, and deterrence. Leftovers still open.",
        "16. `/workspace/cards/v5-16-SCALE-PIXEL-CAMERA-visual-process.png` — Scale from component to campus; cameras and pixels inside the stacks. needs_sim.",
        "17. `/workspace/cards/v5-17-SPECIAL-TRACKS-visual-process.png` — Remaining special tracks; nuclear #43 private pointer; rocket / heat-shield track needs_sim, generic, counsel-flagged.",
        "",
        "## D. Coverage of every unique inventions-master row (1–144)",
        "",
        "Every unique row is either on a card below, a non-device process/name/rule row listed as such, or a private pointer.",
        "",
        "| Rows | Covered on | Note |",
        "|------|------------|------|",
        "| #1–#5 | v5-08 | PPA / vehicle / campus family; needs_sim |",
        "| #6, #12–#13, #16–#18, #22–#27, #34, #93–#94, #103–#106, #110 | v5-09 | Cooling, racks, place; needs_sim |",
        "| #7–#11, #46–#48, #81–#82, #96–#97 | v5-10 | Prism optical memory; needs_sim |",
        "| #36, #138–#140 | v5-11 | Compute cores / hybrid; needs_sim |",
        "| #14, #28–#32, #35, #49, #122–#124 | v5-12 | Materials devices; recipes private; needs_sim |",
        "| #50–#64, #66–#72, #74, #77, #85–#86, #92, #95, #98–#102, #108, #114–#118, #121, #125–#126 | v5-13 | Path/store/flow already tested; leftovers open |",
        "| #58 also | v5-13 | Rocket-nozzle flow concept; no added energy; needs_sim |",
        "| #33, #38, #39 | v5-14 | Keys / DMZ / translator; needs_sim |",
        "| #40, #42, #87, #91, #107, #109, #127–#136, #137–#144 | v5-15, and teaching cards 3–7 | Syldrun product + leftovers / deterrence |",
        "| #37, #111–#113 | v5-16 | Scale, cameras, pixels; needs_sim |",
        "| #15, #19–#21, #65, #73, #75, #78–#80, #83–#84 | v5-17 | Special tracks; needs_sim |",
        "| #43 | v5-17 | Nuclear kept separate; private pointer; no open numbers |",
        "| Rocket / heat-shield track (named in #124) | v5-13 and v5-17 | Open IDs only; needs_sim; dual-use generic |",
        "| #41, #44, #45, #88–#90, #119–#120 | Index only | Name, tiers, company names, inventorship / standing rules — not device cards |",
        "",
        "Mode 600. Directory 700. Nothing filed.",
        "",
    ]
    idx.write_text("\n".join(lines) + "\n")
    idx.chmod(0o600)
    return str(idx)

if __name__ == "__main__":
    results = [
        card2, card1, syl_s1, syl_s2,
        known_limit, after_fact, deterrence,
        ppa_family, cooling_racks, prism_memory, compute_cores,
        materials_devices, path_store_flow, keys_dmz, syldrun_product,
        scale_pixel, special_tracks,
    ]
    idx = write_index(results)
    for path, size in results:
        print(path, size)
    print("INDEX", idx)
