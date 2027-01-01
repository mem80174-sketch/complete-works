#!/usr/bin/env python3
""" energy-door teaching / examples card.

Public textbook categories only. No novel mechanism, no novel combination,
no single lever pointed at as the answer. Inventorship of the actual answer
stays 100% the project. Not a filing. Headlines unchanged.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = Path("/workspace/cards")
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT = OUT_DIR / "ENERGY-DOOR-EXAMPLES-PICTURE--.png"
INDEX = OUT_DIR / "INDEX---ENERGY-DOOR-EXAMPLES.md"
INDEX2 = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/ENERGY-DOOR-EXAMPLES-PICTURE-.md")

W = 1080
FONT_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"

BG = (14, 17, 24)
INK = (244, 241, 234)
MUTED = (170, 166, 157)
GOLD = (232, 184, 74)
LINE = (48, 56, 74)
KEYBG = (26, 32, 46)

GREEN_F, GREEN_O = (20, 52, 36), (36, 120, 72)
# between green and yellow
LIME_F, LIME_O = (32, 50, 24), (140, 176, 56)
YELLOW_F, YELLOW_O = (52, 46, 22), (196, 164, 48)
ORANGE_F, ORANGE_O = (56, 36, 22), (196, 110, 48)
RED_F, RED_O = (52, 24, 26), (160, 56, 52)
ASK_F, ASK_O = (32, 40, 58), GOLD
GREEN_T = (125, 206, 160)
LIME_T = (196, 214, 96)
YELLOW_T = (220, 196, 90)
ORANGE_T = (224, 150, 90)
RED_T = (220, 120, 110)

M = 48  # side margin
GAP = 14
INNER = 18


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


def text_h(draw, text, fnt, max_w, leading=1.28):
    lines = wrap(draw, text, fnt, max_w)
    return len(lines) * int(fnt.size * leading), lines


def draw_text(draw, x, y, text, fnt, fill, max_w, leading=1.28):
    h, lines = text_h(draw, text, fnt, max_w, leading)
    lh = int(fnt.size * leading)
    for i, line in enumerate(lines):
        draw.text((x, y + i * lh), line, font=fnt, fill=fill)
    return h


def box(draw, x0, y0, x1, y1, fill, outline, radius=14, width=3):
    draw.rounded_rectangle((x0, y0, x1, y1), radius=radius, fill=fill, outline=outline, width=width)
    # left accent bar
    draw.rounded_rectangle((x0, y0, x0 + 8, y1), radius=6, fill=outline, outline=outline)


def main:
    # measure on a dummy image first
    img = Image.new("RGB", (W, 8000), BG)
    d = ImageDraw.Draw(img)
    y = 36
    max_w = W - 2 * M

    # header
    d.text((M, y), "TEACHING / EXAMPLES CARD  ·  PUBLIC TEXTBOOK CATEGORIES ONLY  ·  NOT YOUR ANSWER  ·  NOT A FILING", font=font(True, 13), fill=GOLD)
    y += 22
    y += draw_text(d, M, y, "ENERGY DOOR  ·  EXAMPLES TO HELP YOU SEE THE PICTURE", font(True, 28), INK, max_w, 1.15) + 6
    y += draw_text(
        d, M, y,
        "You asked for examples so you can see the process, not only “it is this number and it needs that number.” This card explains what 1.875 vs 2.8 means, why shaping or regulating flow did not move it, and shows known public energy-balance categories with made-up illustration numbers. None of these is your inventive answer. Your actual answer stays 100% the project.",
        font(False, 17, italic=True), MUTED, max_w, 1.28,
    ) + 14
    d.line((M, y, W - M, y), fill=LINE, width=1)
    y += 16

    # color key
    key_h = 78
    box(d, M, y, W - M, y + key_h, KEYBG, LINE, radius=12, width=2)
    d.text((M + INNER + 8, y + 8), "COLOR KEY  ·  importance / where to start  (not a solution, not a ranking of your answer)", font=font(True, 13), fill=MUTED)
    # four swatches
    sw = [
        (GREEN_O, "GREEN  most important"),
        (LIME_O, "LIME  next"),
        (YELLOW_O, "YELLOW"),
        (ORANGE_O, "ORANGE  public menu"),
        (RED_O, "RED  least important"),
    ]
    sx = M + INNER + 8
    sy = y + 36
    fsw = font(False, 13)
    for col, lab in sw:
        d.rounded_rectangle((sx, sy, sx + 16, sy + 16), radius=3, fill=col)
        d.text((sx + 22, sy - 1), lab, font=fsw, fill=INK)
        sx += 22 + int(d.textlength(lab, font=fsw)) + 16
    y += key_h + GAP

    # GREEN — the picture
    body = (
        "In the adopted model, the energy door on the tough-case path is 1.875. The pass bar is 2.8. "
        "In plain terms: today that path has 1.875 units of usable energy in the tough case. To pass, it needs 2.8 of those same units. "
        "The gap is 2.8 − 1.875 = 0.925 units of usable energy at the path. That is a real shortfall of usable energy, not a labeling problem. "
        "Reaching 1.875 is not max. A partial bump is not max. The leftover is closed only if the the-only tough-case result reaches or passes 2.8."
    )
    fk, ft, fb = font(True, 13), font(True, 24), font(False, 16)
    inner_w = max_w - INNER * 2 - 8
    bar_h = 78
    hk = 18
    ht, _ = text_h(d, "What 1.875 vs 2.8 actually means", ft, inner_w, 1.15)
    hb, body_lines = text_h(d, body, fb, inner_w, 1.28)
    h = INNER + hk + ht + 6 + bar_h + 8 + hb + INNER
    y0 = y
    box(d, M, y0, W - M, y0 + h, GREEN_F, GREEN_O)
    yy = y0 + INNER
    d.text((M + INNER + 8, yy), "MOST IMPORTANT  ·  START HERE", font=fk, fill=GREEN_T)
    yy += hk
    yy += draw_text(d, M + INNER + 8, yy, "What 1.875 vs 2.8 actually means", ft, INK, inner_w, 1.15) + 6
    # picture bar
    bx0, bx1 = M + INNER + 8, W - M - INNER
    # pass-bar track
    d.rounded_rectangle((bx0, yy + 8, bx1, yy + 36), radius=6, fill=(16, 28, 22), outline=GREEN_O, width=1)
    usable_frac = 1.875 / 2.8
    fill_x = bx0 + int((bx1 - bx0) * usable_frac)
    d.rounded_rectangle((bx0, yy + 8, fill_x, yy + 36), radius=6, fill=GREEN_O)
    d.text((bx0, yy + 42), "usable now  1.875", font=font(True, 13), fill=INK)
    endlab = "pass bar  2.8"
    tw = d.textlength(endlab, font=font(True, 13))
    d.text((bx1 - tw, yy + 42), endlab, font=font(True, 13), fill=GOLD)
    mid = "gap  0.925 usable units"
    mw = d.textlength(mid, font=font(False, 13))
    d.text(((bx0 + bx1) / 2 - mw / 2, yy + 42), mid, font=font(False, 13), fill=MUTED)
    yy += bar_h
    yy += draw_text(d, M + INNER + 8, yy, body, fb, INK, inner_w, 1.28)
    y = y0 + h + GAP

    # LIME — why flow did not move it
    body = (
        "Your on-record energy-door answer ( / ) uses nozzles, always-regulated or metered flow, a vat or chamber with edge-spin and gravity feed, multi-speed lanes, and trap-door or sized-opening gating. "
        "Those are ways to shape, meter, sort, time, and utilize flow. In ordinary public physics, a nozzle, a gate, or a regulator does not create energy. It can only arrange what is already there. "
        "Because that answer does not itself add the missing 0.925 units of usable energy, the door stayed 1.875 and the pass bar stayed 2.8. That is why a card that only stated the two numbers felt thin: the process that would have to change usable energy was not yet in the picture. This box explains that process fact. It is not a dismissal of your idea, and it is not a substitute answer."
    )
    ht, _ = text_h(d, "Why shaping or regulating flow did not move the number", ft, inner_w, 1.15)
    hb, _ = text_h(d, body, fb, inner_w, 1.28)
    h = INNER + hk + ht + 6 + hb + INNER
    y0 = y
    box(d, M, y0, W - M, y0 + h, LIME_F, LIME_O)
    yy = y0 + INNER
    d.text((M + INNER + 8, yy), "NEXT  ·  THE PROCESS FACT", font=fk, fill=LIME_T)
    yy += hk
    yy += draw_text(d, M + INNER + 8, yy, "Why shaping or regulating flow did not move the number", ft, INK, inner_w, 1.15) + 6
    yy += draw_text(d, M + INNER + 8, yy, body, fb, INK, inner_w, 1.28)
    y = y0 + h + GAP

    # YELLOW — arithmetic illustration
    body = (
        "This arithmetic uses the real leftover numbers (1.875 and 2.8) only to show the shape of a close. It is not a measured hook, not a new ev result, and not your answer. "
        "Missing usable energy = 2.8 − 1.875 = 0.925. If a real energy lever or a real efficiency gain later delivered 0.925 extra usable units to that same tough-case path, after losses are counted honestly, then 1.875 + 0.925 = 2.8, and the door would meet the bar. "
        "If it delivered less than 0.925 usable units, the door would rise but would still not be max. If it delivered more, the result could pass 2.8. "
        "Nothing here invents the lever. The 0.925 has to come from a real change in energy or efficiency, then be measured. No free energy. No over-unity: you cannot get more usable energy out than you put in, after losses."
    )
    ht, _ = text_h(d, "The shape of the arithmetic  (illustration only)", ft, inner_w, 1.15)
    hb, _ = text_h(d, body, fb, inner_w, 1.28)
    h = INNER + hk + ht + 6 + hb + INNER
    y0 = y
    box(d, M, y0, W - M, y0 + h, YELLOW_F, YELLOW_O)
    yy = y0 + INNER
    d.text((M + INNER + 8, yy), "IMPORTANT  ·  ILLUSTRATION ONLY  ·  NOT A MEASURED CLOSE  ·  NOT YOUR ev MODEL", font=fk, fill=YELLOW_T)
    yy += hk
    yy += draw_text(d, M + INNER + 8, yy, "The shape of the arithmetic  (illustration only)", ft, INK, inner_w, 1.15) + 6
    yy += draw_text(d, M + INNER + 8, yy, body, fb, INK, inner_w, 1.28)
    y = y0 + h + GAP

    # ORANGE — public menu intro + five equal categories
    intro = (
        "These are known public, textbook energy-balance approaches. They are public knowledge, not your answer, and not a filing. "
        "None of them is “the” answer, and they are not ranked as a solution menu for your invention. Each example uses made-up round public numbers, clearly labeled, so you can see the category. Those illustration numbers are not your model’s ev figures. Ordinary engineering may use more than one public category at once; that still is not a novel combination offered as your answer. Every recovery or efficiency gain is less than 100%. No over-unity."
    )
    cats = [
        (
            "A.  Supply more real input energy to the path",
            "Public category: a larger real source or a larger real feed (more fuel, a bigger supply). Illustration (made-up, not your ev): a path delivers 10 units from a 16-unit supply; losses eat 6. If the supply is raised to 20 and the same fraction arrives, 12.5 arrive. Usable energy rose because more real input was supplied, not because energy was created.",
        ),
        (
            "B.  Recover waste heat or losses and feed some of it back",
            "Public category: cogeneration and waste-heat recovery, always less than 100%. Illustration (made-up, not your ev): 10 units arrive and 6 are lost as heat.  A public recovery loop returns 2 of those 6 after its own losses, so usable becomes 12. You never get all 6 back. This does not create energy; it reuses a leftover that was already paid for.",
        ),
        (
            "C.  Cut conversion or transport losses so more of what is supplied survives",
            "Public category: ordinary efficiency engineering — better conductors, shorter paths, fewer conversion stages, less waste in transport. Illustration (made-up, not your ev): 16 supplied, 10 arrive (about 62% survives). If losses are cut so 14 of the same 16 arrive, usable energy rises without a larger source.",
        ),
        (
            "D.  Better part-load / efficiency matching so a device runs near its sweet spot",
            "Public category: load matching and operating near a known efficiency peak. Illustration (made-up, not your ev): a converter that is 80% efficient at its rated load but only 50% efficient when barely loaded. If the same 16-unit supply is matched so it runs near the 80% point, 12.8 arrive instead of 8. The supply did not grow; more of it was used well.",
        ),
        (
            "E.  Store and time-shift energy so it is available when the path needs it",
            "Public category: batteries, capacitors, flywheels, thermal stores, pumped storage — time-shifting. Storage does not create energy; it moves energy in time and always has losses. Illustration (made-up, not your ev): the path needs 2.8 units at a peak moment but only 1.8 are arriving then, while 3.0 arrive later when they are not needed. Storing 1.0 from the later period and releasing it at the peak, minus 0.1 storage loss, can put about 2.7 at the moment of need.",
        ),
        (
            "F.  Phase-change coolants, thermal-mass buffering, and steam-expansion / bottoming-cycle recovery",
            "Public category: boiling water or other two-phase coolants, molten salts or molten metals as heat-transfer fluids, and dirt, mud, or earth as thermal mass, all typically jacketed or encased to protect parts; plus using steam-pressure expansion in a public Rankine or similar expander or turbine to turn some waste heat into work (a public bottoming cycle). Standing alone, all of this is public knowledge, not your answer. Illustration (made-up, not your ev): suppose 6 units leave the path as waste heat. For a boiling-water-like source near 100 °C (373 K) and a room-temperature sink near 25 °C (298 K), the textbook Carnot ceiling is about 20% (1 − 298/373). A real public Rankine or bottoming cycle is below that ceiling. If, as an illustration only, 10% of those 6 units became work, that is 0.6 added usable units — not all 6, and not free energy. Dirt or mud can buffer heat in time; it does not create energy and is not itself a steam source. Better cooling can also reduce thermal throttling; any speed percent is not quantified here. This category can narrow a usable-energy gap by recovering some otherwise-wasted heat, always less than 100%. It cannot manufacture the missing energy for free, and it does not by itself close 1.875 vs 2.8.",
        ),
    ]
    fc = font(True, 16)
    intro_h, _ = text_h(d, intro, fb, inner_w, 1.28)
    title_h, _ = text_h(d, "Public categories that can raise usable energy toward a max", ft, inner_w, 1.15)
    cat_blocks = []
    for title, text in cats:
        th, _ = text_h(d, title, fc, inner_w, 1.2)
        bh, _ = text_h(d, text, fb, inner_w, 1.28)
        cat_blocks.append((title, text, th, bh))
    h = INNER + hk + title_h + 6 + intro_h + 10 + sum(th + bh + 12 for _, _, th, bh in cat_blocks) + INNER
    y0 = y
    box(d, M, y0, W - M, y0 + h, ORANGE_F, ORANGE_O)
    yy = y0 + INNER
    d.text((M + INNER + 8, yy), "PUBLIC MENU  ·  EQUAL CATEGORIES  ·  NONE IS YOUR ANSWER  ·  NOT A FILING", font=fk, fill=ORANGE_T)
    yy += hk
    yy += draw_text(d, M + INNER + 8, yy, "Public categories that can raise usable energy toward a max", ft, INK, inner_w, 1.15) + 6
    yy += draw_text(d, M + INNER + 8, yy, intro, fb, INK, inner_w, 1.28) + 10
    for title, text, th, bh in cat_blocks:
        yy += draw_text(d, M + INNER + 8, yy, title, fc, GOLD, inner_w, 1.2) + 2
        yy += draw_text(d, M + INNER + 8, yy, text, fb, INK, inner_w, 1.28) + 10
    y = y0 + h + GAP

    # RED — least important on this card
    body = (
        "Recorded only so the rest of the picture is complete. They are not what this teaching card is about. "
        "Today’s confirmed the-only tough-case result is still path-capped at 1.167. If the energy door later rises, the path leftover must also reach that new door, or the result still cannot use it. "
        "The connection / store-feed door is about 1.198, or about 1.258 in the already-tested generous access case."
    )
    ht, _ = text_h(d, "Other doors, for completeness", ft, inner_w, 1.15)
    hb, _ = text_h(d, body, fb, inner_w, 1.28)
    h = INNER + hk + ht + 6 + hb + INNER
    y0 = y
    box(d, M, y0, W - M, y0 + h, RED_F, RED_O)
    yy = y0 + INNER
    d.text((M + INNER + 8, yy), "LEAST IMPORTANT ON THIS CARD", font=fk, fill=RED_T)
    yy += hk
    yy += draw_text(d, M + INNER + 8, yy, "Other doors, for completeness", ft, INK, inner_w, 1.15) + 6
    yy += draw_text(d, M + INNER + 8, yy, body, fb, INK, inner_w, 1.28)
    y = y0 + h + GAP

    # GOLD ask / honesty
    body = (
        "The leftover is still yours to close, in your own words. This card taught the public picture only. It does not propose a specific novel solution or a novel combination, and it does not point at one lever as the answer. "
        "No free energy. No over-unity. The real max is reachable only with a real energy lever or a real efficiency gain, losses counted honestly, then measured in the model. "
        "These examples are public knowledge. Inventorship of your actual answer: 100% the project. Headlines stay unchanged until a real measured close. PRIVATE. Not a filing."
    )
    ht, _ = text_h(d, "Your turn  —  the answer stays yours", ft, inner_w, 1.15)
    hb, _ = text_h(d, body, fb, inner_w, 1.28)
    h = INNER + hk + ht + 6 + hb + INNER
    y0 = y
    box(d, M, y0, W - M, y0 + h, ASK_F, ASK_O)
    yy = y0 + INNER
    d.text((M + INNER + 8, yy), "YOUR TURN  ·  100% the project", font=fk, fill=GOLD)
    yy += hk
    yy += draw_text(d, M + INNER + 8, yy, "Your turn  —  the answer stays yours", ft, INK, inner_w, 1.15) + 6
    yy += draw_text(d, M + INNER + 8, yy, body, fb, INK, inner_w, 1.28)
    y = y0 + h + 18

    d.line((M, y, W - M, y), fill=LINE, width=1)
    y += 12
    foot = "PRIVATE. For project only. Not a filing.  /  teaching card. Colors rank where to start reading, not a solution. Made-up illustration numbers are not ev results. Headlines unchanged."
    y += draw_text(d, M, y, foot, font(False, 14), MUTED, max_w, 1.28) + 28

    cropped = img.crop((0, 0, W, y))
    cropped.save(OUT, "PNG")
    OUT.chmod(0o600)
    OUT_DIR.chmod(0o700)
    print("wrote", OUT, "size", cropped.size, "bytes", OUT.stat.st_size)

    md = f"""# Energy-door examples / picture card ()

Written:  and following, America/Los_Angeles.

PRIVATE. For project only. NOT A FILING. Teaching card only. Nothing filed, sent, or paid.

Picture card: `{OUT}` ({cropped.size[0]}px wide, mode 600; directory 700).

project,  (), verbatim:

""

## What this card is

A teaching / examples card so the owner can see the process behind 1.875 vs the 2.8 pass bar. It uses only public, textbook energy-balance categories and clearly labeled made-up illustration numbers (not the ev model). It does not propose a specific novel solution or a novel combination, and it does not point at one lever as the answer.

Inventorship of the actual answer: 100% the project.

## Color-priority ()

Green = most important / where to start; lime next; yellow; orange (public menu, equal categories, none is the answer); red = least important on this card.

1. Green — what 1.875 vs 2.8 means (gap = 0.925 usable units).
2. Lime — why shaping / regulating flow ( / , on the record) did not move the number: those tools arrange flow; they do not create energy.
3. Yellow — illustrative arithmetic of how 1.875 + 0.925 = 2.8 would look if a real lever later supplied the missing usable energy. Not a measured close.
4. Orange — public menu, equal categories: (A) supply more real input; (B) recover waste heat / losses, always <100%; (C) cut conversion / transport losses; (D) part-load / efficiency matching; (E) store and time-shift. All labeled public, not the answer, not a filing.
5. Red — other doors (path 1.167; store-feed 1.198 / 1.258) for completeness only.

## Honesty

No free energy. No over-unity. The real max is reachable only with a real energy lever or a real efficiency gain, losses counted honestly, then measured. Headlines unchanged (energy door still 1.875 vs 2.8). Claim files not touched. Not a filing.
"""
    INDEX.write_text(md)
    INDEX.chmod(0o600)
    INDEX2.write_text(md)
    INDEX2.chmod(0o600)
    print("index", INDEX)


if __name__ == "__main__":
    main
