#!/usr/bin/env python3
""" /  public watts briefing card. Large type, numbered importance,
green-to-red priority, public photos with captions. No invented numbers.
PRIVATE briefing for project. NOT A FILING.
"""
from __future__ import annotations

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W = 1080
M = 48
INNER = 28
ASSET = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/card-assets-")
OUT_PNG = Path("/workspace/cards/PUBLIC-WATTS-BRIEFING--.png")
OUT_IDX = Path("/workspace/cards/INDEX---PUBLIC-WATTS.md")
FONT_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"

BG = (14, 17, 24)
INK = (244, 241, 234)
GOLD = (232, 184, 74)
MUTED = (168, 172, 184)
LINE = (48, 56, 72)
KEYBG = (26, 32, 46)

# importance 1 (green / start) -> 6 (red / least)
PAL = {
    1: dict(f=(20, 52, 36), o=(36, 130, 72), t=(125, 216, 160), badge=(24, 96, 56)),
    2: dict(f=(32, 54, 22), o=(110, 160, 50), t=(186, 220, 110), badge=(70, 130, 36)),
    3: dict(f=(52, 48, 18), o=(190, 155, 40), t=(236, 210, 100), badge=(150, 120, 24)),
    4: dict(f=(56, 38, 16), o=(200, 120, 40), t=(236, 176, 96), badge=(170, 96, 28)),
    5: dict(f=(56, 30, 20), o=(190, 84, 48), t=(232, 150, 110), badge=(160, 68, 36)),
    6: dict(f=(52, 24, 26), o=(170, 56, 52), t=(220, 120, 110), badge=(140, 44, 42)),
}


def font(bold=False, size=28, italic=False):
    path = FONT_B if bold else (FONT_I if italic else FONT_R)
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split
    lines, cur = [], ""
    for w in words:
        trial = w if not cur else cur + " " + w
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def text_block(draw, x, y, text, fnt, fill, max_w, lh=1.32):
    lines = wrap(draw, text, fnt, max_w)
    ascent = fnt.getmetrics[0]
    step = int(fnt.size * lh)
    for i, line in enumerate(lines):
        draw.text((x, y + i * step), line, font=fnt, fill=fill)
    return len(lines) * step


def measure(draw, text, fnt, max_w, lh=1.32):
    lines = wrap(draw, text, fnt, max_w)
    return len(lines) * int(fnt.size * lh)


def rounded(draw, box, fill, outline, radius=18, width=3):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def cover_crop(im: Image.Image, tw: int, th: int, bias_y: float = 0.5) -> Image.Image:
    im = im.convert("RGB")
    w, h = im.size
    scale = max(tw / w, th / h)
    nw, nh = int(w * scale), int(h * scale)
    im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    left = (nw - tw) // 2
    top = int(max(0, min(nh - th, (nh - th) * bias_y)))
    return im.crop((left, top, left + tw, top + th))


def contain(im: Image.Image, tw: int, th: int, bg=(8, 10, 14)) -> Image.Image:
    im = im.convert("RGB")
    w, h = im.size
    scale = min(tw / w, th / h)
    nw, nh = max(1, int(w * scale)), max(1, int(h * scale))
    im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (tw, th), bg)
    canvas.paste(im, ((tw - nw) // 2, (th - nh) // 2))
    return canvas


def load_photo(name: str, tw: int, th: int, mode: str = "cover", bias_y: float = 0.5, bg=(8, 10, 14)) -> Image.Image:
    im = Image.open(ASSET / name)
    if mode == "contain":
        return contain(im, tw, th, bg=bg)
    return cover_crop(im, tw, th, bias_y=bias_y)


def optics_diagram(tw: int, th: int) -> Image.Image:
    """Labeled public-concept diagram. No numeric specs drawn on it."""
    canvas = Image.new("RGB", (tw, th), (12, 14, 20))
    d = ImageDraw.Draw(canvas)
    f_h = font(True, 20)
    f_s = font(True, 20)
    f_t = font(False, 16)
    title = "CO-PACKAGED OPTICS  (diagram, not a product photo)"
    # wrap title if needed
    y = 10
    for line in wrap(d, title, f_h, tw - 20):
        d.text((12, y), line, font=f_h, fill=GOLD)
        y += 24
    labels = [("CHIP", "compute"), ("OPTICS", "on the package"), ("FIBER", "to the next rack")]
    pad = 10
    gap = 22
    n = 3
    box_w = max(70, (tw - 2 * pad - (n - 1) * gap) // n)
    box_h = min(150, th - y - 58)
    by0 = y + 8
    xs = []
    for i, (a, b) in enumerate(labels):
        x0 = pad + i * (box_w + gap)
        x1 = x0 + box_w
        y1 = by0 + box_h
        xs.append((x0, x1))
        d.rounded_rectangle((x0, by0, x1, y1), radius=10, fill=(28, 36, 52), outline=(200, 160, 70), width=3)
        twid = d.textlength(a, font=f_s)
        d.text((x0 + (box_w - twid) / 2, by0 + box_h / 2 - 26), a, font=f_s, fill=INK)
        twid = d.textlength(b, font=f_t)
        d.text((x0 + (box_w - twid) / 2, by0 + box_h / 2 + 6), b, font=f_t, fill=MUTED)
    midy = by0 + box_h / 2
    for i in range(2):
        x0 = xs[i][1] + 2
        x1 = xs[i + 1][0] - 2
        if x1 - x0 > 8:
            d.line((x0, midy, x1, midy), fill=GOLD, width=3)
            d.polygon([(x1, midy), (x1 - 10, midy - 6), (x1 - 10, midy + 6)], fill=GOLD)
    foot = "Public idea: put optics next to the chip so bits travel less electrically."
    fy = by0 + box_h + 10
    for line in wrap(d, foot, f_t, tw - 20):
        d.text((12, fy), line, font=f_t, fill=MUTED)
        fy += 20
    return canvas



def build:
    # draft on a tall canvas, then crop
    Hmax = 12000
    img = Image.new("RGB", (W, Hmax), BG)
    d = ImageDraw.Draw(img)
    y = 36
    max_w = W - 2 * M

    # kicker
    y += text_block(
        d, M, y,
        "PUBLIC BRIEFING  ·  BEST-IN-THE-WORLD WATTS  ·  YOU CAN KNOW THIS  ·  NOT A FILING",
        font(True, 22), GOLD, max_w, 1.25,
    ) + 16
    y += text_block(d, M, y, "I NEED WATTS.", font(True, 64), INK, max_w, 1.12) + 4
    y += text_block(d, M, y, "OUTSIDE OR INSIDE?", font(True, 64), GOLD, max_w, 1.12) + 14
    y += text_block(
        d, M, y,
        "Public state-of-the-art specs, with sources and dates. No invented numbers. No free energy. Importance is numbered: 1 = most important, start here (green), grading to 6 = least important on this card (red).",
        font(False, 28), INK, max_w, 1.32,
    ) + 18

    # color key
    key_h = 86
    rounded(d, (M, y, W - M, y + key_h), KEYBG, LINE, radius=16, width=2)
    d.text((M + 22, y + 10), "COLOR PRIORITY", font=font(True, 22), fill=GOLD)
    sx = M + 22
    sy = y + 46
    for n, lab in [(1, "1  START"), (2, "2"), (3, "3"), (4, "4"), (5, "5"), (6, "6  LEAST")]:
        col = PAL[n]["o"]
        d.ellipse((sx, sy, sx + 22, sy + 22), fill=col, outline=col)
        d.text((sx + 30, sy - 4), lab, font=font(True, 22), fill=INK)
        sx += 30 + int(d.textlength(lab, font=font(True, 22))) + 18
    y += key_h + 22

    photo_h = 340
    items = [
        dict(
            n=1,
            title="OUTSIDE SUPPLY VS INSIDE EFFICIENCY",
            photo="solar-substation-card.jpg",
            cap="Photo: solar plant and high-voltage substation near Keetmanshoop (Wikimedia Commons, Hp.Baumeler, 2017). Example of OUTSIDE power — not a claim about this plant’s watts.",
            paras=[
                "You need REAL watts from OUTSIDE: the grid, a power contract (PPA), solar plus storage, or on-site generation. Nuclear is a real option and stays separate / private.",
                "INSIDE work — efficiency — makes more useful work from each watt. It does not invent watts. It is never over 100%.",
                "For a CAMPUS, outside supply is the bigger lever for raw megawatts. For a PRODUCT, inside efficiency is the bigger lever for being best-in-the-world — but the product still needs a real power feed.",
                "YOUR inventions already work both sides: outside supply (rows #3, #43, #85) and inside efficiency (cooling, optical I/O, recapture, Syldrun, virtual cores). Virtual cores still use real watts. They are not new energy.",
            ],
        ),
        dict(
            n=2,
            title="COMPUTE  —  MORE WORK PER WATT",
            photo="nvidia-h100-card.jpg",
            cap="Photo: NVIDIA H100 accelerator (Wikimedia Commons, Geekerwan, CC BY, 2023). Specs below are from official product pages, not from this photo.",
            paras=[
                "NVIDIA H100 / H200 SXM: up to 700 W TDP. Peak FP16 / BF16 Tensor 1,979 TFLOPS with sparsity (nvidia.com H100 and H200 pages). That is about 2.83 TFLOPS per watt at 700 W — a PEAK datasheet ratio, not a measured application result. Dense is about half if the sparsity footnote applies.",
                "NVIDIA B200 SXM: up to 1,000 W. Peak FP16 / BF16 4.5 PFLOPS sparse (NVIDIA Blackwell datasheet, October 2025) — about 4.5 TFLOPS/W peak sparse.",
                "Green500, November 2026 (top500.org): number 1 is KAIROS, 73.282 GFLOPS/W on the HPL benchmark (3.05 PFLOPS at 46 kW), BullSequana XH3000 plus NVIDIA GH200. That photo above is an H100, not a picture of KAIROS.",
                "HOW: better chips, tensor cores, tight CPU-GPU packages, and cooling that holds clocks. YOU: #139 virtual cores and #107 Syldrun can raise utilization if there is idle capacity. They cannot exceed the hardware ceiling.",
            ],
        ),
        dict(
            n=3,
            title="COOLING  —  SO YOU CAN USE THE WATTS",
            photo="immersion-asperitas-aic24-card.jpg",
            cap="Photo: Asperitas AIC24 immersion system (Wikimedia Commons). The density numbers in this box are Asperitas / OCP published figures.",
            paras=[
                "Typical racks: Uptime Institute 2024 Global Data Center Survey, average of typical rack densities 8.3 kW. 2025 survey: about 9 kW total-sample average; 7.5 kW with high outliers removed.",
                "High-density liquid: NVIDIA describes the GB200 NVL72 rack at about 120 kW. HPE lists 132 kW total (115 kW direct-liquid-cooled plus 17 kW air).",
                "Immersion: Asperitas AIC24 compute density 43–66 kW/m² at 32 °C; solution footprint 23–33 kW/m² at 32 °C (Asperitas presentation on the Open Compute site).",
                "HOW: free cooling, direct-to-chip liquid, or immersion that takes heat into the fluid. YOU: #154 immersion housings and heat-reuse / sewer channels. This moves heat and can recover some leftover heat, always under 100%. It is not new energy.",
            ],
        ),
        dict(
            n=4,
            title="INTERCONNECT  —  JOULES PER BIT",
            photo="sfp-transceiver-card.jpg",
            photo_mode="contain",
            diagram="optics",
            cap="Photo: example pluggable optical transceiver (Wikimedia Commons, Dmitry Nosachev). This is a pluggable module, not an Intel OCI chiplet. Do not read specs off the label.",
            paras=[
                "Intel Optical Compute Interconnect (OCI) chiplet, official newsroom 26 June 2024: about 5 pJ/bit, versus about 15 pJ/bit for pluggable optical modules. 4 Tbps bidirectional.",
                "Intel presentations (Hot Chips / ECOC 2024) give a roadmap of about 3 pJ/bit. That is a roadmap, not a shipped measurement in your hardware.",
                "Landauer floor at 300 K (textbook physics): about 2.87 x 10^-9 pJ/bit (kT ln 2). That is a physical floor, not a practical product number.",
                "HOW: co-packaged silicon photonics, on-chip lasers, less electrical travel. YOU: #155 pinhole lasers aim at low joules per bit. The measured pJ/bit still needs a real-world test.",
            ],
        ),
        dict(
            n=5,
            title="POWER SUPPLIES AND DELIVERY",
            photo="example-psu-card.jpg",
            photo_mode="contain",
            cap="Photo: example computer power supply (Wikimedia Commons, Danrok, CC BY-SA). This unit is a 600 W example photo — NOT an 80 PLUS Titanium rating, and not a world-best watt number.",
            paras=[
                "80 PLUS Titanium, 230 V internal redundant (CLEAResult official tables): at least 90% / 94% / 96% / 91% efficient at 10% / 20% / 50% / 100% load. A newer Ruby tier is slightly higher — for example 96.5% at 50% load in that same class.",
                "48 V or HVDC can cut current and copper loss in high-power racks. End-to-end savings versus a modern AC UPS depend on the design. There is no single public number that always wins.",
                "HOW: better conversion, fewer stages, higher-voltage distribution. YOU: converters and outside-supply rows. Always under 100%. Not new energy.",
            ],
        ),
        dict(
            n=6,
            title="DATA-CENTER PUE  —  FACILITY OVERHEAD",
            photo="datacenter-aisle-card.jpg",
            cap="Photo: example data-center aisle (Wikimedia Commons, Network Aisle Front). This is not a Google or Meta hall. PUE numbers below are from those companies’ public reports.",
            paras=[
                "PUE closer to 1.0 means almost all energy goes to the IT equipment. A PUE of 2.0 means one extra watt of overhead for every IT watt.",
                "Google: 2025 fleet-wide average PUE 1.09. 2026 Q1 quarterly fleet 1.08, trailing-twelve-month still 1.09. Some campuses as low as 1.04 TTM (Lancaster, Ohio). Sources: datacenters.google/efficiency and the Google 2026 Environmental Report.",
                "Meta: 2024 annual PUE 1.08 (Meta 2025 Sustainability Report). Uptime Institute 2025 Global Data Center Survey average, as cited by Google: 1.54.",
                "HOW: free cooling, tight airflow or liquid, less leftover facility power. YOU: campus cooling and heat reuse can cut overhead like a better PUE. They do not invent the IT watts.",
            ],
        ),
    ]

    f_title = font(True, 34)
    f_body = font(False, 28)
    f_cap = font(False, 24, italic=True)
    f_badge = font(True, 56)
    inner_w = W - 2 * M - 2 * INNER

    for it in items:
        pal = PAL[it["n"]]
        # measure
        h_title = measure(d, it["title"], f_title, inner_w - 90, 1.2)
        h_paras = sum(measure(d, p, f_body, inner_w, 1.32) + 12 for p in it["paras"])
        h_cap = measure(d, it["cap"], f_cap, inner_w, 1.3)
        box_h = 20 + 70 + photo_h + 14 + h_cap + 16 + h_title + 12 + h_paras + 24
        y0 = y
        y1 = y + box_h
        rounded(d, (M, y0, W - M, y1), pal["f"], pal["o"], radius=20, width=4)

        # number badge
        bx, by = M + INNER, y0 + 18
        d.rounded_rectangle((bx, by, bx + 78, by + 78), radius=16, fill=pal["badge"], outline=pal["o"], width=2)
        num = str(it["n"])
        tw = d.textlength(num, font=f_badge)
        d.text((bx + (78 - tw) / 2, by + 4), num, font=f_badge, fill=INK)

        d.text((bx + 94, by + 18), it["title"], font=f_title, fill=pal["t"])

        # photo (and, for interconnect, a labeled diagram beside the pluggable)
        py = by + 86
        pw = W - 2 * M - 2 * INNER
        mode = it.get("photo_mode", "cover")
        if it.get("diagram") == "optics":
            left_w = int(pw * 0.48)
            gap = 10
            right_w = pw - left_w - gap
            photo = load_photo(it["photo"], left_w, photo_h, mode=mode, bg=pal["f"])
            dia = optics_diagram(right_w, photo_h)
            img.paste(photo, (M + INNER, py))
            img.paste(dia, (M + INNER + left_w + gap, py))
            d.rectangle((M + INNER, py, M + INNER + left_w - 1, py + photo_h - 1), outline=pal["o"], width=2)
            d.rectangle((M + INNER + left_w + gap, py, M + INNER + pw - 1, py + photo_h - 1), outline=pal["o"], width=2)
        else:
            photo = load_photo(it["photo"], pw, photo_h, mode=mode, bias_y=it.get("bias_y", 0.5), bg=pal["f"])
            img.paste(photo, (M + INNER, py))
            d.rectangle((M + INNER, py, M + INNER + photo.width - 1, py + photo.height - 1), outline=pal["o"], width=2)

        cy = py + photo_h + 12
        cy += text_block(d, M + INNER, cy, it["cap"], f_cap, (214, 210, 200), inner_w, 1.3) + 14
        for para in it["paras"]:
            cy += text_block(d, M + INNER, cy, para, f_body, INK, inner_w, 1.32) + 12
        y = y1 + 22

    # closing
    y += text_block(
        d, M, y,
        "BOTTOM LINE. Beating these public ceilings needs measured hardware of your own. None of this is free energy or over-unity. Headlines unchanged. Not a filing.",
        font(True, 28), GOLD, max_w, 1.3,
    ) + 14
    y += text_block(
        d, M, y,
        "Sources (also listed in the index): Google Data Centers efficiency page and 2026 Environmental Report; Meta 2025 Sustainability Report; Uptime Institute 2024 and 2025 surveys; NVIDIA H100 / H200 pages and Blackwell datasheet (October 2025); HPE GB200 NVL72 listing; top500.org Green500 November 2026; Intel newsroom 26 June 2024 and Intel Hot Chips / ECOC 2024 presentations; CLEAResult 80 PLUS tables; Asperitas / Open Compute AIC24 figures; textbook Landauer kT ln 2. Photos: Wikimedia Commons (attributed on each picture) — example photos only, never read a number off a photo.",
        font(False, 22), MUTED, max_w, 1.3,
    ) + 20
    y += text_block(
        d, M, y,
        "100% the project for the inventions named here. Public specs and photos stay public. Saturday, Nov 21, 2026, America/Los_Angeles.  / .",
        font(False, 22), MUTED, max_w, 1.3,
    ) + 36

    cropped = img.crop((0, 0, W, y))
    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    cropped.save(OUT_PNG, "PNG", optimize=True)
    OUT_PNG.chmod(0o600)
    print("WROTE", OUT_PNG, cropped.size, OUT_PNG.stat.st_size)
    return cropped.size


if __name__ == "__main__":
    build
