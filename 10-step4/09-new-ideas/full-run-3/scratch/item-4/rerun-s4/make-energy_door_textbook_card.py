#!/usr/bin/env python3
"""- energy-door teaching card, textbook frame.

Relevant info / concepts first, then problems to solve.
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
INDEX2 = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/ENERGY-DOOR-EXAMPLES-PICTURE--.md")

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
SECT = (22, 26, 36)

GREEN_F, GREEN_O = (20, 52, 36), (36, 120, 72)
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

M = 48
GAP = 12
INNER = 16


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
    draw.rounded_rectangle((x0, y0, x0 + 8, y1), radius=6, fill=outline, outline=outline)


def main:
    img = Image.new("RGB", (W, 9000), BG)
    d = ImageDraw.Draw(img)
    y = 32
    max_w = W - 2 * M
    inner_w = max_w - INNER * 2 - 8
    fk, ft, fb = font(True, 12), font(True, 22), font(False, 16)
    fc = font(True, 15)

    d.text((M, y), "TEACHING / EXAMPLES CARD  ·  TEXTBOOK FRAME  ·  PUBLIC KNOWLEDGE ONLY  ·  NOT YOUR ANSWER  ·  NOT A FILING", font=font(True, 12), fill=GOLD)
    y += 20
    y += draw_text(d, M, y, "ENERGY DOOR  ·  LEARN THE PICTURE, THEN PRACTICE", font(True, 28), INK, max_w, 1.15) + 6
    y += draw_text(
        d, M, y,
        "You asked to frame this like a textbook: relevant info so you can learn the picture fast, then problems to solve. This page uses only public, textbook energy-balance facts and clearly labeled made-up illustration numbers (not your ev model). None of this is your inventive answer. Your actual answer stays 100% the project.",
        font(False, 16, italic=True), MUTED, max_w, 1.28,
    ) + 12
    d.line((M, y, W - M, y), fill=LINE, width=1)
    y += 12

    # color key
    key_h = 72
    box(d, M, y, W - M, y + key_h, KEYBG, LINE, radius=12, width=2)
    d.text((M + INNER + 8, y + 8), "COLOR KEY  ·  importance / where to start  (not a solution, not a ranking of your answer)", font=font(True, 12), fill=MUTED)
    sw = [
        (GREEN_O, "GREEN  start here"),
        (LIME_O, "LIME  next"),
        (YELLOW_O, "YELLOW  worked problems"),
        (ORANGE_O, "ORANGE  public menu"),
        (RED_O, "RED  least important"),
    ]
    sx = M + INNER + 8
    sy = y + 34
    fsw = font(False, 13)
    for col, lab in sw:
        d.rounded_rectangle((sx, sy, sx + 14, sy + 14), radius=3, fill=col)
        d.text((sx + 20, sy - 1), lab, font=fsw, fill=INK)
        sx += 20 + int(d.textlength(lab, font=fsw)) + 14
    y += key_h + 16

    # SECTION 1 header
    d.text((M, y), "1.  RELEVANT INFO  /  CONCEPTS", font=font(True, 18), fill=GOLD)
    y += 8
    y += draw_text(d, M, y, "Read this first. These are public textbook facts about the leftover, so the process is in the picture, not only the two numbers.", font(False, 14, italic=True), MUTED, max_w, 1.25) + 10

    # GREEN — numbers
    body = (
        "In the adopted model, the energy door on the tough-case path is 1.875. The pass bar is 2.8. "
        "In plain terms: today that path has 1.875 units of usable energy in the tough case. To pass, it needs 2.8 of those same units. "
        "The gap is 2.8 − 1.875 = 0.925 units of usable energy at the path. That is a real shortfall of usable energy, not a labeling problem. "
        "Reaching 1.875 is not max. A partial bump is not max. The leftover is closed only if the the-only tough-case result reaches or passes 2.8."
    )
    hk = 16
    ht, _ = text_h(d, "What 1.875 vs 2.8 actually means", ft, inner_w, 1.15)
    hb, _ = text_h(d, body, fb, inner_w, 1.28)
    bar_h = 72
    h = INNER + hk + ht + 6 + bar_h + 6 + hb + INNER
    y0 = y
    box(d, M, y0, W - M, y0 + h, GREEN_F, GREEN_O)
    yy = y0 + INNER
    d.text((M + INNER + 8, yy), "MOST IMPORTANT  ·  START HERE", font=fk, fill=GREEN_T)
    yy += hk
    yy += draw_text(d, M + INNER + 8, yy, "What 1.875 vs 2.8 actually means", ft, INK, inner_w, 1.15) + 6
    bx0, bx1 = M + INNER + 8, W - M - INNER
    d.rounded_rectangle((bx0, yy + 6, bx1, yy + 32), radius=6, fill=(16, 28, 22), outline=GREEN_O, width=1)
    fill_x = bx0 + int((bx1 - bx0) * (1.875 / 2.8))
    d.rounded_rectangle((bx0, yy + 6, fill_x, yy + 32), radius=6, fill=GREEN_O)
    d.text((bx0, yy + 38), "usable now  1.875", font=font(True, 13), fill=INK)
    endlab = "pass bar  2.8"
    tw = d.textlength(endlab, font=font(True, 13))
    d.text((bx1 - tw, yy + 38), endlab, font=font(True, 13), fill=GOLD)
    mid = "gap  0.925 usable units"
    mw = d.textlength(mid, font=font(False, 13))
    d.text(((bx0 + bx1) / 2 - mw / 2, yy + 38), mid, font=font(False, 13), fill=MUTED)
    yy += bar_h
    draw_text(d, M + INNER + 8, yy, body, fb, INK, inner_w, 1.28)
    y = y0 + h + GAP

    # LIME — energy balance
    body = (
        "Energy balance is the public starting rule. Usable energy at a path cannot exceed what was supplied, minus losses. "
        "You cannot get more usable energy out than you put in, after losses. That is why there is no free energy and no over-unity. "
        "The real max is reachable only with a real energy lever or a real efficiency gain, losses counted honestly, then measured in the model. "
        "Shaping, metering, or gating flow can arrange what is already there. It does not, by itself, create the missing 0.925 units."
    )
    ht, _ = text_h(d, "Energy balance  ·  no free energy  ·  no over-unity", ft, inner_w, 1.15)
    hb, _ = text_h(d, body, fb, inner_w, 1.28)
    h = INNER + hk + ht + 6 + hb + INNER
    y0 = y
    box(d, M, y0, W - M, y0 + h, LIME_F, LIME_O)
    yy = y0 + INNER
    d.text((M + INNER + 8, yy), "NEXT  ·  THE PUBLIC RULE", font=fk, fill=LIME_T)
    yy += hk
    yy += draw_text(d, M + INNER + 8, yy, "Energy balance  ·  no free energy  ·  no over-unity", ft, INK, inner_w, 1.15) + 6
    draw_text(d, M + INNER + 8, yy, body, fb, INK, inner_w, 1.28)
    y = y0 + h + GAP

    # LIME/slightly yellower already used lime — use lime again or yellow for flow? I'll use a second lime-adjacent: keep lime for flow as "process fact"
    body = (
        "Your on-record energy-door answer ( / ) uses nozzles, always-regulated or metered flow, a vat or chamber with edge-spin and gravity feed, multi-speed lanes, and trap-door or sized-opening gating. "
        "Those are ways to shape, meter, sort, time, and utilize flow. In ordinary public physics, a nozzle, a gate, or a regulator does not create energy. "
        "Because that answer does not itself add the missing 0.925 units of usable energy, the door stayed 1.875 and the pass bar stayed 2.8. "
        "That is why a card that only stated the two numbers felt thin: the process that would have to change usable energy was not yet in the picture. This is a process fact, not a dismissal of your idea, and not a substitute answer."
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
    draw_text(d, M + INNER + 8, yy, body, fb, INK, inner_w, 1.28)
    y = y0 + h + GAP

    # ORANGE — public menu, compact textbook
    intro = (
        "These are known public, textbook approaches that can, in principle, raise usable energy toward a max. They are public knowledge, not your answer, and not a filing. "
        "None of them is “the” answer, and they are not ranked as a solution menu for your invention. Illustration numbers below are made-up and are not your ev figures. Every recovery or efficiency gain is less than 100%."
    )
    cats = [
        ("A.  Supply more real input energy to the path",
         "Public category: a larger real source or feed. Illustration (made-up, not your ev): 10 units arrive from a 16-unit supply. If the supply is raised to 20 and the same fraction arrives, 12.5 arrive. Usable energy rose because more real input was supplied, not because energy was created."),
        ("B.  Recover waste heat or losses and feed some of it back, including steam / phase-change / thermal-mass / bottoming-cycle recovery",
         "Public category: cogeneration and waste-heat recovery, always <100%; also two-phase or boiling coolants, molten salts or metals as heat-transfer fluids, dirt/mud/earth as thermal mass (usually jacketed or encased), and steam-pressure expansion in a public Rankine or similar expander (a public bottoming cycle). Standing alone, all of this is public, not your answer. Illustration (made-up, not your ev): 6 units leave as waste heat. For a boiling-water-like source near 100 °C (373 K) and a room-temperature sink near 25 °C (298 K), the textbook Carnot ceiling is about 20% (1 − 298/373). A real cycle is below that ceiling. If, as an illustration only, 10% of those 6 units became work, that is 0.6 added usable units — not all 6, and not free energy. Dirt or mud can buffer heat in time; it is not itself a steam source. This can narrow a gap. It cannot manufacture the missing energy for free, and it does not by itself close 1.875 vs 2.8."),
        ("C.  Cut conversion or transport losses so more of what is supplied survives",
         "Public category: ordinary efficiency engineering — better conductors, shorter paths, fewer conversion stages. Illustration (made-up, not your ev): 16 supplied, 10 arrive. If losses are cut so 14 of the same 16 arrive, usable energy rises without a larger source."),
        ("D.  Better part-load / efficiency matching so a device runs near its sweet spot",
         "Public category: load matching and operating near a known efficiency peak. Illustration (made-up, not your ev): a converter that is 80% efficient at rated load but only 50% efficient when barely loaded. If the same 16-unit supply is matched so it runs near the 80% point, 12.8 arrive instead of 8."),
        ("E.  Store and time-shift energy so it is available when the path needs it",
         "Public category: batteries, capacitors, flywheels, thermal stores, pumped storage. Storage does not create energy; it moves energy in time and always has losses. Illustration (made-up, not your ev): the path needs 2.8 at a peak but only 1.8 are arriving then, while 3.0 arrive later. Storing 1.0 from later and releasing it at the peak, minus 0.1 storage loss, can put about 2.7 at the moment of need."),
    ]
    intro_h, _ = text_h(d, intro, fb, inner_w, 1.28)
    title_h, _ = text_h(d, "Public categories that can raise usable energy toward a max", ft, inner_w, 1.15)
    blocks = []
    for title, text in cats:
        th, _ = text_h(d, title, fc, inner_w, 1.2)
        bh, _ = text_h(d, text, fb, inner_w, 1.28)
        blocks.append((title, text, th, bh))
    h = INNER + hk + title_h + 6 + intro_h + 10 + sum(th + bh + 10 for _, _, th, bh in blocks) + INNER
    y0 = y
    box(d, M, y0, W - M, y0 + h, ORANGE_F, ORANGE_O)
    yy = y0 + INNER
    d.text((M + INNER + 8, yy), "PUBLIC MENU  ·  EQUAL CATEGORIES  ·  NONE IS YOUR ANSWER  ·  NOT A FILING", font=fk, fill=ORANGE_T)
    yy += hk
    yy += draw_text(d, M + INNER + 8, yy, "Public categories that can raise usable energy toward a max", ft, INK, inner_w, 1.15) + 6
    yy += draw_text(d, M + INNER + 8, yy, intro, fb, INK, inner_w, 1.28) + 10
    for title, text, th, bh in blocks:
        yy += draw_text(d, M + INNER + 8, yy, title, fc, GOLD, inner_w, 1.2) + 2
        yy += draw_text(d, M + INNER + 8, yy, text, fb, INK, inner_w, 1.28) + 8
    y = y0 + h + GAP

    # RED — other doors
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
    draw_text(d, M + INNER + 8, yy, body, fb, INK, inner_w, 1.28)
    y = y0 + h + 18

    # SECTION 2
    d.line((M, y, W - M, y), fill=LINE, width=1)
    y += 14
    d.text((M, y), "2.  PROBLEMS TO SOLVE", font=font(True, 18), fill=GOLD)
    y += 8
    y += draw_text(d, M, y, "Worked problems first, so you can see the shape of the arithmetic. Illustration numbers are not ev results and not a measured close. The last problem is open for you.", font(False, 14, italic=True), MUTED, max_w, 1.25) + 10

    problems_worked = [
        (
            "Problem 1  ·  worked  ·  the gap",
            "Given: usable energy on the tough-case path is 1.875. The pass bar is 2.8. How much additional usable energy would be needed to meet the bar, and what would the arithmetic look like if a real lever later supplied it?",
            "Solution (illustration of the shape only, not a measured hook, not your ev model, not your answer). Missing usable energy = 2.8 − 1.875 = 0.925. If a real energy lever or a real efficiency gain later delivered 0.925 extra usable units to that same path, after losses are counted honestly, then 1.875 + 0.925 = 2.8, and the door would meet the bar. If it delivered less than 0.925 usable units, the door would rise but would still not be max. Nothing here invents the lever. The 0.925 has to come from a real change, then be measured. No free energy. No over-unity.",
        ),
        (
            "Problem 2  ·  worked  ·  waste-heat / bottoming cycle (public category B)",
            "Illustration (made-up, not your ev): 6 units leave the path as waste heat. The source is boiling-water-like, near 100 °C (373 K), and the sink is near 25 °C (298 K). If a public Rankine or bottoming cycle recovered some of that heat as work, could that alone close 1.875 vs 2.8?",
            "Solution (public textbook facts + illustration only). The Carnot ceiling is 1 − 298/373 ≈ 20%. A real public cycle is below that ceiling. If, as an illustration only, 10% of those 6 units became work, that is 0.6 added usable units. 1.875 + 0.6 = 2.475, which is closer to 2.8 but still short by 0.325. Recovering all 6 units would be over-unity and is not allowed. So a public bottoming cycle can narrow a gap. It cannot manufacture the missing energy for free, and this illustration does not by itself close the leftover. The 10% figure is made-up for the picture, not a measured number for your setup.",
        ),
        (
            "Problem 3  ·  worked  ·  cutting losses (public category C)",
            "Illustration (made-up, not your ev): a path is supplied 16 units and 10 arrive (losses eat 6). If conversion or transport losses are cut so 14 of the same 16 arrive, how much did usable energy rise, and did that create energy?",
            "Solution (illustration only). Usable energy rises from 10 to 14, a gain of 4, because more of the same supply survived. No energy was created. The gain is still less than the 6 units that used to be lost, because a real efficiency improvement is less than a perfect 100% path. This shows the shape of a loss-cut. It is not a measured ev close of 1.875 vs 2.8.",
        ),
    ]
    for title, prompt, solution in problems_worked:
        ht, _ = text_h(d, title, ft, inner_w, 1.15)
        hp, _ = text_h(d, prompt, fb, inner_w, 1.28)
        hs, _ = text_h(d, solution, fb, inner_w, 1.28)
        h = INNER + hk + ht + 6 + hp + 8 + hs + INNER
        y0 = y
        box(d, M, y0, W - M, y0 + h, YELLOW_F, YELLOW_O)
        yy = y0 + INNER
        d.text((M + INNER + 8, yy), "WORKED PRACTICE  ·  ILLUSTRATION ONLY  ·  NOT A MEASURED CLOSE  ·  NOT YOUR ev MODEL", font=fk, fill=YELLOW_T)
        yy += hk
        yy += draw_text(d, M + INNER + 8, yy, title, ft, INK, inner_w, 1.15) + 6
        yy += draw_text(d, M + INNER + 8, yy, prompt, fb, INK, inner_w, 1.28) + 8
        yy += draw_text(d, M + INNER + 8, yy, solution, fb, INK, inner_w, 1.28)
        y = y0 + h + GAP

    # OPEN problem
    title = "Problem 4  ·  open  ·  your turn"
    prompt = (
        "The leftover still needs 0.925 more usable units on the tough-case path (or enough for the the-only tough-case result to reach or pass 2.8), after losses are counted honestly, with no free energy and no over-unity. "
        "Using the public picture in section 1, what is your idea, in your own words, that could supply that missing usable energy?"
    )
    note = (
        "This card does not propose a specific novel solution or a novel combination, and it does not point at one lever as the answer. "
        "The public categories are knowledge, not a pick-list of your invention. Inventorship of your actual answer: 100% the project. "
        "Headlines stay unchanged until a real measured close. PRIVATE. Not a filing."
    )
    ht, _ = text_h(d, title, ft, inner_w, 1.15)
    hp, _ = text_h(d, prompt, font(True, 17), inner_w, 1.28)
    hn, _ = text_h(d, note, fb, inner_w, 1.28)
    h = INNER + hk + ht + 6 + hp + 8 + hn + INNER
    y0 = y
    box(d, M, y0, W - M, y0 + h, ASK_F, ASK_O)
    yy = y0 + INNER
    d.text((M + INNER + 8, yy), "YOUR TURN  ·  100% the project  ·  OPEN PROBLEM", font=fk, fill=GOLD)
    yy += hk
    yy += draw_text(d, M + INNER + 8, yy, title, ft, INK, inner_w, 1.15) + 6
    yy += draw_text(d, M + INNER + 8, yy, prompt, font(True, 17), INK, inner_w, 1.28) + 8
    draw_text(d, M + INNER + 8, yy, note, fb, MUTED, inner_w, 1.28)
    y = y0 + h + 16

    d.line((M, y, W - M, y), fill=LINE, width=1)
    y += 10
    foot = "PRIVATE. For project only. Not a filing.  /  /  teaching card, textbook frame. Colors rank where to start reading, not a solution. Made-up illustration numbers are not ev results. Headlines unchanged."
    y += draw_text(d, M, y, foot, font(False, 13), MUTED, max_w, 1.28) + 24

    cropped = img.crop((0, 0, W, y))
    cropped.save(OUT, "PNG")
    OUT.chmod(0o600)
    OUT_DIR.chmod(0o700)
    print("wrote", OUT, "size", cropped.size, "bytes", OUT.stat.st_size)
    return cropped.size


if __name__ == "__main__":
    main
