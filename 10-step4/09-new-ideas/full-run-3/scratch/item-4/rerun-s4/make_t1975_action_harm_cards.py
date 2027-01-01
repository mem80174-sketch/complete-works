#!/usr/bin/env python3
""" teaching cards: the action itself is the harm. Clear and concrete. Not a leftover puzzle."""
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

def textbox(draw, x, y, text, fnt, fill, max_w, leading=1.28):
    lines = wrap(draw, text, fnt, max_w)
    h = 0
    for line in lines:
        draw.text((x, y + h), line, font=fnt, fill=fill)
        h += int(fnt.size * leading)
    return h

def rounded(draw, box, r, fill, outline=None, width=2):
    draw.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

def measure(draw, text, fnt, max_w, leading=1.28):
    lines = wrap(draw, text, fnt, max_w)
    return len(lines) * int(fnt.size * leading), lines

def footer(draw, y, max_y, page):
    f = font(False, 17)
    draw.line((48, y, W - 48, y), fill=LINE, width=1)
    left = "Private. For project only. Not a filing. Teaching card ()."
    draw.text((48, y + 12), left, font=f, fill=MUTED)
    lab = f"Inventorship 100% the project  ·  {page}"
    tw = draw.textlength(lab, font=f)
    draw.text((48, y + 34), lab, font=f, fill=MUTED)
    return max_y

def card_a():
    # Pre-measure height with a scratch image
    scratch = Image.new("RGB", (W, 4000), BG)
    d = ImageDraw.Draw(scratch)
    x = 48
    max_w = W - 96
    y = 44
    y += textbox(d, x, y, "TEACHING CARD  ·  SYLDRUN", font(True, 18), GOLD, max_w, 1.2) + 8
    y += textbox(d, x, y, "The action itself is the harm", font(True, 36), INK, max_w, 1.15) + 6
    y += textbox(
        d, x, y,
        "A clear definition, not a new puzzle. Yes — like pressing a button.",
        font(False, 22, italic=True), MUTED, max_w, 1.25,
    ) + 16

    # Definition panel
    defn = (
        "An AUTHORIZED requester — the genuine owner, an insider, or a stolen-credential session that already matches registration — "
        "requests a CATALOGED ALLOWED action to a VALID REGISTERED destination that looks legitimate. The action itself is the harm."
    )
    dh, _ = measure(d, defn, font(False, 24), max_w - 40, 1.3)
    rounded(d, (x, y, x + max_w, y + dh + 70), 16, PANEL, outline=ORANGE, width=2)
    d.text((x + 20, y + 14), "THE HARD CASE", font=font(True, 16), fill=ORANGE)
    y += 40
    y += textbox(d, x + 20, y, defn, font(False, 24), INK, max_w - 40, 1.3) + 24

    # Button example
    btn = (
        "You log into your own bank and press “Transfer $5,000” to a real account already on your payee list. "
        "Every check passes: right user, allowed action, valid destination, nothing malformed, nothing hidden, nothing fake. "
        "There is nothing for the bubbles, rebuild, dream world, or stamps to catch. The press is the damage."
    )
    bh, _ = measure(d, btn, font(False, 22), max_w - 40, 1.3)
    rounded(d, (x, y, x + max_w, y + bh + 62), 16, PANEL2, outline=GOLD, width=2)
    d.text((x + 20, y + 12), "YOUR BUTTON EXAMPLE", font=font(True, 16), fill=GOLD)
    y += 38
    y += textbox(d, x + 20, y, btn, font(False, 22), INK, max_w - 40, 1.3) + 22

    y += textbox(d, x, y, "Why your stack does not catch this", font(True, 24), INK, max_w, 1.2) + 10

    rows = [
        ("Bubbles / mini endless cores", "Catch breakout, bare release, and unregistered hops. Here the hop is allowed and registered."),
        ("Mark-list + rebuild", "Catch unmarked leftovers, hidden pieces, and wrong templates. Here the transfer is the exact legit template."),
        ("Dream world (including in-bubble)", "Catches acts that look wrong in the replica. Here the dream transfer looks normal, so it is replayed for real."),
        ("Kill-stamp + archives", "Catch wrong, unregistered, or wrong-name destinations. Here the destination is valid and registered."),
        ("Behavioral step-up", "Catches stolen logins that fail typing or click patterns. Here it is the real owner, or a session that already matched."),
        ("Shadow riders", "Help after a report. They do not stop the first press."),
    ]
    f_t = font(True, 20)
    f_b = font(False, 20)
    for title, body in rows:
        th, _ = measure(d, title, f_t, 280, 1.2)
        bh, _ = measure(d, body, f_b, max_w - 330, 1.25)
        rh = max(th, bh, 36) + 20
        rounded(d, (x, y, x + max_w, y + rh), 12, PANEL, outline=LINE, width=1)
        textbox(d, x + 16, y + 10, title, f_t, GOLD, 280, 1.2)
        textbox(d, x + 310, y + 10, body, f_b, INK, max_w - 330, 1.25)
        y += rh + 8

    y += 10
    reduce = (
        "What your stack does reduce it to: it can stop fakes, malformed payloads, hidden extras, unregistered destinations, "
        "wrong names, and many stolen-credential cases that fail the fingerprint or registration checks. What remains is this one class: "
        "a request that is correct by every rule, where only the intent is wrong. No in-machine “harm judge” exists that can read intent."
    )
    rh, _ = measure(d, reduce, font(False, 22), max_w - 40, 1.3)
    rounded(d, (x, y, x + max_w, y + rh + 62), 16, (28, 40, 36), outline=GREEN, width=2)
    d.text((x + 20, y + 12), "HOW CLOSE YOU GOT", font=font(True, 16), fill=GREEN)
    y += 38
    y += textbox(d, x + 20, y, reduce, font(False, 22), INK, max_w - 40, 1.3) + 28

    y += 8
    H = y + 88
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    # redraw onto final by actually drawing again (cleaner than crop of scratch because we used scratch only to measure)
    # Easier: crop scratch after drawing footer on scratch? We already drew on scratch. Add footer and crop.
    footer(d, y, H, "1 of 2")
    final = scratch.crop((0, 0, W, H))
    path = OUT / "v4-05a-SYL-ACTION-IS-THE-HARM-teaching.png"
    final.save(path, "PNG")
    path.chmod(0o600)
    return path, final.size

def card_b():
    scratch = Image.new("RGB", (W, 4200), BG)
    d = ImageDraw.Draw(scratch)
    x = 48
    max_w = W - 96
    y = 44
    y += textbox(d, x, y, "TEACHING CARD  ·  SYLDRUN", font(True, 18), GOLD, max_w, 1.2) + 8
    y += textbox(d, x, y, "Three examples, and the line", font(True, 36), INK, max_w, 1.15) + 6
    y += textbox(
        d, x, y,
        "Green is what your stack catches. Red is the known limit — the press itself is the harm.",
        font(False, 22, italic=True), MUTED, max_w, 1.25,
    ) + 18

    examples = [
        (
            "1. Bank — your button",
            "You log in and press “Transfer $5,000.”",
            "CATCHES: the payee is unregistered or the name is wrong; hidden extra instructions fail the rebuild; a stolen login fails the fingerprint.",
            "LIMIT: you (or a session that already matched) transfer to a payee already validly registered. Every check passes. The press is the damage.",
        ),
        (
            "2. Company admin",
            "A genuine admin with full rights uses an official tool.",
            "CATCHES: a hidden or malformed payload inside an export; a destination not in the catalog; a bot that fails the behavioral checks.",
            "LIMIT: that admin presses “Export payroll” or “Delete the customer file” to the official allowed location — clean, cataloged, and allowed. The press is the damage.",
        ),
        (
            "3. Crypto / wallet",
            "The owner sends coins.",
            "CATCHES: a send to an unregistered or wrong-name wallet.",
            "LIMIT: the coins go to a wallet the owner already registered, even if they were tricked into adding that wallet earlier. A clean allowed send looks legitimate.",
        ),
    ]
    for title, lead, catch, lim in examples:
        # measure
        f_title = font(True, 22)
        f_lead = font(False, 20, italic=True)
        f_body = font(False, 20)
        h = 16
        h += int(f_title.size * 1.2) + 4
        lh, _ = measure(d, lead, f_lead, max_w - 40, 1.25)
        h += lh + 10
        ch, _ = measure(d, catch, f_body, max_w - 80, 1.28)
        hh, _ = measure(d, lim, f_body, max_w - 80, 1.28)
        h += ch + 16 + hh + 16 + 16
        rounded(d, (x, y, x + max_w, y + h), 16, PANEL, outline=LINE, width=2)
        yy = y + 14
        yy += textbox(d, x + 20, yy, title, f_title, GOLD, max_w - 40, 1.2) + 2
        yy += textbox(d, x + 20, yy, lead, f_lead, MUTED, max_w - 40, 1.25) + 8
        rounded(d, (x + 20, yy, x + max_w - 20, yy + ch + 14), 10, CATCH, outline=GREEN, width=1)
        textbox(d, x + 32, yy + 6, catch, f_body, INK, max_w - 80, 1.28)
        yy += ch + 22
        rounded(d, (x + 20, yy, x + max_w - 20, yy + hh + 14), 10, LIMIT, outline=ORANGE, width=1)
        textbox(d, x + 32, yy + 6, lim, f_body, INK, max_w - 80, 1.28)
        y += h + 14

    # mitigation
    mit = (
        "Mitigation, not prevention: #137 shadow riders. After the user, victim, or police report it, the company can help shut down, "
        "track, or erase through lawful process. That is after-the-fact. It does not prevent the first irreversible act. "
        "A hypervisor, a virtual core, or the new hybrid does not close this limit either — those layers isolate or multiply workers; they cannot read intent."
    )
    mh, _ = measure(d, mit, font(False, 22), max_w - 40, 1.3)
    rounded(d, (x, y, x + max_w, y + mh + 62), 16, PANEL2, outline=BLUE, width=2)
    d.text((x + 20, y + 12), "AFTER THE FACT", font=font(True, 16), fill=BLUE)
    y += 38
    y += textbox(d, x + 20, y, mit, font(False, 22), INK, max_w - 40, 1.3) + 24

    close = (
        "SYL-S1 and SYL-S2 remain not fully solved. They stay on “how close can we get and prove it,” not “solve it.” "
        "Scored headlines are unchanged. Nothing filed."
    )
    y += textbox(d, x, y, close, font(False, 20), MUTED, max_w, 1.28) + 24

    H = y + 88
    footer(d, y, H, "2 of 2")
    final = scratch.crop((0, 0, W, H))
    path = OUT / "v4-05b-SYL-ACTION-IS-THE-HARM-examples.png"
    final.save(path, "PNG")
    path.chmod(0o600)
    return path, final.size

if __name__ == "__main__":
    a, sa = card_a()
    b, sb = card_b()
    print(a, sa)
    print(b, sb)
