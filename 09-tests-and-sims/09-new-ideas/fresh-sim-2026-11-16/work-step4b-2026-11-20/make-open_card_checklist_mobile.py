#!/usr/bin/env python3
"""Mobile status checklist of still-open numbered card items ().
Not a new leftover-solving card. Hint-free. 1080px wide at 2x.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 2160, 3840  # 1080 x 1920 at 2x
SCALE = 2
BG = (251, 247, 242)
INK = (22, 22, 22)
MUTED = (70, 70, 70)
WHITE = (255, 255, 255)
KICKER_C = (40, 40, 40)

# green (most important) -> red (least among still-open)
COLORS = {
    "g1": (26, 122, 58),      # deepest green
    "g2": (46, 140, 62),
    "g3": (92, 148, 48),
    "y1": (196, 160, 40),     # gold
    "o1": (210, 118, 36),     # orange
    "o2": (196, 84, 36),
    "r1": (176, 52, 40),
    "r2": (150, 40, 40),
}

FONT_PATH = "/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf"
FALLBACK = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FALLBACK_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(px, weight=400):
    path = FONT_PATH if Path(FONT_PATH).exists() else (FALLBACK_B if weight >= 600 else FALLBACK)
    try:
        f = ImageFont.truetype(path, px)
        # variable Inter: try opsz, wght
        try:
            if path == FONT_PATH and hasattr(f, "set_variation_by_axes"):
                # typical axes: opsz, wght
                f.set_variation_by_axes([14, float(weight)])
        except Exception:
            try:
                if hasattr(f, "set_variation_by_name"):
                    pass
            except Exception:
                pass
        return f
    except Exception:
        return ImageFont.truetype(FALLBACK_B if weight >= 600 else FALLBACK, px)

# sizes at 2x (logical at 1080 is half)
F_KICKER = font(60, 600)     # 30px @1080
F_TITLE = font(104, 700)     # 52
F_HEAD = font(96, 700)       # 48
F_BODY = font(64, 500)       # 32
F_BODY_B = font(64, 700)
F_SMALL = font(60, 500)      # 30 min
F_FOOT = font(60, 400)

OUT_DIR = Path("/workspace/cards")
COPY_DIR = Path("/workspace/legal/12-card-explainers")

def wrap(draw, text, font, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            # hard-break very long tokens
            if draw.textlength(w, font=font) > width:
                chunk = ""
                for ch in w:
                    if draw.textlength(chunk + ch, font=font) <= width:
                        chunk += ch
                    else:
                        if chunk:
                            lines.append(chunk)
                        chunk = ch
                cur = chunk
            else:
                cur = w
    if cur:
        lines.append(cur)
    return lines

def contrast_ink(rgb):
    # white on mid/dark fills; dark ink only on very light (we always use colored fills)
    r,g,b = rgb
    # relative luminance
    L = (0.2126*r + 0.7152*g + 0.0722*b)/255
    return WHITE if L < 0.72 else INK

def rounded(draw, xy, fill, radius=28, outline=None, width=3):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

def draw_footer(draw, page, total):
    y = H - 430
    draw.line((80, y, W-80, y), fill=(200, 190, 180), width=3)
    foot = [
        f"{page} of {total}  ·   | America/Los_Angeles.",
        "PRIVATE. For project only. NOT A FILING.",
        "Status checklist, not a leftover-solving card. Hint-free. No trade secrets.",
        "Green = most important to complete, to red = least.",
        "Inventorship of any new answer: 100% the project.",
    ]
    yy = y + 28
    for line in foot:
        draw.text((80, yy), line, font=F_FOOT, fill=MUTED)
        yy += 66

def draw_header(draw, kicker, title, subtitle=None):
    y = 80
    draw.text((80, y), kicker, font=F_KICKER, fill=KICKER_C)
    y += 78
    # title may wrap
    for line in wrap(draw, title, F_TITLE, W-160):
        draw.text((80, y), line, font=F_TITLE, fill=INK)
        y += 110
    if subtitle:
        y += 8
        for line in wrap(draw, subtitle, F_SMALL, W-160):
            draw.text((80, y), line, font=F_SMALL, fill=MUTED)
            y += 70
    return y + 24

def item_block(draw, y, color, number, title, status, detail, width=W-160):
    pad = 36
    inner_w = width - 2*pad
    # measure
    lines_title = wrap(draw, title, F_BODY_B, inner_w)
    status_line = status
    lines_det = wrap(draw, detail, F_SMALL, inner_w) if detail else []
    h = pad
    h += 70  # number + status row
    h += 8 + 70*len(lines_title)
    if lines_det:
        h += 12 + 64*len(lines_det)
    h += pad
    x0, x1 = 80, 80+width
    ink = contrast_ink(color)
    rounded(draw, (x0, y, x1, y+h), fill=color, radius=32)
    # number badge
    badge = f"{number}"
    draw.text((x0+pad, y+pad-4), badge, font=F_HEAD, fill=ink)
    # status on right of first row
    sw = draw.textlength(status_line, font=F_BODY_B)
    draw.text((x1-pad-sw, y+pad+8), status_line, font=F_BODY_B, fill=ink)
    ty = y + pad + 78
    for line in lines_title:
        draw.text((x0+pad, ty), line, font=F_BODY_B, fill=ink)
        ty += 70
    for line in lines_det:
        draw.text((x0+pad, ty), line, font=F_SMALL, fill=ink)
        ty += 64
    return y + h + 24

def new_slide():
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    return im, dr

def save(im, name):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    COPY_DIR.mkdir(parents=True, exist_ok=True)
    p = OUT_DIR / name
    im.save(p, "PNG", optimize=True)
    p.chmod(0o600)
    q = COPY_DIR / name
    im.save(q, "PNG", optimize=True)
    q.chmod(0o600)
    print("WROTE", p, p.stat().st_size)
    return str(p)

def build():
    paths = []
    total = 7

    # 1 intro
    im, d = new_slide()
    y = draw_header(d, "Open card numbers  ·  status checklist  ·  phone reading",
                    "Which numbers still need to be completed",
                    "After a fresh soft check. Already-solved items are dropped. This is not a new leftover-solving card, and it does not hint a method.")
    y = item_block(d, y, COLORS["g1"], "Soft check", "CARD1, CARD2, SYL-S1, and SYL-S2 are all still open (adjust_keep).",
                   "ALL OPEN", "On-record answers stay on the record and are not re-asked as new questions. must_drop was empty.")
    y = item_block(d, y, COLORS["g2"], "Marks", "OPEN means the leftover is not closed. PARTLY ANSWERED means on-record answers exist, the leftover is not closed, and those answers are not re-asked.",
                   "KEY", "Green is the most important leftover to complete. Color grades to red, the least among the items that are still open.")
    y = item_block(d, y, COLORS["y1"], "Dropped", "FIBER F3 is answered and is dropped from this list.",
                   "SOLVED", "It is not re-asked. No other issued leftover was dropped as already solved.")
    y = item_block(d, y, COLORS["o1"], "How numbered", "Items use each card's own numbering: CARD1 and CARD2 boxes and leftover cases, SYL-S1 and SYL-S2 boxes, SERDES S1 to S5, DAC D1 to D5, ADC A1 to A5, FIBER F1 / F2 / F5 (and F4, not re-asked), ENDPOINT Q1 to Q6.",
                   "AS ASKED", "Example: CARD1 box 1 is the first numbered box on the CARD1 visual-process card.")
    draw_footer(d, 1, total)
    paths.append(save(im, "OPEN-CARD-NUMBERS-CHECKLIST--MOBILE-01.png"))

    # 2 conversion core — most important
    im, d = new_slide()
    y = draw_header(d, "Open card numbers  ·  most important  ·  green",
                    "The conversion-rate core",
                    "These three questions are the same class of leftover: the conversion mechanism itself, not only the path around it.")
    y = item_block(d, y, COLORS["g1"], "SERDES S5", "What would a better serializer / deserializer have to change in the conversion mechanism itself, and how would you tell, with measurements, that the electronics ceiling had moved?",
                   "OPEN", "The SerDes leftover itself remains. Sister questions S1 to S4 stay on the same card.")
    y = item_block(d, y, COLORS["g1"], "DAC D5", "What would a better digital-to-analog converter have to change in the conversion mechanism itself, and how would you tell, with measurements, that the electronics ceiling had moved?",
                   "OPEN", "The DAC leftover itself remains. Sister questions D1 to D4 stay on the same card.")
    y = item_block(d, y, COLORS["g1"], "ADC A5", "What would a better analog-to-digital converter have to change in the conversion mechanism itself, and how would you tell, with measurements, that the electronics ceiling had moved?",
                   "OPEN", "The ADC leftover itself remains. Sister questions A1 to A4 stay on the same card.")
    y = item_block(d, y, COLORS["g2"], " note", "Capsule dots on bits-per-step (#253, pulling #224 and #38) were tested on this lever. They did not close this leftover or beat #238 solid-state 29.7920 of 32.",
                   "ON RECORD", "Already on the SerDes, DAC, and ADC cards. Not re-asked as a new question.")
    draw_footer(d, 2, total)
    paths.append(save(im, "OPEN-CARD-NUMBERS-CHECKLIST--MOBILE-02.png"))

    # 3 CARD1
    im, d = new_slide()
    y = draw_header(d, "Open card numbers  ·  CARD1  ·  path leftover",
                    "CARD1 — numbered leftovers and boxes",
                    "The visual-process card numbers four boxes. The official leftovers to complete are the mid, best, and path-cap cases.")
    y = item_block(d, y, COLORS["g2"], "CARD1 mid", "Mid result 4.888 versus door 5.000.",
                   "OPEN", "Official leftover, unchanged without a measured close.")
    y = item_block(d, y, COLORS["g2"], "CARD1 best", "Best result 18.476 versus door 21.238.",
                   "OPEN", "Official leftover, unchanged without a measured close.")
    y = item_block(d, y, COLORS["g3"], "CARD1 path cap", "Path cap 1.167. On the v5 CARD1 visual-process card this is the tough case, shown as 1.167 versus 1.198.",
                   "OPEN", "The same 1.167 also appears as CARD2 box 3.")
    y = item_block(d, y, COLORS["y1"], "CARD1 boxes 1 to 4", "Box 1 Start. Box 2 Path. Box 3 Store door. Box 4 Arrive.",
                   "PROCESS", "These are the card's own box numbers. The leftover to complete is the path leftover above, not a new box to invent.")
    y = item_block(d, y, COLORS["y1"], "CARD1 questions 1 to 5", "Explainer questions 1 to 5, and the v3 real questions 1 to 4, stay on the card.",
                   "PARTLY ANSWERED", "On-record answers are not re-asked as new questions. The leftover is not closed.")
    draw_footer(d, 3, total)
    paths.append(save(im, "OPEN-CARD-NUMBERS-CHECKLIST--MOBILE-03.png"))

    # 4 CARD2
    im, d = new_slide()
    y = draw_header(d, "Open card numbers  ·  CARD2  ·  store handoff",
                    "CARD2 — boxes and doors",
                    "The visual-process card numbers five boxes. The official leftovers to complete are the feed door and the energy door, and the shared path cap.")
    y = item_block(d, y, COLORS["g2"], "CARD2 box 2", "Feed door. Store-feed 1.198, or 1.258 on a generous reading.",
                   "OPEN", "Matches explainer Question 4.")
    y = item_block(d, y, COLORS["g3"], "CARD2 box 4", "Energy door 1.875, versus the 2.8 homework bar (box 5).",
                   "OPEN", "Matches explainer Question 3. The 2.8 bar is a homework target, not a law of physics.")
    y = item_block(d, y, COLORS["g3"], "CARD2 box 3", "Path. Today's tough result 1.167 is capped here.",
                   "OPEN", "The same official path cap as on CARD1.")
    y = item_block(d, y, COLORS["y1"], "CARD2 box 1 and box 5", "Box 1 Store (bits wait in the warehouse). Box 5 is the 2.8 homework bar.",
                   "CONTEXT", "Box 1 is the store in the process, not a separate leftover number. Box 5 is the homework bar, not a leftover to invent.")
    y = item_block(d, y, COLORS["y1"], "CARD2 questions 1, 2, 5, 6", "Explainer questions other than Q3 and Q4 stay on the card.",
                   "PARTLY ANSWERED", "On-record answers are not re-asked as new questions. The leftovers above are not closed.")
    draw_footer(d, 4, total)
    paths.append(save(im, "OPEN-CARD-NUMBERS-CHECKLIST--MOBILE-04.png"))

    # 5 SYL
    im, d = new_slide()
    y = draw_header(d, "Open card numbers  ·  SYL-S1 and SYL-S2",
                    "Syldrun protection leftovers",
                    "The 99.9983 percent figure is a different leftover (translator match), not the SYL-S1 catch rate and not the SYL-S2 added catch.")
    y = item_block(d, y, COLORS["o1"], "SYL-S1 box 4", "First act. If a request looks allowed and registered, it can still land.",
                   "OPEN", "Known limit: an authorized requester asking for a cataloged allowed action to a valid registered destination. The first irreversible act can still happen.")
    y = item_block(d, y, COLORS["o1"], "SYL-S1 box 3", "1,000 accounts. The hard size. Today's adopted leftover is especially weak here.",
                   "OPEN", "Homework bar was 99 to 100 percent catch at 10, 100, and 1,000 accounts, worst and mid, with false alarms no worse than about 3 to 4 percent. No invented catch rate.")
    y = item_block(d, y, COLORS["o2"], "SYL-S1 boxes 1 and 2", "Box 1: 10 accounts. Box 2: 100 accounts.",
                   "OPEN", "Small-size catch stays below that homework bar. Real-world catch is needs_sim.")
    y = item_block(d, y, COLORS["o1"], "SYL-S2 box 5", "The join. If the put-together job still looks allowed and registered, it can be sent on. Added catch: 0.",
                   "OPEN", "Added first-act catch is still 0 when the join looks ordinary.")
    y = item_block(d, y, COLORS["o2"], "SYL-S2 boxes 1 to 4", "Box 1 One job. Box 2 Piece A. Box 3 Piece B. Box 4 Piece C.",
                   "PROCESS", "These are the split-job process boxes. The leftover to complete is box 5, the join.")
    draw_footer(d, 5, total)
    paths.append(save(im, "OPEN-CARD-NUMBERS-CHECKLIST--MOBILE-05.png"))

    # 6 SerDes DAC ADC supporting questions
    im, d = new_slide()
    y = draw_header(d, "Open card numbers  ·  SERDES, DAC, and ADC",
                    "Supporting questions, still on the cards",
                    "S5, D5, and A5 are on slide 2 (most important). These sister questions stay open or partly answered on the same issued cards.")
    y = item_block(d, y, COLORS["o2"], "SERDES S1 to S4", "S1 serializer and deserializer work. S2 unit interval and timing margin. S3 which side is the limit if a medium can change faster than the ends. S4 speed, power, heat, and budget.",
                   "PARTLY ANSWERED", "Related on-record pieces exist. None of these is a finished SerDes mechanism that raises the electronics ceiling. Not re-asked as new questions.")
    y = item_block(d, y, COLORS["o2"], "DAC D1 to D4", "D1 faithful levels and timing. D2 more levels in the same bandwidth and noise. D3 update rate, bits, power, and distortion. D4 energy per update and heat.",
                   "PARTLY ANSWERED", "Related on-record pieces exist. The DAC conversion leftover itself remains on D5. Not re-asked as new questions.")
    y = item_block(d, y, COLORS["o2"], "ADC A1 to A4", "A1 sampling instants and codes. A2 sample rate versus a faster waveform. A3 clock jitter into amplitude error. A4 energy per sample and heat.",
                   "PARTLY ANSWERED", "Related on-record pieces exist. The ADC conversion leftover itself remains on A5. Not re-asked as new questions.")
    draw_footer(d, 6, total)
    paths.append(save(im, "OPEN-CARD-NUMBERS-CHECKLIST--MOBILE-06.png"))

    # 7 fiber + endpoint
    im, d = new_slide()
    y = draw_header(d, "Open card numbers  ·  FIBER and ENDPOINT",
                    "Fiber questions and endpoint questions",
                    "F3 is answered and was dropped. Official cable cap 20 is not raised.")
    y = item_block(d, y, COLORS["r1"], "FIBER F1", "If the electronics at each end can keep up, what about a cable or a fiber can still set the useful rate, and how would you tell with measurements that the medium is the limit?",
                   "PARTLY ANSWERED", "Not closed. On-record answers stay on the fiber card and are not re-asked as new questions.")
    y = item_block(d, y, COLORS["r1"], "FIBER F2", "Loss, pulse spreading, and the bandwidth-distance relationship: what happens to a short, fast pulse, and what measured quantities would show a real improvement?",
                   "PARTLY ANSWERED", "Not closed. On-record answers stay on the fiber card and are not re-asked as new questions.")
    y = item_block(d, y, COLORS["r1"], "FIBER F5", "What would a better fiber, cable, or thing akin have to change in the medium itself, and how would you tell that the medium's ceiling had moved?",
                   "PARTLY ANSWERED", "Not closed. The F5 measurement gap is partly addressed, not closed. Official cable cap 20 is unchanged.")
    y = item_block(d, y, COLORS["r2"], "FIBER F4", "Getting a signal into and out of a fiber or a cable, and keeping that joint stable.",
                   "OPEN, NOT RE-ASKED", "Not marked solved, and not re-asked. It stays on the issued fiber card.")
    y = item_block(d, y, COLORS["r2"], "ENDPOINT Q1 to Q6", "Q1 distinguishable pulse levels. Q2 pulse spreading and the next pulse. Q3 a source faster than the chip. Q4 longevity and stress. Q5 energy per bit and heat. Q6 the remaining endpoint-electronics leftover.",
                   "OPEN", "Residual stays on the issued endpoint-electronics card. Not a new leftover-solving card.")
    draw_footer(d, 7, total)
    paths.append(save(im, "OPEN-CARD-NUMBERS-CHECKLIST--MOBILE-07.png"))

    return paths

if __name__ == "__main__":
    ps = build()
    print("N", len(ps))
